import sys, re, os, shutil, zipfile, math
from xml.sax.saxutils import escape
from scipy import stats
import numpy as np
src, dst, solutions = sys.argv[1], sys.argv[2], sys.argv[3] == '1'
SHEET = 'HT Slide Examples'
d1 = [3,4,2,5,3,4,3,2,4,3]
d2 = [505,512,498,520,510,515,502,518,508,512]
s1 = [60,65,70,55,75,68,62,58]; s2 = [64,66,75,58,77,70,61,63]
pol = [38,42,35,40,45,37,41,39]; soc = [33,36,30,35,38,32,34,31]

cells = {}   # ref -> (kind, value, cached, style)
def put(ref, v, bold=False): cells[ref] = ('s' if isinstance(v, str) else 'n', v, None, bold)
def fx(ref, f, cached): cells[ref] = ('f', f, cached, False)

put('A1', 'Hypothesis testing examples from the Part 3 slides (small datasets)', True)
put('A2', 'Each example matches the slides. Work through the steps with Excel formulas, then compare with the slide (or use Data > Data Analysis).')
blocks = [('A', 'Example 1: Delivery times (days)', 'H0: μ = 3, Ha: μ ≠ 3 (two tails), α = 0.05'),
          ('D', 'Example 2: Daily output (units)', 'H0: μ ≤ 500, H1: μ > 500 (upper tail), α = 0.05'),
          ('G', 'Example 3: Paired, 8 students', 'H0: μd ≤ 0, H1: μd > 0 (d = Score 2 − Score 1), α = 0.05'),
          ('L', "Example 4: Welch's t-test, salary ($000)", 'H0: μ pol ≤ μ soc, H1: μ pol > μ soc, α = 0.05')]
for col, t, h in blocks:
    put(f'{col}4', t, True); put(f'{col}5', h)
put('A7', 'Delivery', True); put('D7', 'Output', True)
put('G7', 'Student', True); put('H7', 'Score 1', True); put('I7', 'Score 2', True); put('J7', 'd', True)
put('L7', 'Political Sci.', True); put('M7', 'Social Sci.', True)
for i, v in enumerate(d1): put(f'A{8+i}', v)
for i, v in enumerate(d2): put(f'D{8+i}', v)
for i in range(8):
    r = 8 + i
    put(f'G{r}', i+1); put(f'H{r}', s1[i]); put(f'I{r}', s2[i])
    fx(f'J{r}', f'I{r}-H{r}', s2[i]-s1[i])
    put(f'L{r}', pol[i]); put(f'M{r}', soc[i])

R0 = 20
put(f'A{R0-1}', 'Steps (write a formula in each yellow cell)' if not solutions else 'Steps and formulas', True)
def steps(col, labels):
    vc = chr(ord(col)+1)
    for k, (lab, f, val) in enumerate(labels):
        r = R0 + k
        put(f'{col}{r}', lab)
        if solutions: fx(f'{vc}{r}', f, val)
        else: cells[f'{vc}{r}'] = ('blank', None, None, 'y')
    return
a = np.array(d1, float); m, s = a.mean(), a.std(ddof=1); se = s/math.sqrt(10); t = (m-3)/se
steps('A', [('Mean', 'AVERAGE(A8:A17)', m), ('Std. deviation', 'STDEV.S(A8:A17)', s), ('Std. error', 'B21/SQRT(10)', se),
            ('t', '(B20-3)/B22', t), ('Critical t', 'T.INV.2T(0.05,9)', stats.t.ppf(.975, 9)), ('p-value', 'T.DIST.2T(ABS(B23),9)', 2*stats.t.sf(abs(t), 9))])
a = np.array(d2, float); m, s = a.mean(), a.std(ddof=1); se = s/math.sqrt(10); t = (m-500)/se
steps('D', [('Mean', 'AVERAGE(D8:D17)', m), ('Std. deviation', 'STDEV.S(D8:D17)', s), ('Std. error', 'E21/SQRT(10)', se),
            ('t', '(E20-500)/E22', t), ('Critical t', 'T.INV(0.95,9)', stats.t.ppf(.95, 9)), ('p-value', 'T.DIST.RT(E23,9)', stats.t.sf(t, 9))])
dd = np.array(s2, float) - np.array(s1, float); m, s = dd.mean(), dd.std(ddof=1); se = s/math.sqrt(8); t = m/se
steps('G', [('Mean of d', 'AVERAGE(J8:J15)', m), ('SD of d', 'STDEV.S(J8:J15)', s), ('Std. error', 'H21/SQRT(8)', se),
            ('t', 'H20/H22', t), ('Critical t', 'T.INV(0.95,7)', stats.t.ppf(.95, 7)), ('p-value', 'T.DIST.RT(H23,7)', stats.t.sf(t, 7)),
            ('p-value (T.TEST)', 'T.TEST(I8:I15,H8:H15,1,1)', stats.t.sf(t, 7))])
p, q = np.array(pol, float), np.array(soc, float)
v1, v2 = p.var(ddof=1), q.var(ddof=1); se = math.sqrt(v1/8+v2/8); t = (p.mean()-q.mean())/se
df = (v1/8+v2/8)**2/((v1/8)**2/7+(v2/8)**2/7)
steps('L', [('Difference in means', 'AVERAGE(L8:L15)-AVERAGE(M8:M15)', p.mean()-q.mean()),
            ('Std. error', 'SQRT(VAR.S(L8:L15)/8+VAR.S(M8:M15)/8)', se), ('t', 'M20/M21', t),
            ('Welch df', '(VAR.S(L8:L15)/8+VAR.S(M8:M15)/8)^2/((VAR.S(L8:L15)/8)^2/7+(VAR.S(M8:M15)/8)^2/7)', df),
            ('Critical t', 'T.INV(0.95,M23)', stats.t.ppf(.95, int(df))),
            ('p-value (T.TEST)', 'T.TEST(L8:L15,M8:M15,1,3)', stats.t.sf(t, df))])


# ---- proportion, chi-square and ANOVA examples (rows 30+)
B0 = 30
for col, t, h in [('A', 'Example 5: One-sample proportion (satisfaction)', 'H0: p = 0.75, Ha: p ≠ 0.75 (two tails), α = 0.05'),
                  ('D', 'Example 6: Two proportions (email A/B test)', 'H0: p new ≤ p old, H1: p new > p old (upper tail), α = 0.05'),
                  ('G', 'Example 7: Chi-square, age group vs product', 'H0: age group and product preference are independent, α = 0.05'),
                  ('L', 'Example 8: One-way ANOVA, 3 teaching methods', 'H0: μA = μB = μC, H1: at least one mean differs, α = 0.05')]:
    put(f'{col}{B0}', t, True); put(f'{col}{B0+1}', h)
put('A33', 'n (customers)'); put('B33', 200)
put('A34', 'x (satisfied)'); put('B34', 140)
put('A35', 'p0 (claim)'); put('B35', 0.75)
put('D33', 'Opened, new subject'); put('E33', 65)
put('D34', 'Sent, new subject'); put('E34', 100)
put('D35', 'Opened, old subject'); put('E35', 50)
put('D36', 'Sent, old subject'); put('E36', 100)
obs = [[30, 40], [50, 30], [20, 30]]; ages = ['Under 30', '30 to 50', 'Over 50']
put('G32', 'Observed', True); put('H32', 'Product A', True); put('I32', 'Product B', True)
for i in range(3):
    put(f'G{33+i}', ages[i]); put(f'H{33+i}', obs[i][0]); put(f'I{33+i}', obs[i][1])
grpA = [82, 88, 84, 90, 85]; grpB = [78, 75, 80, 82, 77]; grpC = [90, 92, 95, 91, 94]
put('L32', 'Method A', True); put('M32', 'Method B', True); put('N32', 'Method C', True)
for i in range(5):
    put(f'L{33+i}', grpA[i]); put(f'M{33+i}', grpB[i]); put(f'N{33+i}', grpC[i])
put('A39', 'Steps (write a formula in each yellow cell)' if not solutions else 'Steps and formulas', True)
def steps2(col, r0, labels):
    vc = chr(ord(col)+1)
    for k, (lab, f, val) in enumerate(labels):
        r = r0 + k
        put(f'{col}{r}', lab)
        if solutions: fx(f'{vc}{r}', f, val)
        else: cells[f'{vc}{r}'] = ('blank', None, None, 'y')
ph = 0.70; se = math.sqrt(.75*.25/200); z = (ph-.75)/se
steps2('A', 40, [('p̂ (sample proportion)', 'B34/B33', ph), ('Std. error', 'SQRT(B35*(1-B35)/B33)', se), ('z', '(B40-B35)/B41', z),
                 ('Critical z', 'NORM.S.INV(0.975)', stats.norm.ppf(.975)), ('p-value', '2*NORM.S.DIST(-ABS(B42),TRUE)', 2*stats.norm.sf(abs(z)))])
p1, p2, pp = .65, .50, 115/200; se = math.sqrt(pp*(1-pp)*(1/100+1/100)); z = (p1-p2)/se
steps2('D', 40, [('p̂ new', 'E33/E34', p1), ('p̂ old', 'E35/E36', p2), ('Pooled p̂', '(E33+E35)/(E34+E36)', pp),
                 ('Std. error', 'SQRT(E42*(1-E42)*(1/E34+1/E36))', se), ('z', '(E40-E41)/E43', z),
                 ('Critical z', 'NORM.S.INV(0.95)', stats.norm.ppf(.95)), ('p-value', '1-NORM.S.DIST(E44,TRUE)', stats.norm.sf(z))])
o = np.array(obs, float); e = o.sum(1, keepdims=True) * o.sum(0, keepdims=True) / o.sum()
put('G40', 'Expected', True); put('H40', 'Product A', True); put('I40', 'Product B', True)
for i in range(3):
    r = 41 + i; put(f'G{r}', ages[i])
    for j, c in enumerate('HI'):
        if solutions: fx(f'{c}{r}', f'SUM($H{33+i}:$I{33+i})*SUM({c}$33:{c}$35)/SUM($H$33:$I$35)', e[i, j])
        else: cells[f'{c}{r}'] = ('blank', None, None, 'y')
chi = ((o-e)**2/e).sum()
steps2('G', 45, [('χ² statistic', 'SUMPRODUCT((H33:I35-H41:I43)^2/H41:I43)', chi), ('df', '(3-1)*(2-1)', 2),
                 ('Critical χ²', 'CHISQ.INV.RT(0.05,H46)', stats.chi2.isf(.05, 2)), ('p-value', 'CHISQ.DIST.RT(H45,H46)', stats.chi2.sf(chi, 2)),
                 ('p-value (CHISQ.TEST)', 'CHISQ.TEST(H33:I35,H41:I43)', stats.chi2.sf(chi, 2))])
g = [np.array(x, float) for x in (grpA, grpB, grpC)]; gm = np.concatenate(g).mean()
ssb = sum(5*(x.mean()-gm)**2 for x in g); ssw = sum(((x-x.mean())**2).sum() for x in g); F = (ssb/2)/(ssw/12)
steps2('L', 40, [('Mean A', 'AVERAGE(L33:L37)', g[0].mean()), ('Mean B', 'AVERAGE(M33:M37)', g[1].mean()), ('Mean C', 'AVERAGE(N33:N37)', g[2].mean()),
                 ('Grand mean', 'AVERAGE(L33:N37)', gm), ('SS between', '5*((M40-M43)^2+(M41-M43)^2+(M42-M43)^2)', ssb),
                 ('SS within', 'DEVSQ(L33:L37)+DEVSQ(M33:M37)+DEVSQ(N33:N37)', ssw), ('F', '(M44/2)/(M45/12)', F),
                 ('Critical F', 'F.INV.RT(0.05,2,12)', stats.f.isf(.05, 2, 12)), ('p-value', 'F.DIST.RT(M46,2,12)', stats.f.sf(F, 2, 12))])
put('L50', 'Or: Data > Data Analysis > Anova: Single Factor on L32:N37')

# ---- replace the existing sheet (styles already added by the first run)
tmp = dst + '.d'; shutil.rmtree(tmp, ignore_errors=True)
zipfile.ZipFile(src).extractall(tmp)
P = lambda *x: os.path.join(tmp, *x)
st = open(P('xl/styles.xml'), encoding='utf8').read()
nx = int(re.search(r'<cellXfs count="(\d+)"', st).group(1)) - 3
xfs = re.findall(r'<xf [^>]*?/?>', re.search(r'<cellXfs.*?</cellXfs>', st, re.S).group(0))
assert 'applyFill="1"' in xfs[-1] and 'applyFont="1"' in xfs[-3], xfs[-3:]
xb, xn, xy = nx, nx+1, nx+2
wb = open(P('xl/workbook.xml'), encoding='utf8').read()
assert f'<sheet name="{SHEET}"' in wb and 'r:id="rIdHT1"' in wb
rels = open(P('xl/_rels/workbook.xml.rels'), encoding='utf8').read()
target = re.search(r'Id="rIdHT1"[^>]*Target="([^"]+)"', rels).group(1)
def colnum(c): return ord(c) - 64
def refkey(r):
    m_ = re.match(r'([A-Z]+)(\d+)', r); return int(m_.group(2)), colnum(m_.group(1))
rows = {}
for ref in cells: rows.setdefault(refkey(ref)[0], []).append(ref)
out = []
for r in sorted(rows):
    cs = []
    for ref in sorted(rows[r], key=lambda x: refkey(x)[1]):
        kind, v, cached, bold = cells[ref]
        if kind == 's':
            sa = f' s="{xb}"' if bold else ''
            cs.append(f'<c r="{ref}" t="inlineStr"{sa}><is><t xml:space="preserve">{escape(v)}</t></is></c>')
        elif kind == 'n':
            cs.append(f'<c r="{ref}"><v>{v}</v></c>')
        elif kind == 'f':
            cs.append(f'<c r="{ref}" s="{xn}"><f>{escape(v)}</f><v>{repr(float(cached))}</v></c>')
        else:
            cs.append(f'<c r="{ref}" s="{xy}"/>')
    out.append(f'<row r="{r}">{"".join(cs)}</row>')
cols = '<cols><col min="1" max="1" width="22" customWidth="1"/><col min="4" max="4" width="20" customWidth="1"/><col min="7" max="7" width="20" customWidth="1"/><col min="8" max="9" width="11" customWidth="1"/><col min="12" max="12" width="20" customWidth="1"/><col min="13" max="14" width="12" customWidth="1"/></cols>'
sheet = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
         '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
         'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
         f'{cols}<sheetData>{"".join(out)}</sheetData></worksheet>')
open(P('xl', target), 'w', encoding='utf8').write(sheet)
names = zipfile.ZipFile(src).namelist()
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    for x in names: z.write(P(x), x)
shutil.rmtree(tmp)
print('ok replaced', target, 'rows', len(rows))

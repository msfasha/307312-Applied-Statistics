"""Add sheet 'CI Slide Examples' (fixed samples for the CI slides). usage: xl3.py IN OUT solutions(0/1)"""
import sys, re, os, shutil, zipfile, math
from xml.sax.saxutils import escape
src, dst, solutions = sys.argv[1], sys.argv[2], sys.argv[3] == '1'
SHEET = 'CI Slide Examples'
rowsA = [4204, 1946, 664, 4243, 7962, 6635, 4970, 7809, 5867, 634, 2282, 4618, 3060, 1554, 4105, 2408, 5082, 1619, 1209, 5410, 7736, 585, 5797, 1902, 5181, 3351, 7816, 7254, 4268, 1021, 231, 1529, 6535, 3859, 8087, 4770, 3997, 5329, 1032, 3131, 3633, 3910, 2335, 5541, 1495, 1319, 1001, 8017, 1787, 4939]
wA = [66.2, 77.7, 90.4, 82.4, 76.3, 76.0, 60.2, 61.4, 76.3, 69.7, 77.9, 90.2, 73.1, 60.5, 74.1, 68.1, 57.9, 83.9, 77.7, 68.5, 81.0, 85.0, 63.4, 72.8, 56.4, 73.5, 87.3, 77.5, 84.4, 83.0, 68.0, 69.2, 67.8, 68.2, 80.5, 58.2, 69.8, 85.6, 72.8, 65.3, 64.0, 73.1, 79.2, 72.2, 82.4, 68.2, 64.5, 69.4, 70.3, 76.5]
rowsB = [8087, 6423, 664, 4856, 3585, 6635, 3633, 3656, 5867, 5473, 6460, 7114, 4107, 1554, 4105, 5771, 5082, 1619, 954, 5410]
wB = [80.5, 78.2, 90.4, 82.4, 77.0, 76.0, 64.0, 61.2, 76.3, 70.4, 72.7, 71.3, 67.7, 60.5, 74.1, 68.1, 57.9, 83.9, 77.7, 68.5]
def mean(v): return sum(v)/len(v)
def sd(v): m = mean(v); return math.sqrt(sum((x-m)**2 for x in v)/(len(v)-1))
assert round(mean(wA), 2) == 73.16 and round(sd(wA), 2) == 8.63
assert round(mean(wB), 2) == 72.94 and round(sd(wB), 4) == 8.3946
cells = {}
def put(ref, v, bold=False): cells[ref] = ('s' if isinstance(v, str) else 'n', v, None, bold)
def fx(ref, f, cached): cells[ref] = ('f', f, cached, False)
put('A1', 'Confidence interval examples from the Part 3 slides (fixed samples)', True)
put('A2', 'Real student weights (kg) taken from the "students" sheet (column "Row in students sheet" gives the # there). These fixed samples give exactly the numbers on the slides.')
put('A4', 'Example A: n = 50, 90% CI with Z (slides 54-56)', True)
put('A5', 'The slides treat σ = 8.63 as known, so we use Z (CONFIDENCE.NORM).')
put('G4', 'Example B: n = 20, 90% CI with T (slides 61-63)', True)
put('G5', 'σ is unknown, so we use the sample s and T (CONFIDENCE.T).')
put('A7', 'Sample #', True); put('B7', 'Row in students sheet', True); put('C7', 'Weight (kg)', True)
put('G7', 'Sample #', True); put('H7', 'Row in students sheet', True); put('I7', 'Weight (kg)', True)
for k in range(50):
    put(f'A{8+k}', k+1); put(f'B{8+k}', rowsA[k]); put(f'C{8+k}', wA[k])
for k in range(20):
    put(f'G{8+k}', k+1); put(f'H{8+k}', rowsB[k]); put(f'I{8+k}', wB[k])
put('D7' if False else 'E7', 'Steps' if solutions else 'Steps (yellow cells: write a formula)', True)
put('K7', 'Steps' if solutions else 'Steps (yellow cells: write a formula)', True)
mA, sA = mean(wA), sd(wA); mB, sB = mean(wB), sd(wB)
from statistics import NormalDist
z = NormalDist().inv_cdf(.95); t19 = 1.729132811521367
seA = sA/math.sqrt(50); seB = sB/math.sqrt(20)
stepsA = [('n', 'COUNT(C8:C57)', 50), ('Sample mean x̄', 'AVERAGE(C8:C57)', mA), ('σ (taken as known)', 'STDEV.S(C8:C57)', sA),
          ('z for 90%', 'NORM.S.INV(0.95)', z), ('Margin of error', 'CONFIDENCE.NORM(0.1,F10,F8)', z*seA),
          ('Lower bound', 'F9-F12', mA - z*seA), ('Upper bound', 'F9+F12', mA + z*seA)]
stepsB = [('n', 'COUNT(I8:I27)', 20), ('Sample mean x̄', 'AVERAGE(I8:I27)', mB), ('Sample SD s', 'STDEV.S(I8:I27)', sB),
          ('t for 90% (df = 19)', 'T.INV(0.95,L8-1)', t19), ('Margin of error', 'CONFIDENCE.T(0.1,L10,L8)', t19*seB),
          ('Lower bound', 'L9-L12', mB - t19*seB), ('Upper bound', 'L9+L12', mB + t19*seB),
          ('Z margin, for comparison', 'CONFIDENCE.NORM(0.1,L10,L8)', z*seB)]
for k, (lab, f, v) in enumerate(stepsA):
    put(f'E{8+k}', lab)
    if solutions: fx(f'F{8+k}', f, v)
    else: cells[f'F{8+k}'] = ('blank', None, None, 'y')
for k, (lab, f, v) in enumerate(stepsB):
    put(f'K{8+k}', lab)
    if solutions: fx(f'L{8+k}', f, v)
    else: cells[f'L{8+k}'] = ('blank', None, None, 'y')
# ---- workbook surgery (styles already added by the HT sheet run)
tmp = dst + '.d'; shutil.rmtree(tmp, ignore_errors=True)
zipfile.ZipFile(src).extractall(tmp)
P = lambda *x: os.path.join(tmp, *x)
st = open(P('xl/styles.xml'), encoding='utf8').read()
nx = int(re.search(r'<cellXfs count="(\d+)"', st).group(1)) - 3
xfs = re.findall(r'<xf [^>]*?/?>', re.search(r'<cellXfs.*?</cellXfs>', st, re.S).group(0))
assert 'applyFill="1"' in xfs[-1] and 'applyFont="1"' in xfs[-3], xfs[-3:]
xb, xn, xy = nx, nx+1, nx+2
wb = open(P('xl/workbook.xml'), encoding='utf8').read()
assert '<sheet name="HT Slide Examples"' in wb and f'<sheet name="{SHEET}"' not in wb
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
        elif kind == 'n': cs.append(f'<c r="{ref}"><v>{v}</v></c>')
        elif kind == 'f': cs.append(f'<c r="{ref}" s="{xn}"><f>{escape(v)}</f><v>{repr(float(cached))}</v></c>')
        else: cs.append(f'<c r="{ref}" s="{xy}"/>')
    out.append(f'<row r="{r}">{"".join(cs)}</row>')
cols = ('<cols><col min="1" max="1" width="10" customWidth="1"/><col min="2" max="2" width="20" customWidth="1"/><col min="3" max="3" width="12" customWidth="1"/>'
        '<col min="5" max="5" width="22" customWidth="1"/><col min="6" max="6" width="12" customWidth="1"/>'
        '<col min="7" max="7" width="10" customWidth="1"/><col min="8" max="8" width="20" customWidth="1"/><col min="9" max="9" width="12" customWidth="1"/>'
        '<col min="11" max="11" width="24" customWidth="1"/><col min="12" max="12" width="12" customWidth="1"/></cols>')
sheet = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
         'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">' f'{cols}<sheetData>{"".join(out)}</sheetData></worksheet>')
existing = [int(x) for x in re.findall(r'sheet(\d+)\.xml$', '\n'.join(os.listdir(P('xl/worksheets'))), re.M)]
n = max(existing) + 1
open(P(f'xl/worksheets/sheet{n}.xml'), 'w', encoding='utf8').write(sheet)
rels = open(P('xl/_rels/workbook.xml.rels'), encoding='utf8').read()
assert 'rIdCI1' not in rels
rels = rels.replace('</Relationships>', f'<Relationship Id="rIdCI1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{n}.xml"/></Relationships>')
open(P('xl/_rels/workbook.xml.rels'), 'w', encoding='utf8').write(rels)
sid = max(int(x) for x in re.findall(r'sheetId="(\d+)"', wb)) + 1
anchor = re.search(r'<sheet name="HT Slide Examples"[^>]*/>', wb)
wb = wb[:anchor.start()] + f'<sheet name="{SHEET}" sheetId="{sid}" state="visible" r:id="rIdCI1"/>' + wb[anchor.start():]
assert 'localSheetId' not in wb
open(P('xl/workbook.xml'), 'w', encoding='utf8').write(wb)
ct = open(P('[Content_Types].xml'), encoding='utf8').read()
ct = ct.replace('</Types>', f'<Override PartName="/xl/worksheets/sheet{n}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>')
open(P('[Content_Types].xml'), 'w', encoding='utf8').write(ct)
names = zipfile.ZipFile(src).namelist()
allf = [os.path.relpath(os.path.join(rt, f), tmp) for rt, _, fs in os.walk(tmp) for f in fs]
order = [x for x in names if x in allf] + sorted(set(allf) - set(names))
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    for x in order: z.write(P(x), x)
shutil.rmtree(tmp)
print('ok sheet', n, 'sid', sid)

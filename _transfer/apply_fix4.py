import sys, copy
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
SRC, DST = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
S = list(prs.slides)
assert len(S) == 139, len(S)
def sl(n, start):
    s = S[n-1]; assert s.shapes.title.text.startswith(start), (n, s.shapes.title.text); return s
def get(s, name):
    m = [sh for sh in s.shapes if sh.name == name]; assert len(m) == 1, (name, len(m)); return m[0]
def drop(s, name):
    e = get(s, name)._element; e.getparent().remove(e)
URL = 'https://github.com/msfasha/307312-Applied-Statistics/releases/latest/download/Practical-2-Inferential-Statistics.zip'
link_src = get(sl(87, ''), 'TextBox 11')
assert 'HT Slide Examples' in link_src.text_frame.text
def add_link(s, label):
    tb = s.shapes.add_textbox(link_src.left, link_src.top, link_src.width, link_src.height)
    old = tb._element.txBody; new = copy.deepcopy(link_src._element.txBody)
    old.getparent().replace(old, new)
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            h = r._r.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}hlinkClick')
            if h is not None:
                h.getparent().remove(h); r.hyperlink.address = URL
    last = tb.text_frame.paragraphs[-1].runs[-1]
    e = copy.deepcopy(last._r); last._r.addnext(e)
    h = e.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}hlinkClick')
    if h is not None: h.getparent().remove(h)
    e.find('{http://schemas.openxmlformats.org/drawingml/2006/main}t').text = f', {label}'
    assert label in tb.text_frame.text, tb.text_frame.text
NAVY = RGBColor(0, 0, 0)
def body(s, x, y, w, h, items, size=17):
    tb = s.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h)); tf = tb.text_frame; tf.word_wrap = True
    first = True
    for it in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.space_after = Pt(5)
        for txt, b in it:
            r = p.add_run(); r.text = txt; r.font.size = Pt(size); r.font.bold = b
    return tb

# 1a. slide 99: one-sample proportion, native text
s = sl(99, 'Example')
drop(s, 'Picture 5'); drop(s, 'Content Placeholder 12')
s.shapes.title.text = 'Example: Is the Satisfaction Rate Really 75%?'
body(s, 838200, 1700000, 6900000, 4500000, [
    [('A company claims 75% of its customers are satisfied. In a random sample of 200 customers, 140 are satisfied. Is the true satisfaction rate different from 75%? (two-tailed, α = 0.05)', False)],
    [('H₀: p = 0.75        H₁: p ≠ 0.75', True)],
    [('p̂ = 140 / 200 = 0.70', False)],
    [('z = (0.70 − 0.75) / √(0.75 × 0.25 / 200) = −0.05 / 0.0306 = −1.63', False)],
    [('p-value = 2 × P(Z < −1.63) = 2 × 0.051 = 0.102', False)],
    [('Decision: ', True), ('0.102 > 0.05, so we fail to reject H₀.', False)],
    [('Conclusion: ', True), ('there is not enough evidence that the satisfaction rate differs from 75%.', False)],
    [('Excel: ', True), ('=2*NORM.S.DIST(-1.63,TRUE)', False)]])
chk = get(s, 'TextBox 13'); chk.top = Emu(1750000)
add_link(s, 'Example 5')

# 1b. slide 101: two proportions as an email A/B test (same numbers)
s = sl(101, 'Example: Does the New Treatment Work?')
for n in ('Picture 3', 'Picture 12', 'TextBox 13'): drop(s, n)
s.shapes.title.text = 'Example: Does the New Email Subject Line Work?'
body(s, 838200, 1650000, 6900000, 4600000, [
    [('A company tests a new email subject line against the old one. Each version goes to 100 randomly chosen customers:', False)],
    [('•  New subject line: 65 of 100 opened the email (65%)', False)],
    [('•  Old subject line: 50 of 100 opened the email (50%)', False)],
    [('Does the new line get more opens? One-tailed test, α = 0.05.', False)],
    [('H₀: p new ≤ p old        H₁: p new > p old', True)],
    [('p̂ new = 0.65,  p̂ old = 0.50,  pooled p̂ = 115 / 200 = 0.575', False)],
    [('z = (0.65 − 0.50) / √(0.575 × 0.425 × (1/100 + 1/100)) = 0.15 / 0.0699 = 2.15', False)],
    [('p-value = P(Z > 2.15) = 0.016', False)],
    [('Decision: ', True), ('0.016 < 0.05, so we reject H₀.', False)],
    [('Conclusion: ', True), ('there is evidence that the new subject line gets more opens.', False)]], size=16)
chk = get(s, 'TextBox 14'); chk.top = Emu(1750000)
add_link(s, 'Example 6')

# 2. data links for chi-square and ANOVA
add_link(sl(111, 'Steps to Solve in Excel (continued)'), 'Example 7')
add_link(sl(116, 'ANOVA Example'), 'Example 8')

# 3. slide 84: z vs t rule
s = sl(84, 'Z Test vs T Test')
tb = get(s, 'TextBox 4'); paras = tb.text_frame.paragraphs
assert len(paras) == 4 and paras[0].runs and paras[1].runs, [p.text for p in paras]
new = ['A z-test is used when the population standard deviation σ is known.',
       'A t-test is used when σ is unknown and we estimate it from the sample (s). In practice σ is almost never known, so this is the usual case.',
       'A large sample (n ≥ 30) does not turn a t-test into a z-test: for large n the t and z critical values are almost the same, so the t-test still works.',
       'In our work, we will focus on t-tests.']
for p, t in zip(paras, new):
    if not p.runs:
        p._p.append(copy.deepcopy(paras[1].runs[0]._r))
    p.runs[0].text = t
    for r in p.runs[1:]: r._r.getparent().remove(r._r)

# 3b. replace the flowchart (it said "n > 30 -> Z") with a native one
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
drop(s, 'Content Placeholder 3')
def box(x, y, w, h, txt, fill, size=16):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(x), Emu(y), Emu(w), Emu(h))
    b.fill.solid(); b.fill.fore_color.rgb = fill
    b.line.color.rgb = RGBColor(0, 0, 0); b.line.width = Pt(2.25)
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, line in enumerate(txt.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = line; r.font.size = Pt(size if i == 0 else size - 3); r.font.bold = (i == 0)
        r.font.color.rgb = RGBColor(0, 0, 0) if fill == RGBColor(0xFF, 0xC0, 0) else RGBColor(0xFF, 0xFF, 0xFF)
    return b
def arrow(x1, y1, x2, y2):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Emu(x1), Emu(y1), Emu(x2), Emu(y2))
    c.line.color.rgb = RGBColor(0, 0, 0); c.line.width = Pt(2)
    ln = c.line._get_or_add_ln()
    ln.append(etree.SubElement(ln, '{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd', type='triangle'))
def label(x, y, t):
    tb = s.shapes.add_textbox(Emu(x), Emu(y), Emu(700000), Emu(350000))
    r = tb.text_frame.paragraphs[0].add_run(); r.text = t; r.font.size = Pt(14); r.font.bold = True
box(7000000, 1900000, 3300000, 950000, 'Do you know the population standard deviation σ?', RGBColor(0xFF, 0xC0, 0))
box(6300000, 3750000, 2200000, 900000, 'Use the Z-test\n(rare in practice)', RGBColor(0, 0xB0, 0x50))
box(8900000, 3750000, 2300000, 900000, 'Use the T-test\n(any sample size)', RGBColor(0, 0xB0, 0x50))
arrow(8650000, 2850000, 7400000, 3750000); arrow(8650000, 2850000, 10050000, 3750000)
label(7250000, 3050000, 'YES'); label(9650000, 3050000, 'NO')

# 4. slide 117: Tukey result
s = sl(117, 'Interpreting Results')
chk = get(s, 'TextBox 6')
e = copy.deepcopy(chk._element); s.shapes._spTree.append(e)
tk = s.shapes[-1]; tk.top = Emu(chk.top + chk.height + 60000); tk.height = Emu(900000)
rs = [r for p in tk.text_frame.paragraphs for r in p.runs]
assert rs[0].text.startswith('Check'), [r.text for r in rs]
rs[0].text = 'Tukey HSD (which groups differ?): '
rs[1].text = 'C − A = 6.6 (p = 0.006), A − B = 7.4 (p = 0.003), C − B = 14.0 (p < 0.001). All three methods differ, and method C scores highest.'
for r in rs[2:]: r._r.getparent().remove(r._r)
tk._element.nvSpPr.cNvPr.set('id', str(9000)); tk.name = 'Tukey box'
prs.save(DST); print('ok', len(prs.slides))

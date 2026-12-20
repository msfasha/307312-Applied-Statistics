import sys, re
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
SRC, DST = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
S = list(prs.slides)
assert len(S) == 139, len(S)
MC = '{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent'
def fix(n, title_start, lines, width):
    s = S[n-1]
    assert s.shapes.title.text.startswith(title_start), s.shapes.title.text
    acs = [e for e in s.shapes._spTree.iter(MC) if 'Table 9' in __import__('lxml.etree', fromlist=['tostring']).tostring(e).decode()]
    assert len(acs) == 1, len(acs)
    acs[0].getparent().remove(acs[0])
    tb = s.shapes.add_textbox(Emu(838200), Emu(5650000), Emu(width), Emu(1000000))
    tf = tb.text_frame; tf.word_wrap = True
    for i, (h, expl) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = h; r.font.size = Pt(20); r.font.bold = True; r.font.color.rgb = RGBColor(0x00, 0x20, 0x60)
        r = p.add_run(); r.text = '   ' + expl; r.font.size = Pt(15); r.font.italic = True; r.font.color.rgb = RGBColor(0x00, 0x20, 0x60)
fix(92, 'Two Samples T-Test – Testing Dependent', [
    ('H₀: μd ≤ 0', '(d = Score 2 − Score 1) the tutorial has no effect'),
    ('H₁: μd > 0', 'scores rise after the tutorial')], 8600000)
fix(94, 'Two Samples T-Test – Testing Independent', [
    ('H₀: μ pol ≤ μ soc', 'political science salaries are not higher'),
    ('H₁: μ pol > μ soc', 'political science salaries are higher')], 6200000)
prs.save(DST); print('slides', len(prs.slides))

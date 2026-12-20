import sys, copy
from pptx import Presentation
from pptx.util import Emu
SRC, DST = sys.argv[1:3]
prs = Presentation(SRC); S = list(prs.slides); assert len(S) == 139
URL = 'https://github.com/msfasha/307312-Applied-Statistics/releases/latest/download/Practical-2-Inferential-Statistics.zip'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
src = [sh for sh in S[86].shapes if sh.name == 'TextBox 11'][0]
assert src.text_frame.text.endswith('sheet "HT Slide Examples"')
def add_link(n, title_start, label, y=6420000):
    s = S[n-1]; assert s.shapes.title.text_frame.text.startswith(title_start), (n, s.shapes.title.text_frame.text)
    assert not any(sh.has_text_frame and 'CI Slide Examples' in sh.text_frame.text for sh in s.shapes), 'already there'
    tb = s.shapes.add_textbox(src.left, Emu(y), src.width, src.height)
    old = tb._element.txBody; new = copy.deepcopy(src._element.txBody); old.getparent().replace(old, new)
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            h = r._r.find('.//'+A+'hlinkClick')
            if h is not None: h.getparent().remove(h); r.hyperlink.address = URL
            r.text = r.text.replace('"HT Slide Examples"', f'"CI Slide Examples", {label}')
    assert 'CI Slide Examples' in tb.text_frame.text
add_link(54, 'Confidence Intervals Example', 'Example A (n = 50)')
add_link(56, 'Solving Confidence Intervals', 'Example A (n = 50)')
add_link(62, 'Z vs T', 'Example B (n = 20)')
add_link(63, 'Solving Confidence Intervals', 'Example B (n = 20)')
prs.save(DST); print('ok')

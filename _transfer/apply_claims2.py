import sys
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
SRC, DST = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
S = list(prs.slides)
assert len(S) == 139, len(S)
s = S[66]
assert s.shapes.title.text.strip() == 'Claims That Cannot Be Tested', s.shapes.title.text
old = [sh for sh in s.shapes if sh.has_table]
assert len(old) == 1
old[0]._element.getparent().remove(old[0]._element)
rows = [
    ['Type', 'Claim', 'Why it cannot be tested'],
    ['Opinion', '"This logo is more beautiful than the old one."', 'There is nothing objective to measure.'],
    ['Opinion', '"Our service is better."', '"Better" is not defined.'],
    ['Beyond what we can observe', '"Galaxies beyond the observable universe have more stars on average than ours."', 'No sample can ever be collected: their light will never reach us.'],
    ['Beyond what we can observe', '"Parallel universes have different laws of physics."', 'There is no population we can access.'],
    ['Beyond what we can observe', '"What happened before the Big Bang caused it."', 'No data exists from before time began.'],
    ['Unfalsifiable story', '"There is an invisible, silent dragon in my garage that leaves no trace."', 'No possible result could prove it wrong.'],
    ['Unfalsifiable story', '"If Napoleon had won at Waterloo, Europe would be richer today."', 'A what-if has no data.'],
]
colw = [2200000, 4815600, 3500000]
rowh = 400000
gf = s.shapes.add_table(len(rows), 3, Emu(838200), Emu(2300000), Emu(sum(colw)), Emu(rowh * len(rows)))
tbl = gf.table
tbl._tbl.tblPr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId').text = '{5940675A-B579-460E-94D1-54222C63F5DA}'
for j, w in enumerate(colw): tbl.columns[j].width = Emu(w)
for i, row in enumerate(rows):
    for j, val in enumerate(row):
        c = tbl.cell(i, j); c.text = val
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_top = c.margin_bottom = Emu(30000)
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(13); r.font.bold = (i == 0 or j == 0); r.font.color.rgb = RGBColor(0, 0, 0)
        c.fill.solid(); c.fill.fore_color.rgb = RGBColor(0xD9, 0xD9, 0xD9) if i == 0 else RGBColor(0xFF, 0xFF, 0xFF)
# intro text and the "make it testable" box
for sh in s.shapes:
    if sh.has_text_frame and sh.text_frame.text.startswith('Make it testable'):
        sh.top = Emu(5950000)
        runs = sh.text_frame.paragraphs[0].runs
        runs[-1].text = '"This logo is more beautiful" becomes "Over 50% of customers prefer the new logo in a survey", which is H₀: p ≤ 0.5 vs H₁: p > 0.5.'
    elif sh.has_text_frame and sh.text_frame.text.startswith('A hypothesis test needs'):
        sh.text_frame.paragraphs[0].runs[0].text = 'A hypothesis test needs a claim about a measurable population parameter (a mean or a proportion) and data we can collect. These claims fail that test:'
prs.save(DST); print('slides', len(prs.slides))

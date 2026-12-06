"""Give the three new decks one look: same content title bar, same section slides, same logos.
Usage: python3 unify.py <in.pptx> <out.pptx>"""
import sys, re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

PURPLE = RGBColor(0x67, 0x33, 0x7A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x40, 0x40, 0x40)
GREY = RGBColor(0x7F, 0x7F, 0x7F)
SLIDE_LAYOUT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout'
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'

src, dst = sys.argv[1], sys.argv[2]
p = Presentation(src)


def layout(name):
    return next(l for m in p.slide_masters for l in m.slide_layouts if l.name == name)


def repoint(slide, new):
    for rel in slide.part.rels.values():
        if rel.reltype == SLIDE_LAYOUT:
            rel._target = new.part


def fill_of(shape):
    sp = re.search(r'<p:spPr.*?</p:spPr>|<p:spPr/>', shape._element.xml, re.S)
    return re.findall(r'srgbClr val="(\w+)"', sp.group(0)) if sp else []


def style_runs(tf, size, color, align):
    for para in tf.paragraphs:
        if align is not None:
            para.alignment = align
        for r in para.runs:
            r.font.size = Pt(size)
            r.font.color.rgb = color


def dark_panel(sh):
    return (sh.shape_type == 1 and not (sh.has_text_frame and sh.text_frame.text.strip())
            and (sh.left or 0) < Inches(0.2) and sh.height > Inches(7) and sh.width > Inches(3))


CONTENT, SECTION = layout('Title and Content'), layout('Title Slide')
report = {'content': 0, 'section': 0, 'title': 0, 'other': 0}
for i, s in enumerate(p.slides, 1):
    if i == 1:
        # Course title rule: "307312 Applied Statistics for Business" everywhere.
        for sh in s.shapes:
            if sh.has_text_frame:
                for para in sh.text_frame.paragraphs:
                    joined = ''.join(r.text for r in para.runs)
                    if 'Applied' in joined and 'Statistics' in joined and 'for Business' not in joined:
                        seen = False
                        for r in para.runs:
                            seen = seen or 'Applied' in r.text
                            if seen and 'Statistics' in r.text:
                                r.text = r.text.replace('Statistics', 'Statistics for Business', 1)
                                break
        report['title'] += 1
        continue
    t = s.shapes.title
    # Some slides hold body text in a title placeholder; the real title is the purple one.
    bars = [sh for sh in s.placeholders if sh.placeholder_format.idx == 0 and sh.has_text_frame and fill_of(sh)]
    if bars:
        t = bars[0]
    elif t is not None and len(t.text_frame.text) > 100:
        t = None
    if t is None:
        report['other'] += 1
        continue
    panels = [sh for sh in s.shapes if dark_panel(sh)]
    for sh in panels:
        sh._element.getparent().remove(sh._element)
    texts = [sh for sh in s.shapes if sh._element is not t._element and sh.has_text_frame]
    subtitle = [sh for sh in texts if sh.is_placeholder and 0 < len(sh.text_frame.text.strip()) <= 150]
    sub_ids = {id(sh._element) for sh in subtitle}
    others = [sh for sh in s.shapes if sh._element is not t._element and id(sh._element) not in sub_ids
              and not (sh.has_text_frame and not sh.text_frame.text.strip() and not fill_of(sh))
              and not (sh.shape_type == 13 and sh.width < Inches(3))]
    pictures_only = others and all(sh.shape_type == 13 for sh in others)
    if not fill_of(t) and pictures_only and not panels:
        # A section slide built around a picture: keep its layout, match the section text colour.
        for para in t.text_frame.paragraphs:
            for r in para.runs:
                r.font.color.rgb = DARK
        report['section'] += 1
    elif not fill_of(t) and not others and not panels and len(t.text_frame.text) <= 90:
        repoint(s, SECTION)
        t.left, t.top, t.width, t.height = Inches(1.0), Inches(2.3), Inches(11.33), Inches(1.6)
        t.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
        t.text_frame.word_wrap = True
        style_runs(t.text_frame, 40, DARK, PP_ALIGN.CENTER)
        for f in t._element.spPr.findall(A+'solidFill'):
            t._element.spPr.remove(f)
        for sub in subtitle:
            if sub.has_text_frame:
                sub.left, sub.top, sub.width, sub.height = Inches(1.0), Inches(4.0), Inches(11.33), Inches(1.0)
                sub.text_frame.vertical_anchor = MSO_ANCHOR.TOP
                style_runs(sub.text_frame, 20, GREY, PP_ALIGN.CENTER)
        report['section'] += 1
    else:
        was_bar = bool(fill_of(t))
        # Move the bar up only for text or tables that start just below it; pictures may overlap.
        tops = [sh.top for sh in s.shapes if sh._element is not t._element and sh.top is not None
                and sh.top > Inches(0.3) and sh.shape_type != 13
                and not (sh.has_text_frame and not sh.text_frame.text.strip())]
        top = min([Inches(0.9)] + [x - Inches(0.82) for x in tops])
        if top < Inches(0.55) and not was_bar:
            report['other'] += 1   # content fills the top of the slide; leave it as the author made it
            continue
        repoint(s, CONTENT)
        if top >= Inches(0.55):
            t.left, t.top, t.width, t.height = Inches(0.92), top, Inches(11.5), Inches(0.8)
        t.fill.solid()
        t.fill.fore_color.rgb = PURPLE
        t.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        t.text_frame.word_wrap = True
        size = 28 if len(t.text_frame.text) <= 60 else 22
        if t.height < Inches(0.6):
            size = 14
        style_runs(t.text_frame, size, WHITE, PP_ALIGN.LEFT)
        report['content'] += 1
p.save(dst)
print(dst, report)

"""Apply baked text sizes / text edits. usage: apply_patch.py DECK patch.json OUT"""
import sys, json
from pptx import Presentation
from pptx.util import Emu
from lxml import etree
deck, pf, out = sys.argv[1:4]
prs = Presentation(deck); S = list(prs.slides); assert len(S) == 139
P = json.load(open(pf, encoding='utf8'))
bad = []
for r in P:
    m = [sh for sh in S[r['slide']-1].shapes if sh.shape_id == r['id']]
    if len(m) != 1 or not m[0].has_text_frame or m[0].text_frame.text != r['old_text']:
        bad.append((r['slide'], r['name'])); continue
sh_ok = not bad
if bad:
    print('MISMATCH, nothing changed:', bad); sys.exit(1)
for r in P:
    sh = [x for x in S[r['slide']-1].shapes if x.shape_id == r['id']][0]
    new = etree.fromstring(r['txBody'].encode())
    old = sh._element.txBody; old.getparent().replace(old, new)
    l, t, w, h = r['geo']; sh.left, sh.top, sh.width, sh.height = Emu(l), Emu(t), Emu(w), Emu(h)
prs.save(out); print('patched', len(P))

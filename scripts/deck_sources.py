"""Turn the PowerPoint decks in decks/pptx/ into the public PDF and R files of each deck.

decks/pptx/ is ignored by Git (speaker notes hold practice answers). For each entry of
DECKS in course_documents.py, the newest .pptx and .R whose names start with the deck's
prefix are used: the slides are exported to PDF with LibreOffice (one page per slide is
checked) and the companion script is copied. Students run code in Positron, so "RStudio"
in a script is replaced with "Positron".

    python3 scripts/deck_sources.py     # refresh decks/<topic>/<topic>.pdf and .R
"""
from pathlib import Path
import re, shutil, subprocess, tempfile, zipfile
from course_documents import DECKS

ROOT = Path(__file__).resolve().parents[1]
PPTX = ROOT/'decks/pptx'


def newest(prefix, suffix):
    """Newest file in decks/pptx/ with this prefix: highest 'vN' first, then modification time."""
    if not PPTX.is_dir():
        return None
    files = [p for p in PPTX.iterdir() if p.name.startswith(prefix) and p.suffix == suffix]
    version = lambda p: int(m[1]) if (m := re.search(r'\bv(\d+)\b', p.stem)) else 0
    return max(files, key=lambda p: (version(p), p.stat().st_mtime), default=None)


def slide_count(pptx):
    """Visible slides in a .pptx (hidden slides are not printed)."""
    with zipfile.ZipFile(pptx) as z:
        order = re.findall(r'<p:sldId [^>]*r:id="([^"]+)"', z.read('ppt/presentation.xml').decode())
        rels = dict(re.findall(r'Id="([^"]+)"[^>]*Target="([^"]+)"', z.read('ppt/_rels/presentation.xml.rels').decode()))
        hidden = sum('show="0"' in z.read('ppt/'+rels[r]).decode()[:2000] for r in order)
    return len(order) - hidden


def pdf_pages(pdf):
    return int(re.search(r'Pages:\s+(\d+)', subprocess.check_output(['pdfinfo', str(pdf)], text=True))[1])


def refresh():
    office = shutil.which('soffice') or shutil.which('libreoffice')
    for topic, part, title, prefix in DECKS:
        out = ROOT/'decks'/topic
        out.mkdir(parents=True, exist_ok=True)
        pptx, script = newest(prefix, '.pptx'), newest(prefix, '.R')
        if not pptx:
            print(f'Part {part}: no "{prefix}*.pptx" in decks/pptx/, keeping the committed PDF')
        else:
            if not office:
                raise RuntimeError('LibreOffice (soffice) is required to export the slides to PDF')
            with tempfile.TemporaryDirectory(prefix='deck-pdf-') as temp:
                copy = Path(temp)/'deck.pptx'
                shutil.copy2(pptx, copy)
                subprocess.run([office, '--headless', '--convert-to', 'pdf', '--outdir', temp, str(copy)],
                               check=True, capture_output=True, timeout=600)
                pdf = Path(temp)/'deck.pdf'
                if pdf_pages(pdf) != slide_count(pptx):
                    raise RuntimeError(f'{pptx.name}: PDF has {pdf_pages(pdf)} pages for {slide_count(pptx)} slides')
                shutil.copy2(pdf, out/(topic+'.pdf'))
            print(f'Part {part}: {pptx.name} -> decks/{topic}/{topic}.pdf ({slide_count(pptx)} slides)')
        if not script:
            print(f'Part {part}: no "{prefix}*.R" in decks/pptx/, keeping the committed R script')
        else:
            (out/(topic+'.R')).write_text(script.read_text().replace('RStudio', 'Positron'))
            print(f'Part {part}: {script.name} -> decks/{topic}/{topic}.R')


if __name__ == '__main__':
    refresh()

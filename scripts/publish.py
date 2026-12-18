#!/usr/bin/env python3
"""Publish the course: python3 scripts/publish.py -m "message"

1. Exports each Material/v1-slides/*.pptx to PDF when the deck is newer than its PDF (LibreOffice).
2. Builds the student downloads in _build/release/: slide PDFs, one ZIP per Excel practical
   (students.xlsx only, never the solutions) and the extended applications.
3. Commits the README, scripts and Material (no .pptx, no solutions) and pushes main.
4. Uploads the downloads to the GitHub Release "materials" and removes any older asset.
5. Checks every README download link.
Use --dry-run to stop after step 2.
"""
import argparse, shutil, subprocess, sys, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAT = ROOT / 'Material'          # shared: Practical/ and Extended Applications/
V1 = MAT / 'v1-slides'          # v1: slide decks (ACTIVE) - see Material/v1-slides/README.md
V2 = MAT / 'v2-notebooks'       # v2: same material as notebooks
# v3-revamp/ is in development and is NOT published by this script yet
EXT = MAT / 'Extended Applications'
OUT = ROOT / '_build' / 'release'
REPO = 'msfasha/307312-Applied-Statistics'
TAG = 'materials'

DECKS = {  # deck in Material/v1-slides -> download name
    'Part 1 Descriptive Statistics': 'Part-1-Descriptive-Statistics.pdf',
    'Part 2 - Introduction to Probability Distributions': 'Part-2-Probability-Distributions.pdf',
    'Part 3 - Introduction to Inferential Statistics': 'Part-3-Inferential-Statistics.pdf',
}
PRACTICALS = {  # folder in Material/Practical/ -> download name (students.xlsx only)
    '1- Descriptive Statistics - Practical Exercises': 'Practical-1-Descriptive-Statistics.zip',
    '2- Inferential Statistics - Practical Exercises': 'Practical-2-Inferential-Statistics.zip',
}
PRACTICAL_R = {
    '1- Descriptive Statistics - Practical Exercises': {'Part 1 Descriptive Statistics': 'Part-1-R-code.R'},
}
EXT_ZIP = 'Extended-Applications.zip'


def run(*cmd, **kw):
    print('+', ' '.join(map(str, cmd)))
    return subprocess.run(cmd, check=True, cwd=ROOT, **kw)


NB = V2  # v2 notebooks, Parts 1 to 4
NOTEBOOKS = {  # notebook in Material/v2-notebooks -> download name (without extension)
    'Part 1 - Descriptive Statistics': 'Notebook-Part-1-Descriptive-Statistics',
    'Part 2 - Introduction to Probability Distributions': 'Notebook-Part-2-Probability-Distributions',
    'Part 3 - Introduction to Inferential Statistics': 'Notebook-Part-3-Inferential-Statistics',
    'Part 4 - Introduction to Linear Regression': 'Notebook-Part-4-Linear-Regression',
}


def export_notebooks():
    """Notebook -> PDF (nbconvert to HTML, then headless Chrome) when the notebook is newer."""
    import tempfile
    for stem in NOTEBOOKS:
        nb, pdf = NB / f'{stem}.ipynb', NB / f'{stem}.pdf'
        if not pdf.exists() or nb.stat().st_mtime > pdf.stat().st_mtime:
            with tempfile.TemporaryDirectory() as t:
                run('jupyter', 'nbconvert', '--to', 'html', str(nb), '--output-dir', t, '--output', 'nb')
                run('google-chrome', '--headless', '--no-sandbox', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf}', f'file://{t}/nb.html', stdout=subprocess.DEVNULL)


def export_decks():
    for stem in DECKS:
        pptx, pdf = V1 / f'{stem}.pptx', V1 / f'{stem}.pdf'
        if pptx.exists() and (not pdf.exists() or pptx.stat().st_mtime > pdf.stat().st_mtime):
            run('soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(V1), str(pptx),
                stdout=subprocess.DEVNULL)
        if not pdf.exists():
            sys.exit(f'Missing {pdf}')


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    for stem, name in DECKS.items():
        shutil.copy2(V1 / f'{stem}.pdf', OUT / name)
        if (V1 / f'{stem}.R').exists():  # companion R script: Part-N-R-code.R
            shutil.copy2(V1 / f'{stem}.R', OUT / (name.split('-')[0] + '-' + name.split('-')[1] + '-R-code.R'))
    for stem, name in NOTEBOOKS.items():
        for ext in ('ipynb', 'pdf'):
            shutil.copy2(NB / f'{stem}.{ext}', OUT / f'{name}.{ext}')
    shutil.copy2(NB / 'Part 3 Data' / 'Part 3 data.xlsx', OUT / 'Part-3-Data.xlsx')
    for folder, name in PRACTICALS.items():
        src = MAT / 'Practical' / folder / 'students.xlsx'
        with zipfile.ZipFile(OUT / name, 'w', zipfile.ZIP_DEFLATED) as z:
            z.write(src, f'{Path(name).stem}/students.xlsx')
            for stem, r in PRACTICAL_R.get(folder, {}).items():  # R script next to students.xlsx
                z.write(V1 / f'{stem}.R', f'{Path(name).stem}/{r}')
    files = sorted(p for p in EXT.rglob('*') if p.is_file() and p.suffix in {'.ipynb', '.R', '.csv', '.md'})
    with zipfile.ZipFile(OUT / EXT_ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, f'Extended-Applications/{p.relative_to(EXT)}')
    for p in EXT.glob('*'):
        if p.suffix in {'.pdf', '.R'}:
            shutil.copy2(p, OUT / p.name)
    for p in OUT.iterdir():  # never publish answers
        if 'solution' in p.name.lower() or (p.suffix == '.zip' and any(
                'solution' in n.lower() for n in zipfile.ZipFile(p).namelist())):
            sys.exit(f'Refusing to publish solutions: {p}')
    print(f'{len(list(OUT.iterdir()))} downloads in {OUT}')


def commit_and_push(message):
    run('git', 'add', '-A', '.')  # .gitignore keeps decks, solutions and the archive local
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT).returncode:
        run('git', 'commit', '-m', message)
    run('git', 'push', 'origin', 'HEAD:main')


def release():
    run('gh', 'release', 'upload', TAG, *map(str, sorted(OUT.iterdir())), '--clobber', '-R', REPO)
    keep = {p.name for p in OUT.iterdir()}
    names = subprocess.run(['gh', 'release', 'view', TAG, '-R', REPO, '--json', 'assets', '-q', '.assets[].name'],
                           check=True, capture_output=True, text=True).stdout.split()
    for n in names:
        if n not in keep:
            run('gh', 'release', 'delete-asset', TAG, n, '-y', '-R', REPO)


def verify():
    import re
    links = set(re.findall(r'\((https://github\.com/[^)]+/releases/[^)]+)\)', (ROOT / 'README.md').read_text()))
    bad = []
    for url in sorted(links):
        try:
            urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=30)
        except Exception as e:
            bad.append(f'{url}: {e}')
    print(f'{len(links) - len(bad)}/{len(links)} README download links work')
    if bad:
        sys.exit('\n'.join(bad))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('-m', '--message', default='Update course material')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    export_notebooks()
    export_decks()
    build()
    if not a.dry_run:
        commit_and_push(a.message)
        release()
        verify()

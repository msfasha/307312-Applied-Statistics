#!/usr/bin/env python3
"""Publish the clean student-materials repository on github.com.

Some networks block GitHub Pages but not github.com. This script copies the
student-facing outputs of the verified website build into a separate, simply
organised repository, where PDFs, notebooks and R scripts open in the browser:

    https://github.com/msfasha/307312-Applied-Statistics-Materials

It exports each Reveal.js slide deck to PDF, writes the README index, checks
every README link, and replaces the repository's single commit. The repository
is a generated artifact (source history lives in this repository), so a forced
push of one fresh commit keeps it small even though PDFs differ on every build.

    python3 scripts/publish-materials.py            # stage and push
    python3 scripts/publish-materials.py --no-push  # stage only (_build/materials)
"""
from pathlib import Path
import argparse, os, re, shutil, subprocess, tempfile, time

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'_build/website'
OUT = ROOT/'_build/materials'
REPO = 'msfasha/307312-Applied-Statistics-Materials'
WEBSITE = 'https://msfasha.github.io/307312-Applied-Statistics/'

# (folder, lesson notebook name, display title, [(slide deck, file label, display label)])
PARTS = [
    ('Part-1-Introduction-to-R', '01-introduction-to-r', 'Introduction to R', []),
    ('Part-2-Descriptive-Statistics', '02-descriptive-statistics', 'Descriptive statistics', []),
    ('Part-3-Probability-Foundations', '03-probability-foundations', 'Probability foundations',
     [('03-probability-foundations', 'Slides', 'Slides')]),
    ('Part-4-Inference-and-Estimation', '04-statistical-inference-and-estimation',
     'Statistical inference and estimation',
     [('04-1-inference-and-estimation', 'Slides-4.1-Inference-and-estimation', '4.1 Inference and estimation'),
      ('04-2-hypothesis-testing', 'Slides-4.2-Hypothesis-testing', '4.2 Hypothesis testing'),
      ('04-3-regression', 'Slides-4.3-Regression', '4.3 Regression')]),
]
CASES = [('Extended-Cases', 'extended-cases', n) for n in
         ['case-01-springville-herald', 'case-02-oxford-cereal', 'case-03-retail-display',
          'case-04-perfect-parachute', 'case-05-mountain-states-potato', 'case-06-harnswell-quality']]
CASES += [('Extended-Cases/Superstore', 'extended-cases/superstore', n) for n in
          ['practical-01-categorical-business-data', 'practical-02-numerical-business-data',
           'practical-03-association-and-groups']]


def run(*args, cwd=ROOT):
    return subprocess.run(args, cwd=cwd, check=True, text=True, capture_output=True).stdout.strip()


def title(qmd):
    match = re.search(r'^title:\s*"?(.*?)"?\s*$', qmd.read_text(), re.M)
    return match.group(1) if match else qmd.stem


def pdf_pages(pdf):
    if not pdf.exists():
        return 0
    match = re.search(r'Pages:\s+(\d+)', run('pdfinfo', str(pdf)))
    return int(match.group(1)) if match else 0


def export_slides(deck, target):
    """Print a Reveal.js deck to PDF; retry because headless printing is occasionally incomplete."""
    chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
    if not chrome:
        raise RuntimeError('Chrome or Chromium is required to export slide PDFs')
    html = SITE/'slides'/(deck+'.html')
    expected = 1 + len(re.findall(r'^## ', (ROOT/'slides'/(deck+'.qmd')).read_text(), re.M))
    for _ in range(5):
        target.unlink(missing_ok=True)
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        '--virtual-time-budget=40000', '--run-all-compositor-stages-before-draw',
                        f'--print-to-pdf={target}', html.as_uri()+'?print-pdf'],
                       check=False, capture_output=True, timeout=180)
        if pdf_pages(target) == expected:
            return
        time.sleep(2)
    raise RuntimeError(f'{deck}: expected {expected} slide pages, got {pdf_pages(target)} (overflow or failed print)')


def stage():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    rows, case_rows = [], []
    for number, (folder, name, label, decks) in enumerate(PARTS, 1):
        part = OUT/folder
        part.mkdir()
        prefix = f'Part-{number}'
        shutil.copy2(SITE/'pdf'/(name+'.pdf'), part/f'{prefix}-Lecture-notes.pdf')
        shutil.copy2(ROOT/'lessons'/(name+'.ipynb'), part/f'{prefix}-Notebook.ipynb')
        shutil.copy2(SITE/'downloads'/(name+'.R'), part/f'{prefix}-R-code.R')
        slide_links = []
        for deck, file_label, deck_label in decks:
            pdf = f'{prefix}-Slides.pdf' if file_label == 'Slides' else f'Part-{file_label[len("Slides-"):]}-Slides.pdf'
            export_slides(deck, part/pdf)
            slide_links.append(f'[{deck_label}]({folder}/{pdf})' if len(decks) > 1 else f'[Slides]({folder}/{pdf})')
        rows.append(f'| **{number}. {label}** | {"<br>".join(slide_links) or "—"} | '
                    f'[PDF]({folder}/{prefix}-Lecture-notes.pdf) | [Notebook]({folder}/{prefix}-Notebook.ipynb) | '
                    f'[R code]({folder}/{prefix}-R-code.R) |')
    for folder, source, name in CASES:
        target = OUT/folder
        target.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SITE/'pdf'/(name+'.pdf'), target/(name+'.pdf'))
        shutil.copy2(ROOT/source/(name+'.ipynb'), target/(name+'.ipynb'))
        shutil.copy2(SITE/'downloads'/(name+'.R'), target/(name+'.R'))
        case_rows.append(f'| {title(ROOT/source/(name+".qmd"))} | [PDF]({folder}/{name}.pdf) | '
                         f'[Notebook]({folder}/{name}.ipynb) | [R code]({folder}/{name}.R) |')
    downloads = OUT/'Downloads'
    downloads.mkdir()
    for z in ['applied-statistics-positron.zip', 'applied-statistics-pdfs.zip']:
        shutil.copy2(SITE/'downloads'/z, downloads/z)
    shutil.copytree(SITE/'data', OUT/'data')
    source = run('git', 'rev-parse', '--short', 'HEAD')
    readme = f'''# 307312 Applied Statistics: student materials

All course material, organised by part. Click a **PDF** to read it in the browser,
or open a **notebook** to see its R code. Use the download button (↓) at the top
right of a file to save it.

## Course parts

| Part | Slides (for class) | Lecture notes | Notebook | R code |
|:--|:--|:--|:--|:--|
{chr(10).join(rows)}

## Extended cases and applications

| Case | Notes | Notebook | R code |
|:--|:--|:--|:--|
{chr(10).join(case_rows)}

## Downloads

- [Complete course project (ZIP)](Downloads/applied-statistics-positron.zip): every notebook, R script and data file, ready to run.
- [All lecture notes as PDFs (ZIP)](Downloads/applied-statistics-pdfs.zip)
- [Data files](data/): the CSV files used in the course.

## Run the R code on your computer

1. Install R, Quarto and Positron.
2. Download the [complete course project](Downloads/applied-statistics-positron.zip) and extract it.
3. In Positron choose **File > Open Folder** and open the extracted folder (the one containing `data/`).
4. Open a notebook and run its cells from the top.

---

The course website, with interactive slides, is at <{WEBSITE}> (some networks block it).
This repository is generated automatically from the course source (version `{source}`); please do not edit it here.
'''
    (OUT/'README.md').write_text(readme)
    for link in re.findall(r'\]\(([^)]+)\)', readme):
        if not link.startswith('http'):
            assert (OUT/link).exists(), f'README link target missing: {link}'
    print(f'Staged {sum(1 for p in OUT.rglob("*") if p.is_file())} files in {OUT}')
    return source


def push(source):
    with tempfile.TemporaryDirectory(prefix='307312-materials-') as temp:
        repo = Path(temp)/'repo'
        shutil.copytree(OUT, repo)
        run('git', 'init', '-q', '-b', 'main', cwd=repo)
        run('git', 'add', '--all', cwd=repo)
        run('git', '-c', 'user.name=' + run('git', 'config', 'user.name'),
            '-c', 'user.email=' + run('git', 'config', 'user.email'),
            'commit', '-q', '-m', f'Course materials generated from source {source}', cwd=repo)
        run('git', 'remote', 'add', 'origin', f'https://github.com/{REPO}.git', cwd=repo)
        run('git', 'push', '--force', 'origin', 'main', cwd=repo)
    print(f'Materials: https://github.com/{REPO}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--no-push', action='store_true', help='stage in _build/materials without pushing')
    args = parser.parse_args()
    if os.environ.get('GITHUB_ACTIONS') and not args.no_push:
        print('Skipping materials repository: run scripts/publish-materials.py locally to update it.')
    else:
        version = stage()
        if not args.no_push:
            push(version)

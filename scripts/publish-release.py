#!/usr/bin/env python3
"""Attach the student downloads to a GitHub Release of this repository.

Some networks block GitHub Pages but not github.com. README.md links to the files
of one rolling release (tag `materials`), so students can download PDFs, R scripts
and ZIPs from github.com without a second repository and without committing
generated files to git history.

The script copies the student-facing outputs of the verified website build into
one flat folder (release assets cannot have sub-folders), exports each Reveal.js
slide deck to PDF, checks that every release link in README.md names a staged
file, and uploads them with `gh release`. Notebooks are not uploaded: README
links to the committed notebooks, which GitHub renders in the browser.

    python3 scripts/publish-release.py            # stage, check and upload
    python3 scripts/publish-release.py --no-push  # stage and check only (_build/release)

In GitHub Actions, set GH_TOKEN (the workflow passes the built-in token).
"""
from pathlib import Path
import argparse, re, shutil, subprocess, time

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT/'_build/website'
OUT = ROOT/'_build/release'
REPO = 'msfasha/307312-Applied-Statistics'
TAG = 'materials'
RELEASE_LINK = f'https://github.com/{REPO}/releases/latest/download/'

# (lesson name, part number, [(slide deck, asset name)])
PARTS = [
    ('01-introduction-to-r', 1, []),
    ('02-descriptive-statistics', 2,
     [('02-1-data-tables-and-charts', 'Part-2.1-Slides.pdf'), ('02-2-numerical-measures', 'Part-2.2-Slides.pdf')]),
    ('03-probability-foundations', 3, [('03-probability-foundations', 'Part-3-Slides.pdf')]),
    ('04-statistical-inference-and-estimation', 4,
     [('04-1-inference-and-estimation', 'Part-4.1-Slides.pdf'), ('04-2-hypothesis-testing', 'Part-4.2-Slides.pdf'),
      ('04-3-regression', 'Part-4.3-Slides.pdf')]),
]
CASES = ['case-01-springville-herald', 'case-02-oxford-cereal', 'case-03-retail-display',
         'case-04-perfect-parachute', 'case-05-mountain-states-potato', 'case-06-harnswell-quality',
         'practical-01-categorical-business-data', 'practical-02-numerical-business-data',
         'practical-03-association-and-groups']
ZIPS = ['applied-statistics-positron.zip', 'applied-statistics-pdfs.zip']


def run(*args, cwd=ROOT):
    return subprocess.run(args, cwd=cwd, check=True, text=True, capture_output=True).stdout.strip()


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
                        '--window-size=1280,720', '--virtual-time-budget=40000',
                        '--run-all-compositor-stages-before-draw',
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
    for name, number, decks in PARTS:
        shutil.copy2(SITE/'pdf'/(name+'.pdf'), OUT/f'Part-{number}-Lecture-notes.pdf')
        shutil.copy2(SITE/'downloads'/(name+'.R'), OUT/f'Part-{number}-R-code.R')
        for deck, asset in decks:
            export_slides(deck, OUT/asset)
    for name in CASES:
        shutil.copy2(SITE/'pdf'/(name+'.pdf'), OUT/(name+'.pdf'))
        shutil.copy2(SITE/'downloads'/(name+'.R'), OUT/(name+'.R'))
    for z in ZIPS:
        shutil.copy2(SITE/'downloads'/z, OUT/z)
    check_readme()
    print(f'Staged {sum(1 for _ in OUT.iterdir())} release files in {OUT}')


def check_readme():
    """Every README link must resolve: release links to a staged file, other repo links to a path in the repo."""
    readme = (ROOT/'README.md').read_text()
    used = set()
    for link in re.findall(r'\]\(([^)\s]+)\)', readme):
        if link.startswith(RELEASE_LINK):
            asset = link[len(RELEASE_LINK):]
            assert (OUT/asset).exists(), f'README release link has no staged file: {asset}'
            used.add(asset)
        elif not re.match(r'(https?:|#|mailto:)', link):
            assert (ROOT/link.split('#')[0]).exists(), f'README link target missing: {link}'
    unlisted = {p.name for p in OUT.iterdir()} - used
    assert not unlisted, f'staged but not linked from README: {sorted(unlisted)}'


def upload():
    source = run('git', 'rev-parse', 'HEAD')
    # The tag marks the source the files were built from; move it before (re)creating the release.
    run('git', 'tag', '-f', TAG, source)
    run('git', 'push', '--force', 'origin', f'refs/tags/{TAG}')
    files = sorted(str(p) for p in OUT.iterdir())
    notes = f'Student downloads, generated from source `{source[:7]}`. Do not edit by hand; see README.md.'
    exists = subprocess.run(['gh', 'release', 'view', TAG, '--repo', REPO], cwd=ROOT, capture_output=True).returncode == 0
    if exists:
        run('gh', 'release', 'upload', TAG, '--repo', REPO, '--clobber', *files)
        run('gh', 'release', 'edit', TAG, '--repo', REPO, '--latest', '--notes', notes)
        names = set(run('gh', 'release', 'view', TAG, '--repo', REPO, '--json', 'assets', '-q', '.assets[].name').split())
        for stale in sorted(names - {Path(f).name for f in files}):
            run('gh', 'release', 'delete-asset', TAG, stale, '--repo', REPO, '--yes')
    else:
        run('gh', 'release', 'create', TAG, '--repo', REPO, '--latest', '--title', 'Student downloads',
            '--notes', notes, *files)
    print(f'Release: https://github.com/{REPO}/releases/tag/{TAG}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--no-push', action='store_true', help='stage and check in _build/release without uploading')
    args = parser.parse_args()
    stage()
    if not args.no_push:
        upload()

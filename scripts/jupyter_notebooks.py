"""Generate R Jupyter notebooks from the approved, canonical Quarto sources.

Quarto performs cell conversion with an explicit R kernelspec. Presentation-only
adaptations make includes, grid tables and manual installation cells readable
without a Quarto renderer. No installed Jupyter R kernel is needed for export.
"""
from pathlib import Path
import argparse
import hashlib
import json
import posixpath
import re
import subprocess
import tempfile
import yaml
from course_documents import DOCUMENTS

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = 'https://msfasha.github.io/307312-Applied-Statistics/'
KERNEL = {'name': 'ir', 'language': 'R', 'display_name': 'R'}
SETUP = '''# Notebook sessions may start in the notebook folder.
# Find the opened course folder so the original data/... paths work unchanged.
.course_root <- normalizePath(getwd(), winslash = "/")
while (!file.exists(file.path(.course_root, "_quarto.yml")) ||
       !dir.exists(file.path(.course_root, "data"))) {
  .course_parent <- dirname(.course_root)
  if (identical(.course_parent, .course_root)) {
    stop("Open the complete course folder containing _quarto.yml and data/.")
  }
  .course_root <- .course_parent
}
setwd(.course_root)
rm(.course_root)
if (exists(".course_parent", inherits = FALSE)) rm(.course_parent)
'''


def cell_text(cell):
    return ''.join(cell['source'])


def expand_includes(name, text, sources, stack=()):
    if name in stack:
        raise ValueError('Circular Quarto include: '+name)
    def include(match):
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), match[1]))
        included = expand_includes(target, sources[target], sources, (*stack, name))
        # Include image/link paths are relative to the included file.
        def rebase(m):
            link = m[1]
            if re.match(r'(?:[a-z]+:|/|#)', link):
                return m[0]
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(target), link))
            return m[0].replace(link, posixpath.relpath(resolved, posixpath.dirname(name)), 1)
        return re.sub(r'(?:\]\(|src=")([^\s"\)]+)', rebase, included)
    return re.sub(r'{{<\s*include\s+([^\s]+)\s*>}}', include, text)


def portable_probability_cell(cell, name):
    """Store illustrations in the notebook and color plain headings with MathJax."""
    import base64
    import html
    import io
    from PIL import Image

    attachments = {}
    def attach(key, mime, data, label):
        attachments[key] = {mime: base64.b64encode(data).decode('ascii')}
        return f'![{label}](attachment:{key})'

    def illustration(match):
        tag = match[0]
        src = re.search(r'\bsrc="([^"]+)"', tag)
        if not src or ':' in src[1]:
            return tag
        path = (ROOT / name).parent / html.unescape(src[1])
        label = re.search(r'(?:data-fig-alt|alt)="([^"]+)"', tag)
        label = html.unescape(label[1]) if label else path.stem
        if path.suffix.lower() == '.svg':
            return attach(path.name, 'image/svg+xml', path.read_bytes(), label)
        with Image.open(path) as img:
            width = re.search(r'\bwidth="(\d+)"', tag)
            limit = int(width[1]) if width else 480
            if 'slide-35-graphic' not in path.name:
                img.thumbnail((limit, 480), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            img.save(buf, format='PNG')
        return attach(path.stem + '.png', 'image/png', buf.getvalue(), label)

    body = re.sub(r'<img\b[^>]*>', illustration, cell_text(cell))
    def heading(match):
        title = match[2]
        if re.fullmatch(r"[\w .,?!()’'–—-]+", title):
            return match[1] + r' $\color{#7a1f3d}{\text{' + title + '}}$'
        return match[0]
    body = re.sub(r'^(#{1,6}) <span style="color:#7a1f3d">(.+?)</span>$',
                  heading, body, flags=re.M)
    cell['source'] = body.splitlines(True)
    if attachments:
        cell['attachments'] = attachments


def notebook(name, sources):
    original = sources[name]
    match = re.match(r'\A---\n(.*?)\n---\n', original, re.S)
    if not match:
        raise ValueError('Missing YAML header: '+name)
    config = yaml.safe_load(match[1])
    body = expand_includes(name, original[match.end():], sources)
    # Split the canonical source directly. `quarto convert` treats the course's
    # many text-only `.source-slide` Divs as presentation content and drops some
    # of them from notebooks. Converting each Markdown section separately keeps
    # every slide while still letting Pandoc normalize tables and math.
    chunks = list(re.finditer(r'^(`{3,})\{r\}\s*\n(.*?)^\1\s*$', body, re.M | re.S))
    if not chunks and re.search(r'^```\{r', body, re.M):
        raise ValueError('Unrecognized R cell fence: '+name)

    def markdown_cell(source):
        # Quarto fenced Divs only group/style slides. Flatten their wrappers for
        # Jupyter but retain all enclosed teaching text and images.
        source = re.sub(r'^:{3,}[^\n]*\n?', '', source, flags=re.M)
        source = re.sub(r'^<!--.*?-->\s*$', '', source, flags=re.M | re.S)
        if not source.strip():
            return None
        converted = subprocess.run(
            ['quarto', 'pandoc', '--from=markdown', '--to=gfm+tex_math_dollars', '--wrap=none'],
            input=source, text=True, capture_output=True, check=True).stdout
        # Jupyter renders display equations inside dollar delimiters.
        converted = re.sub(r'^``` *math\n(.*?)\n```$', 
                           lambda m: '\n$$\n' + m[1] + '\n$$\n', converted,
                           flags=re.M | re.S)
        converted = re.sub(r'^(#{1,6}) (.+)$',
                           r'\1 <span style="color:#7a1f3d">\2</span>',
                           converted, flags=re.M)
        def size_figure(match):
            tag = match[0]
            width = re.search(r'\bwidth="(\d+)(?:px)?"', tag)
            percent = re.search(r'width:\s*([\d.]+)%', tag)
            pixels = min(480, int(width[1])) if width else 480
            if percent:
                pixels = min(pixels, round(7 * float(percent[1])))
            tag = re.sub(r'\swidth="[^"]*"|\sheight="[^"]*"', '', tag)
            tag = re.sub(r'width:\s*[\d.]+%', f'width:{pixels}px', tag)
            return re.sub(r'^<(img|svg)\b', rf'<\1 width="{pixels}"', tag)

        converted = re.sub(r'<(?:img|svg)\b[^>]*>', size_figure, converted)
        if not converted.strip():
            return None
        # Teaching navigation opens the published material rather than
        # attempting to open non-existent local HTML beside the notebook.
        def link(m):
            target = m[1]
            if re.match(r'(?:[a-z]+:|/|#)', target):
                return m[0]
            path, sep, fragment = target.partition('#')
            if not path.endswith(('.qmd', '.html')):
                return m[0]
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
            if resolved.endswith('.qmd'):
                resolved = resolved[:-4]+'.html'
            return ']('+PUBLIC+resolved+(sep+fragment if sep else '')+')'
        converted = re.sub(r'\]\(([^\s)]+)\)', link, converted)
        return dict(cell_type='markdown', metadata={}, source=converted.splitlines(True))

    cells = []
    cursor = 0
    expected = []
    for match in chunks:
        cell = markdown_cell(body[cursor:match.start()])
        if cell:
            cells.append(cell)
        code = match[2]
        expected.append(code)
        cells.append(dict(cell_type='code', metadata={}, source=code.splitlines(True),
                          execution_count=None, outputs=[]))
        cursor = match.end()
    cell = markdown_cell(body[cursor:])
    if cell:
        cells.append(cell)

    # Keep presentation YAML out of students' reading cells.
    title = config.get('title', Path(name).stem)
    intro = (f'# <span style="color:#7a1f3d">{title}</span>\n\n' 
             'R Jupyter version of the course material. Select an **R** kernel in Positron '
             'and run cells from top to bottom, starting with the setup cell. '
             'Keep the complete course folder, data and images together.\n\n'
             'Generated from the matching QMD; make teaching edits in the QMD and regenerate. '
             'The published HTML/PDF retains the full course styling.\n')
    cells = [dict(cell_type='markdown', metadata={}, source=intro.splitlines(True)),
             dict(cell_type='code', metadata={'tags': ['course-root-setup']},
                  source=SETUP.splitlines(True), execution_count=None, outputs=[]), *cells]
    if Path(name).stem == '03-probability-foundations':
        for cell in cells:
            if cell['cell_type'] == 'markdown':
                portable_probability_cell(cell, name)
    actual = []
    for i, cell in enumerate(cells):
        if cell['cell_type'] == 'code':
            if 'course-root-setup' in cell['metadata'].get('tags', []):
                continue
            code = cell_text(cell)
            stripped = lambda s: re.sub(r'^#\|[^\n]*\n?', '', s, flags=re.M).strip()
            if stripped(code) != stripped(expected[len(actual)]):
                raise ValueError('Markdown conversion changed teaching code: '+name)
            actual.append(code)
            cell['metadata']['course_source_cell'] = len(actual)
            if re.search(r'^#\|\s*eval:\s*false\s*$', code, re.M):
                # Jupyter Run All does not honour knitr's eval:false.
                cells[i] = dict(cell_type='markdown', metadata=cell['metadata'], source=(
                    '**Manual setup — run once in the R Console if needed.** '
                    'Run this in the R Console only if needed.\n\n```r\n'+code+'```\n').splitlines(True))
    if actual != expected:
        raise ValueError('Missing teaching cells: '+name)
    # Every source heading must survive conversion. This catches missing
    # text-only slides even when all executable R chunks are present.
    source_headings = [re.sub(r'\s+\{[^}]*\}$', '', h) for h in
                       re.findall(r'^#{1,6}\s+(.+?)\s*$', body, re.M)]
    normalize_heading = lambda s: re.sub(r'\W+', '', s.casefold())
    notebook_text = normalize_heading('\n'.join(cell_text(c) for c in cells))
    missing = [heading for heading in source_headings
               if normalize_heading(heading) not in notebook_text]
    if missing:
        raise ValueError(f'Missing source headings in {name}: '+', '.join(missing[:5]))
    result = {'cells': cells, 'nbformat': 4, 'nbformat_minor': 5}
    for i, cell in enumerate(result['cells']):
        cell['id'] = f'course-{i:03d}'
    result['metadata'] = {
        'kernelspec': KERNEL,
        'language_info': {'name': 'R', 'file_extension': '.r', 'mimetype': 'text/x-r-source'},
        'course': {'source': name, 'source_sha256': hashlib.sha256(original.encode()).hexdigest(),
                   'teaching_cells': len(expected), 'generator': 'scripts/jupyter_notebooks.py'},
    }
    validate_notebook(result)
    return result


def validate_notebook(result):
    assert result['metadata']['kernelspec'] == KERNEL
    assert result['nbformat'] == 4 and result['nbformat_minor'] == 5
    teaching = [c for c in result['cells'] if 'course_source_cell' in c['metadata']]
    assert len(teaching) == result['metadata']['course']['teaching_cells']
    assert [c['metadata']['course_source_cell'] for c in teaching] == list(range(1, len(teaching)+1))
    assert len({c['id'] for c in result['cells']}) == len(result['cells'])
    for c in result['cells']:
        if c['cell_type'] == 'code':
            assert c['execution_count'] is None and c['outputs'] == []
        assert '{{< include' not in cell_text(c)


def serialize(result):
    return json.dumps(result, ensure_ascii=False, indent=1)+'\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check generated files without writing.')
    args = parser.parse_args()
    from student_project import project_files
    sources = {n: (ROOT/n).read_text() for n in project_files() if n.endswith('.qmd')}
    for folder, stem in DOCUMENTS:
        name = f'{folder}/{stem}.qmd'
        content = serialize(notebook(name, sources))
        output = ROOT/Path(name).with_suffix('.ipynb')
        if args.check:
            if not output.exists() or output.read_text() != content:
                raise RuntimeError('Stale Jupyter notebook; run python3 scripts/jupyter_notebooks.py: '+name)
        else:
            output.write_text(content)
        print(('Checked ' if args.check else 'Generated ')+str(output.relative_to(ROOT)), flush=True)


if __name__ == '__main__':
    main()

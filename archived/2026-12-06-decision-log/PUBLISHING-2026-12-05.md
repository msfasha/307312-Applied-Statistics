# Course builds and publication

Students use <https://msfasha.github.io/307312-Applied-Statistics/>.

## One source for each part

The user authorized a four-part course on 20 November 2026. Quarto is the
canonical editable source. Fixed requirement (22 November 2026): QMD, HTML, PDF,
plain R and IPYNB must always stay synchronized. Never edit generated teaching
copies independently or release a mixture of current and stale formats.

- Part 1: `lessons/01-introduction-to-r.qmd`.
- Part 2: `lessons/02-descriptive-statistics.qmd`, including 20 R examples.
- Part 3: `lessons/03-probability-foundations.qmd`: events, random variables and distributions.
- Part 4: `lessons/04-statistical-inference-and-estimation.qmd`: inference, sampling distributions, SE, CLT, point/interval estimation, hypothesis testing and regression.
- Six numbered extended cases and three Superstore applications remain separate.

Parts 3–4 retain every one of the 141 historical teaching positions once and all
38 explained R examples (36 original, plus the added CLT and exponential examples). The authorized reordered sequence lives in the instructor
manifest; sampling distributions, SE and CLT precede confidence intervals.

`scripts/course_documents.py` lists thirteen canonical notebook/PDF pairs. Both
bundles contain each document once. All thirteen notebooks are runnable; the Part
3 and Part 4 Quarto copies in the student ZIP must match their canonical sources
byte-for-byte. All thirteen plain `.R` downloads and R-kernel `.ipynb` notebooks
are exported reproducibly from the QMDs; the old combined inference file is not
regenerated. Each student ZIP contains thirteen QMDs, thirteen IPYNBs and thirteen
plain-R scripts (plus the required shared R helper).

Original PPTX/PDF reference decks remain unchanged under `sources/slides/`.
Original source errors and interpretation limits remain documented in `instructor/`;
preservation does not mean that every historical claim is validated. Non-software
Parts 3–4 slide bodies are guarded by an instructor content manifest. The raw original
reference files are not public student downloads.

## Build and validate locally

```sh
python3 scripts/build-course.py
```

This regenerates all thirteen IPYNBs, checks the R examples, rebuilds the complete website, prints all thirteen PDFs
from executed HTML, packages both student bundles and validates pages, links,
slide positions, data, source equality and exclusions. It never pushes/publishes.
The builder records teaching-source fingerprints. `--skip-render` rejects a
changed source set, and a source change during a build invalidates that build.

To refresh/check only the committed notebook exports:

```sh
python3 scripts/jupyter_notebooks.py
python3 scripts/jupyter_notebooks.py --check
```

- `_build/website/` is the generated site.
- `scripts/check-inferential.py` checks all 141 historical positions across Parts 3–4,
  preserved non-software text and all 38 explained R cells/results.
- `scripts/sync-descriptive-r-references.py --check` checks the 20 executable
  examples in the combined Part 2 notebook.
- `scripts/check-course.py` checks all thirteen notebooks, pinned data,
  project-root imports and teaching results.
- Validate a fresh extraction of the Positron ZIP by running `quarto render`.

R, Quarto, Chrome/Chromium and the documented R packages are required. MASS is
used by the original distribution-fitting example. PDFs preserve the HTML
figures, diagrams, formulas and calculated results; inspect representative pages.

## Student folder workflow

Open the extracted top-level folder containing `_quarto.yml`, `data/` and
`.vscode/` in Positron with File > Open Folder. Keep the R Console at this root.
`quarto.inlineOutput.enabled` is false, so interactive chunks use that Console
and fixed `data/...` CSV paths. Do not introduce notebook-relative data imports.
There is no RStudio project-file requirement.

For IPYNB files, select an R kernel and run from the top. Their first code cell
sets the course-root working directory, preserving the same fixed CSV paths.
Manual installation examples are Markdown cells so Run All does not install
packages. Teaching includes are expanded; full Petra styling stays in HTML/PDF.

The shared Petra theme is `assets/petra-theme.md`, synchronized with
`../petra_theme/petra_theme.md`. Use the shared burgundy headings, neutral teaching
surfaces, centred figures and consistent meaningful analytical colours.

## Presentation slides

`slides/` holds short Reveal.js decks for presenting in class: Part 2 in two decks
(`02-1-data-tables-and-charts.qmd`, `02-2-numerical-measures.qmd`), Part 3
(`03-probability-foundations.qmd`) and Part 4 in three decks (`04-1-inference-and-estimation.qmd`,
`04-2-hypothesis-testing.qmd`, `04-3-regression.qmd`). Each is a hand-written
companion to its lecture notes, not a generated copy, so it is exempt from the QMD/HTML/PDF/R/IPYNB synchronization rule
and the decks are not in the student ZIP or PDF bundle. When the lecture notes change
a fact, number or notation that a deck also shows, update the deck by hand. Deck R
chunks run during the website render and read data from `data/`. Check every slide
for overflow after editing: print with `?print-pdf` in headless Chrome and inspect.

For each probability model, open with a relevant business case, teach the model
and its distribution properties, then show its R example on a later, dedicated
slide. Use the same case-first structure for the broad descriptive and inferential
topics. Keep R code on separate slides after the related theory throughout all six
classroom decks; allow slide counts to grow as needed. The canonical lecture notes
follow the same order, and their notebook exports are regenerated from those QMDs.

## Student downloads (GitHub Release, for networks that block GitHub Pages)

Some university networks block `msfasha.github.io` but not github.com. `README.md` is the
student front door: tables of links to every PDF, R script and ZIP, plus the notebooks
(linked from the repository, where GitHub renders them). The downloadable files are
attached to one rolling release, tag `materials`, and the README links use
`releases/latest/download/<file>`. There is no second repository and no generated file in git.

`scripts/publish-release.py` copies the verified build outputs into one flat folder
(`_build/release`), exports each slide deck to PDF (it rejects a deck whose page count differs
from its slide count), checks that every release link in `README.md` names a staged file and
that every staged file is linked, then uploads with `gh release` and moves the tag to the
source commit. `publish-course.py` runs it after the website, so both stay in step. The
GitHub Actions workflow runs it with the built-in token (`GH_TOKEN`); locally it needs `gh auth login`.

- The README "For students" tables are generated between the `STUDENT-LINKS` markers. After adding or renaming a
  downloadable file, edit `PARTS`, `CASES`, `ZIPS` (and the title/label maps) in the script, run
  `python3 scripts/publish-release.py --write-readme` and commit the README. The workflow fails on a stale
  table. `--no-push` stages and checks without uploading.
- Keep "latest" on this release: it is the only release, and the script passes `--latest`.
- Slide export needs Chrome with `--window-size=1280,720`; without it Chrome 158 laid the deck out narrow.

## Downloads

Each part landing page has one resource line, formats side by side (HTML · PDF · R code), the same layout as the 307307 GenAI site; each part also offers
a plain `.R` script exported from its executable notebook cells. All thirteen
plain-R scripts and both notebook formats are included in the student project.

The student project is `downloads/applied-statistics-positron.zip`; the PDF bundle
is `downloads/applied-statistics-pdfs.zip`. Only the thirteen canonical PDFs and
current download names are generated. Superseded entry pages, redirects and
duplicate downloads have been removed. Old external bookmarks may no longer work.
Refresh the home-page cache query when changing the download.

## Data and exclusions

Publish only the explicit CSV/guide allowlist in `_quarto.yml`: the historical R
introduction data, supplied descriptive teaching data, six original inferential
teaching CSVs, and approved business/extended-case data. Keep the historical
2014–2017 tutorial Superstore separate from the pinned US 2023–2025 business data.

Student packages include required images, the editable Part 2 fragments, the
shared R helper, theme specification and Positron settings. Exclude books,
publisher workbooks, original measurement workbooks, source decks, instructor
notes/solutions/provenance, archives, unused drafts and build caches. Original
source workbooks remain unchanged and local-only. No additional raw observations,
collection dates or causal assignments may be invented.

## Commit, publish and verify

The user explicitly requested consolidation and updating the website and student
downloads. Commit and push the scoped source changes to `main`, then run:

```sh
python3 scripts/publish-course.py
python3 scripts/verify-live-course.py
```

The publisher calls the local builder, records the source revision, and pushes a
normal generated-site commit to `gh-pages`; it never force-pushes. `--skip-render`
is only for a fully completed, checked HTML build and still refreshes downloads.
Use a full build after structural changes. A source push alone is not publication.

If a local environment cannot run Chrome or publish through Git, the
`.github/workflows/publish-course.yml` workflow runs the same publisher on a
GitHub-hosted runner. It supports manual dispatch and runs when that workflow
file changes on `main`; ordinary source pushes do not automatically publish.
Its second job verifies every deployed byte against the saved build artifact.
When the publisher uses GitHub's automatic workflow token, GitHub Pages may not
start a branch deployment. In that case, use an authenticated GitHub connection
to add a normal empty commit to the generated `gh-pages` tree after the build
job finishes. The build log records its exact publication commit and tree for
this purpose. Do not change any generated teaching/download bytes.

The live verifier checks the deployed source revision and actual bytes of all
canonical pages/PDFs, data, source downloads and both bundles.
It writes `_build/extended-review/live-verification.json`. Confirm each Part page
has one resource line (`Name: HTML · PDF · R code (.R)`) and that the ZIP has one notebook per part.

## Editing in Positron

Parts 2–4 use native Markdown for teaching prose and source tables, so the
Visual Editor can show editable text instead of raw `<div>`/`<p>` blocks. Diagram
HTML/SVG remains where its layout requires it. Custom Petra styling appears in
the rendered preview. `scripts/native_source_markdown.py` checks this convention;
its one-time conversion report is local instructor material. Parts 3–4 keep the
historical body checksums and a separate guard for the native-format equivalent.
Part 1 plot setup uses boolean `echo: false` in separate hidden chunks, avoiding
the invalid `echo: !expr -1` option while retaining visible chart code.

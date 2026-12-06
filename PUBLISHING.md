# How 307312 Applied Statistics for Business is built and published

## To publish: one command

```sh
python3 scripts/publish.py -m "Describe the change"
```

Run it from the course folder on branch `main`. This is the standard way to publish. It brings
`main` up to date, exports the PowerPoint decks to PDF, builds and checks every format,
refreshes the README links, commits and pushes, deploys the website and the GitHub Release,
and checks the live files. Untracked files are listed, never added automatically.
`--no-deploy` stops after the push. The steps it runs are described below.

Students reach the course in two ways:

- The **README** of this repository, whose tables link to files attached to the GitHub Release
  tagged `materials`. This works on the university network.
- The **course website** <https://msfasha.github.io/307312-Applied-Statistics/> (GitHub Pages).
  GitHub Pages is blocked on the university network; moving the website to another host is an open decision.

A release is complete when the approved source is on `main`, the publish workflow has passed,
and the README links and website serve that revision.

## What the editable source is

The course has two kinds of material. Edit only the source; everything else is generated.

| Part | Source you edit | What students get |
| --- | --- | --- |
| 1 Introduction to R | `lessons/01-introduction-to-r.qmd` | HTML, PDF, `.R`, `.ipynb` |
| 2 Descriptive statistics | `lessons/02-descriptive-statistics.qmd`, class decks `slides/02-*.qmd` | HTML, PDF, `.R`, `.ipynb`, slide PDFs |
| 3 Probability distributions | PowerPoint deck + companion R script, in `decks/probability-distributions/` | slide PDF, `.R` |
| 4.1 Introduction to estimation | PowerPoint deck + companion R script, in `decks/estimation/` | slide PDF, `.R` |
| 4.2 Hypothesis testing, 4.3 Regression | `slides/04-2-*.qmd`, `slides/04-3-*.qmd` | slide PDF, `.R` exported from the slide chunks |
| Extended cases | `extended-cases/**/*.qmd` | HTML, PDF, `.R`, `.ipynb` |

The list of Quarto documents and PowerPoint decks lives in `scripts/course_documents.py`
(`DOCUMENTS` and `DECKS`). Every script reads it.

### PowerPoint decks (Parts 3 and 4.1, and 4.2 and 4.3 when converted)

Put the newest `.pptx` and its companion `.R` in `decks/pptx/`. Git ignores that folder,
so the `.pptx` never reaches GitHub. `scripts/deck_sources.py` (run by `publish.py`) picks
the newest file for each deck by its name prefix and highest `vN`, and writes two public files:

```
decks/<topic>/<topic>.pdf   exported with LibreOffice; must have one page per visible slide
decks/<topic>/<topic>.R     the companion script, with "RStudio" replaced by "Positron"
```

- The prefixes (`Part 2.1 - `, `Part 2.2 - `) are set in `DECKS` in `scripts/course_documents.py`.
- Check the exported PDF once after a big layout change: LibreOffice can shift fonts.
- Every R box on a slide is labelled "R 2.x.y", and the script has a header with the same label.
- The companion scripts include the practice answers; the user chose to publish them (6 December 2026).
- Scripts use base R plus packages the workflow installs. A new package must be added to
  `.github/workflows/publish-course.yml`, the README install line and the student ZIP README.

To add a deck (for example 4.2 Hypothesis testing):

1. Put the `.pptx` and `.R` in `decks/pptx/`.
2. Add a line to `DECKS` in `scripts/course_documents.py`: topic folder, course part, title, file prefix.
3. Add the two files to `resources:` in `_quarto.yml`, link them from `course/part-N.qmd`,
   and replace the part's row in `PARTS` in `scripts/publish-release.py` with `'pptx:<topic>'`.
4. Retire the Quarto material it replaces (for 4.2 or 4.3: remove the deck from `SLIDE_R`
   in `course_documents.py` and move `slides/04-x-*.qmd` into `archived/<date>-.../`).
5. Run `python3 scripts/deck_sources.py`, then `python3 scripts/build-course.py`.

### Quarto lessons

One `.qmd` per part or case is the only editable copy. HTML, PDF, plain `.R` and R-kernel
`.ipynb` are generated from it and must always match. After editing a `.qmd`:

```sh
python3 scripts/jupyter_notebooks.py          # regenerate the committed notebooks
python3 scripts/jupyter_notebooks.py --check
```

Commit the `.qmd` and its `.ipynb` together. If a fact also appears in a class deck under
`slides/`, update the deck by hand. Keep teaching code, comments and project-root `data/...`
paths. Notebooks and R scripts run from the course root in Positron.

## Build and check locally

```sh
python3 scripts/build-course.py
```

This regenerates notebooks, runs every R example and both deck scripts, renders the website,
prints the lesson PDFs, checks each deck PDF has one page per slide, packages both student ZIPs,
and validates links, data and exclusions. It never pushes or publishes.

Requirements: R with knitr, rmarkdown, dplyr, ggplot2, readr, tidyr, zoo, e1071, MASS and
fitdistrplus; Quarto 1.11; Chrome; LibreOffice; poppler-utils; Ghostscript; Python 3 with PyYAML;
an authenticated GitHub CLI (`gh auth login`) for publishing.

## Publishing from GitHub Actions instead

`scripts/publish.py` deploys from your machine. The workflow is the alternative when this
machine cannot build:

1. Commit the source changes by path (`git add -- <files>`), check `git diff --cached --stat`,
   and push to `main` (or merge the reviewed pull request).
2. Open the [publish workflow](https://github.com/msfasha/307312-Applied-Statistics/actions/workflows/publish-course.yml),
   choose **Run workflow** on `main`. A push alone does not publish.
3. The **publish** job builds everything, pushes the website to `gh-pages` and updates the
   `materials` Release. The **verify** job compares the live files with the build.
4. Open the README on GitHub, download a deck PDF, its R script and the course ZIP, and check them.

If **verify** reports an old revision, GitHub Pages did not deploy the workflow's `gh-pages`
push. Add an empty commit to the `gh-pages` tree named in the build log and rerun **verify**.

The workflow cannot export decks: commit the deck PDFs first (`publish.py --no-deploy` does).

## What students download

- Per part: slide PDFs, lecture-note PDFs and `.R` scripts, linked from the README and the website.
- `applied-statistics-positron.zip`: the 12 Quarto notebooks with their `.ipynb` and `.R`
  exports, both deck R scripts, the data, images and Positron settings.
- `applied-statistics-pdfs.zip`: the 12 lecture-note PDFs and the deck PDFs.

## Never publish

Books, publisher workbooks, original student measurement files, `.pptx` files, instructor
notes and solutions (the deck R scripts' practice answers are the one approved exception), `sources/` reference decks, `archived/`, drafts and build caches.
Only the data files listed under `resources:` in `_quarto.yml` are published.

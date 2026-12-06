# 307312 Applied Statistics for Business: standing rules

Current rules only. The dated decisions from 1 November to 5 December 2026 are in
`archived/2026-12-06-decision-log/`; they are history, not instructions to restore.
How to build and publish is in `PUBLISHING.md`.

## Course

- 307312 Applied Statistics for Business (University of Petra), introductory level, taught in R with Positron.
- Part 1 Introduction to R and Part 2 Descriptive statistics are Quarto lessons.
- Part 3 Probability distributions and Part 4.1 Introduction to estimation are PowerPoint decks
  with companion R scripts (user decision, 6 December 2026).
- Part 4 is three sub-parts, 4.1 Estimation, 4.2 Hypothesis testing and 4.3 Regression, each
  with one slides PDF and one R script, on the website and in the README (user, 6 December 2026).
  4.2 and 4.3 are the Reveal decks `slides/04-2`, `slides/04-3`; their R scripts are exported
  from the slide chunks (`SLIDE_R`). They may later become PowerPoint decks like 4.1. The
  combined Part 4 lecture notes are archived in `archived/2026-12-06-part-4-split/`.
- Deck examples use the Ma'roof Coffee case only, without duplicate examples (user, 6 December 2026).
- Nine extended business cases live under `extended-cases/`.
- The source of truth for which documents and decks exist is `scripts/course_documents.py`.

## Sources and formats

- Quarto lessons: the `.qmd` is the only editable copy. HTML, PDF, plain `.R` and R-kernel
  `.ipynb` are generated and must match; commit each `.ipynb` with its `.qmd`.
- PowerPoint decks: the user edits the `.pptx` and companion `.R`; new versions go into
  `decks/pptx/` (ignored by Git), and `publish.py` exports the PDF and copies the script.
  Students get the PDF and the `.R`, which keeps its practice answers (user choice).
  Never commit a `.pptx`. "R 2.x.y" labels on slides must match the script headers.
- The running deck case is Ma'roof Coffee; its numbers are illustrative, not company data.
  Do not present unverified facts about the real company as established.
- Keep original reference decks in `sources/slides/` unchanged. Retired material moves to
  `archived/<date>-<reason>/`; do not restore it automatically.
- The course title is "307312 Applied Statistics for Business" everywhere. 307102 is only the
  number of the original reference decks in `sources/`.

## Accuracy

- Keep statistical statements accurate. Flag substantive source errors to the user before
  changing teaching material; record them under `instructor/`.
- Do not invent data, collection dates, units or causal designs. Keep source attribution.
- Superstore is fictitious. The COLA source describes random assignment, not random sampling.
  Regression inference is conditional on the model and sampling assumptions.

## Code and data

- Students open the top-level course folder in Positron (File > Open Folder) and run code from
  that root with fixed `data/...` paths. `.vscode/settings.json` keeps inline output off.
- All working CSVs live in `data/`. Only the files under `resources:` in `_quarto.yml` are
  published or packaged.
- Explain every R function and argument before students use it; prefer named arguments.

## Style

- Petra burgundy theme (`assets/petra-theme.md`, shared with `../petra_theme/`): burgundy
  headings and links, neutral gray diagrams and tables, centred figures.
- Short, slide-like bullet points in practicals and cases. Student-facing text presents the
  business context directly; authoring notes stay in `instructor/`.

## Publishing

- When the user asks to publish, run `python3 scripts/publish.py -m "<what changed>"` from
  branch `main`. It exports the decks, builds, commits, pushes, deploys and verifies.
  This is the user's standard procedure (6 December 2026); the request to publish is the approval.
- Details are in `PUBLISHING.md`. A Git push alone does not publish.
- Never publish a mix of current and stale formats.
- Keep `books/`, publisher workbooks, original student measurements, `.pptx` files, instructor
  notes and solutions (except the deck scripts' practice answers), and drafts out of the
  repository's public outputs.

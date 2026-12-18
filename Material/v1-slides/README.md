# Version 1: Slides (ACTIVE this semester)

**Status: live. This is what the current class is taught and published from. Do not rename or restructure it without asking.**

Three PowerPoint decks, one per part, each with an R slide after the Excel example.

| Part | Deck (PDF; .pptx kept local) | Companion R script | Practical (in `Practical/` here) |
|:--|:--|:--|:--|
| 1. Descriptive Statistics | `Part 1 Descriptive Statistics.pdf` | `.R` | Practical 1 |
| 2. Probability Distributions | `Part 2 - Introduction to Probability Distributions.pdf` | `.R` | none |
| 3. Inferential Statistics (estimation + hypothesis tests) | `Part 3 - Introduction to Inferential Statistics.pdf` | none | Practical 2 |

- `Practical/` holds the two Excel practicals (`students.xlsx` is published as a ZIP; `students - solutions.xlsx` stays local, git-ignored). v2 Part 1 also uses Practical 1's `students.xlsx`, through the published ZIP.
- `.txt` files are the plain-text outlines of the decks.
- `original inferential/` is the legacy deck set (Parts 2.1 to 2.4, including linear regression) from before the unified template. Local only (git-ignored); the source for Part 3.
- Regression has no slide deck here; it exists only as a notebook in v2 (Part 4).

## Published as
GitHub Release `materials`, "Slides version" table in the root `README.md` (names like `Part-1-Descriptive-Statistics.pdf`, `Part-1-R-code.R`). Built by `python3 scripts/publish.py`.

## Relation to the other versions
- v2 (`../v2-notebooks/`) is the same material as notebooks (plus Part 4 regression).
- v3 (`../v3-revamp/`) is the restructured course following Professor Leonard's eight-lecture flow; notebooks only.

## When this version is dropped
Move this folder to `archive/` (and the "Slides version" table out of the root README); stop `scripts/publish.py` exporting `DECKS`.

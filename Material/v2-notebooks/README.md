# Version 2: Notebooks (same material as v1, candidate for next semester)

**Status: complete and published, but not the version being taught this semester.**

The v1 content as R notebooks: text, examples and runnable R code in one `.ipynb` (R kernel), each with a PDF copy. Same order and scope as v1, plus a Part 4 on regression that v1 has no deck for.

| Part | Notebook | Data |
|:--|:--|:--|
| 1. Descriptive Statistics | `Part 1 - Descriptive Statistics.ipynb` | `students.xlsx` from Practical 1 (file lives in `../v1-slides/Practical/`; students get it from the Practical 1 ZIP) |
| 2. Probability Distributions | `Part 2 - Introduction to Probability Distributions.ipynb` | none |
| 3. Estimation and Hypothesis Testing | `Part 3 - Introduction to Inferential Statistics.ipynb` | `Part 3 Data/Part 3 data.xlsx` |
| 4. Linear Regression and its Assumptions | `Part 4 - Introduction to Linear Regression.ipynb` | none |

Notebooks read their Excel file from the working folder (no relative paths).

## Published as
GitHub Release `materials`, "Notebook version" table in the root `README.md` (names like `Notebook-Part-3-Inferential-Statistics.ipynb`). Built by `python3 scripts/publish.py` (PDFs via nbconvert + headless Chrome).

## Known weak spots (motivation for v3)
Part 3 is one 95-cell notebook covering estimation and every test; many hypothesis-test examples repeat the delivery-time scenario for known and unknown variance. Chi-squared (independence only), one- and two-way ANOVA and proportion tests are all squeezed into the same notebook, so each gets thin coverage. Not covered at all: variance tests, chi-squared goodness of fit, post-hoc tests, Bayesian inference and forecasting.

## When this version is dropped
Move to `archive/`; remove the "Notebook version" table from the root README and `NOTEBOOKS` from `scripts/publish.py`.

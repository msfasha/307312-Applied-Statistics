# Version 3: Revamp (COMPLETE DRAFT, notebooks only, awaiting instructor review)

**Status: all 10 notebooks are drafted, run top to bottom in the R kernel without errors, and have PDF copies. Published 2026-12-19 as `v3-Part-N-...` release assets (`python3 scripts/publish.py --with-v3`); the student table is in the root `README.md`.**

A restructured course, notebook-only (no slide decks), following the eight-lecture flow of Professor Leonard's course ("Inside this course"): one test family per lecture, each moving from the business question to the test to the interpretation. Parts 1 and 2 are kept as foundations but revamped and shortened.

## Planned structure

| v3 Part | Topic | Built from |
|:--|:--|:--|
| 1 | Descriptive Statistics | v2 Part 1, trimmed |
| 2 | Probability Distributions and Normality (simulate-and-see; assumption toolkit) | v2 Part 2 |
| 3 | Hypothesis Testing, Significance and Power (his lecture 01) | v2 Part 3 |
| 4 | Testing Means and Variances; Sample Size (02) | v2 Part 3 |
| 5 | Comparing Two Means (03) | v2 Part 3 |
| 6 | Comparing Proportions and Variances (04) | v2 Part 3 (proportions) + new variance tests |
| 7 | Chi-Squared Tests (05) | v2 Part 3 (independence) + new goodness of fit |
| 8 | One-Way and Two-Way ANOVA (06) | v2 Part 3 + new post-hoc (Tukey); Extended Case 4 |
| 9 | Correlation and Regression (07) | v2 Part 4 |
| 10 | Bayesian Inference and Forecasting (08), full notebook | new; Extended Case 1 |

## Design decisions
- Teach the t-test as the default for means. Known-sigma z is one short aside. R base has no z-test for means (`t.test()` is Welch by default; `var.equal = TRUE` gives pooled), whereas Excel's Data Analysis tool lists z, t-equal and t-unequal separately, so one table maps Excel tool to R call.
- One reusable 5-step template per test (question, hypotheses, test and R call, decision, business sentence); one worked example per test family instead of repeated scenarios.
- Every test checks its assumptions (normality, equal variances, independence, expected counts) with a fallback test; sample size, statistical vs practical significance and power analysis are taught. Different simple examples per topic; effect size next to each p-value.
- Drop: slide decks, Z/T table lookup, duplicate confidence-interval derivations. Sample size is kept (now power-based).

Detailed outline: [OUTLINE.md](OUTLINE.md).

## Progress

All ten parts are drafted (instructor review pending). Each notebook is self-contained, runs in the R kernel, and has a PDF copy.

| v3 Part | File | Cells |
|:--|:--|:--|
| 1 Descriptive Statistics | `Part 1 - Descriptive Statistics.ipynb` | 69 |
| 2 Probability Distributions and Normality | `Part 2 - Probability Distributions and Normality.ipynb` | 39 |
| 3 Hypothesis Testing, Significance and Power | `Part 3 - Hypothesis Testing, Significance and Power.ipynb` | 47 |
| 4 Testing Means and Variances; Sample Size | `Part 4 - Testing Means and Variances; Sample Size.ipynb` | 40 |
| 5 Comparing Two Means | `Part 5 - Comparing Two Means.ipynb` | 42 |
| 6 Comparing Proportions and Variances | `Part 6 - Comparing Proportions and Variances.ipynb` | 42 |
| 7 Chi-Squared Tests | `Part 7 - Chi-Squared Tests.ipynb` | 39 |
| 8 One-Way and Two-Way ANOVA | `Part 8 - One-Way and Two-Way ANOVA.ipynb` | 39 |
| 9 Correlation and Regression | `Part 9 - Correlation and Regression.ipynb` | 76 |
| 10 Bayesian Inference and Forecasting | `Part 10 - Bayesian Inference and Forecasting.ipynb` | 40 |

**Conventions across the notebooks (for agents editing them):** each testing part follows the five steps (hypotheses, assumption check, test, decision with effect size, business sentence); formulas are plain text (the PDF export does not render LaTeX); small example data are typed into the cells or simulated with `set.seed`; Excel-to-R tables are included per topic; `check_normal()` is defined in the setup cell of the parts that use it. Part 1 reads `students.xlsx` from its own folder, falling back to `../v1-slides/Practical/1- Descriptive Statistics - Practical Exercises/`. The notebooks need the packages `readxl`, `car`, `pwr` and (Part 9) `lmtest`. Part 9's assumption section gives each regression assumption a residual plot and a test (RESET, Durbin-Watson, Breusch-Pagan, Shapiro-Wilk, VIF, Cook's distance), a failing example, and a `check_lm()` helper; adapted from the Data Mining (307304) linear regression notebook.

**Still to do before v3 can be taught:** instructor review of each part (republish changes with `python3 scripts/publish.py --with-v3 -m "..."`; a normal publish ignores v3 and never deletes published `v3-` files); decide the v2/v3 switch next semester (then archive the unused version).

## When this version is dropped
Move to `archive/`. If it is chosen, v1 and v2 are archived instead, and `scripts/publish.py` and the root README switch to it (use a `v3-` asset prefix while v1/v2 links are still live).

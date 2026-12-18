# Version 3: Revamp (IN DEVELOPMENT, notebooks only)

**Status: planning. Nothing here is published, and `scripts/publish.py` ignores this folder until the instructor says so.**

A restructured course, notebook-only (no slide decks), following the eight-lecture flow of Professor Leonard's course ("Inside this course"): one test family per lecture, each moving from the business question to the test to the interpretation. Parts 1 and 2 are kept as foundations but revamped and shortened.

## Planned structure

| v3 Part | Topic | Built from |
|:--|:--|:--|
| 1 | Descriptive Statistics | v2 Part 1, trimmed |
| 2 | Probability Distributions (revamped: simulate-and-see) | v2 Part 2 |
| 3 | Hypothesis Testing (his lecture 01) | v2 Part 3 |
| 4 | Testing Means and Variances (02) | v2 Part 3 |
| 5 | Comparing Two Means (03) | v2 Part 3 |
| 6 | Comparing Proportions and Variances (04) | v2 Part 3 |
| 7 | Chi-Squared Tests (05) | new |
| 8 | One-Way and Two-Way ANOVA (06) | new; Extended Case 4 |
| 9 | Correlation and Regression (07) | v2 Part 4 |
| 10 | Bayesian Inference and Forecasting (08) | new; Extended Case 1 |

## Design decisions
- Teach the t-test as the default for means. Known-sigma z is one short aside. R base has no z-test for means (`t.test()` is Welch by default; `var.equal = TRUE` gives pooled), whereas Excel's Data Analysis tool lists z, t-equal and t-unequal separately, so one table maps Excel tool to R call.
- One reusable 5-step template per test (question, hypotheses, test and R call, decision, business sentence); one worked example per test family instead of repeated scenarios.
- One running business dataset across the testing parts; "Your turn" exercise per notebook; effect size next to each p-value.
- Drop: slide decks, Z/T table lookup, duplicate confidence-interval and sample-size derivations.

## Progress
Outline approved; no notebooks written yet. Update this table as parts are completed.

## When this version is dropped
Move to `archive/`. If it is chosen, v1 and v2 are archived instead, and `scripts/publish.py` and the root README switch to it (use a `v3-` asset prefix while v1/v2 links are still live).

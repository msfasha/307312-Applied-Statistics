# v3 Outline (revised after instructor decisions)

> **Status: all ten notebooks drafted** (see `README.md`). This file records the design and the decisions behind it.

Ten notebooks, R kernel, no slide decks. Each: about 25-40 cells, one idea family, about 45-60 minutes of class.

## Decisions (instructor, 2026-12-18)
1. Part 10 (Bayesian and forecasting) is a **full notebook**.
2. **Sample size stays**, together with statistical vs practical significance and **power analysis**.
3. **Assumption checking is introduced for every test**, including a proper treatment of **normality**. All old hypothesis-testing material is revamped around this.
4. Use **different, simple, clear examples per topic** (no single running dataset), so each test's idea is obvious.

## Common design
**Every testing notebook (Parts 3-8) follows the same skeleton:**
1. Business question in one sentence, with a small, clean dataset built or loaded inline.
2. Hypotheses.
3. **Assumption check** (the new step): what the test needs, how to check it in R, what to do if it fails.
4. The test (one R call), with its confidence interval.
5. Decision: p-value, effect size, and what the result means in business terms (statistical vs practical significance).
6. **Power / sample-size note** where relevant (Parts 3-8 each get one short call to the matching `power.*` function).
7. Excel equivalent (tool or function -> R call).
8. "Your turn" exercise and a "Common mistakes" box.

**Assumption toolkit (introduced in Part 2, used from then on):**

| Assumption | How to check in R | If it fails |
|:--|:--|:--|
| Independence / random sample | design question, not a test; checklist in notebook | redesign or paired test |
| Normality | QQ plot (`qqnorm`, `qqline`), histogram, `shapiro.test`; plus the "n large enough" CLT rule of thumb | transform, or use the non-parametric twin below |
| Equal variances | boxplots by group, `var.test` (2 groups), `bartlett.test`, Levene (`car::leveneTest`) | Welch t-test, Welch ANOVA (`oneway.test`) |
| Counts large enough (proportions, chi-squared) | expected counts >= 5, `np >= 10` | exact tests (`binom.test`, `fisher.test`) |
| Outliers | boxplot, standardised residuals | investigate, robust or non-parametric test |

**Non-parametric fallbacks** (Spearman is introduced in Part 1; a short "when assumptions fail" box in each part, not a part of its own): `wilcox.test` (one-sample, paired, two-sample), `kruskal.test`, `fisher.test`, Spearman correlation.

**Z vs t:** Part 3 shows known sigma once (by hand with `pnorm`) and then uses `t.test` throughout. Table: Excel z-Test / t-Test equal / t-Test unequal -> `pnorm` calc / `t.test(var.equal=TRUE)` / `t.test()` (Welch is R's default).

**Confidence intervals** are taught inside each test (the CI is the test's `conf.int`), not as a separate estimation block.

## Parts

| # | Notebook | Content | Example (simple, new where marked) | Source in v2 | New work |
|:--|:--|:--|:--|:--|:--|
| 1 | Descriptive Statistics | data types, **frequency distribution tables (how to build them: count, relative and cumulative frequency, choosing class intervals with `cut()` for numeric data, `table()` / `prop.table()`) and cross-tabs**, central tendency, spread, shape (skewness feeds normality later), charts, association: covariance, Pearson, **and Spearman (rank-based; when to prefer it: outliers, curved-but-steady trends, ordinal data)** | `students.xlsx` (kept) | v2 P1 (frequency tables cells 19-26, correlation 90-99 already exist) | trim by about a third; keep the frequency-table block but make the construction steps explicit; Spearman is new (short, with a scatterplot where Pearson and Spearman disagree) |
| 2 | Probability Distributions and Normality | normal and binomial by simulate-and-see; z-scores; sampling distribution and CLT demo; **what "normal" means, how to check it (QQ plot, Shapiro), why CLT makes it matter less as n grows**; introduce the assumption toolkit | exam scores, coin/defect counts | v2 P2 + CLT/SE simulation from v2 P3 | normality section is new; drop the distribution-fitter cell |
| 3 | Hypothesis Testing, Significance and Power | null/alt, p-value, alpha, Type I/II errors, **statistical vs practical significance**, **power and why it matters**, effect size; one-sample t (two- and one-tail) with assumption check; known-sigma z as one aside; "which test?" table | one clear case: average fill of a cereal box vs the 500 g label | v2 P3 cells 33-48 | power section (`power.t.test`) and significance-vs-importance demo are new; p-value simulation |
| 4 | Testing Means and Variances; Sample Size | CI for a mean, **sample size to estimate a mean and to reach a target power**, one-sample t revisited with normality failing -> Wilcoxon, chi-square test for one variance | machine part length (variance matters) | v2 P3 cells 3-32, 43-50 | variance test and power-based sample size are new; CI block shortened |
| 5 | Comparing Two Means | independent (Welch default, pooled only when justified), paired, CI for the difference, Cohen's d, **checks: normality per group, equal variances, paired vs independent design**, Mann-Whitney / Wilcoxon fallback | two training methods (independent); before/after diet (paired) | v2 P3 cells 51-63 | assumption section, effect size, Welch-vs-pooled demo |
| 6 | Comparing Proportions and Variances | one- and two-sample `prop.test`, F test `var.test`, **conditions: np >= 10, exact test fallback**, `power.prop.test`, why Levene/Welch is safer than the F test | A/B web page conversion (kept, it is clear) | v2 P3 cells 64-74 | variance comparison, conditions check, power |
| 7 | Chi-Squared Tests | goodness of fit, independence, expected-count condition, residuals, Cramer's V, Fisher fallback, `pwr.chisq.test` | die fairness (fit); product preference by age group (independence) | v2 P3 cells 75-81 | goodness of fit, effect size, power |
| 8 | One-Way and Two-Way ANOVA | F logic, **assumptions: normal residuals, equal variances (Levene), independence**; Tukey post-hoc; interaction plot; Kruskal-Wallis fallback; `power.anova.test` | three promotion types on sales; add store region for two-way | v2 P3 cells 82-93 + Extended Case 4 | assumption checks, post-hoc, interaction |
| 9 | Correlation and Regression | correlation as inference (`cor.test` for Pearson and Spearman, choosing between them using the normality/outlier checks), simple and multiple regression, output interpretation, **assumption checks (kept and tied to the toolkit: linearity, residual normality, constant variance, independence, multicollinearity)** | advertising spend vs sales; add price for multiple | v2 P4 | correlation inference section up front (descriptive Spearman/Pearson already taught in Part 1) |
| 10 | Bayesian Inference and Forecasting | Bayes rule with a business example, Beta-binomial updating of a conversion rate (and how it contrasts with a p-value), moving average, exponential smoothing, forecast error (MAPE) | email campaign click rate; monthly demand | Extended Case 1 (forecasting) | almost entirely new; full notebook |

## Depth of the effect size / significance / sample size / power thread (decision: STANDARD)

Built as clearly marked sections so depth can be trimmed or extended later by deleting or adding sections.

| Level | What it contains | Where | Size |
|:--|:--|:--|:--|
| Minimal | "Significant is not the same as important" box, Cohen's d, one `power.t.test` call | Part 3 | about 3 cells |
| **Standard (chosen)** | Part 3: full section with the 20,000-box demo (tiny effect, tiny p), the 25-box power example (power 67%), a simulation of power as "how often the test catches a real effect". Part 4: sample-size planning (n for 80% power at d = 0.2 / 0.5 / 0.8 gives 199 / 34 / 15). Parts 6-8: one `power.*` call each (A/B example: 10% vs 12% conversion needs 3,841 per page) | Parts 3, 4, 6, 7, 8 | about 10 cells in Part 3, 8 in Part 4 |
| Extended | add power curves, effect-size measures per test (Cramer's V, eta-squared), a planning exercise per part | all testing parts | +4-6 cells per part |

Out of scope at every level: non-central distribution maths, post-hoc ("observed") power.

## Cross-cutting threads (checked at review)
- Every Part 3-8 notebook has the assumption-check step and a "when it fails" fallback.
- Every Part 3-8 notebook reports an effect size next to its p-value and ends the interpretation with a business sentence.
- Power / sample size appears in Parts 3, 4, 6, 7, 8 (one call each); Part 4 is where planning is taught properly.
- A one-page "assumptions cheat sheet" and "which test?" flowchart closes Part 8 and is reused in the README.

## Dropped from v2
Z/T table lookup slides, duplicate CI and sample-size derivations, repeated delivery-time scenario for z and t, "Excel and R side by side" as one big end table (now per notebook), the distribution-fitter cell, the single running delivery example.

## Packages
Base R covers t/prop/var/chi-square/ANOVA/Shapiro/`power.t.test`/`power.prop.test`/`power.anova.test`. Extra: `car` (Levene), `pwr` (chi-square power, effect sizes), `readxl`. Add an install cell at the top of each notebook that needs them.

## Build order
3 (sets the template, incl. power) -> 2 (normality, toolkit) -> 4-6 -> 7-8 -> 9 -> 10 -> 1. Each part: draft, run top to bottom with `jupyter nbconvert --execute`, export PDF, instructor review before moving on.

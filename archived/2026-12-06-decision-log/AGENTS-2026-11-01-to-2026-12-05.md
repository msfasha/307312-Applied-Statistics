# Applied Statistics project rules

## Five synchronized formats — 22 November 2026

- Fixed user requirement: keep QMD, HTML, PDF, R and IPYNB versions synchronized.
- QMD is the single editable teaching source. Generate the other formats from
  the approved canonical document list; do not maintain separate teaching copies.
- Every complete build must refresh the Jupyter exports, HTML, PDFs, plain-R
  exports and student bundles, and verify source/code fidelity before release.
- IPYNB exports must use an explicit R kernel, preserve teaching code and
  comments, expand includes, and run from the course root in Positron.
- Generate current exports after any source change. Commit generated IPYNBs
  together with their canonical QMD changes. Never publish a partial release
  containing stale versions. A Git push alone does not update the live website.

## Current direction — user decision, 1 November 2026

- The previous course is retired in full under `archived/2026-11-01-retired-course/`.
- Build a fresh, simple PowerPoint-style course based on the user's original
  307102 Descriptive Statistics for Business slides.
- `sources/slides/307102-descriptive-statistics-original.pptx` and its PDF companion are
  unchanged reference copies from the neighboring 307102 course.
- Preserve the original slides' teaching sequence and simple format as the basis
  for future work. Do not carry over the retired Quarto structure, textbook
  sequence, case selections, styling, or publishing requirements automatically.
- The Sharpe book has been evaluated as a possible reference; its cases have not
  been adopted for the new course.
- Keep statistical statements accurate. Flag substantive source errors before
  changing the teaching approach. Do not invent case data or claim unverified
  publisher resources are available.
- Keep original reference decks and publisher files unchanged. Put revised decks
  in separate files and preserve source attribution.
- Keep `books/` local-only. Do not publish original student measurement files or
  instructor materials. The current publishing workflow is documented in `PUBLISHING.md`.
- Treat archived instructions and course plans as historical records, not the
  active course specification. Do not restore retired content automatically.

## Accepted structure and conversion — 1 November 2026

- Part 1: Introduction to R, `lessons/01-introduction-to-r.qmd`, condensed from the four expanded R lessons.
- Part 2: Descriptive Statistics, `lessons/02-descriptive-statistics.qmd`.
- Part 3: Inferential Statistics, `lessons/03-inferential-statistics.qmd`, authorized and developed from the four original 307102 inferential decks.
- Use Quarto with the shared Petra theme to give the lessons a slide-like sense.
- Preserve the original slide text and images exactly; do not silently correct or rewrite them.
- Convert existing code examples into executable Quarto cells. Original Excel instructions remain unchanged unless the user explicitly authorizes adaptation.
- Record statistical source issues separately under `instructor/`.
- `assets/petra-brand.css` is the active shared stylesheet; the archived copy is historical.
- `_build/website/` contains generated local previews, not a published website.

## Course identity and diagrams — 1 November 2026

- The active course is **307312 Applied Statistics — Masters Level**. The 307102
  identifier is source provenance only, not the current course title.
- The user authorized replacing the inconsistent statistical process, data-types,
  measurement-level, scale-comparison, and variance/SD diagrams with a standard
  Petra theme. Editable replacements live under `lessons/_includes/diagrams/`, with shared
  styles in `assets/source-slides.css`; the converter includes them reproducibly.
- Preserve other original material and executable R cells. The untouched source
  PPTX/PDF remain the reference for the historical diagrams.

## Part 3 sources and conversion

- The four original inferential decks contain 37, 26, 57, and 21 slides (141 total).
- Keep their sequence: probability distributions, estimation, hypothesis testing, regression.
- `scripts/convert-inferential-slides.py` reproducibly converts the source decks and exports selected native slide tables as CSV.
- Added R equivalents are labeled; original Python listings are preserved as source examples.
- Source errors and interpretation issues are documented separately in `instructor/inferential-source-review.md`. Do not describe uncorrected source claims as validated.

## Publication authorization — 1 November 2026

- The user explicitly requested committing, pushing, and publishing the restarted
  course after Part 3 is complete. Use the root `PUBLISHING.md` and
  `scripts/publish-course.py`, and verify the live website.

## Condensed Part 1 — 1 November 2026

- The user authorized skimming and combining the R introduction into one Quarto notebook beside Parts 2 and 3 in `lessons/`.
- Retain setup, basic R objects/data frames/missing values, essential dplyr, and introductory ggplot2.
- Use the same original student CSV as Part 2 for continuity.
- The expanded R lessons and exercises are preserved under `archived/2026-11-01-r-introduction-expanded/`; do not render or navigate to them in the active course.

## Required student downloads

- Publish a PDF for each of the three lesson notebooks on every deployment.
- Use `scripts/build-student-downloads.py` through the publisher to preserve HTML diagrams and executed results.
- The home page links each PDF plus the complete student RStudio project and PDF bundle.
- Follow `PUBLISHING.md`; a source push alone is not publication. Verify live downloads.

## Workspace organization — 4 November 2026

- User authorized reorganizing the workspace. Active notebooks live in `lessons/`;
  their shared fragments live in `lessons/_includes/`. Keep the root uncluttered.
- Separate pilot activities live in `practicals/`; they are not adopted into the
  published course automatically. All working CSVs belong under `data/`.
- Original decks live in `sources/slides/`; instructor material in `instructor/`.
- Generated website, pilot previews, and slide caches belong under `_build/`.
- Unused textbook data and R images were preserved under
  `archived/2026-11-04-unused-support/`. Empty placeholder folders were removed.
- Keep R execution relative to the project root. Update converters, packaging,
  links, and publishing validation together when moving course files.

## Data paths — 4 November 2026

- Keep the only editable datasets under the course root `data/`.
- R import cells must work both from the course root and from the notebook
  folder (`lessons/` or `practicals/`), including individually executed cells.
- Locate `data_dir` inside every import cell, then use `file.path(data_dir, ...)`.
  Do not rely on YAML working-directory settings for interactive RStudio cells.
- Preserve this convention in the converter R-example JSON sources as well.

## Student-facing case language — 4 November 2026

- Present cases directly through their business context, question and task.
- Keep authoring commentary such as “teaching scenario” or “newly written
  teaching activities” in instructor notes, not student-facing material.
- Retain accurate source attribution, dates, units and substantive data limits.

## Part 2 core practicals — 6 November 2026

- User authorized stages 1–3: source/data review and three separate Part 2
  practical notebooks, followed by commit and push.
- Practical 1 is categorical business data (FUNDS2002); Practical 2 is numerical
  business data (CEREALS); Practical 3 is association/group comparisons
  (FUNDS2002). Editable notebooks live under `practicals/`.
- `practicals/practical-01-cereals.qmd` is now an entry page linking to Practical 2;
  the former shorter pilot is retained in Git history.
- Use the shared Petra chart styling in `practicals/_includes/petra-plots.R`.
- Keep answers and source issues in `instructor/part2-practicals-*.md`; keep
  working CSVs and manifests in `data/practicals/`.
- `scripts/preview-practicals.py` builds the independent practical project;
  `scripts/check-practicals.py` verifies worked R cells, data and both import
  locations. Preserve the existing lesson content and source decks.
- Public adoption/navigation and download integration remain stage 5. The four
  optional extension cases remain future work; do not adopt them automatically.

## Publication of core practicals — 6 November 2026

- The user authorized making all three core practicals available online.
- The home page links their HTML pages and individual PDFs. Both student bundles
  include the approved practicals; preserve instructor/source-file exclusions.
- Root Quarto rendering builds/stages the independent practical project through
  `scripts/preview-practicals.py` and `scripts/stage-practicals.py`.
- `scripts/build-student-downloads.py` exports all six notebooks as PDFs and
  includes the practical CSVs, shared R styling and required scripts in the
  RStudio ZIP. Verify the extracted project and live downloads on deployment.
- Future optional extension cases are still not adopted automatically.

## Practical readability — 6 November 2026

- The user prefers short, slide-like bullet points over continuous explanatory
  paragraphs throughout the three practicals. Separate the observational unit,
  source, period, interpretation and limitations into distinct points.
- Present learning outcomes and multi-part prompts as scannable lists. Preserve
  statistical meaning, source attribution, code cells, tables and task scope.
- Apply this preference to future practicals; preserve original source-slide
  wording in the main lessons unless separately authorized.

## Burgundy teaching theme, unified across courses — 23 November 2026

- The user chose the 307307 Generative AI website look for **all** courses (supersedes the
  6 November burgundy heading bands, title panel and blue links). Use `assets/petra-theme.md`;
  synchronize it with `../petra_theme/petra_theme.md`.
- Brand burgundy `#7a1f3d`: burgundy text headings (no bands), burgundy links (hover `#5a1730`),
  burgundy navbar with white links and white search icon. Keep diagrams, table fills and note
  surfaces neutral gray with dark labels. Follow the shared CSS, not per-notebook overrides.
- Our generated charts use neutral defaults; meaningful analytical group and
  ordered-category colors remain appropriate. Preserve labels and consistent mappings.
- Keep source-slide images and R plots centered. Small instructional images use
  at least half the content width; retain aspect ratio and cover artwork sizing.
- Original reference decks, source images and logos retain their colors and attribution.
- Refresh HTML, all PDFs and both student bundles on publication.

## Superstore business-course revision — 6 November 2026

- The user explicitly authorized new content throughout the material, followed by commit, push and publication. This supersedes preservation of source-slide wording in the active authored lessons; untouched PPTX/PDF reference decks remain unchanged.
- Active Part 1 and Part 2 and all three descriptive practicals use Tableau Superstore. Pin the official 6 November 2026 download and the US orders placed in 2023–2025: 6,682 lines, 3,322 orders, 782 customer IDs. Do not substitute old tutorial versions or silently relabel dates.
- Part 3 preserves probability → estimation → hypothesis testing → regression, with Superstore finite-frame sampling, randomized COLA store displays and observational Consumer credit-card regression. Its independent inference tasks are inside the lesson.
- Only data/business/ enters active publication and student ZIPs. Previous students/funds/cereals/slide extracts remain historical and excluded. Source workbooks remain local-only in books/.
- Current shared R functions and plot style: lessons/_includes/course-tools.R. The practical plot helper is a compatibility wrapper. Preserve per-cell data_dir lookup from both working locations.
- Pre-revision notebooks are preserved under archived/2026-11-06-before-superstore/. Historical slide converters export under _build/reference-conversions/ and must not overwrite authored active lessons.
- Preserve the six-document download contract (three lessons and three descriptive practicals), existing URLs, all PDF exports and both student ZIPs. Follow PUBLISHING.md and verify the extracted project and live downloads.
- Superstore is fictitious. Return status means membership in the source Returns sheet. Treat lines, orders and customers separately; do not infer refund accounting or causal discount effects.
- The COLA source describes random assignment, not random selection of all supermarkets. Use independent groups, report cases/week and distinguish the course Welch analysis from the book's pooled analysis.
- Consumer source reporting periods are not established by the workbook; do not add annual labels. Regression inference remains conditional on model/sampling assumptions.
- The nominal t interval on 200 Superstore orders undercovers in the seeded simulation; retain this diagnostic and coverage comparison rather than claiming validated 95% precision.

## Extended Business Cases — 7 November 2026

- User authorized preparing, committing, pushing and publishing six standalone extended cases from the supplied `Six_Business_Statistics_Quarto_Cases.zip`.
- Keep each case together under `extended-cases/`, linked from the home page and relevant lessons: Springville Herald, Oxford Cereal, BLK Retail Display, Perfect Parachute, Mountain States Potato, Harnswell Quality.
- Preserve the existing core lessons/practicals. Springville has descriptive, regression and optional forecasting sections inside one notebook. BLK is a follow-up to the core COLA example. ANOVA, forecasting and process control include introductions and optional/extension labels.
- Apply the shared Petra theme, brief bullet points, explained executable R, independent briefing tasks and per-import `data_dir` lookup from root or notebook folder. Instructor solutions and source issues remain in `instructor/`.
- Publish all twelve notebook PDFs and include all twelve notebooks in both appropriate student bundles. This extends the six-document minimum; preserve all existing URLs. The approved document list is `scripts/course_documents.py`.
- Only canonical CSVs under `data/business/` enter publication and student ZIPs. BLK reuses `cola.csv`. Reproduce extension exports with `scripts/prepare-extended-data.py`; preserve publisher workbooks unchanged and local-only.
- Oxford has one row of reported summary inputs, not raw box weights; simulations and BLK commercial assumptions must be explicit hypotheticals.
- Harnswell workbook contains 56 above-specification rollers; book narrative says 55. Retain measurements and report the discrepancy. Do not claim capability from unstable initial charts or delete batch 17 automatically.
- `Parachute2.xls` does have raw loom observations on its `Data` sheet, contrary to the supplied draft's summary-only claim. The adopted case analyses the separate one-way dataset only.
- Potato has repeated measurements over 20 days without timestamps/day IDs; regression inference remains conditional. Preserve unestablished unit/period limits, source attribution and the distinction between below 12% and not above 12%.

## Restore original core; retain practicals and six cases — 7 November 2026

- Latest user clarification supersedes the Superstore rewrite of the core lessons:
  use the original slide-based descriptive and inferential lessons from `70bf7ee`.
  Preserve their original text, figures, teaching sequence, Excel instructions,
  collection/survey addition and labeled R equivalents. Keep the burgundy theme.
- Practical R applications stay separate from these core slides. Retain the
  three current practicals and all six recently approved extended business cases.
  Do not replace the core slides with a business narrative or case examples.
- The active publication includes the original lesson teaching CSVs under
  `data/descriptive-statistics/` and `data/inferential-statistics/`, in addition
  to the approved business CSVs. Only explicitly allowed CSVs/guides enter bundles;
  original workbooks and instructor/source provenance remain local-only.
- Preserve all twelve notebook/PDF URLs and both student bundles. The publisher
  checks all 88 descriptive slides and 141 inferential slides before deployment.
- Future practical/case work must preserve the core lessons unless the user
  explicitly authorizes a change to the original slide material.
- A safety copy of the pre-restoration revision is on Git branch
  `codex/backup-before-original-course-restore-20261107`.

## Reviewable median and mean-AD diagrams — 7 November 2026

- The user authorized replacing only the median graphics on slide 39 and the
  mean absolute deviation graphics on slide 46 with original editable diagrams.
- Replacements live in `lessons/_includes/diagrams/39-median.qmd` and
  `46-mean-absolute-deviation.qmd`. Preserve surrounding slide text and all other
  slides, practicals and six business cases. Original images/PPTX/PDF stay untouched.
- Use burgundy to identify the median positions/mean reference line, gray for
  other values and distances, and readable formulas. MAD here means mean absolute
  deviation; distinguish R's `mad()` (median absolute deviation).
- Keep this as a separate reversible commit; the user will review the result
  and may request restoration of the previous graphics.

## Targeted CV/figure review — 7 November 2026

- User requested smaller CV formulas and covariance graphics, a MAD-style
  squared-deviation diagram (slide 47), a larger three-panel skewness image
  (slide 66), and a moderately larger outlier/boxplot illustration (slide 82).
- CV review found source errors: sample CVs for the stated datasets are
  0.5270462767 and 0.0153508624; finance examples give 0.0372684564 and
  0.1326530612 using the stated summaries. Applied corrections are documented
  in `instructor/descriptive-source-review.md`; retain original reference files.
- The user explicitly removed the final Practice Datasets/QR-code slide because
  it belongs to another course. Source slide 88 must not appear in active HTML
  or PDFs; publisher guards 87 retained descriptive slides and 141 inference slides.
- Keep these edits scoped; retain the current Superstore R practicals, all six
  business cases and the approved burgundy theme.

## Replacement Part 1 — 7 November 2026

- User replaced the condensed R introduction with the four supplied 307307 notebooks, numbered 1–4, using shared Petra styles. Originals remain unchanged in the neighboring course.
- Active files: lessons/01-introduction-to-r.qmd, r-02-basic-concepts.qmd, r-03-dplyr.qmd, r-04-ggplot2.qmd. The previous introduction is archived under archived/2026-11-07-replaced-part1/.
- Preserve supplied examples and images; the historical tutorial Superstore CSV is under data/r-introduction/ with original dates and is separate from the practical dataset. Both bundles and PDF exports now cover fifteen notebooks.
- User instructed local commit only, with no push or publication for this change.

## Descriptive R companion and Superstore relocation — 7 November 2026

- User moved the three Superstore practicals into `extended-cases/superstore/`, grouped by its `index.qmd`; retain their analyses, pinned data and existing PDF names. Old practical URLs remain compatibility entry pages.
- The core Part 2 practical is one runnable notebook: `practicals/descriptive-statistics-r-practical.qmd`. It collects all eighteen R examples from the descriptive slide lesson in source-slide order. Preserve every original code line and comment; introductions and explanations may be expanded, not removed.
- Remove those R examples from `lessons/02-descriptive-statistics.qmd`; preserve the source slide text, Excel examples, figures, collection/survey supplement and approved corrections. Part 3 is unchanged.
- Introduce each practical example with its purpose, variables, corresponding slide and guidance for reading results. Use the original student teaching CSV, not Superstore, for this companion.
- Root rendering, navigation, PDF exports, both bundles and validation cover sixteen notebook/PDF pairs through `scripts/course_documents.py`. Nested Superstore imports must work from both root and their notebook folder.
- User explicitly requested a local commit only: do not push or publish.

## Publication authorized — 7 November 2026

- User explicitly requested pushing the current committed updates to GitHub and updating the website. This supersedes the earlier local-only restrictions for the Part 1 replacement and descriptive practical/Superstore reorganization.
- Publish all sixteen approved notebook/PDF pairs and both bundles through PUBLISHING.md and verify the live release.

## Separate local build command — 7 November 2026

- `python3 scripts/build-course.py` builds and validates the complete local website, all approved PDFs and both student bundles without network publication.
- `scripts/publish-course.py` invokes this builder before deploying; Git source push remains a separate explicit step.

## Simple course navigation — 7 November 2026

- Top-level sections are Course and Extended scenarios. Course has landing pages for Parts 1–3 under course/, bundling each part’s resources. Part 1 lists four supplied R notebooks; Part 2 links slides and its R practical; Part 3 links slides and honestly marks its unbuilt practical as coming soon.
- Navigation pages are listed in scripts/course_documents.py and included in rendering, student project and live/link validation, without extra PDF requirements. Preserve all existing notebook/PDF URLs and sixteen-document bundles.
- User requested building, committing and pushing this interface update.

## R references and fewer links — 7 November 2026

- User authorized adding **Try this in R** with actual code to the 18 matching
  descriptive slides, plus one link to the corresponding executable practical
  section. Do not create another PowerPoint copy. Keep the practical's code and
  comments as the source; `scripts/sync-descriptive-r-references.py` refreshes the
  displayed slide code, and the local builder verifies that it matches.
- Remove repeated PDF/ZIP download rows and repeated Part 1 lesson menus from all
  notebooks. Keep downloads on the part/scenario landing pages. Identify bundled
  CSVs by path, preserve source citations and useful teaching cross-references,
  and regenerate all sixteen PDFs and both student bundles.

## Simple project-root CSV paths — 7 November 2026

- User superseded per-import `data_dir` discovery: open `Applied-Statistics.Rproj`, keep execution at the project root, and read fixed `data/...csv` paths directly.
- Use the project root for RStudio chunks, Quarto rendering and validation. The independent practical has a hidden render setup to use the parent course root.
- Keep source JSON examples and descriptive slide reference panels synchronized. Reference PPTX/PDF files and historical archives stay unchanged.

## Direct course home page — 7 November 2026

- User made Parts 1–3 the home page, stacked vertically. Put both student bundle downloads and a simple Extended scenarios link below the parts.
- Course navigation opens the root home page. Retain `course/index.qmd` as a compatible entry page; extended cases stay available through the lower link.
- Build, commit, push and publish this interface change and verify the live release.

## Minimal course links — 7 November 2026

- Home and course/index use a Course material heading with three plain links: Part 1 – Introduction to R, Part 2 – Descriptive Statistics, Part 3 – Inferential Statistics. Remove the course cards and descriptions.
- Other Downloads contains the two bundle links and Extended scenarios.
- Part landing pages end with Home and Next on one line (Home only in Part 3), followed by Download R Studio on the next paragraph.

## Home-only part footer — 7 November 2026

- User superseded the Home/Next/download footer: Parts 1, 2 and 3 end with only Home, linking to the root main page. Remove Next and RStudio download links from those footers. Preserve resource-table links and home-page downloads.

## Public title — 7 November 2026

- User removed Masters Level from the main title area and shared website title. Use 307312 Applied Statistics, with no home-page subtitle.

## Remove Minard opening example — 7 November 2026

- User removed the opening Grammar of Graphics subsection containing Minard's map and its historical discussion from lessons/r-04-ggplot2.qmd. Start the introduction with What is ggplot2?; preserve subsequent explanations and executable examples. Neighboring original course sources remain unchanged.

## Clarity in proposed inference material — 8 November 2026

- In the separate proposed inference drafts, each slide must answer its title directly or define its key concept before listing properties, formulas or examples. Do not make the reader infer the central idea from a list or table.
- Explain notation and connect calculated results to their meaning in context. Keep explanations concise and explicit.
- Do not place navigation-link chains inside teaching slides. Use the side contents panel for navigation.
- This direction applies to proposed authored material; it does not authorize replacing the adopted core lessons or publishing drafts.

## Explain R before using it — 8 November 2026

- In proposed teaching material, review every visible R example, not only examples flagged by the user. Before first use, explain the function's purpose, each argument used, relevant operators, and how to read its output in context.
- Do not assume familiarity with distribution prefixes, cumulative probabilities, `lower.tail`, logical averaging, `c()` or positional arguments. Prefer named arguments in introductory examples.
- A code block that runs correctly is not sufficient: students must be able to understand why it answers the question.

## Publish probability section and developing inference practical — 8 November 2026

- User authorized build and publication of the revised probability section alongside the original Part 3 slides, linked from course/part-3.qmd. Preserve the original core lesson and URLs.
- The revised section has 23 teaching slides, including a d/p/q/r introduction with dnorm/pnorm/qnorm/rnorm, explained arguments and reproducible simulated data.
- practicals/inferential-statistics-r-practical.qmd is the developing course-long companion: seven explained probability examples, independent work and simulation now; estimation, testing/power and regression explicitly forthcoming.
- scripts/course_documents.py now lists eighteen notebook/PDF pairs. Include both new notebooks and assets/inferential-draft.css in student bundles.
- The only individually published Quarto source is downloads/inferential-statistics-r-practical.qmd, explicitly requested by the user. Validate it against the canonical practical; keep all other source/instructor/book exclusions.
- Build, commit, push, publish and verify the full release, including the direct practical download.

## Runnable-only RStudio ZIP — 8 November 2026

- User explicitly removed website navigation and slide-lesson sources from the RStudio ZIP.
- Package fifteen runnable notebooks: four R introductions, two R practicals, six numbered extended cases and three Superstore cases. Group the introductions and practicals under Part 1–3 folders; cases remain under extended-cases/.
- Exclude course/index/part navigation QMDs, descriptive/inferential slide QMDs, the separate probability lesson QMD, and supporting slide diagrams. Retain only needed data, introductory images, theme files, shared R helper and root project configuration.
- `scripts/student_project.py` builds this student-only layout, rewriting omitted lesson links to public HTML and preserving teaching R code. Validate a fresh extraction and full render.
- Website teaching material, original PPTX references and the eighteen-PDF bundle remain unchanged by this packaging decision.

## Publish ZIP cleanup and duplicate-slide review — 8 November 2026

- User explicitly authorized publication of the cleaned RStudio download together with the duplicate-slide update.
- Retain 82 descriptive slide positions: omit repeated/empty source slides 77, 80, 83, 84, 85 as well as previously removed 88. Distinct screening explanations from 83–85 are consolidated on 82. Keep all 141 inferential slide positions.
- Publish the fifteen-notebook RStudio ZIP and refresh all eighteen PDFs and the PDF ZIP. Keep existing public URLs; the home/course-index ZIP link uses a cache-refresh query.
- Separate unapproved inference-review files remain local and unpublished.

## Line and dot plots — 14 November 2026

- User authorized adding line charts and stacked dot plots to the descriptive slides and R practical; stem-and-leaf was not adopted.
- Preserve 82 retained original slide positions and the 18 original R examples. Additions have separate slide IDs and practical numbers 7a/7b.
- Line chart: R's built-in AirPassengers monthly totals, 1949–1960, in thousands; dot plot: first 30 student ages in file order, not a random sample.
- Reproduce added SVGs from canonical practical cells with scripts/render-descriptive-chart-additions.py; synchronize all 20 displayed R references.

## Combined Part 1 R introduction — 15 November 2026

- User approved replacing the four R introduction documents with one concise executable Quarto notebook, `lessons/01-introduction-to-r.qmd`, followed by build, commit, push and publication.
- Teach base R foundations first: variables/types, functions, vectors, sequences, selection, logic, branching and a for loop. Use dplyr for table operations; introduce conventional plots briefly, then ggplot2 with explained filter-to-histogram and group/summarise-to-column-chart pipelines.
- Keep the short R history, RStudio image, original 2014–2017 tutorial Superstore data and accurate source attribution. Omit the former optional extensions. Preserve Parts 2–3, their practicals and all extended cases.
- Prior Part 1 notebooks are preserved under `archived/2026-11-15-four-part-r-introduction/`. Three old lesson URLs are compatibility entry pages and their old PDF URLs serve copies of the combined PDF.
- `scripts/course_documents.py` now tracks fifteen canonical notebook/PDF pairs. The RStudio ZIP contains twelve runnable notebooks, including only one Part 1 notebook; the PDF ZIP contains fifteen PDFs without duplicate compatibility copies. Verify canonical and compatibility live URLs and both bundles.
- Word review drafts and unapproved inference-review work remain unpublished. No individual public Part 1 QMD download was requested; the QMD is available inside the student RStudio project.

## Positron folder workflow — 15 November 2026

- User replaced RStudio with Positron throughout active course setup and student packaging, authorizing build and publication in the ongoing release workflow.
- Open the top-level course folder containing `_quarto.yml` and `data/` with File > Open Folder. There is no active `.Rproj` requirement; the old project file is preserved in `archived/2026-11-15-before-positron/`.
- Track `.vscode/settings.json` and include it explicitly in the student ZIP. Keep `quarto.inlineOutput.enabled` false: course cells execute in the R Console from the course root. Positron's inline kernels start in the notebook directory, which conflicts with the approved fixed `data/...` paths. Keep project-root Quarto rendering and the independent practical render setup.
- Public student setup, screenshots/diagrams and notebook import comments must describe Positron. Preserve statistical code and content. Original reference decks, images, historical archives and unapproved review drafts remain unchanged.
- The canonical student ZIP is `downloads/applied-statistics-positron.zip`; retain the former RStudio-named ZIP URL as an unadvertised identical compatibility copy. No `.Rproj` file or obsolete IDE image enters the student ZIP. Preserve fifteen canonical PDFs, twelve runnable notebooks, all prior lesson/PDF links and the shared Petra theme.
- Keep unapproved inference-review work local and excluded. Verify fresh extraction/full rendering and all live project/PDF downloads.

## Restore data frame foundations and teaching diagrams — 15 November 2026

- User rejected the over-condensed data-frame/dplyr/ggplot sections and the unreadable Sales/Profit plots. Expand the combined introduction while retaining its Positron folder workflow and Petra theme.
- Teach classical data-frame creation, inspection and selection explicitly: data.frame, class, dim, nrow/ncol, names, head/tail, str, summary, $, single/double brackets, row/column indexing, calculated columns, logical row selection and order. Explain how dplyr operates on these tables and how a tibble relates to a data frame.
- Restore the original `assets/introduction-to-r/pipe_operator.png` and `clipboard-834917176.png` unchanged. Explain a purposeful filter/mutate/group/summarise/sort workflow, nested/intermediate/piped equivalence, and ggplot data, mappings, aesthetics, geometries, statistics, scales, coordinates, facets and themes. All visible code examples must be explained and runnable.
- Replace compressed Superstore Sales boxplots and Sales/Profit scatter plots with the original material's built-in mtcars data: all 32 historical car models, weight in kg versus mpg, and mpg across recorded cylinder groups. State 1973–1974 model provenance and US-gallon units; group sizes are 11, 7 and 14 with medians 26.0, 19.7 and 15.2 mpg. Do not invent data, trim observations or claim causation. Show all observations alongside the ggplot boxplots.
- Keep Superstore's original 2014–2017 tutorial data for business pipelines and the quantity/category charts. Retain the fifteen-PDF/twelve-notebook contract, packaging of both original diagrams and source attribution; rebuild/publish/verify the ongoing course correction. Preserve other lessons, practicals, reference decks and unapproved drafts.


## Combined descriptive lesson and R examples — 19 November 2026

- User requested combining the two Part 2 resources into one. The canonical runnable notebook is `lessons/02-descriptive-statistics.qmd`, containing all 20 R examples, their explanations and executed results at the matching teaching positions.
- Preserve all non-R slide text, figures, Excel instructions, survey additions and approved corrections. All original R code lines/comments remain unchanged. Do not recreate a second canonical R practical.
- Part 2 has one resource row and one canonical PDF. Former descriptive practical HTML/example anchors and PDF URLs remain compatibility aliases to the combined notebook/PDF.
- Publication now has fourteen canonical notebook/PDF pairs; the Positron project still has twelve runnable notebooks. Part 2 includes its required images and editable supporting fragments under support/. Exclude duplicate compatibility sources/PDFs from bundles.
- `scripts/sync-descriptive-r-references.py --check` retains its command name but now validates the single set of 20 executable examples. Chart generation reads the combined notebook.
- Keep the unapproved inferential expansion/design local; do not include those unrelated working changes in this release.


## Repository cleanup — 19 November 2026

- User requested reviewing the GitHub repository and local folder, removing unused/deprecated items and publishing the combined Part 2 in the website and Positron ZIP.
- Superseded support assets, retired FUNDS/CEREALS CSVs/manifests and two obsolete pilot helpers are preserved under `archived/2026-11-19-deprecated-support/`, outside active folders and bundles.
- Removed regenerable old previews/caches only after checking that they contain no tracked source files. Keep original decks, books, private source data, historical editable sources and unfinished drafts.
- `.posit/` is local session state and is ignored; `.vscode/settings.json` remains the shared student configuration.
- Cleanup inventory and decisions are recorded in `instructor/repository-cleanup-2026-11-19.md`.


## Original Part 3 with R only — 19 November 2026

- Latest user clarification supersedes the proposed authored inference redesign: keep the original slide-based Part 3, its teaching sequence, questions, data and non-software figures. Incorporate explained executable R in place of spreadsheet instructions; no separate practical or alternative probability lesson.
- `lessons/03-inferential-statistics.qmd` is the single canonical source for the HTML, PDF and byte-identical Part 3 notebook in the Positron ZIP. Preserve all 141 source positions. Spreadsheet software steps/screenshots and standalone Python listings are adapted to R, with source issues documented separately.
- The canonical course has twelve notebook/PDF pairs and twelve runnable student notebooks: three parts and nine extended applications. Part 3 navigation shows one resource row. Old probability/practical URLs only redirect or serve byte-identical compatibility downloads, outside the bundles.
- Remove the unused authored alternatives, separate inference practical, draft-specific data/assets/scripts and proposal plans. Do not restore them automatically. Original PPTX/PDF files remain untouched reference copies; Git history retains removed tracked drafts.
- `scripts/check-inferential.py` checks all 36 R cells, their original-slide order and the non-software content manifest. Source/model limitations remain in `instructor/inferential-source-review.md` and the R adaptation review.
- Rebuild, commit, push, publish and verify the consolidated website, all twelve PDFs, both bundles and the same-source Part 3 downloads.

## Targeted Part 3 visual updates — 19 November 2026

- User authorized updating the opening contents through regression, replacing the three population/sample/parameter/mean figures consistently, removing the duplicate discrete-distributions title, rebuilding the discrete-uniform/binomial/Poisson formula screenshots as editable content, and reducing the coin illustration and Tesla/Zain logos.
- Binomial calculator/QR images are replaced by original executable R panels demonstrating n/p effects and the two-heads example. Explain all new R functions and arguments; keep canonical code JSON synchronized.
- These diagrams are inline in the canonical Part 3 QMD to preserve byte identity with the Positron copy; styling is shared in assets/source-slides.css. Historical reference decks/assets remain unchanged. Preserve other original theory and all 141 source positions; the redundant title-only position is hidden.
- Guard explicitly authorized changes separately in the original-content manifest. Refresh HTML/PDF/student bundles together and verify publication.
- The same authorization includes editable continuous-uniform theory/business examples and original R probability/area plots replacing Poisson calculator/QR screenshots. Preserve the distinction between density and probability and between bell-shaped discrete models and continuous normal distributions. The source staffing-at-the-mean claim is corrected and recorded in instructor review.

## Restore opening Part 3 figures — 19 November 2026

- User rejected the three newly drawn opening population/sample, parameter/statistic and population/sample-mean diagrams. Restore their original image references on source slides 1-3 and 1-5. This supersedes the replacement authorization for those three figures only.
- Keep the other approved distribution/formula/R-chart changes and compact logos. Reduce the dice illustration on source slide 1-8 as explicitly requested. Refresh the website, PDFs and student bundles together.

## Compact marathon illustration — 19 November 2026

- User requested minimizing the marathon photo and keeping it on the preceding teaching slide/page. Keep it beside its continuous-variable examples within source slide 1-10, using a compact shared layout that stays together in print. Do not move the continuous running-time example into the discrete-variable slide.

## Native Markdown and valid Positron chunk options — 20 November 2026

- User authorized fixing and publishing Visual Editor/raw-HTML issues and the four invalid Part 1 `echo: !expr -1` settings.
- Parts 2–3 teaching text and all 25 source tables use native Quarto paragraphs, lists, fenced divs and grid tables. Keep original wording, numbers, emphasis, source positions, images and executable R. Raw HTML remains for diagrams that require it.
- `scripts/native_source_markdown.py` converts historical text/table panels with rendered-text, emphasis and table-cell fidelity checks; verifies R cells are unchanged. Historical conversion checksums are recorded in `instructor/native-markdown-conversion.json`.
- Part 3's original/authorized historical hashes remain intact; `native_markdown_bodies` separately guards the equivalent native source bodies. Update that guard deliberately when future teaching changes are authorized.
- Part 1 uses separate hidden setup cells with boolean `echo: false` for plot margins; visible chart cells retain their code. Do not use `echo: !expr -1`, which Positron's Quarto validator rejects.
- Refresh the website, all twelve PDFs and both bundles, verify the extracted Positron project and live files. Maintain one canonical source for each part.

## Remove obsolete compatibility content — 20 November 2026

- User requested removing obsolete practicals and similar folders/content to simplify the course. This supersedes previous requirements to preserve compatibility entry pages and duplicate download URLs.
- Remove `practicals/`, former split Part 1 entry pages, duplicate `course/index.qmd`, retired probability/practical redirects, root lesson redirects and old PDF/QMD/ZIP aliases. Do not regenerate them.
- Keep three canonical lessons and nine active extended applications, their current navigation, twelve PDFs, canonical Part 3 QMD download and two student bundles. Historical sources/archives and unrelated working drafts remain unchanged.

## Clean teaching sources and R code downloads — 20 November 2026

- User removed “Part 3” from the inferential title/contents and requested removing source-tracking comments and similar authoring leftovers from teaching notebooks. Track slide order and code panels by existing Quarto identifiers; keep provenance in instructor material/reference decks.
- All three part pages offer “Download R code files” linking to a plain `.R` script exported reproducibly from that part's code cells. The main page uses the same wording for the complete course ZIP, which includes these three scripts alongside the twelve notebooks, data and support files.
- The former direct Part 3 QMD link/download is superseded by its R script. Preserve the byte-identical canonical Part 3 QMD inside the course ZIP and the twelve-PDF contract.

## Four-part course and inference prerequisites — 20 November 2026

- User authorized restructuring and publication with Quarto as the canonical editable teaching source, plus HTML/PDF display versions. Part 3 is `lessons/03-probability-foundations.qmd`; Part 4 is `lessons/04-statistical-inference-and-estimation.qmd`. The combined former inference notebook is superseded; do not regenerate a parallel copy or obsolete URL aliases.
- Probability foundations starts with random experiments, outcomes, sample spaces and events, followed by random variables and distributions. The detailed inference introduction moves to Part 4. Its order is sampling distributions → standard error → CLT → point estimates → confidence intervals → testing → regression. Mean/variance identities do not depend on the CLT; distinguish exact normal/t inference from large-sample approximations.
- Preserve all 141 historical positions once across Parts 3–4, with the explicitly approved teaching order stored in the instructor manifest, the explained R examples (38 since 29 November 2026: the 36 original ones plus the authorized CLT and exponential-distribution examples) and original reference decks unchanged. New foundations use native Quarto prose/math and existing shared styling.
- Publish thirteen canonical notebook/PDF pairs, four core plain-R downloads and both student bundles. The student ZIP contains all thirteen notebooks; Parts 3–4 must match the canonical Quarto source byte-for-byte. Update every home/part/case link and validation with the split; retain nine business applications.

## Restore every original inferential resource — 21 November 2026

- User authorized recovering all original external resources and publishing when complete. Keep the four-part canonical structure and existing teaching/R code.
- The four original decks contain 15 distinct resources across 21 link placements; four original QR codes repeat the binomial/Poisson links. The regression deck has no external resource links.
- `instructor/inferential-resource-recovery.json` records every original URL, placement, recovered QR payload and destination check. Two obsolete Iowa applet URLs use the original author's current mabognar.github.io versions. Other original addresses are retained; the video uses its canonical URL without playlist parameters.
- Add purpose-labelled full URLs and compact, scannable QR codes at the corresponding slides. Preserve all approved R panels rather than restoring obsolete software screenshots. The CLT's compact formula/video layout remains.
- Reproduce with scripts/audit-inferential-resources.py and scripts/recover-inferential-resources.py; qrcode/zxing-cpp are maintainer utilities, not student dependencies. The content manifest and inferential checks deliberately guard the authorized additions and all 21 resource placements.
- Medium pages blocked automated access; preserve their original links without claiming their contents were validated. Distinguish calculators, sampling simulations, video and reading references.

## Simple binomial counting clarification — 22 November 2026

- User clarified that they want the existing binomial idea made clear without additional dice material or separate teaching sections. Do not adopt the supplied dice-sum image.
- Keep one compact three-toss counting diagram inside the existing binomial coin-toss slide (historical 1-17). HHT, HTH and THH show why the combination coefficient counts success positions; connect this directly to the existing ten-toss example with 45 choices and probability 4.39%.
- Reproduce the editable SVG with `scripts/render-binomial-counting.R`. Preserve all historical positions, original resources and 36 R examples. The earlier two-section addition was withdrawn before publication.

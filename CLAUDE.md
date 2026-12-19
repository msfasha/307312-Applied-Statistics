# 307312 Applied Statistics for Business: agent orientation

Three versions of the course live side by side in `Material/` while the instructor decides which to teach next semester. Read this first.

| Version | Folder | What it is | Status |
|:--|:--|:--|:--|
| v1 | `Material/v1-slides/` | Parts 1-3 as PowerPoint decks (PDF, .pptx local-only) + R scripts. `original inferential/` there holds the legacy decks (local only). | **ACTIVE: taught this semester, students use its links** |
| v2 | `Material/v2-notebooks/` | Same material as R notebooks (.ipynb + PDF), Parts 1-4 (Part 4 regression has no deck) | Complete, published, candidate for next semester |
| v3 | `Material/v3-revamp/` | Revamp: notebooks only, structured on Professor Leonard's 8 lectures (hypothesis testing, means/variances, two means, proportions/variances, chi-squared, ANOVA, correlation/regression, Bayesian/forecasting) | Complete (10 notebooks + PDFs, run clean); published 2026-12-19 as `v3-` release assets, README table in place |

`Material/v1-slides/Practical/` holds the Excel practicals (`students.xlsx` is published, `*solution*` never); v2 Part 1 reuses Practical 1's `students.xlsx` via the published ZIP. Shared by v1 and v2: `Material/Extended Applications/` (6 Berenson cases + 3 Superstore notebooks).
Each version folder has its own `README.md`; read it before touching that version. Next semester the unused version is moved to `archive/`; not before.

## Rules
- Do not rename or move release asset names produced by `scripts/publish.py` for v1/v2: students' links depend on them. After any path change run `python3 scripts/publish.py --dry-run` and compare asset names with the live release (`gh release view materials`).
- v3 is published only with `python3 scripts/publish.py --with-v3` (assets named `v3-...`); a normal publish never builds, uploads or deletes v3 files. The user approved v3 publishing on 2026-12-19; use `--with-v3` when republishing v3 changes.
- Ask before publishing, pushing or committing. `python3 scripts/publish.py -m "msg"` commits, pushes main and updates the Release; only run it when the user asks.
- Never publish solutions. `.pptx` and `Material/v1-slides/original inferential/` stay local (git-ignored).
- Course title everywhere: "307312 Applied Statistics for Business".
- Notebooks use the R kernel; they read data from the working folder.

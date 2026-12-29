# Guidelines and Tips for Agents

This file is the first thing any agent (Claude, Codex, or other) should read when joining a session on this repo. It defines the runtime, the common tasks, the conventions, and the project-specific reminders.

**Keep this file lean — aim for under 150 lines.** It is a quick-reference map, not a manual: when a topic needs more than a few tight lines, put the detail in the doc it points to and link there instead of growing this file. Generic treaty mechanics already live in [`treaty_docs/treaty_conventions.md`](treaty_docs/treaty_conventions.md); keep this file for the answers specific to *this* project.

## Startup Rule

At the beginning of a new chat or agent session for this project, read this file first and do not automatically read every markdown file in the repository. Use the [Documentation](#documentation) map below to decide which other files are relevant to the current task.

## Runtime Environment

When running code, tests, or the application for this repository, use:

- **Python:** the conda env `glucose_ne_spectra` (Python 3.11: numpy, scipy, pandas, matplotlib, pytest, black), shared with the sibling `GlucoseProjectFiberNE` and `ne-sleep-state-analysis` repos. Or call `~/.conda/envs/glucose_ne_spectra/bin/python` directly. Don't use the cluster's base Python (no numpy).
- **MATLAB:** `module load matlab/r2024b`, only for `export_mat.m`. The source `.mat` files hold MATLAB `table` objects that scipy can't read. `matlab -batch` takes a script or function name; multi-line inline code fails.
- **Git:** RHEL 9 nodes have no system git; `module load git/2.50.1`.
- **Treaty CLI:** its own venv, `~/.local/venvs/treaty/bin/treaty`.
- The data are small (3 files, ~10 MB). The export takes ~1 min and the analysis seconds, on the login node; no SLURM needed.

Typical startup:

```
module load git/2.50.1
module load miniforge3/25.11.0-1 && conda activate glucose_ne_spectra
```

After activation, use that environment for commands such as the verification command below, the app launch, import checks, and one-off scripts.

## Common Tasks

Short recipes for the things you'll usually do in a session.

Export the `.mat` files to CSV (only when the source data change; writes `data/export/`, git-ignored), then make the tables and figures (writes `results/` and `figures/`):

```
module load matlab/r2024b && matlab -batch "export_mat"
python capillary_co2.py
python features.py                                          # first-pass features (~25 s; backs the archived first capillary report)
python light_deep.py                                        # light vs. deep KX with the fixed definitions (capillary report)
python feature_definitions.py                               # the chosen feature definitions and their checks
python tiff_timing.py                                       # Stella's and Yingshan's stack times from Mike's TIFFs (run before imagers.py)
python imagers.py                                           # Qinwen vs. Stella vs. Yingshan (needs data/export_others/)
python correlations.py                                      # features vs. vessel and mouse properties
python measurements.py                                      # diameters and raw lines per imager (needs data/export_others/)
python capillary_co2.py --export <dir> --dataset <name>     # another data drop (same options for features.py)
```

Verify the repo is in good shape — the CI-equivalent check:

```
~/.local/venvs/treaty/bin/treaty validate .
```

Run the fuller / slower checks, if this repo has a longer pass:

```
python -m pytest -q tests
```

Pre-flight checklist before committing:

- Formatter is clean: `black -l 110 --check *.py tests`
- Verification is green (matches the CI check job): `~/.local/venvs/treaty/bin/treaty validate .`
- `git status` shows no data staged: no `.mat`, nothing under `data/` (see `.gitignore`). `results/` (CSV/TXT), `figures/` (PNG/PDF) and `reports/` are tracked on purpose.
- A new `treaty_docs/work_log.md` entry records the decisions made and the verification commands actually run — see [When To Update Treaty Docs](#when-to-update-treaty-docs).

If the change touches a `.py` script, run the tests and rerun the scripts, and check that `results/summary.txt`, `results/features_summary.txt` and `results/feature_definitions.txt` change only where you meant them to.

## When To Update Treaty Docs

At the end of any substantive work session, prepend an entry to `treaty_docs/work_log.md` and bring `treaty_docs/next_steps.md` in line with it — unless the user asks you not to document it, says it is off the book, or the exchange was clearly trivial.

The rule that decides what goes in: **the work log records decisions about the project, not the content of the work produced.** The work itself is already in version control; the reasoning behind it is not. See [Work Log Discipline](treaty_docs/treaty_conventions.md#work-log-discipline) for what counts as substantive, what to skip, and how an entry is structured.

## Branch Handoff Discipline

Before switching away from an experimental or feature branch, fully resolve the work on that branch: confirm it holds all intended changes, that they are committed, and whether the user expects them merged, pushed, or intentionally parked.

Do not switch to the integration branch (`main`) or start new work elsewhere while important experimental-branch changes are only local, unmerged, or unverified. Pre-switch checks and the recovery procedure: [Branch Handoff](treaty_docs/treaty_conventions.md#branch-handoff).

## Updating The Treaty

Pulling upstream treaty refinements into this project is a maintainer's call — only do it when asked, and note it is distinct from updating `treaty_docs/work_log.md` / `treaty_docs/next_steps.md` content (above).

`treaty diff` shows this project's section-level drift from the template version it is pinned to; `treaty update --dry-run` previews the merge; `treaty update` applies it as a three-way merge and can leave conflict markers to resolve. Procedure: [Updating The Treaty](treaty_docs/treaty_conventions.md#updating-the-treaty).

## Documentation

Read these documents only as needed. The map below names each file and when it's worth opening.

- `reports/` — five living write-ups for Mike, one per purpose: the data overview first, then light vs. deep KX, feature definitions, imager comparison, correlations. Reader-facing index: [`reports/README.md`](reports/README.md); how to write and update them: [Reports](#project-specific-reminders) below.
- `treaty_docs/treaty_conventions.md` — the generic treaty mechanics: work-log criteria and structure, dated-entry and rotation rules, branch handoff, and how `treaty update` behaves. Maintained upstream — prefer not to edit it.
- `treaty_docs/work_log.md` and `treaty_docs/work_log_archive/` — recent implementation history, decisions, experiment outcomes, and verification breadcrumbs. Default to reading the two most recent dated entries; find anchors with `rg -n '^## [0-9]{4}-[0-9]{2}-[0-9]{2}' treaty_docs/work_log.md`.
- `treaty_docs/next_steps.md` — unfinished work from previous sessions. The "Currently Hot" pointer at the top names the active threads; read it first.
- `background.md` — the experiment and the neuroscience in plain terms (CO2, runs and breaks, z-stacks, depth bands, Vasometrics, anesthesia), written for the user; no results. Read it before interpreting times or explaining the project. Open questions about the experiment and the data live in [`reports/data_overview.md`](reports/data_overview.md#questions); when one is answered, update it there, and here if it changes the description.
- `project_overview.md` — codebase structure, for onboarding or when a task touches an unfamiliar area. "What Looks Active vs. Legacy" and "Authored vs. Derived" are the two maps to check before editing anything.
- `README.md` — user-facing setup, packaging, usage, and input-file expectations.
- `CONTRIBUTING.md` (if present) — collaboration workflow, branch/test expectations, documentation conventions.

The same anchor-grep pattern works for any structured Markdown doc in the repo — `grep -n '^## ' <file>` for the section map, then a targeted slice read rather than loading the whole file.

## Commit Message Guidelines

- A short title line.
- A short body with flat bullet points when a commit bundles several user-requested changes.
- Bullets describe high-level added or changed behavior, not implementation details. For feature commits, mention only the user-facing behavior.
- Do not mention tests, docs, project memory updates, or behind-the-scenes implementation in a feature commit message unless that internal work is itself the commit's main purpose.

## Git Ownership Note

If Git reports a "detected dubious ownership" warning for this repo, mark the repository as safe rather than changing OS-level ownership:

```
git config --global --add safe.directory <absolute path to this repo>
```

Use forward slashes on Windows (`C:/path/to/repo`); quote the path on macOS / Linux (`"$HOME/path/to/repo"`).

## Project-Specific Reminders

Add domain-specific gotchas here. These are the things that aren't obvious from reading the code and that an agent would otherwise have to learn the hard way. This section, plus Runtime Environment and Common Tasks above, is where your project's own conventions belong — adding sections here always merges cleanly on `treaty update`.

- **Purpose:** analysis for Mike G. (collaborator; imaging by Qinwen Huang). His request of 2026-12-13: first compare the CO2 response between the 3 imagers (Qinwen, Stella, Yingshan) within light and deep KX, Dura On mice only. If the imager doesn't matter, pool them. Then correlate 7 per-vessel features (onset, time and size of the peak, time dilated, time to recover, time and size of the undershoot) with baseline diameter, depth, age, sex, bodyweight, anesthesia and branch order (nearness to artery/vein; low priority, can be skipped), probably with a mixed model. Write anything meant for him in plain terms.
- **Source data are Mike's and unpublished.** Read them in place (`BrainFlowZZZ/Mike_G/Capillary Diameter CO2/`), never modify them, and never copy `.mat` files or `data/export/` into git. The remote (`origin`, GitHub) is **public** since 2026-12-10 (Mike agreed): push code, `results/`, `figures/` and `reports/` only, never data or `data/export*/`.
- **A row is a z-stack, not a frame.** `VasometricExcel` row i = the i-th stack of the session (about one every 22 s), across the three runs (dataset 1 baseline, 2 CO2 or a 2nd baseline, 3 recovery). Times come from `_cycles.csv` (frame clock, s from the first baseline frame). A vessel with a different row count can't be timed and is dropped (6 in 20260901M4).
- **Use the sensor for the start of CO2, the frame clock for its end.** CO2 rise start = sensor leaves room air (≥ 0.1%), and dilation onsets are timed from it; CO2 on = first reading ≥ 9%. Both are the user's choices (2026-12-11/12), not Mike's: no derived valve or halfway time. **The CO2 the mouse breathes ends when the nose cone comes off**, which per Qinwen (2026-12-22) is the CO2 recording's last frame (`events.cone_s` = `cone_off_s`, the frame clock): onsets are searched up to it and the peak to 2 min after it. The sensor's own `co2_off_s` / `co2_clear_s` (last ≥ 9%, first < 1%) stay in `co2_timing.csv` as a record of the gas but drive no feature, and the per-mouse figures cut the sensor trace at the cone (`breathed`): afterwards it reads the line emptying, which holds the plateau 13–52 s past the cone and then falls (`fall_table`, `co2_fall` figure, the only figure that shows it). **Recovery and the undershoot are timed from the recovery recording's start** (`events.rec_s`, Qinwen's suggestion 2026-12-22): it exists in every session, controls included, and is on the microscope clock. It starts 22–61 s after the cone comes off. Definitions: [`reports/feature_definitions.md`](reports/feature_definitions.md#summary). Raw sensor ÷ 1000 = %. The sensor clock isn't synced to the microscope, but per Qinwen they start within 2–3 s, and the delays come from the gas line. The frame clock reproduces Mike's per-stack `SensorMean` to 0.004%. `TiffDataset.startTime` sits ~20 s later and is not used.
- **Controls and animals:** the session's metadata/sensor decides CO2 vs. control (`"Only Baseline"` = control). Qinwen: the same Mx in light and deep KX is the same animal; M3, M5, M7, M8 are controls under light KX, but under deep KX M7/M8 got CO2 and M2 is a control (confirmed 2026-12-16), so `control_check` lists those three as expected mismatches. 0921M8 responds only weakly: never reassign a session by its response. Redose animal mapping is unknown.
- **Exclusions:** 20260903M9 woke up at ~17.5 min and is dropped entirely (`EXCLUDE_MICE`, on Qinwen's advice). Vessels over 6 µm at baseline are not capillaries (Mike, 2026-12-10; was 8 µm): they are listed in `vessel_summary.csv` (`capillary = False`) and left out of everything else (`MAX_CAPILLARY_UM`). Vessel type "unknown" = capillary order unknown.
- **Feature definitions:** use `feature_definitions.vessel_features` in every new analysis and cite [`reports/feature_definitions.md`](reports/feature_definitions.md); don't redo its comparisons. Every feature reads a 3-stack running mean of relative diameter. The **dilation line** = that mean's highest value inside the vessel's baseline; onset = first value above it (Mike's rule, 2026-12-22), recovery = first back at or below it. Peak and undershoot are its extremes. The line is crossed by chance in 30% of light-KX and 61% of deep-KX control capillaries, so never report a share responding from it without the controls or the stricter `responds_2sd` beside it; the reports carry an unmissable note saying so. The user's call (2026-12-22): give Mike the rule he asked for, warn him plainly, and be ready to switch to the 3-stack mean above 2 SD if he changes his mind. `onset_rules` holds every rule compared; z is used only there and in `responds_2sd`. Undershoot is only meaningful against controls at the same times. `features.py` (fitted onsets etc.) is the first pass behind the archived capillary reports only; `light_deep.py` reuses its group traces and matched bins.
- **Measurements per imager (`measurements.py`, asked by Qinwen and Mike 2026-12-22):** the imagers chose capillaries of the same widths (median 3.6-4.2 um) and their raw Vasometrics lines are equally clean, so neither explains the peak differences; taking the median line instead of the mean moves nothing. Figures go in the data overview (one per imager) and the imager report (the three together).
- **Stats unit:** vessels are nested in mice. Never treat vessels or stacks as independent mice. Post-CO2 constriction is about as large as control drift (±5%), so judge it against the range control mice drift over at matched time points.
- **Other imagers (Stella, Yingshan; 6 more `.mat` files in the same folder):** no frame clock, sensor log or imaging settings, only an Air/CO2_10 label per row (`Var1`). `export_mat` exports only `Qh_*.mat` by default; export the others to `data/export_others/` (pattern in the script's help). `imagers.py` compares them with Qinwen's ([report](reports/imager_comparison.md)): Yingshan's time features are in seconds (each capillary timed within its stack by `plane_fraction`), Stella's are filled for the 5 sessions in `results/tiff_timing.csv` and empty for the other 7, and the peak needs no times; earlier notes: [`reports/archived/other_imagers_and_updates_2026-12-10.md`](reports/archived/other_imagers_and_updates_2026-12-10.md). In 4 of Yingshan's vessel tables the headers are shifted against the data, so the `Mean` column is not the mean: find it by content (`imagers.mean_column`). In 4 of Stella's, one row (always the last) is shifted one column left: `imagers.unshift_rows` rebuilds it from the line measurements. Their `.mat` holds no timestamp at all (`ReadTables` = "NA"). Yingshan's answers (2026-12-18, 12-21) settle Yingshan's: one continuous recording, 30 s per stack (25 s on 25 Apr), planes at a constant rate (time a capillary within its stack), CO2 from the first labelled row with negligible delay; Yingshan's metadata fixes are in `imagers.OTHERS_FIX`, and recordings where the mouse woke up are dropped (`OTHERS_WOKE`, the user's call, as for 0903M9). Stella's answers (2026-12-22): all 12 sessions Dura On, light KX, CO2 (236 too), CO2 from the first labelled row, same gas set-up as Yingshan's; fixes in `imagers.OTHERS_FIX`. Six sessions that end 8-17% up without a known waking (five of Stella's, Yingshan's M8) count for the peak only (`PEAK_ONLY`, the user's call); this selects on the outcome, so always say that undershoot results cover only sessions that came back. Stella's stack interval varies by session, 28-51 s: never compute times from a single value. `tiff_timing.py` reads it from the TIFF headers (Mike, 2026-12-29; the 5 sessions at 100-200 um); the 7 without TIFFs get 30 s for window lengths only (check 8 in `imagers.py`: 45 s changes no conclusion). Stella's other TIFF folders (M3, M5, M6, M8, 742 on 12 Jun, the baselines) are in no `.mat` file: ignore them. The TIFFs agree with Yingshan's 30 / 25 s, which stay in use (the user's call). Their mouse names (M2, M4, 131…) collide with Qinwen's and each other's, with different birth dates: don't match animals by name. The one shared mouse is 131 (Stella confirmed; `SAME_ANIMAL`). Stella settled the birth dates of 131 (9 Feb 2026) and 738 (5 Jan 2026); 236's (16 months old at imaging) is in question: check before using age.
- **Anesthesia:** the file decides the group (`FILE_GROUP`; `SESSION_ANES` for exceptions, none now). 20260920M4's metadata says "Light KX", but Qinwen confirmed it is a deep-KX CO2 session (2026-12-16): trust the file over that label. 0921M6's gas rose during the break before the CO2 run, so its onsets are left out (`ONSET_NOT_IMAGED`). `TotalAnesthesia` = weight × 0.01 is a dose, not a depth measure. Per-stack HR/RESP are in `_cycles.csv`.
- **Reports (`reports/`):** follow the `analysis-reports` skill (from `minimalistic-writing-skills`); the rest of this point is the project's short version. Update the report that owns the question instead of adding a new one. No need to keep a date in a live report's name: its first line says when it was last revised, and the history is in git and the work log. Each opens with a line on the code and numbers behind it, then a numbered list of the questions it answers, then a summary whose points carry those numbers (definitions the whole report rests on come first in it). Keep figures and results together without interruption: assumptions, methods and the reasoning behind rules (e.g. false-alarm rates that justify a threshold) go after the results, in an end appendix or, where a report needs it, a separate Methodology section. Describe the current state only, no revision history. Name Mike where a method, definition or data layout is his, not as the owner of a question. A superseded report moves to `reports/archived/` with a date added to its name (frozen snapshots; several of one report may sit side by side), and nothing links to it as current. Keep `reports/README.md` reader-facing: an index for Mike, no notes for us.

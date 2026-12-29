# Project Overview

This document orients a new agent (or human collaborator) to the codebase. It's the single most valuable artifact for getting useful work done quickly. Keep it current — when the active code path changes, update the relevant sections here.

## What This Repo Is

Analysis of 2-photon capillary diameter time series under inhaled CO2, for Mike G. (collaborator), started December 2026. Mice under light or deep ketamine/xylazine breathe ~10% CO2 for 5 min between a 5-min baseline and a 10-min recovery. Diameters were measured per z-stack with the Vasometrics plugin in FIJI and collated by Mike into MATLAB `ImagerStruct` files.

Two steps: [`export_mat.m`](export_mat.m) (MATLAB) flattens the `.mat` files into CSVs in `data/export/`. [`capillary_co2.py`](capillary_co2.py) (Python 3.11: numpy, pandas, matplotlib) computes relative diameter, CO2 timing from the sensor, per-vessel and per-mouse summaries, and the figures. [`features.py`](features.py) then computes the per-vessel response features Mike asked for (onset, peak, recovery, time dilated, matched-time constriction). This is a first pass at his proposed definitions; it backs the 2026-12-11 report. [`feature_definitions.py`](feature_definitions.py) holds the definitions in use, with Mike's onset rule of 2026-12-22. [`measurements.py`](measurements.py) checks what each imager measured, against the raw Vasometrics line measurements.

## Data Conventions

The experiment itself (what 10% CO2 means, the runs and breaks, z-stacks, depth bands, Vasometrics, the biology) is explained in [`background.md`](background.md). What the code assumes:

- **Run = `dataset`** 1 / 2 / 3 = baseline / CO2 (a 2nd baseline in controls) / recovery. The breaks between runs are not imaged; the figures show them as grey columns.
- **Row = stack = time point.** `VasometricExcel` row i is the i-th stack of the session across all runs, timed from `_cycles.csv`. Times are s from the first baseline frame. `capillary_co2.py` uses the stack midpoint (`t`); `features.py` uses the middle of the vessel's depth band within the stack (`t_v`, from the ROI path), assuming plane 1 is imaged first.
- **CO2 times come from the sensor log** (2 readings per s, sharing 1-s time stamps: keep both). There are no valve times. `co2_rise_s` = first reading of the unbroken climb ≥ `CO2_RISE_PCT` (0.1%); `co2_on_s` / `co2_off_s` = first / last reading ≥ `CO2_LO_PCT` (9%). Onsets are timed from the rise start; peak and recovery from `co2_off_s`. Controls get pseudo times from the CO2 sessions' median offsets to the run boundaries. Definitions: [`reports/feature_definitions.md`](reports/feature_definitions.md#the-four-co2-times); per-session times: `results/co2_timing.csv`.
- **Relative diameter** = `Mean_microns_` ÷ the vessel's dataset-1 mean; capillary = baseline ≤ `MAX_CAPILLARY_UM` (6 µm).

## Active Runtime Path

Describe the path from "user invokes the app" to "result". List each layer briefly with a pointer to the relevant file.

### 1. Entrypoint

[`export_mat.m`](export_mat.m), `export_mat(SRC, OUT, PATTERNS)`

- Loads the `.mat` files in SRC that match PATTERNS (default `Qh_*.mat`, Qinwen's) and writes `_mice.csv`, `_meta.csv`, `_cycles.csv`, one CSV per vessel and one raw CO2 log per session to OUT (default `data/export/`). See [User Data Expectations](#user-data-expectations).
- Run only when the source data change.

### 2. Main module

[`capillary_co2.py`](capillary_co2.py), `main()`; options `--export DIR` and `--dataset NAME` (writes to `results/NAME/` and `figures/NAME/`).

- `build_long`: one row per vessel × stack with time, run (dataset) and stack number. Drops vessels whose row count doesn't match the stack count, and the sessions in `EXCLUDE_MICE`. Vessels over `MAX_CAPILLARY_UM` are flagged in `vessel_table` and left out of the rest.
- `add_relative`: diameter ÷ the vessel's baseline mean; phase labels (`B`, `C_early`/`C_late` = CO2 stacks 1–4 / 5+, `R_early`/`R_mid`/`R_late` = recovery stacks 1–8 / 9–16 / 17+).
- `co2_timing` / `timing_table`: the CO2 rise start (≥ `CO2_RISE_PCT`, 0.1%) and the ~10% CO2 period from the sensor log (first / last reading ≥ `CO2_LO_PCT`, 9%), CO2 mostly cleared (first reading < `CO2_CLEAR_PCT`, 1%, after that), rise and washout times, and a `note` for sessions not cleanly at ~10% (`co2_note`). See [Data Conventions](#data-conventions).
- `event_times`: the rise start and the ~10% period's start/end for CO2 sessions, or pseudo times for controls (run boundaries + the CO2 sessions' median offsets), plus `cone_s` (the CO2 recording's last frame, where the nose cone comes off: `cone_off_s`) and `rec_s` (the recovery recording's first frame) for every session. Also used by `features.py`, `feature_definitions.py` and `imagers.py`.
- `fall_table`, `cone_off_s`, `breathed`: how the sensor falls once the cone is off, and the part of the sensor log the figures may show (up to the cone).
- `vessel_table`, `mouse_table`, `latency_table`: per-vessel phase medians and dilation/undershoot flags (3 baseline SDs, 3 consecutive stacks); per-mouse medians and fractions; onset/peak/recovery times of each CO2 mouse's median trace.
- `plot_heatmaps`, `plot_traces`, `plot_co2_fall`: the three figures (PNG + PDF). Heatmaps and traces put t = 0 at each session's CO2 rise start (`event_times`; controls at their pseudo rise start, a grey dashed line); `plot_co2_fall` lines the sessions up on the recovery recording's start and on the start of the fall. Heatmaps have a CO2 sensor strip above each mouse (`_mouse_panels`, `_sensor_strip`) carrying the CO2 time lines (`CO2_MARKS` and `CONE_MARK`, `_mark_co2`: orange rise start and CO2 on, violet nose cone off) and grey run breaks (`_mark_gaps`); the heatmap itself has no markings, and its breaks are blank columns (`_cell_edges`). Traces put the sensor on a right-hand axis (`twinx`, 0% at the panel's bottom; none for controls), thin and transparent over the diameter traces, with the lines and grey breaks across the whole panel. In both, the sensor is drawn only up to the cone coming off (`breathed`); after that it reads the gas line emptying, so only `plot_co2_fall` shows it. Each run is its own line segment, so the breaks stay empty.

[`features.py`](features.py), `main()`; same options. Imports the loading from `capillary_co2.py`.

- `add_vessel_times`: times each vessel at its depth band within the stack. `event_times` is `capillary_co2.event_times`. Onsets and fits are timed from the rise start.
- `vessel_features` (first pass, not the current definitions): threshold onsets (z ≥ 2, one stack or two in a row), fitted onset (`response_model`/`fit_onset`), peak, recovery, time dilated.
- `detection_rates` (controls = false positives), `mouse_medians`, `normalization_table`, `matched_bins`/`constriction_table` (mixed model per 2-min bin, light KX).
- First pass (2026-12-09); it backs the archived capillary reports. Later analyses use `feature_definitions.py` instead. `plot_group_traces`, `plot_constriction` take a `fig_name` so `light_deep.py` can reuse them.

[`feature_definitions.py`](feature_definitions.py), `main()`; `--export`, and `--others` for the other imagers' export. Imports `capillary_co2.py` and `features.py`.

- `vessel_features(t, rel, base, rise, off, rec)`: **the definitions in use** ([report](reports/feature_definitions.md)): every feature reads a 3-row running mean of relative diameter. `dilation_line` = its highest value within the baseline; onset = the first value above it (Mike, 2026-12-22), recovery = the first back at or below it, timed from `rec`, the recovery recording's start (Qinwen, 2026-12-22). Peak and undershoot = the extremes. `responds_2sd` keeps the previous rule (2 rows at ≥ 2 SD) as a stricter check; `onset_rules` lists every rule compared. Works on any imager's rows once they have times.
- `literal_features`: Mike's proposals as written, for comparison only. The `*_check` functions produce the report's tables; `plot_examples` its figure.

[`light_deep.py`](light_deep.py), `main()`; `--export`, `--others`. Light vs. deep KX ([report](reports/capillary_diam_response.md)), with Stella's and Yingshan's animals beside Qinwen's (`other_imagers`, `other_groups`, `other_recovery`): per-mouse features (`feature_definitions.mouse_medians`), group medians and Mann-Whitney over mice, the animals in both groups, `features.py`'s group traces, and constriction as each mouse after the recovery recording starts against the control mice's range (`after_off_by_mouse`, `control_range`, `prediction_interval`, `plot_after_off`; `features.constriction_table` kept as a check).

[`imagers.py`](imagers.py), `main()`; `--export` and `--others`. Imports all three above. Qinwen vs. Stella vs. Yingshan ([report](reports/imager_comparison.md)).

- `session_table`/`session_group`: Mike's four groups from each session's metadata, Dura On only, with the reason a session is left out. `animal`: imager + name + birth date; names are not matched across imagers, except 131 (`SAME_ANIMAL`).
- `other_vessels`: the other imagers' rows, timed by `row_seconds` (Yingshan's 30 s / 25 s are Yingshan's own, so Yingshan's `TIMES` are reported, each capillary timed within its stack by `plane_fraction`; Stella's come from `results/tiff_timing.csv` through `stella_intervals`, each capillary at the middle of its stack; Stella's sessions not in it use 30 s for window lengths only, which `interval_check` repeats at 45 s, and their `TIMES` are left empty: the `timed` column). `unshift_rows` rebuilds rows whose values sit one column left of their headers. `fix_metadata` applies the imagers' corrections (`OTHERS_FIX`); `PEAK_ONLY` sessions get no undershoot; `woke_recording` marks capillaries from recordings in which the mouse woke up (`OTHERS_WOKE`), which `load_all` drops unless `keep_woke`. `mean_column` finds the mean diameter by content, because 4 of Yingshan's tables have shifted headers. `band_middle`: Stella's depth is the bottom of the session's band.

[`tiff_timing.py`](tiff_timing.py), `main()`; `--tiffs`, `--others`. Reads the headers of the TIFFs Mike copied (four per recording, under `Stella/` and `Yingshan/` beside the `.mat` files) into `results/tiff_timing.csv`: seconds per stack, stack duration, drift. `SESSIONS` maps each folder to its `.mat` session, and `check_rows` requires as many timepoints as the session has rows. `imagers.py` uses the table for Stella's sessions only. **When more of Stella's arrive:** add their folders to `SESSIONS`, rerun this, then `imagers.py`, `light_deep.py`, `correlations.py` and `measurements.py`.

[`correlations.py`](correlations.py), `main()`; same options. Imports `imagers.py`.

- `prepare`: CO2 capillaries of one group, features as percentages; vessel-level covariates also centred within the animal, so a slope can't pick up differences between animals or sessions.
- `slopes`: each covariate at the level it varies at — mixed model for vessel-level ones (reporting how many animals inform the slope), `exact_spearman` over animals for bodyweight. `same_slope`: covariate x imager interaction. `anesthesia_check`, `spread`.

- `animal_table`, `imager_summary`, `who_table`, `imager_model` (capillaries nested in animals), `checks` (sampling rate, depth), `end_level` (sessions that never return to baseline).

### 3. Outputs

- `results/summary.txt`: every number in one text file; `measurements.txt` and `measurements.csv` from `measurements.py`. `vessel_summary.csv`, `mouse_summary.csv`, `co2_timing.csv` and `response_latencies.csv` hold the tables. From `features.py`: `features_summary.txt`, `vessel_features.csv`, `constriction_matched.csv`. From `feature_definitions.py`: `feature_definitions.txt`. From `light_deep.py`: `light_deep_summary.txt`. From `imagers.py`: `imagers_summary.txt`, `imagers_animals.csv`, `imagers_sessions.csv`. From `tiff_timing.py`: `tiff_timing.csv`, an input of `imagers.py`. From `correlations.py`: `correlations_summary.txt`, `correlations_slopes.csv`.
- `figures/heatmaps_relative_diameter`, `traces_relative_diameter`, `co2_fall`; from `features.py`: `features_group_traces`, `features_example_fits`, `features_normalization`, `features_constriction`; from `feature_definitions.py`: `feature_definitions_example`; from `light_deep.py`: `light_deep_group_traces`, `light_deep_constriction`; from `imagers.py`: `imagers_peak_per_animal`, `imagers_traces`; from `correlations.py`: `correlations_slopes`; from `measurements.py`: `measurements_qinwen` / `_stella` / `_yingshan` / `_light_kx` and `traces_yingshan` / `_stella` (`.png`, `.pdf`).
- `reports/`: living write-ups, written by hand from `results/` and `figures/`.

## Repo Structure Map

```text
capillary-CO2-analysis/
|- AGENTS.md
|- CLAUDE.md                 # pointer to AGENTS.md
|- project_overview.md
|- background.md             # the experiment and the biology, plain terms (authored)
|- README.md
|- export_mat.m              # .mat -> CSV (MATLAB)
|- capillary_co2.py          # the analysis: loading, overview tables and figures
|- features.py               # per-vessel response features, first pass (imports capillary_co2)
|- feature_definitions.py    # the chosen feature definitions and the checks behind them
|- light_deep.py             # light vs. deep KX with the chosen definitions
|- tiff_timing.py            # stack times from Stella's and Yingshan's TIFF headers
|- imagers.py                # Qinwen vs. Stella vs. Yingshan
|- correlations.py           # response features vs. vessel and mouse properties
|- measurements.py           # what each imager measured: diameters and raw line measurements
|- tests/test_capillary_co2.py
|- data/export/              # CSV export (git-ignored, regenerate)
|- results/                  # tables + summary.txt (tracked)
|- figures/                  # PNG/PDF (tracked)
|- reports/                  # living write-ups (Markdown)
|- treaty_docs/
|  |- treaty_conventions.md
|  |- next_steps.md
|  |- work_log.md
|  |- work_log_archive/
|- .copier-answers.yml       # treaty template pin
```

## What Looks Active vs. Legacy

This section and the next are the two maps that keep an agent from editing the wrong file. Use whichever fits this repo — most benefit from both.

Many repos accumulate parallel implementations during refactors; without an explicit map, an agent will frequently edit the superseded copy.

### Active / relevant now

- [`export_mat.m`](export_mat.m)
- [`capillary_co2.py`](capillary_co2.py)
- [`features.py`](features.py)
- [`feature_definitions.py`](feature_definitions.py)
- [`light_deep.py`](light_deep.py)
- [`imagers.py`](imagers.py)
- [`correlations.py`](correlations.py)
- [`tests/test_capillary_co2.py`](tests/test_capillary_co2.py)

### Likely older or secondary

- None yet.

## Authored vs. Derived

The other axis: which files are written by hand, and which are regenerated from something else. Editing a derived file is worse than editing a legacy one — the change looks like it worked, then silently disappears the next time the generator runs.

Applies to any repo with codegen, migrations, lockfiles, compiled assets, extracted state, or build output.

### Authored — hand-edit these

- [`export_mat.m`](export_mat.m): generates `data/export/`.
- [`capillary_co2.py`](capillary_co2.py), [`features.py`](features.py), [`feature_definitions.py`](feature_definitions.py), [`light_deep.py`](light_deep.py) and [`imagers.py`](imagers.py): generate `results/` and `figures/`.
- [`reports/`](reports/): hand-written; quote numbers from `results/`. Five living reports, one per purpose (the data overview first), updated in place; superseded ones go to `reports/archived/`. Conventions: `AGENTS.md` (Project-Specific Reminders, Reports).
- [`background.md`](background.md): hand-written, no results; open questions live in the [data overview](reports/data_overview.md#questions).

### Derived — never hand-edit; regenerate instead

- `data/export/`: regenerate with `matlab -batch "export_mat"`. The source of truth is Mike's `.mat` files.
- [`results/`](results/) and [`figures/`](figures/): regenerate with `python capillary_co2.py && python features.py && python feature_definitions.py && python light_deep.py && python imagers.py && python correlations.py`.
- [`.copier-answers.yml`](.copier-answers.yml): written by `treaty init` / `treaty update`.

## Tests And Fixtures

- [`tests/`](tests/): fast unit tests on synthetic inputs (run detection, the CO2 rise start, the ~10% CO2 period and its notes, heatmap break columns, baseline normalisation, phase labels). They don't read real data.
- No fixtures. The real data live outside the repo (below).

## User Data Expectations

If the application consumes external data, document the expected schema here.

Source (read-only, Mike's): `/gpfs/fs3/archive/dkell12_lab/BrainFlowZZZ/Mike_G/Capillary Diameter CO2/` holds `Qh_light KX_.mat`, `Qh_deep KX_.mat` and `Qh_deep KX_with_redose.mat` (MATLAB v5). Each has one `ImagerStruct` with `NameOfImager`, `SessionName`, `Description` (empty), `Analysis` (empty) and `Mouse(ii)`, one entry per imaging session:

- `Name` (`yyyymmddMn`; the same `Mn` on different dates may or may not be the same animal), `Path` (original Windows paths).
- `Metadata`: Sex, Genotype, Weight, Dura, DateOfBirth, DateOfSurgery, ImageSession, TotalAnesthesia (= weight × 0.01), WakeUp, RecordingTime, CO2Determination (`CO2 Sensor - Tiff Avg` or `Only Baseline`), DateOfImaging, AnesthesiaClassification.
- `Vessel(kk)`: `VasometricExcel` (table: `Var1`, `Frame`, `Mean_microns_`, `SD`, `Line1..LineN`; one row per z-stack), `Depth` (bottom of the ROI depth band; bands are mostly 30 slices but 40/50 in some mice), `Artery`/`Vein`/`UnknownVesselDetermination` flags with orders, `Path` (ROI CSV). Empty for 9 of 20 sessions.
- `ReadTables.ResultExcel`: Dataset, Cycle, HR, RESP, SensorMean, SensorMax per stack.
- `ReadTables.Matlab`: `TiffDataset(k)` per run (folder name, `XML.timing.clockTime` per frame, `stackNumber`, scan/optics/imaging settings), `SensorDataset_CO2` (`TimeDateTime`, `CO2Signal` raw, ÷1000 = %; absent in `Only Baseline` sessions), `SensorToTiff` (CO2 per frame/stack), `result` (HR, RESP, sensor per stack), physiology settings.

Exported CSV columns are documented at the top of [`export_mat.m`](export_mat.m).

## Practical Mental Model

If you only want to understand the current product, read files in this order:

1. [`README.md`](README.md)
2. [`background.md`](background.md): the experiment and the biology in plain terms
3. [`reports/data_overview.md`](reports/data_overview.md): what the data look like and the open questions
4. [`results/summary.txt`](results/summary.txt): the current numbers
5. [`capillary_co2.py`](capillary_co2.py): top docstring, then `main`
6. [`treaty_docs/next_steps.md`](treaty_docs/next_steps.md)

## Questions Worth Clarifying Later

Not blockers, just places where intent would help future agents:

- The full list of open questions about the data is in the [data overview](reports/data_overview.md#questions). Those that change the code:
- Which mice are the same animal across light/deep/redose sessions (repeated-measures design?).
- Whether the "Only Baseline" sessions 0831M3 and 0902M7 really had no CO2.
- Frame clock vs. `TiffDataset.startTime` (~20 s apart) as the true run start.
- Feature definitions (onset, peak, time dilated, recovery, constriction). The capillary cut-off is 6 µm (Mike, 2026-12-10).

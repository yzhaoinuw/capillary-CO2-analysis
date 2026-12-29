# Capillary diameter under inhaled CO2

Analysis of 2-photon capillary diameter measurements (Vasometrics plugin, FIJI) in mice that breathe ~10% CO2 for 5 min and then recover. Data from Mike G. (collaborator; imaging by Qinwen Huang), December 2026.

The goal is per-vessel response measures relative to baseline: diameter over time, dilation onset, time and size of the peak, time spent dilated, time to recover, and any constriction after CO2. Mike then wants to relate these to anesthesia depth (light vs. deep ketamine/xylazine, KX) and baseline diameter.

## Current state: capillary diameter response (2026-12-11)

- 20 imaging sessions in 3 files; **18 have diameter data**. Analysed: light KX 4 CO2 + 4 control sessions, deep KX 6 CO2 + 3 control (430 capillaries). The two redose sessions have no vessel measurements yet; 0903M9 is excluded (woke up). The group assignments are as Qinwen confirmed them (2026-12-16).
- One diameter per vessel about every 22 s (one z-stack): ~5 min baseline, ~5 min CO2, ~10 min recovery.
- CO2 times come from the sensor log: the rise start (when it leaves room air) and the ~10% period, from the first to the last reading ≥ 9%. Dilation onsets are timed from the rise start.
- CO2 dilates capillaries under both light and deep KX: the median responding capillary peaks at +19% (light) and +17% (deep), and no control capillary shows sustained dilation. A small dip below baseline after CO2 is not yet distinguishable from the drift in controls.

**Write-ups for Mike** live in [`reports/`](reports/) — five living reports, one per purpose, updated in place ([index](reports/README.md)):

| Report | What it answers | Numbers |
|---|---|---|
| [`data_overview.md`](reports/data_overview.md) | the data: what each imager's files hold, the raw traces per mouse and the CO2 sensor, data problems, open questions about the data | [`summary.txt`](results/summary.txt), [`co2_timing.csv`](results/co2_timing.csv) |
| [`capillary_diam_response.md`](reports/capillary_diam_response.md) | light vs. deep KX, and constriction after CO2 | [`light_deep_summary.txt`](results/light_deep_summary.txt) |
| [`feature_definitions.md`](reports/feature_definitions.md) | how each response feature is measured, and why where it differs from Mike's proposal | [`feature_definitions.txt`](results/feature_definitions.txt) |
| [`imager_comparison.md`](reports/imager_comparison.md) | whether Qinwen, Stella and Yingshan get the same answer | [`imagers_summary.txt`](results/imagers_summary.txt) |
| [`correlations.md`](reports/correlations.md) | what the response depends on: features vs. vessel and mouse properties | [`correlations_summary.txt`](results/correlations_summary.txt) |

Superseded write-ups are in [`reports/archived/`](reports/archived/).

| Figure | Files |
|---|---|
| Relative diameter, every vessel, per mouse, with the CO2 sensor above | `figures/heatmaps_relative_diameter.{png,pdf}` |
| Relative diameter traces and per-mouse median | `figures/traces_relative_diameter.{png,pdf}` |
| The end of CO2 on the sensor (after the nose cone is off), every session | `figures/co2_fall.{png,pdf}` |
| Mean response per group, relative and z-score | `figures/features_group_traces.{png,pdf}` |
| Example vessels with the model fit and onsets | `figures/features_example_fits.{png,pdf}` |
| Peak vs. baseline diameter and noise | `figures/features_normalization.{png,pdf}` |
| CO2 − control after CO2 off, matched times | `figures/features_constriction.{png,pdf}` |
| The seven response features on an example CO2 and control capillary | `figures/feature_definitions_example.{png,pdf}` |
| Peak per animal, by anesthesia group and imager | `figures/imagers_peak_per_animal.{png,pdf}` |
| Response traces per animal, by group and imager | `figures/imagers_traces.{png,pdf}` |
| Peak and undershoot against baseline diameter, depth and bodyweight | `figures/correlations_slopes.{png,pdf}` |
| Capillary diameters and raw line measurements, per imager | `figures/measurements_{qinwen,stella,yingshan,light_kx}.{png,pdf}` |
| Relative diameter traces per session, Yingshan and Stella (the sessions with known stack times) | `figures/traces_{yingshan,stella}.{png,pdf}` |

## Run

Two steps: MATLAB reads the `.mat` files (they hold MATLAB tables, which Python can't read) and writes CSVs to `data/export/`; Python does the rest.

```
module load matlab/r2024b && matlab -batch "export_mat"     # -> data/export/ (git-ignored)
module load miniforge3/25.11.0-1 && conda activate glucose_ne_spectra
python capillary_co2.py                                      # -> results/ + figures/
python features.py                                           # first-pass features (2026-12-11 report) -> results/ + figures/
python feature_definitions.py                                # the chosen feature definitions and their checks
python light_deep.py                                         # light vs. deep KX with the chosen definitions
python tiff_timing.py                                        # stack times from Stella's and Yingshan's TIFF headers -> results/tiff_timing.csv
python imagers.py                                            # imager comparison (needs data/export_others/)
python correlations.py                                       # features vs. vessel and mouse properties
python -m pytest -q tests
```

`export_mat(SRC, OUT)` and `python capillary_co2.py --export DIR --dataset NAME` handle another data drop. `export_mat` reads only Qinwen's `Qh_*.mat` files by default; `export_mat(SRC, OUT, PATTERNS)` exports others (the other imagers' files have no timing or sensor data, so `capillary_co2.py` can't analyse them yet).

## Input

`/gpfs/fs3/archive/dkell12_lab/BrainFlowZZZ/Mike_G/Capillary Diameter CO2/*.mat`, each with one `ImagerStruct`. Diameters are in `ImagerStruct.Mouse(ii).Vessel(kk).VasometricExcel`: one row per z-stack, one `Line<##>` column per cross-section, plus `Mean_microns_`. Timing, physiology and the CO2 sensor log are in `Mouse(ii).ReadTables.Matlab`. Details: [`project_overview.md`](project_overview.md#user-data-expectations). The data stay outside this repo.

## Method in brief

- Relative diameter = each stack's `Mean_microns_` ÷ that vessel's mean over the baseline run.
- CO2 rise start = the first reading of the sensor's unbroken climb from room air (≥ 0.1%); dilation onsets are timed from it. CO2 on/off = the first and last reading ≥ 9% (the ~10% CO2 period), which bound the search for an onset. Recovery and the undershoot are timed from the start of the recovery recording. The gas valve times are not recorded. Sessions that peak under 10%, plateau outside 9–11% or rise slowly get a note. The imaging runs are recording starts and stops, not gas events: see [`background.md`](background.md). Definitions: [`reports/feature_definitions.md`](reports/feature_definitions.md#the-four-co2-times); per-session times: `results/co2_timing.csv`.
- Response features read a 3-stack running mean of relative diameter. A vessel is dilated while that mean is above its *dilation line*, the highest such mean within its own baseline; onset and recovery are the first crossings up and down. Definitions and the rules compared: [`reports/feature_definitions.md`](reports/feature_definitions.md).
- The overview tables in `summary.txt` use a separate, stricter flag: "dilates" = above baseline + 3 SD for 3 stacks in a row during the CO2 run, "undershoot" = below baseline − 3 SD for 3 stacks in a row from the 5th recovery stack on.
- Exclusions: 6 vessels in 20260901M4 have one row fewer than there are stacks, so they can't be timed. 20260903M9 woke up at ~17.5 min and is left out.

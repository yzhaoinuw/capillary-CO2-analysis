# New data from other imagers, the 6 µm cut-off and the 10% CO2 line

*2026-12-10. Code: [`export_mat.m`](../../export_mat.m), [`capillary_co2.py`](../../capillary_co2.py). The new files are exported with `export_mat(SRC, 'data/export_others', {'Baseline*.mat', 'Capillary*.mat', '*summary.mat'})`. They are not in the analysis yet; the comparison below was run as a one-off script on that export.*

> **Update 2026-12-11:** the CO2 times are no longer the halfway crossings. Dilation onsets are now timed from the CO2 rise start (the sensor leaves room air, ~18 s before the old halfway time), so they come out 11–16 s longer than below (median over responding vessels: first stack above 2 SD 37 → 53 s, fitted onset 22 → 33 s). CO2 on/off is now the first / last sensor reading ≥ 9% (the ~10% period), so peak and recovery times shift by about 10 s. Detection rates and conclusions hold. The heatmaps and traces now show the sensor above each mouse, with the rise start dotted and the ~10% period solid/dashed; the dotted 10% line is gone. Definitions: [`experiment_background.md`](../../experiment_background.md#the-gas-what-10-co2-means); per-session times: [`co2_timing.csv`](../../results/co2_timing.csv).

## Summary

- **Six new files from two more imagers:** Stella (3 files, one per depth band: 0–100, 100–200 and 200–300 µm) and Yingshan (light KX, deep KX and one baseline-only session). Together they add 28 sessions and 263 vessels, against Qinwen's 11 sessions and 339 vessels with data.
- **The biggest difference: the new files have no timing or CO2 sensor data.** Qinwen's files carry the microscope's frame clock, the CO2 sensor log, heart rate and breathing, and the imaging settings. The new files only have the diameter table, with each row labelled "Air" or "CO2_10". So we know the order of the measurements but not their times, and CO2 on/off only to the nearest row. We also can't check what CO2 level was reached.
- **Protocols differ in row count.** Yingshan's sessions are 10 air / 10 CO2 / 20 air rows, or 12/12/26 in April. Stella's vary from 24 to 56 rows, including two 1-hour recordings. Qinwen's are 13/13/26–28 at about 22 s per row.
- **Measurements look comparable.** Capillaries are 3.6–4.2 µm (median), and baseline noise is similar (2.5% for both new imagers vs. 3.0% for Qinwen). Yingshan measures each vessel with about twice as many cross-section lines.
- **Metadata need checking before pooling:** 7 sessions in the KX files say "No Anesthesia". Stella's dose is in a different unit. One session is marked "Only Baseline" but its rows say CO2. Some mouse names (M2, M4, M7, M8, 131) are shared between imagers but appear to be different animals. See [Questions](#questions-for-mike-and-the-imagers).
- **Capillary cut-off is now 6 µm** (was 8 µm). 28 of Qinwen's 294 vessels are left out (was 12). Results barely change. See [below](#capillary-cut-off-6-µm).
- **The heatmaps now mark when CO2 reaches 10%** (dotted line). Two CO2 sessions never reach 10% on the sensor (peaks of 9.7% and 9.9%), so they have no line. See [below](#10-co2-line-in-the-heatmaps).

## What is in the new files

| Imager | File | Dates (2026) | Sessions | Vessels | Rows per session | Air / CO2 / air rows |
|---|---|---|---|---|---|---|
| Stella | Capillary Imaging in Depth 0-100um | 19 Jul | 4 | 45 | 40 | 9–11 / 11–12 / 17–19 |
| Stella | … 100-200um | 10–30 Jun | 5 | 48 | 24–40 | 6–11 / 7–11 / 8–20 |
| Stella | … 200-300um | 22 Jun, 23 Jul | 3 | 23 | 40, 50, 56 | 6–11 / 6–14 / 15–41 |
| Yingshan | Shallow kx summary | 25 Apr – 14 Jun | 10 | 94 | 40 or 50–51 | 10/10/20 or 12/12/26–27 |
| Yingshan | Deep KX summary | 20 Aug – 7 Sep | 5 | 43 | 40 | 10/10/20 |
| Yingshan | Baseline only | 24 Jun | 1 | 10 | 60 | 60 air |
| Qinwen (for comparison) | Qh_light/deep KX | 31 Aug – 20 Sep | 11 with vessels | 339 | 52–54 | 13 / 13 / 26–28 |

The names say "shallow" and "deep" KX, but Yingshan's "shallow" file includes vessels down to 200 µm. The name refers to the anesthesia depth, not the imaging depth.

## How the new data differ from Qinwen's

| | Qinwen | Stella | Yingshan |
|---|---|---|---|
| Time of each row | frame clock (~22 s per row) | **not in file** | **not in file** |
| CO2 on/off | sensor log (1 per s) | row label only | row label only |
| Heart rate, breathing | per stack | no | no |
| Imaging settings (zoom, pixel size, slices per stack) | in file (zoom 2, 0.35 µm/pixel, 151–171 slices) | **not in file** | **not in file** |
| Vessel depth | per vessel, 30–160 µm | one value per session (100, 200 or 300 µm, the bottom of the band) | per vessel, 0–200 µm; depth 0 = surface vessels (mostly 10–32 µm wide) |
| Cross-section lines per vessel (median) | 10 | 11 | 24 |
| Baseline diameter, capillaries (median) | 4.2 µm | 3.6 µm | 4.0 µm |
| Baseline noise, capillaries (median CV) | 3.0% | 2.5% | 2.5% |
| Vessels > 6 µm | 31 of 339 | 5 of 116 | 27 of 147 (many are depth-0 surface vessels) |
| Genotype | wild type | Prox1, THY1 | wild type (131: Prox1) |
| Artery/vein flags | mostly "unknown" | all "unknown" | 84–100% "vein", 0–13% "artery" |
| Anesthesia dose field | 0.20–0.28 (weight × 0.01) | 210–320 (about weight × 10) | 0.20–0.40 |

**What the missing timing means.** For Qinwen's data, the times come from the microscope and the sensor. They showed that CO2 reaches the mouse about 17 s after the CO2 run starts and leaves 27–65 s after it ends, which is often after recovery imaging has begun. With only row labels, the new data can be analysed in rows (for example "peak in the 6th CO2 row"), but not in seconds. Onset, time to peak and time to recover can't be compared with Qinwen's sessions until we know the time per row. The label also probably marks when the gas was switched, not when CO2 reached the mouse.

**Row counts don't fit one fixed interval.** For 5 min air, 5 min CO2 and 10 min recovery, Yingshan's 40 rows would be 30 s each, and Stella's 30 and 24 rows would be 40–50 s. Stella's 100–200 µm folders are named "5mins air, 5mins co2, 10mins reco", yet the air / CO2 / air split ranges from 11/8/11 to 7/8/15. So either the row interval or the run lengths differ between sessions.

**A rough look at the response, in rows.** These numbers are for capillaries ≤ 6 µm: the median diameter over the second half of the CO2 rows, relative to the air rows before them. Stella's sessions reach 1.06–1.13. Yingshan's reach 0.97–1.14, and the two redose sessions show essentially no response (0.97, 1.00). For comparison, Qinwen's CO2 sessions reach 1.07–1.18. Five of Stella's sessions are still ≥ 10% above baseline in their last 5 rows, including the 1-hour recording of 736. Without times, we can't tell whether this is slow recovery or CO2 still flowing.

**Smaller data issues:**

- Yingshan, Shallow M4: vessels 1–7 have 50 rows and vessels 8–16 have 51, so they likely come from two different recordings.
- Stella, 200–300 µm, 736: vessel 2 has an extra empty last row.
- Yingshan, F3 20260427, vessel 16: baseline diameter 0.55 µm, which is not plausible.
- The diameter column is named differently in each file ("Mean", "Mean (µm)", "Mean_microns"), and it changes even within one of Stella's sessions. Values look like µm throughout.

## Capillary cut-off: 6 µm

Mike's cut-off. Vessels wider than 6 µm at baseline are still listed in [`vessel_summary.csv`](../../results/vessel_summary.csv) (`capillary = False`), but they are left out of everything else. In Qinwen's data (without 0903M9), this removes 28 of 294 vessels instead of 12, leaving 266 capillaries.

What changes: the light-KX CO2 group goes from 120 to 110 capillaries and the light-KX controls from 117 to 112. The share of vessels with sustained dilation is 63% (was 64%) in light KX and 41% (was 43%) in deep KX. The feature report's conclusions all hold: false-positive rates, fitted onsets, z vs. relative size, and no constriction vs. controls at matched times. The numbers in the [2026-12-09 reports](capillary_diam_response_2026-12-09.md) were computed with the 8 µm cut. The current numbers are in [`summary.txt`](../../results/summary.txt) and [`features_summary.txt`](../../results/features_summary.txt).

## 10% CO2 line in the heatmaps

![Heatmaps](../../figures/heatmaps_relative_diameter.png)

*Every capillary, per mouse. Solid and dashed lines: start and end of the CO2 imaging run. Dotted line: when the CO2 sensor first reads 10%.*

- **The solid and dashed lines mark the imaging runs, not the gas.** Per the sensor, CO2 actually starts about 17 s after the solid line. It stops 27–65 s after the dashed line, which is why the dilation in the CO2 sessions runs past the dashed line. We can switch these two lines to the sensor's on/off times if that is clearer.
- **When 10% is reached:** 23–37 s after CO2 on in 0920M1 and 0902M6. In 0831M2, it takes 76 s, because CO2 stepped from about 7% to 13%. Per-session times are in [`co2_timing.csv`](../../results/co2_timing.csv) (`reach_target_s`).
- **0901M4 and 0908M1 never reach 10%.** Their sensor peaks at 9.7% and 9.9%, so they have no line. If Mike means "reaches its plateau" rather than exactly 10%, we can mark, for example, 95% of each session's plateau instead.

## Questions for Mike and the imagers

1. **Timing for Stella's and Yingshan's sessions:** do the original microscope files (with timestamps) and the CO2 sensor logs exist? If not, what is the time per row in each session? Without either, the new data can only be compared with Qinwen's in rows, not seconds.
2. **Imaging settings:** objective, zoom, pixel size, slices per stack and z-step for each imager. Differences in resolution change how a 4 µm capillary is measured.
3. **What does a row and its label mean?** Is each row one z-stack? Does "CO2_10" mark when the gas was switched?
4. **"No Anesthesia"** appears in 7 sessions inside the KX files: Yingshan's F6 0602, F5 0614, F4, deep-KX M2 and M4, and Stella's 736 (100–200 µm) and 131 (1-hour). Were these mice awake, or is the field wrong?
5. **Stella's 236 (100–200 µm)** is marked "Only Baseline", but 11 of its rows are labelled CO2_10. Is it a control?
6. **Animal identity:** Yingshan's M2, M4, M7 and M8 have different birth dates from Qinwen's mice of the same names, so are they different animals? Yingshan's M4 in April and M4 in August also have different birth dates. Mouse 131 appears for both Stella and Yingshan with different birth dates. We need IDs that are unique across imagers, because sessions from the same animal can't be treated as independent.
7. **Pooling:** should the three imagers' data be pooled, or analysed separately with imager as a factor? Stella's mice are transgenic (Prox1, THY1), and many animals were imaged several times.
8. **Artery/vein flags in Yingshan's files** (mostly "vein"): are they meaningful, or a default?

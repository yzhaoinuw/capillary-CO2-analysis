# Capillary diameter under CO2: first look at the data

*2026-12-09. Code: [`export_mat.m`](../../export_mat.m) then [`capillary_co2.py`](../../capillary_co2.py). Results: [`results/`](../../results/) and [`figures/`](../../figures/), all numbers in [`summary.txt`](../../results/summary.txt). Preliminary. Written to get oriented before the first call with Mike. Updated the same day with Qinwen's answers ([below](#answers-from-qinwen-2026-12-09)): 0903M9 and vessels over 8 µm are now left out, and the numbers below reflect that. Later updates (6 µm cut-off, CO2 times, all deep-KX data, figure changes) are listed in the [appendix](#updates); the numbers below are from 2026-12-09. Data sources, method and data issues are also in the [appendix](#appendix).*

## Summary

- **What's there:** 3 files, 20 imaging sessions, but **diameter data for only 11 of them** (345 vessels). After the exclusions, 10 sessions and 282 capillaries (14–51 per mouse) remain:

  | | CO2 | Control (no CO2) | Total |
  |---|---|---|---|
  | **Light KX** | 4 (+ 0903M9, excluded) | 4 | 9 |
  | **Deep KX** | 1 | 1 | 2 |

  The other 5 deep-KX CO2 sessions, 2 deep-KX controls and both redose sessions have CO2 and physiology logs, but their `Vessel` arrays are empty.
- **Sampling:** one diameter per vessel per z-stack, **about every 22 s**. Baseline is about 5 min (13 stacks), CO2 about 5 min (13 stacks) and recovery about 10 min (26–28 stacks). Each block is a separate imaging run, with 15–90 s gaps between runs that aren't imaged.
- **CO2 on/off times are known** from the sensor log (1 Hz, about 10% CO2 at plateau). CO2 rises 16–19 s after the CO2 run starts in most sessions. It goes off 27–65 s after that run ends, which is often after recovery imaging has started. It then washes out in about 40 s.
- **Baseline and dilation are clearly separate levels.** In CO2 mice the median vessel is 7–16% above baseline at the end of CO2, and the median-over-vessels trace peaks at +10 to +23%. Baseline noise of that median trace is 1–2%. 35–88% of capillaries per CO2 mouse show sustained dilation; no control vessel does.
- **A constriction after CO2 is likely in some mice, but it is small.** In 2 of 5 CO2 mice the median trace dips 4–7% below baseline in the minutes after CO2. Control vessels drift by about the same amount over 20 min, so this needs a time-matched comparison with controls before we call it.

![Relative diameter traces](../../figures/traces_relative_diameter.png)

*Figure 1. Diameter ÷ the vessel's baseline mean, per mouse (left axis). CO2 mice on top, controls below. Grey: single vessels. Black: median over vessels. Blue, right axis (CO2 mice only): the CO2 sensor. Vertical lines, orange while CO2 rises: rise start (dashed) and reaching 9% (solid); violet while it falls: last reading ≥ 9% (solid) and below 1% (dashed). Grey columns: breaks between imaging runs. Nothing is imaged there, so the lines stop.*

## Results

### CO2 timing

The sensor trace of each mouse with vessel data is in Figure 1. All 13 sensor logs, including the sessions without diameter data and the excluded 0903M9: [`co2_sensor.png`](../../figures/co2_sensor.png).

- **CO2 on:** the sensor crosses halfway 16–19 s after the CO2 run starts in 10 of 13 sessions, and 21 s and 27 s in 0901M4 and 0831M2. In 0921M6 it crosses 29 s *before* the run starts, so its onset was not imaged.
- **CO2 off:** 27–65 s after the CO2 run ends. In 9 of 13 sessions that is after the first recovery stack has started. CO2 is on (between the two halfway crossings) for 5.0–5.7 min, and 6.5 min in 0921M6.
- **Washout:** back to within 10% of baseline 33–43 s later.
- **Odd deliveries:**
  - 0831M2 stepped about 7% → 13% → 10.5% during the CO2 run.
  - Redose 0930M4 reached only about 6–7%.
  - Redose 0930M6 reached 13.4%.
- **Takeaway:** response timing should be measured from the sensor times, not the folder boundaries. Per-session times: [`co2_timing.csv`](../../results/co2_timing.csv).

### Dilation

![Heatmaps](../../figures/heatmaps_relative_diameter.png)

*Figure 2. Every vessel, per mouse (rows sorted by response at the end of CO2). Red = wider than baseline, blue = narrower. Blank columns: breaks between imaging runs, not imaged. The strip above each mouse is the CO2 sensor, with the same vertical lines as Figure 1.*

| Mouse | KX | Vessels | Median at end of CO2 | Sustained dilation | Peak of median trace | Onset after CO2 on | Peak vs. CO2 off |
|---|---|---|---|---|---|---|---|
| 20260920M1 | deep | 23 | +7% | 43% | +10% | 36 s | +1 s |
| 20260831M2 | light | 51 | +9% | 59% | +13% | 53 s | +14 s |
| 20260901M4 | light | 17 | +9% | 35% | +12% | 13 s | −214 s |
| 20260902M6 | light | 25 | +16% | 88% | +23% | 37 s | −105 s |
| 20260908M1 | light | 27 | +16% | 70% | +19% | 14 s | −155 s |

- **Sustained dilation** means above baseline + 3 SD for 3 stacks in a row during the CO2 run. In controls, 0 of 139 capillaries qualify.
- **Not two clean groups.** Responses form a continuum: a third to a half of the vessels in CO2 mice show no clear dilation, so the features will need a per-vessel noise threshold and a rule for calling a vessel a responder.
- **Not always a plateau.** In 2 of 5 mice the median is still rising when CO2 goes off, and peaks up to 14 s after. That matters for "time of peak" and "time spent dilated". Five minutes may be too short to reach steady state.
- **Back near baseline** (median within 3 SD of baseline) 45–103 s after CO2 off.

### Constriction after CO2

- **Dip in the median trace** 2–8 min after CO2 off: lowest at 0.93 (0831M2) and 0.96 (0920M1). In 0920M1 the median stays slightly low (0.97–0.99) until the end of the recording. The other three CO2 mice stay at about 0.97 or above.
- **Vessels with a sustained undershoot** (below baseline − 3 SD for 3 stacks, from the 5th recovery stack on):

  | Group | Vessels with undershoot |
  |---|---|
  | Light KX, CO2 | 18% |
  | Light KX, control | 14% |
  | Deep KX, CO2 (1 mouse) | 13% |
  | Deep KX, control (1 mouse) | 0% |

  Capillaries that dilated dip more often than those that didn't (24% vs. 7%). In light KX, CO2 and control rates are now about the same, so the undershoot is not yet distinguishable from drift.
- **Control drift:** control vessels drift ±5% over 20 min. 0920M2 and 0901M5 drift upward, and 0831M3 drifts downward late in the recording. That is the same size as the dip. A claim of constriction needs CO2 mice compared with controls at the same time points, preferably by mixed model with vessels nested in mice.
- **0903M9 had the deepest dip (0.91), but it came just before the mouse woke up.** It may be arousal rather than an effect of CO2. The mouse is now excluded.

## Questions for Mike

1. Where are the vessel measurements for the deep-KX CO2 sessions (0920M4, 0921M6–M9) and the two redose sessions? Are they coming?
2. Are the "Only Baseline" sessions deliberate no-CO2 controls? In particular, 0831M3 (`control\5minco2`) and 0902M7 (`control 5min co2`): was air run through the same line, or was CO2 given with the sensor off?
3. Are the light, deep and redose sessions the same animals? Can we get a mapping between mouse IDs across sessions?
4. How should anesthesia depth be defined beyond the light/deep label? Is it OK to use heart rate and breathing rate as a continuous measure?
5. Is the CO2 sensor clock synced to the microscope? Is the steady ~17 s delay from run start to CO2 rise just gas travelling down the line? Which is the right start time: frame clock or `startTime`?
6. How is each depth band turned into the image Vasometrics measures, and why do band sizes differ between mice? Can the same capillary appear in two bands?
7. Is 0903M9 usable up to the point it woke up? Which stack is missing for 0901M4 v7–v12?
8. Should vessels over about 8 µm be excluded? What do the artery/vein flags in 0908M1 mean? Are those capillaries on the arterial or venous side?
9. How should dilation onset and recovery be defined (a threshold relative to baseline noise)? Should constriction be judged against the controls at matching time points?

## Answers from Qinwen (2026-12-09)

Qinwen answered questions 1, 2, 3, 5, 6, 7 and part of 8. Questions 4 and 9 (anesthesia measure, feature definitions) are still open for Mike.

- **Deep-KX vessel data (Q1):** not finished; Qinwen will send them when they are measured.
- **Controls (Q2):** M3, M5, M7 and M8 are the control animals; the others got CO2. The "5min co2" folder names are just mislabelled. This confirms all four light-KX controls.
- **Same animals (Q3):** yes. The mouse number in deep KX is the same animal as in light KX (0920M1 = 0908M1, 0921M7 = 0902M7, and so on). This allows within-animal light-vs-deep comparisons. The redose sessions were not covered.
- **CO2 timing (Q5):** the sensor clock is not synced to the microscope, but sensor recording and imaging start together within 2–3 s. The ~17 s delay and the 30–60 s washout come from the gas set-up. So the sensor-based CO2 times stand, with ±3 s uncertainty (a stack is ~22 s).
- **Depth bands (Q6):** each band is z-projected and the projection is measured. Bands are wider where a capillary runs over a larger depth.
- **Large vessels (Q8):** vessels with larger baseline diameters are not capillaries. Capillaries can be grouped by baseline diameter. "Unknown" type means the capillary order is unknown.
- **0903M9 (Q7):** ~17.5 min is when it started to wake. Qinwen suggests excluding the animal, since it is the only one that woke. **Done.**
- **0901M4 v7–v12 (Q7):** measured by another student; Qinwen will check which stack is missing.

### Follow-up questions

1. **Control animals in the deep-KX session don't match.** In the deep-KX file, M7 and M8 (control animals) have CO2 sensor traces with a ~10% CO2 plateau, and M2 (a CO2 animal) is marked "Only Baseline" with no sensor log. Were the roles swapped in the deep-KX session, or is the metadata wrong? This decides whether 0920M2, currently the only deep-KX control with vessel data, is a control.
2. **Redose sessions:** are 0930M4 and 0930M6 the same animals as M4 and M6?
3. **Diameter groups:** which cut-offs should we use to group capillaries by baseline diameter? We currently treat 8 µm as the upper limit for a capillary.
4. **Projection type:** max-intensity or another projection?

## Next steps

- Agree on definitions with Mike (onset, peak, time dilated, recovery, constriction), then compute the 7 features per vessel. Use the sensor CO2 times, and use the median over lines rather than the mean, which is robust to bad lines.
- Statistics with vessels nested in mice (mixed models). Compare CO2 sessions with controls at matching time points.
- Anesthesia depth and baseline diameter as predictors, once the deep-KX vessel data arrive.

## Appendix

### Updates

These came after the report was written. The numbers in the main text are from 2026-12-09.

- **Update 2026-12-10:** the capillary cut-off is now 6 µm (Mike), not 8 µm. `results/` and `figures/` now use it, so their counts differ slightly from the numbers below; the conclusions hold. See the [2026-12-10 report](other_imagers_and_updates_2026-12-10.md#capillary-cut-off-6-µm).
- **Update 2026-12-11:** the CO2 times are no longer the halfway crossings. Dilation onsets are now timed from the CO2 rise start (the sensor leaves room air, ~18 s before the old halfway time), so they come out 11–16 s longer than below (median over responding vessels: first stack above 2 SD 37 → 53 s, fitted onset 22 → 33 s). CO2 on/off is now the first / last sensor reading ≥ 9% (the ~10% period), so peak and recovery times shift by about 10 s. Detection rates and conclusions hold. The traces (Figure 1) now show the sensor on a right-hand axis above each mouse's diameter traces, and the heatmaps (Figure 2) in a strip above each mouse, with the rise start dotted and the ~10% period solid/dashed. The heatmaps themselves carry no lines. The separate sensor figure is no longer in this report; [`co2_sensor.png`](../../figures/co2_sensor.png) still shows all 13 sensor logs. Definitions: [`experiment_background.md`](../../experiment_background.md#the-gas-what-10-co2-means); per-session times: [`co2_timing.csv`](../../results/co2_timing.csv).
- **Update 2026-12-11 (later):** all 9 deep-KX sessions now have diameters. 0920M4 now counts as light KX (its metadata label), so light KX has 5 CO2 mice, and deep KX has 5 CO2 and 3 control mice. `results/` and `figures/` include them, so their numbers differ from those below. Results and the assumptions behind them: [updated-data report](../capillary_diam_response_2026-12-11.md).
- **Update 2026-12-12:** figures only. In Figure 1, each imaging run is now its own line segment, so the lines stop at the breaks instead of bridging time that wasn't imaged. The CO2 axis starts at the bottom of each panel, and control mice have no CO2 axis. The CO2 times are now four lines in two colours: orange for the rise (rise start, reaching 9%) and violet for the fall (last reading ≥ 9%, below 1%). The below-1% line is new. It marks where the fast drop ends, ~50 s after the last 9% reading.

### Data and method

- **Source:** `/gpfs/fs3/archive/dkell12_lab/BrainFlowZZZ/Mike_G/Capillary Diameter CO2/`, read in place:
  - `Qh_light KX_.mat` (9 sessions)
  - `Qh_deep KX_.mat` (9)
  - `Qh_deep KX_with_redose.mat` (2)

  Imager: Qinwen Huang. All mice are female, wild type, 20–28 g. Light KX was imaged 31 Aug–8 Sep, deep KX 20–21 Sep, redose 30 Sep.
- **Imaging:** Bruker resonant-galvo, Nikon 25× at zoom 2 (0.35 µm/pixel, 360 × 180 µm field). Each stack is 151–171 slices 1 µm apart. Vessels are grouped by depth band: the ROI folder names give slice ranges, mostly 30 slices (`1-30`, `31-60`, …, `121-161`), but 40 in 0901M4, 50 in 0901M5, and overlapping (`40-70`, `61-90`) in 0831M3. How each band is turned into the measured image is not stated in the data. The `Depth` field is the bottom of the band.
- **Per vessel and stack:** Vasometrics `Mean_microns_`, the mean over 5–28 cross-section lines. Median baseline diameter is 4.3 µm, and 90% of vessels fall between 3.1 and 7.2 µm.
- **Relative diameter:** each value ÷ the vessel's mean over the baseline run. Within a vessel, baseline noise is 3% of its diameter (median), and consecutive stacks jump by 3% (median) to 10% (90th percentile).
- **The two clocks agree.** The per-stack CO2 values in Mike's tables (`ReadTables.ResultExcel.SensorMean`) are reproduced to within 0.004% by averaging the raw sensor log over each stack's frame times. So the sensor and image times used here are the same ones his pipeline used.
- **"Control" sessions:** these are the ones with `CO2Determination = "Only Baseline"`. They have no sensor log, their runs are named "5min baseline2" or "control …", and none of their vessels dilate. In two of them the folder names say "5min co2"; Qinwen confirmed these are mislabelled and all four light-KX controls are controls.

### Data issues

- **20260903M9 woke up** (`WakeUp = "Yes"`). Between 1026 s and 1050 s (about 17.5 min) the median vessel jumps from 4.1 to about 10 µm and individual readings scatter (0.5–15 µm). The metadata gives no time, but Qinwen confirmed this is when it started to wake. As the only mouse that woke, the whole session is now excluded.
- **20260901M4:** 6 vessels (v7–v12) have 51 rows for 52 stacks. Which stack is missing is unknown, so these vessels are left out.
- **14 vessels have a baseline diameter over 8 µm,** up to 27 µm (0901M5 v4; 0920M1 v19/v22 about 14–15 µm). Qinwen confirmed they are not capillaries. They are listed in `summary.txt` but left out of every other table and figure.
- **Artery/vein flags** are filled in only for 20260908M1 (6 artery, 18 vein, 6 unknown; one vessel carries two flags). Everything else is "unknown", which means the capillary order was not determined.
- **Anesthesia label:** 20260920M4 sits in the deep-KX file but its metadata says "Light KX".
- **`TotalAnesthesia` is not a measurement.** It is exactly body weight × 0.01 (a dose volume), plus the redose, so it is not a measure of depth. Heart rate and breathing rate are stored for every stack and could be. Breathing rate also rises with CO2 (about 179 → 210 breaths/min in 0920M1).
- **Session order:** birth and surgery dates suggest the light-, deep- and redose-KX sessions may be the same cohort imaged in that order (sessions 1, 2, 3). If so, anesthesia depth is tied up with imaging order and time since window surgery.
- **Clock offset:** each run's `TiffDataset.startTime` is 20–22 s (about one stack) later than its first frame's clock time. The sensor alignment uses the frame clock (above). If `startTime` were the true start, every CO2 time here would shift by about 20 s.

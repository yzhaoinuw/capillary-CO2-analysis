# Capillary diameter under CO2: light vs. deep KX

*Last revised 2026-12-29. Code: [`light_deep.py`](../light_deep.py). Numbers: [`results/light_deep_summary.txt`](../results/light_deep_summary.txt). Features as defined in the [supplement](feature_definitions.md), with Mike's onset rule and recovery timed from the recovery recording. Preliminary for Stella: the time features cover 5 of 12 sessions ([data overview, question 12](data_overview.md#questions)).*

This report compares the CO2 response of capillaries under light and deep ketamine/xylazine (KX). Qinwen's sessions carry the comparison, because they have the most animals and matched controls. Yingshan's and Stella's are shown beside them, not pooled, because the imagers differ ([imager comparison](imager_comparison.md)). What the measurements look like, mouse by mouse, is in the [data overview](data_overview.md#each-mouse-over-time). It answers:

1. Is the response different under light and deep KX: in size and in timing?
2. Do capillaries constrict below baseline after CO2 goes off?
3. Do Yingshan's and Stella's sessions show the same?

## Summary

- **The features are the supplement's:** onset from the CO2 rise start, recovery from the start of the recovery recording. Each CO2 mouse is summarized by the median over its capillaries, and the groups are compared over those mouse medians ([supplement](feature_definitions.md)).
- **Qinwen's data: 4 CO2 and 4 control mice in light KX, 6 and 3 in deep KX,** 430 capillaries in all ([data overview](data_overview.md#qinwens-sessions)). The redose sessions are not analysed yet.
- **(1) In Qinwen's mice the response looks smaller, later and shorter under deep KX, but no difference is established.** With the mouse as the unit, p = 0.11 to 0.35 (Mann-Whitney<sup>[1](#1-mann-whitney-test)</sup>); with 4 and 6 mice, p can't go below 0.0095.

  | Median over mice | Light KX (4 mice) | Deep KX (6 mice) | p |
  |---|---|---|---|
  | Peak | +15.7% | +10.7% | 0.26 |
  | Onset, from the CO2 rise start | 27 s | 49 s (5 mice) | 0.11 |
  | Recovery, from the start of the recovery recording | 93 s | 57 s | 0.35 |
  | Time dilated | 374 s | 312 s (5 mice) | 0.11 |

- **(1) The share of capillaries with an onset is no longer a useful measure:** 98% in light and 97% in deep KX, but the rule also fires in 30% and 61% of the control capillaries ([supplement](feature_definitions.md#onset-above-every-baseline-average)).
- **(1) The same three animals peak lower under deep KX.** M1, M4 and M6 got CO2 under both. But deep KX always came about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **(2) There may be a small constriction after CO2 in deep KX, but it is not established.** Capillaries drift on their own: 2–10 min into recovery, control mice sit anywhere from 5% below to 5% above their baseline. So a constriction has to take the CO2 mice out of the range the controls drift over ([why](#why-constriction-is-judged-against-the-controls-range)). In deep KX, 4 of the 6 CO2 mice sit up to 4% below baseline and below all 3 deep-KX controls (Figure 2). But the other 2 don't, the controls mostly drift *up*, and the dips stay within the range light-KX controls drift to. Over mice, no 2-min bin separates CO2 from controls (p = 0.17–0.26 from 2 min on). In light KX, the CO2 mice are back within or near the controls' range from 2 min on.
- **(3) Yingshan's mice show no light–deep difference in the peak** (+7.8% in 6 light-KX animals, +8.8% in 3 deep-KX ones, p = 0.91). Their onsets are as early as Qinwen's (20 s and 27 s). With 6 and 3 animals and 5–7 capillaries in most, this neither supports nor contradicts Qinwen's trend.
- **(3) Stella's light-KX capillaries peak at +11.4%** (6 animals). Stella has no deep-KX sessions. In the 5 sessions whose stack times are known, one per animal, capillaries start widening at 26 s and peak at 233 s, close to Qinwen's light-KX mice (27 s and 258 s).

> **The share of capillaries "responding" is not a usable number under the onset rule in use.** Mike's rule (first 3-stack average above the highest one in the vessel's own baseline) catches dilation early, which is its purpose, but it also fires in 30% of light-KX and 61% of deep-KX **control** capillaries, which breathed no CO2. Nearly every capillary therefore counts as responding, in every group and for every imager. Onset *times* are unaffected. Where a share is given here, the stricter previous rule (2 stacks in a row at ≥ 2 SD) is given beside it. Whether to keep Mike's rule is [his to decide](feature_definitions.md#questions).

![Group traces](../figures/light_deep_group_traces.png)

*Figure 1. Qinwen's sessions: mean over mice of each mouse's median capillary, aligned to the CO2 rise start (band: ± SEM over mice). Left: relative diameter; right: z-score, the distance from baseline in baseline SDs (dashed: z = 2). Grey: the mice are breathing ~10% CO2, from the sensor reaching 9% to the nose cone coming off (median over sessions). The light-KX CO2 trace peaks at +14.0%, the deep-KX one at +10.9%.*

## Results

### Light vs. deep KX

Qinwen's CO2 mice (times are medians over the capillaries with an onset, the peak over all capillaries):

| Mouse | KX | Capillaries | With an onset | Onset | Peak | Recovery | Time dilated |
|---|---|---|---|---|---|---|---|
| 0920M1 | deep | 22 | 100% | 49 s | +9.8% | 53 s | 312 s |
| 0920M4 | deep | 18 | 94% | 35 s | +10.2% | 60 s | 343 s |
| 0921M6 | deep | 33 | 100% | not imaged | +17.7% | 103 s | not imaged |
| 0921M7 | deep | 9 | 100% | 27 s | +24.5% | 128 s | 416 s |
| 0921M8 | deep | 50 | 76% | 82 s | +4.2% | 29 s | 269 s |
| 0921M9 | deep | 20 | 95% | 75 s | +11.1% | 41 s | 310 s |
| 0831M2 | light | 46 | 96% | 45 s | +12.6% | 62 s | 366 s |
| 0901M4 | light | 15 | 100% | 6 s | +12.8% | 103 s | 429 s |
| 0902M6 | light | 23 | 100% | 31 s | +22.3% | 97 s | 383 s |
| 0908M1 | light | 26 | 96% | 22 s | +18.6% | 89 s | 366 s |

- **The groups overlap on every measure.** On the peak, deep KX's range covers light KX's: from 0921M8, which barely responds (+4.2%), to 0921M7, the highest peak of all.
- **0901M4's 6 s is too early to be a real onset.** It takes longer than that for CO2 to reach the blood and act. It comes from the rule: an average counts at its middle stack, and chance crossings pull onsets early ([supplement](feature_definitions.md#onset-above-every-baseline-average)).
- **0921M7's high peak comes partly from two capillaries.** v4 and v2 peak at 2.9× and 1.9× their baseline diameter (3-stack average). Real capillaries rarely triple, so the ROIs may have caught a different vessel ([data overview, question 1](data_overview.md#questions)).
- **The same animal in both groups:**

  | Animal | Peak, light | Peak, deep | Onset, light | Onset, deep |
  |---|---|---|---|---|
  | M1 | +18.6% | +9.8% | 22 s | 49 s |
  | M4 | +12.8% | +10.2% | 6 s | 35 s |
  | M6 | +22.3% | +17.7% | 31 s | not imaged |

  That fits deeper anesthesia damping the response. But every animal was imaged under light KX first and under deep KX about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **The peak hardly tracks baseline diameter, but it does track baseline noise.** Over the 262 CO2 capillaries, Spearman r = 0.14 against baseline diameter and r = 0.35 against baseline noise: noisier capillaries reach higher peaks. The 3-stack average halves the noise bias of a maximum but doesn't remove it ([supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)). Neither r accounts for capillaries being nested in mice; with that, the [correlations report](correlations.md#under-deep-kx) finds no clear slope against diameter in either group.

### Constriction after CO2

![Constriction](../figures/light_deep_constriction.png)

*Figure 2. Each of Qinwen's mice over the recovery recording: the median over its capillaries in each 2-min bin, relative to its own baseline. Blue: CO2 mice; grey lines and band: control mice and their range at the same times; dashed: 95% prediction interval, where a new control mouse would land ([why](#why-constriction-is-judged-against-the-controls-range)). Dotted: baseline.*

| Recovery recording | Deep KX: control range | Deep KX: CO2 mice below the range | below the prediction interval | p | Light KX: control range | Light KX: CO2 mice below the range | below the prediction interval | p |
|---|---|---|---|---|---|---|---|---|
| 0–2 min | 1.002–1.030 | 0 of 6 (2 above) | 0 | 0.38 | 0.979–0.995 | 0 of 4 (4 above) | 0 | 0.03 |
| 2–4 min | 0.996–1.049 | 4 of 6 | 0 | 0.26 | 0.976–1.010 | 1 of 4 | 0 | 0.69 |
| 4–6 min | 0.988–1.026 | 4 of 6 | 0 | 0.17 | 0.978–1.041 | 1 of 4 | 0 | 0.89 |
| 6–8 min | 1.011–1.051 | 4 of 6 | 0 | 0.17 | 0.950–1.020 | 0 of 4 | 0 | 0.69 |
| 8–10 min | 1.016–1.037 | 5 of 6 | 0 | 0.17 | 0.968–1.048 | 0 of 4 | 0 | 0.34 |

p: Mann-Whitney<sup>[1](#1-mann-whitney-test)</sup> over mice, CO2 against controls. Its lowest possible value is 0.024 for 6 against 3 mice and 0.029 for 4 against 4.

- **Deep KX:** 0920M1, 0920M4, 0921M8 and 0921M9 sit up to 4% below their baseline from 2 to 10 min, below every deep-KX control. 0921M6 and 0921M7, the two strongest responders, stay above baseline. From 6 min on, the 3 deep-KX controls all sit 1–5% *above* their baseline, so falling below them takes little. Light-KX controls reach 0.95 over the same minutes. No CO2 mouse falls below the prediction interval in any bin.
- **Light KX:** in the first 2 min all 4 CO2 mice are still dilated, above the controls. From 2 min on they are mostly inside the controls' range, except 0831M2, which dips 4–5% below baseline at 2–6 min, just under the lowest control.
- **The per-capillary undershoot** (lowest 3-stack average in the first 10 min of recovery) is −5.2% in light and −5.4% in deep KX, about as deep as in controls. That is why it too is read against the controls ([supplement](feature_definitions.md#undershoot-only-meaningful-against-controls)).

### Yingshan's and Stella's sessions

Same features, medians over each animal's capillaries. Yingshan's stacks are 25–30 s apart and Stella's 28–51 s, against ~22 s for Qinwen, so single times are coarser. Stella's peaks are over all of an animal's sessions, the times over the one session with known stack times.

| Animal | Imager | KX | Capillaries | Onset | Peak | Recovery | Time dilated |
|---|---|---|---|---|---|---|---|
| F3 | Yingshan | light | 6 | 105 s | +3.5% | 0 s | 195 s |
| F4 | Yingshan | light | 5 | 20 s | +7.6% | 50 s | 330 s |
| F5 | Yingshan | light | 7 | 20 s | +4.1% | 35 s | 300 s |
| F6 | Yingshan | light | 11 | 14 s | +7.9% | 99 s | 390 s |
| M4 (Apr) | Yingshan | light | 6 | 32 s | +11.3% | 70 s | 338 s |
| M8 | Yingshan | light | 6 | 15 s | +9.9% | left out | left out |
| F6 | Yingshan | deep | 7 | 27 s | +10.1% | 130 s | 360 s |
| M2 | Yingshan | deep | 5 | 24 s | +8.8% | 236 s | 495 s |
| M4 (Aug) | Yingshan | deep | 7 | 65 s | +3.6% | 59 s | 255 s |
| 130 | Stella | light | 22 (9 timed) | 53 s | +11.2% | left out | left out |
| 131 | Stella | light | 37 (12 timed) | 21 s | +8.5% | 21 s | 339 s |
| 236 | Stella | light | 9 | 99 s | +7.2% | 14 s | 254 s |
| 736 | Stella | light | 26 (6 timed) | 26 s | +11.5% | left out | left out |
| 738 | Stella | light | 10 | 15 s | +14.4% | left out | left out |
| 742 | Stella | light | 7 | pending | +13.6% | pending | pending |

- **Yingshan, light vs. deep KX:** no measure separates the groups (p = 0.14 or higher; with 6 and 3 animals, p can't go below 0.024). Recovery is the largest difference, 50 s against 130 s, in the opposite direction to Qinwen's.
- **M8 has no recovery** because it never came back to baseline, for no known reason ([imager comparison](imager_comparison.md#return-to-baseline-after-co2)).
- **Constriction can't be judged in Yingshan's data.** There is one control animal, so there is no range of drift to compare with. From 2 min into recovery, that control sits 1–5% below its baseline. The CO2 animals sit between 3% below and 6% above theirs, except deep-KX M4, which falls to 6% below.
- **130, 736 and 738 have no recovery** because their capillaries widen again late, perhaps because the mice were close to waking ([imager comparison](imager_comparison.md#return-to-baseline-after-co2)).
- **Pending for Stella:** the time features of the other 7 sessions, 742's among them, until their microscope files arrive.

## Caveats

- **Few mice:** 4 and 6 CO2 mice, 4 and 3 controls. Differences of the size seen here (5 points of peak, 18 points of share responding) can't be confirmed with groups this small.
- **The deep-KX controls are few:** 3 mice. 0921M5 has only 7 capillaries, and 0921M7 only 9 after the 6 µm cut-off.
- **Onsets include false alarms.** The onset rule fires in 30% of light-KX and 61% of deep-KX control capillaries, because it is easily crossed by chance and the deep-KX controls drift upward ([supplement](feature_definitions.md#onset-above-every-baseline-average)). A comparison of onset times between the groups is therefore not between equally clean measures.
- **The onset rule is still open** ([supplement, question 5](feature_definitions.md#questions)).
- **Animals, not sessions, are the true unit.** M1, M4, M6 and others appear in both groups. The tests treat each session as a separate mouse; that is right within an anesthesia group, where every animal has one session, but not across the two groups.
- **Depth and session order are tied together.** Deep KX was always the second imaging session, ~2 weeks after light KX.
- **No capillary order is known.** All deep-KX vessels are "unknown" type.

## Questions

1. **Control drift:** deep-KX controls drift slightly upward over 20 min (0920M2 and 0921M5 end ~3% above baseline), and most light-KX controls slightly downward (0831M3 ends 4% below). Is anything known that would explain it, such as the anesthesia wearing off or the focus drifting?

Questions about the data behind this report (0921M7's two ROIs, 0921M8's band folders, 0921M6's early gas, the projection, how capillaries were chosen) are [questions 1–5 of the data overview](data_overview.md#questions).

## Appendix

### Assumptions made to run the analysis

| # | Issue | What we assumed | Why | Effect if wrong |
|---|---|---|---|---|
| 1 | In 0921M6 the gas started 46 s before the CO2 imaging run, during the break. The sensor already read 9.7% at the run's first stack. | **0921M6's onset times are left out.** Its peak and recovery are kept. Its baseline is unaffected: the gas came on 30 s after the baseline run ended. | The dilation started while nothing was imaged. | None for peak and recovery. |
| 2 | 0921M8's depth-band folders are single numbers (45, 75, 105, 135, 151) instead of slice ranges (`1-30`, `31-60`, …). | **Each number is the middle slice of its band.** | 45, 75, 105, 135 are the middles of 31–60, 61–90, … | Its capillaries' times within the stack shift by ~2 s (15 slices of a ~21 s stack). |

### Why constriction is judged against the controls' range

**Every capillary is already measured against its own baseline:** 1.00 is its mean over the 5-min baseline. So "below 1.00 after CO2" is the obvious first read of a constriction.

**But the baseline was 10–20 minutes earlier, and capillaries drift on their own.** Control capillaries, which get no gas, end a session anywhere from −3% to +7% of their baseline ([supplement](feature_definitions.md#drift-and-why-we-dont-detrend)), from focus drift or the anesthesia changing. So a CO2 mouse 2% below its baseline 8 min after CO2 off may have constricted, or may just have drifted.

**Control mice imaged at the same times show how far drift alone goes.** A constriction has to take the CO2 mice below that range. This is the comparison with controls at matched times that Mike proposed.

**One mouse outside the range is not enough.** With only 3 controls, a mouse that behaves exactly like them still falls outside their range half the time (below it a quarter of the time), just because 3 mice don't span all of the drift. So what counts is how many CO2 mice fall outside, and by how much. The Mann-Whitney test turns that into a p. In deep KX, 4 or 5 of 6 below the lowest of 3 controls gives p = 0.17–0.26. All 6 below all 3 would give 0.024.

**The dashed band in Figure 2 is a 95% prediction interval, not a confidence interval.** A confidence interval says where the *average* of the controls probably lies. It narrows as controls are added, so with enough controls almost any single mouse would fall outside it, drift or not. A prediction interval says where a *new* control mouse would land, which is the question here: how far drift alone can take a mouse. It is the controls' mean ± a multiple of their SD, widened for how few they are. With 3 or 4 controls it is wide, and it swings from bin to bin with how closely those few mice happen to agree (deep KX: ±5% at 8–10 min, ±13% at 2–4 min). That swing is itself the point: 3 control mice pin down the drift only loosely.

**The first version of this report** averaged the CO2 capillaries and the control capillaries in each 2-min bin and tested the difference between the two averages (a mixed model with a level per mouse). It found deep-KX CO2 capillaries 2–5% narrower than the controls, with one bin of five at p = 0.03. Mouse by mouse, that gap is the 4 low CO2 mice set against 3 controls that drifted up, which Figure 2 shows directly. The difference test is kept in the [numbers file](../results/light_deep_summary.txt) as a check.

### Terms explained

#### 1. Mann-Whitney test

A test of whether one group's values tend to be larger than the other's, using only their ranks. It needs no assumption about the shape of the distribution, which suits 4 and 6 mice. With so few, even a perfect separation only reaches p = 0.0095.

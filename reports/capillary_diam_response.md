# Capillary diameter under CO2: light vs. deep KX

*Last revised 2026-12-21. Code: [`light_deep.py`](../light_deep.py). Numbers: [`results/light_deep_summary.txt`](../results/light_deep_summary.txt). Features as defined in the [supplement](feature_definitions.md). Which sessions are CO2 or control, and light or deep KX, is as Qinwen confirmed (2026-12-16). Onset times may move earlier: Mike found the onset rule late, and the alternative is still to be agreed ([supplement, question 5](feature_definitions.md#questions)).*

This report compares the CO2 response of Qinwen's capillaries under light and deep ketamine/xylazine (KX). What the measurements look like, mouse by mouse, is in the [data overview](data_overview.md#each-mouse-over-time). It answers:

1. Is the response different under light and deep KX: in size, in how many capillaries respond, and in timing?
2. Do capillaries constrict below baseline after CO2 goes off?

## Summary

- **The features are the supplement's, timed from the four CO2 times read off each session's sensor:** onset from the CO2 rise start, recovery and constriction from CO2 off. Each CO2 mouse is summarized by the median over its capillaries, and the groups are compared over those mouse medians ([supplement](feature_definitions.md)).
- **The data: 4 CO2 and 4 control mice in light KX, 6 and 3 in deep KX,** 430 capillaries in all ([data overview](data_overview.md#qinwens-sessions)). The redose sessions are not analysed yet.
- **(1) Every measure points to a weaker response under deep KX, but none is established.** With the mouse as the unit, no difference reaches p < 0.05 (p = 0.19 to 0.29, Mann-Whitney<sup>[1](#1-mann-whitney-test)</sup>); with 4 and 6 mice, p can't go below 0.0095.

  | Median over mice | Light KX (4 mice) | Deep KX (6 mice) | p |
  |---|---|---|---|
  | Peak | +15.7% | +10.7% | 0.26 |
  | Share of capillaries responding | 89.5% | 71.4% | 0.29 |
  | Onset, from the CO2 rise start | 64 s | 92 s (5 mice) | 0.29 |
  | Recovery, after CO2 off | 63 s | 41 s | 0.26 |
  | Time dilated | 316 s | 258 s (5 mice) | 0.19 |

- **(1) The same three animals respond less under deep KX.** M1, M4 and M6 got CO2 under both. All three peak lower and have fewer responding capillaries under deep KX. But deep KX always came about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **(2) There may be a small constriction after CO2 in deep KX, but it is not established.** Capillaries drift on their own: 2–10 min after CO2 off, control mice sit anywhere from 5% below to 7% above their baseline. So a constriction has to take the CO2 mice out of the range the controls drift over ([why](#why-constriction-is-judged-against-the-controls-range)). In deep KX, 4 of the 6 CO2 mice sit up to 4% below baseline and below all 3 deep-KX controls (Figure 2). But the other 2 don't, the 3 controls all drift *up*, and the dips stay within the range light-KX controls drift to. Over mice, no 2-min bin separates CO2 from controls (p = 0.10–0.26). In light KX, the CO2 mice are back within or near the controls' range from 2 min on.

![Group traces](../figures/light_deep_group_traces.png)

*Figure 1. Mean over mice of each mouse's median capillary, aligned to the CO2 rise start (band: ± SEM over mice). Left: relative diameter; right: z-score (dashed: z = 2). Grey: when the sensor reads ≥ 9% (median over sessions). The light-KX CO2 trace peaks at +14.0%, the deep-KX one at +10.9%.*

## Results

### Light vs. deep KX

Per CO2 mouse (responding = has an onset; onset and recovery are medians over its responding capillaries, the peak over all its capillaries):

| Mouse | KX | Capillaries | Responding | Onset | Peak | Recovery after CO2 off |
|---|---|---|---|---|---|---|
| 0920M1 | deep | 22 | 73% | 92 s | +9.8% | 48 s |
| 0920M4 | deep | 18 | 61% | 58 s | +10.2% | 27 s |
| 0921M6 | deep | 33 | 94% | not imaged | +17.7% | 47 s |
| 0921M7 | deep | 9 | 100% | 51 s | +24.5% | 97 s |
| 0921M8 | deep | 50 | 24% | 204 s | +4.2% | 28 s |
| 0921M9 | deep | 20 | 70% | 131 s | +11.1% | 34 s |
| 0831M2 | light | 46 | 76% | 74 s | +12.6% | 70 s |
| 0901M4 | light | 15 | 87% | 75 s | +12.8% | 41 s |
| 0902M6 | light | 23 | 100% | 53 s | +22.3% | 71 s |
| 0908M1 | light | 26 | 92% | 44 s | +18.6% | 57 s |

- **The groups overlap on every measure.** Deep KX's range covers light KX's on the peak and the share responding, from 0921M8, which barely responds (24% of capillaries, +4.2%, onset 204 s), to 0921M7, the highest peak of all. Without 0921M8, deep KX still has a median of 73% responding.
- **0921M7's high peak comes partly from two capillaries.** v4 and v2 peak at 2.9× and 1.9× their baseline diameter (3-stack average). Real capillaries rarely triple, so the ROIs may have caught a different vessel ([data overview, question 1](data_overview.md#questions)).
- **The same animal in both groups:**

  | Animal | Peak, light | Peak, deep | Responding, light | Responding, deep | Onset, light | Onset, deep |
  |---|---|---|---|---|---|---|
  | M1 | +18.6% | +9.8% | 92% | 73% | 44 s | 92 s |
  | M4 | +12.8% | +10.2% | 87% | 61% | 75 s | 58 s |
  | M6 | +22.3% | +17.7% | 100% | 94% | 53 s | not imaged |

  That fits deeper anesthesia damping the response. But every animal was imaged under light KX first and under deep KX about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **The peak hardly tracks baseline diameter, but it does track baseline noise.** Over the 262 CO2 capillaries, Spearman r = 0.14 against baseline diameter and r = 0.35 against baseline noise: noisier capillaries reach higher peaks. The 3-stack average halves the noise bias of a maximum but doesn't remove it ([supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)). Neither r accounts for capillaries being nested in mice; with that, the [correlations report](correlations.md#under-deep-kx) finds no clear slope against diameter in either group.

### Constriction after CO2

![Constriction](../figures/light_deep_constriction.png)

*Figure 2. Each mouse after CO2 off: the median over its capillaries in each 2-min bin, relative to its own baseline. Blue: CO2 mice; grey lines and band: control mice and their range at the same times; dashed: 95% prediction interval, where a new control mouse would land ([why](#why-constriction-is-judged-against-the-controls-range)). Dotted: baseline.*

| After CO2 off | Deep KX: control range | Deep KX: CO2 mice below the range | below the prediction interval | p | Light KX: control range | Light KX: CO2 mice below the range | below the prediction interval | p |
|---|---|---|---|---|---|---|---|---|
| 0–2 min | 1.003–1.007 | 1 of 6 (5 above) | 0 | 0.17 | 0.979–0.991 | 0 of 4 (4 above) | 0 | 0.03 |
| 2–4 min | 0.992–1.051 | 4 of 6 | 0 | 0.26 | 0.976–1.006 | 1 of 4 | 0 | 0.69 |
| 4–6 min | 1.011–1.022 | 5 of 6 | 4 | 0.10 | 0.978–1.015 | 1 of 4 | 0 | 0.89 |
| 6–8 min | 1.012–1.073 | 4 of 6 | 0 | 0.26 | 0.949–1.039 | 0 of 4 | 0 | 0.69 |
| 8–10 min | 1.016–1.037 | 5 of 6 | 0 | 0.17 | 0.968–1.039 | 0 of 4 | 0 | 0.34 |

p: Mann-Whitney<sup>[1](#1-mann-whitney-test)</sup> over mice, CO2 against controls. Its lowest possible value is 0.024 for 6 against 3 mice and 0.029 for 4 against 4.

- **Deep KX:** 0920M1, 0920M4, 0921M8 and 0921M9 sit up to 4% below their baseline from 2 to 10 min after CO2 off, below every deep-KX control. 0921M6 and 0921M7, the two strongest responders, stay above baseline, inside the controls' range. From 4 min on, the 3 deep-KX controls all sit 1–7% *above* their baseline, so their range sits above 1.00, and falling below it takes little. Light-KX controls reach 0.95 over the same minutes. Only in one bin (4–6 min) do 4 CO2 mice fall below the prediction interval, and only because the 3 controls happen to agree there: two minutes later the interval spans 0.86–1.20.
- **Light KX:** in the first 2 min all 4 CO2 mice are still above the controls (some of the gas is still in the line). From 2 min on they are mostly inside the controls' range, except 0831M2, which dips 3–5% below baseline at 2–6 min, just under the lowest control.
- **The per-capillary undershoot** (lowest 3-stack average after CO2 off) is −5.2% in light and −5.4% in deep KX, about as deep as in controls. That is why it too is read against the controls ([supplement](feature_definitions.md#undershoot-only-meaningful-against-controls)).

## Caveats

- **Few mice:** 4 and 6 CO2 mice, 4 and 3 controls. Differences of the size seen here (5 points of peak, 18 points of share responding) can't be confirmed with groups this small.
- **The deep-KX controls are few:** 3 mice. 0921M5 has only 7 capillaries, and 0921M7 only 9 after the 6 µm cut-off.
- **More false onsets in deep KX.** The onset rule fires in 14% of deep-KX control capillaries against 4% in light KX, because deep-KX controls drift upward ([supplement](feature_definitions.md#onset-2-stacks-in-a-row)). So deep KX's share responding is, if anything, inflated.
- **Onset times depend on a rule still under discussion** ([supplement, question 5](feature_definitions.md#questions)). A rule that fires earlier would shorten both groups' onsets.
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

**One mouse outside the range is not enough.** With only 3 controls, a mouse that behaves exactly like them still falls outside their range half the time (below it a quarter of the time), just because 3 mice don't span all of the drift. So what counts is how many CO2 mice fall outside, and by how much. The Mann-Whitney test turns that into a p. In deep KX, 4 or 5 of 6 below the lowest of 3 controls gives p = 0.10–0.26. All 6 below all 3 would give 0.024.

**The dashed band in Figure 2 is a 95% prediction interval, not a confidence interval.** A confidence interval says where the *average* of the controls probably lies. It narrows as controls are added, so with enough controls almost any single mouse would fall outside it, drift or not. A prediction interval says where a *new* control mouse would land, which is the question here: how far drift alone can take a mouse. It is the controls' mean ± a multiple of their SD, widened for how few they are. With 3 or 4 controls it is wide, and it swings from bin to bin with how closely those few mice happen to agree (deep KX: ±3% at 4–6 min, ±17% at 6–8 min). That swing is itself the point: 3 control mice pin down the drift only loosely.

**The first version of this report** averaged the CO2 capillaries and the control capillaries in each 2-min bin and tested the difference between the two averages (a mixed model with a level per mouse). It found deep-KX CO2 capillaries 2–5% narrower than the controls, with one bin of five at p = 0.03. Mouse by mouse, that gap is the 4 low CO2 mice set against 3 controls that drifted up, which Figure 2 shows directly. The difference test is kept in the [numbers file](../results/light_deep_summary.txt) as a check.

### Terms explained

#### 1. Mann-Whitney test

A test of whether one group's values tend to be larger than the other's, using only their ranks. It needs no assumption about the shape of the distribution, which suits 4 and 6 mice. With so few, even a perfect separation only reaches p = 0.0095.

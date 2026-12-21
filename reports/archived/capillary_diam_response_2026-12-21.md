# Capillary diameter under CO2: light vs. deep KX

*Last revised 2026-12-21. Code: [`features.py`](../../features.py) (figures and tables), [`capillary_co2.py`](../../capillary_co2.py). Numbers: [`features_summary.txt`](../../results/features_summary.txt), [`summary.txt`](../../results/summary.txt). Which sessions are CO2 or control, and light or deep KX, is as Qinwen confirmed (2026-12-16). The response measures are the first-pass rules of `features.py`; how they differ from the fixed definitions in the [supplement](../feature_definitions.md) is also in the [appendix](#the-response-rules-in-this-report).*

This report compares Qinwen's light- and deep-KX sessions with the first-pass response rules. What the measurements look like, mouse by mouse, is in the [data overview](../data_overview.md#each-mouse-over-time). It answers:

1. Is the response different under light and deep KX: in size, in how many capillaries respond, and in timing?
2. Do capillaries constrict below baseline after CO2 goes off?

## Summary

- **Times are measured from the four CO2 times read off each session's CO2 sensor:** onsets from the rise start, recovery and constriction from CO2 off. Their definitions are in the [supplement](../feature_definitions.md#the-four-co2-times); the response rules of this report are in the [appendix](#the-response-rules-in-this-report).
- **The data: 4 CO2 and 4 control mice in light KX, 6 and 3 in deep KX,** 430 capillaries in all ([data overview](../data_overview.md#qinwens-sessions)). The redose sessions are not analysed yet.
- **(1) Capillaries dilate a little less in deep KX than in light KX.** The average trace over mice rises ~11% in deep KX and ~14% in light KX (Figure 1). Per mouse, the median responding capillary peaks at +18% (deep) and +20% (light).
- **(1) Fewer capillaries respond in deep KX.** A median of 71% of capillaries per deep-KX CO2 mouse respond, against 89% in light KX. 0921M8 is the lowest by far: only 24% of its capillaries respond, and only weakly. Without it, deep KX is at 73%, still below light KX.
- **(1) Onset is the same in both; recovery looks quicker in deep KX, but within a wide spread.** Median fitted onset is 25 s from the rise start in both groups (5 deep-KX and 4 light-KX mice). Recovery after CO2 off: 27 s in deep KX, 49 s in light KX.
- **(2) There may be a small constriction after CO2 in deep KX, but it is not established.** From 2 to 10 min after CO2 off, deep-KX CO2 capillaries sit 2–5% below the deep-KX controls. One of the five 2-min bins clears p < 0.05 (6–8 min: −4.5%, 95% CI −8% to −0.5%, p = 0.03), but with five bins tested, one such hit is not unusual by chance. About half of the gap is the controls drifting *upward* (+1–3%), not the CO2 capillaries dropping. In light KX, CO2 and controls are the same from 2 min on.

![Group traces](../../figures/features_group_traces.png)

*Figure 1. Mean over mice of each mouse's median capillary, aligned to the CO2 rise start (band: ± SEM over mice). Left: relative diameter; right: z-score. Grey: when the sensor reads ≥ 9% (median over sessions).*

## Results

### Light vs. deep KX

How "responding", "sustained dilation", the fitted onset, the peak and the recovery are measured here: [appendix](#the-response-rules-in-this-report).

Per CO2 mouse ("responding" = 2 stacks in a row ≥ 2 SD during CO2; onset, peak and recovery are medians over responding capillaries):

| Mouse | KX | Capillaries | Median at end of CO2 | Responding | Sustained dilation (3 SD) | Fitted onset | Peak | Recovery after CO2 off |
|---|---|---|---|---|---|---|---|---|
| 0920M1 | deep | 22 | +7% | 73% | 41% | 33 s | +16% | 46 s |
| 0920M4 | deep | 18 | +6% | 61% | 28% | 23 s | +19% | 27 s |
| 0921M6 | deep | 33 | +14% | 94% | 73% | not imaged | +22% | 27 s |
| 0921M7 | deep | 9 | +14% | 100% | 78% | 4 s | +40% | 51 s |
| 0921M8 | deep | 50 | +2% | 24% | 2% | 57 s | +8% | before CO2 off |
| 0921M9 | deep | 20 | +8% | 70% | 35% | 25 s | +17% | 25 s |
| 0831M2 | light | 46 | +9% | 76% | 54% | 42 s | +16% | 62 s |
| 0901M4 | light | 15 | +10% | 87% | 40% | 9 s | +17% | before CO2 off |
| 0902M6 | light | 23 | +14% | 100% | 87% | 37 s | +26% | 71 s |
| 0908M1 | light | 26 | +16% | 92% | 69% | 14 s | +24% | 37 s |

- **The same animal in both groups.** M1, M4 and M6 got CO2 under both light and deep KX. All three had fewer capillaries with sustained dilation under deep KX; M1 and M6 also peaked lower, M4 about the same:

  | Animal | Peak, light KX | Peak, deep KX | Sustained dilation, light KX | Sustained dilation, deep KX |
  |---|---|---|---|---|
  | M1 | +24% | +16% | 69% | 41% |
  | M4 | +17% | +19% | 40% | 28% |
  | M6 | +26% | +22% | 87% | 73% |

  That fits deeper anesthesia damping the response. But every animal was imaged under light KX first and under deep KX about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **0921M7's peak of +40% comes from two capillaries.** v4 widens from 4.1 to ~12 µm (3×) during CO2, and v2 to ~1.75×; both return afterwards. Real capillaries rarely triple, so the ROI may have caught a different vessel ([data overview, question 1](../data_overview.md#questions)). Its other 7 capillaries look typical.
- **The response size doesn't depend on baseline diameter** (Spearman r = 0.10 for peak vs. baseline diameter, 262 CO2 capillaries). It does depend on baseline noise (r = 0.39): noisier capillaries reach higher peaks. Part of that is the measure itself: the peak here is the maximum of the trace, which noise pushes up ([appendix](#peak-and-recovery)).

### Constriction after CO2

![Constriction](../../figures/features_constriction.png)

*Figure 2. CO2 minus control at matched times after CO2 off (mixed model with a random intercept per mouse; bars = 95% CI). Top: deep KX (6 vs. 3 mice); bottom: light KX (4 vs. 4).*

- **Deep KX:** CO2 capillaries sit 2–5% below the controls from 2 to 10 min after CO2 off. Only the 6–8 min bin excludes zero (−4.5%, 95% CI −8% to −0.5%, p = 0.03); the others don't (p = 0.10–0.21). The CO2 mice sit at 0.98–0.99 and the controls at 1.01–1.03, so the controls' upward drift makes up about half of the gap.
- **Light KX:** CO2 capillaries are still 9% wider in the first 2 min (some of the gas is still in the line). After that they match the controls (within ±2%).
- **Both:** the comparison takes on whatever the controls do. Upward drift makes CO2 capillaries look constricted (deep KX); downward drift would hide a small constriction (light KX). At 3 to 6 mice per group, a 2–5% constriction can't be confirmed or ruled out.

## Caveats

- **The deep-KX controls are few:** 3 mice. 0921M5 has only 7 capillaries, and 0921M7 only 9 after the 6 µm cut-off.
- **Animals, not sessions, are the true unit.** M1, M4, M6 and others appear in both groups. The statistics treat each session as a separate mouse; that is right within an anesthesia group, where every animal has one session, but not across the two groups.
- **Depth and session order are tied together.** Deep KX was always the second imaging session, ~2 weeks after light KX.
- **No capillary order is known.** All deep-KX vessels are "unknown" type.

## Questions

1. **Control drift:** deep-KX controls drift slightly upward over 20 min (0920M2 and 0921M5 end ~3% above baseline), and most light-KX controls slightly downward (0831M3 ends 4% below). Is anything known that would explain it, such as the anesthesia wearing off or the focus drifting?

Questions about the data behind this report (0921M7's two ROIs, 0921M8's band folders, 0921M6's early gas, the projection, how capillaries were chosen) are [questions 1–5 of the data overview](../data_overview.md#questions).

## Appendix

### Assumptions made to run the analysis

| # | Issue | What we assumed | Why | Effect if wrong |
|---|---|---|---|---|
| 1 | In 0921M6 the gas started 46 s before the CO2 imaging run, during the break. The sensor already read 9.7% at the run's first stack. | **0921M6's onset times are left out.** Its peak and recovery are kept. Its baseline is unaffected: the gas came on 30 s after the baseline run ended. | The dilation started while nothing was imaged. | None for peak and recovery. |
| 2 | 0921M8's depth-band folders are single numbers (45, 75, 105, 135, 151) instead of slice ranges (`1-30`, `31-60`, …). | **Each number is the middle slice of its band.** | 45, 75, 105, 135 are the middles of 31–60, 61–90, … | Its capillaries' times within the stack shift by ~2 s (15 slices of a ~21 s stack). |

### The response rules in this report

Every rule measures a capillary against its own baseline: z = (diameter − baseline mean) ÷ baseline SD, over its 13 baseline stacks. So z = 2 means 2 baseline SDs wider than the capillary's usual width. This report uses the first-pass rules. The [supplement](../feature_definitions.md) has since fixed one definition per feature, and later reports use those. Side by side:

| Measure in this report | How it is measured here | Mike's proposal | Fixed definition ([supplement](../feature_definitions.md)) |
|---|---|---|---|
| **Responding** | 2 stacks in a row at z ≥ 2 during CO2 | 1 stack at z ≥ 2 | same as here (a vessel responds if it has an onset) |
| **Fitted onset** | time to 10% of a curve fitted to the capillary's trace, from the rise start; kept only if the fitted peak is ≥ 2 SD | first stack at z ≥ 2; he also cited a Nature Comms 2024 paper that fits a curve, which this follows | first of 2 stacks in a row at z ≥ 2; no fit |
| **Peak** | maximum relative diameter, from the rise start to 2 min after CO2 off | the maximum | highest 3-stack average |
| **Recovery after CO2 off** | first stack after the peak back below z = 2 | back within 2 SD | first of 2 stacks in a row below z = 2 |
| **Sustained dilation** | z ≥ 3 for 3 stacks in a row during CO2 | none | not used |
| **Constriction** | CO2 vs. controls in 2-min bins after CO2 off (mixed model, mouse intercept) | the same comparison | the same comparison, for the undershoot features |

#### Responding: 2 stacks in a row

Mike's single-stack rule also fires in control capillaries, which had no CO2, so every hit there is a false alarm. Requiring 2 stacks in a row cuts the false alarms to a quarter or less; the full comparison is in the [supplement](../feature_definitions.md#onset-2-stacks-in-a-row). How often each rule used in this report fires in controls:

| Rule | Light-KX controls | Deep-KX controls |
|---|---|---|
| a single stack ≥ 2 SD | 22% | 55% |
| 2 stacks in a row ≥ 2 SD | 4% | 14% |
| fitted response accepted | 4% | 9% |
| sustained dilation (3 SD, 3 stacks) | 0% | 0% |

**Why the deep-KX controls give more false alarms.** Control capillaries drift slowly over the ~20 min, without any CO2. During the CO2 window (minutes 5–10), the median deep-KX control capillary sits 0–2% *above* baseline, and two of the three end ~3% above (0920M2, 0921M5). The light-KX controls sit 1–2% *below* baseline (0831M3 ends 4% below). A capillary that already sits a little higher needs less noise to cross 2 SD, so deep-KX controls pass the thresholds more often. The 2-in-a-row rule is therefore weaker evidence in deep KX: about 1 in 7 control capillaries would pass it. The 3-SD sustained rule still gives no false alarms.

#### Fitted onset

The fit follows the paper Mike cited. It needs a check of its own (the fitted peak must reach 2 SD), and the supplement drops it: the 2-in-a-row rule has about the same false-alarm rate (table above) with much less machinery. Fitted onsets come earlier than 2-in-a-row onsets in every mouse, by 16 s to 2.5 min, because 10% of the rise comes before the trace clearly crosses 2 SD. So onsets in later reports will read later than the ones here.

#### Peak and recovery

Both are Mike's single-point versions, and the supplement replaces both:

- **A maximum is pushed up by noise.** In control capillaries, which don't respond, the noisiest third "peak" at +12% by the maximum and +7% by the 3-stack average ([supplement](../feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)). This is part of why noisier capillaries reach higher peaks in the results above.
- **One low stack during CO2 counts as "recovered".** That is why 0901M4 and 0921M8 show "before CO2 off". With 2 stacks in a row, 0901M4 recovers 64 s after CO2 off and 0921M8 7 s before ([`features_summary.txt`](../../results/features_summary.txt), `recovery2_after_off_s`).

#### Sustained dilation

Our own rule, from the first look at the data, before Mike proposed the feature definitions: a strict check that CO2 and control capillaries separate. No control capillary passes it. It is not among the fixed definitions, which use z = 2 for whether and when a capillary responds, and relative diameter for how much.

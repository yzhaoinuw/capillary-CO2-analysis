# Capillary diameter under CO2: the measurements, by anesthesia group

*Last revised 2026-12-14. Code: [`capillary_co2.py`](../capillary_co2.py) (Figures 1–2), [`features.py`](../features.py) (Figures 3–4 and the tables). Numbers: [`summary.txt`](../results/summary.txt), [`features_summary.txt`](../results/features_summary.txt). Preliminary: a few session labels are working assumptions, listed with their questions in the [appendix](#assumptions-made-to-run-the-analysis). The response measures are the first-pass rules of `features.py`; how they differ from the fixed definitions in the [supplement](feature_definitions.md) is also in the [appendix](#the-response-rules-in-this-report).*

This report answers three questions, for Qinwen's light- and deep-KX sessions:

1. How does capillary diameter change over a CO2 challenge, mouse by mouse, next to the CO2 sensor?
2. Is the response different under light and deep KX: in size, in how many capillaries respond, and in timing?
3. Do capillaries constrict below baseline after CO2 goes off?

## Summary

- **Four CO2 times, read off each session's CO2 sensor, are the reference points for everything below.** Why the sensor, and why these cut-offs: [appendix](#the-four-co2-times).

  | CO2 time | Definition | In the figures | Used for |
  |---|---|---|---|
  | **Rise start** | the sensor leaves room air (first reading ≥ 0.1%) | orange, dashed | onset times are measured from here |
  | **CO2 on** | first reading ≥ 9% | orange, solid | start of the ~10% CO2 period |
  | **CO2 off** | last reading ≥ 9% | violet, solid | recovery and constriction are measured from here |
  | **Mostly cleared** | first reading < 1% after CO2 off | violet, dashed | figures only |

  In a typical session the rise starts 5–6 min into imaging, the sensor reaches 9% typically 30–40 s later, stays there for 4–6 min, and drops below 1% about 50 s after CO2 off. Control sessions get no gas; they are given the CO2 sessions' typical times, so the two can be compared at matched times.
- **The data: 17 sessions, 430 capillaries.**

  | | CO2 | Control (no CO2) |
  |---|---|---|
  | **Light KX** | 5 mice, 128 capillaries | 4 mice, 112 capillaries |
  | **Deep KX** | 5 mice, 134 capillaries | 3 mice, 56 capillaries |

  This rests on two assumptions: 0921M7 and 0921M8 count as CO2 sessions, and 0920M4 counts as light KX (see the appendix). The redose sessions are not analysed yet.
- **(1) In every CO2 mouse, capillaries widen while the gas is on and come back after it goes off** (Figures 1–2). Per mouse, the median capillary sits 2% to 16% above baseline at the end of CO2; 0921M8 responds only weakly (+2%). No control capillary shows sustained dilation.
- **(2) Capillaries dilate about as much in deep KX as in light KX.** The average trace over mice rises ~11% in deep KX and ~13% in light KX (Figure 3). Per mouse, the median responding capillary peaks at +17% (deep) and +19% (light).
- **(2) Fewer capillaries respond in deep KX, but that comes down to one mouse.** A median of 73% of capillaries per deep-KX CO2 mouse respond, against 87% in light KX. 0921M8 drives the difference: only 24% of its capillaries respond, and only weakly. Without it, deep KX looks like light KX.
- **(2) Onset is a little later in deep KX, but within the spread.** Median fitted onset is 29 s from the rise start in deep KX and 23 s in light KX (4 and 5 mice). Recovery after CO2 off: 27 s and 37 s.
- **(3) There may be a small constriction after CO2 in deep KX, but it is not established.** From 2 to 10 min after CO2 off, deep-KX CO2 capillaries sit 2–4% below the deep-KX controls. None of the time bins clears chance: 6–8 min comes closest (p = 0.06, 95% CI −8% to 0%). Part of the gap is the controls drifting *upward* (+1–3%), not the CO2 capillaries dropping. In light KX, CO2 and controls are the same from 2 min on.

## Results

### Each mouse over time

![Relative diameter traces](../figures/traces_relative_diameter.png)

*Figure 1. Diameter ÷ the vessel's baseline mean, per mouse (left axis): grey = single capillaries, black = median. Blue, right axis (CO2 mice only): the CO2 sensor. Vertical lines: the four CO2 times (orange dashed = rise start, orange solid = CO2 on, violet solid = CO2 off, violet dashed = mostly cleared). Grey columns: breaks between imaging runs. Nothing is imaged there, so the lines stop.*

![Heatmaps](../figures/heatmaps_relative_diameter.png)

*Figure 2. Every capillary, per mouse, sorted by its response at the end of CO2. Red = wider than baseline, blue = narrower; blank columns = breaks between runs. The strip above each mouse is the CO2 sensor, with the same vertical lines as Figure 1.*

### Light vs. deep KX

How "responding", "sustained dilation", the fitted onset, the peak and the recovery are measured here: [appendix](#the-response-rules-in-this-report).

![Group traces](../figures/features_group_traces.png)

*Figure 3. Mean over mice of each mouse's median capillary, aligned to the CO2 rise start (band: ± SEM over mice). Left: relative diameter; right: z-score. Grey: when the sensor reads ≥ 9% (median over sessions).*

Per CO2 mouse ("responding" = 2 stacks in a row ≥ 2 SD during CO2; onset, peak and recovery are medians over responding capillaries):

| Mouse | KX | Capillaries | Median at end of CO2 | Responding | Sustained dilation (3 SD) | Fitted onset | Peak | Recovery after CO2 off |
|---|---|---|---|---|---|---|---|---|
| 0920M1 | deep | 22 | +7% | 73% | 41% | 33 s | +16% | 46 s |
| 0921M6 | deep | 33 | +14% | 94% | 73% | not imaged | +22% | 27 s |
| 0921M7 | deep | 9 | +14% | 100% | 78% | 4 s | +40% | 51 s |
| 0921M8 | deep | 50 | +2% | 24% | 2% | 57 s | +8% | before CO2 off |
| 0921M9 | deep | 20 | +8% | 70% | 35% | 25 s | +17% | 25 s |
| 0831M2 | light | 46 | +9% | 76% | 54% | 42 s | +16% | 62 s |
| 0901M4 | light | 15 | +10% | 87% | 40% | 9 s | +17% | before CO2 off |
| 0902M6 | light | 23 | +14% | 100% | 87% | 37 s | +26% | 71 s |
| 0908M1 | light | 26 | +16% | 92% | 69% | 14 s | +24% | 37 s |
| 0920M4 | light | 18 | +6% | 61% | 28% | 23 s | +19% | 27 s |

- **The same animal in both groups.** M1 and M6 got CO2 under both light and deep KX. Both responded less under deep KX:

  | Animal | Peak, light KX | Peak, deep KX | Sustained dilation, light KX | Sustained dilation, deep KX |
  |---|---|---|---|---|
  | M1 | +24% | +16% | 69% | 41% |
  | M6 | +26% | +22% | 87% | 73% |

  That fits deeper anesthesia damping the response. But every animal was imaged under light KX first and under deep KX about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **0921M7's peak of +40% comes from two capillaries.** v4 widens from 4.1 to ~12 µm (3×) during CO2, and v2 to ~1.75×; both return afterwards. Real capillaries rarely triple, so the ROI may have caught a different vessel. Its other 7 capillaries look typical.
- **The response size doesn't depend on baseline diameter** (Spearman r = 0.10 for peak vs. baseline diameter, 262 CO2 capillaries). It does depend on baseline noise (r = 0.39): noisier capillaries reach higher peaks. Part of that is the measure itself: the peak here is the maximum of the trace, which noise pushes up ([appendix](#peak-and-recovery)).

### Constriction after CO2

![Constriction](../figures/features_constriction.png)

*Figure 4. CO2 minus control at matched times after CO2 off (mixed model with a random intercept per mouse; bars = 95% CI). Top: deep KX (5 vs. 3 mice); bottom: light KX (5 vs. 4).*

- **Deep KX:** CO2 capillaries sit 2–4% below the controls from 2 to 10 min after CO2 off. Every CI includes zero (closest: 6–8 min, −4%, p = 0.06). The CO2 mice sit at 0.98–1.00 and the controls at 1.01–1.03, so the controls' upward drift makes up about half of the gap.
- **Light KX:** CO2 capillaries are still 8% wider in the first 2 min (some of the gas is still in the line). After that they match the controls (within ±1%).
- **Both:** the comparison takes on whatever the controls do. Upward drift makes CO2 capillaries look constricted (deep KX); downward drift would hide a small constriction (light KX). At 3 to 5 mice per group, a 2–4% constriction can't be confirmed or ruled out.

## Caveats

- **The deep-KX groups are small:** 5 CO2 and 3 control mice. 0921M5 has only 7 capillaries, and 0921M7 only 9 after the 6 µm cut-off.
- **The CO2 vs. control split in deep KX rests on assumptions 1–3 (appendix).** If 0921M8 is in fact a control, the deep-KX results change the most.
- **Animals, not sessions, are the true unit.** M4 has two light-KX sessions (0901M4 and 0920M4), and M1, M6 and others appear in both groups. The statistics treat each session as a separate mouse, which overstates the number of independent animals a little.
- **Depth and session order are tied together.** Deep KX was always the second imaging session, ~2 weeks after light KX.
- **No capillary order is known.** All deep-KX vessels are "unknown" type.

## Questions

1. **Deep-KX controls:** are 0921M7 and 0921M8 CO2 sessions (as their sensor logs and metadata say) and 0920M2 a control? Or did the roles change between sessions? In particular, did 0921M8 really get CO2? Its sensor says yes, but its capillaries barely respond.
2. **0920M4:** light or deep KX? It sits in the deep-KX file but is labelled "Light KX". If it is light KX, why was M4 imaged under light KX twice (0901 and 0920)?
3. **0921M7 v2 and v4:** these capillaries widen 1.75× and 3× under CO2. Could you check those ROIs?
4. **0921M8's band folders** (45, 75, 105, 135, 151): is each the middle slice of a 30-slice band?
5. **0921M6:** the gas went on ~46 s before the CO2 imaging run. Was that intended?
6. **Control drift:** deep-KX controls drift slightly upward over 20 min (0920M2 and 0921M5 end ~3% above baseline), and most light-KX controls slightly downward (0831M3 ends 4% below). Is anything known that would explain it, such as the anesthesia wearing off or the focus drifting?
7. **Projection:** for each depth band, are the 30 planes flattened by taking the brightest value at each pixel (maximum projection), or by averaging?
8. **Choosing capillaries:** how were the segments to measure chosen? Were they picked on purpose as ones that run mostly sideways (parallel to the surface), or was every capillary visible in the band measured?

## Appendix

### The four CO2 times

The valve times aren't recorded, so all four times are read off the CO2 sensor in the gas line. They are our choices. The fuller account, with a minute-by-minute session, is in [`experiment_background.md`](../experiment_background.md#the-gas-what-10-co2-means); per-session times are in [`co2_timing.csv`](../results/co2_timing.csv).

- **Why the sensor and not the imaging runs.** The gas goes on as the CO2 imaging run starts (within 5 s in 12 of 13 sessions; 0921M6 46 s early) and off around when recovery imaging starts, but the sensor shows when it actually reached the line. Per Qinwen, the sensor log and the microscope start within 2–3 s of each other.
- **Rise start.** The climb from room air (0.04%) is sharp: any cut-off from 0.1% to 0.2% gives the same time within ~1 s. Onsets are measured from here rather than from CO2 on, because capillaries often start widening while CO2 is still climbing. In 0831M2, measured from 9%, the onsets looked like 12 s, but its capillaries were already widening during the minute at ~7%.
- **CO2 on and off at 9%, not 10%.** Four sessions plateau at 9.5–9.9%. On the way down, the sensor starts to fall 0–4 s before its last reading ≥ 9%, so CO2 off already marks the gas going off.
- **Mostly cleared at 1%.** After CO2 off the sensor drops fast for ~50 s, then tails off slowly: below 0.1% only after 3–4 min. 1% marks where the fast drop ends; 0.1% would sit deep in the slow tail.
- **Controls** have no sensor trace. Each gets "pseudo" CO2 times: its own run boundaries plus the CO2 sessions' median offsets from theirs.

### Assumptions made to run the analysis

| # | Issue | What we assumed | Why | Effect if wrong |
|---|---|---|---|---|
| 1 | Qinwen listed M7 and M8 as control animals, but in the deep-KX session both have a normal ~10% CO2 sensor trace and are marked as CO2 sessions. | **0921M7 and 0921M8 are CO2 sessions.** The control list applies to the light-KX session. | Both sensor traces look like every other CO2 session: a 30–33 s climb, a plateau at 10.2% and 10.9%, a normal washout. 0921M7's capillaries clearly dilate (+14%). | Deep KX would lose 2 of its 5 CO2 mice. |
| 2 | 0921M8 got CO2 by its sensor, but its capillaries barely respond: the median rises 2–3% and comes back when CO2 goes off. | **0921M8 stays a CO2 session** (a weak responder), not a control. | The gas reached the line. Sorting sessions into CO2 and control by how much they respond would be circular, and it would make the CO2 effect look bigger than it is. | Deep-KX response rates would go up (median dilation fraction 41% → 57%), and controls would gain a mouse. |
| 3 | M2 is a CO2 animal by Qinwen's list, but 0920M2 is "Only Baseline" with no sensor log. | **0920M2 is a control.** | No sensor log, and its capillaries don't respond. | None while it shows no response. |
| 4 | 0920M4 is in the deep-KX file, but its metadata says "Light KX". | **0920M4 is light KX**: the label is right and the file placement is wrong. | The label is a per-session field; the file grouping could be a filing slip. | Light KX would lose 1 of its 5 CO2 mice, and deep KX would gain one. Its response (+6% late in CO2, 28% of capillaries dilating) sits between the two groups. |
| 5 | In 0921M6 the gas started 46 s before the CO2 imaging run, during the break. The sensor already read 9.7% at the run's first stack. | **0921M6's onset times are left out.** Its peak and recovery are kept. Its baseline is unaffected: the gas came on 30 s after the baseline run ended. | The dilation started while nothing was imaged. | None for peak and recovery. |
| 6 | 0921M8's depth-band folders are single numbers (45, 75, 105, 135, 151) instead of slice ranges (`1-30`, `31-60`, …). | **Each number is the middle slice of its band.** | 45, 75, 105, 135 are the middles of 31–60, 61–90, … | Its capillaries' times within the stack shift by ~2 s (15 slices of a ~21 s stack). |

### The response rules in this report

Every rule measures a capillary against its own baseline: z = (diameter − baseline mean) ÷ baseline SD, over its 13 baseline stacks. So z = 2 means 2 baseline SDs wider than the capillary's usual width. This report uses the first-pass rules. The [supplement](feature_definitions.md) has since fixed one definition per feature, and later reports use those. Side by side:

| Measure in this report | How it is measured here | Mike's proposal | Fixed definition ([supplement](feature_definitions.md)) |
|---|---|---|---|
| **Responding** | 2 stacks in a row at z ≥ 2 during CO2 | 1 stack at z ≥ 2 | same as here (a vessel responds if it has an onset) |
| **Fitted onset** | time to 10% of a curve fitted to the capillary's trace, from the rise start; kept only if the fitted peak is ≥ 2 SD | first stack at z ≥ 2; he also cited a Nature Comms 2024 paper that fits a curve, which this follows | first of 2 stacks in a row at z ≥ 2; no fit |
| **Peak** | maximum relative diameter, from the rise start to 2 min after CO2 off | the maximum | highest 3-stack average |
| **Recovery after CO2 off** | first stack after the peak back below z = 2 | back within 2 SD | first of 2 stacks in a row below z = 2 |
| **Sustained dilation** | z ≥ 3 for 3 stacks in a row during CO2 | none | not used |
| **Constriction** | CO2 vs. controls in 2-min bins after CO2 off (mixed model, mouse intercept) | the same comparison | the same comparison, for the undershoot features |

#### Responding: 2 stacks in a row

Mike's single-stack rule also fires in control capillaries, which had no CO2, so every hit there is a false alarm. Requiring 2 stacks in a row cuts the false alarms to a quarter or less; the full comparison is in the [supplement](feature_definitions.md#onset-2-stacks-in-a-row). How often each rule used in this report fires in controls:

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

- **A maximum is pushed up by noise.** In control capillaries, which don't respond, the noisiest third "peak" at +12% by the maximum and +7% by the 3-stack average ([supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)). This is part of why noisier capillaries reach higher peaks in the results above.
- **One low stack during CO2 counts as "recovered".** That is why 0901M4 and 0921M8 show "before CO2 off". With 2 stacks in a row, 0901M4 recovers 64 s after CO2 off and 0921M8 7 s before ([`features_summary.txt`](../results/features_summary.txt), `recovery2_after_off_s`).

#### Sustained dilation

Our own rule, from the first look at the data, before Mike proposed the feature definitions: a strict check that CO2 and control capillaries separate. No control capillary passes it. It is not among the fixed definitions, which use z = 2 for whether and when a capillary responds, and relative diameter for how much.

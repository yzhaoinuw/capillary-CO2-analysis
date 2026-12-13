# Capillary diameter under CO2, updated data: all deep-KX sessions, first light-vs-deep comparison

*2026-12-11. Code: [`capillary_co2.py`](../capillary_co2.py), [`features.py`](../features.py). Numbers: [`summary.txt`](../results/summary.txt), [`features_summary.txt`](../results/features_summary.txt). Preliminary. Qinwen has now measured every deep-KX session. To have results ready for Monday, we ran the analysis on a few working assumptions rather than wait for answers; they are listed in the [appendix](#assumptions-made-to-run-the-analysis), each with its question, together with [where each response rule comes from](#how-the-response-rules-came-about). CO2 times, feature definitions and the 6 µm capillary cut-off are as in the [first version of this report](archived/capillary_diam_response_2026-12-09.md) and the 2026-12-09 feature-definitions draft. That draft has since been replaced by a short [supplement](feature_definitions_2026-12-13.md) that fixes the definitions for later analyses; this report still uses the draft's, including the fitted onset. Figures updated 2026-12-12: see [Updates](#updates).*

## Summary

- **Deep KX is complete.** All 9 deep-KX sessions now have diameters, up from 2. With light KX, that makes 17 sessions and 430 capillaries in the analysis:

  | | CO2 | Control (no CO2) |
  |---|---|---|
  | **Light KX** | 5 mice, 128 capillaries | 4 mice, 112 capillaries |
  | **Deep KX** | 5 mice, 134 capillaries | 3 mice, 56 capillaries |

  This rests on two assumptions: 0921M7 and 0921M8 count as CO2 sessions, and 0920M4 counts as light KX (see the appendix). The redose sessions are not analysed yet.
- **Capillaries dilate under CO2 in deep KX too, and about as much as in light KX.** The average trace over mice rises ~11% in deep KX and ~13% in light KX (Figure 3). Per mouse, the median responding capillary peaks at +17% (deep) and +19% (light). No control capillary shows sustained dilation in either group.
- **Fewer capillaries respond in deep KX, but that comes down to one mouse.** A median of 73% of capillaries per deep-KX CO2 mouse respond (2 stacks in a row ≥ 2 SD), against 87% in light KX. 0921M8 drives the difference: only 24% of its capillaries respond, and only weakly. Without it, deep KX looks like light KX.
- **Onset is a little later in deep KX, but within the spread.** Median fitted onset is 29 s from the CO2 rise start in deep KX and 23 s in light KX (4 and 5 mice). Recovery after CO2 off: 27 s and 37 s.
- **There may be a small constriction after CO2 in deep KX, but it is not established.** From 2 to 10 min after CO2 off, deep-KX CO2 capillaries sit 2–4% below the deep-KX controls. None of the time bins clears chance: 6–8 min comes closest (p = 0.06, 95% CI −8% to 0%). Part of the gap is the controls drifting *upward* (+1–3%), not the CO2 capillaries dropping. In light KX, CO2 and controls are the same from 2 min on.

![Relative diameter traces](../figures/traces_relative_diameter.png)

*Figure 1. Diameter ÷ the vessel's baseline mean, per mouse (left axis): grey = single capillaries, black = median. Blue, right axis (CO2 mice only): the CO2 sensor. Vertical lines, orange while CO2 rises: rise start (dashed) and reaching 9% (solid); violet while it falls: last reading ≥ 9% (solid) and below 1% (dashed). Grey columns: breaks between imaging runs. Nothing is imaged there, so the lines stop.*

![Heatmaps](../figures/heatmaps_relative_diameter.png)

*Figure 2. Every capillary, per mouse, sorted by its response at the end of CO2. Red = wider than baseline, blue = narrower; blank columns = breaks between runs. The strip above each mouse is the CO2 sensor, with the same vertical lines as Figure 1.*

## Results

### Light vs. deep KX

The response rules ("responding", "sustained dilation", fitted onset) and where each comes from are in the [appendix](#how-the-response-rules-came-about).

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

- **The same animal in both depths.** M1 and M6 got CO2 under both light and deep KX. Both responded less under deep KX:

  | Animal | Peak, light → deep | Sustained dilation, light → deep |
  |---|---|---|
  | M1 | +24% → +16% | 69% → 41% |
  | M6 | +26% → +22% | 87% → 73% |

  That fits deeper anesthesia damping the response. But the deep-KX session was always imaged second, about 2 weeks later, so anesthesia depth and time since surgery can't be told apart.
- **0921M7's peak of +40% comes from two capillaries.** v4 widens from 4.1 to ~12 µm (3×) during CO2, and v2 to ~1.75×; both return afterwards. Real capillaries rarely triple, so the ROI may have caught a different vessel. Its other 7 capillaries look typical.
- **The response size doesn't depend on baseline diameter** (Spearman r = 0.10 for peak vs. baseline diameter, 262 CO2 capillaries). It does depend on baseline noise (r = 0.39): noisier capillaries reach higher peaks.

### False alarms in the deep-KX controls

The same response rules applied to control capillaries show how often noise alone looks like a response:

| Rule | Light-KX controls | Deep-KX controls |
|---|---|---|
| a single stack ≥ 2 SD | 22% | 55% |
| 2 stacks in a row ≥ 2 SD | 4% | 14% |
| fitted response accepted | 4% | 9% |
| sustained dilation (3 SD, 3 stacks) | 0% | 0% |

Control capillaries drift slowly over the ~20 min, without any CO2. During the CO2 window (minutes 5–10), the median deep-KX control capillary sits 0–2% *above* baseline, and two of the three end ~3% above (0920M2, 0921M5). The light-KX controls sit 1–2% *below* baseline (0831M3 ends 4% below). A capillary that already sits a little higher needs less noise to cross 2 SD, so deep-KX controls pass the thresholds more often. The 2-in-a-row rule is therefore weaker evidence in deep KX: about 1 in 7 control capillaries would pass it. The 3-SD sustained rule still gives no false alarms.

### Constriction after CO2

![Constriction](../figures/features_constriction.png)

*Figure 4. CO2 minus control at matched times after CO2 off (mixed model with a random intercept per mouse; bars = 95% CI). Top: deep KX (5 vs. 3 mice); bottom: light KX (5 vs. 4).*

- **Deep KX:** CO2 capillaries sit 2–4% below the controls from 2 to 10 min after CO2 off. Every CI includes zero (closest: 6–8 min, −4%, p = 0.06). The CO2 mice sit at 0.98–1.00 and the controls at 1.01–1.03, so the controls' upward drift makes up about half of the gap.
- **Light KX:** CO2 capillaries are still 8% wider in the first 2 min (some of the gas is still in the line). After that they match the controls (within ±1%).
- **Both:** the comparison takes on whatever the controls do. Upward drift makes CO2 capillaries look constricted (deep KX); downward drift would hide a small constriction (light KX). At 3 to 5 mice per group, a 2–4% constriction can't be confirmed or ruled out.

## Caveats

- **The deep-KX groups are small:** 5 CO2 and 3 control mice. 0921M5 has only 7 capillaries, and 0921M7 only 9 after the 6 µm cut-off.
- **The CO2 vs. control split in deep KX rests on assumptions 1–3 (appendix).** If 0921M8 is in fact a control, the deep-KX results change the most.
- **Animals, not sessions, are the true unit.** M4 now has two light-KX sessions (0901M4 and 0920M4), and M1, M6 and others appear in both groups. The statistics treat each session as a separate mouse, which overstates the number of independent animals a little.
- **Depth and session order are tied together.** Deep KX was always the second imaging session, ~2 weeks after light KX.
- **No capillary order is known.** All deep-KX vessels are "unknown" type.

## Questions for Mike and Qinwen

1. **Deep-KX controls:** are 0921M7 and 0921M8 CO2 sessions (as their sensor logs and metadata say) and 0920M2 a control? Or did the roles change between sessions? In particular, did 0921M8 really get CO2? Its sensor says yes, but its capillaries barely respond.
2. **0920M4:** light or deep KX? It sits in the deep-KX file but is labelled "Light KX". If it is light KX, why was M4 imaged under light KX twice (0901 and 0920)?
3. **0921M7 v2 and v4:** these capillaries widen 1.75× and 3× under CO2. Could you check those ROIs?
4. **0921M8's band folders** (45, 75, 105, 135, 151): is each the middle slice of a 30-slice band?
5. **0921M6:** the gas went on ~46 s before the CO2 imaging run. Was that intended?
6. **Control drift:** deep-KX controls drift slightly upward over 20 min (0920M2 and 0921M5 end ~3% above baseline), and most light-KX controls slightly downward (0831M3 ends 4% below). Is anything known that would explain it, such as the anesthesia wearing off or the focus drifting?
7. **Response rules** ([how they came about](#how-the-response-rules-came-about), in the appendix): keep both the 2-SD rule (with 2 stacks in a row) and our 3-SD sustained rule, or settle on one?

## Appendix

### Assumptions made to run the analysis

| # | Issue | What we assumed | Why | Effect if wrong |
|---|---|---|---|---|
| 1 | Qinwen listed M7 and M8 as control animals, but in the deep-KX session both have a normal ~10% CO2 sensor trace and are marked as CO2 sessions. | **0921M7 and 0921M8 are CO2 sessions.** The control list applies to the light-KX session. | Both sensor traces look like every other CO2 session: a 30–33 s climb, a plateau at 10.2% and 10.9%, a normal washout. 0921M7's capillaries clearly dilate (+14%). | Deep KX would lose 2 of its 5 CO2 mice. |
| 2 | 0921M8 got CO2 by its sensor, but its capillaries barely respond: the median rises 2–3% and comes back when CO2 goes off. | **0921M8 stays a CO2 session** (a weak responder), not a control. | The gas reached the line. Sorting sessions into CO2 and control by how much they respond would be circular, and it would make the CO2 effect look bigger than it is. | Deep-KX response rates would go up (median dilation fraction 41% → 57%), and controls would gain a mouse. |
| 3 | M2 is a CO2 animal by Qinwen's list, but 0920M2 is "Only Baseline" with no sensor log. | **0920M2 is a control.** | No sensor log, and its capillaries don't respond. | None while it shows no response. |
| 4 | 0920M4 is in the deep-KX file, but its metadata says "Light KX". | **0920M4 is light KX**: the label is right and the file placement is wrong. | The label is a per-session field; the file grouping could be a filing slip. | Light KX would lose 1 of its 5 CO2 mice, and deep KX would gain one. Its response (+6% late in CO2, 28% of capillaries dilating) sits between the two groups. |
| 5 | In 0921M6 the gas started 46 s before the CO2 imaging run, during the break. The sensor already read 9.7% at the run's first stack. | **0921M6's onset times are left out.** Its peak and recovery are kept. Its baseline is unaffected: the gas came on 30 s after the baseline run ended. | The dilation started while nothing was imaged. | None for peak and recovery. |
| 6 | 0921M8's depth-band folders are single numbers (45, 75, 105, 135, 151) instead of slice ranges (`1-30`, `31-60`, …). | **Each number is the middle slice of its band.** | 45, 75, 105, 135 are the middles of 31–60, 61–90, … | Its capillaries' times within the stack shift by ~2 s (15 slices of a ~21 s stack). |

### How the response rules came about

Every rule measures a capillary against its own baseline: z = (diameter − baseline mean) ÷ baseline SD, using the 13 baseline stacks. So z = 2 means 2 baseline SDs above the capillary's usual width. The rules mix Mike's definitions with a few we added:

| Rule | Used for | Source |
|---|---|---|
| **Onset:** first stack with z ≥ 2 | onset time | Mike (2026-12-09) |
| **Recovery:** back within 2 SD (z < 2) | recovery time, time dilated | Mike |
| **Peak:** the maximum | peak size and time | Mike |
| **Constriction:** CO2 vs. controls at matched times | constriction | Mike |
| **Fitted onset:** time to 10% of a fitted peak | fitted onset | the Nature Comms 2024 paper Mike pointed to |
| **2 stacks in a row at z ≥ 2** | "Responding" (which capillaries count, and whose onsets and peaks go into the medians) | ours. Mike's single-stack rule also fires in 22–55% of control capillaries (table below); requiring 2 in a row cuts that to 4–14%. |
| **Accept a fit only if its peak is ≥ 2 SD** | fitted onset | ours, to keep fits to noise out |
| **Sustained dilation:** z ≥ 3 for 3 stacks in a row during CO2 | the "Sustained dilation" column | ours, from the first look at the data, before Mike's definitions. A strict check that CO2 and control separate: no control capillary passes it. |
| **Sustained undershoot:** z ≤ −3 for 3 stacks, from the 5th recovery stack on | the undershoot counts in [`summary.txt`](../results/summary.txt) | ours, same origin |

So "Responding" and "Sustained dilation" in the tables below are two different rules: the first is Mike's 2-SD threshold plus our 2-in-a-row requirement, the second is our stricter 3-SD rule. If Mike prefers one scale, the other can be dropped.

### Updates

- **2026-12-12, figures only.** In Figure 1, each imaging run is now its own line segment, so the lines stop at the breaks instead of bridging time that wasn't imaged. The CO2 axis starts at the bottom of each panel, and control mice have no CO2 axis. The CO2 times are now four lines in two colours: orange for the rise (rise start, reaching 9%) and violet for the fall (last reading ≥ 9%, below 1%). The below-1% line is new. It marks where the fast drop ends, ~50 s after the last 9% reading. The fall itself starts 0–4 s before that reading, so the last 9% reading already marks the gas going off. No numbers in this report changed.

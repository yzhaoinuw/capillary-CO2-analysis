# Supplement: how each CO2 response feature is measured

*Last revised 2026-12-29. Code: [`feature_definitions.py`](../feature_definitions.py), [`capillary_co2.py`](../capillary_co2.py) (the CO2 times). Numbers: [`results/feature_definitions.txt`](../results/feature_definitions.txt), per-session CO2 times [`results/co2_timing.csv`](../results/co2_timing.csv). Later reports use these definitions and link here, without repeating the comparisons.*

This report fixes the reference times and the seven response features that every later report uses. The onset rule is Mike's, and the reference for recovery is Qinwen's suggestion (both 2026-12-22). The checks use Qinwen's data, the only set with a CO2 sensor and controls on the same clock. It answers:

1. Which reference times are the features measured from?
2. How is each of the seven response features measured: onset, time and size of the peak, time spent dilated, time to recover, and time and size of the undershoot?
3. Where a definition departs from Mike's proposal, why, and what do the data show?

## Summary

- **(1) Onsets are timed from the CO2 rise start, and recovery from the start of the recovery recording** ([why this reference](#recovery-is-timed-from-the-recovery-recording)). The CO2 the mouse breathes starts and ends at these times:

  | Time | Definition | In the per-mouse figures | Used for |
  |---|---|---|---|
  | **Rise start** | the sensor leaves room air (first reading ≥ 0.1%) | orange, dashed | onset times are measured from here |
  | **CO2 on** | first reading ≥ 9% | orange, solid | start of the ~10% CO2 period |
  | **Nose cone off** | the CO2 recording's last frame (the frame clock, not the sensor) | violet, solid | end of the search for an onset; the peak is searched to 2 min after it |
  | **Recovery recording starts** | its first frame; 22–61 s after the cone comes off | dash-dotted (example figure) | recovery and the undershoot are timed from here |

  The rise start and CO2 on are read off each session's CO2 sensor; they are our choices, and Mike has not defined them ([appendix](#the-four-co2-times)). The last two are on the microscope's frame clock. The sensor's own end-of-CO2 times (last reading ≥ 9%, first reading < 1%) are not used for any feature: the cone is already off by then ([when the mouse stops breathing CO2](#when-the-mouse-stops-breathing-co2)). In a typical session the rise starts 5–6 min into imaging, the sensor reaches 9% some 30–40 s later, and the mouse breathes ~10% CO2 for 4–6 min. Control sessions get no gas; they are given the CO2 sessions' typical times, so the two can be compared at matched times.
- **(2) The seven features:**

  | # | Feature | How we measure it | Mike's proposal | |
  |---|---|---|---|---|
  | 1 | Onset time | First **3-stack average above the dilation line**, between the CO2 rise start and the nose cone coming off. Timed from the CO2 rise start. | First 3-stack average above the highest one in the baseline | [same](#onset-above-every-baseline-average) |
  | 2 | Time of maximum dilation | Time of the peak (feature 3), from the CO2 rise start | Time of the maximum | same |
  | 3 | Size of maximum dilation | Highest **3-stack average** of relative diameter, from the CO2 rise start to 2 min after the cone comes off | Maximum of the trace | [changed](#peak-size-3-stack-average-in-relative-diameter) |
  | 4 | Time spent dilated | From onset to recovery | Time above 2 SD | [changed](#recovery-back-at-the-dilation-line) |
  | 5 | Time to recover to baseline | First 3-stack average back at or below the dilation line, after the peak. Timed from the start of the recovery recording (negative = recovered before it). | Back within 2 SD | [changed](#recovery-back-at-the-dilation-line) |
  | 6 | Time of undershoot | Time of the lowest 3-stack average in the first 10 min of the recovery recording, from its start | none per vessel | [new](#undershoot-only-meaningful-against-controls) |
  | 7 | Size of undershoot | That lowest 3-stack average, as relative diameter | none per vessel | [new](#undershoot-only-meaningful-against-controls) |

  Rules that apply to all seven:

  - **Baseline** = the vessel's stacks before CO2. **Relative diameter** = diameter ÷ baseline mean (1.10 = 10% wider).
  - **The dilation line** = the highest 3-stack average within the vessel's own baseline. A vessel is dilated while its 3-stack average is above this line.
  - **A vessel "responds" if it has an onset.** The timing features (1, 2, 4, 5) are given only for responding vessels. Peak and undershoot (3, 6, 7) are given for every vessel, controls included, so they can be compared.
  - **Everything is counted in stacks, not seconds,** so the same rules apply to Stella's and Yingshan's slower sampling. Their times are just coarser.
  - **Reference times:** for Qinwen's sessions the rise start comes from the CO2 sensor and the other times from the frame clock; controls get the CO2 sessions' typical times. For Yingshan's and Stella's, the first CO2-labelled row is the rise start and the first row after CO2 is both the end of CO2 and the start of recovery. Seven of Stella's 12 sessions have no times yet.
- **(3) The new onset rule finds dilation earlier, but it also finds it in many capillaries that got no CO2.**
  - **Onset:** the median light-KX onset is 27 s after the rise start, against 64 s with the previous rule (2 stacks in a row at ≥ 2 SD); in deep KX, 49 s against 92 s. The cost: it fires in **30% of light-KX and 61% of deep-KX control capillaries**, against 4% and 14%. So the *time* of an onset is usable, but the *share of capillaries responding* no longer separates CO2 from no CO2.
  - **Recovery uses the onset's line,** so that "time dilated" is the time above one line. This is our choice; Mike's rule covers the onset only.
  - **The peak is a 3-stack average, in relative diameter:** the maximum is pushed up by noise (+12.0% in the noisiest third of controls), and averaging halves that (+6.6%).
  - **The undershoot is only meaningful against controls:** per vessel, it is about as deep in controls as in CO2 capillaries.

> **Please read before using any "share responding" number.** Mike's onset rule is in use throughout these reports, and it catches dilation early, as intended. The price is that it also fires in 30% of light-KX and 61% of deep-KX **control** capillaries, which breathed no CO2. With that many false alarms the share of capillaries that respond is ~100% in every group and for every imager: it no longer separates CO2 from no CO2, nor one imager from another, and it should not be quoted on its own. Every table that gives it also gives the share under the previous rule (2 stacks in a row at ≥ 2 SD), which keeps controls at 4% and 14%. The onset *times* are unaffected by this and are the reason for the rule. The choice is Mike's: if he would rather keep a usable share, the 3-stack average above 2 SD finds onsets nearly as early with few false alarms ([table](#onset-above-every-baseline-average), [question 5](#questions)).

![Example vessels](../figures/feature_definitions_example.png)

*Figure 1. The features on one CO2 capillary (left) and one control capillary (right), light KX. Dots: single stacks; coloured line: 3-stack average; dashed: the dilation line. The control has no onset, so it has no timing features, but it still has a peak (+2%) and an undershoot (−4%). Dotted: CO2 rise start (onset and peak are timed from it); dash-dotted: start of the recovery recording (recovery and undershoot are timed from it).*

## Results

### Onset: above every baseline average

A capillary has dilated once its 3-stack average rises above every 3-stack average of its own baseline. This is Mike's rule. The line sits low, at a median of 2–3% above baseline, against 5–8% for 2 SD, so it is crossed earlier.

Control capillaries had no CO2, so any onset found in them is a false alarm. The rules side by side, on the same data:

| Rule | Light KX: CO2 | Light KX: control | Deep KX: CO2 | Deep KX: control | Median onset, light | Median onset, deep |
|---|---|---|---|---|---|---|
| **3-stack average above every baseline average (chosen)** | 97% | **30%** | 91% | **61%** | 27 s | 49 s |
| The same, 2 in a row | 97% | 20% | 86% | 54% | 27 s | 53 s |
| Single stack above every baseline average | 98% | 61% | 98% | 89% | 22 s | 53 s |
| Single stack above the highest baseline stack | 95% | 29% | 89% | 57% | 41 s | 72 s |
| 3-stack average above 2 SD | 93% | 4% | 69% | 18% | 49 s | 117 s |
| 2 stacks in a row above 2 SD (previous) | 86% | 4% | 61% | 14% | 64 s | 92 s |

*Percentages: capillaries with an onset (110, 112, 152 and 56). Onsets: median over the CO2 mice, from the rise start.*

**Why it fires in controls.** The baseline gives 11 averages and the CO2 period about as many. If nothing happens, the highest of all of them is about as likely to fall in one period as in the other. So a capillary that only fluctuates crosses the line about half the time, however quiet it is. An upward drift, as in the deep-KX controls, makes it more likely still. Asking for 2 averages in a row barely helps, because neighbouring averages share 2 of their 3 stacks.

**What that means for the results:**

- **The share responding is close to 100% everywhere** and no longer tells groups or imagers apart. Where a report compares shares, it also gives the previous, stricter rule ("2-SD rule").
- **Onset times lean early.** A false crossing can come before the real dilation, and the average is centred on its middle stack, so it can cross one stack (~22 s, 25–30 s for Yingshan) before the first clearly dilated stack.
- **The best compromise in this table is the 3-stack average above 2 SD:** about as few false alarms as the previous rule (4% and 18%), and 93% of light-KX CO2 capillaries found, at 49 s. In deep KX it finds only 69% of them, and later. Which to keep is [question 5](#questions).

### Peak size: 3-stack average, in relative diameter

**The maximum of a noisy trace is pushed up by the noise.** Control capillaries don't respond, so their "peak" is pure noise, and it grows with how noisy the capillary is:

| Control capillaries | Baseline noise (SD) | "Peak", maximum (Mike) | "Peak", 3-stack average (ours) |
|---|---|---|---|
| Quietest third | 1.8% | +1.9% | +0.7% |
| Middle third | 3.0% | +5.5% | +2.6% |
| Noisiest third | 5.5% | +12.0% | +6.6% |

Averaging 3 stacks halves this bias. This matters for comparing imagers: a noisier setup, or one with more stacks during CO2, would otherwise show larger peaks without larger responses.

*Why 3 stacks.* We picked this number on judgement, without testing other window sizes. It's the smallest window centred on a stack (a 2-stack average falls between two stacks and shifts the peak time by half a stack). It's short compared with the response: about 66 s for Qinwen, 75–90 s for Yingshan and 85–153 s for Stella's timed sessions, while a dilation lasts minutes. It cuts random noise to about 58% (1/√3). And it counts stacks, not seconds, so it works the same way for the other imagers.

**Relative diameter, not z, for size** (Mike asked us to compare the two). z divides each vessel's response by its own baseline noise, and that noise differs between imagers:

| Imager | Capillaries | Baseline stacks | Baseline noise, median |
|---|---|---|---|
| Qinwen | 430 | 13 | 3.1% |
| Stella | 111 | ~10 | 2.5% |
| Yingshan | 110 | ~10 | 2.6% |

The same +10% dilation is z ≈ 3.2 for Qinwen's typical capillary but z ≈ 4 for Stella's and Yingshan's. Relative diameter is also the physical size, which is what the trends against baseline diameter, depth and the other factors need.

### Recovery: back at the dilation line

Recovery is the first 3-stack average back at or below the line that defined the onset. With two different lines, a capillary that peaks between them would count as dilated and recovered at the same moment. In 0921M8, half the capillaries with an onset peak below 2 SD.

### When the mouse stops breathing CO2

Per Qinwen, the nose cone comes off when the CO2 recording stops, so from that frame on the mouse breathes room air. The CO2 period therefore ends at the CO2 recording's last frame, and nothing the sensor does afterwards is part of it. Two consequences run through every figure and every feature:

- **The sensor trace stops there in the per-mouse figures** (data overview, Figures 5 and 6). What follows is the sampling line emptying, not the air at the mouse, and drawing it beside the diameters would invite reading a 5% sensor value as 5% inhaled CO2.
- **Onsets are searched up to that frame, and the peak up to 2 min after it,** rather than up to the sensor's last reading ≥ 9%. The two differ by 15–53 s, about one to two stacks.

The sensor still shows that the gas behaves the same way in every session:

![CO2 fall](../figures/co2_fall.png)

*Figure 2. The CO2 sensor at the end of CO2 in all 13 sessions with a log. Left: lined up on the start of the recovery recording. Right: lined up on the start of the fall (last reading ≥ 97% of the plateau). The cone is already off everywhere in this figure.*

- **The fall has the same shape in all 13 sessions** (right). The sensor drops to half in 13–16 s and below 1% in 37–66 s, whatever the plateau was. After 5 min it reads at most 0.07%, and no session shows CO2 coming back. Qinwen's "consistent across all sessions" holds.
- **The sensor lags the cone.** It is still at its plateau for 13–52 s after the CO2 recording ends, and only then falls. That fits a sensor downstream of the mouse in the gas line, which keeps reading the gas already in the line; it would also fit the gas being turned off a little after the cone came off. The sensor cannot tell these apart, and neither can the diameters ([question 4](#questions)).

### Recovery is timed from the recovery recording

Recovery and the undershoot are timed from the first frame of the recovery recording, as Qinwen suggested. Three things speak for it: every session has it, controls included; it is on the microscope's own clock; and it is the same event for all three imagers.

It is not the moment the CO2 stops: the recovery recording starts 22–61 s after the cone comes off (median 36 s), the break during which nothing is imaged. So a recovery time of 0 s means "already recovered by the first recovery stack", which includes recovering during that break.

### Undershoot: only meaningful against controls

Mike didn't define a per-vessel undershoot. He proposed comparing with controls at matched times. Our per-vessel version (lowest 3-stack average in the first 10 min of recovery) gives about the same values in controls as in CO2 capillaries:

| Group | Undershoot, median | Range of mouse medians | Crosses −2 SD for 2 stacks |
|---|---|---|---|
| Light KX, CO2 | −6.1% | −7.6 to −3.6% | 45% |
| Light KX, control | −5.0% | −8.7 to −3.3% | 45% |
| Deep KX, CO2 | −5.0% | −6.0 to −0.6% | 38% |
| Deep KX, control | −4.0% | −4.7 to −3.4% | 9% |

So in Qinwen's data, the undershoot features mostly measure slow drift and noise, not a CO2 effect. A threshold rule doesn't solve this (45% of light-KX controls cross −2 SD). We keep the features because they are among the seven to be correlated. Any analysis of them compares CO2 capillaries with controls at the same times, which was his own proposal. Why drift is handled with controls rather than by subtracting a trend: [appendix](#drift-and-why-we-dont-detrend).

## Caveats

- **The checks use Qinwen's data only.** It is the only set with a CO2 sensor and controls on the same clock.
- **The false alarms are not removed, only known** ([Onset](#onset-above-every-baseline-average)). Any statement about how many capillaries respond needs the controls next to it.
- **Seven of Stella's 12 sessions have no known stack interval,** so they have the peak and the undershoot size only.
- **Fewer baseline stacks for the other imagers.** With ~10 baseline stacks instead of 13, there are fewer averages to beat, so their line sits a little lower and is crossed by chance a little more often.
- **The 3-stack window is a judgement call,** not tested against other sizes ([Peak size](#peak-size-3-stack-average-in-relative-diameter)).

## Questions

To confirm with Mike: the CO2 times, which are our choices (1–3), and the onset rule (5). Question 4 is for Qinwen.

1. **Onset reference:** should dilation onset be measured from the rise start (CO2 starts to arrive), or from when CO2 reaches its target level?
2. **0831M2** got CO2 in two steps (~7%, then 10–13%). Keep it in the onset comparisons, or flag it?
3. **The 9% floor:** is 9% an acceptable floor for "10% CO2"? Four sessions plateau at 9.5–9.9%. Redose 0930M6 sits at 13.4%: same question at the top.
4. **Where is the CO2 sensor, and when was the gas turned off?** We now end the CO2 period at the CO2 recording's last frame, where the cone comes off. The sensor stays at its plateau for another 13–52 s and only then falls, which fits a sensor sitting downstream in the gas line — but also fits the gas running on for a few seconds after the cone came off. Knowing which moves the end of CO2 by up to a stack.
5. **Onset rule, for Mike:** your rule fires in 30% (light KX) and 61% (deep KX) of the control capillaries, so the share of capillaries responding stops being usable (see the note in the summary). It is in use, and the onset times it gives are the earliest of the rules we compared. Keep it, or switch to the 3-stack average above 2 SD, which finds onsets at 49 s instead of 27 s in light KX with 4% false alarms ([table](#onset-above-every-baseline-average))?

## Appendix

### The four CO2 times

The valve times aren't recorded, so all four times are read off the CO2 sensor in the gas line (what it shows: [data overview](data_overview.md#the-co2-sensor)). They are our choices (the first three decided 2026-12-11, the fourth 2026-12-12), and things the sensor directly shows, not modelled times. Per-session times are in [`co2_timing.csv`](../results/co2_timing.csv), where `co2_clear_s` is the mostly-cleared time and `washout_s` = clear − off.

Only the first two, the rise start and CO2 on, are used for the features. The last two, CO2 off (last reading ≥ 9%) and mostly cleared (first reading < 1%), describe the sensor after the nose cone is already off, so they are kept as a record of the gas and are not drawn in the per-mouse figures ([when the mouse stops breathing CO2](#when-the-mouse-stops-breathing-co2)).

- **Why the sensor and not the imaging runs.** The gas goes on as the CO2 imaging run starts (within 5 s in 12 of 13 sessions; 0921M6 46 s early) and off around when recovery imaging starts, but the sensor shows when it actually reached the line. Per Qinwen, the sensor log and the microscope start within 2–3 s of each other.
- **Rise start.** The climb from room air (0.04%) is sharp: any cut-off from 0.1% to 0.2% gives the same time within ~1 s. Onsets are measured from here rather than from CO2 on, because capillaries often start widening while CO2 is still climbing, before it reaches 9%. In 0831M2, measured from 9%, the onsets looked like 12 s, but its capillaries were already widening during the minute at ~7%.
- **CO2 on and off at 9%, not 10%.** The 9% margin keeps sessions that plateau just under 10% (9.5–9.9% in four of them). On the way down, the sensor starts to fall 0–4 s before its last reading ≥ 9%, so CO2 off already marks the gas going off, as the rise start does for the gas going on.
- **Mostly cleared at 1%.** After CO2 off the sensor drops fast for ~50 s, then tails off slowly: below 0.1% only after 3–4 min, and moving a cut-off from 0.1% to 0.2% shifts it by ~70 s. 1% marks where the fast drop ends (the user's choice, 2026-12-12); 0.1% would sit deep in the slow tail.
- **Controls** have no sensor trace. Each gets "pseudo" CO2 times: its own run boundaries plus the CO2 sessions' median offsets from theirs.
- **The archived reports of 2026-12-09 and 2026-12-10** used the halfway point of the climb (~5%), which has no direct meaning and fell ~18 s after the rise start. Their update notes give the shift.

### Drift, and why we don't detrend

Capillaries drift slowly on their own: control capillaries end a session about −3% to +7% from their baseline, depending on the mouse. Detrending (fitting a slow trend and subtracting it) is explained in [`background.md`](../background.md#drift-and-why-we-dont-detrend). We checked it on Qinwen's 430 capillaries (2026-12-14, a one-off check, not in `results/`):

- **The baseline noise is mostly random scatter, not drift.** About 9–23% of capillaries show a straight-line trend during baseline (5% would be chance). But removing it lowers the baseline SD only slightly, for example 3.0% → 2.8%.
- **Removing each capillary's own trend makes things worse.** The only trend we can estimate without touching the CO2 period comes from the 13 baseline stacks, and it has to be extended over the full 20 minutes. Errors in that slope grow as it is extended. In controls, false "responses" rose from 4% to 24% (light KX), and the spread of the post-CO2 dip more than doubled.
- **Part of the drift is shared by all capillaries in a mouse.** This points to focus drift or the anesthesia changing.

So drift is handled with controls, not by detrending: a CO2 mouse counts as constricted only if it leaves the range the control mice drift over at the same times ([capillary report](capillary_diam_response.md#constriction-after-co2)).

### Data

Qinwen's 17 sessions with diameter data (10 CO2, 7 controls), 430 capillaries ≤ 6 µm at baseline. 0903M9 is excluded (woke up). The baseline-noise row for Stella and Yingshan uses their air stacks before the first CO2 label; nothing else from their data is used here. 0921M6's gas rose before its CO2 run was imaged, so its onsets and times dilated are left out of the per-mouse numbers. More on the data: [data overview](data_overview.md).

### Dropped from the first-pass rules

- **The fitted onset** ([below](#the-fitted-onset)). No live report uses it; the archived first version of the capillary response report quotes fitted onsets.
- **The peak-vs.-noise figure.** Its conclusion is summarized under [Peak size](#peak-size-3-stack-average-in-relative-diameter).
- **The matched-time constriction comparison.** It is an analysis rather than a definition, and is in the [capillary response report](capillary_diam_response.md#constriction-after-co2), next to the undershoot features.

#### The fitted onset

Not used in any live report. The first look at the data (2026-12-09 to 12-11) timed onsets by fitting a curve, following the Nature Communications 2024 paper Mike cited ([doi 10.1038/s41467-024-49698-9](https://doi.org/10.1038/s41467-024-49698-9)). The code is `response_model` and `fit_onset` in [`features.py`](../features.py); the per-mouse fitted onsets are in [`features_summary.txt`](../results/features_summary.txt) (`onset_fit_s`).

**What it is for.** A threshold onset is decided by single noisy stacks. The first stack above 2 SD comes late in a noisy capillary, which needs a big rise to clear 2 SD, and early by chance in some. A fitted curve uses the whole trace instead: it fits an idealized response to every stack and reads the onset off the smooth curve, at the point where the rise begins. The same fit also gives the response's size, its delay, and how fast it rises and falls.

**The curve.** It is fitted to the capillary's relative diameter minus 1 (0 = baseline), over the whole recording, with time counted from the CO2 rise start:

- flat at baseline until a delay *d*;
- then rising toward a plateau *A*, exponentially: it covers 63% of the remaining way every *τ*<sub>on</sub> seconds;
- the rise stops at CO2 off (shifted by the same delay *d*), and the curve then decays back to baseline, exponentially with time constant *τ*<sub>off</sub>.

CO2 off comes from the sensor; the four other numbers (*A*, *d*, *τ*<sub>on</sub>, *τ*<sub>off</sub>) are fitted by least squares. A fit can get stuck depending on where it starts, so it is started from three delays (0, 60 and 150 s) and the closest fit is kept.

**The onset** is the time the fitted curve reaches 10% of its fitted peak (its height at CO2 off); 10% follows the paper. A fit counts only if its fitted peak is at least 2 baseline SDs; otherwise the capillary has no fitted onset.

![Example fits](../figures/features_example_fits.png)

*Figure 3. Six CO2 capillaries spanning the range of fitted peak size. Dots: relative diameter per stack; blue: the fitted curve; dashed: baseline + 2 SD; dotted vertical line: the first single stack at ≥ 2 SD (Mike's original rule, not the onset used now); solid vertical line: the fitted onset; grey: CO2 sensor ≥ 9%. The two "rejected" fits peak below 2 SD: a capillary that narrows (top left) and a weak response (top middle).*

**Why fitted onsets come earlier.** 10% of the rise is reached before the trace clearly clears 2 SD. Per mouse, fitted onsets came 16 s to 2.5 min before those of the 2-in-a-row rule (2 stacks in a row above 2 SD).

**Why it was dropped:**

- It isn't one of the seven features, and it needs much more machinery than a threshold. Its false-alarm rate in controls is low, though (4–9%).
- It assumes one shape: a rise toward a plateau and a smooth return to baseline. Capillaries that keep rising, narrow, or drop below baseline after CO2 are fitted poorly. In Figure 3, 0920M1 v15 falls to ~0.8 after CO2 off while the curve returns to 1.0.
- Each fit needs a check of its own (the 2-SD peak test above), and a fit can settle on a poor solution.

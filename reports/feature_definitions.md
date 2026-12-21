# Supplement: how each CO2 response feature is measured

*Last revised 2026-12-21. Code: [`feature_definitions.py`](../feature_definitions.py), [`capillary_co2.py`](../capillary_co2.py) (the CO2 times). Numbers: [`results/feature_definitions.txt`](../results/feature_definitions.txt), per-session CO2 times [`results/co2_timing.csv`](../results/co2_timing.csv). Later reports use these definitions and link here, without repeating the comparisons.*

This report fixes the reference times and the seven response features that every later report uses. The checks use Qinwen's data, the only set with a CO2 sensor and controls on the same clock. It answers:

1. Which reference times are the features measured from?
2. How is each of the seven response features measured: onset, time and size of the peak, time spent dilated, time to recover, and time and size of the undershoot?
3. Where a definition departs from Mike's proposal, why, and what do the data show?

## Summary

- **(1) Four CO2 times, read off each session's CO2 sensor, are the reference points.** They are our choices; Mike has not defined any of them. Why the sensor, and why these cut-offs: [appendix](#the-four-co2-times).

  | CO2 time | Definition | In the figures | Used for |
  |---|---|---|---|
  | **Rise start** | the sensor leaves room air (first reading ≥ 0.1%) | orange, dashed | onset times are measured from here |
  | **CO2 on** | first reading ≥ 9% | orange, solid | start of the ~10% CO2 period |
  | **CO2 off** | last reading ≥ 9% | violet, solid | recovery and constriction are measured from here |
  | **Mostly cleared** | first reading < 1% after CO2 off | violet, dashed | figures only |

  In a typical session the rise starts 5–6 min into imaging, the sensor reaches 9% typically 30–40 s later, stays there for 4–6 min, and drops below 1% about 50 s after CO2 off. Control sessions get no gas; they are given the CO2 sessions' typical times, so the two can be compared at matched times.
- **(2) The seven features:**

  | # | Feature | How we measure it | Mike's proposal | |
  |---|---|---|---|---|
  | 1 | Onset time | First of **2 stacks in a row** at ≥ 2 SD above baseline, between the CO2 rise start and CO2 off. Timed from the CO2 rise start. | First stack ≥ 2 SD | [changed](#onset-2-stacks-in-a-row) |
  | 2 | Time of maximum dilation | Time of the peak (feature 3), from the CO2 rise start | Time of the maximum | same |
  | 3 | Size of maximum dilation | Highest **3-stack average** of relative diameter, from the CO2 rise start to 2 min after CO2 off | Maximum of the trace | [changed](#peak-size-3-stack-average-in-relative-diameter) |
  | 4 | Time spent dilated | From onset to recovery | Time above 2 SD | same |
  | 5 | Time to recover to baseline | First of **2 stacks in a row** back below 2 SD after the peak. Timed from CO2 off (negative = recovered while CO2 was still on). | Back within 2 SD | [changed](#recovery-2-stacks-in-a-row) |
  | 6 | Time of undershoot | Time of the lowest 3-stack average in the 10 min after CO2 off, from CO2 off | none per vessel | [new](#undershoot-only-meaningful-against-controls) |
  | 7 | Size of undershoot | That lowest 3-stack average, as relative diameter | none per vessel | [new](#undershoot-only-meaningful-against-controls) |

  Rules that apply to all seven:

  - **Baseline** = the vessel's stacks before CO2. **Relative diameter** = diameter ÷ baseline mean (1.10 = 10% wider). **z** = how many baseline SDs the vessel is above its baseline.
  - **z decides whether and when; relative diameter gives how much.** z is used only for onset and recovery (features 1, 4, 5). Sizes (3, 7) are relative diameter.
  - **A vessel "responds" if it has an onset.** The timing features (1, 2, 4, 5) are given only for responding vessels. Peak and undershoot (3, 6, 7) are given for every vessel, controls included, so they can be compared.
  - **Everything is counted in stacks, not seconds,** so the same rules apply to Stella's and Yingshan's slower sampling. Their times will just be coarser.
  - **Reference times:** the CO2 rise start and CO2 off (point 1). For Qinwen's sessions they come from the CO2 sensor, and controls get the CO2 sessions' typical times. For Stella's and Yingshan's sessions we will use their manual CO2 annotations.
- **(3) Three of Mike's proposals are changed, and the undershoot is new.**
  - **Onset needs 2 stacks in a row:** a single stack fires in 22% of light-KX and 55% of deep-KX control capillaries, which had no CO2; two in a row in 4% and 14%.
  - **The peak is a 3-stack average, in relative diameter:** the maximum is pushed up by noise (+12.0% in the noisiest third of controls), and averaging halves that (+6.6%). z would make the same dilation look larger for the imagers with quieter baselines.
  - **Recovery needs 2 stacks in a row:** with one stack, 31 capillaries "recover" before CO2 off; with two, 6.
  - **The undershoot is only meaningful against controls:** per vessel, it is about as deep in controls as in CO2 capillaries.

![Example vessels](../figures/feature_definitions_example.png)

*Figure 1. The features on one CO2 capillary (left) and one control capillary (right), light KX. The control has no onset, so it has no timing features, but it still has a peak (+2%) and an undershoot (−4%). Feature 2 is measured from the dotted line to the peak; feature 5 from the end of the grey band to "recovered"; feature 6 from the end of the grey band to the undershoot.*

## Results

### Onset: 2 stacks in a row

A single stack at 2 SD often fires by chance. With 13 baseline stacks, one noisy stack is enough. Control vessels had no CO2, so any onset found in them is a false alarm:

| Group | Capillaries | Onset found, 1 stack (Mike) | Onset found, 2 in a row (ours) |
|---|---|---|---|
| Light KX, CO2 | 110 | 95% | 86% |
| Light KX, control | 112 | **22%** | 4% |
| Deep KX, CO2 | 152 | 85% | 61% |
| Deep KX, control | 56 | **55%** | 14% |

Two in a row cuts the false alarms to about a quarter or less, and still finds 86% of light-KX CO2 capillaries. It means two measurements one stack apart (~22 s for Qinwen) are both above 2 SD.

### Peak size: 3-stack average, in relative diameter

**The maximum of a noisy trace is pushed up by the noise.** Control capillaries don't respond, so their "peak" is pure noise, and it grows with how noisy the capillary is:

| Control capillaries | Baseline noise (SD) | "Peak", maximum (Mike) | "Peak", 3-stack average (ours) |
|---|---|---|---|
| Quietest third | 1.8% | +1.9% | +0.7% |
| Middle third | 3.0% | +5.5% | +2.6% |
| Noisiest third | 5.5% | +12.0% | +6.6% |

Averaging 3 stacks halves this bias. This matters for comparing imagers: a noisier setup, or one with more stacks during CO2, would otherwise show larger peaks without larger responses.

*Why 3 stacks.* We picked this number on judgement, without testing other window sizes. It's the smallest window centred on a stack (a 2-stack average falls between two stacks and shifts the peak time by half a stack). It's short compared with the response: about 66 s for Qinwen and about 90 s for Stella and Yingshan, while a dilation lasts minutes. It cuts random noise to about 58% (1/√3). And it counts stacks, not seconds, so it works the same way for the other imagers.

**Relative diameter, not z, for size** (Mike asked us to compare the two). z divides each vessel's response by its own baseline noise, and that noise differs between imagers:

| Imager | Capillaries | Baseline stacks | Baseline noise, median |
|---|---|---|---|
| Qinwen | 430 | 13 | 3.1% |
| Stella | 111 | ~10 | 2.5% |
| Yingshan | 110 | ~10 | 2.6% |

The same +10% dilation is z ≈ 3.2 for Qinwen's typical capillary but z ≈ 4 for Stella's and Yingshan's. Relative diameter is also the physical size, which is what the trends against baseline diameter, depth and the other factors need.

### Recovery: 2 stacks in a row

With a single stack, one low reading during CO2 counts as "recovered". Of the 170 responding capillaries still above 2 SD over the last 90 s of CO2, 31 "recover" before CO2 off with one stack, and 6 with two in a row. The effect is largest in two mice:

| Mouse | Recovery after CO2 off, 1 stack (Mike) | 2 in a row (ours) |
|---|---|---|
| 20260901M4 | −63 s | +41 s |
| 20260921M8 | −49 s | +28 s |

The other eight CO2 mice change by 0–46 s. Medians over responding capillaries; all ten are in the [numbers file](../results/feature_definitions.txt).

### Undershoot: only meaningful against controls

Mike didn't define a per-vessel undershoot. He proposed comparing with controls at matched times. Our per-vessel version (lowest 3-stack average in the 10 min after CO2 off) gives about the same values in controls as in CO2 capillaries:

| Group | Undershoot, median | Range of mouse medians | Crosses −2 SD for 2 stacks |
|---|---|---|---|
| Light KX, CO2 | −6.1% | −7.6 to −3.6% | 45% |
| Light KX, control | −5.0% | −8.7 to −3.3% | 45% |
| Deep KX, CO2 | −5.0% | −6.0 to −0.6% | 38% |
| Deep KX, control | −4.0% | −4.7 to −3.4% | 9% |

So in Qinwen's data, the undershoot features mostly measure slow drift and noise, not a CO2 effect. A threshold rule doesn't solve this (45% of light-KX controls cross −2 SD). We keep the features because they are among the seven to be correlated. Any analysis of them compares CO2 capillaries with controls at the same times, which was his own proposal. Why drift is handled with controls rather than by subtracting a trend: [appendix](#drift-and-why-we-dont-detrend).

## Caveats

- **The checks use Qinwen's data only.** It is the only set with a CO2 sensor and controls on the same clock.
- **Stella's and Yingshan's reference times are still to settle:** whether their CO2 label marks the gas switch or when CO2 reached the mouse, and when CO2 went off. This belongs to the [imager comparison](imager_comparison.md); Yingshan has answered for Yingshan's sessions ([data overview](data_overview.md#what-timing-information-exists)).
- **Fewer baseline stacks for the other imagers.** With ~10 baseline stacks instead of 13, their baseline SD is a little less certain, so the 2-SD rules may fire a little more often. Their "Baseline only" sessions can check this in the imager comparison.
- **The 3-stack window is a judgement call,** not tested against other sizes ([Peak size](#peak-size-3-stack-average-in-relative-diameter)).

## Questions

The CO2 times are our choices. To confirm with Mike:

1. **Onset reference:** should dilation onset be measured from the rise start (CO2 starts to arrive), or from when CO2 reaches its target level?
2. **0831M2** got CO2 in two steps (~7%, then 10–13%). Keep it in the onset comparisons, or flag it?
3. **The 9% floor:** is 9% an acceptable floor for "10% CO2"? Four sessions plateau at 9.5–9.9%. Redose 0930M6 sits at 13.4%: same question at the top.
4. **Gas off at recovery start:** the gas goes off around when recovery imaging starts, not when the CO2 run ends, so the first recovery stack is usually still under CO2. Is that the intended protocol?

## Appendix

### The four CO2 times

The valve times aren't recorded, so all four times are read off the CO2 sensor in the gas line (what it shows: [data overview](data_overview.md#the-co2-sensor)). They are our choices (the first three decided 2026-12-11, the fourth 2026-12-12), and things the sensor directly shows, not modelled times. Per-session times are in [`co2_timing.csv`](../results/co2_timing.csv), where `co2_clear_s` is the mostly-cleared time and `washout_s` = clear − off.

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

So drift is handled with controls, not by detrending. CO2 capillaries are compared with control capillaries at the same time points, and the mixed model gives each mouse its own offset.

### Data

Qinwen's 17 sessions with diameter data (10 CO2, 7 controls), 430 capillaries ≤ 6 µm at baseline. 0903M9 is excluded (woke up). The baseline-noise row for Stella and Yingshan uses their air stacks before the first CO2 label; nothing else from their data is used here. 0921M6's gas rose before its CO2 run was imaged, so its onsets and times dilated are left out of the per-mouse numbers. More on the data: [data overview](data_overview.md).

### Dropped from the first-pass rules

- **The model fit** (onset at 10% of a fitted curve, after the Nature Comms 2024 paper Mike cited). It isn't one of the seven features, and the 2-in-a-row rule has a similar false-alarm rate (4–14% vs. 4–9% in controls) with much less machinery. The [capillary response report](capillary_diam_response.md) still quotes fitted onsets; later reports do not.
- **The comparison figures** (example fits, peak vs. noise). Their conclusions are summarized above.
- **The matched-time constriction comparison.** It is an analysis rather than a definition, and is still in the [capillary response report](capillary_diam_response.md). It will come back in the main analysis, with the undershoot features.

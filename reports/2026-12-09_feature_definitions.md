# Response features: trying Mike's definitions on our data

*2026-12-09. Code: [`features.py`](../features.py), run after [`capillary_co2.py`](../capillary_co2.py). All numbers: [`results/features_summary.txt`](../results/features_summary.txt); per vessel: [`results/vessel_features.csv`](../results/vessel_features.csv). Preliminary, for discussion with Mike. Same data as the [overview](2026-12-09_capillary_diam_response.md): 10 sessions and 282 capillaries (0903M9 and vessels over 8 µm left out).*

> **Update 2026-12-10:** the capillary cut-off is now 6 µm (Mike), not 8 µm. `results/` and `figures/` now use it, so their counts differ slightly from the numbers below; the conclusions hold. See the [2026-12-10 report](2026-12-10_other_imagers_and_updates.md#capillary-cut-off-6-µm).

> **Update 2026-12-11:** the CO2 times are no longer the halfway crossings. Dilation onsets are now timed from the CO2 rise start (the sensor leaves room air, ~18 s before the old halfway time), so they come out 11–16 s longer than below (median over responding vessels: first stack above 2 SD 37 → 53 s, fitted onset 22 → 33 s). CO2 on/off is now the first / last sensor reading ≥ 9% (the ~10% period), so peak and recovery times shift by about 10 s. Detection rates and conclusions hold. The heatmaps and traces now show the sensor above each mouse, with the rise start dotted and the ~10% period solid/dashed; the dotted 10% line is gone. Definitions: [`experiment_background.md`](../experiment_background.md#the-gas-what-10-co2-means); per-session times: [`co2_timing.csv`](../results/co2_timing.csv).

> **Update 2026-12-11 (later):** all 9 deep-KX sessions now have diameters. 0920M4 now counts as light KX (its metadata label), so light KX has 5 CO2 mice, and deep KX has 5 CO2 and 3 control mice. `results/` and `figures/` include them, so their numbers differ from those below. Results and the assumptions behind them: [updated-data report](2026-12-11_capillary_diam_response_updated_data.md).

## Summary

- **Threshold onset at z ≥ 2 picks up too much noise as written.** A single stack above 2 SD "finds" an onset in 20% of light-KX control vessels and 55% of the deep-KX control's vessels. Requiring **2 stacks in a row** (two measurements ~22 s apart, not continuous dilation; see [below](#how-often-each-definition-finds-a-response)) cuts this to 3% (light) and 18% (deep) while still catching 87% of light-KX CO2 vessels.
- **A model fit, as in the paper, works on our data and gives earlier onsets.** The fitted onset (10% of the fitted peak) is a median of **21 s** after CO2 on, versus 37 s for the first stack above 2 SD. The fit only "finds" a response in 5–7% of control vessels. But our sampling is one point every ~22 s, so any onset is uncertain by about ±10 s.
- **Relative diameter is better for response size, z-score for detection.** A vessel's z-score peak mostly reflects how quiet its baseline was (Spearman r = −0.54 with baseline noise). That also makes larger vessels look more responsive in z-score than in relative terms.
- **No constriction after CO2 compared with controls at matched times.** From 2 to 10 min after CO2 off, light-KX CO2 vessels are within about ±1.5% of the controls (95% CIs about ±3–5%). Single vessels do dip, but the average does not.
- **Peak and recovery need a decision about vessels that fade during CO2.** 70% of responding vessels peak before CO2 goes off. In 0901M4, more than half return to baseline while CO2 is still on.

![Group traces](../figures/features_group_traces.png)

*Figure 1. Mean response over mice (each mouse = the median of its capillaries), aligned to the CO2 sensor's on time. Left: relative diameter. Right: the same data as z-scores. Grey: CO2 on (median duration). Light KX: 4 CO2 and 4 control mice; deep KX: 1 each.*

## How each feature was computed

All times are from the CO2 sensor's on/off times (Qinwen: within 2–3 s of the imaging clock). The baseline is each vessel's 13 stacks (~5 min) before CO2. Each vessel is timed at its own depth band inside the ~20 s stack, which recovers up to ±8 s compared with using the stack's midpoint. Controls have no CO2, so they get the run times plus the CO2 sessions' typical delays; running the same definitions on them gives the false-positive rate.

| Feature | Definition used | Mike's proposal |
|---|---|---|
| Onset (threshold) | First stack after CO2 on with z ≥ 2; variant: first of 2 stacks in a row | z ≥ 2 |
| Onset (fit) | Time to 10% of the fitted peak; fit accepted only if its peak is ≥ 2 SD | Model fit, as in the paper |
| Peak | Maximum from CO2 on to 2 min after CO2 off, as relative diameter and as z | Maximum of the trace |
| Recovery | First stack after the peak back below 2 SD, timed from CO2 off | Back within 2 SD of baseline |
| Time dilated | Recovery − onset | Time above baseline, in z |
| Constriction | CO2 vs. control vessels in 2-min bins after CO2 off; mixed model with a random intercept per mouse | Compare with controls at matched time points |

The model fit: diameter stays at baseline until a delay after CO2 on, rises exponentially toward a plateau, then decays exponentially from the same delay after CO2 off. Four numbers per vessel: size, delay, rise time, decay time. The paper first derived its model from the average response; ours is the simplest shape that matches the average traces (Figure 1). It does not model a dip below baseline.

![Example fits](../figures/features_example_fits.png)

*Figure 2. Six CO2 vessels, from the smallest fitted response (top left, a vessel that narrows) to the largest (bottom right). Dotted line: first stack with z ≥ 2. Solid line: fitted onset.*

## Results

### How often each definition finds a response

| Group | Vessels | z ≥ 2, one stack | z ≥ 2, two in a row | Fit accepted |
|---|---|---|---|---|
| Light KX, CO2 | 120 | 95% | 87% | 83% |
| Light KX, control | 117 | **20%** | 3% | 7% |
| Deep KX, CO2 (1 mouse) | 23 | 96% | 78% | 83% |
| Deep KX, control (1 mouse) | 22 | **55%** | 18% | 5% |

The deep control (0920M2) drifts upward during the run (Figure 1), which is why the threshold rules fire. With 13 baseline stacks, the SD itself is uncertain by about ±20%, and slow drift is not part of it.

**What "2 stacks in a row" means.** Each vessel is measured once per z-stack, and stacks start about every 22 s. A vessel's depth band takes only about 4 s of each ~20 s stack, so each measurement is close to a snapshot. Two stacks in a row therefore means the vessel was above 2 SD at two moments about 22 s apart. It does not mean it stayed dilated for 44 s: we can't see what happens between the measurements. Random noise crosses 2 SD once in 13 stacks fairly often (about 26% of the time for Gaussian noise; 20% of light-KX controls), but rarely twice in a row. The CO2 vessels that cross only on single, separate stacks (10 of 120 light, 4 of 23 deep) cross 2–3 times and have small fitted responses (about +7%). They look like weak responses near the threshold, not brief spikes. Real responders are above 2 SD for a median of 11 of the 13 CO2 stacks. At this sampling, a real dilation shorter than about 20 s could not be told apart from noise.

### Features per mouse

Medians over vessels that respond (2 stacks in a row at z ≥ 2):

| Mouse | KX | Responding | Onset, z ≥ 2 | Onset, 2 in a row | Onset, fit | Peak | Peak (z) | Peak vs. CO2 off | Recovery after CO2 off | Time dilated |
|---|---|---|---|---|---|---|---|---|---|---|
| 20260920M1 | deep | 18 of 23 | 53 s | 75 s | 23 s | +13% | 5.7 | −3 s | 37 s | 4.8 min |
| 20260831M2 | light | 40 of 51 | 44 s | 50 s | 28 s | +17% | 6.5 | −63 s | 56 s | 5.3 min |
| 20260901M4 | light | 14 of 17 | 13 s | 59 s | 1 s | +16% | 5.0 | −203 s | −75 s | 4.1 min |
| 20260902M6 | light | 25 of 25 | 37 s | 37 s | 21 s | +26% | 9.8 | −6 s | 60 s | 5.7 min |
| 20260908M1 | light | 25 of 27 | 28 s | 36 s | −2 s | +23% | 5.3 | −71 s | 25 s | 4.8 min |

- **Peak** as the maximum of a noisy trace is biased upward by noise. The per-vessel peaks here (+13 to +26%) are larger than the peaks of the averaged trace in the overview (+10 to +23%). The fitted peak avoids this and could be the better size measure.
- **Recovery** is about 25–60 s after CO2 off in four mice. In 0901M4 most vessels peak early and fade while CO2 is still on, so "recovery" lands before CO2 off. The washout itself takes ~40 s, so recovery is roughly as fast as the CO2 clears.
- **Time dilated** is about 4–6 min, which is the 5-min exposure plus the recovery minus the onset. With 5 min of CO2 it mostly measures the exposure. It will mean more if responses fade within the exposure (as in 0901M4).

### Relative diameter vs. z-score

![Normalization](../figures/features_normalization.png)

*Figure 3. Peak per capillary in the CO2 sessions (n = 143) against baseline diameter and baseline noise.*

- z = (relative diameter − 1) ÷ the vessel's baseline noise. For a given vessel the two scales carry the same information. They differ only when comparing vessels: z divides each vessel's response by its own baseline noise.
- Baseline noise ranges 1–12% of diameter between vessels, so the z-score of the same +20% dilation ranges from 2 to 20. The z-score peak correlates with baseline noise (r = −0.54) much more than the relative peak does (r = +0.20).
- Larger capillaries are a little quieter (r = −0.20). So in z-score their responses look larger: r = 0.31 with baseline diameter, versus 0.18 for the relative peak. For the trend against baseline diameter, relative diameter is the safer measure.
- z-scores are the right tool for deciding *whether* and *when* a vessel responds, as the paper uses them.

### Constriction at matched time points

![Constriction](../figures/features_constriction.png)

*Figure 4. Light KX, CO2 minus control vessels in 2-min bins after CO2 off (bars: 95% CI; mixed model, random intercept per mouse).*

- In the first 2 min CO2 vessels are still dilated (+7.5%).
- From 2 to 10 min the difference is −0.6% to +1.4%, with no bin different from controls. CO2 vessels are back at baseline (mouse medians 0.995–1.005), while controls drift 1–2% below it.
- With 4 mice per group the CIs are about ±3–5%, so a small average constriction (≤ 3%) can't be ruled out. Individual vessels with clear dips exist (Figure 2, 0831M2 v22), and the share of vessels with a sustained dip is 18% in CO2 vs. 14% in control mice.
- Deep KX has one mouse per group, too few to test.

## Suggestions to discuss

1. **Onset:** require 2 consecutive stacks above 2 SD, or use the fitted onset. The fit uses all the data and is less sensitive to a single noisy stack. With 22-s sampling, report onsets to the nearest ~10–20 s.
2. **Peak:** report the fitted peak, or the maximum of a 3-stack running mean, as well as the raw maximum.
3. **Size and trends:** use relative diameter. Use z-scores for detection and timing.
4. **Recovery and time dilated:** decide how to treat vessels that fade during CO2. One option is two features: peak time, and whether the response is sustained until CO2 off.
5. **Constriction:** at matched times, no group-level constriction in light KX. The next step is vessel-level: is a dip more common, or deeper, in CO2 vessels than in controls? That needs the deep-KX data and more mice.

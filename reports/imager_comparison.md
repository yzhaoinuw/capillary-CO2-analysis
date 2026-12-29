# Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan

*Last revised 2026-12-29. Code: [`imagers.py`](../imagers.py), [`measurements.py`](../measurements.py) (the measurement checks), [`tiff_timing.py`](../tiff_timing.py) (Stella's stack times). Numbers: [`results/imagers_summary.txt`](../results/imagers_summary.txt) and [`measurements.txt`](../results/measurements.txt), per animal [`imagers_animals.csv`](../results/imagers_animals.csv), per session [`imagers_sessions.csv`](../results/imagers_sessions.csv). Features as defined in the [supplement](feature_definitions.md). The data organization follows Mike's slides; Yingshan's and Stella's sessions follow their own corrections (2026-12-18 and 2026-12-22). Preliminary for Stella's times: 7 of Stella's 12 sessions wait for their microscope files ([data overview, question 12](data_overview.md#questions)).*

This report answers, for Dura On mice sorted by anesthesia:

1. Do Qinwen, Stella and Yingshan get the same CO2 response? The peak dilation needs no stack times, so every session counts there; the time features include the 5 of Stella's 12 sessions whose times are known.
2. Could a difference come from the measurements themselves: capillaries of different widths, or problems in the raw lines behind each diameter? (Qinwen's and Mike's question, 2026-12-22.)
3. What else could explain a difference: sampling rate, depth, the animals, the microscope, or when CO2 reached the mouse?
4. Do the other imagers' recordings return to baseline after CO2, as Qinwen's do?
5. Can the imagers be pooled, and what limits the correlations that come next?
6. Do Qinwen and Yingshan get the same response under deep KX? Stella has no deep-KX sessions.

## Summary

- **(1) Capillaries dilate under CO2 for all three imagers.** In light KX, the median animal's capillary peaks at **+16% (Qinwen, 4 animals), +11% (Stella, 6), +8% (Yingshan, 6)**. In the 6 animals with no CO2, the median peak is +3% or less.
- **(1) Qinwen's capillaries dilate more than both others'.** They peak 6.6 points above Stella's (p = 0.002) and 10.4 above Yingshan's (p < 0.001), with capillaries nested in animals. With the animal as the unit, the gap to Yingshan holds (p = 0.010; the two sets of animals don't overlap) and the gap to Stella doesn't (p = 0.11). That split falls on the microscope line: Stella and Yingshan share a scope, Qinwen uses another.
- **(1) Onset and time of peak agree across the imagers.** In light KX, capillaries start widening 27 s (Qinwen), 26 s (Stella) and 20 s (Yingshan) after the CO2 rise start, and peak at 258, 233 and 263 s (p = 0.41 or higher for every pair, animals as the unit). Stella's come from 5 sessions, one per animal. Recovery is longer in Qinwen's than in Yingshan's (93 s against 50 s, p = 0.19); only two of Stella's timed sessions can give one, too few to compare.
- **(2) The measurements are not the explanation.** All three measured capillaries of the same widths, and their raw lines are equally clean ([Measurements](#the-capillaries-each-imager-measured-and-how-clean-the-lines-are)):
  - **Capillary width.** Median resting diameter (a vessel's average over the baseline stacks, before any CO2) 4.2 µm (Qinwen), 3.6 (Stella), 4.1 (Yingshan) in light KX; over the animals the three don't differ (p = 0.14). Adding baseline diameter to the model leaves the gaps at 6.3 and 10.3 points, and within each diameter band Qinwen is still above both.
  - **Raw lines.** No imager has a problem with stray or missing lines. Recomputing every peak from the **median** line instead of the mean, which no single bad line can move, leaves the gaps at 6.3 and 10.0 points.
  - **One difference is real but small:** Stella's lines agree with each other better than the other two's (6.0% spread against 8.3% and 8.4%, p = 0.01 and 0.03 over animals), and Yingshan draws twice as many lines (24 against 10–11). Adding either to the model changes the gaps by at most 0.8 points.
- **(3) Two further explanations are ruled out; two are not.** Sampling rate is ruled out: Qinwen's capillaries scored at half his rate still peak at +15%. So is depth: adding it to the model changes nothing. The two that remain go with the imager: the animals (Qinwen's are wild-type females, 74–82 days old; Yingshan's are wild-type, 115–164 days, 2 of 6 male; Stella's are Prox1 and THY1 females) and the microscope. A late gas arrival in Stella's sessions is unlikely: Stella used the same gas set-up as Yingshan.
- **(4) Six sessions, five of Stella's and one of Yingshan's, end 8–17% above baseline although the gas was off and the mouse isn't known to have woken.** None of Qinwen's do (−3% to +4%). All six are used for the peak only.
- **(5) So: keep the imagers separate for now.** Mainly because Qinwen's animals respond more than Yingshan's even when each animal counts once, and because 7 of Stella's 12 sessions still have no stack times. The reasons, in order, are under [Pooling](#pooling).
- **(6) Under deep KX, Qinwen and Yingshan are not clearly apart, but 6 against 3 animals can't show much.** The median animal peaks at +11% (Qinwen) and +9% (Yingshan). With the animal as the unit, p = 0.17 for the peak; with 6 and 3 animals, p can't go below 0.024.

![Peak per animal](../figures/imagers_peak_per_animal.png)

*Figure 1. Mike's slide 6, with our definition of the peak. Each dot is an animal (Dura On): the median over its capillaries of the highest 3-stack average, relative to its own baseline. Dot size: number of capillaries. Bar: the median over animals of each imager.*

## Results

How the sessions were sorted into groups, the imagers' corrections and the sessions left out are in the [data overview](data_overview.md#stellas-and-yingshans-sessions). In short: Dura On only, capillaries ≤ 6 µm at baseline, and recordings in which the mouse woke up left out (33 of Yingshan's 74 light-KX capillaries; [appendix A](#appendix-a-with-the-waking-recordings-kept) keeps them). An animal imaged in several sessions of the same group is one dot, with its capillaries pooled. Animals are not matched across imagers, except mouse 131, which both Stella (light KX) and Yingshan (deep KX, redosed) imaged.

### Light KX, the only group all three imagers have

| Imager | Animals | Capillaries | Peak, median animal | Range over animals | With an onset | Under the 2-SD rule | Baseline noise |
|---|---|---|---|---|---|---|---|
| Qinwen | 4 | 110 | **+15.7%** | +13 to +22% | 98% | 89% | 3.3% |
| Stella | 6 | 111 | **+11.4%** | +7 to +14% | 100% | 93% | 2.6% |
| Yingshan | 6 | 41 | **+7.8%** | +4 to +11% | 100% | 62% | 2.6% |

> **The share of capillaries "responding" is not a usable number under the onset rule in use.** Mike's rule (first 3-stack average above the highest one in the vessel's own baseline) catches dilation early, which is its purpose, but it also fires in 30% of light-KX and 61% of deep-KX **control** capillaries, which breathed no CO2. Nearly every capillary therefore counts as responding, in every group and for every imager. Onset *times* are unaffected. The "2-SD rule" column is that stricter previous rule (2 stacks in a row at ≥ 2 SD), and it does separate the imagers. Whether to keep Mike's rule is [his to decide](feature_definitions.md#questions).

All three pairs, with capillaries nested in animals (mixed model, animal intercept):

| Measure | Pair | Difference | 95% CI | p |
|---|---|---|---|---|
| Peak | Stella − Qinwen | −6.6 points | −10.8 to −2.4 | **0.002** |
| Peak | Yingshan − Qinwen | −10.4 points | −14.9 to −5.9 | **< 0.001** |
| Peak | Yingshan − Stella | −3.8 points | −8.0 to +0.4 | 0.07 |
| Responding, 2-SD rule | Stella − Qinwen | 0 points | −22 to +22 | 0.98 |
| Responding, 2-SD rule | Yingshan − Qinwen | −26 points | −49 to −2 | **0.031** |
| Responding, 2-SD rule | Yingshan − Stella | −25 points | −47 to −4 | **0.023** |

**The two measures are different questions.** The peak is how far a capillary widened, in relative diameter: a size, for every capillary. The share responding is how many capillaries dilated clearly at all. A group can have a high peak with few responders (a few strong vessels) or the reverse.

For the **peak** it is Qinwen against the other two, who are not clearly apart. That is the pattern the microscope would produce, since Stella and Yingshan share one. For the **share responding under the 2-SD rule** the split is a different one: Yingshan (63% of capillaries) is below both Stella (91%) and Qinwen (86%), who don't differ from each other. That doesn't follow the microscope.

Because the responding rule uses z, a quieter baseline makes a vessel easier to call a responder, so noise could shift the share. But it is not the explanation: Stella's and Yingshan's baselines are equally quiet, and adding baseline noise to the model leaves the Stella–Yingshan gap at 25 points (p = 0.013), and adding peak size as well leaves 19 points (p = 0.025). What it mostly reflects is that four of Yingshan's six animals responded in 17–64% of their capillaries, while five of Stella's six are at 86–100% (236 is at 56%).

**With the animal as the unit, only Qinwen against Yingshan on the peak stands.** That is the honest unit: 4, 6 and 6 animals.

| Comparison | Peak | Share responding |
|---|---|---|
| All three (Kruskal-Wallis) | **0.015** | 0.20 |
| Qinwen vs. Stella | 0.11 | 0.91 |
| Qinwen vs. Yingshan | **0.010** | 0.13 |
| Stella vs. Yingshan | 0.09 | 0.17 |

Qinwen's and Yingshan's animals don't overlap at all: Qinwen's range from +13% to +22%, Yingshan's from +4% to +11%. Stella's (+7% to +14%) overlap both. Six pairs were compared, and corrected for that, Qinwen vs. Yingshan would be p = 0.06 (Holm correction<sup>[1](#1-holm-correction)</sup>). The mixed model's smaller p-values come from the 262 capillaries, which are not independent replicates of an imager.

### The capillaries each imager measured, and how clean the lines are

Two things could make the same dilation come out different sizes: the imagers choosing capillaries of different widths, or the raw line measurements behind a diameter being less reliable for one of them. Neither explains the gap. The distributions are in the [data overview](data_overview.md#the-capillaries-each-imager-measured); here they are set against the response.

![Measurements per imager](../figures/measurements_light_kx.png)

*Figure 3. Light KX, one row per imager. Left: resting diameter of every vessel (coloured = the capillaries analysed, grey = vessels over 6 µm, left out). Middle: the single line measurements behind the analysed capillaries' diameters, over the baseline stacks, each capillary weighted equally. Anything wider than 8 µm is counted in the last bar. Right: one dot per capillary, how much its lines disagree within a stack (SD as % of their mean). Vertical lines: medians over the analysed capillaries.*

**The capillaries are the same width.** In light KX:

| | Qinwen | Stella | Yingshan | Over the animals |
|---|---|---|---|---|
| Capillaries | 110 | 111 | 41 | |
| Resting diameter, median | 4.2 µm | 3.6 µm | 4.1 µm | p = 0.14 |
| Quartiles | 3.6–4.7 | 3.3–4.4 | 3.4–4.5 | |

Stella's are the narrowest, by 0.6 µm at the median against Qinwen's, and that gap doesn't hold up over the 4 and 6 animals (p = 0.07). Yingshan's and Qinwen's are the same (p = 0.61), and those two are the pair with the largest difference in the peak, so diameter cannot be driving it.

**Nor would it matter much if they did differ.** Within Qinwen's and Stella's data, a capillary's peak hardly depends on its resting diameter (Spearman r = −0.01 and −0.06; [correlations](correlations.md#baseline-diameter-and-depth)), so a 0.6 µm shift moves the group's peak by a fraction of a point. The model says the same, and the comparison at matched widths says it directly:

| | Stella − Qinwen | Yingshan − Qinwen | Yingshan − Stella |
|---|---|---|---|
| Peak as reported | −6.6 (p = 0.002) | −10.4 (p < 0.001) | −3.8 (p = 0.07) |
| With baseline diameter in the model | −6.3 (p = 0.003) | −10.3 (p < 0.001) | −4.0 (p = 0.06) |
| With the line spread in the model | −5.8 (p = 0.008) | −10.2 (p < 0.001) | −4.4 (p = 0.04) |
| With the number of lines in the model | −6.6 (p = 0.002) | −10.3 (p < 0.001) | −3.6 (p = 0.15) |
| Peak taken from the median line | −6.3 (p = 0.002) | −10.0 (p < 0.001) | −3.7 (p = 0.07) |

*Points of peak dilation, capillaries nested in animals. Every row leaves both gaps to Qinwen where they were.*

| Median peak at matched widths | Qinwen | Stella | Yingshan |
|---|---|---|---|
| 2.2–3.5 µm | +15.8% (20) | +9.7% (44) | +5.9% (12) |
| 3.5–4.5 µm | +14.3% (52) | +10.1% (43) | +7.8% (18) |
| 4.5–6.0 µm | +17.8% (38) | +10.9% (24) | +8.3% (11) |

*Capillaries in brackets. Qinwen is 5–8 points above both others in every band.*

**The raw lines are clean for all three.** Per capillary, over its baseline stacks:

| Light KX | Qinwen | Stella | Yingshan |
|---|---|---|---|
| Lines per capillary, median | 11 | 11 | 22 |
| Spread of the lines within a stack, median | 8.3% | 6.0% | 8.4% |
| Lines more than 50% from their stack's median | 0.22% | 0.08% | 0.26% |
| Missing line measurements | 0.02% | 0.51% | 0.29% |
| Stack-to-stack noise of the mean (baseline SD) | 3.2% | 2.5% | 2.4% |

- **Stray and missing lines are too rare to matter anywhere.** Across all 627 capillaries, 6 have a stray line in more than half their stacks; in light KX, one of Stella's and one of Yingshan's. The worst case overall is Qinwen's 0921M7 v3, one of the ROIs under question ([data overview, question 1](data_overview.md#questions)).
- **Taking the median line instead of the mean changes almost nothing.** Per animal the median peak moves by at most 2 points (Yingshan's F4, +7.6% → +5.5%), and both gaps to Qinwen stay (table above). So no small group of bad lines is inflating anyone's response.
- **Stella's lines do agree with each other better** (6.0% against 8.3% and 8.4%, p = 0.01 and 0.03 over animals) and **Yingshan draws about twice as many** (p = 0.014 and 0.005). Both make an individual diameter slightly more precise, which is why Stella's and Yingshan's stack-to-stack noise is lower than Qinwen's. Neither changes how much a capillary actually widens, and adding either to the model shifts the gaps by at most 0.8 points.

### The time features, where the stacks can be timed

Every one of Qinwen's and Yingshan's sessions can be timed (~22 s and 25–30 s per stack), and 5 of Stella's 12: the 100–200 µm sessions of 10–12 June, one per animal, 46 of Stella's 111 capillaries (28–51 s per stack, [read from the microscope's files](data_overview.md#what-timing-information-exists)). Medians over animals, in seconds:

| Light KX | Qinwen (4 animals) | Stella (5) | Yingshan (6) | p, Qinwen–Yingshan | p, Qinwen–Stella | p, Stella–Yingshan |
|---|---|---|---|---|---|---|
| Onset, from the CO2 rise start | 27 | 26 | 20 | 0.92 | 0.73 | 0.41 |
| Time of the peak, from the rise start | 258 | 233 | 263 | 1.00 | 0.56 | 0.54 |
| Recovery, from the start of the recovery recording | 93 | 18 (2) | 50 (5) | 0.19 | – | – |
| Time dilated | 375 | 297 (2) | 330 (5) | 0.11 | – | – |
| Time of the undershoot, from the recovery start | 277 | 187 (2) | 215 (5) | 0.29 | – | – |

*In brackets: animals, where fewer than in the header. Mann-Whitney over animals; p can't go below 0.010 for Qinwen–Yingshan, 0.016 for Qinwen–Stella and 0.004 for Stella–Yingshan. No p with 2 animals.*

**All three agree on when capillaries start widening and when they peak.** Stella's five sessions, one by one:

| Session | Seconds per stack | Capillaries | Onset | Time of the peak | Recovery | Time dilated |
|---|---|---|---|---|---|---|
| 738, 12 Jun | 31.0 | 10 | 15 s | 263 s | left out | left out |
| 131, 10 Jun | 42.4 | 12 | 21 s | 233 s | 21 s | 339 s |
| 736, 12 Jun | 51.1 | 6 | 26 s | 255 s | left out | left out |
| 130, 10 Jun | 35.2 | 9 | 53 s | 229 s | left out | left out |
| 236, 11 Jun | 28.2 | 9 | 99 s | 211 s | 14 s | 254 s |

- **Read Stella's onsets to within half a stack** (14–26 s). Stella's files don't say which planes a capillary sits in, so each is timed at the middle of its stack.
- **736's onset is the least certain:** its stacks are the slowest, and its capillaries already widen slightly before the first CO2 stack ([traces](data_overview.md#each-mouse-over-time)).
- **Recovery is left out for 738, 736 and 130** because they widen again late ([Return to baseline](#return-to-baseline-after-co2)).

**Between Qinwen and Yingshan, recovery differs most.** Yingshan's recover sooner and spend less time dilated, by about 45 s, which is 1.5–2 of Yingshan's stacks; with 4 and 5 animals that is not established. Under deep KX the same features are no further apart (p = 0.17 to 0.79), on 6 and 3 animals. One caution: the onset rule fires in a third to two thirds of control capillaries, so onsets carry false alarms in both sets alike ([supplement](feature_definitions.md#onset-above-every-baseline-average)).

### Sampling rate and depth

Neither explains the gap.

**Sampling rate.** Stella and Yingshan image more slowly (Yingshan: one stack per 25–30 s; Stella: 28–51 s in the five sessions with known times; Qinwen: ~22 s), so they could miss the peak. Scoring Qinwen's light-KX capillaries at every other stack (~44 s apart, slower than all of Yingshan's sessions and four of Stella's five timed ones) lowers the median animal's peak from +15.7% to +15.2%. That is under a tenth of the peak gap.

**Depth.** Stella images in 100 µm bands down to 300 µm; Qinwen images 30–160 µm, Yingshan 26–200 µm, both with a median of 90 µm. Adding depth to the model leaves both imager differences unchanged, and depth itself has no effect (0.0 points per 100 µm, CI −1.5 to +1.5). Within Qinwen's and Stella's data the peak doesn't track depth (Spearman r = −0.01 and −0.06). Within Yingshan's it weakly does (r = −0.38: deeper capillaries peak less; p = 0.06 in the [correlations report](correlations.md#baseline-diameter-and-depth)). Since Yingshan's capillaries sit at the same median depth as Qinwen's, that can't explain the gap between them.

### The animals, the microscope and CO2 timing

The first two can't be ruled out, because each goes with the imager. The third is unlikely.

- **The animals.** Qinwen's light-KX mice are wild-type, 74–82 days old, all female. Stella's are Prox1 and THY1, all female, 133–195 days, plus 236 at 472 days by its file, an age still to be confirmed ([data overview, question 13](data_overview.md#questions)). Yingshan's are wild-type, 115–164 days, 2 of 6 male. Imager, strain, age and sex vary together, so none of them can be separated from the others in this data.
- **The microscope.** Different scope and settings. Yingshan's sessions differ from one another only in the number of averages per image, which sets the stack interval. Where known, their pixel size is finer than Qinwen's (0.26 against 0.35 µm for Yingshan and one session of Stella's; [data overview](data_overview.md#stellas-and-yingshans-sessions)), so lower resolution can't explain a smaller peak. Their baseline noise is as low as Qinwen's or lower, so the measurements aren't noisier.
- **When CO2 reached the mouse.** If a hand-written label came earlier than the gas, the baseline would include some already-dilating stacks and the peak would come out smaller. Qinwen has a sensor, which shows the gas leave room air within seconds of the CO2 run starting and take 23–43 s to reach 9%. In Yingshan's sessions the 10% mix was set up on a three-way connector during baseline and switched in right after the last baseline stack, so the first CO2 row is when the mouse starts breathing CO2. Stella used the same set-up, says the first CO2 row marks the switch, and read the CO2 level close to the nose. No reading was saved for either, so the delay can't be measured, but a long one is unlikely.

### Return to baseline after CO2

![Traces](../figures/imagers_traces.png)

*Figure 4. Mike's slide 5, in stacks rather than seconds. Each line is an animal (the median of its capillaries per stack), thick while the rows are labelled CO2.*

Over the last 10 stacks of each recording, Qinwen's CO2 sessions sit within −3% to +4% of baseline. Six of the others end 8% or more above it with at least 19 stacks of recovery (waking recordings included here, to show them):

| Session | Imager | CO2 stacks | Stacks after CO2 | Lowest after CO2 | Level at the end | Mouse woke up |
|---|---|---|---|---|---|---|
| Depth 200-300um #3 (736) | Stella | 6 | 38 | −5% | **+17%** | perhaps close to it |
| Shallow kx #4 (M7, 25 Apr) | Yingshan | 12 | 26 | +1% | **+14%** | yes, left out |
| Depth 0-100um #3 (736) | Stella | 11 | 19 | +3% | **+11%** | perhaps close to it |
| Depth 100-200um #1 (738) | Stella | 10 | 20 | −5% | **+10%** | perhaps close to it |
| Shallow kx #5 (M8, 25 Apr) | Yingshan | 12 | 27 | +6% | **+10%** | no |
| Shallow kx #9 (F3, 1 Jun) | Yingshan | 10 | 20 | −4% | **+8%** | yes, left out |

For Yingshan's three the usual explanations don't apply: Yingshan confirmed the gas was fully off, and each recording ran the full 10 min of recovery. In two of them the mouse woke up, and a waking mouse's vessels widen, as Qinwen's 0903M9 did. That may explain them; when they woke is not recorded. M8 didn't wake, and its +10% is unexplained. Yingshan reports seeing incomplete recovery under light KX in some experiments, without a known reason.

For Stella's three, Stella confirmed that the gas was turned off and the recording ran to the end of the session, and suggests the mice were close to waking up. The traces fit that better than leftover CO2: the capillaries first narrow to between −5% and +3%, and only then widen again, for the rest of the recording. Lingering gas would keep them wide from the start. Stella's files say the mouse did not wake in two of the three and "Unknown" in the third (736, 23 Jul). So we keep the three for the peak, which is read before the late widening, and leave them out of the undershoot and the recovery. Yingshan's M8 is different, as it never comes below +6%, but it is treated the same way.

**Two more of Stella's sessions end high, on short recordings:** 736 (12 Jun) and 130 (10 Jun), both at 100–200 µm, have only 11 stacks after CO2. They narrow to +2% and are back at +11 to +12% over the last 3 stacks. They too are used for the peak only. Leaving all five of Stella's rising sessions out altogether doesn't change the comparison: Stella − Qinwen becomes −7.7 points (p = 0.002), and p stays 0.11 with the animal as the unit.

**Leaving these sessions out makes the undershoot look more common than it is.** They were picked because they ended wide, so the sessions that remain are the ones that came back down. The undershoot numbers describe those sessions, not all of the capillaries imaged ([how much this shifts them](correlations.md#who-the-undershoot-is-measured-on)).

### Pooling

1. **Keep the imagers separate for now.** The reasons, most important first:
   1. **The imager has not been shown not to matter.** Qinwen's light-KX capillaries peak 7–10 points above Stella's and Yingshan's, against responses of 8–16%. With capillaries nested in animals both gaps are significant (p = 0.002 and < 0.001). With the animal as the unit, the gap to Yingshan holds (p = 0.01: no overlap between the animals). The gap to Stella does not (p = 0.11, 4 against 6 animals). Under the onset rule now in use, nearly every CO2 capillary counts as responding, in all three sets, so that measure no longer separates them ([supplement](feature_definitions.md#onset-above-every-baseline-average)).
   2. **Seven of Stella's 12 sessions can't be put on a clock yet.** Onset, time of the peak, time dilated, time to recover and time of the undershoot need the stack interval, which varies by session (28 to 51 s in the five known). It has to come from each session's microscope files. So far the time features rest on one depth band, 100–200 µm, and one session per animal.
   3. **Some recordings don't settle after CO2.** Five of Stella's sessions widen again late, and Yingshan's M8 stays high. That doesn't touch the peak, but it limits which sessions can be used for recovery and undershoot ([Return to baseline](#return-to-baseline-after-co2)).
   4. **The measurements themselves are not the reason** ([Measurements](#the-capillaries-each-imager-measured-and-how-clean-the-lines-are)), which rules out the easiest explanation but leaves the gap unexplained.
   5. **The mouse properties go with the imager.** Only Yingshan has male mice, only Stella has Prox1/THY1 mice (and only in light KX), and Qinwen's animals span just 74–99 days. In a pooled model, an effect of sex, strain or age is partly an imager effect. This doesn't rule out pooling, but it decides how to pool (next point).
2. **Once the rest of Stella's stack times are in, pool with the imager in the model** as a random effect, rather than assuming it has no effect. That uses all 16 light-KX animals while letting the data say how much the imager matters.
3. **Pool light KX first.** Deep KX is mostly Qinwen's (6 animals against Yingshan's 3), and the baselines nearly all his.

### What limits the correlations

The next step is to correlate the seven response features with seven properties of the vessel and the mouse. Three separate things limit that, and only the first is about pooling.

**1. Five of the seven features need times we have for only 5 of Stella's 12 sessions.** Only the peak size and the undershoot size need no clock. Qinwen's and Yingshan's sessions give all seven in seconds ([The time features](#the-time-features-where-the-stacks-can-be-timed)). Stella's five timed sessions are all at 100–200 µm, so a question like "do deeper capillaries start later?" can't be asked of Stella's data in seconds yet.

**2. Three of the seven covariates barely vary within an imager**, so they can only be tested by pooling:

| Covariate | Qinwen | Stella | Yingshan | Testable within one imager? |
|---|---|---|---|---|
| Baseline diameter | 2.5–5.9 µm | 2.2–5.9 µm | 2.6–5.9 µm | yes, all three |
| Depth | 30–161 µm | 3 band values | 6–200 µm | yes (Stella only coarsely) |
| Bodyweight | 20–28 g | 21–26 g | 20–35 g | yes, all three |
| Anesthesia | light + deep | **light only** | light + deep + redose | Qinwen and Yingshan only |
| Age | **74–99 d** | 133–472 d (236: to confirm) | 115–243 d | Stella and Yingshan only |
| Sex | **all female** | **all female** | 4 M / 5 F | **Yingshan only** |
| Artery / vein side | see below | see below | see below | **Yingshan only** |

Sex is the clearest case: every one of Qinwen's and Stella's animals is female, so the only male/female contrast in the whole dataset is inside Yingshan's 9 animals. Pooling is what makes that covariate testable, but pooled, sex is also partly a stand-in for the imager. Age has one open point: the age of 236 ([data overview, question 13](data_overview.md#questions)).

**3. The artery/vein annotation is almost absent outside Yingshan's data.** Of all the vessels in the files:

| Imager | Classified as arterial or venous | Unknown |
|---|---|---|
| Qinwen | 24 (4%) | 513 |
| Stella | 0 | 116 |
| Yingshan | 144 (98%) | 3 |

A branch order above 0 is recorded for 23 of Qinwen's and 21 of Yingshan's vessels, about 44 in total. This covariate is the lowest priority, which is just as well: as the data stand it can only be looked at in Yingshan's animals, and branch order itself in a few dozen vessels.

**What can be done right now, with no new information:** peak size and undershoot size against baseline diameter, depth and bodyweight, run separately for each imager ([correlations report](correlations.md)). All three covariates vary within every imager, so no pooling is needed. Whether the three imagers give the *same relationship* is also a sharper test of whether the imager matters than comparing group averages: if a 1 µm larger capillary responds the same way in all three datasets, that is real evidence they can be pooled.

### Deep KX

Under deep KX the two imagers look alike, but the comparison is weak: 6 against 3 animals, and only 19 of Yingshan's capillaries.

| Imager | Animals | Capillaries | Peak, median animal | Range over animals | Responding | Depth, median |
|---|---|---|---|---|---|---|
| Qinwen | 6 | 152 | **+10.6%** | +4 to +25% | 71% | 90 µm |
| Yingshan | 3 | 19 | **+8.8%** | +4 to +10% | 71% | 52 µm |

*Responding: the 2-SD rule, which still separates groups.*

| Measure | Capillaries nested in animals (Yingshan − Qinwen) | Animals as the unit (Mann-Whitney, 6/3) |
|---|---|---|
| Peak | −10.3 points, 95% CI −30.3 to +9.8, p = 0.32 | p = 0.17 |
| Responding, 2-SD rule | +5 points, 95% CI −32 to +42, p = 0.80 | p = 0.90 |

**The model's 10-point gap comes mostly from one mouse.** The model compares capillary means, and Qinwen's mean is pulled up by 0921M7, whose v4 and v2 peak at 2.9× and 1.9× their baseline diameter (3-stack average). Those two ROIs are under question ([data overview, question 1](data_overview.md#questions)). Without 0921M7 the gap is 4.2 points (CI −12.5 to +4.1, p = 0.32). Compared by medians, which such outliers don't move, the two imagers are 2 points apart.

**Small samples cap what this can show.** With 6 and 3 animals, a rank test reaches p = 0.024 only if every one of Yingshan's animals lies below every one of Qinwen's. Yingshan's 3 fall inside Qinwen's range. Yingshan's deep-KX capillaries also sit shallower (median 52 against 90 µm), though depth made no difference in light KX ([Sampling rate and depth](#sampling-rate-and-depth)).

## Caveats

- **Few animals:** 4, 6 and 6 in light KX; 6 and 3 in deep KX. The mixed model's p-values count capillaries, which are not independent replicates of an imager; the animal-level tests are the honest unit.
- **The imager goes with the animals and the microscope.** Strain, age, sex and microscope all differ between imagers, so none of them can be separated from the imager in this data ([The animals, the microscope and CO2 timing](#the-animals-the-microscope-and-co2-timing)).
- **Stella's time features rest on 5 of 12 sessions,** one per animal, all at 100–200 µm; recovery and time dilated on 2. The other seven have no known stack interval and are taken as 30 s ([assumption](#assumptions-made-to-run-the-analysis) 2), which sets only the length of the peak and undershoot windows; the comparison comes out the same at 45 s.
- **Waking recordings are left out on our call** ([assumption](#assumptions-made-to-run-the-analysis) 7). With them kept the conclusions hold, but the animal-level evidence weakens ([appendix A](#appendix-a-with-the-waking-recordings-kept)).

## Questions

1. **Is a gap of this size expected?** All of Qinwen's light-KX animals peak above all of Yingshan's (+13 to +22% against +4 to +11%), and it is not the capillaries chosen or the raw measurements. If the two set-ups are expected to agree within a few percent, something in the microscope, the animals or the protocol differs.

The questions about Stella's and Yingshan's data (Stella's missing stack intervals, the age of 236, artery/vein flags, depth) are [questions 12–15 of the data overview](data_overview.md#questions).

## Appendix

### Assumptions made to run the analysis

| # | Assumption | Why |
|---|---|---|
| 1 | Each row of Stella's and Yingshan's tables is one z-stack, like Qinwen's. | Mike's slide 9; confirmed by Yingshan for Yingshan's data. |
| 2 | Rows are 30 s apart in Yingshan's sessions (25 s on 25 Apr) and in Stella's seven without microscope files. | Yingshan's are Yingshan's own figures, and the microscope's files agree: 28.6–31.3 s, and 25.3–25.4 s on 25 Apr ([`tiff_timing.csv`](../results/tiff_timing.csv)), which moves an event 5 min after CO2 on by 15 s at most. For Stella's seven, 30 s only sets the length of the window after CO2 (about 2 min for the peak, 10 min for the undershoot); no time computed from them is reported. At 45 s, one of Stella's 111 peaks changes (by 3.3 points), Stella's median animal goes from +11.4% to +11.1%, the median undershoot stays at −4.0%, and every comparison between imagers keeps its conclusion (check 8 in the [numbers](../results/imagers_summary.txt)). |
| 3 | The CO2 label's first and last row are CO2 on and off. | The only marker in their files. Both confirmed it. Yingshan reports a negligible gas delay; Stella used the same gas set-up and read the CO2 level near the nose. |
| 4 | The metadata's `AnesthesiaClassification` decides the group, except where the imager corrected it. | Yingshan corrected five sessions (2026-12-18) and Stella seven, Dura status included (2026-12-22). In every other session kept, the label agrees with the file name. In Qinwen's data, the one session where the two disagreed (0920M4) followed the file, per Qinwen. |
| 9 | A single shifted row in 4 of Stella's vessel tables is rebuilt from its line measurements. | The recorded mean lies outside the row's own lines, and all four are the last row of their table. See [data overview](data_overview.md#data-problems). |
| 5 | Same imager + same name + same birth date = one animal; different imagers don't share animals, except 131. | Mouse names collide between imagers with different birth dates. Yingshan confirmed that the two M4s are different mice and that the F6 sessions are one mouse. Stella confirmed that Yingshan's 131 is Stella's 131. |
| 6 | Yingshan's one "Baseline only" session has CO2 at the same rows as Yingshan's other sessions (10–19). | It has no CO2 label; this gives it a matched window, as Qinwen's controls get. |
| 7 | Recordings in which the mouse woke up are left out. | Our call, to treat Yingshan's data as Qinwen's 0903M9 (left out on Qinwen's advice). Yingshan's animal list flags the recordings. When each mouse woke wasn't recorded; in two of them (M7 25 Apr, F3 1 Jun) the images stayed stable throughout, so those mice may only have started to wake near the end. All five stay out. See [appendix A](#appendix-a-with-the-waking-recordings-kept). |
| 8 | The six sessions that end 8–17% above baseline without a known waking (Stella's 736 three times, 738 and 130 on 10 Jun; Yingshan's M8) count for the peak and the share responding, not for the undershoot. | Our call. For three of them Stella suspects the mice were close to waking, not that they woke. In Stella's five the late widening comes after the window the peak is read from. See [Return to baseline](#return-to-baseline-after-co2). |

### Data problem that would change this report's numbers

In 4 of Yingshan's vessel tables the column headers are shifted against the data, so the `Mean` column is not the mean. The script finds the mean diameter by content, so no number here is affected; Yingshan's corrected spreadsheets agree. Details: [data overview](data_overview.md#data-problems).

### Terms explained

#### 1. Holm correction

When several comparisons are made, some come out small by chance. Holm's method multiplies the smallest p by the number of comparisons, the next by one fewer, and so on; a p that stays below 0.05 survives.

### Appendix A: with the waking recordings kept

*What it is:* the light-KX comparison rerun with Yingshan's five waking recordings back in (7 animals, 74 capillaries). *Why:* leaving them out is our call, not Yingshan's, and when the mice woke isn't known. *How to read it:* if the conclusions hold either way, the exclusion doesn't matter for them.

| | Left out (main text) | Kept |
|---|---|---|
| Yingshan's animals, capillaries | 6, 41 | 7, 74 |
| Peak, median animal | +7.8% | +7.9% |
| Responding, median animal | 62% | 64% |
| Peak, Yingshan − Qinwen (mixed model) | −10.4 points, p < 0.001 | −9.0 points, p < 0.001 |
| Peak, Yingshan − Stella (mixed model) | −3.8 points, p = 0.07 | −2.4 points, p = 0.25 |
| Responding (2-SD rule), Yingshan − Stella | −25 points, p = 0.023 | −21 points, p = 0.027 |
| Peak, Qinwen vs. Yingshan, animals as the unit | p = 0.010 | p = 0.042 |
| Peak, all three, animals as the unit | p = 0.015 | p = 0.055 |
| Onset, Qinwen vs. Yingshan, animals as the unit | p = 0.92 | p = 0.84 |

The conclusions hold either way: Qinwen's capillaries dilate more than both others', Stella and Yingshan are not clearly apart on the peak, and Yingshan has fewer responders under the 2-SD rule. What weakens with the waking recordings kept is the animal-level evidence. The extra animal, M7, peaks at +20% from 2 capillaries, which narrows the gap.

### Appendix B: the groups only some imagers have

*What it is:* the redosed and no-CO2 groups, shown in Mike's slide 6 but not part of the imager comparison. *Why:* they show what a missing response and plain drift look like next to the CO2 groups. *How to read it:* as context only; one imager each, or nearly.

The two redosed animals (Yingshan's only) peak at −1% and +3%, with 0% and 25% of capillaries responding under the 2-SD rule: the flat response Mike's slide 6 notes for "no toe pinch response". Qinwen's 5 no-CO2 animals peak at +0% to +7% (that is drift and noise, not a response: see the [supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)), Yingshan's one at −1%.

# Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan

*Last revised 2026-12-21. Code: [`imagers.py`](../imagers.py). Numbers: [`results/imagers_summary.txt`](../results/imagers_summary.txt), per animal [`imagers_animals.csv`](../results/imagers_animals.csv), per session [`imagers_sessions.csv`](../results/imagers_sessions.csv). Features as defined in the [supplement](feature_definitions.md). The data organization follows Mike's slides; Yingshan's sessions follow Yingshan's corrections of 2026-12-18.*

This report answers, for Dura On mice sorted by anesthesia:

1. Do Qinwen, Stella and Yingshan get the same CO2 response? Compared here for what needs no stack times, which Stella's files lack: how large the dilation is, and how many capillaries respond.
2. If they differ, what could explain it: sampling rate, depth, the animals, the microscope, or when CO2 reached the mouse?
3. Do the other imagers' recordings return to baseline after CO2, as Qinwen's do?
4. Can the imagers be pooled, and what limits the correlations that come next?
5. Do Qinwen and Yingshan get the same response under deep KX? Stella has no deep-KX sessions.

## Summary

- **(1) Capillaries dilate under CO2 for all three imagers.** In light KX, the median animal's capillary peaks at **+16% (Qinwen, 4 animals), +10% (Stella, 4), +8% (Yingshan, 6)**. In the 6 animals with no CO2, the median peak is +3% or less.
- **(1) Qinwen's capillaries dilate more than both others'.** They peak 6.9 points above Stella's (p = 0.007) and 10.5 above Yingshan's (p < 0.001). Stella and Yingshan are not clearly apart (3.5 points, p = 0.17). That split falls on the microscope line: Stella and Yingshan share a scope, Qinwen uses another.
- **(1) With the animal as the unit, the gap holds against Yingshan only.** Every one of Qinwen's 4 animals peaks above every one of Yingshan's 6 (+13 to +22% against +4 to +11%; p = 0.01). Against Stella's 4 it is p = 0.11, and 4 animals each can't do better than p = 0.03. The share of capillaries that respond splits differently: Yingshan is below both others (p = 0.003 against Stella, 0.019 against Qinwen), which crosses the microscope line. So this is not one clean imager effect.
- **(2) Two explanations are ruled out; three are not.** Sampling rate is ruled out: Qinwen's capillaries scored at half his rate still peak at +15%. So is depth: adding it to the model changes nothing. The three that remain all go with the imager: the animals (Qinwen's are wild-type females, 74–82 days old; Yingshan's are wild-type, 115–164 days, 2 of 6 male), the microscope, and, for Stella only, when CO2 reached the mouse.
- **(3) Four sessions, three of Stella's and one of Yingshan's, are still 8–17% above baseline at the end of the recording.** None of Qinwen's are (−3% to +4%). Yingshan confirmed the gas was off and the recordings ran the full 10 min, and has seen incomplete recovery under light KX before, without a known cause. Two more of Yingshan's sessions that didn't recover are recordings in which the mouse woke up, and they are left out.
- **(4) So: keep the imagers separate for now.** Mainly because Qinwen's animals respond more than Yingshan's even when each animal counts once, and because Stella's files still have no stack times. The reasons, in order, are under [Pooling](#pooling).
- **(5) Under deep KX, Qinwen and Yingshan are not clearly apart, but 6 against 3 animals can't show much.** The median animal peaks at +11% (Qinwen) and +9% (Yingshan), and 71% of capillaries respond for both. With the animal as the unit, p = 0.17 for the peak; with 6 and 3 animals, p can't go below 0.024.

![Peak per animal](../figures/imagers_peak_per_animal.png)

*Figure 1. Mike's slide 6, with our definition of the peak. Each dot is an animal (Dura On): the median over its capillaries of the highest 3-stack average, relative to its own baseline. Dot size: number of capillaries. Bar: the median over animals of each imager.*

## Results

How the sessions were sorted into groups, Yingshan's corrections and the sessions left out are in the [data overview](data_overview.md#stellas-and-yingshans-sessions). In short: Dura On only, capillaries ≤ 6 µm at baseline, and recordings in which the mouse woke up left out (33 of Yingshan's 74 light-KX capillaries; [appendix A](#appendix-a-with-the-waking-recordings-kept) keeps them). An animal imaged in several sessions of the same group is one dot, with its capillaries pooled. Animals are never matched across imagers.

### Light KX, the only group all three imagers have

| Imager | Animals | Capillaries | Peak, median animal | Range over animals | Responding | Baseline noise |
|---|---|---|---|---|---|---|
| Qinwen | 4 | 110 | **+15.7%** | +13 to +22% | 89% | 3.3% |
| Stella | 4 | 55 | **+10.0%** | +7 to +14% | 98% | 2.4% |
| Yingshan | 6 | 41 | **+7.8%** | +4 to +11% | 62% | 2.6% |

All three pairs, with capillaries nested in animals (mixed model, animal intercept):

| Measure | Pair | Difference | 95% CI | p |
|---|---|---|---|---|
| Peak | Stella − Qinwen | −6.9 points | −12.0 to −1.9 | **0.007** |
| Peak | Yingshan − Qinwen | −10.5 points | −15.3 to −5.6 | **< 0.001** |
| Peak | Yingshan − Stella | −3.5 points | −8.6 to +1.5 | 0.17 |
| Responding | Stella − Qinwen | +8 points | −14 to +30 | 0.47 |
| Responding | Yingshan − Qinwen | −26 points | −47 to −4 | **0.019** |
| Responding | Yingshan − Stella | −34 points | −56 to −11 | **0.003** |

**The two measures are different questions.** The peak is how far a capillary widened, in relative diameter: a size, for every capillary. The share responding is how many capillaries dilated clearly at all: the fraction with an onset, meaning 2 stacks in a row at least 2 SD above their own baseline. A group can have a high peak with few responders (a few strong vessels) or the reverse (many vessels nudging just past the threshold).

For the **peak** it is Qinwen against the other two, who are not clearly apart. That is the pattern the microscope would produce, since Stella and Yingshan share one. For the **share responding** the split is a different one: Yingshan (63% of capillaries) is below both Stella (96%) and Qinwen (86%), who don't differ from each other. That doesn't follow the microscope.

Because the responding rule uses z, a quieter baseline makes a vessel easier to call a responder, and Stella's baselines are the quietest. But that is not the explanation: adding baseline noise to the model leaves the Stella–Yingshan gap at 32 points (p = 0.002), and adding peak size as well leaves 27 points (p = 0.001). What it mostly reflects is that four of Yingshan's six animals responded in 17–64% of their capillaries, while all four of Stella's are at 92–100%.

**With the animal as the unit, only Qinwen against Yingshan on the peak stands.** That is the honest unit: 4, 4 and 6 animals.

| Comparison | Peak | Share responding |
|---|---|---|
| All three (Kruskal-Wallis) | **0.025** | 0.07 |
| Qinwen vs. Stella | 0.11 | 0.30 |
| Qinwen vs. Yingshan | **0.010** | 0.13 |
| Stella vs. Yingshan | 0.35 | 0.07 |

Qinwen's and Yingshan's animals don't overlap at all: Qinwen's range from +13% to +22%, Yingshan's from +4% to +11%. Stella's (+7% to +14%) overlap both. Six pairs were compared, and corrected for that, Qinwen vs. Yingshan would be p = 0.06 (Holm correction<sup>[1](#1-holm-correction)</sup>). The mixed model's smaller p-values come from the 206 capillaries, which are not independent replicates of an imager.

### Sampling rate and depth

Neither explains the gap.

**Sampling rate.** Stella and Yingshan image more slowly (Yingshan: one stack per 25–30 s; Qinwen: ~22 s), so they could miss the peak. Scoring Qinwen's light-KX capillaries at every other stack (~44 s apart, slower than either of them) lowers the median animal's peak from +15.7% to +15.2% and the responding share from 89% to 84%. That is under a tenth of the peak gap.

**Depth.** Stella images in 100 µm bands down to 300 µm; Qinwen images 30–160 µm, Yingshan 26–200 µm, both with a median of 90 µm. Adding depth to the model leaves both imager differences unchanged, and depth itself has no clear effect (−0.8% per 100 µm, CI −2.8 to +1.2). Within Qinwen's and Stella's data the peak doesn't track depth (Spearman r = −0.01 and 0.06). Within Yingshan's it weakly does (r = −0.38: deeper capillaries peak less; p = 0.06 in the [correlations report](correlations.md#baseline-diameter-and-depth)). Since Yingshan's capillaries sit at the same median depth as Qinwen's, that can't explain the gap between them.

### The animals, the microscope and CO2 timing

These three can't be ruled out, because each goes with the imager.

- **The animals.** Qinwen's light-KX mice are wild-type, 74–82 days old, all female. Stella's are Prox1 and THY1, 42–195 days. Yingshan's are wild-type, 115–164 days, 2 of 6 male. Imager, strain, age and sex vary together, so none of them can be separated from the others in this data.
- **The microscope.** Different scope and settings. Yingshan's sessions differ from one another only in the number of averages per image, which sets the stack interval. Where known, their pixel size is finer than Qinwen's (0.26 against 0.35 µm for Yingshan and one session of Stella's; [data overview](data_overview.md#stellas-and-yingshans-sessions)), so lower resolution can't explain a smaller peak. Their baseline noise is as low as Qinwen's or lower, so the measurements aren't noisier.
- **When CO2 reached the mouse, for Stella only.** Qinwen has a sensor, which shows when the gas arrives: it leaves room air within seconds of the CO2 run starting and takes 23–43 s to reach 9%. Stella has a hand-written label that probably marks the gas switch. If it comes earlier than the real arrival, Stella's baseline includes some already-dilating stacks and the peak comes out smaller. For Yingshan this is ruled out: the 10% mix was set up on a three-way connector during baseline and switched in right after the last baseline stack, so Yingshan's first CO2 row is when the mouse starts breathing CO2.

### Return to baseline after CO2

![Traces](../figures/imagers_traces.png)

*Figure 2. Mike's slide 5, in stacks rather than seconds. Each line is an animal (the median of its capillaries per stack), thick while the rows are labelled CO2.*

Over the last 10 stacks of each recording, Qinwen's CO2 sessions sit within −3% to +4% of baseline. Six of the others don't (waking recordings included here, to show them):

| Session | Imager | CO2 stacks | Stacks after CO2 | Level at the end | Mouse woke up |
|---|---|---|---|---|---|
| Depth 200-300um #3 (736) | Stella | 6 | 38 | **+17%** | not recorded |
| Shallow kx #4 (M7, 25 Apr) | Yingshan | 12 | 26 | **+14%** | yes, left out |
| Depth 0-100um #3 (736) | Stella | 11 | 19 | **+11%** | not recorded |
| Depth 100-200um #1 (738) | Stella | 10 | 20 | **+10%** | not recorded |
| Shallow kx #5 (M8, 25 Apr) | Yingshan | 12 | 27 | **+10%** | no |
| Shallow kx #9 (F3, 1 Jun) | Yingshan | 10 | 20 | **+8%** | yes, left out |

For Yingshan's three the usual explanations don't apply: Yingshan confirmed the gas was fully off, and each recording ran the full 10 min of recovery. In two of them the mouse woke up, and a waking mouse's vessels widen, as Qinwen's 0903M9 did. That may explain them; when they woke is not recorded. M8 didn't wake, and its +10% is unexplained. Yingshan reports seeing incomplete recovery under light KX in some experiments, without a known reason.

For Stella's three, either CO2 was still flowing after the "Air" label returned, or the recording ended before recovery: their row counts are too short for 10 min ([data overview](data_overview.md#what-timing-information-exists)). Qinwen's recoveries take 30–70 s, so 19–38 stacks is plenty of time if the gas is really off. Until this is explained, the undershoot and recovery features can't be computed for Stella's three and Yingshan's M8.

### Pooling

1. **Keep the imagers separate for now.** The reasons, most important first:
   1. **The imager has not been shown not to matter.** Qinwen's light-KX capillaries peak 7–10 points above Stella's and Yingshan's, against responses of 8–16%. With capillaries nested in animals both gaps are significant (p = 0.007 and < 0.001). With the animal as the unit, the gap to Yingshan holds (p = 0.01: no overlap between the animals). The gap to Stella does not (p = 0.11), but with 4 animals per imager a rank test reaches p < 0.05 only if every one of Qinwen's animals lies above every one of Stella's. The share responding also differs, along a different line (Yingshan below the other two).
   2. **Stella's times can't be put on a clock yet.** Onset, time of the peak, time dilated, time to recover and time of the undershoot need the stack interval. Yingshan's is now known (30 s per stack, 25 s on 25 Apr, one continuous recording), so Yingshan's five time features can be computed in seconds, at a coarser resolution than Qinwen's ~22 s. Stella's can't, so only Stella's peak size and undershoot size can be pooled.
   3. **Open data questions could change the comparison itself.** Three of Stella's sessions and Yingshan's M8 never return to baseline. Stella's CO2 label may mark the valve rather than the gas reaching the mouse, which would shift Stella's baseline and peak ([data overview, questions 12 and 14](data_overview.md#questions)).
   4. **The mouse properties go with the imager.** Only Yingshan has male mice, only Stella has Prox1/THY1 mice (and only in light KX), and Qinwen's animals span just 74–99 days. In a pooled model, an effect of sex, strain or age is partly an imager effect. This doesn't rule out pooling, but it decides how to pool (next point).
2. **Once the answers come back clean, pool with the imager in the model** as a random effect, rather than assuming it has no effect. That uses all 14 light-KX animals while letting the data say how much the imager matters.
3. **Pool light KX first.** Deep KX is mostly Qinwen's (6 animals against Yingshan's 3), and the baselines nearly all his.

### What limits the correlations

The next step is to correlate the seven response features with seven properties of the vessel and the mouse. Three separate things limit that, and only the first is about pooling.

**1. Five of the seven features need times we don't have for Stella.** Only the peak size and the undershoot size need no clock. Qinwen's and Yingshan's sessions can now give all seven in seconds. Stella's can give the five time features only *in stacks*, so a question like "do deeper capillaries start later?" is answerable within Stella's data alone, but not in seconds or against the other two.

**2. Three of the seven covariates barely vary within an imager**, so they can only be tested by pooling:

| Covariate | Qinwen | Stella | Yingshan | Testable within one imager? |
|---|---|---|---|---|
| Baseline diameter | 2.5–5.9 µm | 2.2–5.3 µm | 2.6–5.9 µm | yes, all three |
| Depth | 30–161 µm | 3 band values | 6–200 µm | yes (Stella only coarsely) |
| Bodyweight | 20–28 g | 21–26 g | 20–35 g | yes, all three |
| Anesthesia | light + deep | **light only** | light + deep + redose | Qinwen and Yingshan only |
| Age | **74–99 d** | 42–195 d | 115–243 d | Stella and Yingshan only |
| Sex | **all female** | **all female** | 4 M / 5 F | **Yingshan only** |
| Artery / vein side | see below | see below | see below | **Yingshan only** |

Sex is the clearest case: every one of Qinwen's and Stella's animals is female, so the only male/female contrast in the whole dataset is inside Yingshan's 9 animals. Pooling is what makes that covariate testable, but pooled, sex is also partly a stand-in for the imager. Age has one open point: the birth date of Yingshan's 131, a mouse that came from Stella ([data overview, question 17](data_overview.md#questions)).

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

| Measure | Capillaries nested in animals (Yingshan − Qinwen) | Animals as the unit (Mann-Whitney, 6/3) |
|---|---|---|
| Peak | −10.3 points, 95% CI −30.3 to +9.8, p = 0.32 | p = 0.17 |
| Responding | +5 points, 95% CI −32 to +42, p = 0.80 | p = 0.90 |

**The model's 10-point gap comes mostly from one mouse.** The model compares capillary means, and Qinwen's mean is pulled up by 0921M7, whose v4 and v2 peak at 2.9× and 1.9× their baseline diameter (3-stack average). Those two ROIs are under question ([data overview, question 1](data_overview.md#questions)). Without 0921M7 the gap is 4.2 points (CI −12.5 to +4.1, p = 0.32). Compared by medians, which such outliers don't move, the two imagers are 2 points apart.

**Small samples cap what this can show.** With 6 and 3 animals, a rank test reaches p = 0.024 only if every one of Yingshan's animals lies below every one of Qinwen's. Yingshan's 3 fall inside Qinwen's range. Yingshan's deep-KX capillaries also sit shallower (median 52 against 90 µm), though depth made no difference in light KX ([Sampling rate and depth](#sampling-rate-and-depth)).

## Caveats

- **Few animals:** 4, 4 and 6 in light KX; 6 and 3 in deep KX. The mixed model's p-values count capillaries, which are not independent replicates of an imager; the animal-level tests are the honest unit, and with 4 animals a rank test can't go below p = 0.03.
- **The imager goes with the animals and the microscope.** Strain, age, sex and microscope all differ between imagers, so none of them can be separated from the imager in this data ([The animals, the microscope and CO2 timing](#the-animals-the-microscope-and-co2-timing)).
- **Stella's timing is assumed:** rows 30 s apart and the CO2 label as CO2 on ([assumptions](#assumptions-made-to-run-the-analysis) 2–3). They set only the length of the peak and undershoot windows here.
- **Waking recordings are left out on our call** ([assumption](#assumptions-made-to-run-the-analysis) 7). With them kept the conclusions hold, but the animal-level evidence weakens ([appendix A](#appendix-a-with-the-waking-recordings-kept)).

## Questions

1. **Is a gap of this size expected?** All of Qinwen's light-KX animals peak above all of Yingshan's (+13 to +22% against +4 to +11%). If the two set-ups are expected to agree within a few percent, something in the microscope, the animals or the protocol differs.

The questions about Stella's and Yingshan's data (the sessions that don't recover, Stella's stack interval and CO2 label, Dura status, Stella's 236, mouse 131) are [questions 12–17 of the data overview](data_overview.md#questions).

## Appendix

### Assumptions made to run the analysis

| # | Assumption | Why |
|---|---|---|
| 1 | Each row of Stella's and Yingshan's tables is one z-stack, like Qinwen's. | Mike's slide 9; confirmed by Yingshan for Yingshan's data. |
| 2 | Rows are 30 s apart (Yingshan's 25 Apr sessions: 25 s). | Yingshan's are Yingshan's own figures. Stella's 30 s is assumed from the one session of Stella's that fits its protocol. Only used to set the length of the window after CO2 (about 2 min for the peak, 10 min for the undershoot); no time computed from it is reported here. |
| 3 | The CO2 label's first and last row are CO2 on and off. | The only marker in their files. Yingshan confirmed it for Yingshan's sessions, with a negligible gas delay. For Stella see [data overview, question 14](data_overview.md#questions). |
| 4 | The metadata's `AnesthesiaClassification` decides the group, except where the imager corrected it. | Yingshan corrected five sessions (2026-12-18). In every other session kept, the label agrees with the file name. In Qinwen's data, the one session where the two disagreed (0920M4) followed the file, per Qinwen. |
| 5 | Same imager + same name + same birth date = one animal; different imagers are never the same animal. | Mouse names collide between imagers with different birth dates. Yingshan confirmed that the two M4s are different mice and that the F6 sessions are one mouse. One likely exception: Yingshan's 131 came from Stella ([data overview, question 17](data_overview.md#questions)). |
| 6 | Yingshan's one "Baseline only" session has CO2 at the same rows as Yingshan's other sessions (10–19). | It has no CO2 label; this gives it a matched window, as Qinwen's controls get. |
| 7 | Recordings in which the mouse woke up are left out. | Our call, to treat Yingshan's data as Qinwen's 0903M9 (left out on Qinwen's advice). Yingshan's animal list flags the recordings. When each mouse woke wasn't recorded; in two of them (M7 25 Apr, F3 1 Jun) the images stayed stable throughout, so those mice may only have started to wake near the end. All five stay out. See [appendix A](#appendix-a-with-the-waking-recordings-kept). |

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
| Peak, Yingshan − Qinwen (mixed model) | −10.5 points, p < 0.001 | −9.0 points, p < 0.001 |
| Peak, Yingshan − Stella (mixed model) | −3.5 points, p = 0.17 | −2.1 points, p = 0.39 |
| Responding, Yingshan − Stella (mixed model) | −34 points, p = 0.003 | −29 points, p = 0.004 |
| Peak, Qinwen vs. Yingshan, animals as the unit | p = 0.010 | p = 0.042 |
| Peak, all three, animals as the unit | p = 0.025 | p = 0.08 |

The conclusions hold either way: Qinwen's capillaries dilate more than both others', Stella and Yingshan are not clearly apart on the peak, and Yingshan has fewer responders. What weakens with the waking recordings kept is the animal-level evidence. The extra animal, M7, peaks at +20% from 2 capillaries, which narrows the gap.

### Appendix B: the groups only some imagers have

*What it is:* the redosed and no-CO2 groups, shown in Mike's slide 6 but not part of the imager comparison. *Why:* they show what a missing response and plain drift look like next to the CO2 groups. *How to read it:* as context only; one imager each, or nearly.

The two redosed animals (Yingshan's only) peak at −1% and +3%, with 0% and 25% of capillaries responding: the flat response Mike's slide 6 notes for "no toe pinch response". Qinwen's 5 no-CO2 animals peak at +0% to +7% (that is drift and noise, not a response: see the [supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)), Yingshan's one at −1%.

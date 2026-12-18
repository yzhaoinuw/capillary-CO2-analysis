# Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan

*Last revised 2026-12-18. Code: [`imagers.py`](../imagers.py). Numbers: [`results/imagers_summary.txt`](../results/imagers_summary.txt), per animal [`imagers_animals.csv`](../results/imagers_animals.csv), per session [`imagers_sessions.csv`](../results/imagers_sessions.csv). Features as defined in the [supplement](feature_definitions.md). The data organization follows Mike's slides; Yingshan's sessions follow Yingshan's corrections of 2026-12-18.*

This report answers, for Dura On mice sorted by anesthesia:

1. Do Qinwen, Stella and Yingshan get the same CO2 response? Compared here for what needs no stack times, which Stella's files lack: how large the dilation is, and how many capillaries respond.
2. If they differ, what could explain it: sampling rate, depth, the animals, the microscope, or when CO2 reached the mouse?
3. Do the other imagers' recordings return to baseline after CO2, as Qinwen's do?
4. Can the imagers be pooled, and what limits the correlations that come next?
5. What do the groups that only some imagers have (deep KX, redosed, no CO2) show?

## Summary

- **(1) Capillaries dilate under CO2 for all three imagers.** In light KX, the median animal's capillary peaks at **+16% (Qinwen, 4 animals), +10% (Stella, 4), +8% (Yingshan, 6)**. In the 6 animals with no CO2, the median peak is +3% or less.
- **(1) Qinwen's capillaries dilate more than both others'.** They peak 6.9 points above Stella's (p = 0.007) and 10.5 above Yingshan's (p < 0.001). Stella and Yingshan are not clearly apart (3.5 points, p = 0.17). That split falls on the microscope line: Stella and Yingshan share a scope, Qinwen uses another.
- **(1) With the animal as the unit, the gap holds against Yingshan only.** Every one of Qinwen's 4 animals peaks above every one of Yingshan's 6 (+13 to +22% against +4 to +11%; p = 0.01). Against Stella's 4 it is p = 0.11, and 4 animals each can't do better than p = 0.03. The share of capillaries that respond splits differently: Yingshan is below both others (p = 0.003 against Stella, 0.019 against Qinwen), which crosses the microscope line. So this is not one clean imager effect.
- **(2) Two explanations are ruled out; three are not.** Sampling rate is ruled out: Qinwen's capillaries scored at half his rate still peak at +15%. So is depth: adding it to the model changes nothing. The three that remain all go with the imager: the animals (Qinwen's are wild-type females, 74–82 days old; Yingshan's are wild-type, 115–164 days, 2 of 6 male), the microscope, and, for Stella only, when CO2 reached the mouse.
- **(3) Four sessions, three of Stella's and one of Yingshan's, are still 8–17% above baseline at the end of the recording.** None of Qinwen's are (−3% to +4%). Yingshan confirmed the gas was off and the recordings ran the full 10 min, and has seen incomplete recovery under light KX before, without a known cause. Two more of Yingshan's sessions that didn't recover are recordings in which the mouse woke up, and they are left out.
- **(4) So: keep the imagers separate for now.** Mainly because Qinwen's animals respond more than Yingshan's even when each animal counts once, and because Stella's files still have no stack times. The reasons, in order, are under [Suggestions](#suggestions).
- **(5) Only Qinwen has enough deep-KX and baseline animals to compare.** Yingshan has 3 deep-KX animals, 2 redosed and 1 baseline; Stella has none of these. Yingshan's deep-KX animals peak at +4% to +10%, within Qinwen's range.

![Peak per animal](../figures/imagers_peak_per_animal.png)

*Figure 1. Mike's slide 6, with our definition of the peak. Each dot is an animal (Dura On): the median over its capillaries of the highest 3-stack average, relative to its own baseline. Dot size: number of capillaries. Bar: the median over animals of each imager.*

## How the data were sorted

Mike's four groups, from each session's own metadata (`AnesthesiaClassification`, `CO2Determination`), Dura On only. For Yingshan's sessions we applied Yingshan's corrections first: five sessions labelled "No Anesthesia" got KX (F6 2 Jun, F5 14 Jun and F4 27 Apr light; M2 and M4 20 Aug deep, not redosed), and "F6 redose" is the same female F6.

| Group | Qinwen | Stella | Yingshan | Capillaries |
|---|---|---|---|---|
| Baseline (no CO2) | 5 animals | – | 1 | 178 |
| Light KX | 4 | 4 | 6 | 206 |
| Deep KX | 6 | – | 3 | 171 |
| Deep KX, redosed | – | – | 2 | 16 |

Capillaries are vessels ≤ 6 µm at baseline. 10 sessions are left out, all listed in the [numbers file](../results/imagers_summary.txt). Seven are Stella's (5 with Dura "Unknown", 2 "No Anesthesia"). Three are Qinwen's (2 with no vessel data, 1 in which the mouse woke up).

Recordings in which the mouse woke up are left out for Yingshan too: 33 of Yingshan's 74 light-KX capillaries. Yingshan's animal list flags five such recordings: all of M7 (25 Apr), F5 (2 Jun) and F3 (1 Jun), and the 100–200 µm recording of M4 (25 Apr) and of F3 (27 Apr). Leaving them out removes M7, which leaves Yingshan 6 light-KX animals, not 7. [Appendix B](#appendix-b-with-the-waking-recordings-kept) shows the comparison with them kept.

An animal imaged in several sessions of the same group is one dot, with its capillaries pooled. Animals are never matched across imagers: Yingshan's "M4" and Qinwen's "M4" are different mice with different birth dates.

## Results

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

Qinwen's and Yingshan's animals don't overlap at all: Qinwen's range from +13% to +22%, Yingshan's from +4% to +11%. Stella's (+7% to +14%) overlap both. Six pairs were compared, and corrected for that, Qinwen vs. Yingshan would be p = 0.06 ([Holm correction](#terms-explained)). The mixed model's smaller p-values come from the 206 capillaries, which are not independent replicates of an imager.

### Two explanations that don't hold

**Sampling rate.** Stella and Yingshan image more slowly (Yingshan: one stack per 25–30 s; Qinwen: ~22 s), so they could miss the peak. Scoring Qinwen's light-KX capillaries at every other stack (~44 s apart, slower than either of them) lowers the median animal's peak from +15.7% to +15.2% and the responding share from 89% to 84%. That is under a tenth of the peak gap.

**Depth.** Stella images in 100 µm bands down to 300 µm; Qinwen images 30–160 µm, Yingshan 26–200 µm, both with a median of 90 µm. Adding depth to the model leaves both imager differences unchanged, and depth itself has no clear effect (−0.8% per 100 µm, CI −2.8 to +1.2). Within Qinwen's and Stella's data the peak doesn't track depth (Spearman r = −0.01 and 0.06). Within Yingshan's it weakly does (r = −0.38: deeper capillaries peak less; p = 0.06 in the [correlations report](correlations.md#baseline-diameter-and-depth)). Since Yingshan's capillaries sit at the same median depth as Qinwen's, that can't explain the gap between them.

### Three that can't be ruled out

- **The animals.** Qinwen's light-KX mice are wild-type, 74–82 days old, all female. Stella's are Prox1 and THY1, 42–195 days. Yingshan's are wild-type, 115–164 days, 2 of 6 male. Imager, strain, age and sex vary together, so none of them can be separated from the others in this data.
- **The microscope.** Different scope and settings. Yingshan's sessions differ from one another only in the number of averages per image, which sets the stack interval. Stella's and Yingshan's files hold no zoom, pixel size or z-step, so resolution can't be compared. Their baseline noise is as low as Qinwen's or lower, so the measurements aren't noisier.
- **When CO2 reached the mouse, for Stella only.** Qinwen has a sensor, which shows the gas arriving ~17 s after the valve. Stella has a hand-written label that probably marks the gas switch. If it comes earlier than the real arrival, Stella's baseline includes some already-dilating stacks and the peak comes out smaller. For Yingshan this is ruled out: the 10% mix was set up on a three-way connector during baseline and switched in right after the last baseline stack, so Yingshan's first CO2 row is when the mouse starts breathing CO2.

![Traces](../figures/imagers_traces.png)

*Figure 2. Mike's slide 5, in stacks rather than seconds. Each line is an animal (the median of its capillaries per stack), thick while the rows are labelled CO2.*

### Six sessions never come back to baseline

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

For Stella's three, either CO2 was still flowing after the "Air" label returned, or the recording ended before recovery: their row counts are too short for 10 min ([appendix](#what-timing-information-exists)). Qinwen's recoveries take 30–70 s, so 19–38 stacks is plenty of time if the gas is really off. Until this is explained, the undershoot and recovery features can't be computed for Stella's three and Yingshan's M8.

### The other groups

Only Qinwen has a real sample. Yingshan's 3 deep-KX animals peak at +10%, +9% and +4%, within the range of Qinwen's 6 (median +11%). The two redosed animals peak at −1% and +3%, with 0% and 25% of capillaries responding: the flat response Mike's slide 6 notes for "no toe pinch response". Qinwen's 5 no-CO2 animals peak at +0% to +7% (that is drift and noise, not a response: see the [supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)), Yingshan's one at −1%.

## Suggestions

1. **Keep the imagers separate for now.** The reasons, most important first:
   1. **The imager has not been shown not to matter.** Qinwen's light-KX capillaries peak 7–10 points above Stella's and Yingshan's, against responses of 8–16%. With capillaries nested in animals both gaps are significant (p = 0.007 and < 0.001). With the animal as the unit, the gap to Yingshan holds (p = 0.01: no overlap between the animals). The gap to Stella does not (p = 0.11), but with 4 animals per imager a rank test reaches p < 0.05 only if every one of Qinwen's animals lies above every one of Stella's. The share responding also differs, along a different line (Yingshan below the other two).
   2. **Stella's times can't be put on a clock yet.** Onset, time of the peak, time dilated, time to recover and time of the undershoot need the stack interval. Yingshan's is now known (30 s per stack, 25 s on 25 Apr, one continuous recording), so Yingshan's five time features can be computed in seconds, at a coarser resolution than Qinwen's ~22 s. Stella's can't, so only Stella's peak size and undershoot size can be pooled.
   3. **Open data questions could change the comparison itself.** Three of Stella's sessions and Yingshan's M8 never return to baseline. Stella's CO2 label may mark the valve rather than the gas reaching the mouse, which would shift Stella's baseline and peak ([Questions](#questions) 1 and 3).
   4. **The mouse properties go with the imager.** Only Yingshan has male mice, only Stella has Prox1/THY1 mice (and only in light KX), and Qinwen's animals span just 74–99 days. In a pooled model, an effect of sex, strain or age is partly an imager effect. This doesn't rule out pooling, but it decides how to pool (next point).
2. **Once the answers come back clean, pool with the imager in the model** as a random effect, rather than assuming it has no effect. That uses all 14 light-KX animals while letting the data say how much the imager matters.
3. **Pool light KX first.** Deep KX is mostly Qinwen's (6 animals against Yingshan's 3), and the baselines nearly all his.

## What the next step can and can't do yet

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

Sex is the clearest case: every one of Qinwen's and Stella's animals is female, so the only male/female contrast in the whole dataset is inside Yingshan's 9 animals. Pooling is what makes that covariate testable, but pooled, sex is also partly a stand-in for the imager. Age has its own problem in Yingshan's data: for three animals the birth date in the file and the age in Yingshan's animal list disagree ([question 10](#questions)).

**3. The artery/vein annotation is almost absent outside Yingshan's data.** Of all the vessels in the files:

| Imager | Classified as arterial or venous | Unknown |
|---|---|---|
| Qinwen | 24 (4%) | 513 |
| Stella | 0 | 116 |
| Yingshan | 144 (98%) | 3 |

A branch order above 0 is recorded for 23 of Qinwen's and 21 of Yingshan's vessels, about 44 in total. This covariate is the lowest priority, which is just as well: as the data stand it can only be looked at in Yingshan's animals, and branch order itself in a few dozen vessels.

**What can be done right now, with no new information:** peak size and undershoot size against baseline diameter, depth and bodyweight, run separately for each imager ([correlations report](correlations.md)). All three covariates vary within every imager, so no pooling is needed. Whether the three imagers give the *same relationship* is also a sharper test of whether the imager matters than comparing group averages: if a 1 µm larger capillary responds the same way in all three datasets, that is real evidence they can be pooled.

## Questions

1. **Stella's three sessions that don't recover** (736 at 0–100 and 200–300 µm, 738 at 100–200 µm): was CO2 still on, or did the recording stop early? This decides whether their recovery and undershoot can be used at all.
2. **Stack interval for Stella's sessions,** per session if it varies. Without it, none of Stella's time features (onset, time to peak, recovery) can be compared with the others. Stella's `.mat` files hold no timestamp of any kind (see [What timing information exists](#what-timing-information-exists)), so this has to come from Stella or from the original microscope files.
3. **What does Stella's CO2 label mark**: when the valve was opened, or when CO2 reached the mouse? Qinwen's sensor shows the gas arriving ~17 s after the valve, and vessels start widening ~30 s after that.
4. **Dura status** of Stella's 5 "Unknown" sessions, and whether Stella's 2 "No Anesthesia" sessions are mislabelled (Yingshan's five were). Together that is 7 of the 28 sessions of the other two imagers.
5. **Imaging settings** (objective, zoom, pixel size, z-step) for each imager, to tell resolution apart from a real difference.
6. **Is a gap of this size expected?** All of Qinwen's light-KX animals peak above all of Yingshan's (+13 to +22% against +4 to +11%). If the two set-ups are expected to agree within a few percent, something in the microscope, the animals or the protocol differs.
7. **Stella's 236 (100–200 µm)** is marked "Only Baseline" in its metadata, but 11 of its rows are labelled CO2_10. Is it a control? (It is left out here for a different reason: Dura "Unknown".)
8. **Animal identity across imagers.** Mouse 131 appears for both Stella and Yingshan with different birth dates, and several of Yingshan's names (M2, M4, M7, M8) are also Qinwen's. We treat imager + name + birth date as the animal and never match across imagers; please confirm. Sessions from one animal must not be counted as independent.
9. **When did Yingshan's mice wake up** in the five flagged recordings? If it was after the peak window (about 2 min after CO2 off), their peak and share responding could be used, and only their recovery would be lost.
10. **Ages of three of Yingshan's mice.** Yingshan's animal list gives M2 and M4 (20 Aug) as 9.4 months old, but the file's birth date (12 Feb 2026) makes them 6.2. For 131 (7 Sep) it is 6.5 against 5.3 months. The other animals agree. Which is right? This matters once age is a covariate.

## Appendix

### What timing information exists

We checked every field of the `.mat` files, not only what our export reads. For Stella's and Yingshan's sessions there is **no timestamp anywhere**:

- `ReadTables`, which holds Qinwen's frame clock, CO2 sensor log and HR/RESP, is the string `"NA"` in all 18 of their sessions.
- Their per-vessel tables have no time column: an Air / CO2_10 label, a row index, the mean diameter, its SD, and the individual line measurements.
- The metadata gives the date (`DateOfImaging`) and the hour (`RecordingTime`, e.g. "3 PM"), nothing finer.

**Yingshan has filled the gap for Yingshan's sessions** (2026-12-18). Each row is one complete z-stack, with the same image size and z-stack settings in every session. Each session is one continuous recording from baseline through CO2 to recovery. Stacks are 30 s apart (10 / 10 / 20 rows for the 5 / 5 / 10-min protocol), and 25 s on 25 Apr (12 / 12 / 26–27 rows), where fewer averages were used per image.

For Stella's sessions only indirect clues exist:

- **Stella's folder names state the protocol**, e.g. `20260612_M738THY1_5minsair_5minsco2_10minsreco_100-200`. One session fits it exactly: 738 has 10 air / 10 CO2 / 20 recovery rows for 5 / 5 / 10 min, which is **30 s per row**. The others don't: 736 (100-200 µm) has 6 / 7 / 11 rows, 236 has 11 / 11 / 8, 130 has 11 / 8 / 11. In those the recovery is far too short for 10 min at any interval that fits the CO2 period, which fits the finding that [three of Stella's sessions never return to baseline](#six-sessions-never-come-back-to-baseline): the recording appears to have been stopped early.
- The original microscope files would carry frame times. Mike offered in his slides to track down the ECG/RESP originals; the same may be possible for the imaging metadata.

### Assumptions made to run this

| # | Assumption | Why |
|---|---|---|
| 1 | Each row of Stella's and Yingshan's tables is one z-stack, like Qinwen's. | Mike's slide 9; confirmed by Yingshan for Yingshan's data. |
| 2 | Rows are 30 s apart (Yingshan's 25 Apr sessions: 25 s). | Yingshan's are Yingshan's own figures. Stella's 30 s is assumed from the one session of Stella's that fits its protocol. Only used to set the length of the window after CO2 (about 2 min for the peak, 10 min for the undershoot); no time computed from it is reported here. |
| 3 | The CO2 label's first and last row are CO2 on and off. | The only marker in their files. Yingshan confirmed it for Yingshan's sessions, with a negligible gas delay. For Stella see question 3. |
| 4 | The metadata's `AnesthesiaClassification` decides the group, except where the imager corrected it. | Yingshan corrected five sessions (2026-12-18). In every other session kept, the label agrees with the file name. In Qinwen's data, the one session where the two disagreed (0920M4) followed the file, per Qinwen. |
| 5 | Same imager + same name + same birth date = one animal; different imagers are never the same animal. | Mouse names collide between imagers with different birth dates. Yingshan confirmed that the two M4s are different mice and that the F6 sessions are one mouse. |
| 6 | Yingshan's one "Baseline only" session has CO2 at the same rows as Yingshan's other sessions (10–19). | It has no CO2 label; this gives it a matched window, as Qinwen's controls get. |
| 7 | Recordings in which the mouse woke up are left out. | Our call (2026-12-18), to treat Yingshan's data as Qinwen's 0903M9 (left out on Qinwen's advice). Yingshan's animal list flags the recordings but not when the mouse woke; see question 9 and [appendix B](#appendix-b-with-the-waking-recordings-kept). |

### Data problem found

In 4 of Yingshan's 263 vessel tables in the `.mat` files, the column headers don't line up with the data: Shallow kx #1 v4 and #2 v5 and Deep KX #4 v1 have one index column too many, and Shallow kx #8 v16 is missing one. Left alone, Shallow kx #2 v5 would have scored as a 4.4× dilation, because its "baseline" was the frame numbers 1, 2, 3, …. The script finds the mean diameter by content instead: it is the column equal to the average of that row's individual line measurements (to within 0.0006 µm; in the other columns the mismatch is thousands of times larger). It lists the four tables in the [numbers file](../results/imagers_summary.txt).

Yingshan has since sent corrected spreadsheets for all four. Their mean diameters equal the ones the script found, row for row, so no number here changes.

### Terms explained

**Holm correction.** When several comparisons are made, some come out small by chance. Holm's method multiplies the smallest p by the number of comparisons, the next by one fewer, and so on; a p that stays below 0.05 survives.

### Appendix B: with the waking recordings kept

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

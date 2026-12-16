# Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan

*Last revised 2026-12-16. Code: [`imagers.py`](../imagers.py). Numbers: [`results/imagers_summary.txt`](../results/imagers_summary.txt), per animal [`imagers_animals.csv`](../results/imagers_animals.csv), per session [`imagers_sessions.csv`](../results/imagers_sessions.csv). Features as defined in the [supplement](feature_definitions.md). The data organization follows Mike's slides.*

This report answers, for Dura On mice sorted by anesthesia:

1. Do Qinwen, Stella and Yingshan get the same CO2 response? Compared here for what needs no stack times, which Stella's and Yingshan's files lack: how large the dilation is, and how many capillaries respond.
2. If they differ, what could explain it: sampling rate, depth, the animals, the microscope, or when CO2 reached the mouse?
3. Do the other imagers' recordings return to baseline after CO2, as Qinwen's do?
4. Can the imagers be pooled, and what limits the correlations that come next?
5. What do the groups that only some imagers have (deep KX, redosed, no CO2) show?

## Summary

- **(1) Capillaries dilate under CO2 for all three imagers.** In light KX, the median animal's capillary peaks at **+16% (Qinwen, 4 animals), +10% (Stella, 4), +10% (Yingshan, 6)**. In the 6 animals with no CO2, the median peak is +3% or less.
- **(1) The peak difference is Qinwen against the other two, not a free-for-all.** Qinwen's capillaries peak 6.9 points above Stella's (p = 0.01) and 8.2 above Yingshan's (p = 0.002), while Stella and Yingshan are indistinguishable from each other (1.3 points, p = 0.64). That split falls exactly on the microscope line: Stella and Yingshan share a scope, Qinwen uses another.
- **(1) But it doesn't hold up at the animal level, and the second measure splits differently.** Of the two things compared — how large the dilation is (peak) and how many capillaries respond at all — the second puts Yingshan below both others (p = 0.008 against Stella, 0.045 against Qinwen), so it splits the two who share a scope. With the animal as the unit, the real replication at 4/4/6, nothing is significant for either measure (Kruskal-Wallis p = 0.10 and 0.29). So this is not one clean systematic imager effect.
- **(2) Two things that could explain it are ruled out; three can't be.** Sampling rate doesn't: Qinwen's capillaries scored at half his rate still peak at +15%. Depth doesn't: adding it to the model changes nothing. Not ruled out, and all confounded with the imager: the animals (Qinwen's are wild-type and 74–82 days old, Stella's are Prox1/THY1 and 42–195 days), the microscope, and when CO2 reached the mouse.
- **(3) Six sessions of Stella's and Yingshan's are still 8–17% above baseline at the end of the recording.** None of Qinwen's are (−3% to +4%). This likely means CO2 was still flowing, or that the recording stopped too early to see recovery. It affects which stacks count as "after CO2" and so the undershoot features.
- **(4) So: keep the imagers separate for now.** Mainly because a 7–8 point gap between imagers is not ruled out, and because five of the seven features need stack times that two imagers lack. The reasons, in order, are under [Suggestions](#suggestions).
- **(5) Only Qinwen has enough deep-KX and baseline animals to compare.** Yingshan has 1 deep-KX animal, 2 redosed and 1 baseline; Stella has none of these.

![Peak per animal](../figures/imagers_peak_per_animal.png)

*Figure 1. Mike's slide 6, with our definition of the peak. Each dot is an animal (Dura On): the median over its capillaries of the highest 3-stack average, relative to its own baseline. Dot size: number of capillaries. Bar: the median over animals of each imager.*

## How the data were sorted

Mike's four groups, from each session's own metadata (`AnesthesiaClassification`, `CO2Determination`), Dura On only:

| Group | Qinwen | Stella | Yingshan | Capillaries |
|---|---|---|---|---|
| Baseline (no CO2) | 5 animals | – | 1 | 178 |
| Light KX | 4 | 4 | 6 | 220 |
| Deep KX | 6 | – | 1 | 159 |
| Deep KX, redosed | – | – | 2 | 16 |

Capillaries are vessels ≤ 6 µm at baseline. 15 sessions are left out and listed in the [numbers file](../results/imagers_summary.txt): 5 of Stella's (4 Dura "Unknown", 2 "No Anesthesia", overlapping), 5 of Yingshan's ("No Anesthesia"), and 3 of Qinwen's (2 with no vessel data, 1 that woke up). An animal imaged in several sessions of the same group is one dot, with its capillaries pooled. Animals are never matched across imagers: Yingshan's "M4" and Qinwen's "M4" are different mice with different birth dates.

## Results

### Light KX, the only group all three imagers have

| Imager | Animals | Capillaries | Peak, median animal | Range over animals | Responding | Baseline noise |
|---|---|---|---|---|---|---|
| Qinwen | 4 | 110 | **+15.7%** | +13 to +22% | 89% | 3.3% |
| Stella | 4 | 55 | **+10.0%** | +7 to +14% | 98% | 2.4% |
| Yingshan | 6 | 55 | **+9.9%** | +4 to +20% | 65% | 3.0% |

All three pairs, with capillaries nested in animals (mixed model, animal intercept):

| Measure | Pair | Difference | 95% CI | p |
|---|---|---|---|---|
| Peak | Stella − Qinwen | −6.9 points | −12.3 to −1.5 | **0.01** |
| Peak | Yingshan − Qinwen | −8.2 points | −13.3 to −3.0 | **0.002** |
| Peak | Yingshan − Stella | −1.3 points | −6.6 to +4.0 | 0.64 |
| Responding | Stella − Qinwen | +8 points | −14 to +30 | 0.47 |
| Responding | Yingshan − Qinwen | −21 points | −42 to −0.4 | **0.045** |
| Responding | Yingshan − Stella | −30 points | −51 to −8 | **0.008** |

**The two measures are different questions.** The peak is how far a capillary widened, in relative diameter — a size, for every capillary. The share responding is how many capillaries dilated clearly at all: the fraction with an onset, meaning 2 stacks in a row at least 2 SD above their own baseline. A group can have a high peak with few responders (a few strong vessels) or the reverse (many vessels nudging just past the threshold).

For the **peak** it is Qinwen against the other two, who match each other closely — the pattern the microscope would produce, since Stella and Yingshan share one. For the **share responding** the split is a different one: Yingshan (64% of capillaries) is below both Stella (96%) and Qinwen (86%), who don't differ from each other. That doesn't follow the microscope, since Stella and Yingshan share one.

Because the responding rule uses z, a quieter baseline makes a vessel easier to call a responder, and Stella's baselines are the quietest. But that is not the explanation: adding baseline noise to the model leaves the Stella–Yingshan gap at 27 points (p = 0.02), and adding peak size as well leaves 24 points (p = 0.006). What it mostly reflects is that three of Yingshan's six animals barely responded (40%, 50%, 50% of capillaries, with peaks of +4% to +10%), while all four of Stella's are at 92–100%.

**With the animal as the unit, nothing is significant** for either measure. That is the honest unit — 4, 4 and 6 animals:

| Comparison | Peak | Share responding |
|---|---|---|
| All three (Kruskal-Wallis) | 0.10 | 0.29 |
| Qinwen vs. Stella | 0.11 | 0.30 |
| Qinwen vs. Yingshan | 0.07 | 0.45 |
| Stella vs. Yingshan | 0.91 | 0.23 |

The mixed model's confidence intervals are driven by the 220 capillaries, which are not independent replicates of an imager. The animals overlap: Qinwen's range from +13% to +22%, Stella's from +7% to +14%, Yingshan's from +4% to +20%. Six comparisons were made, and none would survive a correction for that.

### Two explanations that don't hold

**Sampling rate.** Stella and Yingshan image more slowly, so they could miss the peak. Scoring Qinwen's light-KX capillaries at every other stack (~44 s apart, slower than either of them) lowers the median animal's peak from +15.7% to +15.2% and the responding share from 89% to 84%. That is under a tenth of the peak gap.

**Depth.** Stella images in 100 µm bands down to 300 µm; Qinwen images 30–160 µm. Adding depth to the model leaves both imager differences unchanged, and depth itself has no effect (−0.4% per 100 µm, CI −2.3 to +1.4). Within each imager, the peak doesn't track depth either (Spearman r = −0.01, 0.05, −0.04).

### Three that can't be ruled out

- **The animals.** Qinwen's light-KX mice are wild-type, 74–82 days old, all female. Stella's are Prox1 and THY1, 42–195 days. Yingshan's are wild-type, 115–164 days, 3 of 6 male. Imager, strain, age and sex vary together, so none of them can be separated from the others in this data.
- **The microscope.** Different scope and settings (Qinwen notes a slower sampling rate for the other two). Stella's and Yingshan's files hold no zoom, pixel size or z-step, so resolution can't be compared. Their baseline noise is as low as Qinwen's or lower, so the measurements aren't noisier.
- **When CO2 reached the mouse.** Qinwen has a sensor; the others have a hand-written label that probably marks the gas switch, not the arrival. If their label comes earlier than the real arrival, their baseline includes some already-dilating stacks and their peak comes out smaller.

![Traces](../figures/imagers_traces.png)

*Figure 2. Mike's slide 5, in stacks rather than seconds. Each line is an animal (the median of its capillaries per stack), thick while the rows are labelled CO2.*

### Six sessions never come back to baseline

Over the last 10 stacks of each recording, Qinwen's CO2 sessions sit within −3% to +4% of baseline. Six of the others don't:

| Session | Imager | CO2 stacks | Stacks after CO2 | Level at the end |
|---|---|---|---|---|
| Depth 200-300um #3 (736) | Stella | 6 | 38 | **+17%** |
| Shallow kx #4 (M7) | Yingshan | 12 | 26 | **+14%** |
| Depth 0-100um #3 (736) | Stella | 11 | 19 | **+11%** |
| Depth 100-200um #1 (738) | Stella | 10 | 20 | **+10%** |
| Shallow kx #5 (M8) | Yingshan | 12 | 27 | **+10%** |
| Shallow kx #9 (F3) | Yingshan | 10 | 20 | **+8%** |

Either CO2 was still flowing after the "Air" label returned, or the recording ended before recovery. Qinwen's recoveries take 30–70 s, so 19–38 stacks is plenty of time if the gas is really off. Until this is explained, the undershoot and recovery features can't be computed for these sessions.

### The other groups

Only Qinwen has a real sample. Yingshan's single deep-KX animal peaks at +10%, close to Qinwen's median of +11% over 6 animals. The two redosed animals peak at +1% and +3%, with 0% and 25% of capillaries responding — the flat response Mike's slide 6 notes for "no toe pinch response". Qinwen's 5 no-CO2 animals peak at +0% to +7% (that is drift and noise, not a response: see the [supplement](feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)), Yingshan's one at −1%.

## Suggestions

1. **Keep the imagers separate for now.** The reasons, most important first:
   1. **The imager has not been shown not to matter.** Qinwen's light-KX capillaries peak 7–8 points above Stella's and Yingshan's, against responses of 10–16%. With capillaries nested in animals the gap is significant (p = 0.01 and 0.002). With the animal as the unit it is not (p = 0.11 and 0.07), but that test can't settle it: with 4 animals per imager, a rank test reaches p < 0.05 only if every one of Qinwen's animals lies above every one of Stella's. The share responding also differs, but along a different line (Yingshan below the other two).
   2. **Five of the seven features can't be put on one clock.** Onset, time of the peak, time dilated, time to recover and time of the undershoot need the stack interval, which Stella's and Yingshan's files don't hold. Whatever the imager comparison shows, these can't be pooled in seconds; only the peak size and the undershoot size can.
   3. **Open data questions could change the comparison itself.** Six of Stella's and Yingshan's sessions never return to baseline, and their CO2 label may mark the valve rather than the gas reaching the mouse, which would shift their baseline and peak ([Questions](#questions) 1 and 3).
   4. **The mouse properties go with the imager.** Only Yingshan has male mice, only Stella has Prox1/THY1 mice (and only in light KX), and Qinwen's animals span just 74–99 days. In a pooled model, an effect of sex, strain or age is partly an imager effect. This doesn't rule out pooling, but it decides how to pool (next point).
2. **Once the answers come back clean, pool with the imager in the model** as a random effect, rather than assuming it has no effect. That uses all 14 light-KX animals while letting the data say how much the imager matters.
3. **Pool light KX only.** Deep KX and the baselines are Qinwen's alone either way.

## What the next step can and can't do yet

The next step is to correlate the seven response features with seven properties of the vessel and the mouse. Three separate things limit that, and only the first is about pooling.

**1. Five of the seven features need times we don't have for two imagers.** Only the peak size and the undershoot size need no clock. The other five (onset, time of the peak, time dilated, time to recover, time of the undershoot) can still be counted *in stacks* within one imager, so a question like "do deeper capillaries start later?" is answerable for each imager separately. What can't be done without the stack interval is stating those numbers in seconds or comparing them between imagers.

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

Sex is the clearest case: every one of Qinwen's and Stella's animals is female, so the only male/female contrast in the whole dataset is inside Yingshan's 9 animals. Pooling is what makes that covariate testable — but pooled, sex is also partly a stand-in for the imager.

**3. The artery/vein annotation is almost absent outside Yingshan's data.** Of all the vessels in the files:

| Imager | Classified as arterial or venous | Unknown |
|---|---|---|
| Qinwen | 24 (4%) | 513 |
| Stella | 0 | 116 |
| Yingshan | 144 (98%) | 3 |

A branch order above 0 is recorded for 23 of Qinwen's and 21 of Yingshan's vessels, about 44 in total. This covariate is the lowest priority, which is just as well: as the data stand it can only be looked at in Yingshan's animals, and branch order itself in a few dozen vessels.

**What can be done right now, with no new information:** peak size and undershoot size against baseline diameter, depth and bodyweight, run separately for each imager. All three covariates vary within every imager, so no pooling is needed. Whether the three imagers give the *same relationship* is also a sharper test of whether the imager matters than comparing group averages was — if a 1 µm larger capillary responds the same way in all three datasets, that is real evidence they can be pooled.

## Questions

1. **The six sessions above:** was CO2 still on, or did the recording stop early? This decides whether their recovery and undershoot can be used at all.
2. **Stack interval for Stella's and Yingshan's sessions,** per session if it varies. Without it, no time feature (onset, time to peak, recovery) can be compared with Qinwen's. There is no timestamp of any kind in their `.mat` files (see [What timing information exists](#what-timing-information-exists)), so this has to come from them or from the original microscope files. The folder names say the protocol was 5 min air / 5 min CO2 / 10 min recovery, but only one session's row counts fit it.
3. **What does the CO2 label mark** — when the valve was opened, or when CO2 reached the mouse? Qinwen's sensor shows the gas arriving ~17 s after the valve, and vessels start widening ~30 s after that.
4. **Dura status** of Stella's 4 "Unknown" sessions, and whether the 7 "No Anesthesia" sessions (2 of Stella's, 5 of Yingshan's) are mislabelled. Together that is 11 of 28 sessions left out.
5. **Imaging settings** (objective, zoom, pixel size, z-step) for each imager, to tell resolution apart from a real difference.
6. **Is the difference in peak worth chasing?** If the imagers are expected to agree within a few percent, the honest answer now is that we can't tell with 4–6 animals each.
7. **Stella's 236 (100–200 µm)** is marked "Only Baseline" in its metadata, but 11 of its rows are labelled CO2_10. Is it a control? (It is left out here for a different reason: Dura "Unknown".)
8. **Animal identity across imagers.** Yingshan's M2, M4, M7 and M8 have different birth dates from Qinwen's mice of the same names, Yingshan's M4 in April and in August differ from each other, and mouse 131 appears for both Stella and Yingshan with different birth dates. We treat imager + name + birth date as the animal and never match across imagers; please confirm. Sessions from one animal must not be counted as independent.

## Appendix

### What timing information exists

We checked every field of the `.mat` files, not only what our export reads. For Stella's and Yingshan's sessions there is **no timestamp anywhere**:

- `ReadTables`, which holds Qinwen's frame clock, CO2 sensor log and HR/RESP, is the string `"NA"` in all 18 of their sessions.
- Their per-vessel tables have no time column: an Air / CO2_10 label, a row index, the mean diameter, its SD, and the individual line measurements.
- The metadata gives the date (`DateOfImaging`) and the hour (`RecordingTime`, e.g. "3 PM"), nothing finer.

So within a session we know only the order of the stacks, not how far apart they are. Two indirect clues do exist:

- **Stella's folder names state the protocol**, e.g. `20260612_M738THY1_5minsair_5minsco2_10minsreco_100-200`. One session fits it exactly: 738 has 10 air / 10 CO2 / 20 recovery rows for 5 / 5 / 10 min, which is **30 s per row**. The others don't: 736 (100-200 µm) has 6 / 7 / 11 rows, 236 has 11 / 11 / 8, 130 has 11 / 8 / 11. In those the recovery is far too short for 10 min at any interval that fits the CO2 period, which fits the finding that [six sessions never return to baseline](#six-sessions-never-come-back-to-baseline): the recording appears to have been stopped early.
- **Yingshan's vessel folders name the depth band**, e.g. `1-15-02062026`, `16-30-...`, `31-51-...`, and sometimes the band too (`1-25-100-200`). These are slice ranges within the z-stack, like Qinwen's `roi\31-60\`. That gives each vessel a position inside the stack, but it is only useful for timing once the stack duration is known.

The original microscope files would carry frame times. Mike offered in his slides to track down the ECG/RESP originals; the same may be possible for the imaging metadata.

### Assumptions made to run this

| # | Assumption | Why |
|---|---|---|
| 1 | Each row of Stella's and Yingshan's tables is one z-stack, like Qinwen's. | Mike's slide 9; their row counts match a 5/5/10-min protocol. |
| 2 | Their rows are 30 s apart. | Only used to set the length of the window after CO2 (4 stacks for the peak, 10 min for the undershoot). No time computed from it is reported. |
| 3 | The CO2 label's first and last row are CO2 on and off. | The only marker in their files. See question 3. |
| 4 | The metadata's `AnesthesiaClassification` decides the group. | In every session kept it agrees with the file name, so this choice changes nothing. In Qinwen's data, the one session where the two disagreed (0920M4) followed the file, per Qinwen. |
| 5 | Same imager + same name + same birth date = one animal; different imagers are never the same animal. | Mouse names collide between imagers with different birth dates. |
| 6 | Yingshan's one "Baseline only" session has CO2 at the same rows as their other sessions (10–19). | It has no CO2 label; this gives it a matched window, as Qinwen's controls get. |

### Data problem found

In 4 of Yingshan's 263 vessel tables the column headers don't line up with the data. The mean diameter can still be identified because it must equal the average of that row's individual line measurements, which it does to within 0.0006 µm; in the other columns the mismatch is thousands of times larger. Two different faults:

- **Three tables have one index column too many** (Shallow kx #1 v4 and #2 v5, Deep KX #4 v1). The column named `Mean` holds 1, 2, 3, …, the one named `SD` holds the mean diameter, and `Line1` holds the SD. This is the column layout of Stella's tables (which have both `Var2` and `Frame` as indices) with Yingshan's header set.
- **One table is missing the index column** (Shallow kx #8 v16): the mean diameter sits under `Frame`.

Left alone, Shallow kx #2 v5 would have scored as a 4.4× dilation, because its "baseline" was the frame numbers 1, 2, 3, …. The script now finds the mean column by content and lists the four files in the [numbers file](../results/imagers_summary.txt). Worth telling Yingshan: the fault is in the `.mat` file, not in our export.

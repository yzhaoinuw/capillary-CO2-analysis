# Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan

*2026-12-13. Code: [`imagers.py`](../imagers.py). Numbers: [`results/imagers_summary.txt`](../results/imagers_summary.txt), per animal [`imagers_animals.csv`](../results/imagers_animals.csv), per session [`imagers_sessions.csv`](../results/imagers_sessions.csv). Features as defined in the [supplement](2026-12-13_feature_definitions.md). Preliminary; the data organization follows Mike's slides.*

Mike's first goal: sort by anesthesia, keep the Dura On mice, and see whether the three imagers get different answers. This report does that for what can be compared without knowing Stella's and Yingshan's stack times: how large the dilation is and how many capillaries respond.

## Summary

- **Capillaries dilate under CO2 for all three imagers.** In light KX, the median animal's capillary peaks at **+16% (Qinwen, 4 animals), +10% (Stella, 4), +10% (Yingshan, 6)**. In the 6 animals with no CO2, the median peak is +3% or less.
- **Qinwen's peaks are about 6–8 percentage points larger than the other two.** Nominally significant (p = 0.03 and 0.005, capillaries nested in animals), but with 4–6 animals per imager it is a difference between a handful of mice, not an established imager effect. The spread between animals within one imager (+4% to +22%) is wider than the gap between imagers.
- **Two things that could explain it are ruled out; three can't be.** Sampling rate doesn't: Qinwen's capillaries scored at half her rate still peak at +14%. Depth doesn't: adding it to the model changes nothing. Not ruled out, and all confounded with the imager: the animals (Qinwen's are wild-type and 74–98 days old, Stella's are Prox1/THY1 and 42–195 days), the microscope, and when CO2 reached the mouse.
- **Six sessions of Stella's and Yingshan's are still 8–17% above baseline at the end of the recording.** None of Qinwen's are (−3% to +4%). This likely means CO2 was still flowing, or that the recording stopped too early to see recovery. It affects which stacks count as "after CO2" and so the undershoot features.
- **So: don't pool yet.** The difference is small and may well be the animals rather than the imagers, but it points the same way as the unanswered timing questions. The answers at the end would settle it.
- **Only Qinwen has enough deep-KX and baseline animals to compare.** Yingshan has 1 deep-KX animal, 2 redosed and 1 baseline; Stella has none of these.

![Peak per animal](../figures/imagers_peak_per_animal.png)

*Figure 1. Mike's slide 6, with our definition of the peak. Each dot is an animal (Dura On): the median over its capillaries of the highest 3-stack average, relative to its own baseline. Dot size: number of capillaries. Bar: the median over animals of each imager.*

## How the data were sorted

Mike's four groups, from each session's own metadata (`AnesthesiaClassification`, `CO2Determination`), Dura On only:

| Group | Qinwen | Stella | Yingshan | Capillaries |
|---|---|---|---|---|
| Baseline (no CO2) | 5 animals | – | 1 | 178 |
| Light KX | 4 | 4 | 6 | 238 |
| Deep KX | 5 | – | 1 | 141 |
| Deep KX, redosed | – | – | 2 | 16 |

Capillaries are vessels ≤ 6 µm at baseline. 15 sessions are left out and listed in the [numbers file](../results/imagers_summary.txt): 5 of Stella's (4 Dura "Unknown", 2 "No Anesthesia", overlapping), 5 of Yingshan's ("No Anesthesia"), and 3 of Qinwen's (2 with no vessel data, 1 that woke up). An animal imaged in several sessions of the same group is one dot, with its capillaries pooled. Animals are never matched across imagers: Yingshan's "M4" and Qinwen's "M4" are different mice with different birth dates.

## Results

### Light KX, the only group all three imagers have

| Imager | Animals | Capillaries | Peak, median animal | Range over animals | Responding | Baseline noise |
|---|---|---|---|---|---|---|
| Qinwen | 4 | 128 | **+15.6%** | +11 to +22% | 84% | 3.2% |
| Stella | 4 | 55 | **+10.0%** | +7 to +14% | 98% | 2.4% |
| Yingshan | 6 | 55 | **+9.9%** | +4 to +20% | 65% | 3.0% |

With capillaries nested in animals (mixed model, animal intercept), both differences from Qinwen are about the same size: Stella −6.5 points (95% CI −12.1 to −0.8, p = 0.03), Yingshan −7.7 points (−13.1 to −2.3, p = 0.005). The share responding doesn't differ (p = 0.3 and 0.1).

Treat that as weak evidence. The model's confidence intervals come mostly from the number of capillaries, while the real replication is 4–6 animals per imager. Qinwen's own animals range from +11% to +22%, which covers both other imagers' medians.

### Two explanations that don't hold

**Sampling rate.** Stella and Yingshan image more slowly, so they could miss the peak. Scoring Qinwen's light-KX capillaries at every other stack (~44 s apart, slower than either of them) lowers the median animal's peak from +15.6% to +14.4% and the responding share from 84% to 78%. That is a fifth of the gap at most.

**Depth.** Stella images in 100 µm bands down to 300 µm; Qinwen images 30–160 µm. Adding depth to the model leaves both imager differences unchanged, and depth itself has no effect (−0.0% per 100 µm, CI −1.8 to +1.7). Within each imager, the peak doesn't track depth either (Spearman r = 0.03, 0.05, −0.04).

### Three that can't be ruled out

- **The animals.** Qinwen's light-KX mice are wild-type, 74–98 days old, all female. Stella's are Prox1 and THY1, 42–195 days. Yingshan's are wild-type, 115–164 days, 3 of 6 male. Imager, strain, age and sex vary together, so none of them can be separated from the others in this data.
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

Only Qinwen has a real sample. Yingshan's single deep-KX animal peaks at +10%, close to Qinwen's median of +11% over 5 animals. The two redosed animals peak at +1% and +3%, with 0% and 25% of capillaries responding — the flat response Mike's slide 6 notes for "no toe pinch response". Qinwen's 5 no-CO2 animals peak at +0% to +7% (that is drift and noise, not a response: see the [supplement](2026-12-13_feature_definitions.md#peak-size-3-stack-average-in-relative-diameter)), Yingshan's one at −1%.

## What I suggest

1. **Don't pool yet.** The imager difference is small and confounded, but four of the questions below could change the numbers. Answering them is cheaper than redoing the analysis later.
2. **If the answers come back clean, pool with the imager in the model** as a random effect, rather than assuming it has no effect. That uses all 11 light-KX animals while letting the data say how much the imager matters.
3. **Light KX is the only group worth pooling.** Deep KX and the baselines are Qinwen's alone either way.

## Questions

1. **The six sessions above:** was CO2 still on, or did the recording stop early? This decides whether their recovery and undershoot can be used at all.
2. **Stack interval for Stella's and Yingshan's sessions,** per session if it varies. Without it, no time feature (onset, time to peak, recovery) can be compared with Qinwen's. Their row counts don't fit one interval: Yingshan's 10/10/20 rows would be 30 s each for 5/5/10 min, Stella's 6–14 CO2 rows vary a lot more.
3. **What does the CO2 label mark** — when the valve was opened, or when CO2 reached the mouse? Qinwen's sensor shows the gas arriving ~17 s after the valve, and vessels start widening ~30 s after that.
4. **Dura status** of Stella's 4 "Unknown" sessions, and whether the 7 "No Anesthesia" sessions (2 of Stella's, 5 of Yingshan's) are mislabelled. Together that is 11 of 28 sessions left out.
5. **Imaging settings** (objective, zoom, pixel size, z-step) for each imager, to tell resolution apart from a real difference.
6. **Is the difference in peak worth chasing?** If Mike expects the imagers to agree within a few percent, the honest answer now is that we can't tell with 4–6 animals each.

## Appendix

### Assumptions made to run this

| # | Assumption | Why |
|---|---|---|
| 1 | Each row of Stella's and Yingshan's tables is one z-stack, like Qinwen's. | Mike's slide 9; their row counts match a 5/5/10-min protocol. |
| 2 | Their rows are 30 s apart. | Only used to set the length of the window after CO2 (4 stacks for the peak, 10 min for the undershoot). No time computed from it is reported. |
| 3 | The CO2 label's first and last row are CO2 on and off. | The only marker in their files. See question 3. |
| 4 | The metadata's `AnesthesiaClassification` decides the group, even where the file name disagrees. | Same rule as for Qinwen's 0920M4. |
| 5 | Same imager + same name + same birth date = one animal; different imagers are never the same animal. | Mouse names collide between imagers with different birth dates. |
| 6 | Yingshan's one "Baseline only" session has CO2 at the same rows as their other sessions (10–19). | It has no CO2 label; this gives it a matched window, as Qinwen's controls get. |

### Data problem found

In 4 of Yingshan's 263 vessel tables the column headers are shifted against the data, so the column named `Mean` holds frame numbers or the SD. One of them (Shallow kx #2 v5) would otherwise have come out as a 4.4× dilation. The script now finds the mean column by content (the one equal to the average of the line measurements) and lists the four files in the [numbers file](../results/imagers_summary.txt). Worth telling Yingshan: the error is in the `.mat` file, not in our export.

# The data: what was recorded, and whether it matches what we were told

*Last revised 2026-12-29. Code: [`capillary_co2.py`](../capillary_co2.py) (Qinwen's sessions), [`imagers.py`](../imagers.py) (Stella's and Yingshan's), [`measurements.py`](../measurements.py) (the diameter and line figures), [`tiff_timing.py`](../tiff_timing.py) (stack times from the microscope's files). Numbers: [`results/summary.txt`](../results/summary.txt), [`results/measurements.txt`](../results/measurements.txt), per-session CO2 times [`results/co2_timing.csv`](../results/co2_timing.csv), the other imagers' stack times [`results/tiff_timing.csv`](../results/tiff_timing.csv), sessions [`results/imagers_sessions.csv`](../results/imagers_sessions.csv) and [`results/imagers_summary.txt`](../results/imagers_summary.txt).*

This report describes the data before the other reports use it: what each imager's files hold, how the sessions were sorted into groups, what the measurements look like, and the problems found on the way. It compares nothing; each comparison is in the report that owns its question. The experiment as designed is explained in [`background.md`](../background.md), and the reference times and features in the [supplement](feature_definitions.md). It answers:

1. Does the data match what we were told: animals, sessions, groups and timing, for each imager?
2. What does the data look like: which capillaries each imager measured, how clean the raw measurements are, and how each mouse behaved over time?
3. What problems did we find, and how are they handled?

## Summary

- **(1) Qinwen: 17 sessions, 430 capillaries.**

  | | CO2 | Control (no CO2) |
  |---|---|---|
  | **Light KX** | 4 mice, 110 capillaries | 4 mice, 112 capillaries |
  | **Deep KX** | 6 mice, 152 capillaries | 3 mice, 56 capillaries |

  Qinwen confirmed the groups: M7 and M8 were controls under light KX but got CO2 under deep KX, M2 is a deep-KX control, and 0920M4 is a deep-KX CO2 session (its metadata says "Light KX", but the file it sits in is right). The redose sessions are not analysed yet.
- **(1) The three sets side by side:**

  | | Qinwen | Stella | Yingshan |
  |---|---|---|---|
  | Sessions in the files / analysed | 20 / 17 | 12 / 12 | 16 / 13 |
  | Animals (of them with CO2) | 9 (7) | 6 (6) | 9 (9) |
  | Vessels measured / capillaries ≤ 6 µm | 492 / 430 | 116 / 111 | 108 / 86 |
  | Resting diameter (a vessel's average over the baseline stacks, before any CO2), median | 4.0 µm | 3.6 µm | 3.9 µm |
  | Measuring lines per capillary, median | 10 | 11 | 24 |
  | Depth | 30–161 µm | 3 band values, 50–250 | 0–200 µm |
  | Age at imaging | 74–99 d | 121–472 d | 115–243 d |
  | Stack interval | ~22 s, from the frame clock | 28–51 s in 5 sessions; **7 pending** | 30 s (25 s on 25 Apr) |
  | CO2 timing | sensor log | first labelled row | first labelled row |

- **(1) Stella and Yingshan: sorted from each session's own metadata,** after both imagers' corrections. All of Stella's 12 sessions are Dura On, light KX, with CO2 ([Stella's and Yingshan's sessions](#stellas-and-yingshans-sessions)).
- **(1) Only Qinwen's `.mat` files carry a clock.** They hold a frame clock and the CO2 sensor log; Stella's and Yingshan's hold no timestamp at all. Yingshan's stack times are settled (30 s per stack, 25 s on 25 Apr, confirmed by the microscope's files). Stella's are known for 5 of 12 sessions, 28 to 51 s per stack; the other 7 wait for their microscope files ([What timing information exists](#what-timing-information-exists)).
- **(2) All three imagers measured capillaries of the same kind.** Resting diameters run from about 2 to 6 µm with a single peak near 4 µm for each (Figure 1). In light KX, Stella's are 0.6 µm narrower than Qinwen's at the median, the largest gap, and over the animals the difference is not clear ([imager comparison](imager_comparison.md#the-capillaries-each-imager-measured-and-how-clean-the-lines-are)).
- **(2) The raw line measurements are clean.** The individual lines across a capillary scatter by 6% (Stella), 8% (Qinwen) and 9% (Yingshan) within a stack; under 0.6% of lines fall more than 50% from their stack's median, and under 0.6% are missing. Only 6 of 627 capillaries have a stray line in more than half their stacks ([Raw line measurements](#raw-line-measurements)).
- **(2) In every CO2 mouse, capillaries widen while the gas is on and come back after it goes off** ([per-mouse figures](#each-mouse-over-time)). In Qinwen's mice the median capillary sits 2% to 16% above baseline at the end of CO2; in 0921M8 it is only +2%. Control capillaries drift by a few percent but show no such rise. How large the response is and when, by group: [capillary report](capillary_diam_response.md).
- **(3) Eight problems, each handled:** shifted headers in 4 of Yingshan's vessel tables and single shifted rows in 4 of Stella's, 0921M6's gas coming on during a break, 0921M8's band folders, 6 vessels of 0901M4 one stack short, two suspicious ROIs in 0921M7, mice that woke up (Qinwen's 0903M9, five of Yingshan's recordings), and late widening in five of Stella's sessions. See [Data problems](#data-problems).

![Capillary diameter per imager](../figures/measurements_light_kx.png)

*Figure 1. What each imager measured, light KX, the group all three have. Left: resting diameter of every vessel (coloured = the capillaries analysed, grey = vessels over 6 µm, left out). Middle: the single line measurements behind the analysed capillaries' diameters, over the baseline stacks, each capillary weighted equally. Anything wider than 8 µm is counted in the last bar. Right: one dot per capillary, how much its lines disagree within a stack (SD as % of their mean, median over the baseline stacks). Vertical lines: medians over the analysed capillaries. The same figures for each imager's whole data set are in [The capillaries each imager measured](#the-capillaries-each-imager-measured).*

## Results

### Qinwen's sessions

- Qinwen's files: 20 sessions, all female, wild type. Imaging dates run from 31 Aug to 30 Sep 2026, when the mice were about 11–15 weeks old.
- Each animal had surgery 2–7 weeks before imaging (`DateOfSurgery`). This is most likely a *cranial window*; the data don't say ([question 9](#questions)).
- Per Qinwen, the same "Mx" in the light- and deep-KX files is the same animal. The light-KX sessions mostly come first (`ImageSession` 1) and the deep-KX ones later (2–3), so anesthesia depth may be tangled up with session order and time since surgery.
- 18 of the 20 sessions have measured vessels (537 vessels). 0903M9 is left out because the mouse woke up at ~17.5 min (on Qinwen's advice), which leaves the 17 sessions above. Vessels over 6 µm at baseline are not capillaries (Mike's cut-off): 56 of 486 vessels are left out for that. The median capillary's resting diameter is 4.0 µm.
- Heart and breathing rate are logged for every stack. Heart rate is about 190–210 beats/min in every group, against roughly 500–700 in an awake mouse, so all sessions are deeply slowed. The light and deep labels barely differ on this measure. Breathing rate rises with CO2: in 0920M1, from about 179 to 210 breaths per minute.

### The capillaries each imager measured

Figure 1 shows the light-KX capillaries, the group all three imagers have. Each imager's whole data set, in the same three panels:

<details>
<summary><b>Each imager's capillaries and raw lines</b> (3 figures)</summary>

![Qinwen's measurements](../figures/measurements_qinwen.png)

*Figure 2. Qinwen, all 430 capillaries. Panels as in Figure 1.*

![Stella's measurements](../figures/measurements_stella.png)

*Figure 3. Stella, all 111 capillaries. Panels as in Figure 1.*

![Yingshan's measurements](../figures/measurements_yingshan.png)

*Figure 4. Yingshan, all 86 capillaries. Panels as in Figure 1.*

</details>

| Resting diameter (µm) | Capillaries | Median | Quartiles | Range |
|---|---|---|---|---|
| Qinwen | 430 | 4.0 | 3.6–4.7 | 2.4–6.0 |
| Stella | 111 | 3.6 | 3.3–4.4 | 2.2–5.9 |
| Yingshan | 86 | 3.9 | 3.4–4.7 | 2.4–6.0 |

All three sets have the same shape: one peak near 4 µm, falling away below 2.5 and above 5.5 µm. The 6 µm cut-off removes 62 of Qinwen's 492 vessels, 5 of Stella's 116 and 22 of Yingshan's 108; above it the distributions are flat and reach 24–32 µm, which is a different kind of vessel, not the tail of the capillaries.

### Raw line measurements

Each diameter is the average of 5–64 lines drawn across the capillary ([background](../background.md#the-microscope)). The right panel of Figure 1 shows how much those lines disagree within a stack, over the baseline stacks:

| Over the baseline stacks | Qinwen | Stella | Yingshan |
|---|---|---|---|
| Lines per capillary, median | 10 | 11 | 24 |
| Spread of the lines within a stack (SD / mean), median | 8.4% | 6.0% | 8.7% |
| Lines more than 50% from their stack's median | 0.35% | 0.08% | 0.53% |
| Stacks with such a line | 2.7% | 0.8% | 8.9% |
| Missing line measurements | 0.01% | 0.51% | 0.29% |
| Stack-to-stack noise of the mean (baseline SD), median | 3.1% | 2.5% | 2.4% |

- **The lines disagree by 6–9%, and the stack-to-stack noise is 2.4–3.1%.** A capillary is not a perfect cylinder, so part of that 6–9% is real variation in width along the segment, and it averages out: with 10 lines, 8% spread gives about 2.5% noise on the mean, which is what the last row shows.
- **Stray lines are rare.** Qinwen has one capillary where they are common (0921M7 v3, 22% of lines; one of the ROIs under question), Stella one and Yingshan four, all with few capillaries' worth of effect.
- **The widest spread, 43%,** is 0921M7 v3; next come 24% (Yingshan, a redosed deep-KX session) and 20% (two control capillaries of Qinwen's 0831M3).
- **Three capillaries lose more than 10% of their lines:** two of Stella's (23% and 33%) and one of Yingshan's (11%). Where a line is missing, the mean uses the rest.

### Each mouse over time

Every mouse is plotted, as traces and as a heatmap. In each CO2 mouse the capillaries widen while the gas is on; in the controls they only drift.

<details>
<summary><b>Qinwen's 17 sessions</b> (2 figures: traces and heatmaps)</summary>

![Relative diameter traces](../figures/traces_relative_diameter.png)

*Figure 5. Diameter ÷ the vessel's baseline mean, per mouse (left axis): grey = single capillaries, black = median. Blue, right axis (CO2 mice only): the CO2 sensor, drawn only while the mouse was breathing it — the trace stops at the violet line, where the nose cone comes off, because after that the sensor is reading the sampling line emptying ([why](feature_definitions.md#when-the-mouse-stops-breathing-co2)). Time 0 is each session's CO2 rise start (Qinwen's suggestion), so the mice line up on when the gas arrived; controls have their 0 at the CO2 sessions' typical rise start (grey dashed). The baseline run ends at a slightly different time before 0 in each session. Vertical lines: orange dashed = rise start, orange solid = CO2 on, violet solid = the CO2 recording's last frame, where the cone comes off ([definitions](feature_definitions.md#summary)). Grey columns: breaks between imaging runs. Nothing is imaged there, so the lines stop.*

![Heatmaps](../figures/heatmaps_relative_diameter.png)

*Figure 6. Every capillary, per mouse, sorted by its response at the end of CO2. Red = wider than baseline, blue = narrower; blank columns = breaks between runs. The strip above each mouse is the CO2 sensor, cut off where the nose cone comes off, with the same time axis (0 = CO2 rise start) and vertical lines as Figure 5.*

</details>

<details>
<summary><b>Yingshan's 13 sessions</b> (1 figure)</summary>

![Yingshan's sessions](../figures/traces_yingshan.png)

*Figure 7. Yingshan's sessions, in the same form as Figure 5: grey = single capillaries, black = their median. Time is from the first CO2-labelled stack (dashed), using Yingshan's 30 s per stack (25 s on 25 Apr). Blue band: the labelled CO2 rows. No sensor was logged.*

</details>

<details>
<summary><b>Stella's 5 sessions with known stack times</b> (1 figure)</summary>

![Stella's sessions](../figures/traces_stella.png)

*Figure 8. Stella's 100–200 µm sessions of 10–12 June, in the same form as Figure 7, each with its own stack interval (28–51 s). The labelled CO2 rows last 4.7 to 6.0 min, close to the 5-min protocol. 738, 736 and 130 widen again late.*

</details>

**Stella's other 7 sessions are not plotted yet:** without their stack intervals there is no time axis to put them on ([question 12](#questions)).

### The CO2 sensor

A CO2 sensor in the gas line logs the concentration twice a second (raw value ÷ 1000 = %). Its clock is not linked to the microscope's, but per Qinwen the two start within 2–3 s of each other. The valve times themselves are not recorded anywhere, so **everything we know about when CO2 was on comes from this sensor.** What it shows, across the 13 sessions with a log:

- **Before CO2** it reads 0.04%, room air, and never more than 0.051%.
- **When the gas is switched on**, the reading leaves room air within a second or two (0.045 → 0.064 → 0.127%). In 12 of 13 sessions this happens between 1 s before and 5 s after the CO2 imaging run starts, so the gas is switched on as that run starts (in 0921M6 it went on 46 s early). It then climbs for 23–43 s to 9% as the line fills, and levels off at 9.5–11.3%. A few sessions deviate:
  - 0831M2 sat at ~7% for a minute first, then overshot to 13%.
  - Redose 0930M6 sits at 13.4%.
  - Redose 0930M4 only reached 6.9%.
- **After the CO2 recording ends** the reading holds its plateau for another 13–52 s, then falls below 1% in a further 46–58 s and tails off slowly: below 0.1% only after 3–4 min, and back at room air (~0.05%) after 5–6 min. So, unlike the rise, the fall has no sharp moment. **This whole fall happens after the mouse has stopped breathing CO2:** per Qinwen the nose cone comes off when the CO2 recording stops, so the sensor is then reading the gas left in the line, not the air at the mouse. It is left out of the per-mouse figures for that reason ([supplement](feature_definitions.md#when-the-mouse-stops-breathing-co2)).
- **Gas in the line is not CO2 in the blood.** Capillaries start widening only some time after the rise start; onset times by group are in the [capillary report](capillary_diam_response.md#summary).

The CO2 times read off this trace are defined in the [supplement](feature_definitions.md#the-four-co2-times). Sessions that don't fit cleanly get a footnote in the figures and in [`co2_timing.csv`](../results/co2_timing.csv): a peak under 10%, a plateau outside 9–11%, or a slow climb. The redose session that never reached 9% has a rise start but no ~10% period. Figure 9 shows the fall at the end of CO2 in all 13 sessions, including the 7 without diameter data yet and the excluded 0903M9. It is the same everywhere, which confirms Qinwen's "consistent across all sessions"; what it does and doesn't say about the mouse is in the [supplement](feature_definitions.md#when-the-mouse-stops-breathing-co2).

![CO2 fall](../figures/co2_fall.png)

*Figure 9. The end of CO2 in every session with a sensor log, lined up on the start of the recovery recording (left) and on the start of the fall itself (right). The nose cone is already off throughout this figure, so these curves show the gas line emptying, not what the mouse breathed.*

### Stella's and Yingshan's sessions

Mike's four groups, from each session's own metadata (`AnesthesiaClassification`, `CO2Determination`), Dura On only. The imagers' corrections are applied first. Yingshan: five sessions labelled "No Anesthesia" got KX (F6 2 Jun, F5 14 Jun and F4 27 Apr light; M2 and M4 20 Aug deep, not redosed), and "F6 redose" is the same female F6. Stella: the dura was on in all 12 sessions (5 say "Unknown"), the two labelled "No Anesthesia" (736 on 12 Jun, 131 on 23 Jul) got light KX, and 236, labelled "Only Baseline", got CO2. Stella imaged each mouse's depths on different days.

| Group | Qinwen | Stella | Yingshan | Capillaries |
|---|---|---|---|---|
| Baseline (no CO2) | 5 animals | – | 1 | 178 |
| Light KX | 4 | 6 | 6 | 262 |
| Deep KX | 6 | – | 3 | 171 |
| Deep KX, redosed | – | – | 2 | 16 |

Capillaries are vessels ≤ 6 µm at baseline. Three sessions are left out, all Qinwen's: 2 with no vessel data and 1 in which the mouse woke up ([numbers file](../results/imagers_summary.txt)).

Recordings in which the mouse woke up are left out for Yingshan too: 33 of Yingshan's 74 light-KX capillaries. Yingshan's animal list flags five such recordings: all of M7 (25 Apr), F5 (2 Jun) and F3 (1 Jun), and the 100–200 µm recording of M4 (25 Apr) and of F3 (27 Apr). Leaving them out removes M7, which leaves Yingshan 6 light-KX animals, not 7. The [imager report](imager_comparison.md#appendix-a-with-the-waking-recordings-kept) shows its comparison with them kept.

**Imaging settings.** The `.mat` files hold none, but Yingshan's vessel sheet gives 0.26 µm per pixel, 2 µm z-steps and 3-frame averaging. The microscope files of Stella's five timed sessions give 0.26 µm per pixel, 2 µm z-steps and 5-frame averaging (736: 10, which is why its stacks are the slowest). Qinwen's are 0.35 µm per pixel and 1 µm z-steps ([background](../background.md#the-microscope)), so the other two image at a finer pixel size.

An animal imaged in several sessions of the same group is one animal, with its capillaries pooled. Animals are not matched across imagers by name: Yingshan's "M4" and Qinwen's "M4" are different mice with different birth dates. The one shared animal is 131, which Stella imaged under light KX and passed on to Yingshan (deep KX, redosed); Stella confirmed it is the same mouse.

### What timing information exists

**In the `.mat` files, Stella's and Yingshan's sessions have no timestamp anywhere.** We checked every field, not only what our export reads:

- `ReadTables`, which holds Qinwen's frame clock, CO2 sensor log and HR/RESP, is the string `"NA"` in all 18 of their sessions.
- Their per-vessel tables have no time column: an Air / CO2_10 label, a row index, the mean diameter, its SD, and the individual line measurements.
- The metadata gives the date (`DateOfImaging`) and the hour (`RecordingTime`, e.g. "3 PM"), nothing finer.

**Yingshan has filled the gap for Yingshan's sessions** (2026-12-18). Each row is one complete z-stack, with the same image size and z-stack settings in every session. Each session is one continuous recording from baseline through CO2 to recovery. Stacks are 30 s apart (10 / 10 / 20 rows for the 5 / 5 / 10-min protocol), and 25 s on 25 Apr (12 / 12 / 26–27 rows), where fewer averages were used per image. Within a stack the planes are taken one after another at a constant rate, with no pause between stacks, so a capillary's time within its stack follows from its planes, as for Qinwen's. The microscope's files agree: 28.6–31.3 s per stack, 25.3–25.4 s on 25 Apr, and a pause of only 1.2–1.4 s between stacks. They cover the 11 light-KX and no-CO2 sessions, not the 5 deep-KX ones.

For Stella's sessions, Stella confirmed that the first CO2 row marks the gas switch, that the CO2 level was read close to the nose, and that the gas set-up was the same as Yingshan's. The time between stacks varies by session. Mike copied the microscope's own images for five of them, and each image is stamped with its time:

| Session (all 100–200 µm) | Seconds per stack | Stacks | Air / CO2 / recovery rows | CO2 lasted |
|---|---|---|---|---|
| 236, 11 Jun | 28.2 | 30 | 11 / 11 / 8 | 5.2 min |
| 738, 12 Jun | 31.0 | 40 | 10 / 10 / 20 | 5.2 min |
| 130, 10 Jun | 35.2 | 30 | 11 / 8 / 11 | 4.7 min |
| 131, 10 Jun | 42.4 | 30 | 7 / 8 / 15 | 5.7 min |
| 736, 12 Jun | 51.1 | 24 | 6 / 7 / 11 | 6.0 min |

- **The times fit the row labels.** Each recording has exactly as many stacks as its session has rows, and the CO2 rows last close to the 5 min of the protocol.
- **The stacks are evenly spaced.** For 130 Mike copied every stack's first and last plane: all 29 intervals lie between 35.1 and 35.4 s. In the other four, the end of the recording is within 5 s of what the first interval predicts.
- **Seven sessions have no images yet:** the four at 0–100 µm (130, 131, 736 and 742, 19 Jul) and the three at 200–300 µm (131 on 22 Jun and 23 Jul, 736 on 23 Jul). The other clues don't supply their interval:
  - Stella recalls 30 to 45 s, but the known ones already run from 28 to 51 s.
  - The number of CO2 rows is no substitute: 6 to 14 across these seven, which for a 5-min CO2 period would mean 21 to 50 s per stack, and the known periods vary from 4.7 to 6.0 min.

### Data problems

- **Single shifted rows in 4 of Stella's vessel tables.** In one row of each (always the last), the values sit one column to the left, so the recorded mean holds the SD and the first line sits in the SD column. Left alone, the row's diameter would be 0.2–0.5 µm instead of 3–6. The script spots a recorded mean that lies outside its own line measurements and rebuilds the row from the lines; the four are listed in the [numbers file](../results/imagers_summary.txt). All four rows are in the recovery period.
- **Shifted headers in 4 of Yingshan's vessel tables.** In 4 of Yingshan's 263 vessel tables in the `.mat` files, the column headers don't line up with the data: Shallow kx #1 v4 and #2 v5 and Deep KX #4 v1 have one index column too many, and Shallow kx #8 v16 is missing one. Left alone, Shallow kx #2 v5 would have scored as a 4.4× dilation, because its "baseline" was the frame numbers 1, 2, 3, …. The script finds the mean diameter by content instead: it is the column equal to the average of that row's individual line measurements (to within 0.0006 µm; in the other columns the mismatch is thousands of times larger). It lists the four tables in the [numbers file](../results/imagers_summary.txt). Yingshan has since sent corrected spreadsheets for all four. Their mean diameters equal the ones the script found, row for row, so no number changes.
- **0921M6: the gas started 46 s before the CO2 imaging run,** during the break. The sensor already read 9.7% at the run's first stack, so the dilation started while nothing was imaged. Its onset times are left out; its peak, recovery and baseline are unaffected ([assumption 1](capillary_diam_response.md#assumptions-made-to-run-the-analysis) of the capillary report; [question 3](#questions)).
- **0921M8's depth-band folders are single numbers** (45, 75, 105, 135, 151) instead of slice ranges (`1-30`, `31-60`, …). Each is taken as the middle slice of its band ([assumption 2](capillary_diam_response.md#assumptions-made-to-run-the-analysis); [question 2](#questions)).
- **0901M4: 6 vessels (v7–v12) have 51 rows for 52 stacks,** so they can't be timed and are dropped ([`summary.txt`](../results/summary.txt)).
- **0921M7 v2 and v4 widen 1.75× and 3× under CO2.** Real capillaries rarely triple, so the ROI may have caught a different vessel. Kept for now ([question 1](#questions)).
- **Mice that woke up:** Qinwen's 0903M9 (at ~17.5 min) and five of Yingshan's recordings (above) are left out.
- **Capillaries that widen again late in Stella's recordings:** in five sessions, well after the gas was off. Stella suspects the mice were close to waking in three of them. All five are used for the peak only, and so is Yingshan's M8, which never came back to baseline ([imager report](imager_comparison.md#return-to-baseline-after-co2)).

## Questions

Open facts about the data set. Each is listed only here; the reports link to them.

**Qinwen's sessions**

1. **0921M7 v2 and v4:** these capillaries widen 1.75× and 3× under CO2. Could you check those ROIs?
2. **0921M8's band folders** (45, 75, 105, 135, 151): is each the middle slice of a 30-slice band?
3. **0921M6:** the gas went on ~46 s before the CO2 imaging run. Was that intended?
4. **Projection:** for each depth band, are the 30 planes flattened by taking the brightest value at each pixel (maximum projection), or by averaging?
5. **Choosing capillaries:** how were the segments to measure chosen? Were they picked on purpose as ones that run mostly sideways (parallel to the surface), or was every capillary visible in the band measured?
6. **Redose:** what was the redose, and which animals are the redose sessions?

**The experiment as run**

7. **The gas:** how is it delivered, and what makes up the other 90% of the mix?
8. **The dye:** which dye is used?
9. **The preparation:** is the surgery a cranial window, and what does the `Dura` field mean in Qinwen's files? In Yingshan's and Stella's, `Dura: Yes` means dura on.
10. **Anesthesia depth:** how was it set and checked?
11. **Scan direction:** is a stack scanned top to bottom? The analysis assumes plane 1 comes first.

**Stella's and Yingshan's sessions**

12. **The microscope images of seven of Stella's sessions.** 0–100 µm on 19 Jul: 130, 131, 736, 742. 200–300 µm: 131 (22 Jun and 23 Jul) and 736 (23 Jul). The same four images per recording as for the others are enough. Without them these sessions have no onset, time to peak or recovery (see [What timing information exists](#what-timing-information-exists)).
13. **Was 236 really over a year old?** The file says born 24 Feb 2025 and surgery on 1 Mar 2026. The images are from 11 Jun 2026 (the file says 30 Jun; the folder name and the microscope agree on 11 Jun, which we use), so nearly 16 months old at imaging. Stella recalls that the mice were generally no older than about 4 months at their first imaging. A wrong year alone can't be the explanation, since a mouse born on 24 Feb 2026 would have been 5 days old at surgery. It matters once age is a covariate; no result so far uses age.
14. **Yingshan's artery/vein flags are almost all "vein"** (127 venous, 17 arterial, 3 unknown). Is that a real classification, or a default that was never changed? It matters because this is the only dataset where the artery/vein covariate exists at all.
15. **Is depth measured the same way by all three?** Stella records one band per session (we use the band's middle, 50/150/250 µm), Qinwen and Yingshan record a depth per vessel. If Stella could give per-vessel depths, Stella's data would contribute to the depth question instead of being confounded with the session.

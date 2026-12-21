# The data: what was recorded, and whether it matches what we were told

*Last revised 2026-12-21. Code: [`capillary_co2.py`](../capillary_co2.py) (Qinwen's sessions, Figures 1–3), [`imagers.py`](../imagers.py) (Stella's and Yingshan's). Numbers: [`results/summary.txt`](../results/summary.txt), per-session CO2 times [`results/co2_timing.csv`](../results/co2_timing.csv), the other imagers' sessions [`results/imagers_sessions.csv`](../results/imagers_sessions.csv) and [`results/imagers_summary.txt`](../results/imagers_summary.txt).*

This report describes the data before the other reports use it: what each imager's files hold, how the sessions were sorted into groups, what the raw measurements look like, and the problems found on the way. It compares nothing; each comparison is in the report that owns its question. The experiment as designed is explained in [`background.md`](../background.md), and the reference times and features in the [supplement](feature_definitions.md). It answers:

1. Does the data match what we were told: animals, sessions, groups and timing, for each imager?
2. What does the data look like, mouse by mouse, next to the CO2 sensor?
3. What problems did we find, and how are they handled?

## Summary

- **(1) Qinwen: 17 sessions, 430 capillaries.**

  | | CO2 | Control (no CO2) |
  |---|---|---|
  | **Light KX** | 4 mice, 110 capillaries | 4 mice, 112 capillaries |
  | **Deep KX** | 6 mice, 152 capillaries | 3 mice, 56 capillaries |

  Qinwen confirmed the groups: M7 and M8 were controls under light KX but got CO2 under deep KX, M2 is a deep-KX control, and 0920M4 is a deep-KX CO2 session (its metadata says "Light KX", but the file it sits in is right). The redose sessions are not analysed yet.
- **(1) Stella and Yingshan: sorted from each session's own metadata,** after Yingshan's corrections. Seven of Stella's sessions are left out until Stella answers on Dura status and anesthesia ([Stella's and Yingshan's sessions](#stellas-and-yingshans-sessions)).
- **(1) Only Qinwen's sessions carry a clock.** Qinwen's files hold a frame clock and the CO2 sensor log; Stella's and Yingshan's hold no timestamp at all. Yingshan has given the timing of Yingshan's sessions (30 s per stack, 25 s on 25 Apr); Stella's is still unknown ([What timing information exists](#what-timing-information-exists)).
- **(2) In every CO2 mouse, capillaries widen while the gas is on and come back after it goes off** (Figures 1–2). Per mouse, the median capillary sits 2% to 16% above baseline at the end of CO2; in 0921M8 it is only +2%. Control capillaries drift by a few percent but show no such rise. How large the response is, how many capillaries respond and when, by group: [capillary report](capillary_diam_response.md).
- **(3) Six problems, each handled:** shifted headers in 4 of Yingshan's vessel tables, 0921M6's gas coming on during a break, 0921M8's band folders, 6 vessels of 0901M4 one stack short, two suspicious ROIs in 0921M7, and mice that woke up (Qinwen's 0903M9, five of Yingshan's recordings). See [Data problems](#data-problems).

![Relative diameter traces](../figures/traces_relative_diameter.png)

*Figure 1. Diameter ÷ the vessel's baseline mean, per mouse (left axis): grey = single capillaries, black = median. Blue, right axis (CO2 mice only): the CO2 sensor. Time 0 is each session's CO2 rise start (Qinwen's suggestion), so the mice line up on when the gas arrived; controls have their 0 at the CO2 sessions' typical rise start (grey dashed). The baseline run ends at a slightly different time before 0 in each session. Vertical lines: the [four CO2 times](feature_definitions.md#the-four-co2-times) (orange dashed = rise start, orange solid = CO2 on, violet solid = CO2 off, violet dashed = mostly cleared). Grey columns: breaks between imaging runs. Nothing is imaged there, so the lines stop.*

## Results

### Qinwen's sessions

- Qinwen's files: 20 sessions, all female, wild type. Imaging dates run from 31 Aug to 30 Sep 2026, when the mice were about 11–15 weeks old.
- Each animal had surgery 2–7 weeks before imaging (`DateOfSurgery`). This is most likely a *cranial window*; the data don't say ([question 9](#questions)).
- Per Qinwen, the same "Mx" in the light- and deep-KX files is the same animal. The light-KX sessions mostly come first (`ImageSession` 1) and the deep-KX ones later (2–3), so anesthesia depth may be tangled up with session order and time since surgery.
- 18 of the 20 sessions have measured vessels (537 vessels). 0903M9 is left out because the mouse woke up at ~17.5 min (on Qinwen's advice), which leaves the 17 sessions above. Vessels over 6 µm at baseline are not capillaries (Mike's cut-off): 56 of 486 vessels are left out for that. The median capillary's resting diameter is 4.3 µm.
- Heart and breathing rate are logged for every stack. Heart rate is about 190–210 beats/min in every group, against roughly 500–700 in an awake mouse, so all sessions are deeply slowed. The light and deep labels barely differ on this measure. Breathing rate rises with CO2: in 0920M1, from about 179 to 210 breaths per minute.

### Each mouse over time

Figure 1, in the [Summary](#summary), shows every capillary's relative diameter per mouse. Figure 2 shows the same data as heatmaps.

![Heatmaps](../figures/heatmaps_relative_diameter.png)

*Figure 2. Every capillary, per mouse, sorted by its response at the end of CO2. Red = wider than baseline, blue = narrower; blank columns = breaks between runs. The strip above each mouse is the CO2 sensor, with the same time axis (0 = CO2 rise start) and vertical lines as Figure 1.*

### The CO2 sensor

A CO2 sensor in the gas line logs the concentration twice a second (raw value ÷ 1000 = %). Its clock is not linked to the microscope's, but per Qinwen the two start within 2–3 s of each other. The valve times themselves are not recorded anywhere, so **everything we know about when CO2 was on comes from this sensor.** What it shows, across the 13 sessions with a log:

- **Before CO2** it reads 0.04%, room air, and never more than 0.051%.
- **When the gas is switched on**, the reading leaves room air within a second or two (0.045 → 0.064 → 0.127%). In 12 of 13 sessions this happens between 1 s before and 5 s after the CO2 imaging run starts, so the gas is switched on as that run starts (in 0921M6 it went on 46 s early). It then climbs for 23–43 s to 9% as the line fills, and levels off at 9.5–11.3%. A few sessions deviate:
  - 0831M2 sat at ~7% for a minute first, then overshot to 13%.
  - Redose 0930M6 sits at 13.4%.
  - Redose 0930M4 only reached 6.9%.
- **When the gas is switched off**, around the time recovery imaging starts, the reading starts to fall 0–4 s before its last reading ≥ 9% (8 s in redose 0930M6, which sits at 13.4%). It drops below 1% after another 46–58 s, then tails off slowly: below 0.1% only after 3–4 min, and back at room air (~0.05%) after 5–6 min. So, unlike the rise, the return to room air has no sharp moment.
- **Gas in the line is not CO2 in the blood.** The median capillary starts widening roughly 30–60 s after the rise start (fitted onset ~33 s, first clear crossing ~53 s).

The four CO2 times read off this trace are defined in the [supplement](feature_definitions.md#the-four-co2-times). Sessions that don't fit cleanly get a footnote in the figures and in [`co2_timing.csv`](../results/co2_timing.csv): a peak under 10%, a plateau outside 9–11%, or a slow climb. The redose session that never reached 9% has a rise start but no ~10% period. Figure 3 shows all 13 sensor logs, including the 7 sessions without diameter data yet and the excluded 0903M9.

![CO2 sensor](../figures/co2_sensor.png)

*Figure 3. The CO2 sensor log of every session that has one.*

### Stella's and Yingshan's sessions

Mike's four groups, from each session's own metadata (`AnesthesiaClassification`, `CO2Determination`), Dura On only. For Yingshan's sessions we applied Yingshan's corrections first: five sessions labelled "No Anesthesia" got KX (F6 2 Jun, F5 14 Jun and F4 27 Apr light; M2 and M4 20 Aug deep, not redosed), and "F6 redose" is the same female F6.

| Group | Qinwen | Stella | Yingshan | Capillaries |
|---|---|---|---|---|
| Baseline (no CO2) | 5 animals | – | 1 | 178 |
| Light KX | 4 | 4 | 6 | 206 |
| Deep KX | 6 | – | 3 | 171 |
| Deep KX, redosed | – | – | 2 | 16 |

Capillaries are vessels ≤ 6 µm at baseline. 10 sessions are left out, all listed in the [numbers file](../results/imagers_summary.txt). Seven are Stella's (5 with Dura "Unknown", 2 "No Anesthesia"). Three are Qinwen's (2 with no vessel data, 1 in which the mouse woke up).

Recordings in which the mouse woke up are left out for Yingshan too: 33 of Yingshan's 74 light-KX capillaries. Yingshan's animal list flags five such recordings: all of M7 (25 Apr), F5 (2 Jun) and F3 (1 Jun), and the 100–200 µm recording of M4 (25 Apr) and of F3 (27 Apr). Leaving them out removes M7, which leaves Yingshan 6 light-KX animals, not 7. The [imager report](imager_comparison.md#appendix-a-with-the-waking-recordings-kept) shows its comparison with them kept.

**Imaging settings.** The `.mat` files hold none, but Yingshan's vessel sheet gives 0.26 µm per pixel, 2 µm z-steps and 3-frame averaging, and the one microscope file of Stella's we have (M5) gives 0.26 µm per pixel and 1 µm z-steps. Qinwen's are 0.35 µm per pixel and 1 µm z-steps ([background](../background.md#the-microscope)), so the other two image at a finer pixel size.

An animal imaged in several sessions of the same group is one animal, with its capillaries pooled. Animals are never matched across imagers: Yingshan's "M4" and Qinwen's "M4" are different mice with different birth dates. One likely exception is Yingshan's 131, which came from Stella ([question 17](#questions)).

### What timing information exists

We checked every field of the `.mat` files, not only what our export reads. For Stella's and Yingshan's sessions there is **no timestamp anywhere**:

- `ReadTables`, which holds Qinwen's frame clock, CO2 sensor log and HR/RESP, is the string `"NA"` in all 18 of their sessions.
- Their per-vessel tables have no time column: an Air / CO2_10 label, a row index, the mean diameter, its SD, and the individual line measurements.
- The metadata gives the date (`DateOfImaging`) and the hour (`RecordingTime`, e.g. "3 PM"), nothing finer.

**Yingshan has filled the gap for Yingshan's sessions** (2026-12-18). Each row is one complete z-stack, with the same image size and z-stack settings in every session. Each session is one continuous recording from baseline through CO2 to recovery. Stacks are 30 s apart (10 / 10 / 20 rows for the 5 / 5 / 10-min protocol), and 25 s on 25 Apr (12 / 12 / 26–27 rows), where fewer averages were used per image. Within a stack the planes are taken one after another at a constant rate, with no pause between stacks, so a capillary's time within its stack follows from its planes, as for Qinwen's.

For Stella's sessions only indirect clues exist:

- **Stella's folder names state the protocol**, e.g. `20260612_M738THY1_5minsair_5minsco2_10minsreco_100-200`. One session fits it exactly: 738 has 10 air / 10 CO2 / 20 recovery rows for 5 / 5 / 10 min, which is **30 s per row**. The others don't: 736 (100-200 µm) has 6 / 7 / 11 rows, 236 has 11 / 11 / 8, 130 has 11 / 8 / 11. In those the recovery is far too short for 10 min at any interval that fits the CO2 period, which fits the finding that [three of Stella's sessions never return to baseline](imager_comparison.md#return-to-baseline-after-co2): the recording appears to have been stopped early.
- The original microscope files would carry frame times. Mike offered in his slides to track down the ECG/RESP originals; the same may be possible for the imaging metadata.

### Data problems

- **Shifted headers in 4 of Yingshan's vessel tables.** In 4 of Yingshan's 263 vessel tables in the `.mat` files, the column headers don't line up with the data: Shallow kx #1 v4 and #2 v5 and Deep KX #4 v1 have one index column too many, and Shallow kx #8 v16 is missing one. Left alone, Shallow kx #2 v5 would have scored as a 4.4× dilation, because its "baseline" was the frame numbers 1, 2, 3, …. The script finds the mean diameter by content instead: it is the column equal to the average of that row's individual line measurements (to within 0.0006 µm; in the other columns the mismatch is thousands of times larger). It lists the four tables in the [numbers file](../results/imagers_summary.txt). Yingshan has since sent corrected spreadsheets for all four. Their mean diameters equal the ones the script found, row for row, so no number changes.
- **0921M6: the gas started 46 s before the CO2 imaging run,** during the break. The sensor already read 9.7% at the run's first stack, so the dilation started while nothing was imaged. Its onset times are left out; its peak, recovery and baseline are unaffected ([assumption 1](capillary_diam_response.md#assumptions-made-to-run-the-analysis) of the capillary report; [question 3](#questions)).
- **0921M8's depth-band folders are single numbers** (45, 75, 105, 135, 151) instead of slice ranges (`1-30`, `31-60`, …). Each is taken as the middle slice of its band ([assumption 2](capillary_diam_response.md#assumptions-made-to-run-the-analysis); [question 2](#questions)).
- **0901M4: 6 vessels (v7–v12) have 51 rows for 52 stacks,** so they can't be timed and are dropped ([`summary.txt`](../results/summary.txt)).
- **0921M7 v2 and v4 widen 1.75× and 3× under CO2.** Real capillaries rarely triple, so the ROI may have caught a different vessel. Kept for now ([question 1](#questions)).
- **Mice that woke up:** Qinwen's 0903M9 (at ~17.5 min) and five of Yingshan's recordings (above) are left out.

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
9. **The preparation:** is the surgery a cranial window, and what does the `Dura` field mean in Qinwen's and Stella's files? In Yingshan's, `Dura: Yes` means dura on (Yingshan's animal list).
10. **Anesthesia depth:** how was it set and checked?
11. **Scan direction:** is a stack scanned top to bottom? The analysis assumes plane 1 comes first.

**Stella's and Yingshan's sessions**

12. **Stella's three sessions that don't recover** (736 at 0–100 and 200–300 µm, 738 at 100–200 µm): was CO2 still on, or did the recording stop early? This decides whether their recovery and undershoot can be used at all.
13. **Stack interval for Stella's sessions,** per session if it varies. Without it, none of Stella's time features (onset, time to peak, recovery) can be compared with the others. Stella's `.mat` files hold no timestamp of any kind (see [What timing information exists](#what-timing-information-exists)), so this has to come from Stella or from the original microscope files.
14. **What does Stella's CO2 label mark**: when the valve was opened, or when CO2 reached the mouse? In Qinwen's sessions the sensor takes 23–43 s to climb from room air to 9%, and capillaries start widening a median of 25 s after the rise start ([capillary report](capillary_diam_response.md#summary)). A label at the switch and one at arrival could differ by that much.
15. **Dura status** of Stella's 5 "Unknown" sessions, and whether Stella's 2 "No Anesthesia" sessions are mislabelled (Yingshan's five were). Together that is 7 of the 28 sessions of the other two imagers.
16. **Stella's 236 (100–200 µm)** is marked "Only Baseline" in its metadata, but 11 of its rows are labelled CO2_10. Is it a control? (It is left out for a different reason: Dura "Unknown".)
17. **Is Yingshan's 131 Stella's 131, and when was it born?** Yingshan got mouse 131 (deep KX, redosed, 7 Sep) from Stella. Stella's light-KX 131 (Jun–Jul) is probably the same mouse. The birth dates disagree: 9 Feb 2026 in Stella's file, 28 Mar in Yingshan's, and about 8 Mar from the cage card (6 weeks old on arrival, 19 Apr). Yingshan defers to Stella's records. The two sessions are in different groups, so no comparison counts the mouse twice. The birth date matters once age is a covariate.
18. **Yingshan's artery/vein flags are almost all "vein"** (127 venous, 17 arterial, 3 unknown). Is that a real classification, or a default that was never changed? It matters because this is the only dataset where the artery/vein covariate exists at all.
19. **Is depth measured the same way by all three?** Stella records one band per session (we use the band's middle, 50/150/250 µm), Qinwen and Yingshan record a depth per vessel. If Stella could give per-vessel depths, Stella's data would contribute to the depth question instead of being confounded with the session.

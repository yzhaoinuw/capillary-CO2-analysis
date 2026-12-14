# Experiment Background

What the experiment is, why it is done this way, and what the analysis does with it, in plain terms. It is for getting up to speed on the experimental and neuroscience side, and for explaining the project to others. Code and repo layout are in [`project_overview.md`](project_overview.md). The current numbers are in [`results/`](results/), and the dated write-ups for Mike are in [`reports/`](reports/).

Facts about *this* data set come from the data or from the imager (Qinwen Huang) and are marked as such. General neuroscience is textbook-level, not a literature review. Things nobody has told us yet are listed in [What We Don't Know Yet](#what-we-dont-know-yet).

## The Project in One Minute

> Mice under ketamine/xylazine anesthesia breathe air with 10% CO2 for about 5 minutes. Before, during and after, a 2-photon microscope images the same small block of cortex every ~22 s, and the width of each capillary in it is measured. CO2 is a strong dilator of brain blood vessels, so the question is how individual capillaries respond: how many widen, how soon, by how much, how long it takes them to recover, and whether they narrow below baseline afterwards. Mike G. then wants to know how these responses depend on anesthesia depth and on the capillary's resting size. Control mice go through the same imaging without CO2, which shows how much capillaries drift on their own.

What the analysis does, in one breath: each capillary's diameter is divided by its own average over the 5-min baseline, so 1.10 means 10% wider than at rest. The CO2 sensor log says when CO2 actually arrived. Response features (onset, peak, recovery, later constriction) are measured on every capillary, and the same rules applied to control capillaries tell us how often noise alone would fake a response. Mice, not capillaries, are the unit for comparisons, because capillaries from the same mouse are not independent.

## The Biology

**Why CO2 widens brain vessels.** CO2 dissolves freely and crosses into brain tissue within seconds of reaching the blood, where it makes the fluid around vessels more acidic. Acid relaxes the smooth muscle that wraps arteries and arterioles, so they widen and blood flow rises. This is one of the strongest and most reliable vasodilator stimuli in the brain. Breathing extra CO2 (*hypercapnia*) is therefore a standard test of how responsive the brain's vessels are, called *cerebrovascular reactivity*, in both animals and people. Breathing rate also rises with CO2, as the body tries to blow it off: in 0920M1, from about 179 to 210 breaths per minute.

**The vessel tree, from surface to depth.** Arteries run over the brain surface (pial arteries) and send *penetrating arterioles* straight down into the cortex. These branch into a dense mesh of *capillaries*, which drain into *venules* that rise back to the surface. Capillaries are where oxygen and glucose actually pass to the brain cells. In mice they are about 3–6 µm wide, about the width of one red blood cell, which has to squeeze through. Here the median resting diameter is 4.3 µm. On Mike's advice, vessels wider than 6 µm at baseline are treated as not capillaries and left out.

**Capillary order.** Capillaries are often numbered by how many branch points they are from the penetrating arteriole: 1st order branches straight off it, 2nd order off that, and so on. The data have an order field, and "unknown" means the order wasn't determined. Low-order capillaries next to the arteriole are often reported to respond more.

**Can capillaries dilate by themselves?** Capillaries have no smooth muscle. Instead, cells called *pericytes* sit on their walls, and whether pericytes actively widen capillaries, or capillaries just stretch passively when the arterioles upstream open, is an active research question. That is part of why per-capillary responses are interesting: a mix of fast, strong responders and non-responders would say something about how control is organized.

**Anesthesia: ketamine/xylazine (KX).** Ketamine blocks NMDA glutamate receptors. Xylazine is an α2-adrenergic agonist that lowers heart rate and blood pressure and can dampen vessel responses. Anesthesia type and depth are known to change how vessels respond, which is why Mike wants trends against depth.
- The sessions are labelled light KX, deep KX, and deep KX "with redose", which presumably means an extra dose during the session.
- How depth was set or checked isn't in the data. The `TotalAnesthesia` field is just body weight × 0.01, a dose volume, not a measure of depth.
- Heart and breathing rate are logged for every stack. Heart rate is about 190–210 beats/min in every group, against roughly 500–700 in an awake mouse, so all sessions are deeply slowed. The light and deep labels barely differ on this measure.

**Controls.** Control sessions get the same three imaging runs but no CO2. Their second run is just a second baseline. Capillary diameters drift and fluctuate on their own (±5% here), so the controls show how big a "response" can appear by chance. Per Qinwen, animals M3, M5, M7 and M8 are the controls.

## The Animals and the Preparation

- Qinwen's files: 20 sessions, all female, wild type. Imaging dates run from 31 Aug to 30 Sep 2026, when the mice were about 11–15 weeks old.
- Each animal had surgery 2–7 weeks before imaging (`DateOfSurgery`). This is most likely a *cranial window*, a small glass window replacing a piece of skull so the microscope can see the cortex. The data don't say.
- Per Qinwen, the same "Mx" in the light- and deep-KX files is the same animal. The light-KX sessions mostly come first (`ImageSession` 1) and the deep-KX ones later (2–3), so anesthesia depth may be tangled up with session order and time since surgery.
- So far only 11 of the 20 sessions have measured vessels: 9 light KX, and 1 CO2 plus 1 control in deep KX.

## The Gas: What "10% CO2" Means

The mouse breathes a gas mix in which **10% of the gas, by volume, is CO2**. It is a concentration, not a purity or a fraction of some maximum. Room air has about 0.04% CO2, so this is roughly 250 times more. The data don't say what makes up the other 90%, or how the gas reaches the mouse (for example a nose cone).

**The sensor.** A CO2 sensor in the gas line logs the concentration twice a second (raw value ÷ 1000 = %). Its clock is not linked to the microscope's, but per Qinwen the two start within 2–3 s of each other. The valve times themselves are not recorded anywhere, so **everything we know about when CO2 was on comes from this sensor.** What it shows, across the 13 sessions with a log:

- **Before CO2** it reads 0.04%, room air, and never more than 0.051%.
- **When the gas is switched on**, the reading leaves room air within a second or two (0.045 → 0.064 → 0.127%). In 12 of 13 sessions this happens between 1 s before and 5 s after the CO2 imaging run starts, so the gas is switched on as that run starts (in 0921M6 it went on 46 s early). It then climbs for 23–43 s to 9% as the line fills, and levels off at 9.5–11.3%. A few sessions deviate:
  - 0831M2 sat at ~7% for a minute first, then overshot to 13%.
  - Redose 0930M6 sits at 13.4%.
  - Redose 0930M4 only reached 6.9%.
- **When the gas is switched off**, around the time recovery imaging starts, the reading starts to fall 0–4 s before its last reading ≥ 9% (8 s in redose 0930M6, which sits at 13.4%). It drops below 1% after another 46–58 s, then tails off slowly: below 0.1% only after 3–4 min, and back at room air (~0.05%) after 5–6 min. So, unlike the rise, the return to room air has no sharp moment.

**The four CO2 times used in the analysis** (the first three decided 2026-12-11, the fourth 2026-12-12), all read straight off the sensor. Mike has not defined any of them: they are our choices. The figures draw the rise in orange and the fall in violet:

| Time | Definition | Drawn as | Used for |
|---|---|---|---|
| **CO2 rise start** | first reading of the unbroken climb from room air (≥ 0.1%) | orange, dashed | dilation onset: measured from here |
| **CO2 on** | first reading ≥ 9% | orange, solid | start of the "~10% CO2 period" |
| **CO2 off** | last reading ≥ 9% | violet, solid | peak and recovery: measured from here |
| **CO2 mostly cleared** | first reading < 1% after CO2 off | violet, dashed | the figures only (`co2_clear_s`; `washout_s` = clear − off) |

Why these:
- They are things the sensor directly shows, not modelled times.
- The rise start is sharp: any cut-off from 0.1% to 0.2% gives the same time within ~1 s.
- The 9% margin keeps sessions that plateau just under 10% (9.5–9.9% in four of them).
- The valve itself goes off just before CO2 off: the fall starts 0–4 s before the last reading ≥ 9%. So CO2 off already stands for the gas going off, as the rise start does for the gas going on. 'Mostly cleared' uses 1% rather than the rise start's 0.1%. On the way down, 0.1% is deep in the slow tail, 3–4 min into recovery, and moving the cut-off from 0.1% to 0.2% shifts it by ~70 s. 1% marks where the fast drop ends (the user's choice, 2026-12-12).
- Onset is measured from the rise start because capillaries often start widening while CO2 is still climbing, before it reaches 9%. In 0831M2, measured from 9%, the onsets looked like 12 s, but its capillaries were already widening during the minute at ~7%.
- The reports of 2026-12-09 and 2026-12-10 first used the halfway point of the climb (~5%), which has no direct meaning and fell ~18 s after the rise start. Their update notes give the shift.

Sessions that don't fit cleanly get a footnote in the figures and in `results/co2_timing.csv`: a peak under 10%, a plateau outside 9–11%, or a slow climb. The redose session that never reached 9% has a rise start but no ~10% period. Per-session times: `results/co2_timing.csv`. The trace and heatmap figures show the sensor for every mouse with vessel data; [`figures/co2_sensor.png`](figures/co2_sensor.png) shows all 13 sensor logs, including the 7 sessions without diameter data yet and the excluded 0903M9.

**Gas in the line is not CO2 in the blood.** The mouse's blood CO2, and then the tissue's, lag behind the inhaled gas. The median capillary starts widening roughly 30–60 s after the rise start (fitted onset ~33 s, first clear crossing ~53 s).

## The Microscope

**2-photon microscopy.** An infrared laser is focused to a tiny spot, and the dye glows only at that spot, so the microscope sees one thin plane at a time, even a few hundred µm into tissue. To make the vessels visible, a fluorescent dye is put into the blood (which dye isn't recorded here). The blood-filled inside of each vessel then shows up bright, and the vessel's width is the width of that bright tube. The set-up here: a Bruker resonant-galvo microscope with a 25× objective at zoom 2, 0.35 µm per pixel, imaging a 360 × 180 µm field.

**A z-stack is one 3-D snapshot, and one time point.** The microscope images a plane, moves the focus 1 µm down, and repeats, 151–171 times. One pass takes ~20 s, and the next starts ~2 s later. So the same block of tissue is re-imaged about every 22 s, and each pass gives one diameter per capillary.

**Depth bands.** A capillary winds up and down, so a single plane catches only a piece of it. For each capillary, Qinwen takes the range of planes that contains it, mostly 30 planes (1–30, 31–60, …; 40 or 50 in some mice). He flattens them into one image (a z-projection; which kind, e.g. brightest value or average, hasn't been confirmed) and measures the capillary on that image. The `Depth` field is the bottom of the band in µm, from the top of the stack.

**Timing inside a stack.** The pass moves down through the tissue over ~20 s, so a capillary in planes 1–30 is seen 0–4 s into the pass, and one in planes 121–151 16–20 s in. The feature analysis times each capillary at the middle of its band, which matters by up to ±8 s.

**How the width is measured: Vasometrics.** Vasometrics is a plugin for the image program FIJI. The user traces a capillary segment, and the plugin draws 5–28 short measuring lines across it along its length. On each line it measures the width of the bright profile (full width at half maximum: the width where the brightness is above half its peak). The average over the lines is the capillary's diameter for that stack (`Mean_microns_`). Averaging over many lines makes it less noisy than any single line.

**Which way things run.** The imaging planes, the projected image and the measuring lines all lie in the horizontal x-y plane, parallel to the brain surface. Depth (z) runs down into the brain.
- **Average along, not through.** A capillary's diameter for a stack is an average *along* its traced segment, over the measuring lines. It is not an average over depth.
- **Penetrating vessels are not in the data.** The vessels that run straight down along z are the penetrating arterioles and the venules that rise back to the surface. They are wider than 6 µm and are left out.
- **Capillaries run every way.** They form a mesh and wind in all directions, partly up and down. The depth band (30 planes) is there to catch a whole segment despite that winding.
- **Measured segments run mostly sideways.** A segment heading straight down would look like a dot in the flattened image, with nothing to draw lines across. So the measured segments are in practice ones that run mostly in x-y. A tilted segment still works: in principle its width across, in x-y, is still its true diameter, but it looks shorter and so gets fewer lines. It also has to stay inside its band. Whether Qinwen picked segments for this on purpose hasn't been confirmed.

## One Session, Start to Finish

Each session is three separate microscope recordings ("runs"; `dataset` 1–3 in the data), with breaks in between when nothing is imaged:

| Run | What | Length | Stacks |
|---|---|---|---|
| 1 | baseline, room air | ~5 min | 13 |
| *break 1* | not imaged | 6–86 s | |
| 2 | CO2 run (in controls, a second baseline) | ~5 min | 13 |
| *break 2* | not imaged; **CO2 still flowing** | 15–68 s | |
| 3 | recovery, room air | ~10 min | 26–28 |

The runs are recording starts and stops, not gas events. The gas goes on as run 2 starts but goes off around when run 3 starts, so the second break and often the first recovery stack are still under CO2.

**Worked example: 20260920M1 (deep KX).** Times are from the first baseline frame.

| Time (min:s) | What happens |
|---|---|
| 0:00–4:42 | baseline run, 13 stacks |
| 4:42–4:56 | break 1 |
| 4:56 | CO2 run starts; gas switched on |
| 4:57 | **CO2 rise start**: the sensor leaves room air |
| 5:27 | **CO2 on**: sensor reaches 9% |
| 5:49 | first stack where the median capillary is wider (+3.6%) |
| 5:49–9:37 | diameter keeps creeping up, with no early plateau, to +10% |
| 9:37–10:08 | break 2; gas still on |
| 10:08 | recovery run starts; gas switched off; **CO2 off** (last reading ≥ 9%) |
| 10:17 | first recovery stack still +10% |
| 11:01 | sensor below 1% (**CO2 mostly cleared**); median capillary back at baseline |
| 11–20 min | slightly below baseline (0.96–0.97), about the size of the drift in controls |

## The Analysis, Step by Step

1. **Diameter per capillary per stack:** Vasometrics' mean over its measuring lines.
2. **Relative diameter:** divided by that capillary's own mean over the 13 baseline stacks. 1.00 = at rest, 1.10 = 10% wider. Each capillary is its own reference, so capillaries of different sizes can be compared.
3. **Noise yardstick:** each capillary's baseline standard deviation (SD), typically 2–3% of its diameter. The *z-score* says how many baseline SDs a value is above rest. A capillary counts as responding when it is ≥ 2 SD above rest for 2 stacks in a row: one stack alone happens by chance in 20–55% of control capillaries.
4. **Response features**, following Mike's list:
   - **Onset:** when it first clearly widens, measured from the CO2 rise start, either by the 2-SD rule or from a fitted curve.
   - **Peak:** how wide and when.
   - **Recovery:** when it is back within 2 SD, measured from CO2 off.
   - **Time dilated:** from onset to recovery.
   - **Constriction afterwards:** whether it dips below rest.
5. **Controls as a check:** every rule is also run on the control capillaries, using the CO2 sessions' typical timing. How often a rule "finds" a response in controls is its false-positive rate.
6. **Constriction is compared with controls at the same time points**, because the dip after CO2 (a few %) is about as large as control drift.
7. **Mice are the unit:** capillaries are summarized per mouse first. With 5 CO2 and 4 control mice in light KX, and 5 and 3 in deep KX, group comparisons are still thin.

### Drift, and Why We Don't Detrend

Capillaries drift slowly on their own: control capillaries end a session about −3% to +7% from their baseline, depending on the mouse. A common fix in other kinds of recording is to *detrend*, that is, to fit a slow trend and subtract it. That works when the drift is steady and well measured, as when a dye slowly fades. It is common in fMRI, fiber photometry and calcium imaging. In vessel-diameter studies with a single CO2 period, the usual approach is instead to divide by the pre-CO2 baseline, as here, and to compare with controls imaged at the same times.

We checked this on Qinwen's 430 capillaries (2026-12-14, a one-off check, not in `results/`):
- **The baseline noise is mostly random scatter, not drift.** About 9–23% of capillaries show a straight-line trend during baseline (5% would be chance). But removing it lowers the baseline SD only slightly, for example 3.0% → 2.8%.
- **Removing each capillary's own trend makes things worse.** The only trend we can estimate without touching the CO2 period comes from the 13 baseline stacks, and it has to be extended over the full 20 minutes. Errors in that slope grow as it is extended. In controls, false "responses" rose from 4% to 24% (light KX), and the spread of the post-CO2 dip more than doubled.
- **Part of the drift is shared by all capillaries in a mouse.** This points to focus drift or the anesthesia changing.

So drift is handled with controls, not by detrending. CO2 capillaries are compared with control capillaries at the same time points, and the mixed model gives each mouse its own offset.

## Words That Mean Different Things Here

- **Run / dataset:** one of the three recordings in a session (baseline, CO2, recovery). "Dataset" is the data's name for it.
- **Stack / row:** one 3-D pass = one time point. A row of the diameter table is one stack, but a horizontal strip in a heatmap is one capillary.
- **Line:** a Vasometrics measuring line across a vessel (`Line1…LineN`), drawn in the x-y plane of the flattened image. In the figures, "lines" are the vertical time markers.
- **Depth:** the bottom of a capillary's depth band, in µm. "Deep" / "light" refer to anesthesia, not imaging depth.
- **CO2 on / off:** first / last sensor reading ≥ 9%, not when the valve was switched (that isn't recorded).
- **Baseline:** the 13 stacks of run 1, per capillary.

## What We Don't Know Yet

These are open questions for Mike or Qinwen. The lists in the reports are the master copies, except for the CO2-timing questions at the end, which live only here.
- How the gas is delivered, and the rest of the mix.
- Which dye is used.
- Whether the surgery is a cranial window, and what the `Dura` field means.
- How anesthesia depth was set and checked.
- What the "redose" was.
- Whether the deep-KX controls are labelled correctly (M7/M8 have CO2 traces; M2 is "Only Baseline"). For now 0921M7 and 0921M8 count as CO2 sessions and 0920M2 as a control; see the [updated-data report](reports/capillary_diam_response.md#assumptions-made-to-run-the-analysis).
- Which animals the redose sessions are.
- Whether a stack is scanned top to bottom: the analysis assumes plane 1 comes first.
- Which z-projection is used for the depth bands.
- How capillary segments were chosen for measurement: on purpose ones that run mostly sideways (in x-y), or every capillary visible in the band.
- Whether 0920M4 is light KX (its label, assumed for now) or deep KX (its file).

**CO2 timing, to confirm with Mike:**
- Should dilation onset be measured from the rise start (CO2 starts to arrive), or from when CO2 reaches its target level?
- 0831M2 got CO2 in two steps (~7%, then 10–13%). Keep it in the onset comparisons, or flag it?
- Is 9% an acceptable floor for "10% CO2"? Four sessions plateau at 9.5–9.9%. Redose 0930M6 sits at 13.4%: same question at the top.
- The gas goes off around when recovery imaging starts, not when the CO2 run ends, so the first recovery stack is usually still under CO2. Is that the intended protocol?

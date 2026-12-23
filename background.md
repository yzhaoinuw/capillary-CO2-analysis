# Experiment Background

What the experiment is, why it is done this way, and what the analysis does with it, in plain terms. It is for getting up to speed on the experimental and neuroscience side, and for explaining the project to others. Code and repo layout are in [`project_overview.md`](project_overview.md). It holds no results: the numbers are in [`results/`](results/), and the write-ups for Mike in [`reports/`](reports/), starting with the [data overview](reports/data_overview.md), which checks the data against this description.

Facts about *this* data set come from the data or from the imager (Qinwen Huang) and are marked as such. General neuroscience is textbook-level, not a literature review. Things nobody has told us yet are listed in the [data overview's questions](reports/data_overview.md#questions).

## The Project in One Minute

> Mice under ketamine/xylazine anesthesia breathe air with 10% CO2 for about 5 minutes. Before, during and after, a 2-photon microscope images the same small block of cortex every ~22 s, and the width of each capillary in it is measured. CO2 is a strong dilator of brain blood vessels, so the question is how individual capillaries respond: how many widen, how soon, by how much, how long it takes them to recover, and whether they narrow below baseline afterwards. Mike G. then wants to know how these responses depend on anesthesia depth and on the capillary's resting size. Control mice go through the same imaging without CO2, which shows how much capillaries drift on their own.

What the analysis does, in one breath: each capillary's diameter is divided by its own average over the 5-min baseline, so 1.10 means 10% wider than at rest. The CO2 sensor log says when CO2 actually arrived. Response features (onset, peak, recovery, later constriction) are measured on every capillary, and the same rules applied to control capillaries tell us how often noise alone would fake a response. Mice, not capillaries, are the unit for comparisons, because capillaries from the same mouse are not independent.

## The Biology

**Why CO2 widens brain vessels.** CO2 dissolves freely and crosses into brain tissue within seconds of reaching the blood, where it makes the fluid around vessels more acidic. Acid relaxes the smooth muscle that wraps arteries and arterioles, so they widen and blood flow rises. This is one of the strongest and most reliable vasodilator stimuli in the brain. Breathing extra CO2 (*hypercapnia*) is therefore a standard test of how responsive the brain's vessels are, called *cerebrovascular reactivity*, in both animals and people. Breathing rate also rises with CO2, as the body tries to blow it off.

**The vessel tree, from surface to depth.** Arteries run over the brain surface (pial arteries) and send *penetrating arterioles* straight down into the cortex. These branch into a dense mesh of *capillaries*, which drain into *venules* that rise back to the surface. Capillaries are where oxygen and glucose actually pass to the brain cells. In mice they are about 3–6 µm wide, about the width of one red blood cell, which has to squeeze through. On Mike's advice, vessels wider than 6 µm at baseline are treated as not capillaries and left out.

**Capillary order.** Capillaries are often numbered by how many branch points they are from the penetrating arteriole: 1st order branches straight off it, 2nd order off that, and so on. The data have an order field, and "unknown" means the order wasn't determined. Low-order capillaries next to the arteriole are often reported to respond more.

**Can capillaries dilate by themselves?** Capillaries have no smooth muscle. Instead, cells called *pericytes* sit on their walls, and whether pericytes actively widen capillaries, or capillaries just stretch passively when the arterioles upstream open, is an active research question. That is part of why per-capillary responses are interesting: a mix of fast, strong responders and non-responders would say something about how control is organized.

**Anesthesia: ketamine/xylazine (KX).** Ketamine blocks NMDA glutamate receptors. Xylazine is an α2-adrenergic agonist that lowers heart rate and blood pressure and can dampen vessel responses. Anesthesia type and depth are known to change how vessels respond, which is why Mike wants trends against depth.
- The sessions are labelled light KX, deep KX, and deep KX "with redose", which presumably means an extra dose during the session.
- How depth was set or checked isn't in the data. The `TotalAnesthesia` field is just body weight × 0.01, a dose volume, not a measure of depth.
- Heart and breathing rate are logged for every stack ([data overview](reports/data_overview.md#qinwens-sessions) for what they show).

**Controls.** Control sessions get the same three imaging runs but no CO2. Their second run is just a second baseline. Capillary diameters drift and fluctuate on their own, so the controls show how big a "response" can appear by chance. Per Qinwen, animals M3, M5, M7 and M8 are the controls under light KX. Under deep KX the roles changed: M7 and M8 got CO2, and M2 is a control (his answer, 2026-12-16).

## The Animals and the Preparation

- Each animal had surgery some weeks before imaging. This is most likely a *cranial window*, a small glass window replacing a piece of skull so the microscope can see the cortex. The data don't say.
- Per Qinwen, the same "Mx" in the light- and deep-KX files is the same animal, imaged under light KX first and deep KX later. So anesthesia depth may be tangled up with session order and time since surgery.
- Who the animals are, when they were imaged, and how many sessions have measured vessels: [data overview](reports/data_overview.md#qinwens-sessions).

## The Gas: What "10% CO2" Means

The mouse breathes a gas mix in which **10% of the gas, by volume, is CO2**. It is a concentration, not a purity or a fraction of some maximum. Room air has about 0.04% CO2, so this is roughly 250 times more. The data don't say what makes up the other 90%, or how the gas reaches the mouse (for example a nose cone).

**The sensor.** A CO2 sensor in the gas line logs the concentration. The valve times are not recorded anywhere, so **everything we know about when CO2 was on comes from this sensor.** What it shows: [data overview](reports/data_overview.md#the-co2-sensor). The four CO2 times the analysis reads off it (rise start, CO2 on, CO2 off, mostly cleared): [supplement](reports/feature_definitions.md#the-four-co2-times).

**Gas in the line is not CO2 in the blood.** The mouse's blood CO2, and then the tissue's, lag behind the inhaled gas, so capillaries start widening some tens of seconds after the gas arrives.

**The end of the CO2.** Per Qinwen, the nose cone is taken off when the CO2 recording ends, so the mouse breathes no more added CO2 from that moment — a good half-minute before the recovery recording starts. The sensor holds its plateau for another 13–52 s and then drains away over about a minute, which is the gas line emptying rather than the mouse's exposure; the figures stop the sensor trace where the cone comes off ([supplement](reports/feature_definitions.md#when-the-mouse-stops-breathing-co2)).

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
| 10:08 | recovery run starts; gas switched off and, per Qinwen, the nose cone taken off; **CO2 off** (last reading ≥ 9%) |
| 10:17 | first recovery stack still +10% |
| 11:01 | sensor below 1% (**CO2 mostly cleared**); median capillary back at baseline |
| 11–20 min | slightly below baseline (0.96–0.97), about the size of the drift in controls |

## The Analysis, Step by Step

1. **Diameter per capillary per stack:** Vasometrics' mean over its measuring lines.
2. **Relative diameter:** divided by that capillary's own mean over the 13 baseline stacks. 1.00 = at rest, 1.10 = 10% wider. Each capillary is its own reference, so capillaries of different sizes can be compared.
3. **Smoothing and the dilation line:** each capillary's trace is averaged over 3 stacks at a time, and the highest such average within its baseline is its *dilation line*. The capillary counts as dilated while its 3-stack average is above that line (Mike's rule, 2026-12-22). Its baseline standard deviation (SD), typically 2–3% of its diameter, is the older yardstick and is still used as a stricter check ([supplement](reports/feature_definitions.md#onset-above-every-baseline-average)).
4. **Response features**, following Mike's list, as fixed in the [supplement](reports/feature_definitions.md):
   - **Onset:** when its 3-stack average first rises above the dilation line, measured from the CO2 rise start.
   - **Peak:** how wide (the highest 3-stack average) and when.
   - **Recovery:** when its 3-stack average is back at or below the dilation line, measured from the start of the recovery recording (Qinwen's suggestion, 2026-12-22).
   - **Time dilated:** from onset to recovery.
   - **Undershoot:** how far and when it dips below rest afterwards.
5. **Controls as a check:** every rule is also run on the control capillaries, using the CO2 sessions' typical timing. How often a rule "finds" a response in controls is its false-positive rate.
6. **Constriction is compared with controls at the same time points**, because the dip after CO2 (a few %) is about as large as control drift.
7. **Mice are the unit:** capillaries are summarized per mouse first. With 3–6 mice per group ([data overview](reports/data_overview.md#summary)), group comparisons are still thin.

### Drift, and Why We Don't Detrend

Capillaries drift slowly on their own. A common fix in other kinds of recording is to *detrend*, that is, to fit a slow trend and subtract it. That works when the drift is steady and well measured, as when a dye slowly fades. It is common in fMRI, fiber photometry and calcium imaging. In vessel-diameter studies with a single CO2 period, the usual approach is instead to divide by the pre-CO2 baseline, as here, and to compare with controls imaged at the same times.

We checked whether detrending would help with this data. It doesn't: the baseline noise is mostly random scatter, and subtracting each capillary's own trend raises the false alarms in controls. So drift is handled with controls: CO2 capillaries are compared with control capillaries at the same time points ([supplement](reports/feature_definitions.md#drift-and-why-we-dont-detrend)).

## Words That Mean Different Things Here

- **Run / dataset:** one of the three recordings in a session (baseline, CO2, recovery). "Dataset" is the data's name for it.
- **Stack / row:** one 3-D pass = one time point. A row of the diameter table is one stack, but a horizontal strip in a heatmap is one capillary.
- **Line:** a Vasometrics measuring line across a vessel (`Line1…LineN`), drawn in the x-y plane of the flattened image. In the figures, "lines" are the vertical time markers.
- **Depth:** the bottom of a capillary's depth band, in µm. "Deep" / "light" refer to anesthesia, not imaging depth.
- **CO2 on / off:** first / last sensor reading ≥ 9%, not when the valve was switched (that isn't recorded).
- **Dilation line:** the highest 3-stack average within a capillary's own baseline; it decides whether and when the capillary is dilated.
- **Baseline:** the 13 stacks of run 1, per capillary.

## What We Don't Know Yet

Open questions about the experiment and the data are listed once, in the [data overview](reports/data_overview.md#questions). The questions about the CO2 times are in the [supplement](reports/feature_definitions.md#questions).

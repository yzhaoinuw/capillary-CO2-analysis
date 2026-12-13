# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-12-13

### Correlations that need no times, and a tidy-up of reports/ (claude-opus-5, effort low)

- Requests (user): run the slice of Mike's correlation goal that needs neither the missing times nor pooling; show him the imager report first so he sees the problem. Then: date at the end of report names, archive the superseded response report, and settle on four living reports (measurements, feature definitions, imager comparison, correlations) that get updated in place rather than reissued with a new date.
- `correlations.py`: peak size and undershoot size against baseline diameter, depth and bodyweight, each imager fitted separately. Nothing is established, and the imagers do not contradict each other (shared-slope p = 0.08-0.33 for five of six). Reported as untested rather than refuted: 4-6 animals per imager cannot detect an effect this size.
- Two first-pass results were significant and both were artefacts; the fixes are now the method. Bodyweight is one number per animal, so fitting 55 capillaries against 6 mice gave p < 0.001 where the animals alone give p = 0.20: animal-level covariates are now tested over animals, with an exact permutation p (scipy's asymptotic Spearman returns p = 0 for a perfect ordering of 4 points, whose true p is 0.083). Stella's depth is her session, since each of her sessions is one band: vessel-level covariates are now centred within the animal, and every slope reports how many animals inform it, which exposed that her depth slope rests on one mouse imaged at two bands.
- Also archived `other_imagers_and_updates_2026-12-10.md`, which fits none of the four purposes. Its three still-open questions (Stella's 236 labelled "Only Baseline" with CO2 rows, animal identity across imagers, whether Yingshan's mostly-"vein" flags are real) were carried into the current reports first, so nothing was lost.
- `reports/README.md` records the one-report-per-purpose rule, since the next data drop should land in an existing report. The live reports' names carry no date at all (the user's call, after I pointed out a name date goes stale when a report is edited in place): git and this log hold the history, and each report's first line says when it was last revised. Archived reports keep their date, being frozen snapshots that could otherwise collide. The measurements report was retitled from "updated data: all deep-KX sessions..." for the same reason.
- Verification:
  - `python correlations.py`; every number in the report checked against `results/correlations_summary.txt`; the figure looked at
  - all five scripts rerun after the renames; `python -m pytest -q tests`: 18 passed (new: exact Spearman, within-animal centring); `black -l 110 --check *.py tests`
  - every Markdown link in the repo resolved by script after the renames (0 broken)
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Imager comparison, first pass; Mike's ppt read (claude-opus-5-5, effort low)

- Request (user): read Mike's ppt (now in the project root, git-ignored) and start the imager comparison.
- The ppt confirmed the data layout and added: branch order and depth per vessel (`Vessel.Artery/ArteryOrder/...`), the metadata fields to sort by at the end, and that Stella's and Yingshan's CO2 label is a manual annotation with no sensor and no ECG/RESP. Its slides 5 and 6 are hand-drawn mock-ups of the two figures Mike wants; `imagers.py` reproduces both with real data. LibreOffice wouldn't run headless here, so the ppt was read from its XML and media.
- Groups from each session's own metadata (Mike's slide 6: Baseline / Light KX / Deep KX / Deep KX redosed), Dura On only. 15 of 48 sessions are left out, 11 of them Stella's and Yingshan's: Dura "Unknown" (4) and "No Anesthesia" (7). Both are report questions rather than our call to fix.
- Compared only what needs no seconds (peak size, share responding, baseline noise): their stack interval is still unknown. Their rows get an assumed 30-s interval purely to size the windows after CO2; no time computed from it is reported.
- Light KX, the only group all three imagers have: Qinwen's peaks run 6-8 points above Stella's and Yingshan's (p = 0.03, 0.005, capillaries nested in animals). Reported as weak: 4-6 animals each, and the within-imager spread is wider than the gap. Sampling rate and depth were tested and don't explain it (Qinwen at half her rate still peaks +14%; depth adds nothing). Strain, age, sex, microscope and CO2 arrival time all vary with the imager and can't be separated.
- Mapped what the correlation step can do before any answers arrive (the user asked whether the missing times block it): times block 5 of the 7 features in seconds, but those 5 can still be counted in stacks within one imager. Two other limits matter more and are not about timing: sex, age and anesthesia barely vary within an imager (Qinwen's and Stella's animals are all female, Qinwen's span 74-99 days, Stella has only light KX), so they are testable only by pooling; and the artery/vein annotation exists only in Yingshan's data (Qinwen 24 of 537 vessels, Stella 0 of 116), with branch order on ~44 vessels in total. Peak size and undershoot size against baseline diameter, depth and bodyweight need neither times nor pooling, so that is the recommended first slice.
- My recommendation to Mike is not to pool yet, and when pooling to put the imager in the model as a random effect rather than assume it away.
- Found: 4 of Yingshan's 263 vessel tables have headers shifted against the data, so the `Mean` column holds frame numbers or the SD. One would have scored as a 4.4x dilation. `mean_column` now finds the mean by content and the summary lists the four files. The error is in the source `.mat`, so it is a question for Yingshan, not a fix on our side.
- Also found: 6 of their CO2 sessions are still 8-17% above baseline at the end of the recording, which none of Qinwen's are. Until that is explained, those sessions have no usable recovery or undershoot.
- Searched every field of the `.mat` files for a timestamp after the user asked (not only what `export_mat` reads): there is none for Stella and Yingshan. `ReadTables` is the string "NA" in all 18 of their sessions, their vessel tables have no time column, and the metadata gives only the date and the hour. Two indirect clues went into the report: Stella's folder names state a 5/5/10-min protocol (one session's row counts fit it exactly, at 30 s per row; the others don't, which matches the sessions that never recover), and Yingshan's vessel folders name the depth band, like Qinwen's ROI folders.
- The 4 shifted tables are two different faults, both identifiable because the mean must equal the average of the row's line measurements (it matches to 0.0006 um, against far larger mismatches elsewhere): 3 have one index column too many (Stella's layout with Yingshan's headers), 1 is missing the index column.
- Verification:
  - `python imagers.py`; every number in the report checked against `results/imagers_summary.txt`; both figures looked at
  - `python -m pytest -q tests`: 16 passed (new: shifted-header detection, depth band middle, group assignment); `black -l 110 --check capillary_co2.py features.py feature_definitions.py imagers.py tests`
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Feature definitions fixed in a short supplement; Mike's new request recorded (claude-opus-5-5, effort low)

- Request (user): rewrite the 2026-12-09 feature-definitions draft as a much simpler supplement. It should only justify the definitions we choose where they differ from Mike's. Later analyses use those definitions with a quick reference to it and don't carry the comparisons. Mike's new request (imager comparison, then 7 features against 7 covariates) came in at the same time and is the next step. The user found the old draft confusing: its figures had been regenerated on the newer data but its text hadn't, and its normalization argument (z peak tracks noise, r = −0.54) no longer held at n = 262 (−0.22, with relative +0.39).
- Chosen, on Qinwen's data, with controls as the false-alarm check: onset and recovery need 2 stacks in a row; peak and undershoot are extremes of a 3-stack running mean of relative diameter; z only for whether and when. Rules count stacks, not seconds, so they carry over to the other imagers' slower sampling.
- 3-stack average over Mike's raw maximum: in control capillaries the raw "peak" grows with noise (+1.9% → +12%, quietest to noisiest third); averaging halves it. Baseline noise differs by imager (Qinwen 3.1%, Stella 2.5%, Yingshan 2.6%), which also rules out z for sizes in an imager comparison.
- Undershoot is new (Mike gave no per-vessel definition): the lowest 3-stack mean in the 10 min after CO2 off. Controls get about the same values, and a −2 SD crossing rule fires in 45% of light-KX controls. So it's kept because Mike asked for it, but it must always be read against controls at the same times.
- The model fit is dropped (nobody asked for it; 2 in a row has a similar false-alarm rate). `features.py` is left unchanged because the 2026-12-11 report, due Monday, quotes its fitted onsets and uses two of its figures. New code is `feature_definitions.py`; `features.py` gets rebuilt on it once that report is superseded.
- The old draft was removed (it's in git history) rather than kept with a "superseded" note.
- Mike's ppt (imaging and data organization) was mentioned but isn't in the repo yet.
- Verification:
  - `python feature_definitions.py`; every number in the report checked against `results/feature_definitions.txt`; the example figure looked at
  - `python -m pytest -q tests`: 14 passed (new: the chosen features on a synthetic vessel); `black -l 110 --check capillary_co2.py features.py feature_definitions.py tests`
  - `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-12

### Trace lines stop at run breaks; four colour-coded CO2 times; report appendices (claude-opus-5-5, effort low)

- Request (user): (0) in Figure 1, don't connect the diameter traces across the breaks between imaging runs, since nothing is imaged there (the CO2 sensor does keep logging through them). (1) Start the CO2 axis at the bottom of the panel, with a thinner, more transparent sensor line. (2) No CO2 axis for controls. (3) Revisit CO2 on/off: add a "back to room air" time on the fall, with one colour for the rise and one for the fall, dashed for the outer times and solid for the 9% ones. (4) Move assumptions and method out of the results into an appendix at the end of the reports.
- Checked: Mike has defined no CO2 times; all of them are the user's choices.
- The fourth time, "CO2 mostly cleared" = first reading < 1% after the last reading ≥ 9% (`CO2_CLEAR_PCT`, `co2_clear_s`), on my recommendation, which the user accepted over the 0.1% that would mirror the rise start. Reasons, from all 12 sessions with a 9% period: the fall starts 0–4 s before the last ≥ 9% reading (8 s in 0930M6), so CO2 off already stands in for the valve going off. The decay then has a long tail (< 1% at 46–58 s, < 0.2% at ~140 s, < 0.1% at 190–234 s, ~0.05% at 5–6 min). On the way down a 0.1% cut-off is arbitrary (0.1 vs. 0.2% moves it by ~70 s), and it lands minutes after the capillaries have recovered. The new time is drawn only; no feature uses it.
- `washout_s` is now `co2_clear_s − co2_off_s` (was: back within 10% of the baseline-to-plateau step, which is ~1% too). Values moved by 0–6 s; no other number changed.
- Colours: orange (rise) and violet (fall) from the reference palette, kept apart from the blue sensor; alpha 0.75. The palette validator script didn't run here (it printed nothing), so I relied on the line style and the rise/fall position as secondary cues.
- Heatmaps already showed the breaks as blank columns; only the traces needed the change. The group traces (Figure 3) average mice whose breaks fall at different times, so they stay continuous.
- Reports (the user's choice: both): 12-11 moves "Assumptions" and "How the response rules came about" to an appendix. 12-09 moves its update notes, "Data and method" and "Data issues" there. Questions, Qinwen's answers and the next steps stay in the main text, after the results. Heading text is unchanged, so anchor links still work. Each report gets a 2026-12-12 update note (figures only).
- Verification:
  - `python -m pytest -q tests`: 13 passed (new: the below-1% time on an exponential decay)
  - `black -l 110 --check capillary_co2.py features.py tests`
  - `python capillary_co2.py`, `python features.py`: `summary.txt` changes only in the CO2 timing table (new `co2_clear_s`, `washout_s` +0–6 s); `features_summary.txt` unchanged. Trace and sensor figures looked at.
  - `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-11

### Deep KX complete: analysis under working assumptions (claude-opus-5-5, effort low)

- Request (user): Qinwen filled in the deep-KX file. Confirm that every deep-KX session has diameters, then run the analysis for a Monday meeting, assuming the most sensible answer to each open question and writing it down. Redose and light KX: not a focus now.
- Data: `Qh_deep KX_.mat` changed 2026-12-11 16:06; all 9 sessions have vessels (7 new), 52 rows each, no gaps. 0920M1/M2, the sensor logs, `_cycles` and the metadata are byte-identical to the old export.
- The user's rules: M7/M8 count as CO2 if the sensor looks normal *and* the capillaries respond, otherwise control; 0920M4 follows its "Light KX" label.
  - 0921M7: both checks pass, so CO2.
  - 0921M8: the sensor is normal, but only 24% of its capillaries respond (+2–3%, time-locked to the gas). I kept it as CO2 and told the user, because assigning a group by its response is circular. Breathing rate didn't help: it moves both ways in clear CO2 sessions.
  - 0920M2 stays a control: no sensor, no response.
  - 0920M4 → light (`SESSION_ANES`).
- Also decided:
  - 0921M6's gas rose 46 s before its CO2 run (in the break; the baseline is clean): onsets masked in the per-mouse medians and latencies (`ONSET_NOT_IMAGED`); peak and recovery kept.
  - 0921M8's single-number band folders are read as band middles (`band_center`).
  - The constriction model and the group-trace SEM now cover deep KX as well, since it has 5 vs. 3 mice.
  - The fit's starting peak is clipped to the bound: 0921M7 v4 reaches 3× baseline, a sustained widening flagged for Qinwen.
- Found: control drift goes in opposite directions. During the CO2 window the deep-KX controls sit 0–2% above baseline (0920M2 and 0921M5 end ~3% above), while light-KX controls sit 1–2% below. So 14% of deep-KX control capillaries pass the 2-in-a-row rule (light 4%); the 3-SD sustained rule still gives 0%. The deep-KX constriction comparison inherits the upward drift; the light-KX one, the downward drift.
- The updated-data report gets a section on where each response rule came from (the user's request): Mike's z ≥ 2 onset, within-2-SD recovery, peak and matched-time constriction; the paper's fitted onset; and our additions (2 in a row, the fit's 2-SD acceptance, the 3-SD × 3-stack sustained dilation and undershoot from the first look). It adds a question on which scale to keep.
- Report names (the user's call): `2026-12-09_data_overview.md` → `reports/archived/capillary_diam_response_2026-12-09.md`, because it is the analysis the project was asked for, not an overview. The new report is the same analysis with more data, so it gets the same name plus `_updated_data`. Links across the repo are updated.
- New `reports/capillary_diam_response.md`: the results, an assumptions table with the effect of each being wrong, caveats, and 6 questions. The update notes in the older reports point to it.
- Verification:
  - `python -m pytest -q tests`: 12 passed (new: the anesthesia override and the onset mask; single-number band folders)
  - `black -l 110 --check capillary_co2.py features.py tests`
  - `matlab -batch "export_mat"`, then `python capillary_co2.py` and `python features.py`. Summaries changed only through the new sessions and the regrouping of 0920M4. Trace, group-trace and constriction figures looked at.
  - report numbers checked against `mouse_summary.csv`, `vessel_features.csv` and `features_summary.txt`
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Sensor on a second axis in the traces; clean heatmaps; CO2 timing report folded into the background doc (claude-opus-5-5, effort low)

- Request (user), from reading the data overview: (1) in the traces, put the CO2 curve in the same panel as the diameters, above them, on a right-hand axis. The separate strip was a miscommunication. (2) Drop the CO2 sensor figure (old Figure 2) from the report, since Figure 1 now covers it. (3) Heatmaps: either drop the strip and keep only a line, or keep the strip and clear all markings from the heatmap, because the grey breaks and lines cover it. (4) Is `reports/2026-12-11_co2_timing.md` really a report? It explains the setup rather than reporting results.
- Traces: diameter on the left axis in the lower ~65% of each panel, sensor (0–15%) on a blue right axis in the top ~30%. The median is now black, since blue is the sensor. This reverses the previous session's choice of separate strips over a dual axis.
- Heatmaps: the user offered two options. I kept the strip with the sensor, the three lines and the grey breaks, and removed everything from the heatmap itself: the timing stays readable, and nothing covers the data. The breaks are blank (unimaged) columns.
- `co2_sensor.png` is out of the report but still made, because it is the only figure with the 7 sessions that have no diameter data yet, plus the excluded 0903M9. `experiment_background.md` links to it.
- CO2 timing report deleted, as the user suggested: it was setup explanation, mostly already in `experiment_background.md`. Moved what was only in the report: the rise start's robustness to the cut-off, the 0831M2 example, the old halfway reference, and the 4 questions for Mike. The questions are now under "What We Don't Know Yet", their only copy. The onset shift (37 → 53 s, 22 → 33 s) was already in the older reports' update notes. The per-session table is in `results/co2_timing.csv`. Links in `AGENTS.md`, `README.md`, `project_overview.md`, the reports and `next_steps.md` now point to the background doc.
- Verification:
  - `python -m pytest -q tests`: 11 passed
  - `black -l 110 --check capillary_co2.py features.py tests`
  - `python capillary_co2.py`: `results/summary.txt` unchanged; trace and heatmap figures looked at
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Experiment background doc; CO2 timing report (claude-opus-5-5, effort low)

- Request (user): spell out the new CO2 start definition in a report, and move the background from `project_overview.md` into its own doc. Its purpose: cover the user's blind spots on the experiment and the neuroscience, so they can explain the experiment and the analysis to others.
- New `experiment_background.md`, written for the user: a one-minute version of the project, the biology (CO2 vasodilation, the vessel tree, capillary order, pericytes, KX anesthesia, controls), animals and preparation, the gas and sensor, the microscope and Vasometrics, a worked session timeline, the analysis step by step, overloaded terms, and open questions. It keeps facts from the data or the imager apart from textbook background, and lists unknowns (dye, gas delivery, window/dura, depth setting, projection type) rather than guessing. `project_overview.md` keeps a short "Data Conventions" section for code navigation and links there. `AGENTS.md`'s doc map lists it.
- New `reports/2026-12-11_co2_timing.md` for Mike: the three CO2 times and why, a per-session sensor table, what changed in the onsets, and 4 questions (rise start vs. target level as the onset reference, 0831M2's stepped CO2, 9% floor / 13.4% top, gas off at recovery start). The update notes in the older reports now link to it.
- Facts checked against the data while writing: 20 sessions, all female wild type; surgery 2–7 weeks before imaging; heart rate ~190–210/min in every anesthesia group (light vs. deep barely differ); ImageSession is mostly 1 for light KX and 2–3 for deep KX.
- Verification (no code changed):
  - `~/.local/venvs/treaty/bin/treaty validate .`
  - the report's per-session table checked against `results/co2_timing.csv`

### CO2 rise start for dilation onset; sensor strips above the diameter plots (claude-opus-5-5, effort low)

- Request (user): dilation onset matters, so put the CO2 sensor above the diameter plots and also mark an earlier CO2 onset, "a continued rise from CO2 baseline", in addition to the ~10% period.
- Decision: CO2 rise start = the first reading of the unbroken run ≥ 0.1% that leads to 9% (`CO2_RISE_PCT`). Room air reads 0.04% (never > 0.051%, SD ~0.002%), and the sensor jumps 0.045 → 0.064 → 0.127% in 2 s. So any threshold from 0.1 to 0.2% gives the same time within ~1 s, and the result is an observed time, not a fitted one. "Unbroken" means a brief blip earlier doesn't count, and a shelf (0831M2 at ~7%) stays part of the climb. The rise start falls −1 to +5 s from the CO2 run start (0921M6: −46 s).
- Dilation onsets (threshold and fitted; `features.py`, and `latency_table`) are now timed and searched from the rise start; the fit's input runs from rise start to CO2 off. Peak and recovery stay relative to the end of the ~10% period. This removes the truncation noted in the previous session: only 8% of CO2 vessels now cross in the first stack after the reference. Medians over responding vessels: threshold onset 37 → 53 s, fitted 22 → 33 s, against the old halfway reference (~18 s later than the rise start). Detection rates are unchanged.
- Figures: a strip above each mouse in the heatmaps and traces (gridspec rows, rather than a dual y-axis, so % and relative diameter don't share an axis). Dotted line = rise start; solid / dashed = the ~10% period. Controls' strips say there is no sensor log; no pseudo times are drawn. The group traces and example fits are aligned to the rise start.
- Found: the sensor logs 2 readings per second with time stamps at 1-s resolution, so pairs share a time. Don't drop duplicate `t_s` rows; that loses half the samples and moved the 9% time by 1 s.
- Verification:
  - `python -m pytest -q tests`: 11 passed (new: the unbroken-climb rise start with a blip and a 7% shelf)
  - `black -l 110 --check capillary_co2.py features.py tests`
  - `python capillary_co2.py`, `python features.py`: diffs in the timing table (new `co2_rise_s`, `rise_to_9_s`, `rise_after_ds2_start_s`), the latencies (`onset_after_rise_s`) and the onset/fit features. Heatmap, traces, sensor and group-trace figures looked at.
  - `~/.local/venvs/treaty/bin/treaty validate .`

### CO2 times = the ~10% period; run breaks in the figures; experiment background (claude-opus-5-5, effort low)

- Request (user): stop deriving a "CO2 on" time. Use when CO2 is near 10%, with a 9–11% margin so sessions peaking just under 10% count, plus a footnote. Mark run starts subtly and the CO2 time prominently. Write the experiment background (runs, breaks, gas timing, what 10% means, z-stacks, depth bands, the meanings of "line") into `project_overview.md`.
- Decision: CO2 on/off = first / last sensor reading ≥ 9% (`CO2_LO_PCT`). The 11% upper bound only triggers a note, because 3 sessions plateau or peak above it (0920M4 11.3%, 0930M6 13.4%, 0831M2 overshoot to 13%), and excluding them wasn't asked for. "Off" as the last ≥ 9% reading was my symmetric choice; the user asked only about "on". The halfway crossings, the dotted 10% line and `reach_target_s` are gone.
- Notes go in the `co2_timing.csv` `note` column and the heatmap panel titles: peak < 10%, plateau outside 9–11%, or a 1%→9% rise over 60 s (normal is 19–38 s; 0831M2 takes 88 s because it sat at ~7% first). 0930M4 never reaches 9% and has no CO2 times (no vessel data, so no effect on features).
- Consequence to watch: vessels often start dilating while the sensor is still rising, before 9%. The threshold onsets are searched only from the 9% time on, so they are truncated at 0 (0831M2: median onset 12 s, was 44 s). The fitted onset can go negative. Left as is; raise with Mike if onset matters.
- Figures: the breaks between runs are grey columns (heatmaps: empty cells; traces: bands). Bold solid/dashed lines mark the ~10% period. Run boundaries are no longer drawn as lines. The traces shade the ~10% period, not run 2. The sensor figure is zoomed to the imaging window: two logs run to 45 and 200 min.
- Run structure checked across all 20 sessions: breaks of 6–86 s (1→2) and 15–68 s (2→3); stacks within a run ~2.15 s apart. The gas goes on 3–8 s before the sensor moves after the CO2 run starts (0921M6: 43 s before the run) and off around the recovery run start (−25 to +16 s).
- The dated reports keep their numbers, with an update note at the top. Detection rates and the matched-time constriction conclusions are unchanged (light-KX 0–2 min difference 0.074 → 0.087, as off is now ~10 s earlier).
- Verification:
  - `python -m pytest -q tests`: 10 passed (new: the 9% period, the just-under-10% note, never at 9%, heatmap break columns)
  - `black -l 110 --check capillary_co2.py features.py tests`
  - `python capillary_co2.py`, `python features.py`: `summary.txt` / `features_summary.txt` diffs only in the CO2 timing table, latencies, onset/peak/recovery medians, small detection-rate and constriction shifts. Heatmap, traces and sensor figures looked at.
  - `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-10

### Other imagers' data, 6 µm cut-off, 10% CO2 line (claude-opus-5-5, effort low)

- Requests (from Mike and Qinwen, via the user): compare the 6 new `.mat` files from the other imagers (Stella, Yingshan) with Qinwen's; use 6 µm as the capillary cut-off; mark when CO2 reaches 10% in the heatmaps. The user also made the GitHub repo public with Mike's OK, and `AGENTS.md` now says so.
- New files compared, not analysed: they have no `ReadTables` (no frame clock, sensor log, HR/RESP or imaging settings), only an Air/CO2_10 label per row. Times can't be put in seconds, so folding them into `capillary_co2.py` waits on Mike's answer about timing. The report's comparison came from a one-off script on the export, not repo code.
- `export_mat` now takes file patterns and defaults to `Qh_*.mat`. Otherwise a plain rerun would pull the new files into `data/export/` and break the main analysis. It also records the imager and skips sessions without timing tables. Qinwen's re-export is byte-identical except for the new `imager` column in `_mice.csv`.
- 10% line = the first sensor sample ≥ 10% (`reach_target_s`). The sensor is clean at 1 Hz: a 5-sample median gives the same times. Two CO2 sessions in the heatmap peak at 9.7% and 9.9%, so they get no line and a title note, rather than a made-up crossing. A plateau-based fallback is left for Mike to decide.
- The heatmap's solid and dashed lines are still the CO2 run boundaries, not the sensor's on/off. They were left unchanged because the request treated them as CO2 start/end. The new report points out the difference and offers to switch.
- 6 µm: 28 of 294 vessels out (was 12). The group fractions and all of the feature report's conclusions hold. The 2026-12-09 reports keep their 8 µm numbers, with an update note at the top, instead of being rewritten.
- Verification:
  - `matlab -batch "export_mat"` (Qinwen's export compared with a copy of the previous one: only `_mice.csv` differs) and the `export_others` call from the report header
  - `python -m pytest -q tests`: 8 passed (new: the 10% time, and the case where 10% is never reached); `black -l 110 --check capillary_co2.py features.py tests`
  - `python capillary_co2.py`, `python features.py`: the diffs of `summary.txt` and `features_summary.txt` change only through the 6 µm cut and the new timing columns. The heatmap was looked at.
  - `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-09

### First pass at the response features (claude-opus-5-5, effort low)

- Mike answered the definitions question: onset at z ≥ 2, peak = maximum, recovery = back within 2 SD, time dilated in z, constriction vs. controls at matched times, and compare relative vs. z-score. He pointed to Nature Comms 2024 (doi 10.1038/s41467-024-49698-9: per-vessel model fit, onset = 10% of the fitted peak). The user passed this on without a specific ask; I implemented a first pass so the definitions could be judged on our data before the next call.
- New `features.py` instead of growing `capillary_co2.py`: the overview script stays as-is, and the features import its loading and exclusions.
- Each of Mike's definitions is applied as stated, plus one stricter variant where needed. Controls get pseudo CO2 times (run boundaries + median sensor offsets), so each definition gets a false-positive rate. That rate is what argues against the single-stack z ≥ 2 onset: 20% of light-KX and 55% of deep-KX control vessels fire, vs. 3%/18% for 2 in a row and 5–7% for the fit.
- Model: delayed exponential rise during CO2, with the same delay and exponential decay after CO2 off. Four parameters per vessel; the fit is accepted if its peak is ≥ 2 baseline SDs. Chosen as the simplest shape that matches the average traces. It ignores undershoot on purpose, since constriction is tested separately.
- Vessels are timed at their depth band within the stack (from the ROI path), not at the stack midpoint. That recovers up to ±8 s, which matters for onsets at 22-s sampling.
- Normalization finding: the z-score peak tracks baseline noise (Spearman −0.54), so the report recommends relative diameter for size and diameter trends, and z for detection and timing.
- Constriction at matched times (light KX, mixed model with a mouse intercept, 2-min bins): no difference from 2 to 10 min after CO2 off. Deep KX (1 vs. 1) is not tested.
- Also fixed stale docs from the previous session: `project_overview.md` still named `EXCLUDE_FROM_S`, and the README still said 35–89% of vessels.
- Verification:
  - `python -m pytest -q tests`: 7 passed (new: run detection, band parsing, the fit recovering a synthetic response); `black -l 110 --check capillary_co2.py features.py tests`
  - `python features.py` (~25 s); report numbers checked against `results/features_summary.txt` and `vessel_features.csv`; figures looked at
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Applied the imager's answers (claude-opus-5-5, effort low)

- Qinwen Huang (imager) answered 6 of the report's questions, by message via the user. Answers and follow-ups were added to the report rather than written up separately, so its numbers stay in line with `results/`.
- 0903M9 is now excluded entirely, not just after 1040 s. Qinwen recommended it as the only mouse that woke. Its dip (0.91), the deepest, was the strongest constriction case. Without it, the light-KX undershoot rate is 18% CO2 vs. 14% control, so constriction is still not shown.
- Vessels over 8 µm at baseline are left out of all tables and figures except `vessel_summary.csv` (12 vessels; Qinwen: not capillaries). The 8 µm cut stays until he gives diameter-group cut-offs.
- CO2 vs. control is still decided per session (metadata and sensor), not from Qinwen's animal list (M3/M5/M7/M8 = control). The list matches light KX but not deep KX: deep M7 and M8 have real ~10% CO2 sensor plateaus, and M2 is "Only Baseline". The sensor is direct evidence, so the code keeps the session-based label and lists the mismatches (`control_check`). The mismatch is follow-up question 1, because it decides whether 0920M2 is a deep control.
- Sensor-based CO2 timing kept: Qinwen says sensor and imaging start within 2–3 s, well under a stack (~22 s).
- Verification:
  - `python -m pytest -q tests`: 5 passed; `black -l 110 --check capillary_co2.py tests`
  - `python capillary_co2.py`: summary changes only by the 0903M9 and > 8 µm exclusions and the new mismatch block; report numbers re-checked against it
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Repo created from the first data exploration (claude-opus-5-5, effort low)

- Request (Mike G., by email via the user): relative capillary diameter features under CO2, then trends against anesthesia depth and baseline diameter. The user asked for an overview first (n, duration, sampling, CO2 timing, two levels?, post-CO2 constriction?, flags, questions), then for this repo, modelled on `ne-sleep-state-analysis` (same treaty answers, v0.11.1).
- Read with MATLAB, not scipy: the `.mat` files hold MATLAB `table` objects. Chose a MATLAB export to CSV plus Python analysis, so the analysis reuses the lab's Python env. Exports stay out of git.
- Found that only 11 of 20 sessions have vessel data. "Only Baseline" sessions are treated as no-CO2 controls, based on run folder names and the absence of any dilation. This is not confirmed for 0831M3 and 0902M7.
- CO2 timing taken from the raw sensor log (halfway crossings), because CO2 starts ~17 s into the CO2 run and stops 27–65 s after it. Checked the time base: averaging the sensor over each stack's frame clock reproduces Mike's `SensorMean` (mean abs. difference ≤ 0.004%), while shifts of ±10 s do not (≥ 0.07%). `TiffDataset.startTime` is consistently ~20 s after the first frame and is left as a question for Mike.
- Exclusions: 6 vessels of 20260901M4 (51 rows for 52 stacks, so they can't be timed); 20260903M9 after 1040 s (woke up, median vessel jumps from ~4 to ~10 µm).
- Noise yardstick: each vessel's own baseline SD (median CV 3%). "Dilates"/"undershoot" = beyond 3 SD for 3 consecutive stacks. Zero control vessels dilate (0/143), so the rule is specific. The undershoot rate (24% CO2 vs. 13% control vessels, light KX) is not yet tested against control drift.
- GitHub remote `origin` created **private** at `yzhaoinuw/capillary-CO2-analysis`. The user first asked for public, then chose private: the figures, per-vessel results and report expose Mike's unpublished data, and he hasn't been asked. It can be flipped to public later.
- Report `reports/archived/capillary_diam_response_2026-12-09.md`, following the sibling repos' style. Numbers in it were checked against `results/` after regeneration; four first-draft statements (timing counts, exposure length, flag counts) were corrected.
- Verification:
  - `matlab -batch "export_mat"`: output identical to the exploration exports
  - `python capillary_co2.py`: summary numbers match the exploration
  - `python -m pytest -q tests`: 4 passed; `black -l 110 --check capillary_co2.py tests`
  - `~/.local/venvs/treaty/bin/treaty validate .`

<!--
Each session entry follows this shape:

## YYYY-MM-DD

### Short title for what was done (model + version, effort/thinking mode, token budget if known)

- bullet describing what was added or changed
- another bullet — keep them high-level and user/agent-facing, not implementation play-by-play
- if relevant, intended profiling signal or measurement:
  - what to look for in logs / output
  - what numbers were observed
- Verification:
  - the exact command(s) that were actually run
  - what passed / what was confirmed

Model / effort / token info goes in the parentheses after the `###` title when available from the system. Use whatever the model or interface actually reports — do not estimate or hallucinate. Omit any field that the interface does not surface.

- **Model**: the version string the interface reports (e.g. `grok-4.3`, `gpt-4o`, `claude-opus-4-7`).
- **Effort / thinking mode**: the effort knob the interface reports (e.g. `high`, `low`, `extended thinking`). Omit if no such knob exists or its setting is not surfaced.
- **Token budget**: **output tokens for the session** (output + thinking/reasoning tokens for models that report them separately, e.g. Claude with extended thinking). This is the cleanest cross-agent proxy for "amount produced." Omit if the interface does not surface a count.

Purely human-driven work can use `(human)`. Mixed human + agent sessions can combine them, e.g. `(human + grok-4.3, high)`.

Keep the parenthetical compact. Examples:
- `(grok-4.3, high, ~18k out)`
- `(gpt-4o, high, ~22k out)`
- `(claude-opus-4-7, extended thinking, ~30k out)`
- `(grok-4.3, low)`

Newest entry goes on top. If the session did multiple distinct pieces of work, use multiple `###` subsections under one `##` date header.
-->

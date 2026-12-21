# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-12-21

### Capillary report rerun with the fixed definitions; first-pass version archived (claude-opus-5-5, effort low)

- The user asked to settle the two open points from the restructure. Decision (mine, within "address both"): rerun the capillary report rather than archive it, since its question (light vs. deep KX) is current and answered nowhere else. The first-pass version is frozen as `reports/archived/capillary_diam_response_2026-12-21.md` (links adjusted for `archived/`); `features.py` stays for it.
- New `light_deep.py` (→ `results/light_deep_summary.txt`, `figures/light_deep_*`): per-mouse fixed features (`feature_definitions.mouse_medians`), group medians and Mann-Whitney over mice, the M1/M4/M6 pairs, group-trace maxima, peak vs. baseline Spearman, and `features.py`'s constriction (definition-independent; numbers identical). `features.py`'s two plot functions take `fig_name` (a loop variable called `name` shadowed my first attempt and wrote `control.png`).
- What changed in the conclusions: onset is no longer "the same in both" (first pass, fitted: 25 s both); with the fixed rule it is 64 s light vs. 92 s deep (5 mice; 0921M8 204 s). Peak +15.7% vs. +10.7% (all capillaries, 3-stack average; first pass +20/+18% over responders, by the maximum); recovery 63 vs. 41 s; share responding unchanged (89.5% vs. 71.4%). New: mouse-level Mann-Whitney, nothing below p = 0.19 (floor 0.0095). Same three animals all lower under deep KX; sustained dilation is gone (not a fixed feature), share responding replaces it in that table. Peak vs. baseline diameter r = 0.14 (p = 0.03, capillary level; the correlations report's nested model shows no slope).
- Mike's 2026-12-16 onset objection is now a question in the supplement (question 5) and a caveat in the report's status line, since the fixed onset is the rule he found late.
- The data overview's unsourced "fitted onset ~33 s, first clear crossing ~53 s" became a link to the capillary report's onsets (an analysis result, not data); its question 14 no longer cites an onset time.
- The user asked how the fitted onset works and why constriction is judged against controls. Both are now written down: the supplement's appendix explains the fit (curve, fitted numbers, 10% onset, 2-SD acceptance, why dropped) with the first-pass example-fits figure; the capillary report's appendix shows deep KX against baseline vs. against controls per bin, and its summary no longer says "about half of the gap is the controls drifting upward" without saying against what.
- Constriction is now judged by the control range, the user's call: subtracting the control average (first-pass mixed model per bin) didn't make sense to them, while "does the CO2 mouse leave the range controls drift over" does. `light_deep.py` plots each mouse per 2-min bin after CO2 off against the control band and counts CO2 mice outside it, with Mann-Whitney over mice per bin; the mixed model stays in the numbers file as a check. Conclusion unchanged (not established): deep KX 4–5 of 6 CO2 mice below all 3 controls at 2–10 min, p = 0.10–0.26; the one p = 0.03 of the mixed model is gone. With 3 controls a null mouse falls outside their range half the time, so the count, not a single break-out, carries the evidence.
- Figure 2 adds the controls' 95% prediction interval (user's suggestion of "a confidence interval"; I recommended a prediction interval instead, since a CI of the control mean shrinks with n and would let single mice "break out" of it). Only deep KX 4–6 min has CO2 mice below it (4 of 6), where the 3 controls happen to agree; the interval swings ±3% to ±17% between bins.
- Verification:
  - `python light_deep.py`; `python features.py` (summary unchanged byte for byte; regenerated PDFs restored); every number in the new report checked against `light_deep_summary.txt`.
  - `python -m pytest -q tests`: 19 passed (new: animal pairing and percent scaling in `light_deep`); `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`; scratch link check.

### Reports restructured under the updated analysis-reports skill, branch `restructure` (claude-opus-5-5, effort low)

- The user asked to apply the updated `analysis-reports` skill (`minimalistic-writing-skills`) to the existing docs, restructuring only, nothing deleted. Three choices put to the user, all taken as recommended (2026-12-21):
  - **New `reports/data_overview.md`, built by moving:** Qinwen's session counts and group confirmations, the per-mouse traces and heatmaps (they answered the capillary report's old question 1), the sensor as recorded, the other imagers' sorting and timing information, the data problems, and every open question about the data set (20, one list, only copy). Reports keep only interpretation questions and link to the overview's numbers.
  - **`experiment_background.md` → `background.md`,** with its data numbers (counts, heart rate, sensor readings) moved to the overview, the detrending check to the supplement, and its open-question list to the overview. AGENTS.md's rule that the background holds the open questions changed to match the skill.
  - **The four CO2 times are defined once, in `feature_definitions.md`** (summary table, appendix with the merged reasoning from the capillary report and the background, Mike's CO2-timing questions under its Questions).
- Per report: Caveats added where missing (imager, correlations, supplement); content headings instead of slanted ones ("Two explanations that don't hold" → "Sampling rate and depth", etc.); the imager report's Suggestions and "What the next step can and can't do yet" became Results subsections under question 4; Appendix B → A (the only side check); the Holm note and the correlations same-slope footnote became numbered "Terms explained" entries (no Markdown footnotes). The capillary report is now "light vs. deep KX" with two questions.
- Corrected in passing: the background's stale "11 of 20 sessions have measured vessels" (now 18 of 20, from `summary.txt`) and its description of the fitted onset as current; `project_overview.md` pointed to the archived 2026-12-09 report as current.
- Not changed, flagged to the user: the sensor bullet "fitted onset ~33 s, first clear crossing ~53 s" (moved as is; not in a results file, and differs from the capillary report's 25 s median of mouse medians); imager question "imaging settings" and "files hold no pixel size" although the 2026-12-18 session found 0.26 µm for both; `next_steps.md`'s broken `#response-features…` anchor (predates this branch).
- Follow-up the same day (the user asked): the "gas arriving ~17 s after the valve" claim was a leftover of the old halfway-crossing time (archived 2026-12-09/10 reports) and contradicted the unrecorded valve times; replaced with the sensor's 23–43 s climb and the 25 s median onset. The overview's "no control shows sustained dilation" (a first-pass rule the overview doesn't define) became a plain description. Data questions: the imaging-settings one dropped (settings from the 2026-12-18 session now stated as facts in the overview and the imager report), Dura meaning narrowed to Qinwen's and Stella's files; later questions renumbered 16–19.
- The skill's gaps found here (background numbers rule too absolute, question IDs and lifecycle, which questions go to the overview, no slot for recommendations, superseded methods in a live report, one-off numbers, a guide for the definitions supplement, a restructure checklist, AGENTS.md restating the skill) were posted as [minimalistic-writing-skills#2](https://github.com/yzhaoinuw/minimalistic-writing-skills/issues/2), at the user's request.
- Imager report question 5 reframed (the user, 2026-12-21): it had been written by an agent on 2026-12-14 as a catch-all for the groups only some imagers have, which buried Mike's deep-KX ask. Now "Do Qinwen and Yingshan get the same response under deep KX?" with the light-KX treatment (`imagers.py`: mixed model and animal-level test for deep KX; Kruskal-Wallis only when three imagers). Not clearly apart: peak −10.3 points (CI −30 to +10, p = 0.32), −4.2 without 0921M7 (check 6, its two questioned ROIs); animals p = 0.17 (floor 0.024 at 6/3). Redosed and no-CO2 groups moved to appendix B as context.
- Verification:
  - Scratch link checker over all live Markdown: every link and anchor resolves (except the pre-existing one above). Scratch sentence check: every sentence of the old five docs is present in the new set or was reworded, renumbered or corrected as above.
  - `~/.local/venvs/treaty/bin/treaty validate .` (no code changed, so no tests or rerun).

### Yingshan's follow-up answers: waking recordings stay out; 131 likely shared with Stella (claude-opus-5-5, effort low)

- Yingshan (email via the user) answered the 2026-12-18 follow-ups. Wake times were not recorded (continuous imaging); M7 (25 Apr) and F3 (1 Jun) looked stable throughout, perhaps waking only near the end. M2/M4 (0820): the `.mat` birth date is right (6.2 months), the roster wrong, so nothing changes. Planes are acquired at a constant rate with no pause between stacks, so capillaries can be timed within their stack. The gas-setup question for Stella's data went unanswered.
- Decision (the user, 2026-12-21): keep all five waking recordings out, including M7 0425 and F3 0601. Offered: restoring the two (fully, or for CO2-phase features only). Restoring them would add M7 (7 animals) and move the per-animal Qinwen vs. Yingshan peak test from p = 0.010 to 0.047 (Kruskal-Wallis 0.025 → 0.081); the capillary mixed model holds (p < 0.001). No result changes.
- Found: Yingshan's 131 (deep KX redosed, 7 Sep) came from Stella and is probably Stella's 131 (light KX, Jun–Jul). Birth dates: 9 Feb (Stella's file), 28 Mar (Yingshan's), ~8 Mar (cage card: 6 weeks on arrival 19 Apr). Different groups, so no comparison double-counts it; matters for age and any pooled model. Added to the questions for Stella. The imager report's questions 8-10 became one (131).
- Yingshan's time features are now unblocked on Yingshan's side; still held for Stella's answers, per the 2026-12-18 plan.
- Verification:
  - scratch: `imagers.load_all` with M7 0425 / F3 0601 removed from `OTHERS_WOKE` (numbers above). No code behaviour, results or figures changed (a comment in `imagers.py` only).
  - `python -m pytest -q tests`; `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-18

### Stella's timing can't be inferred; emails sent to Yingshan and Stella (claude-opus-5-5, effort low)

- Yingshan's protocol (fixed 5 / 5 / 10-min phases, continuous) doesn't carry over to Stella: it needs equal air and CO2 row counts, and only 738 (12 Jun) fits; the implied intervals run 27-50 s, and the one TIFF-timed session (M5) is 47.9 s. So no assumed interval for Stella; ask instead. Two 200-300 µm folders are named "1h recording" (131 and 736, 23 Jul), which may explain their long post-CO2 tails.
- ThorImage file names: `ChanB_<well>_<tile>_<plane>_<timepoint>.tif` (last two confirmed on M5; the middle two are always 001). Stacks within one folder are evenly spaced (M5: 47.7-48.1 s), and each TIFF's DeltaT counts from the first stack (0 s), so `Experiment.xml` plus the last `ChanB_001_001_001_*.tif` per session give the interval. The xml alone doesn't (its settings imply ~18 s). M5's folder is a partial copy (38 of 91 planes, 19 of 30 time points).
- Emails sent by the user (2026-12-18): to Yingshan: when each waking mouse woke, the M2/M4/131 ages, whether planes are acquired evenly through each stack (to time vessels within it, as for Qinwen), and whether Stella used the same gas setup. To Stella (Stella asked for the questions in one place, said BOX holds only dura-off data): per-session stack interval and continuity, what the first CO2 row marks, the three non-recovering sessions, whether the 7 "dura on" sessions really are (the 5 "Unknown" taken as dura off), the two "No Anesthesia" sessions, 236 as a control. No upload asked; the user found BOX too confusing to pick files from, and the fallback (Mike puts the two files per session on BlueHive) stays in reserve.
- Dropped the imaging-settings question: pixel size is 0.26 µm for both Yingshan (vessel sheet) and Stella (M5 xml), with 3-frame averaging; z-step 2 vs. 1 µm.
- `Dura: Yes` in the `.mat` means dura on (all of Yingshan's "Yes" sessions are "On" in Yingshan's roster). If Stella's 7 "Yes" sessions turn out dura off, Stella drops out of the comparison.
- Reports, docs and code comments reworded to name Yingshan and Stella instead of using pronouns (unknown).
- Verification:
  - scratch only (Stella's row counts per phase; M5 TIFF DeltaT and file-name fields; Dura values per imager). No code or results changed.
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Yingshan's answers applied: regrouped sessions, waking recordings dropped (claude-opus-5-5, effort low)

- Yingshan (email via the user) answered the 2026-12-17 questions; attachments in `Yingshan_spreadsheets/` (git-ignored): 4 corrected vessel tables and `Animal info -from Yingshan.xlsx` (one row per session, with a wake-up note). Confirmed: one stack per row, 30 s (25 s on 25 Apr, fewer averages), one continuous recording, gas switched right after the last baseline stack with negligible delay (pre-mixed 10% on a three-way connector), gas fully off in recovery. Yingshan has seen incomplete recovery under light KX before, cause unknown.
- Applied in `imagers.py`: the five "No Anesthesia" sessions got KX (F6 0602, F5 0614, F4 0427 light; M2, M4 0820 deep, not redosed) and "F6 redose" is female (`OTHERS_FIX`); stack interval per session (`row_seconds`, 25 s on 25 Apr; changes no feature value). Yingshan's two M4s were already separate animals by birth date.
- Decision (the user, 2026-12-18): drop recordings in which the mouse woke up (`OTHERS_WOKE`, from Yingshan's roster: all of M7 0425, F5 0602, F3 0601; the 100-200 µm band of M4 0425 and F3 0427; 33 of 74 light-KX capillaries; M7 leaves as an animal), for consistency with Qinwen's 0903M9. When they woke isn't known, so the summary and imager report (appendix B) keep a waking-kept check, and question 9 asks when they woke. I had first suggested keeping them; the user asked why, given 0903M9 is dropped, and chose consistency.
- Effects: Yingshan light KX 6 animals / 41 capillaries, peak +7.8%. Qinwen vs. Yingshan peak now holds per animal (no overlap; Mann-Whitney p = 0.010, Holm 0.06; Kruskal-Wallis 0.025). With waking kept it would be 0.042 / 0.077. Deep KX Yingshan 1 → 3 animals. Of the six non-recovering sessions, two of Yingshan's are waking recordings (left out); M8 and Stella's three remain. Correlations: Yingshan's peak-vs-diameter hint (−1.3, p = 0.06) is gone (+0.6, p = 0.31); a peak-vs-depth hint appears (−3.1 per 100 µm, p = 0.06); not findings.
- Yingshan's corrected tables equal what `mean_column` finds (max difference 0), so no number changed; `mean_column` stays because the `.mat` is still shifted.
- New open points: ages of M2/M4 (0820; roster 9.4 months vs. 6.2 from the `.mat` birth date) and 131 (6.5 vs. 5.3); not applied. Yingshan's timing makes Yingshan's five time features computable in seconds: not done yet.
- Checks 3-5 added to `imagers_summary.txt` (capillary-level responding share and per-imager depth Spearman; noise/peak-adjusted Yingshan-Stella gap; waking kept), so the report no longer quotes scratch numbers.
- Verification:
  - `python imagers.py`, `python correlations.py`; summaries diffed against the previous run, every changed number in `imager_comparison.md` and `correlations.md` checked against them; corrected tables vs. export in scratch (max difference 0); naive Yingshan bodyweight p recomputed in scratch (0.003).
  - `python -m pytest -q tests`: 18 passed; `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-17

### Yingshan's BOX spreadsheets: animal roster and light-KX vessel sheet (claude-opus-5-5, effort low)

- Two `.xlsx` from Yingshan's BOX link (project root, git-ignored): `Animal info currently.xlsx` (Qinwen's roster, last edited by Yingshan: one row per session for Qinwen and Yingshan) and `Light KX Miceinformation - LA 7-9-2026.xlsx` (one row per vessel for Yingshan's light-KX and baseline-only sessions, 104 rows = the `.mat` vessels). Read in scratch only; nothing applied. Treat both as pending Yingshan's confirmation.
- They answer several of the questions sent to Yingshan: the five "No Anesthesia" sessions all got KX (0427F4, 0602F6, 0614F5 light; 0820M2, 0820M4 deep, "toe pinch before imaging, no redose"); 0901F6 is female (the `.mat` says male); M4 of 25 Apr and M4 of 20 Aug are different mice (surgery 25 Mar vs 24 Jun).
- New and important: by the vessel sheet, 39 of the 70 vessels in Yingshan's included light-KX sessions come from a recording in which the mouse woke up (all of M7, F5 0602, F3 0601; the 100-200 µm recording of M4 and of F3 0427). `imagers.py` doesn't look at wake-up, while for Qinwen a waking mouse (0903M9) is dropped. When they woke isn't recorded. Two of the three sessions still dilated at the end (M7, F3) woke, a possible link, not shown.
- Each depth band (0-100, 100-200 µm) is its own recording, and each vessel's diameter is a max projection over a named range of planes (2 µm steps, 0.26 µm pixels, 3-frame averaging). The sheet also gives the KX injection time of day but no recording start, so no time since anesthesia yet.
- Qinwen's rows in the roster swap 0903 M8/M9 (CO2 vs. control) and some deep-KX dates against the `.mat`. The sensor confirms the `.mat` (0903M9 reaches 9.9% CO2, M8 has no sensor log), so nothing changes. The roster also lists five April light-KX CO2 sessions of Qinwen's (0422-0429) that are not in our data.
- Verification:
  - scratch only (stdlib xlsx parse; compared with `data/export_others/_mice.csv`, `_meta.csv`, `results/imagers_sessions.csv`, the 0903 sensor in `data/export/_cycles.csv`). No repo code or results changed.
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Yingshan's timeline and example file; follow-up questions sent (claude-opus-5-5, effort low)

- Yingshan (email via the user): each session is 5 min air / 5 min CO2 / 10 min recovery, with the phases fixed in time while the number of stacks per phase varies; example 12 / 12 / 24. Measurements were made per capillary in Excel files (Measurements / ROIs / Tiffs folders on BOX); the user can't open the BOX links.
- Yingshan's attachment `Results_ROI4.xlsx` (project root, now git-ignored via `*.xlsx`) is Shallow kx #10 (F4, 27 Apr 2026) v4, cell-for-cell identical to our export. That session is labelled "No Anesthesia" in its metadata and is left out of the imager comparison.
- Row counts per phase in Yingshan's sessions fit the timeline: 10 / 10 / 20 in 11 sessions (30 s per stack if the phases are 5 min), and 12 / 12 / 26-27 in the three 25 Apr sessions (M4, M7, M8; 25 s per stack). Baseline and CO2 counts are equal in every session. Stella's counts don't fit like this (6-14 per phase, short recoveries). Not applied yet: we wait for Yingshan to confirm, ideally checked against the TIFF frame times.
- Yingshan's 10-min recoveries mean the recordings were not stopped early. So for Yingshan's three sessions still 8-14% above baseline at the end (M7, M8, F3), the open question is whether the gas was really off.
- Also found: "F6 redose" (Deep KX #2) is recorded as male, while every other F6 is female.
- Two assumptions behind the 30 s / 25 s, now made explicit: stacks are evenly spaced within a session, and each session is one continuous recording (Qinwen's are three runs with breaks). The diameters can't test the second: a break between phases looks the same as a gas delay or a different label moment, and no file holds a time. Only Yingshan's answer or the TIFF time stamps settle it. `imagers.py` uses its 30 s only for window lengths, so no reported result depends on either.
- The five "No Anesthesia" sessions in Yingshan's KX files (Shallow F6 2 Jun, F5 14 Jun, F4 27 Apr; Deep M2, M4 20 Aug) each have a `TotalAnesthesia` dose, so the metadata contradict themselves. They stay left out (`imagers.py`, hence also `correlations.py`). If they did get KX, Yingshan gains one light-KX and two deep-KX animals (deep KX: 1 → 3). If they were awake, they stay out: Mike's request covers KX only.
- Reply sent to Yingshan (by the user) with 8 questions: confirm 30 s / 25 s per stack, one z-stack per frame, continuous recording, and why 25 Apr was faster; when CO2_10 starts and the gas delay; whether the gas was off in M7, M8, F3; whether the five sessions got anesthesia and at what level; F6's sex; whether M4 (25 Apr) and M4 (20 Aug) are different mice; the 4 shifted-header tables (may be the import, as Yingshan's example is laid out correctly); BOX access or `Experiment.xml` plus first-plane TIFFs per session, which also give the imaging settings.
- Verification:
  - scratch only: attachment vs. `data/export_others/Shallow_kx_summary__m10__v04.csv` (max difference 0); phase row counts per session. No repo code or results changed.
  - `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-16

### Mike's comments: onset rule trade-off and TIFF timing (claude-opus-5-5, effort low)

- Mike (email via the user) saw more undershoot in deep KX, found the 2-in-a-row ≥ 2 SD onset late on his example (0902M6 v12), proposed 1 SD and/or a moving average with an interpolated onset, and said Stella's and Yingshan's stack times can come from the ThorImage TIFF metadata (on BOX, ~50 GB). His attachments are renamed `mike_*` in the project root and git-ignored.
- Compared onset rules in scratch (not in the repo; fixed definitions unchanged). False alarms = share of all control capillaries with an onset; onset = median of light-KX CO2 mouse medians. 2-in-a-row ≥ 2 SD: 4% / 14% (light / deep controls), 64 s. 1 stack ≥ 1 SD: 61% / 88%, 33 s. 2-in-a-row ≥ 1 SD: 19% / 45%, 41 s. 3-stack mean crossing 2 SD, interpolated: 4% / 18%, 44 s. The 1-stack ≥ 2 SD row reproduces the report (22% / 55%), so the ≥ 1 SD rates are new rules, not a conflict.
- Reply sent to Mike suggests the 3-stack-mean interpolated rule (caveat: the centred mean uses the next stack, so it can lead the raw data by half a stack); his call. Switch `feature_definitions` only once he agrees.
- TIFF timing works: each ThorImage TIFF holds its own plane's OME `DeltaT` after the pixel data (read the whole file), so Experiment.xml plus the first-plane TIFF per timepoint (`ChanB_001_001_001_*.tif`) gives the stack interval. On the only session in our folder (Stella's M5, 24 Apr 2026) stacks are 47.9 s apart, not 30 s. That session matches no `.mat` session and is incomplete, so it isn't used. The reply asks Mike to copy those files per session to Mike_G/ with a folder → `.mat` session mapping.
- Verification:
  - scratch onset-rule comparison only (reproduces the report's 1-stack and 2-in-a-row rates); no repo code or results changed
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Qinwen's answers applied: 0920M4 is deep KX; traces aligned on the rise start (claude-opus-5-5, effort low)

- Qinwen (via the user) confirmed the deep-KX roles assumed on 2026-12-11 (0921M7/M8 CO2, 0920M2 control) and answered the open one the other way: 0920M4 is a deep-KX CO2 session, so its "Light KX" metadata label is wrong and the file is right. `SESSION_ANES` is now empty; the mechanism stays for future exceptions. Groups: light KX 4 CO2 + 4 control, deep KX 6 CO2 + 3 control.
- Checked before applying: the "trust the label" rule in `imagers.py` (assumption 4 of the imager report) changes no session of Stella's or Yingshan's, as every kept session's label agrees with its file name. So only the justification was reworded.
- Qinwen suggested aligning the diameter-over-time figure on the CO2 rise start (orange dashed). Applied to both Figure 1 (traces) and Figure 2 (heatmaps) for consistency; controls are put at 0 at their pseudo rise start (grey dashed line). `co2_sensor` keeps the frame clock, since it shows the sensor against the runs. `event_times` moved from `features.py` into `capillary_co2.py` for this (alias kept).
- Effects worth knowing: the deep-KX 6-8 min constriction bin now clears p < 0.05 (−4.5%, CI −8.4 to −0.5%, p = 0.03), one of five bins, uncorrected; the report says so and keeps "not established". Light vs. deep onset is now the same (25 s both), and the responding-share gap no longer disappears without 0921M8 (73% vs. 89%). In the imager comparison, the share-responding split is now Yingshan below both others (Yingshan − Qinwen p = 0.045), not "neither differs from Qinwen". M4 joins the within-animal light/deep table (peak about the same, fewer sustained).
- The noise-adjusted Stella-Yingshan gap and the per-imager depth Spearman r in the imager report are not in `imagers_summary.txt`; recomputed in scratch the same way (27 points p = 0.02; 24 points p = 0.006; r = −0.01 for Qinwen).
- Verification:
  - `python capillary_co2.py`, `features.py`, `feature_definitions.py`, `imagers.py`, `correlations.py`; summaries diffed against the previous run, and every changed number in the four reports checked against them. PDFs whose PNG didn't change (creation date only) restored.
  - `python -m pytest -q tests`: 18 passed; `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-14

### Correlation report: bodyweight as its own result (claude-opus-5-5, effort low)

- Request (user): bodyweight goes in its own Results subsection, since its test differs (exact Spearman over animals, not a within-animal slope), with r shown next to p and a note that with 4 animals the exact p can't go below 0.083. Stella's 4 animals weigh only 24 or 25 g, so that test is uninformative. A footnote on "Same slope?" now says what that likelihood-ratio test's null is.
- Fixed while there: the summary claimed the shared-slope test was comfortable for "five of the six"; there are only four such tests (none for bodyweight), three comfortable. The appendix's "twelve tests" became 18 per-imager plus 4 shared-slope tests.
- Verification:
  - `~/.local/venvs/treaty/bin/treaty validate .`
  - all r and p values checked against `results/correlations_summary.txt`

### Correlation report: standard section names (claude-opus-5-5, effort low)

- Request (user): the intro says first that the time features can't be correlated (no stack interval for Stella and Yingshan), then points to the appendix for the rest; "The six answers" becomes "Results", "How each covariate was fitted, and two traps" becomes "Methodology", and the deep-KX check moves to the end of Results. Section names should give the big picture, not steer the reader.
- The deep-KX check now shows its four slopes beside light KX (from `results/correlations_summary.txt`), and says outright that it is the same mixed model, not a separate correlation. Methodology now opens with what a slope is; the appendix "Method" became "Model formulas" so the two don't read as duplicates.
- Verification:
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Reports: one opening structure; capillary report tightened (claude-opus-5-5, effort low)

- Request (user): every report opens with the code line, then the questions it answers; summary points follow those questions. Drop "Mike's question/goal" framing, but keep naming Mike where a method or definition is his. Recorded as the convention in `reports/README.md`.
- Capillary report: version history removed from the header and the Updates section deleted (git and this log hold it). The four CO2 times are now the first summary point, with their rationale in a new appendix section. The deep-KX false-alarm section moved into the appendix, under a rewritten response-rules section laid out like the supplement (used here / Mike's proposal / fixed definition), pointing to the supplement instead of repeating its comparisons.
- Dropped the capillary report's question "keep the 2-SD and 3-SD rules, or one?": the fixed definitions (2026-12-13) already settled it on 2 SD.
- The same-animal light/deep table is now plain columns; the arrow read as a causal direction. Light KX was always imaged first, which the text already states.
- No analysis or number changed. New numbers quoted in the appendix (recovery with 2 in a row: 0901M4 +64 s, 0921M8 −7 s; fitted onsets 16 s–2.5 min earlier than 2-in-a-row) are from `results/features_summary.txt`.
- Verification:
  - `~/.local/venvs/treaty/bin/treaty validate .`

### Imager report: ranked reasons not to pool yet (claude-opus-5-5, effort low)

- Request (user): state the arguments against pooling in order of importance, rename "What I suggest" to "Suggestions", and drop the preliminary tone.
- Ranking chosen: (1) the 6-8 point peak gap is not ruled out. It is significant with capillaries nested in animals; not at the animal level, but with 4 animals per imager a rank test is significant only with complete separation, so non-significance isn't agreement. (2) No stack interval, so 5 of 7 features can't be pooled in seconds at all. (3) Open data questions (6 sessions never recovering, what the CO2 label marks) could change the comparison. (4) Sex, strain and age go with the imager; this governs how to pool (imager in the model), not whether.
- Corrected the animal count for pooled light KX: 14 (4/4/6), not 11.
- Verification:
  - `~/.local/venvs/treaty/bin/treaty validate .`
  - every changed number checked against `results/imagers_summary.txt`

### Why the peak uses 3 stacks; pronouns in the reports (claude-opus-5-5, effort low)

- Question (user): why a 3-stack average for the peak, not 2? It was a judgement call, never swept; the only written comparison was against Mike's raw maximum. A sweep over 1-5 stacks (scratch, not kept) showed 3 is sensible but not unique: control "peaks" fall steeply up to 3 and slowly after, the true peak shrinks steadily, and light-KX CO2-vs-control separation is best at 3 (4 about equal). The user asked for the reasoning only, without the table, as a brief note in the feature definitions report: smallest window centred on a stack, short next to the response, noise to ~58%, counted in stacks.
- Qinwen is he; Stella's and Yingshan's pronouns are unknown, so their sentences are written without one. Fixed in the reports, code comments/labels, `project_overview.md` and this log.
- Verification:
  - `python imagers.py`, `python correlations.py` (summary text changes only in the pronoun line; PDFs only in creation date, restored)
  - `python -m pytest -q tests`: 18 passed; `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

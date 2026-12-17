# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-12-17

### Yingshan's timeline and example file; follow-up questions sent (claude-opus-5-5, effort low)

- Yingshan (email via the user): each session is 5 min air / 5 min CO2 / 10 min recovery, with the phases fixed in time while the number of stacks per phase varies; example 12 / 12 / 24. Measurements were made per capillary in Excel files (Measurements / ROIs / Tiffs folders on BOX); the user can't open the BOX links.
- Her attachment `Results_ROI4.xlsx` (project root, now git-ignored via `*.xlsx`) is Shallow kx #10 (F4, 27 Apr 2026) v4, cell-for-cell identical to our export. That session is labelled "No Anesthesia" in its metadata and is left out of the imager comparison.
- Row counts per phase in her sessions fit the timeline: 10 / 10 / 20 in 11 sessions (30 s per stack if the phases are 5 min), and 12 / 12 / 26-27 in the three 25 Apr sessions (M4, M7, M8; 25 s per stack). Baseline and CO2 counts are equal in every session. Stella's counts don't fit like this (6-14 per phase, short recoveries). Not applied yet: we wait for her to confirm, ideally checked against the TIFF frame times.
- Her 10-min recoveries mean the recordings were not stopped early. So for her three sessions still 8-14% above baseline at the end (M7, M8, F3), the open question is whether the gas was really off.
- Also found: "F6 redose" (Deep KX #2) is recorded as male, while every other F6 is female.
- Two assumptions behind the 30 s / 25 s, now made explicit: stacks are evenly spaced within a session, and each session is one continuous recording (Qinwen's are three runs with breaks). The diameters can't test the second: a break between phases looks the same as a gas delay or a different label moment, and no file holds a time. Only her answer or the TIFF time stamps settle it. `imagers.py` uses its 30 s only for window lengths, so no reported result depends on either.
- The five "No Anesthesia" sessions in her KX files (Shallow F6 2 Jun, F5 14 Jun, F4 27 Apr; Deep M2, M4 20 Aug) each have a `TotalAnesthesia` dose, so the metadata contradict themselves. They stay left out (`imagers.py`, hence also `correlations.py`). If they did get KX, Yingshan gains one light-KX and two deep-KX animals (deep KX: 1 → 3). If they were awake, they stay out: Mike's request covers KX only.
- Reply sent to Yingshan (by the user) with 8 questions: confirm 30 s / 25 s per stack, one z-stack per frame, continuous recording, and why 25 Apr was faster; when CO2_10 starts and the gas delay; whether the gas was off in M7, M8, F3; whether the five sessions got anesthesia and at what level; F6's sex; whether M4 (25 Apr) and M4 (20 Aug) are different mice; the 4 shifted-header tables (may be the import, as her example is laid out correctly); BOX access or `Experiment.xml` plus first-plane TIFFs per session, which also give the imaging settings.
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

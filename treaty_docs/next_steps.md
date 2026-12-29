# Next Steps

Use this checklist alongside `work_log.md`.

## Currently Hot

Active threads — read these first to know what work is in flight:

- Meeting follow-ups (claude-opus-5, effort low): on branch `restructure`, pushed 2026-12-23, **not merged to `main` yet** - the user is reviewing it on GitHub. Mike's onset rule and Qinwen's recovery reference applied to every report; `measurements.py` answers their question about capillary widths and raw lines (neither explains the imager gaps); Yingshan's time features now in seconds; the CO2 period now ends where the nose cone comes off (the CO2 recording's last frame), so the sensor trace is cut there in the per-mouse figures. Next: the user's review, then merge; Mike's answer to the onset question (supplement question 5) - his rule stays until then, with the false-alarm warning in three reports, and switching to the 3-stack mean above 2 SD is a one-line change; Qinwen's answer on where the sensor sits (question 4).

- Reports restructure (claude-opus-5-5, effort low): merged into `main` 2026-12-21 (branch `restructure` kept). The docs follow the updated `analysis-reports` skill: new `reports/data_overview.md`, `background.md`, CO2 times in the supplement; the skill's gaps are posted as minimalistic-writing-skills#2. Both follow-ups done the same day: the capillary report is rerun with the fixed definitions (`light_deep.py`; first-pass version archived), and the unsourced onset line is gone. Next: Mike's answer on the onset rule (supplement question 5), which would move every report's onsets.

- [Other imagers' data](#other-imagers-data-claude-opus-5-5-effort-low): Stella's and Yingshan's files compared with Qinwen's on 2026-12-10. Yingshan answered on 2026-12-18 (timing confirmed, five sessions regrouped, waking recordings dropped; applied). Yingshan answered the follow-ups on 2026-12-21 (plane pacing even; wake times not recorded, all five waking recordings stay out). Stella answered on 2026-12-22 (all 12 sessions in, 131 is one mouse; applied) and 2026-12-27 (birth dates of 131 and 738, applied). Mike sent TIFFs on 2026-12-29: they time 5 of Stella's 12 sessions, applied on branch `dev` (off `restructure`, not merged; claude-opus-5-6, effort low). Next: the other 7 sessions' TIFFs from Mike or Stella, then the steps under `tiff_timing.py` in `project_overview.md`.
- [Deep KX complete](#deep-kx-complete-claude-opus-5-5-effort-low): all 9 deep-KX sessions analysed on 2026-12-11. Qinwen confirmed the session roles on 2026-12-16 (0920M4 → deep KX, applied; traces now aligned on the rise start). Next: the report's remaining questions (0921M7 ROIs, projection, segment choice).
- [Data overview and questions for Mike](#data-overview-and-questions-for-mike-claude-opus-5-5-effort-low): Qinwen (imager) answered most questions on 2026-12-09 and the deep-KX roles on 2026-12-16, and the analysis applies his answers. Next: the remaining follow-ups (redose animal IDs, projection). Settle the anesthesia measure with Mike.
- [Imager comparison and feature correlations](#imager-comparison-and-feature-correlations-claude-opus-5-5-effort-low): Mike's request of 2026-12-13. Definitions fixed, imager comparison done, and the correlation slice that needs no times done. Mike replied 2026-12-16 (onset too late; TIFF metadata for timing); our reply asks for the minimal TIFFs and suggests a moving-average onset. Next: his answer and the TIFFs. `reports/` now holds four living reports, updated in place.

When an agent (or human) creates or significantly updates a thread/plan here, include model + version, effort/thinking mode, and token budget (if known) in parentheses after the thread name or at the end of the status line, using the same compact convention as `work_log.md`.

## Deep KX complete (claude-opus-5-5, effort low)

Status: Qinwen measured the 7 missing deep-KX sessions (file updated 2026-12-11). Analysed the same day: `reports/capillary_diam_response.md`. Qinwen answered the session-role questions on 2026-12-16 (applied; groups now 4 + 4 light, 6 + 3 deep). Redose and the other imagers are on hold.

Remaining work:

- [x] Deep-KX roles and 0920M4 (Qinwen, 2026-12-16): 0921M7/M8 CO2, 0920M2 control as assumed; 0920M4 is deep KX (applied). Qinwen's figure suggestion applied too: Figures 1-2 aligned on the CO2 rise start.
- [ ] Get answers to the remaining [data questions](../reports/data_overview.md#questions) on Qinwen's sessions (1–6), first the 0921M7 v2/v4 ROIs (1.75×, 3×), and the capillary report's [control-drift question](../reports/capillary_diam_response.md#questions). Qinwen left room for Mike to comment on the figures.
- [ ] A within-animal light-vs-deep comparison (M1, M4, M6 got CO2 in both), with animal rather than session as the random effect.
- [ ] Trends against anesthesia depth and baseline diameter (4 light-KX and 6 deep-KX CO2 mice).
- [ ] Ask Mike whether the four CO2 times (rise start, 9% on/off, below 1%) match how he thinks of CO2 on/off. All of them are our choices so far.

## Other imagers' data (claude-opus-5-5, effort low)

Status: compared 2026-12-10 (`reports/archived/other_imagers_and_updates_2026-12-10.md`). Exported to `data/export_others/`, not in the analysis. The same session also switched the capillary cut-off to 6 µm and added the 10% CO2 line to the heatmaps, both at Mike's request.

Remaining work:

- [x] Other imagers' questions sent: Yingshan's answered 2026-12-18; Stella's sent directly 2026-12-18 (above).
- [x] 10% line and heatmap lines: settled by the user on 2026-12-11. CO2 on/off = first / last sensor reading ≥ 9%, with notes; run breaks drawn as grey columns.
- [x] Yingshan's answers (2026-12-18): 30 s per stack (25 s on 25 Apr), continuous, CO2 at the first labelled row; five sessions regrouped, F6 redose female, waking recordings dropped (user's call). Imager and correlations reports updated.
- [x] Yingshan's follow-ups (2026-12-21): wake times not recorded (M7 0425, F3 0601 stable throughout; all five stay out, the user's call); M2/M4 0820 ages from the `.mat` are right; planes at a constant rate, no pause between stacks. Not answered: whether Stella used the same gas setup (ask Stella).
- [x] Stella's answers (2026-12-22): dura on and light KX in all 12 sessions, 236 got CO2, first CO2 row = switch, same gas set-up as Yingshan, gas off in the three sessions that end high (mice perhaps close to waking; peak only, the user's call), Yingshan's 131 = Stella's 131. Applied; imager and correlations reports updated.
- [x] Stella's birth dates (2026-12-27): 738 born 5 Jan 2026, 131 born 9 Feb 2026. Applied in `OTHERS_FIX`.
- [ ] Ask Stella about 236's age: the file makes it 16 months old at imaging, against Stella's "generally under 4 months at the first imaging" ([data overview question 13](../reports/data_overview.md#questions)). Needed before age is used as a covariate.
- [x] Undershoot also drops Stella's 736 (12 Jun) and 130 (10 Jun) and Yingshan's M8 (the user, 2026-12-22). Apply the same `PEAK_ONLY` to recovery once Stella's and Yingshan's times are computed, with the same selection note.
- [x] Yingshan's five time features in seconds (2026-12-22): in `imagers.py` (`plane_fraction`), in the imager comparison and in the capillary report. Not in `correlations.py` yet.
- [x] Stella's time features and traces for the 5 sessions with TIFFs (2026-12-29).
- [ ] The same for Stella's other 7 sessions (0-100 um, 19 Jul: 130, 131, 736, 742; 200-300 um: 131 22 Jun and 23 Jul, 736 23 Jul), once their TIFFs arrive. If they never do, report the times from the 5 and say so. Then the time features in `correlations.py` for all three.
- [ ] Ask Qinwen about his five April light-KX CO2 sessions (0422-0429) in the roster: not in our data.
- [ ] Once timing is settled: load the label-only format in `capillary_co2.py` (row labels instead of `_cycles.csv` datasets, per-vessel diameter column names), with unique animal IDs across imagers and imager as a factor.

## Data overview and questions for Mike (claude-opus-5-5, effort low)

Status: first pass done 2026-12-09. Qinwen's answers applied the same day. Report: `reports/archived/capillary_diam_response_2026-12-09.md`, with the answers and follow-ups at the end.

Remaining work:

- [ ] Send Mike the 4 [CO2-timing questions](../reports/feature_definitions.md#questions) (onset reference, 0831M2's stepped CO2, 9% floor / 13.4% top, gas off at recovery start), with the [data overview](../reports/data_overview.md) figures. The CO2 definitions are in the [supplement](../reports/feature_definitions.md#the-four-co2-times).
- [ ] When Mike or Qinwen answer an item in the [data overview's questions](../reports/data_overview.md#questions) (dye, gas delivery, window/dura, depth setting, redose, projection, how segments were chosen), update it there, and [`background.md`](../background.md) if it changes the description.
- [x] Qinwen answered Q1–3, 5–7 and part of 8. Applied: 0903M9 excluded, vessels > 8 µm out, light-KX controls confirmed, sensor timing kept (±3 s).
- [ ] Send Qinwen the remaining [follow-up questions](../reports/archived/capillary_diam_response_2026-12-09.md#follow-up-questions): the redose animal IDs, diameter-group cut-offs, and the projection type. (The deep-KX control mismatch was answered 2026-12-16.)
- [x] Deep-KX vessel measurements arrived 2026-12-11.
- [ ] Waiting on Qinwen: which stack is missing in 0901M4 v7–v12.
- [ ] Zoom with Mike: question 4 (anesthesia measure) is still open. He answered 9 (feature definitions): see [Response features](#response-features-claude-opus-5-5-effort-low).
- [ ] If he sends new or completed `.mat` files: `export_mat(SRC, OUT)` then `python capillary_co2.py --export OUT --dataset NAME`.

## Imager comparison and feature correlations (claude-opus-5-5, effort low)

Status: Mike's request of 2026-12-13 (via the user). Done the same day: the 7 feature definitions are fixed (`feature_definitions.py`, `reports/feature_definitions.md`), and the imager comparison's first pass is in `imagers.py` / `reports/imager_comparison.md`. Mike's ppt has been read; it is in the project root and git-ignored.

Remaining work:

- [ ] Send the imager report's [question](../reports/imager_comparison.md#questions) and the data overview's [questions 12–15](../reports/data_overview.md#questions). The one that blocks the rest: Stella's stack interval per session. Also tell Yingshan about the 4 vessel tables with shifted headers.
- [ ] Decide with Mike whether to pool. Recommendation in the report: not yet; when pooling, imager as a random effect. Light KX is the only group with all three imagers.
- [x] Onset rule settled with Mike (2026-12-22): the first 3-stack average above the highest one in the baseline. Applied everywhere, with the previous 2-SD rule kept as `responds_2sd`.
- [ ] Mike to choose again now that the false-alarm rate is known (30% light KX, 61% deep KX control capillaries): keep his rule, or the 3-stack mean above 2 SD ([supplement question 5](../reports/feature_definitions.md#questions)).
- [ ] Qinwen: where does the CO2 sensor sit, and did the nose cone come off as the gas was turned off? ([supplement question 4](../reports/feature_definitions.md#questions))
- [ ] Waiting on Mike or Stella: the four TIFFs for Stella's 7 remaining sessions. Their `.mat` paths put six of them on a `D:` drive, so Stella may have them if BOX doesn't. Yingshan needs nothing more.
- [x] Imager comparison redone with the time features: Yingshan's (2026-12-22) and Stella's 5 timed sessions (2026-12-29).
- [x] First correlation slice done 2026-12-13 (`correlations.py`, `reports/correlations.md`): nothing established, imagers do not disagree.
- [ ] The remaining correlations, in the order feasibility allows ([what blocks what](../reports/imager_comparison.md#what-limits-the-correlations)): first peak size and undershoot size against baseline diameter, depth and bodyweight, per imager — no pooling and no times needed, and agreement between imagers is itself evidence they can be pooled. Then, once the stack interval arrives, the five timing features. Sex, age and anesthesia need pooling to be testable at all (Qinwen's and Stella's animals are all female; Qinwen's span 74-99 days; Stella has only light KX). Artery/vein side exists only in Yingshan's data (Qinwen 4% of vessels, Stella 0%), and branch order in ~44 vessels overall.
- [ ] Rewrite `features.py` on `feature_definitions.vessel_features` once the 2026-12-11 report is superseded; drop the model fit.
- [ ] Not done yet: the median over `Line` columns instead of `Mean_microns_` (robust to bad lines). A continuous anesthesia covariate from HR/RESP, if Mike agrees.

## Background / Paused

Sections below this line are older threads kept for context. They're not the current focus, but recording the state they were left in saves the next agent from re-deriving it.

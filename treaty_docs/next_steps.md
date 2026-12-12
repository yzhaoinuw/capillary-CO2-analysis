# Next Steps

Use this checklist alongside `work_log.md`.

## Currently Hot

Active threads — read these first to know what work is in flight:

- [Other imagers' data](#other-imagers-data-claude-opus-5-5-effort-low): Stella's and Yingshan's files compared with Qinwen's on 2026-12-10. They have no timing or sensor data. Next: send the report's questions to Mike, starting with timing.
- [Deep KX complete](#deep-kx-complete-claude-opus-5-5-effort-low): all 9 deep-KX sessions analysed on 2026-12-11 under working assumptions. Figures and report layout revised on 2026-12-12 (lines stop at run breaks, four CO2 times, appendices). Next: Monday meeting with Mike and Qinwen, then the report's questions.
- [Data overview and questions for Mike](#data-overview-and-questions-for-mike-claude-opus-5-5-effort-low): Qinwen (imager) answered most questions on 2026-12-09, and the analysis now applies his answers. Next: send him the follow-up questions (deep-KX control mismatch first). Settle the anesthesia measure with Mike.
- [Response features](#response-features-claude-opus-5-5-effort-low): first pass at Mike's definitions done; next, discuss the report with him.

When an agent (or human) creates or significantly updates a thread/plan here, include model + version, effort/thinking mode, and token budget (if known) in parentheses after the thread name or at the end of the status line, using the same compact convention as `work_log.md`.

## Deep KX complete (claude-opus-5-5, effort low)

Status: Qinwen measured the 7 missing deep-KX sessions (file updated 2026-12-11). Analysed the same day: `reports/2026-12-11_capillary_diam_response_updated_data.md`. The collaborators see it on Monday (2026-12-14). Redose and the other imagers are on hold.

Remaining work:

- [ ] Get answers to the report's [questions](../reports/2026-12-11_capillary_diam_response_updated_data.md#questions-for-mike-and-qinwen): the deep-KX control roles (0921M7/M8 CO2, 0920M2 control), whether 0920M4 is light KX, and the 0921M7 v2/v4 ROIs (1.75×, 3×). If an answer differs, change `SESSION_ANES` / the metadata override and rerun.
- [ ] A within-animal light-vs-deep comparison (M1, M6 got CO2 in both), with animal rather than session as the random effect.
- [ ] Trends against anesthesia depth and baseline diameter, now that both groups have 5 CO2 mice.
- [ ] Ask Mike whether the four CO2 times (rise start, 9% on/off, below 1%) match how he thinks of CO2 on/off. All of them are our choices so far.

## Other imagers' data (claude-opus-5-5, effort low)

Status: compared 2026-12-10 (`reports/2026-12-10_other_imagers_and_updates.md`). Exported to `data/export_others/`, not in the analysis. The same session also switched the capillary cut-off to 6 µm and added the 10% CO2 line to the heatmaps, both at Mike's request.

Remaining work:

- [ ] Send Mike the report's [questions](../reports/2026-12-10_other_imagers_and_updates.md#questions-for-mike-and-the-imagers). Timing comes first: the original microscope files or the time per row, and the CO2 sensor logs.
- [x] 10% line and heatmap lines: settled by the user on 2026-12-11. CO2 on/off = first / last sensor reading ≥ 9%, with notes; run breaks drawn as grey columns.
- [ ] Once timing is settled: load the label-only format in `capillary_co2.py` (row labels instead of `_cycles.csv` datasets, per-vessel diameter column names), with unique animal IDs across imagers and imager as a factor.

## Data overview and questions for Mike (claude-opus-5-5, effort low)

Status: first pass done 2026-12-09. Qinwen's answers applied the same day. Report: `reports/2026-12-09_capillary_diam_response.md`, with the answers and follow-ups at the end.

Remaining work:

- [ ] Send Mike the 4 [CO2-timing questions](../experiment_background.md#what-we-dont-know-yet) (onset reference, 0831M2's stepped CO2, 9% floor / 13.4% top, gas off at recovery start), with the updated [capillary diameter response report](../reports/2026-12-09_capillary_diam_response.md) figures. The CO2 definitions are in [`experiment_background.md`](../experiment_background.md#the-gas-what-10-co2-means).
- [ ] When Mike or Qinwen answer an item in [`experiment_background.md`](../experiment_background.md#what-we-dont-know-yet) (dye, gas delivery, window/dura, depth setting, redose, projection), update it there.
- [x] Qinwen answered Q1–3, 5–7 and part of 8. Applied: 0903M9 excluded, vessels > 8 µm out, light-KX controls confirmed, sensor timing kept (±3 s).
- [ ] Send Qinwen the [follow-up questions](../reports/2026-12-09_capillary_diam_response.md#follow-up-questions): the deep-KX control mismatch (M7/M8 got CO2, M2 "Only Baseline"), the redose animal IDs, diameter-group cut-offs, and the projection type.
- [x] Deep-KX vessel measurements arrived 2026-12-11.
- [ ] Waiting on Qinwen: which stack is missing in 0901M4 v7–v12.
- [ ] Zoom with Mike: question 4 (anesthesia measure) is still open. He answered 9 (feature definitions): see [Response features](#response-features-claude-opus-5-5-effort-low).
- [ ] If he sends new or completed `.mat` files: `export_mat(SRC, OUT)` then `python capillary_co2.py --export OUT --dataset NAME`.

## Response features (claude-opus-5-5, effort low)

Status: first pass at Mike's proposed definitions done 2026-12-09 (`features.py`, `reports/2026-12-09_feature_definitions.md`). Not yet discussed with Mike.

Mike's list: diameter over time, dilation onset, time of peak, peak size, time dilated, time to recover, post-CO2 constriction. Then trends against anesthesia depth and baseline diameter. His definitions: onset at z ≥ 2, peak = maximum, time dilated in z, recovery = back within 2 SD, constriction vs. controls at matched times, and compare relative vs. z-score. Guided by Nature Comms 2024 (doi 10.1038/s41467-024-49698-9), which fits a model and takes onset at 10% of the fitted peak.

Remaining work:

- [ ] Talk with Mike: go through the report's [suggestions](../reports/2026-12-09_feature_definitions.md#suggestions-to-discuss). Decide on the onset rule (2 in a row vs. fit), the peak measure (raw vs. fitted vs. smoothed), and how to treat responses that fade during CO2 (0901M4).
- [ ] Then: trends against baseline diameter (relative scale, vessels nested in mice) and anesthesia depth (needs the deep-KX data and the control-animal answer).
- [ ] Constriction at the vessel level: is a dip more common or deeper in CO2 vessels than in controls at matched times?
- [ ] Not done yet: the median over `Line` columns instead of `Mean_microns_` (robust to bad lines). A continuous anesthesia covariate from HR/RESP, if Mike agrees.

## Background / Paused

Sections below this line are older threads kept for context. They're not the current focus, but recording the state they were left in saves the next agent from re-deriving it.

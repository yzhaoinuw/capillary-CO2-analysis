# Next Steps

Use this checklist alongside `work_log.md`.

## Currently Hot

Active threads — read these first to know what work is in flight:

- [Data overview and questions for Mike](#data-overview-and-questions-for-mike-claude-opus-5-5-effort-low): Qinwen (imager) answered most questions on 2026-12-09, and the analysis now applies his answers. Next: send him the follow-up questions (deep-KX control mismatch first). Settle the anesthesia measure and feature definitions with Mike.

When an agent (or human) creates or significantly updates a thread/plan here, include model + version, effort/thinking mode, and token budget (if known) in parentheses after the thread name or at the end of the status line, using the same compact convention as `work_log.md`.

## Data overview and questions for Mike (claude-opus-5-5, effort low)

Status: first pass done 2026-12-09. Qinwen's answers applied the same day. Report: `reports/2026-12-09_data_overview.md`, with the answers and follow-ups at the end.

Remaining work:

- [x] Qinwen answered Q1–3, 5–7 and part of 8. Applied: 0903M9 excluded, vessels > 8 µm out, light-KX controls confirmed, sensor timing kept (±3 s).
- [ ] Send Qinwen the [follow-up questions](../reports/2026-12-09_data_overview.md#follow-up-questions): the deep-KX control mismatch (M7/M8 got CO2, M2 "Only Baseline"), the redose animal IDs, diameter-group cut-offs, and the projection type.
- [ ] Waiting on Qinwen: the deep-KX vessel measurements, and which stack is missing in 0901M4 v7–v12.
- [ ] Zoom with Mike: questions 4 (anesthesia measure) and 9 (feature definitions) are still open.
- [ ] If he sends new or completed `.mat` files: `export_mat(SRC, OUT)` then `python capillary_co2.py --export OUT --dataset NAME`.

## Response features (not started)

Mike's list: diameter over time, dilation onset, time of peak, peak size, time dilated, time to recover, post-CO2 constriction. Then trends against anesthesia depth and baseline diameter.

Proposed plan:

- Time everything from the sensor CO2 on/off (`co2_timing`), not the run boundaries. Controls have no sensor, so use their median on/off offsets, or the run boundaries.
- Use the median over `Line` columns rather than `Mean_microns_`, which is robust to bad lines (mean and median differ by > 1 µm in ~1% of stacks).
- Thresholds from each vessel's own baseline SD. Add a responder rule, because a third to a half of vessels don't clearly dilate.
- Constriction: compare CO2 sessions with controls at matching time points.
- Stats: mixed models with vessels nested in mice. A continuous anesthesia covariate from HR/RESP if Mike agrees.

## Background / Paused

Sections below this line are older threads kept for context. They're not the current focus, but recording the state they were left in saves the next agent from re-deriving it.

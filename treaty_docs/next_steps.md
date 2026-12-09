# Next Steps

Use this checklist alongside `work_log.md`.

## Currently Hot

Active threads — read these first to know what work is in flight:

- [Data overview and questions for Mike](#data-overview-and-questions-for-mike-claude-opus-5-5-effort-low): the overview is done and the questions are written. Next: the user meets Mike (Zoom) and settles the questions in the report, especially the missing deep-KX vessel data and the feature definitions.

When an agent (or human) creates or significantly updates a thread/plan here, include model + version, effort/thinking mode, and token budget (if known) in parentheses after the thread name or at the end of the status line, using the same compact convention as `work_log.md`.

## Data overview and questions for Mike (claude-opus-5-5, effort low)

Status: first pass done 2026-12-09. Report: `reports/2026-12-09_data_overview.md`. Not yet sent to Mike.

Remaining work:

- [ ] Zoom with Mike: go through [Questions for Mike](../reports/2026-12-09_data_overview.md#questions-for-mike). The answers that change the code: the deep-KX/redose vessel data, the control status of 0831M3/0902M7, the animal-ID mapping across sessions, the true run start clock, and the feature definitions.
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

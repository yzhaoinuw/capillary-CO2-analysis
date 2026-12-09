# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-12-09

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
- Report `reports/2026-12-09_data_overview.md`, following the sibling repos' style. Numbers in it were checked against `results/` after regeneration; four first-draft statements (timing counts, exposure length, flag counts) were corrected.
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

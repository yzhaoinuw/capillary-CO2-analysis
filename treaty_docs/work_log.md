# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-12-29

### Stella's first stack times, from Mike's TIFFs (claude-opus-5-6, effort low)

Branch `dev`, off `restructure` (the user's call, so the review of `restructure` isn't disturbed). Mike copied four TIFFs per recording for Stella and Yingshan.

- **They time 5 of Stella's 12 sessions** (100-200 um, 10-12 Jun): 28-51 s per stack, wider than the 30-45 s Stella recalled. The user is asking Mike for the other 7. If they never come, the times are reported from the 5.
- **Yingshan's 30 / 25 s stay in use.** The TIFFs agree to within 5% (15 s at most, 5 min after CO2 on), and the user considers Yingshan's timing settled, so no further request there. Four of those recordings drift 17-33 s against their first interval; the interval is therefore the mean over the recording, not the first one Mike proposed.
- **Even spacing holds:** in 130, where Mike copied every stack, the 29 intervals span 35.1-35.4 s.
- **Stella's folders that match no `.mat` session are ignored** (M3, M5, M6, M8, 742 on 12 Jun, the baselines). Two of M5's files are empty and M5 / M6 are partial copies.
- **236 was imaged on 11 Jun, not 30 Jun as its file says** (the TIFF stamps and its folder name agree): corrected in `OTHERS_FIX`; its age goes from 491 to 472 days.
- **Result:** onset and time of peak agree across all three imagers. No earlier conclusion moves; peaks and undershoot medians are unchanged. Recovery and time dilated exist for only 2 of the 5 (the other three are `PEAK_ONLY`).
- Verification:
  - The four scripts run on the unchanged branch first (all tables and PNGs reproduced), then after the change: only Stella's time features, 236's age and check 8's undershoot count differ. `correlations_summary.txt` identical.
  - `python tiff_timing.py` (its row-count check passes for all 18 matched recordings); `python -m pytest -q tests`: 29 passed (2 new). `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`; `traces_stella` inspected.

## 2026-12-27

### Stella's birth dates applied; the stack interval is a range (claude-opus-5-6, effort high)

Branch `restructure`, pushed to `origin`. From Stella's email (via the user).

- **Birth dates settled:** 738 on 5 Jan 2026 (day and month were swapped, as suspected), 131 on 9 Feb (the cage cards were mixed up). 131's is corrected in Yingshan's file too, where it was 28 Mar. Only ages move (738: 42 to 158 days; 131 under Yingshan: 163 to 210); no result uses age.
- **The stack interval is 30-45 s and varies by session,** so Stella's time features stay empty until Mike's TIFF times. Not filled in with a middle value: over 5 min of CO2 the range is worth more than 2 min. The one TIFF-timed session (M5, 47.9 s) sits just above Stella's maximum.
- **What the range could already affect is checked:** the 30 s assumption sets Stella's peak and undershoot windows. At 45 s one of 111 peaks changes and no imager conclusion does (check 8, `interval_check`).
- **236's age now looks odd:** 16 months at imaging by the file, while Stella says the mice were generally under 4 months at the first imaging. Left as in the file, since a wrong birth year alone would put surgery at 5 days old. The THY1 mice (4.6 months at surgery) are also slightly over, which we read as Stella speaking roughly. Added as data overview question 13, in place of the answered one.
- Verification:
  - `python imagers.py`, `light_deep.py`, `correlations.py`, `measurements.py`; `results/` compared with the previous versions: only the two mice's birth dates and ages, the interval note and check 8 differ.
  - `python -m pytest -q tests`: 27 passed (new: 738's date, the interval check). `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

## 2026-12-23

### Measurement figures: the wide vessels were never drawn (claude-opus-5-6, effort low)

Branch `restructure`, pushed to `origin`. From the user's reading of the data overview's Figure 1.

- **The light-KX figure filtered the vessels over 6 um out before drawing them,** so the grey bars its caption promised were missing (15 Qinwen, 5 Stella, 14 Yingshan). It now selects them by the session's group. The per-imager figures were never affected.
- **The diameter axes stop at 8 um** (the user's call: almost no capillary line is wider), with anything wider counted in the last bar; the "over 9 um" label is dropped. Resting diameter is defined where each of the two reports first uses it.
- `results/measurements.csv` also moved: its peaks had not been rerun since the CO2 period was changed to end at the nose cone. The summary, `measurements.txt`, is unchanged.
- **Two resting-diameter medians in the reports were wrong, now corrected to `measurements.txt`:** Stella light KX is 3.6 um (3.8 was the mean), so the gap to Qinwen is 0.6, not 0.4; Qinwen overall is 4.0, not 4.3. The tests used the right numbers, and at 0.78 points of peak per um the wider gap still explains only about half a point.
- Verification:
  - `python measurements.py`, the four figures inspected; `python -m pytest -q tests` (26 passed); `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

### The nose cone ends the CO2, and Mike keeps his onset rule (claude-opus-5, effort low)

Branch `restructure`, pushed to `origin` for the user's review (still unmerged). Two decisions from the user, both correcting yesterday's reading of Qinwen.

- **Qinwen meant the cone comes off when the CO2 *recording* stops,** not when the sensor starts to fall. The user settled this; yesterday's note guessed the fall instead. So the CO2 the mouse breathes ends at the CO2 recording's last frame (`events.cone_s`, `cone_off_s`), a frame-clock time that exists in every session. Consequences taken as far as they go, not only in the figures the user asked about: the per-mouse sensor traces and heatmap strips stop there (`breathed`), the violet CO2-off / mostly-cleared lines are replaced by one line at the cone, onsets are searched up to it and the peak to 2 min after it (was the sensor's last reading >= 9%, 15-53 s later). The sensor's own end-of-CO2 times stay in `co2_timing.csv` as a record of the gas but drive nothing. Only `co2_fall` still shows the fall, captioned as the line emptying.
- **Why not clip at the recovery recording's start** (my first suggestion to the user): the break between the two recordings is 22-61 s, not the "few minutes" the user assumed, but the cone is off throughout it either way, so clipping at the cone drops the break too and matches Qinwen's account exactly.
- **The sensor lags the cone by 13-52 s** (it holds the plateau that long, then falls). Fits a sensor downstream in the line, and equally fits the gas running on a few seconds after the cone came off; question 4 to Qinwen now asks which, since it moves the end of CO2 by up to a stack.
- **Mike's onset rule stays, with a warning.** The user's call: Mike cares about catching dilation on time and less about control false alarms, so give him what he asked for, say plainly that the share responding is no longer meaningful, and leave the choice to him. An identical blockquote now sits in the supplement, the capillary report and the imager comparison; supplement question 5 asks him to keep it or switch to the 3-stack mean above 2 SD. Be ready to switch.
- Verification:
  - All six live scripts rerun (`features.py` too, since its group-trace figure is the capillary report's). Only 0921M8's peak window moved enough to change numbers (peak time 255 -> 260 s, recovery 18 -> 29 s); two control false-alarm shares moved a point. Report numbers updated to match.
  - `python -m pytest -q tests`: 26 passed (new: the sensor is cut at the cone). `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`; the two changed figures inspected.

## 2026-12-22

### Mike's onset rule, recovery from the recovery recording, and the measurement checks (claude-opus-5-6, effort low)

Branch `restructure`, brought up to date with `main` first (fast-forward). From the meeting with Mike and the imagers.

- **Onset is now Mike's rule:** the first 3-stack average above the highest 3-stack average inside the vessel's own baseline (`feature_definitions.dilation_line`). Recovery uses the same line, so "time dilated" is the time above one line; that part is our choice, since Mike defined the onset only. Onsets come 25-45 s earlier per mouse, which is what he wanted.
- **The cost is false alarms, and it changes what we can report:** the line fires in 30% of light-KX and 61% of deep-KX control capillaries (was 4% and 14%). So the share responding is now ~100% everywhere and no longer separates groups or imagers. Kept `responds_2sd` (the previous rule) as a stricter check and report it beside every share. `onset_rules` holds the seven rules compared, in the supplement's table; the 3-stack mean above 2 SD is the best compromise there, and the supplement's question 5 now asks Mike to choose knowing the false-alarm rate. Decided to apply his rule as given rather than pre-empt that answer.
- **Recovery and the undershoot are timed from the recovery recording's start** (Qinwen's suggestion), not from CO2 off: it exists in every session including controls, it is on the microscope clock, and it is the same event for all three imagers. It sits within 16 s of CO2 off in the 10 CO2 sessions with diameters.
- **Qinwen's nose-cone claim checked against the sensor** (`fall_table`, `co2_fall` figure, replacing `co2_sensor`): the fall has the same shape in all 13 sessions (half in 13-16 s, below 1% in 37-66 s, never returning), but it starts 27 s before to 15 s after the recovery recording. So the data support "consistent" and cannot see the cone coming off: the sensor reads the gas in the line, which drains whether or not the mouse is still breathing it. Written up for the user, who found the decline hard to square with what Qinwen said; question 4 to Qinwen now asks where the sensor sits.
- **Measurement checks (`measurements.py`, new), for Qinwen's and Mike's two questions:** neither the capillaries chosen nor the raw lines explain the imager gaps. Same widths (medians 3.8-4.2 um, p = 0.14 over animals), equally clean lines, and recomputing every peak from the median line leaves the gaps at 6.3 and 10.0 points. Real but small: Stella's lines agree better (6.0% vs. 8.3-8.4%) and Yingshan draws twice as many.
- **Found while checking the lines:** 4 of Stella's vessel tables have one row (always the last) shifted a column left, so its "mean" was the SD, 0.2-0.5 um. `unshift_rows` rebuilds it from the lines. Separate from Yingshan's shifted headers.
- **Yingshan's time features are now in seconds** (each capillary timed within its stack from its plane range), so the imager report compares onset and time of peak: the two agree (p = 0.92, 1.00). Stella's stay empty until Mike's TIFF times.
- **Report structure, as the user asked:** the data overview leads with a three-imager table and the light-KX measurement figure, and the per-mouse plots are folded into `<details>` sections. Dropped the old CO2 sensor figure: the per-mouse traces already carry the sensor. Added Yingshan's per-session traces; Stella's are marked as waiting for the interval. `capillary_diam_response.md` now carries Stella's and Yingshan's animals beside Qinwen's, not pooled.
- Verification:
  - All seven scripts rerun; every changed number in the five reports checked against the summaries.
  - `python -m pytest -q tests`: 25 passed (new: the onset rule, no-response case, shifted rows, plane fraction; the old 2-SD onset test replaced). `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

### Stella's answers applied: all 12 sessions in, high-ending ones for the peak only (claude-opus-5-6, effort low)

- Stella (email via the user) answered all but the stack interval (took "timing" as the dates of the depths). Applied in `imagers.py`: `OTHERS_FIX` (Dura on for the 5 "Unknown", light KX for the 2 "No Anesthesia", CO2 for 236) and `SAME_ANIMAL` (Yingshan's 131 = Stella's). Stella: 4 → 6 animals, 55 → 111 light-KX capillaries.
- Decision (the user, on my recommendation): sessions that end 8-17% up without a known waking count for the peak, not the undershoot (`PEAK_ONLY`). First Stella's 736 (19 and 23 Jul) and 738; then also Stella's 736 (12 Jun) and 130 (10 Jun), which came in with Stella's answers, and Yingshan's M8. Stella says of the first three that the mice were "almost about to wake up", not that they woke, so they aren't treated like `OTHERS_WOKE`.
- Found while applying: Stella's five do come back (lowest -5 to +3%) and widen again later, so "never return to baseline" was wrong and leftover CO2 is unlikely.
- The user asked for a note that the undershoot covers a selection. It does shift the picture: 73% of Stella's capillaries dip below baseline over all sessions, 94% in the ones used (Yingshan 59% / 69%). The selection is per session, by its end level, not per capillary; the correlations report now has a section on it, with the table in the numbers file.
- Conclusions: unchanged for the peak (Qinwen above both; per animal only against Yingshan). Correlations: Stella's depth artefact is gone (for the peak, 3 animals now span depths, was 1; for the undershoot still only 131), and no slope test disagrees any more (was p = 0.004, now 0.10).
- 738's birth date (1 May 2026: 25 days old at surgery) is probably 5 Jan with day and month swapped, like 736 and 742; asked Stella, with 131's. Left as in the file.
- The user leaves the stack interval to Mike (TIFFs). A single number from memory wouldn't do: CO2 phases have 6-14 rows for a nominal 5 min.
- Data overview questions 12 and 14-17 answered and removed; the rest renumbered 12-15.
- Verification:
  - `python imagers.py`, `python correlations.py`; every changed number in the two reports checked against the summaries. Naive bodyweight slopes in scratch.
  - `python -m pytest -q tests`: 20 passed (new: Stella's corrections and the shared 131); `black -l 110 --check *.py tests`; `~/.local/venvs/treaty/bin/treaty validate .`

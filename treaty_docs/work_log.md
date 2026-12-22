# Work Log

Prepend new session notes to the top of this file.

Rotation policy: the live log holds at most the **5 most recent unique calendar dates**. When a new date would push the file past 5 unique dates, move the oldest 5 dates as a chunk into a new file at `work_log_archive/work_log_<earliest>_to_<latest>.md`. The live file always holds at most 5 unique dates; each archive file always holds exactly 5.

If today's date already has a `## YYYY-MM-DD` header at the top, add a new `###` session subsection under it rather than starting a second `## YYYY-MM-DD` header for the same date.

Update this log at the end of any substantive work session unless the user explicitly asks not to document it. **The log records decisions about the project, not the content of the work produced** — the diff already says what changed. See [Work Log Discipline](treaty_conventions.md#work-log-discipline) for what counts as substantive and what to skip.

## 2026-12-22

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

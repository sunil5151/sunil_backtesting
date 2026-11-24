# PROGRESS — `sunil_backtesting`

> Rolling log (keep last 10–15 entries; archive older entries). Format: `Change`, `Result/Error`, `Next`.

## 2026-11-16 — Boot Protocol & Project Context Init
- **Change:** Added Project Boot Protocol to global `C:\Users\sunil\.gemini\config\GEMINI.md`; created project `GEMINI.md` and `.ai/{INDEX,STATE,BACKLOG,PROGRESS}.md`.
- **Result/Error:** Verified `pytest intraday-engine/intraday-engine/tests -q` passes (`11 passed in 6.58s`).
- **Next:** Review uncommitted `macro_*` / `tests/` changes or start Phase 5 tasks from `BACKLOG.md`.

## 2026-11-16 — Cross-IDE Boot & Token Guard
- **Change:** Added `AGENTS.md`, `.github/copilot-instructions.md`, and the `MACRO_DRYRUN_*.md`/`*.pdf`/`scan_archive/` read-block rule in `GEMINI.md`.
- **Result/Error:** All three files written cleanly.
- **Next:** Review uncommitted `macro_*` / `tests/` changes or pick next item from `.ai/BACKLOG.md`.

## 2026-11-20 — Strategy Socket UI/Backend Fix & v1_1 Adapter
- **Change:** Fixed `page.html` dropdown auto-reset and silent plug/upload errors, raised `ui.py` `MAX_BODY` to 1 MB, updated `socket_manager.py`/`session.py` blocked status & per-case symbols, deleted truncated `pdh_breakout_v1.0002.py`, added `Strategy` socket adapter to `pdh_breakout_v1_1.py`, added `tests/test_socket_manager.py`, and refreshed `CODEBASE_INDEX.md`/`.ai/`.
- **Result/Error:** `pytest` passed (`17 passed in 3.06s`); `node --check` on `page.html` JS exited `0`; `daily_health_check.py` exited `0` (`41/41` valid).
- **Next:** Restart `start_engine.bat` and plug `strategies/pdh_breakout_v1_1.py` in UI, or review/commit pending changes.

## 2026-11-20 — Adapt User's `pdh_breakout_v1.002.py` to Socket Contract
- **Change:** Added socket metadata constants (`MARKET_TYPE`, `REGIMES`, `SIDES`, `CHOPPY_TREATMENT`, `TRENDING_TREATMENT`, `CHECKS_SCHEMA`) and `Strategy` adapter (`evaluate_signal`, `on_bar`, `on_exit_check`) to `strategies/pdh_breakout_v1.002.py`; updated `tests/test_socket_manager.py`, `.ai/INDEX.md`, `.ai/STATE.md`, and `CODEBASE_INDEX.md`.
- **Result/Error:** `pytest` passed (`17 passed in 3.53s`); `daily_health_check.py` exited `0` (`41/41` valid); `qualify_strategy_file` on `pdh_breakout_v1.002.py` passed `6/6` (`R:R=1:2.00`).
- **Next:** Plug `strategies/pdh_breakout_v1.002.py` in the Strategy & Socket UI.

## 2026-11-20 — Patch Engine Bugs #1–#6 & `v1.002` Adapter
- **Change:** Wired 5m `atr_5m`, `raw_regime`, `adx_14`, `sector_rs_pct`, `open_positions_count`, `max_open_positions`, `available_capital`, and deterministic `bar_index` across `bars.py`, `dryrun.py`, `session.py`, `socket_manager.py`, and `pdh_breakout_v1.002.py`; fixed `finalize_signal_checks(strategy_passed=...)`, `scanner.py` `exclude_symbols`, `portfolio.py` duplicate gate order, `dryrun.py` 30d fetch window, and `s3_archive.py`/`macro_*`/`page.html` labels; added `tests/test_engine_bugfixes.py`.
- **Result/Error:** `pytest` passed (`23 passed in 3.26s`); `daily_health_check.py` exited `0` (`51 files scanned | 0 syntax errors`); `page.html` `node --check` OK.
- **Next:** Restart `start_engine.bat` and re-run 2026-11-19 dry run to inspect Phase 2 strategy behavior (`HG2` `max_chase_atr` vs `atr_5m`).

## 2026-11-20 — Multi-Day Dry Run Date Range Support
- **Change:** Added `engine/dryrun_range.py` (`resolve_date_range`, `resolve_target_days`, no-lookahead `build_day_levels`, `reset_strategy_day_state`, `aggregate_multiday_summary`), updated `engine/dryrun.py` to fetch 5m bars once and replay day-by-day with daily isolation, added `GET /api/signals` + range validation in `engine/ui.py` & `engine/session.py`, updated `engine/page.html` (`From Date`/`To Date` picker, Quick Range presets, Day-by-Day breakdown table, signal day filter/pagination), and added `tests/test_dryrun_multiday.py`.
- **Result/Error:** `pytest` passed (`28 passed in 8.77s`); `daily_health_check.py` exited `0` (`52 files scanned | 0 syntax errors`); `page.html` JS `node --check` exited `0`.
- **Next:** Restart `start_engine.bat`, hard-refresh `http://127.0.0.1:8800/`, and run a 7-day Dry Run range from `09:15`.

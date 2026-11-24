# STATE — `sunil_backtesting`

- **Branch:** `main` (uncommitted edits across `engine/{bars,dryrun,macro_report,page.html,portfolio,regime,s3_archive,scanner,sector,session,socket_manager,ui}.py`, `strategies/pdh_breakout.py`, `CODEBASE_INDEX.md`, `CODE_HEALTH_REPORT.md`; untracked `engine/dryrun_range.py`, `macro_{compiler,markdown,pdf}.py`, `strategies/pdh_breakout_v1.002.py`, `tests/`, `.ai/`, `GEMINI.md`, `AGENTS.md`, `.github/`).
- **Active Goal:** Restart `start_engine.bat`, hard-refresh UI (`http://127.0.0.1:8800/`), and run a 7-day Dry Run range (`09:15–15:30`) to inspect multi-day signals, per-day breakdown, and Phase 2 strategy behavior.
- **Last Known Working State:** `python -m pytest intraday-engine/intraday-engine/tests -q` -> `28 passed in 8.77s` (2026-11-20); `scripts/daily_health_check.py` -> `52 files scanned | 0 syntax errors`; `page.html` JS `node --check` OK; `pdh_breakout_v1.002.py` passes `6/6` qualification.
- **Build Phases:** Phases 1–4 `done`; Engine Bugs #1–#6 + Multi-Day Dry Run Date Range patched & verified; Phase 5 `not started`.
- **Current Blockers / Warnings:**
  - Restart `start_engine.bat` and hard-refresh browser (`Ctrl+F5`) so the running server and UI reload updated `engine/*` and `page.html`.
  - Note for Phase 2: `pdh_breakout_v1.002.py` `HG2` (`max_chase_atr=0.50`) uses `atr_5m` (same `atr_val` as `HG3`), tightening chase allowance vs Daily ATR.
  - `CODE_HEALTH_REPORT.md` flags 12 bloated files and 1 missing package in `requirements.txt`.
- **Env / Config Notes:** Windows; OpenAlgo Desktop (Groww, Analyze mode ON) required for live/paper/dry-run bar fetch; secrets in `intraday-engine/intraday-engine/.env`; `config.yaml` active strategy is `strategies/pdh_breakout_v1.002.py`.

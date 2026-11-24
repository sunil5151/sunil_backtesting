# BACKLOG — `sunil_backtesting`

## P0
- [IN_PROGRESS] Restart `start_engine.bat`, run 7-day Dry Run date range (from `09:15`), and review/commit pending engine + multi-day + `macro_*` + `tests/` changes.
- [TODO] Review `pdh_breakout_v1.002.py` `HG2` (`max_chase_atr`) scale with `atr_5m` after fresh dry-run output.
- [TODO] Add deterministic backtest regression test on a fixed historical slice (verifying Sharpe, max drawdown, win rate, trade log).

## P1
- [TODO] Implement Phase 5: day report, LLM brief, and shadow comparison (`BUILD.md`).
- [TODO] Sync missing dependency in `intraday-engine/intraday-engine/requirements.txt` flagged by `CODE_HEALTH_REPORT.md`.

## P2
- [TODO] Split oversized modules/functions (`engine/session.py`, `engine/s3_archive.py`, `engine/dryrun.py` size).

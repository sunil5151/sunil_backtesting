# BACKLOG — `sunil_backtesting`

## P0
- [DONE] Integrate 3-Tier NSE Quant Context (`context_engine/`), 2-Button `:8800` UI (`1. Initialize Day` + `2. Save Snapshot Photo`), `strategies/vwap_fade.py`, OpenRouter `.env` alignment, and NSE common-date fix.
- [DONE] Live Groww Market Research connection (`scripts/groww_research.py` + `groww-research` MCP): verified live auth (`expiry: 2026-11-27T06:00:00`) and 5-day candle fetch.
- [DONE] `2026-11-26` Forecast vs. Actual Market Reality Audit & PNG Dashboard (`testing_market_sentiment/output/actual_market_audit_2026-11-26.png`).
- [DONE] Deploy AWS CodeBuild `market-sentiment-0845` + EventBridge Scheduler `market-sentiment-0845-ist` (`08:45 IST` Mon–Fri) + SSM `SecureString` keys -> S3 `sunil-trading-signals/market_sentiment/`.
- [DONE] Upgrade Module 05 to 60-day S3 RAM-only `.csv.gz` cache (`market_sentiment/cache/`) & Module 16 to `EMA-20/50`, `MACD`, `RSI(14)` overbought guard, `ATR%`, `ADX`, 20d `RVOL`/Delivery, and FII 1D/5D OI change.
- [TODO] Re-authenticate Groww session in OpenAlgo Desktop (`http://127.0.0.1:5000`) so Steps 1–3 work alongside `intraday-engine/`.
- [TODO] Decide & plan next phase: run 5-year NSE EOD backfill (`python -m context_engine.step4_validate_5yr --backfill-years 5`) to evaluate Gates 1–5 across `>= 1,000` trading days, and evaluate optional Groq news discovery design.
- [IN_PROGRESS] Restart `start_engine.bat`, run 7-day Dry Run date range (from `09:15`), and commit new `context_engine/` + UI changes once reviewed.
- [TODO] Review `pdh_breakout_v1.002.py` `HG2` (`max_chase_atr`) scale with `atr_5m` after fresh dry-run output.

## P1
- [TODO] Add deterministic backtest regression test on a fixed historical slice (verifying Sharpe, max drawdown, win rate, trade log).
- [TODO] Implement Phase 5: EOD LLM day report and shadow comparison (`BUILD.md`).

## P2
- [TODO] Split pre-existing oversized modules (`engine/page.html`, `engine/session.py`, `engine/s3_archive.py`, `engine/dryrun.py`).

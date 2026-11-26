# STATE — `sunil_backtesting`

- **Branch:** `main` (checkpoint commit `40dda0d`, backup branch `backup/pre-quant-context-head`; uncommitted integration of `plan.md`, `context_engine/`, `config/nifty100_isin_map.csv`, `engine/context_bridge.py`, `strategies/vwap_fade.py`, UI/tests, `testing_market_sentiment/`, `scripts/groww_research.py`, `scripts/test_groww_research.py`).
- **Active Goal:** Deployed and verified zero-EC2 AWS automation in `ap-south-2`: CodeBuild `market-sentiment-0845` (ad-hoc + `08:45 IST` EventBridge `market-sentiment-0845-ist`), SSM `SecureString` keys, S3 outputs (`sunil-trading-signals/market_sentiment/`).
- **Last Known Working State:** Live AWS build `market-sentiment-0845:5231ba4f-3d28-4d6e-8967-fc042d8131f2` `SUCCEEDED` -> uploaded `sentiment_dashboard_2026-11-26_22-57-04.png` (`499,145` bytes) + HTML/JSON/CSVs to S3; `test_pipeline.py` (`5 passed`), `test_groww_research.py` (`3 passed`), `daily_health_check.py` OK.
- **Build & Validation Status:** Phases 1–4 `done`; 3-Tier Quant Context & 2-Button UI `done` (Shadow Display Mode); `step4_validate_5yr --quick` -> `104` days, `2/5` gates passed (`phase2_unlocked: false`).
- **Current Blockers / Warnings:**
  - OpenAlgo Desktop (`127.0.0.1:5000`) internal Groww session expired (Steps 1–3 defaulted `False` in notebook until re-login).
  - Phase 2 live context gating stays locked (`Shadow Mode`) until 5-year backfill (`--backfill-years 5`) passes all 5 validation gates.
- **Env / Config Notes:** Root `.env` holds `OPENALGO_API_KEY`, `GROWW_API_KEY`, `GROWW_ACCESS_SECRET`, `FRED_API_KEY`, `OPENROUTER_API_KEY`, `S3_*`, `AWS_*`; global `C:\Users\sunil\.gemini\config\mcp_config.json` registers `groww-research`; Windows Python `3.13.2`, `numpy 2.2.4`, `pandas 2.3.2`.

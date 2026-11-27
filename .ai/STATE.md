# STATE — `sunil_backtesting`

- **Branch:** `main` (commit `e749a0c` + uncommitted `testing_market_sentiment/` S3 60d cache, Module 16 indicators, and zero-disk timestamped S3 test-run uploads).
- **Active Goal:** Deployed and verified zero-EC2 AWS automation in `ap-south-2` (`market-sentiment-0845` + EventBridge `08:45 IST`) plus zero-disk laptop test runs uploading directly to `s3://sunil-trading-signals/market_sentiment/test_runs/`.
- **Last Known Working State:** `testing_market_sentiment/test_pipeline.py` (`8 passed in 3.80s`); live zero-disk run uploaded 6 timestamped files (`370.3 KiB` PNG + HTML/JSON/3 CSVs) directly to `market_sentiment/test_runs/2026-11-27/2026-11-27_10-33-09/` (`local=0, s3=6`); 60d S3 cache (`154.5 KiB`) hit in `4.94s`; `daily_health_check.py` OK (`68 files | 0 syntax errors`).
- **Build & Validation Status:** Phases 1–4 `done`; 3-Tier Quant Context & 2-Button UI `done` (Shadow Mode); `step4_validate_5yr --quick` -> `104` days, `2/5` gates passed (`phase2_unlocked: false`).
- **Current Blockers / Warnings:**
  - OpenAlgo Desktop (`127.0.0.1:5000`) internal Groww session expired (Steps 1–3 offline until re-login).
  - Phase 2 live context gating stays locked (`Shadow Mode`) until 5-year backfill (`--backfill-years 5`) passes all 5 validation gates.
  - `intraday-engine/config.yaml` still has `square_off: '15:15'` vs Groww `15:05` cut-off (untouched per user scope).
- **Env / Config Notes:** Root `.env` holds `OPENALGO_API_KEY`, `GROWW_API_KEY`, `GROWW_ACCESS_SECRET`, `FRED_API_KEY`, `OPENROUTER_API_KEY`, `S3_*`, `AWS_*`; `registry.json` defaults to `SAVE_OUTPUT_FILES=false`, `UPLOAD_OUTPUTS_TO_S3=true`, while `buildspec.yml` passes `--save-local --no-s3-upload`.

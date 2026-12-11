# STATE — `sunil_backtesting`

- **Branch:** `main` (local restructure Phases 1–3 in progress; uncommitted; prior push `6a6ed3d`).
- **Active Goal:** Modular monorepo restructure (`packages/`, `shared_data/`, `docs/`, `tools/`) + `pyproject.toml` + `tools/export_package.py` so each subsystem is cleanly importable and exportable.
- **Last Known Working State:**
  - `pytest` (`python -m pytest -q` across all 4 packages) + `tools/daily_health_check.py` verified after restructure.
  - `Market Intelligence Database` (`7` tabs, `496` sessions, `87,565` `Stock_Daily` rows) + `sector_study_dashboard.html` (`432,220` bytes); Phase 4 Gate **`PASS`**.
- **Build & Validation Status:** Phases 1–4 engine `done`; 3-Tier Quant Context `done` (Shadow Mode, `step4_validate_5yr --quick` `2/5` gates); restructure Phases 1–3 `done`, Phase 4 (export smoke test + commit/push) pending.
- **Current Blockers / Warnings:**
  - Update AWS CodeBuild `market-sentiment-0845` buildspec path from `testing_market_sentiment/buildspec.yml` to `packages/market_sentiment/buildspec.yml` and ensure `S3_BUCKET_NAME` env var is set before pushing.
  - Update local `C:\Users\sunil\.gemini\config\mcp_config.json` path from `scripts/groww_research.py` to `packages/groww_research/client.py` (or `-m groww_research`).
- **Env / Config Notes:** Root `.env` (gitignored) holds real keys; `.env.example` documents all `15` vars.

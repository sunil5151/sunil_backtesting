# `sunil_backtesting` — Modular NSE Quant, Paper Engine & Market Intel Suite

> **Research & Paper-Trading Only:** Built for Indian equities (NSE). The intraday engine runs strictly in OpenAlgo **Analyze (paper) mode**, several statistical gates remain in **Shadow Mode**, and all failures/bugs are documented openly in [docs/LESSONS_LEARNED.md](docs/LESSONS_LEARNED.md).

---

## Pick What You Need

This repository contains **4 independent, importable, and exportable packages** under `packages/`:

| Package | What It Does | Status | Install Extra | Export Command | Docs |
|---|---|---|---|---|---|
| **`groww_research`** | Read-only Groww Trading API v1 client, CLI & Stdio MCP server | `3/3` tests pass | `.[groww]` | `python tools/export_package.py groww_research --out <dir>` | [README](packages/groww_research/README.md) |
| **`market_intel_db`** | 2-year NSE + Global 7-tab Google Sheets DB, 2-layer CA adjuster & HTML dashboard | `13/13` tests + Phase 4 `PASS` | `.[intel]` | `python tools/export_package.py market_intel_db --out <dir>` | [README](packages/market_intel_db/README.md) |
| **`market_sentiment`** | 22-module market sentiment pipeline, 60d S3 RAM cache & AWS CodeBuild job | `8/8` tests + AWS live | `.[sentiment]` | `python tools/export_package.py market_sentiment --out <dir>` | [README](packages/market_sentiment/README.md) |
| **`intraday_engine`** | Paper NSE intraday engine (`:8800` UI), Strategy Socket, dry-run & 3-tier quant context | `36/36` tests + Shadow Mode | `.[engine]` | `python tools/export_package.py intraday_engine --out <dir>` | [README](packages/intraday_engine/README.md) |

---

## Two Ways to Use This Repo

### Option 1 — Install & Import Inside This Workspace
```bash
git clone https://github.com/sunil5151/sunil_backtesting.git
cd sunil_backtesting
cp .env.example .env

# Install one package or all of them
pip install -e ".[groww]"      # or .[intel], .[sentiment], .[engine], .[all]
```

### Option 2 — Export Any Single Package Into Your Own Project
```bash
# List exportable packages
python tools/export_package.py --list

# Export one self-contained package + requirements.txt + trimmed .env.example
python tools/export_package.py groww_research --out ../my_project
```
Exporting strips local DBs, logs, scan archives, and `.env` secrets, and automatically includes `shared_data/nifty100_isin_map.csv` if the package requires it (`market_sentiment`, `intraday_engine`).

---

## Navigation & Context

- **Architecture & File Map:** [docs/REPO_MAP.md](docs/REPO_MAP.md)
- **Mistake Register (Never-Repeat Rules):** [docs/LESSONS_LEARNED.md](docs/LESSONS_LEARNED.md)
- **Chronological Build Story:** [docs/BUILD_JOURNAL.md](docs/BUILD_JOURNAL.md)
- **Run All Tests:** `python -m pytest -q`
- **Run Health Check:** `python tools/daily_health_check.py`

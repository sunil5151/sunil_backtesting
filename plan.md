# Portable Master Plan: NSE 3-Tier Quant Context & Execution Engine

## 0. Integration Notes for `sunil_backtesting`

- **OpenAlgo Single Gateway (`engine/oa.py`):** Replaces `SmartAPI` completely for Phase 2 (`09:08` pre-open quotes via `multiquotes`, live LTP WebSocket stream, `5m`/`1D` history bars, and Analyze-mode-locked paper orders). Step 1A/1B collectors (`nsearchives.nseindia.com`, Yahoo v8, FRED, RSS) run cleanly in `context_engine/` without violating `oa.py`'s OpenAlgo boundary.
- **Unified `:8800` UI (`engine/page.html`):** Replaces a separate `Streamlit :8501` process so the single-process engine stays under the `150 MB` RAM budget. Heavy daily pipeline steps (`1A -> 1B -> 2A -> 2B -> 3`) execute inside a short-lived subprocess (`python -m context_engine.runner`) triggered by **Button 1 (`Initialize Day`)**, and **Button 2 (`Save Snapshot Photo`)** captures full-page PNG + JSON snapshots for daily review.
- **Groww-Safe Square-Off (`14:55 IST`):** Retains `14:55 IST` square-off and `15:00 IST` flat confirmation (`config.yaml`), avoiding Groww's `15:05 IST` auto-square-off penalty (`₹50 + GST`).
- **Python `3.13` + NumPy `2.2` Validation (`step4_validate_5yr.py`):** Uses pure vectorized `pandas`, `numpy`, and `scipy.stats` (`spearmanr`, `ttest_1samp`) instead of `vectorbt` (`numba` incompatibility on Python `3.13` / NumPy `2.2`).

---

> **Portability Note:** Copy this file (`plan.md`) into any new project root to recreate the complete architecture, data contracts, OpenRouter NLP scoring spec, validation gates, and setup templates from scratch.

---

## 1. Project Scope, Core Invariants & Capital Constraints

- **Phase 1 Objective:** Build a **3-Tier Indian NSE Market Context Engine** (`Market -> 10 NSE Sectors -> 100 Liquid Nifty 100 Stocks`) ready every morning at **`08:50 IST`**, outputting continuous **`[-1.0, +1.0]`** directional scores and explicit **`NaN`** for missing data.
- **Validation-First Rule:** Prove all **5 historical validation gates** across `5` years of free NSE EOD data **before** enabling any Phase 2 live intraday strategy.
- **Zero Hardcoded `if/else` Spaghetti:** All numeric scoring uses rolling Z-scores, cross-sectional ranks, and `tanh` scaling (`[-1.0, +1.0]` + `NaN`). Never replace `NaN` with `0.0`.
- **Strict Isolation & No LLM Math:**
  - OpenRouter (`OPENROUTER_API_KEY`) is strictly quarantined to **text parsing, sentiment scoring, and writing a 3-line morning summary** (`verified = false`).
  - OpenRouter **never** computes numeric price/flow/sector scores or backtest metrics.
- **Capital & Infrastructure Baseline:**
  - **Software & Infra Cost:** **`₹0/month`** compute (local Windows PC, `4–8 GB` RAM) + pennies/month for `1` daily OpenRouter call.
  - **Trading Capital:** `₹50,000` MIS equity cash — explicitly classified as **reusable R&D IP** built to scale later to `₹5L–₹25L+`.

---

## 2. End-to-End Architecture Diagram

```mermaid
flowchart TD
    S1A["Step 1A: Fresh Number Inputs (T-1 19:00 and T 08:45 IST)"]
    S1B["Step 1B: Fresh Text Inputs (T 08:45 IST)"]

    S2A["Step 2A: Python + pandas/scipy Engine (5 Numeric Params in -1 to +1 or NaN)"]
    S2B["Step 2B: OpenRouter LLM Engine (1 Text Param in -1 to +1 or NaN + Summary)"]

    S3["Step 3: 08:50 IST 3-Tier Output (Market + 10 Sectors + 100 Stocks Parquet + Unified :8800 UI)"]
    S4["Step 4: 5-Year Historical Validation Gate (5 Quantitative Pass Criteria)"]
    P2["Phase 2: Live 100-Stock 5m Radar (Trend ORB/PDH vs VWAP Fade via OpenAlgo)"]

    S1A --> S2A
    S1B --> S2B
    S2A --> S3
    S2B --> S3
    S3 --> S4
    S4 --> P2
```

---

## 3. Integrated Project Directory Structure

```text
intraday-engine/intraday-engine/
├── .env.example                        # OpenRouter + optional API keys template
├── config/
│   └── nifty100_isin_map.csv           # symbol, isin, bse_code, sector, sector_index, engine_symbol
├── context_engine/
│   ├── __init__.py
│   ├── settings.py                     # Paths, 10 NSE sector mapping, .env settings
│   ├── universe_builder.py             # Official Nifty 100 ISIN & 10-sector map builder
│   ├── step1a_nse_archives.py          # Official NSE EOD archives (delivery %, indices, FII/DII, UDiFF)
│   ├── step1a_global_macro.py          # 08:45 IST Global macro + USD/INR Parquet writer (stale/phantom guards)
│   ├── step1b_fetch_text.py            # Verified RSS (<16h) + optional NewsData/Marketaux + <15KB slicer
│   ├── step2a_quant_matrix.py          # Pure-math 5 numeric factors ([-1.0, +1.0] / NaN)
│   ├── step2b_openrouter_scorer.py     # 1 OpenRouter JSON call + Pydantic validation + confidence weights
│   ├── step3_context_builder.py        # Joins 2A + 2B -> context_YYYY-MM-DD.parquet/.json + allowed_mode
│   ├── step4_validate_5yr.py           # 5-year vectorized pandas + SciPy Spearman IC validation suite
│   ├── runner.py                       # Orchestrates daily Steps 1A-3 subprocess
│   └── snapshotter.py                  # Full-page PNG screenshot + JSON archive for daily review
├── engine/
│   ├── context_bridge.py               # Zero-pandas bridge connecting :8800 UI to context_engine/
│   ├── page.html                       # Unified UI with Initialize Day + Save Snapshot Photo buttons
│   └── ...                             # Existing paper-trading engine modules (untouched DB/archives)
├── strategies/
│   ├── pdh_breakout_v1.002.py          # Existing Trend Breakout strategy
│   ├── orb_breakout.py                 # Existing Opening Range Breakout strategy
│   └── vwap_fade.py                    # Strategy B: Failed ORH/ORL Mean-Reversion to VWAP
└── data/
    └── quant_context/                  # Gitignored quant data lake (raw, text_inputs, text_scores, factors, context, results, snapshots)
```

---

## 4. Tech Stack, Verified Sources & Rejected Components

### Active Tech Stack (Verified & `₹0` Infrastructure)

| Layer | Component / Source | Role | Cost |
|---|---|---|---|
| **NSE Historical & EOD** | Official NSE Archives (`nsearchives.nseindia.com`) | `sec_bhavdata_full` (Delivery % + OHLCV + Breadth), `UDiFF Bhavcopy`, `ind_close_all` (10 NSE Sectors + Nifty 50 + India VIX), `fao_participant_oi` (FII/DII OI) | `₹0` (No key) |
| **Global Macro & FX** | Yahoo v8 Chart API + FRED | `^GSPC`, `^IXIC`, `^VIX`, `DX-Y.NYB`, `INR=X` (`USD/INR`), `DGS10` (US 10Y) — strict `<24h` + phantom-bar drop to `NaN` | `₹0` (No key) |
| **Pre-Open & Live `5m`** | OpenAlgo Desktop (`engine/oa.py`, Groww Analyze Mode) | Phase 2: `09:08 IST` Pre-Open quotes, LTP WebSocket stream, `5m` bars, paper order execution | `₹0/mo` |
| **Verified Text Feeds** | Livemint Markets RSS, ET Markets RSS, domain-filtered Google News India RSS | Overnight macro & market wrap (`<16h` strict `pubDate` gate; Google News restricted to `business-standard.com`, `reuters.com`, `livemint.com`) | `₹0` (No key) |
| **Optional Free News APIs** | `NewsData.io` (`200` req/day) / `Marketaux` | Structured overnight JSON (`country=in`) or large-cap entity sentiment without scraping | `₹0` (Free tier) |
| **Manual Transcripts** | `data/quant_context/text_inputs/manual_drop/` | Accepts multi-hour `.txt` dumps safely via automatic `<15 KB` pre-slicing | `₹0` |
| **LLM Engine (Step 2B)** | **OpenRouter** (`openai/gpt-4o-mini` / `z-ai/glm-5.3-flash`) | Single JSON-mode extraction + sentiment scoring (`temperature=0.0`) + 3-line morning summary | Pennies/mo (`1` call/day) |
| **Quant & UI Stack** | `pandas`, `numpy`, `pyarrow`, `scipy`, `pandas-ta`, `pydantic`, `playwright`, `pillow` | Parquet I/O, Z-scores/ranks, `tanh` scaling, 5-year validation, unified `:8800` UI & PNG snapshots | `₹0` |

### Explicitly Rejected Components (Do Not Re-Introduce)

| Rejected Component | Exact Reason for Rejection |
|---|---|
| **`yfinance` for NSE equities / `5m`** | Throttled with `HTTP 429`, survivorship bias, broken Indian splits/demergers, `60`-day `5m` history limit, phantom timestamps |
| **`Moneycontrol RSS`** | Serves stale `2024` articles with `200 OK` |
| **Direct `api.bseindia.com` scraping** | Blocked with `HTTP 403 Access Denied` Akamai WAF |
| **`Groq`** | Excluded per architecture decision; OpenRouter standardized |
| **AI Agent crunching numeric matrices** | Pretraining look-ahead leakage and non-deterministic float hallucinations |
| **`LightGBM` in Phase 1** | Premature overfitting risk; gated until `5`-year linear out-of-sample `Spearman IC > 0.03` is proven |
| **Unsliced `>100 KB` LIVE TV dumps** | Overflows LLM context limits, injects post-`09:15` mid-session hindsight noise |
| **`SmartAPI` / `vectorbt` / separate `Streamlit :8501`** | Replaced by OpenAlgo (`oa.py`), vectorized `pandas` + `scipy.stats`, and unified `:8800` UI to preserve single-gateway & `150 MB` RAM rules |

---

## 5. Step-by-Step Specification & 5 Historical Validation Gates

### Step 1A + Step 2A: 5 Quantitative Parameters (`[-1.0, +1.0]` / `NaN`)
1. **Trend (`market_trend`, `sector_trend`, `stock_trend`):** `20D/50D` EMA slope + `ADX(14)` -> `[-1.0, +1.0]` + state label (`UPTREND`, `DOWNTREND`, `CHOPPY`).
2. **Volatility (`volatility_regime`):** `India VIX` + `Nifty 14D ATR%` + `CBOE VIX` -> `LOW_VOL`, `NORMAL_VOL`, or `HIGH_VOL`.
3. **Volume & Delivery Quality (`rvol_delivery`):** `Volume / 20D Avg Volume` (`RVOL`) + NSE Delivery % Z-score.
4. **Institutional Flow & FX (`flow_fx_sentiment`):** `FII/DII` 5-day rolling net futures OI Z-score + NSE Advance/Decline Breadth + `USD/INR` (`INR=X`) + `US 10Y` pressure.
5. **Sector & Stock Relative Strength (`sector_rs`, `stock_rs_vs_sector`):** Cross-sectional percentile rank Z-score of 10 NSE sectors vs Nifty 50 and 100 stocks vs their sector.

### Step 4: 5 Mandatory Historical Validation Gates (Before Phase 2 Live Gating)

| Gate # | Validation Test | Minimum Pass Requirement |
|---:|---|---|
| **1** | **Trend Separation** | Mean `T+1` & `T+5` Nifty return on `UPTREND` days clearly exceeds `DOWNTREND` days |
| **2** | **Choppy Filter** | Breakout trades fail significantly more often on `CHOPPY` days than `TRENDING` days |
| **3** | **Volatility Calibration** | Realized intraday range `(High - Low) / Open` on `HIGH_VOL` days is `>= 1.5x` wider than `LOW_VOL` |
| **4** | **Sector Spread** | Top-2 ranked sectors beat Bottom-2 ranked sectors over `T+5` (`Spearman IC > 0.03`) |
| **5** | **Stock Spread** | Top-5 ranked stocks beat Bottom-5 ranked stocks across `100` stocks (`Spearman IC > 0.03`, `t > 2.0`) |

---

## 6. Phase 2 Execution Economics (`₹50,000` MIS, Groww Analyze Mode)

- **Strategy A (`PDH Breakout` / `Trend ORB`):** Active on `TREND_LONG` / `TREND_SHORT`.
- **Strategy B (`vwap_fade.py` — Failed ORH/ORL Mean-Reversion):** Active on `MEAN_REVERSION_ONLY` / `CHOPPY`.
- **Risk & Square-Off:** `₹500` risk per trade, `min_stop_pct = 0.008` for `vwap_fade`, `₹83,333` notional cap, `₹1,500` daily loss limit, square-off **`14:55 IST`** (`15:00` flat verify).

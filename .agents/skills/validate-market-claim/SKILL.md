---
name: validate-market-claim
description: >-
  Validate any market prediction, sector/stock claim, or engine table against
  real Groww API prices (Signal Date -> Target Date), compare against Nifty 50,
  and log plain-English results to the Simple_View tab in Google Sheets.
---

# Validate Market Claim

Use this skill whenever the user gives you a market prediction, analyst/news
claim, or engine sector table with a `Signal Date` and `Target Date`, and asks
you to check what actually happened in the market.

## Target Google Sheet
- **Spreadsheet ID:** `1Wyzz2ek4HVheJ38jqPfZG_RbHlQgEPpo3l5rViDBcok`
- **Primary Tab:** `Simple_View`
- **Columns (`A:M`):**
  `Rank | Sector | Engine Composite | Engine Trend | Signal Date | Signal Close | Target Date | Target Close | Sector Move % | Nifty 50 Move % | Verdict | Classification | Class Result`

## Step-by-Step Procedure

### 1. Parse the Claim & Dates
Extract:
- **Signal Date** (the date the prediction/signal was made, EOD close).
- **Target Date** (the trading session being checked).
- **Claimed Direction / Ranking** (e.g. "Realty will lead", "IT will fall", or an Engine table).

If `Signal Date` or `Target Date` is missing or invalid (e.g., weekend/future/non-existent date), stop and ask the user to clarify.

### 2. Verify Groww API Connection
Run:
```powershell
python scripts/groww_research.py auth-check
```
- If `connected: true`, proceed with Groww API.
- If `HTTP 403` / expired, inform the user to approve today's Groww API session in Groww Web (`Settings -> Trading APIs`), and wait (do not silently substitute sources unless authorized).

### 3. Pull Signal & Target Closes
Use `scripts/groww_research.py` (`GrowwResearchClient.get_historical_candles`, `exchange="NSE"`, `segment="CASH"`, `interval_minutes=1440`).

**Groww Sector & Benchmark Symbols:**
- `Nifty 50` -> `NIFTY`
- `Realty` -> `NIFTYREALTY`
- `FMCG` -> `NIFTYFMCG`
- `FinServ` -> `FINNIFTY`
- `Bank` -> `BANKNIFTY`
- `Pharma` -> `NIFTYPHARMA`
- `Auto` -> `NIFTYAUTO`
- `IT` -> `NIFTYIT`
- `Energy` -> `NIFTYENERGY`
- `Metal` -> `NIFTYMETAL`
- `Infra` -> **Yahoo Finance `^CNXINFRA`** (Groww rejects `NIFTYINFRA` / `CNXINFRA` with `HTTP 400`).
- Individual NSE stocks -> exact trading symbol (e.g., `RELIANCE`, `TCS`).

Compute for each item and `Nifty 50`:
$$\text{Move \%} = \frac{\text{Target Close} - \text{Signal Close}}{\text{Signal Close}} \times 100$$

### 4. Classify & Score the Verdict (Adaptive Bandwidth vs. Nifty 50)
First, classify each score on the `-1.00` to `+1.00` scale:
- **`+0.50` to `+1.00`:** `Strong Bullish`
- **`+0.15` to `+0.49`:** `Mild Bullish`
- **`-0.14` to `+0.14`:** `Choppy / Neutral`
- **`-0.15` to `-0.49`:** `Mild Bearish`
- **`-0.50` to `-1.00`:** `Strong Bearish`

Next, pick the **Adaptive Bandwidth** based on `|Nifty 50 Move %|` (`M`):
- **Low Move Day (`M < 0.75%`):** `T_strong = 0.20%`, `T_neutral = 0.35%`
- **Normal Move Day (`0.75% <= M <= 1.50%`):** `T_strong = 0.25%`, `T_neutral = 0.50%`
- **High Move Day (`M > 1.50%`):** `T_strong = 0.35%`, `T_neutral = 0.75%`

Compute `Excess = Sector Move % - Nifty 50 Move %`, then score **`Class Result` (`TRUE` / `FALSE`)**:
- `Strong Bullish`: `TRUE` if `Excess >= +T_strong`
- `Mild Bullish`: `TRUE` if `Excess >= 0.00%`
- `Choppy / Neutral`: `TRUE` if `|Excess| <= T_neutral`
- `Mild Bearish`: `TRUE` if `Excess <= 0.00%`
- `Strong Bearish`: `TRUE` if `Excess <= -T_strong`

And set `Verdict` in plain English (`Beat Market (+X.XX%)` or `Lagged Market (-X.XX%)`).

### 5. Update `Simple_View` in Google Sheets
Use `gsheets` CLI (`gsheets mutate append` for new dates, or `gsheets mutate write` for a specific block). Never delete or overwrite previous dates' rows unless asked.
Include a `Nifty 50 (Overall Market)` benchmark row for each new `Signal Date -> Target Date` batch.

### 6. Report in Plain English
Always summarize simply:
- **What was claimed** (e.g., "Engine/Person X said Realty would lead and Metal would lag").
- **What actually happened** (exact `Signal Close -> Target Close`, `Move %`, and `Nifty 50 Move %`).
- **Clear Verdict:** Hit or Miss, calling out any traps (like a sector closing green only because Nifty 50 rallied).

# AWS S3 MACRO COMPILED DRY-TESTING REPORT — 2026-11-11 (09:40 to 15:30 IST)

> **Mode:** `DRYRUN` | **Testing Date:** `2026-11-11` | **Window:** `09:40 IST` to `15:30 IST` | **S3 Bucket:** `sunil-trading-signals` (`ap-south-2`)

## Architecture, File Naming & Strategy Configuration

- **Macro PDF File (Compiled):** `scans/2026-11-11/MACRO_DRYRUN_2026-11-11_09-40_to_15-30_20Scans_83Signals_0Passed.pdf`
- **Macro Markdown File (Compiled):** `scans/2026-11-11/MACRO_DRYRUN_2026-11-11_09-40_to_15-30_20Scans_83Signals_0Passed.md`
- **Micro S3 Files (Alag-Alag Har 5m Candle):** `scans/2026-11-11/<HH-MM>_Scan_71Stocks_<S>Signals_<P>Passed.json` (Total `20` Micro JSON files)
- **Live vs Dry Testing Rule:** Live trading candle-by-candle real time chalta hai, isliye live me sirf Micro files banti hain (Macro nahi). Dry Testing me poora date + time period replay hota hai, isliye Micro files ke saath ye Macro `.md` + `.pdf` files banti hain.
- **Context Note:** Compiled from 20 Micro 5m S3 scans for 2026-11-11 (09:40-15:30 IST).

### Strategy: `PDH Breakout` (`strategies/pdh_breakout_v1.002.py`)

- **Timeframe / Lookback:** `5m` | Lookback `50` bars | Sides `LONG, SHORT` | Active Regimes `TREND_UP, TREND_DOWN` (`CHOPPY` blocked)
- **Strategy Params:** `entry_start=09:15`, `entry_cutoff=14:30`, `squareoff_time=15:15`, `vwap_tolerance_pct=0.0005`, `buffer_pct=0.0003`, `vol_mult=1.2`, `vol_mult_strong=1.5`, `vol_baseline_sessions=15`, `rvol_min=0.65`, `rvol_strong=1.0`, `sector_rs_threshold_pct=0.25`, `min_confidence_score=70.0`, `max_chase_atr=0.5`, `atr_length=14`, `atr_stop_mult=0.5`, `min_stop_pct=0.002`, `max_stop_pct=0.015`, `target_r=2.0`, `min_rr=1.0`, `breakeven_at_r=1.0`, `cooldown_bars=3`, `adx_min=18.0`, `block_on_raw_choppy=True`, `breakeven_offset_pct=0.0`, `max_open_positions=5`, `min_capital=10000.0`, `require_level_test=True`, `risk_per_trade_pct=0.01`
- **Risk Rules:** Capital `Rs.50,000` | Product `MIS` (`5.0x`) | Risk/Trade `Rs.500` (Min `Rs.300`) | Notional Cap `Rs.83,333` | Max Open `3` | Max/Sector `2` | Max/Day `6` | Daily Loss Limit `Rs.1,500`

## 1. Macro Executive Summary & 8-Check Bottleneck Analysis

| Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| Testing Date & Window | 2026-11-11 (09:40 - 15:30 IST) | Micro S3 Scans Compiled | 20 JSON files (71 kept stocks/scan) |
| Total Signals Evaluated | 83 signals | Passed (WOULD TRADE) | 0 signal(s) (0.0%) |
| Rejected Signals | 83 signals (100.0%) | Regimes Observed | TREND_UP:19, CHOPPY:1 |

### Simulated Trade Execution & Outcome

- Session Summary Log: Dry run complete for 2026-11-11 (09:15–15:30): 75 bars, 0 would trade, 83 rejected | Trades: 0, Net P&L: ₹+0.00 (+0.00R). Bars discarded.

### Time-of-Day Breakdown (IST)

| Time Period (IST) | S3 Scans | Signals Eval | Passed | Rejected | Pass % |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Morning (09:15 - 11:30) | 10 | 28 | 0 | 28 | 0.0% |
| Midday (11:30 - 13:30) | 9 | 55 | 0 | 55 | 0.0% |
| Afternoon (13:30 - 15:30) | 1 | 0 | 0 | 0 | 0.0% |

### 8-Check Bottleneck Analysis (All Signals Combined)

| Step | Check Name | Passed | Failed | Pass % | Kya Samjha (Bottleneck Insight) |
| :---: | :--- | ---: | ---: | ---: | :--- |
| #1 | HG1_REGIME_ALIGNMENT | 83 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #2 | HG2_BREAKOUT_TRIGGER | 0 | 83 | 0.0% | MAIN BOTTLENECK (83 fails: 83 <=14:15, 0 >14:15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | 57 | 26 | 68.7% | Moderate filter (26 fails: 26 <=14:15, 0 >14:15) |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | 32 | 51 | 38.6% | Moderate filter (51 fails: 51 <=14:15, 0 >14:15) |
| #5 | WC1_SLOT_VOLUME | 64 | 19 | 77.1% | Moderate filter (19 fails: 19 <=14:15, 0 >14:15) |
| #6 | WC2_DAY_RVOL | 78 | 5 | 94.0% | Moderate filter (5 fails: 5 <=14:15, 0 >14:15) |
| #7 | WC3_VWAP_ALIGNMENT | 70 | 13 | 84.3% | Moderate filter (13 fails: 13 <=14:15, 0 >14:15) |
| #8 | WC4_SECTOR_STRENGTH | 83 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #9 | CG_WEIGHTED_CONFIDENCE | 64 | 19 | 77.1% | Moderate filter (19 fails: 19 <=14:15, 0 >14:15) |
| #10 | Sizing & Risk Gate | 83 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |

## 2. Market Regime Dissection — Engine Ne Market Ko 'Kya Samjha' Aur 'Kyun Samjha'

### Box A: Engine Ka Current Formula / Approach (`engine/regime.py` + `config.yaml`)

1. **ADX(14) on 5m NIFTY:** Agar `ADX < 20` ho → Weak Trend / Choppy Vote #1.
2. **Session Mean & Crosses(12):** Typical Price `(H+L+C)/3` ka expanding mean from `09:15`. Last 12 bars me close `>= 4` baar Session Mean cross kare → Choppy Vote #2.
3. **Universe Breadth (Adv/Dec vs PDC):** Agar `0.80 <= Breadth <= 1.25` ho → Choppy Vote #3 (`>1.0` Bullish, `<1.0` Bearish).
4. **Decision Rule:** Agar `>= 2` Choppy Votes lage → `Raw = CHOPPY`. Warna agar `NIFTY Close > Session Mean & Breadth > 1.0` → `Raw = TREND_UP`; agar `NIFTY Close < Session Mean & Breadth < 1.0` → `Raw = TREND_DOWN`; warna (dono disagree karein) → `Raw = CHOPPY`.
5. **2-Bar Confirmation:** Active Regime tabhi badalta hai jab naya Raw Regime lagatar `2` consecutive 5m bars (`confirm_bars=2`) par aaye.

### Box B: Real Data Se Nikle Key Approach Insights (Baad Me Tune Karne Ke Liye)

- 1. Low-ADX Trend Calls: Is period me 0/20 scans me ADX(14) < 20 tha, fir bhi engine ne market ko TREND mana (kyunki Crosses < 4 aur Breadth 0.80-1.25 ke bahar tha, so sirf 1/3 choppy vote laga).
- 2. Raw vs Active (2-Bar Delay): 0/20 scans me Raw Regime Active Regime se alag tha (None).
- 3. 'Else' Branch CHOPPY Triggers: 1/20 scans me Choppy Votes < 2 hone ke bawajood Raw=CHOPPY aaya kyunki NIFTY Close Session Mean ke doosri taraf gaya jabki Breadth alag side thi (15:30).
- 4. Note on Missing Bar Gaps: Jahan 5m bar par 0 stocks ARMED the (ya regime CHOPPY tha), wahan S3 me alag signal-scan JSON save nahi hota (isliye activity feed me unka summary dikhta hai, aur last bar hamesha save hota hai).

| Time | NIFTY% | ADX14 | SessMean | Cross | Breadth (A/D) | Kya Samjha | Kyun Samjha (Exact Inputs & Rule) |
| :---: | ---: | ---: | ---: | :---: | :---: | :--- | :--- |
| 09:40 | +1.40% | 48.10 | 25353.9 | 2 | 4.917 (59/12) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25353.9) & Breadth 4.917 > 1.0 -> Raw=TREND_UP. |
| 09:45 | +1.47% | 50.50 | 25362.8 | 2 | 4.917 (59/12) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25362.81) & Breadth 4.917 > 1.0 -> Raw=TREND_UP. |
| 09:50 | +1.43% | 52.76 | 25369.4 | 2 | 5.364 (59/11) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25369.4) & Breadth 5.364 > 1.0 -> Raw=TREND_UP. |
| 10:55 | +1.29% | 51.81 | 25361.8 | 1 | 3.118 (53/17) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25361.85) & Breadth 3.118 > 1.0 -> Raw=TREND_UP. |
| 11:00 | +1.34% | 51.99 | 25362.6 | 1 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25362.59) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 11:05 | +1.35% | 52.17 | 25363.4 | 1 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25363.38) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 11:10 | +1.34% | 52.35 | 25364.2 | 1 | 3.176 (54/17) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25364.19) & Breadth 3.176 > 1.0 -> Raw=TREND_UP. |
| 11:15 | +1.32% | 51.93 | 25364.7 | 1 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25364.67) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 11:20 | +1.35% | 51.86 | 25365.4 | 1 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25365.37) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 11:25 | +1.33% | 51.79 | 25365.9 | 1 | 2.684 (51/19) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25365.94) & Breadth 2.684 > 1.0 -> Raw=TREND_UP. |
| 11:30 | +1.28% | 51.09 | 25366.1 | 1 | 2.333 (49/21) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25366.13) & Breadth 2.333 > 1.0 -> Raw=TREND_UP. |
| 11:35 | +1.37% | 50.66 | 25366.6 | 1 | 2.684 (51/19) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25366.62) & Breadth 2.684 > 1.0 -> Raw=TREND_UP. |
| 11:40 | +1.37% | 50.28 | 25367.3 | 1 | 2.889 (52/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25367.35) & Breadth 2.889 > 1.0 -> Raw=TREND_UP. |
| 11:45 | +1.35% | 49.99 | 25368.0 | 0 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25367.99) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 11:50 | +1.38% | 49.65 | 25368.6 | 0 | 3.176 (54/17) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25368.59) & Breadth 3.176 > 1.0 -> Raw=TREND_UP. |
| 11:55 | +1.34% | 49.26 | 25369.0 | 0 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25369.05) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 12:00 | +1.39% | 48.30 | 25369.5 | 0 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25369.55) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 12:05 | +1.37% | 47.41 | 25370.1 | 0 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25370.09) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 12:10 | +1.32% | 45.54 | 25370.3 | 0 | 2.944 (53/18) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25370.31) & Breadth 2.944 > 1.0 -> Raw=TREND_UP. |
| 15:30 | +0.84% | 34.19 | 25298.9 | 0 | 1.800 (45/25) | Active: CHOPPY<br>(Raw: CHOPPY) | Choppy 0/3 (<2), par NIFTY Close slipped below SessMean 25298.93 while Breadth 1.8 > 1.0 -> 'else' branch se Raw=CHOPPY. |

## 3. Sector Rotation Dissection — Engine Ne Sectors Ko 'Kya Samjha' Aur 'Kyun Samjha'

> `Sector Return % = median(member return vs PDC)` | `RS % = Sector Return % - NIFTY %` | `RS >= +0.25% = STRONG`, `RS <= -0.25% = WEAK`.

| Sector (Eligible) | STRONG Scans | WEAK Scans | NEUTRAL Scans | RS % Range (Period) | Avg RS % |
| :--- | ---: | ---: | ---: | :---: | ---: |
| PSU Bank | 20 | 0 | 0 | +0.47% to +2.44% | +1.78% |
| Pvt Bank | 17 | 0 | 3 | +0.03% to +1.27% | +0.87% |
| Auto | 8 | 3 | 9 | -0.52% to +0.60% | +0.16% |
| FMCG | 6 | 1 | 13 | -0.42% to +0.95% | +0.14% |
| Metal | 0 | 12 | 8 | -0.51% to +0.14% | -0.23% |
| Energy | 0 | 16 | 4 | -0.69% to -0.06% | -0.35% |
| IT | 0 | 20 | 0 | -1.79% to -0.65% | -1.47% |
| Realty | 0 | 20 | 0 | -2.10% to -1.06% | -1.74% |
| Pharma | 0 | 20 | 0 | -2.09% to -0.96% | -1.77% |

### Sector Snapshot @ 09:40 IST | Regime: `TREND_UP` | NIFTY: `+1.40%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | PSU Bank | 7 | +1.99% | +0.59% | STRONG | Rank #1 & RS +0.59% >= +0.25% (Ret +1.99% vs NIFTY +1.40%) -> STRONG (LONG allowed) |
| #2 | Pvt Bank | 9 | +1.45% | +0.05% | NEUTRAL | Rank #2, RS +0.05% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #3 | Metal | 9 | +1.17% | -0.23% | NEUTRAL | Rank #3, RS -0.23% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #4 | FMCG | 10 | +0.98% | -0.42% | WEAK | Rank #4 & RS -0.42% <= -0.25% (Ret +0.98% vs NIFTY +1.40%) -> WEAK (SHORT allowed) |
| #5 | Auto | 5 | +0.88% | -0.52% | WEAK | Rank #5 & RS -0.52% <= -0.25% (Ret +0.88% vs NIFTY +1.40%) -> WEAK (SHORT allowed) |
| #6 | Energy | 9 | +0.85% | -0.55% | WEAK | Rank #6 & RS -0.55% <= -0.25% (Ret +0.85% vs NIFTY +1.40%) -> WEAK (SHORT allowed) |
| #7 | IT | 9 | +0.69% | -0.71% | WEAK | Rank #7 & RS -0.71% <= -0.25% (Ret +0.69% vs NIFTY +1.40%) -> WEAK (SHORT allowed) |
| #8 | Realty | 6 | +0.14% | -1.26% | WEAK | Rank #8 & RS -1.26% <= -0.25% (Ret +0.14% vs NIFTY +1.40%) -> WEAK (SHORT allowed) |
| #9 | Pharma | 7 | -0.33% | -1.73% | WEAK | Rank #9 & RS -1.73% <= -0.25% (Ret -0.33% vs NIFTY +1.40%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 11:30 IST | Regime: `TREND_UP` | NIFTY: `+1.28%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | PSU Bank | 7 | +3.24% | +1.96% | STRONG | Rank #1 & RS +1.96% >= +0.25% (Ret +3.24% vs NIFTY +1.28%) -> STRONG (LONG allowed) |
| #2 | Pvt Bank | 9 | +2.40% | +1.12% | STRONG | Rank #2 & RS +1.12% >= +0.25% (Ret +2.40% vs NIFTY +1.28%) -> STRONG (LONG allowed) |
| #3 | Auto | 5 | +1.51% | +0.23% | NEUTRAL | Rank #3, RS +0.23% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #4 | FMCG | 10 | +1.37% | +0.09% | NEUTRAL | Rank #4, RS +0.09% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | Metal | 9 | +1.00% | -0.28% | WEAK | Rank #5 & RS -0.28% <= -0.25% (Ret +1.00% vs NIFTY +1.28%) -> WEAK (SHORT allowed) |
| #6 | Energy | 9 | +0.90% | -0.38% | WEAK | Rank #6 & RS -0.38% <= -0.25% (Ret +0.90% vs NIFTY +1.28%) -> WEAK (SHORT allowed) |
| #7 | IT | 9 | -0.16% | -1.44% | WEAK | Rank #7 & RS -1.44% <= -0.25% (Ret -0.16% vs NIFTY +1.28%) -> WEAK (SHORT allowed) |
| #8 | Realty | 6 | -0.54% | -1.82% | WEAK | Rank #8 & RS -1.82% <= -0.25% (Ret -0.54% vs NIFTY +1.28%) -> WEAK (SHORT allowed) |
| #9 | Pharma | 7 | -0.59% | -1.87% | WEAK | Rank #9 & RS -1.87% <= -0.25% (Ret -0.59% vs NIFTY +1.28%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 15:30 IST | Regime: `CHOPPY` | NIFTY: `+0.84%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | PSU Bank | 7 | +3.28% | +2.44% | STRONG | Rank #1 & RS +2.44% >= +0.25% (Ret +3.28% vs NIFTY +0.84%) -> STRONG (LONG allowed) |
| #2 | FMCG | 10 | +1.79% | +0.95% | STRONG | Rank #2 & RS +0.95% >= +0.25% (Ret +1.79% vs NIFTY +0.84%) -> STRONG (LONG allowed) |
| #3 | Pvt Bank | 9 | +1.75% | +0.91% | STRONG | Rank #3 & RS +0.91% >= +0.25% (Ret +1.75% vs NIFTY +0.84%) -> STRONG (LONG allowed) |
| #4 | Auto | 5 | +1.44% | +0.60% | STRONG | Rank #4 & RS +0.60% >= +0.25% (Ret +1.44% vs NIFTY +0.84%) -> STRONG (LONG allowed) |
| #5 | Metal | 9 | +0.72% | -0.12% | NEUTRAL | Rank #5, RS -0.12% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | Energy | 9 | +0.56% | -0.28% | WEAK | Rank #6 & RS -0.28% <= -0.25% (Ret +0.56% vs NIFTY +0.84%) -> WEAK (SHORT allowed) |
| #7 | Pharma | 7 | -0.12% | -0.96% | WEAK | Rank #7 & RS -0.96% <= -0.25% (Ret -0.12% vs NIFTY +0.84%) -> WEAK (SHORT allowed) |
| #8 | IT | 9 | -0.85% | -1.69% | WEAK | Rank #8 & RS -1.69% <= -0.25% (Ret -0.85% vs NIFTY +0.84%) -> WEAK (SHORT allowed) |
| #9 | Realty | 6 | -1.26% | -2.10% | WEAK | Rank #9 & RS -2.10% <= -0.25% (Ret -1.26% vs NIFTY +0.84%) -> WEAK (SHORT allowed) |

## 4. Scanner Funnel & Complete 71-Stock Dissection ('Kya Samjha' & 'Kyun Samjha')

> Showing full 71-stock dissection for closing scan @ 15:30 IST.

- **Funnel @ 15:30:** Universe `104` -> Kept `71` (Dropped `33`) -> Outside Window `71` -> Sector Filtered `0` -> Far (>0.5 ATR) `0` -> Outside Top-15 `0` -> Shortlisted `0` -> Armed `0` -> Evaluated `0` (`0` Passed)
- **Most Frequently ARMED Stocks (20 Scans):** INDUSINDBK (16x), ICICIBANK (8x), KOTAKBANK (8x), BHARATFORG (7x), MOTHERSON (5x), BRITANNIA (5x), DABUR (5x), ITC (5x), MARICO (5x), UBL (5x), UNIONBANK (3x), TMPV (3x)
- **Most Frequently SHORTLISTED (Near Arm) Stocks:** ICICIBANK (8x), NESTLEIND (5x), TATACONSUM (5x)

| Try# | Symbol (Sector) | Stage (Kya) | Levels (Rs.) | Kyun Samjha (Why Taken / Why Not Taken) + Min Condition |
| :---: | :--- | :---: | :--- | :--- |
| #1 | ADANIENT<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 2714.50<br>PDH: 2749.5<br>PDL: 2695.0<br>ATR: 68.12 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #2 | ADANIGREEN<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1401.70<br>PDH: 1449.5<br>PDL: 1417.0<br>ATR: 39.02 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #3 | ASHOKLEY<br>(Auto: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 173.90<br>PDH: 178.83<br>PDL: 173.3<br>ATR: 5.23 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #4 | AUBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 951.15<br>PDH: 930.5<br>PDL: 911.2<br>ATR: 28.87 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #5 | AUROPHARMA<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1827.50<br>PDH: 1856.0<br>PDL: 1802.4<br>ATR: 43.13 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #6 | AXISBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1336.40<br>PDH: 1324.0<br>PDL: 1295.2<br>ATR: 27.99 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #7 | BANDHANBNK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 171.55<br>PDH: 168.6<br>PDL: 163.73<br>ATR: 6.2 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #8 | BANKBARODA<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 275.00<br>PDH: 260.01<br>PDL: 248.25<br>ATR: 5.96 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #9 | BANKINDIA<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 150.60<br>PDH: 145.0<br>PDL: 139.06<br>ATR: 4.06 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #10 | BHARATFORG<br>(Auto: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1748.60<br>PDH: 1736.0<br>PDL: 1711.6<br>ATR: 51.31 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #11 | BIOCON<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 368.05<br>PDH: 375.2<br>PDL: 366.35<br>ATR: 9.15 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #12 | BPCL<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 315.25<br>PDH: 318.85<br>PDL: 314.0<br>ATR: 7.96 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #13 | BRITANNIA<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 4820.00<br>PDH: 4830.0<br>PDL: 4742.1<br>ATR: 117.66 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #14 | CANBK<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 132.30<br>PDH: 128.2<br>PDL: 123.12<br>ATR: 3.32 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #15 | CIPLA<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1419.90<br>PDH: 1420.9<br>PDL: 1397.7<br>ATR: 24.35 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #16 | COALINDIA<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 406.30<br>PDH: 403.5<br>PDL: 398.8<br>ATR: 8.94 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #17 | COFORGE<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2017.50<br>PDH: 2060.5<br>PDL: 2016.8<br>ATR: 65.63 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #18 | COLPAL<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1744.50<br>PDH: 1695.0<br>PDL: 1666.2<br>ATR: 45.24 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #19 | DABUR<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 382.60<br>PDH: 380.0<br>PDL: 374.0<br>ATR: 9.45 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #20 | DLF<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 742.65<br>PDH: 755.95<br>PDL: 742.7<br>ATR: 16.5 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #21 | DRREDDY<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1377.00<br>PDH: 1390.2<br>PDL: 1369.3<br>ATR: 26.4 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #22 | FEDERALBNK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 361.60<br>PDH: 344.1<br>PDL: 333.25<br>ATR: 8.86 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #23 | GAIL<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 189.90<br>PDH: 188.0<br>PDL: 184.7<br>ATR: 4.07 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #24 | GODREJCP<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 878.30<br>PDH: 850.65<br>PDL: 833.55<br>ATR: 22.79 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #25 | GODREJPROP<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1798.60<br>PDH: 1815.0<br>PDL: 1769.0<br>ATR: 57.51 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #26 | HCLTECH<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1395.00<br>PDH: 1431.5<br>PDL: 1394.5<br>ATR: 40.31 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #27 | HDFCBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 806.60<br>PDH: 801.9<br>PDL: 786.0<br>ATR: 16.69 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #28 | HINDALCO<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 962.30<br>PDH: 967.7<br>PDL: 919.45<br>ATR: 26.36 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #29 | HINDUNILVR<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 2022.40<br>PDH: 2003.2<br>PDL: 1980.0<br>ATR: 43.09 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #30 | ICICIBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1571.60<br>PDH: 1592.0<br>PDL: 1572.3<br>ATR: 32.3 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #31 | INDIANB<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 935.40<br>PDH: 934.15<br>PDL: 897.05<br>ATR: 23.58 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #32 | INDUSINDBK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 900.00<br>PDH: 904.85<br>PDL: 886.85<br>ATR: 24.68 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #33 | INFY<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1155.00<br>PDH: 1167.1<br>PDL: 1139.4<br>ATR: 36.84 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #34 | IOC<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 148.38<br>PDH: 149.08<br>PDL: 145.81<br>ATR: 3.23 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #35 | ITC<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 285.00<br>PDH: 283.4<br>PDL: 277.95<br>ATR: 5.85 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #36 | JINDALSTEL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1161.70<br>PDH: 1160.7<br>PDL: 1132.9<br>ATR: 26.65 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #37 | JSWSTEEL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1353.30<br>PDH: 1359.2<br>PDL: 1336.5<br>ATR: 31.52 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #38 | KOTAKBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 487.70<br>PDH: 483.1<br>PDL: 474.65<br>ATR: 9.62 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #39 | LODHA<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1174.50<br>PDH: 1195.0<br>PDL: 1148.2<br>ATR: 41.22 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #40 | LTM<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 4224.80<br>PDH: 4328.2<br>PDL: 4243.1<br>ATR: 138.79 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #41 | LTTS<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 4220.00<br>PDH: 4233.7<br>PDL: 4142.5<br>ATR: 155.94 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #42 | LUPIN<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2023.40<br>PDH: 2036.5<br>PDL: 1992.5<br>ATR: 38.67 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #43 | M&M<br>(Auto: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 3465.00<br>PDH: 3302.2<br>PDL: 3240.3<br>ATR: 73.63 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #44 | MARICO<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 925.00<br>PDH: 903.55<br>PDL: 891.1<br>ATR: 18.88 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #45 | MOTHERSON<br>(Auto: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 169.69<br>PDH: 164.28<br>PDL: 159.02<br>ATR: 5.26 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #46 | MPHASIS<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2390.00<br>PDH: 2515.1<br>PDL: 2418.1<br>ATR: 90.92 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #47 | NATIONALUM<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 326.00<br>PDH: 329.0<br>PDL: 321.8<br>ATR: 10.35 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #48 | NESTLEIND<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1288.00<br>PDH: 1297.8<br>PDL: 1255.7<br>ATR: 37.62 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #49 | NTPC<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 327.00<br>PDH: 328.75<br>PDL: 322.1<br>ATR: 7.71 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #50 | OBEROIRLTY<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1744.30<br>PDH: 1794.4<br>PDL: 1722.2<br>ATR: 43.96 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #51 | ONGC<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 234.80<br>PDH: 236.78<br>PDL: 233.2<br>ATR: 4.38 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #52 | PHOENIXLTD<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2171.00<br>PDH: 2150.0<br>PDL: 2125.0<br>ATR: 51.67 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #53 | PNB<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 138.48<br>PDH: 132.46<br>PDL: 126.04<br>ATR: 3.33 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #54 | POWERGRID<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 263.75<br>PDH: 262.0<br>PDL: 257.05<br>ATR: 5.94 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #55 | PRESTIGE<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1625.00<br>PDH: 1619.7<br>PDL: 1572.6<br>ATR: 49.0 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #56 | RBLBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 387.85<br>PDH: 381.25<br>PDL: 374.5<br>ATR: 11.64 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #57 | RELIANCE<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1335.40<br>PDH: 1330.2<br>PDL: 1305.5<br>ATR: 31.0 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #58 | SAIL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 175.48<br>PDH: 172.64<br>PDL: 167.85<br>ATR: 5.18 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #59 | SBIN<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1061.20<br>PDH: 1048.6<br>PDL: 1023.45<br>ATR: 21.43 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #60 | SUNPHARMA<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1902.30<br>PDH: 1943.9<br>PDL: 1900.8<br>ATR: 42.36 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #61 | TATACONSUM<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1093.00<br>PDH: 1093.0<br>PDL: 1074.2<br>ATR: 24.31 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #62 | TATAPOWER<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 360.00<br>PDH: 360.2<br>PDL: 351.15<br>ATR: 8.08 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #63 | TATASTEEL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 189.28<br>PDH: 193.7<br>PDL: 184.4<br>ATR: 5.03 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #64 | TCS<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2472.10<br>PDH: 2495.6<br>PDL: 2449.6<br>ATR: 70.81 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #65 | TECHM<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1788.50<br>PDH: 1829.0<br>PDL: 1794.1<br>ATR: 52.11 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #66 | TMPV<br>(Auto: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 299.25<br>PDH: 295.95<br>PDL: 291.0<br>ATR: 6.91 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #67 | TORNTPHARM<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 4761.00<br>PDH: 4835.0<br>PDL: 4734.5<br>ATR: 98.07 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #68 | UBL<br>(FMCG: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1222.00<br>PDH: 1229.9<br>PDL: 1187.5<br>ATR: 38.99 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #69 | UNIONBANK<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 202.19<br>PDH: 197.0<br>PDL: 187.39<br>ATR: 4.92 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #70 | VEDL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 263.88<br>PDH: 263.97<br>PDL: 258.34<br>ATR: 7.53 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #71 | WIPRO<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 197.99<br>PDH: 199.0<br>PDL: 194.76<br>ATR: 5.07 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |

## 5. Complete Chronological Signal-by-Signal Dissection (All 83 Signals)

### [1/83] 09:40-CANBK-#1 (CANBK | PSU Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_09:40_CANBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/09-40_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.129.46 | SL - | Target - | 1-Bar Slot Vol 3.49x | Day RVOL 2.75x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 128.66 > 128.24**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=129.46, trigger=128.24 (PDH=128.20), day_low=128.66, chase=1.26/0.21 | close>=128.24 (PDH+0.03%), day_low<=128.24, chase<=0.21 | Untested gap-up: day_low_so_far 128.66 > 128.24 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=128.88 (0.45%), target=130.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=386, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.91x (15d_median=356448) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.75x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=129.46, vwap=129.27 (aligned_diff=+0.147%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.59% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [2/83] 09:40-UNIONBANK-#2 (UNIONBANK | PSU Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_09:40_UNIONBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/09-40_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.198.23 | SL - | Target - | 1-Bar Slot Vol 1.67x | Day RVOL 2.36x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 197.37 > 197.06 | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=198.23 vs VWAP=198.57 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=198.23, trigger=197.06 (PDH=197.00), day_low=197.37, chase=1.23/0.44 | close>=197.06 (PDH+0.03%), day_low<=197.06, chase<=0.44 | Untested gap-up: day_low_so_far 197.37 > 197.06 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=197.50 (0.37%), target=199.69, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=252, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.31x (15d_median=212699) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.36x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=198.23, vwap=198.57 (aligned_diff=-0.171%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=198.23 vs VWAP=198.57 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.59% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [3/83] 09:45-CANBK-#1 (CANBK | PSU Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_09:45_CANBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/09-45_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.129.45 | SL - | Target - | 1-Bar Slot Vol 4.46x | Day RVOL 2.8x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 128.66 > 128.24 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CANBK suppressed for 3 more bar(s) (unlock_bar=8)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.50 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=129.45, trigger=128.24 (PDH=128.20), day_low=128.66, chase=1.25/0.21 | close>=128.24 (PDH+0.03%), day_low<=128.24, chase<=0.21 | Untested gap-up: day_low_so_far 128.66 > 128.24 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=129.19 (0.20%), target=129.97, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=386, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CANBK suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.46x (15d_median=281480) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.80x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=129.45, vwap=129.31 (aligned_diff=+0.108%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.47% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [4/83] 09:45-UNIONBANK-#2 (UNIONBANK | PSU Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_09:45_UNIONBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/09-45_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.198.38 | SL - | Target - | 1-Bar Slot Vol 2.5x | Day RVOL 2.3x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 197.37 > 197.06 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: UNIONBANK suppressed for 3 more bar(s) (unlock_bar=8) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=198.38 vs VWAP=198.56 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.50 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=198.38, trigger=197.06 (PDH=197.00), day_low=197.37, chase=1.38/0.44 | close>=197.06 (PDH+0.03%), day_low<=197.06, chase<=0.44 | Untested gap-up: day_low_so_far 197.37 > 197.06 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=197.94 (0.22%), target=199.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=252, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: UNIONBANK suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.50x (15d_median=181398) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.30x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=198.38, vwap=198.56 (aligned_diff=-0.091%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=198.38 vs VWAP=198.56 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.47% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [5/83] 09:50-UNIONBANK-#1 (UNIONBANK | PSU Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_09:50_UNIONBANK_LONG_#1  |  Micro S3 File: scans/2026-11-11/09-50_Scan_71Stocks_1Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.199.25 | SL - | Target - | 1-Bar Slot Vol 4.37x | Day RVOL 2.43x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 197.37 > 197.06 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: UNIONBANK suppressed for 2 more bar(s) (unlock_bar=8)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=199.25, trigger=197.06 (PDH=197.00), day_low=197.37, chase=2.25/0.45 | close>=197.06 (PDH+0.03%), day_low<=197.06, chase<=0.45 | Untested gap-up: day_low_so_far 197.37 > 197.06 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=198.30 (0.48%), target=201.15, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:50, cap=50000, open_pos=0/3, qty=250, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: UNIONBANK suppressed for 2 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.37x (15d_median=196768) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.43x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=199.25, vwap=198.63 (aligned_diff=+0.312%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.71% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [6/83] 10:55-MOTHERSON-#1 (MOTHERSON | Auto | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_10:55_MOTHERSON_LONG_#1  |  Micro S3 File: scans/2026-11-11/10-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.165.33 | SL - | Target - | 1-Bar Slot Vol 6.02x | Day RVOL 1.45x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.05 exceeds 0.50*ATR (0.28)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.81 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=165.33, trigger=164.33 (PDH=164.28), day_low=162.49, chase=1.05/0.28 | close>=164.33 (PDH+0.03%), day_low<=164.33, chase<=0.28 | Extended chase: close-PDH 1.05 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.29 (0.63%), target=167.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=302, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.02x (15d_median=85394) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.45x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=165.33, vwap=163.95 (aligned_diff=+0.842%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.34% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [7/83] 10:55-INDUSINDBK-#2 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_10:55_INDUSINDBK_LONG_#2  |  Micro S3 File: scans/2026-11-11/10-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.910.50 | SL - | Target - | 1-Bar Slot Vol 4.76x | Day RVOL 3.42x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.65 exceeds 0.50*ATR (1.42) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.81 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=910.50, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.65/1.42 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.42 | Extended chase: close-PDH 5.65 exceeds 0.50*ATR (1.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=908.68 (0.20%), target=914.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=10.23x (15d_median=23830) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.42x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=910.50, vwap=905.27 (aligned_diff=+0.578%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.27% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [8/83] 10:55-BHARATFORG-#3 (BHARATFORG | Auto | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_10:55_BHARATFORG_LONG_#3  |  Micro S3 File: scans/2026-11-11/10-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1753.10 | SL - | Target - | 1-Bar Slot Vol 0.66x | Day RVOL 1.18x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 17.10 exceeds 0.50*ATR (2.30) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.73x (15d median=11602) with Day RVOL 1.18x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.81 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1753.10, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=17.10/2.30 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.30 | Extended chase: close-PDH 17.10 exceeds 0.50*ATR (2.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1749.59 (0.20%), target=1760.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.73x (15d_median=11602) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.73x (15d median=11602) with Day RVOL 1.18x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.18x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1753.10, vwap=1742.37 (aligned_diff=+0.616%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.34% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [9/83] 10:55-KOTAKBANK-#4 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_10:55_KOTAKBANK_LONG_#4  |  Micro S3 File: scans/2026-11-11/10-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.486.60 | SL - | Target - | 1-Bar Slot Vol 1.47x | Day RVOL 1.29x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.50 exceeds 0.50*ATR (0.58)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.81 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=486.60, trigger=483.24 (PDH=483.10), day_low=481.50, chase=3.50/0.58 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.58 | Extended chase: close-PDH 3.50 exceeds 0.50*ATR (0.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=485.20 (0.29%), target=489.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=102, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.81x (15d_median=180590) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.29x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=486.60, vwap=484.27 (aligned_diff=+0.481%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.27% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [10/83] 10:55-ICICIBANK-#5 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_10:55_ICICIBANK_LONG_#5  |  Micro S3 File: scans/2026-11-11/10-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1600.10 | SL - | Target - | 1-Bar Slot Vol 3.01x | Day RVOL 2.14x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1600.10 vs VWAP=1605.84 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.81 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1600.10, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=8.10/1.73 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.73 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1596.90 (0.20%), target=1606.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.33x (15d_median=71601) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.14x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1600.10, vwap=1605.84 (aligned_diff=-0.357%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1600.10 vs VWAP=1605.84 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.27% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [11/83] 10:55-TMPV-#6 (TMPV | Auto | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_10:55_TMPV_LONG_#6  |  Micro S3 File: scans/2026-11-11/10-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.298.65 | SL - | Target - | 1-Bar Slot Vol 0.62x | Day RVOL 0.92x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 296.40 > 296.04 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=99656) with Day RVOL 0.92x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.81 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=298.65, trigger=296.04 (PDH=295.95), day_low=296.40, chase=2.70/0.32 | close>=296.04 (PDH+0.03%), day_low<=296.04, chase<=0.32 | Untested gap-up: day_low_so_far 296.40 > 296.04 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=298.05 (0.20%), target=299.85, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=167, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.76x (15d_median=99656) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=99656) with Day RVOL 0.92x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.92x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=298.65, vwap=297.87 (aligned_diff=+0.262%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.34% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [12/83] 11:00-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:00_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-00_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.65 | SL - | Target - | 1-Bar Slot Vol 7.92x | Day RVOL 3.51x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.80 exceeds 0.50*ATR (1.45) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.65, trigger=905.12 (PDH=904.85), day_low=899.75, chase=4.80/1.45 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.45 | Extended chase: close-PDH 4.80 exceeds 0.50*ATR (1.45) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=907.83 (0.20%), target=913.29, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.92x (15d_median=16798) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.51x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=909.65, vwap=905.54 (aligned_diff=+0.454%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.21% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [13/83] 11:00-KOTAKBANK-#2 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:00_KOTAKBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-00_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.486.75 | SL - | Target - | 1-Bar Slot Vol 2.21x | Day RVOL 1.31x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.65 exceeds 0.50*ATR (0.57) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=486.75, trigger=483.24 (PDH=483.10), day_low=481.50, chase=3.65/0.57 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.57 | Extended chase: close-PDH 3.65 exceeds 0.50*ATR (0.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=485.78 (0.20%), target=488.69, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=102, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.21x (15d_median=172054) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.31x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=486.75, vwap=484.37 (aligned_diff=+0.491%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.21% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [14/83] 11:00-ICICIBANK-#3 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:00_ICICIBANK_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-00_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1599.50 | SL - | Target - | 1-Bar Slot Vol 3.43x | Day RVOL 2.15x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=23) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1599.50 vs VWAP=1605.68 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1599.50, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=7.50/1.70 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.70 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1596.30 (0.20%), target=1605.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.43x (15d_median=83480) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.15x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1599.50, vwap=1605.68 (aligned_diff=-0.385%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1599.50 vs VWAP=1605.68 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.21% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [15/83] 11:05-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:05_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-05_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.95 | SL - | Target - | 1-Bar Slot Vol 3.12x | Day RVOL 3.49x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.10 exceeds 0.50*ATR (1.40) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.17 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.95, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.10/1.40 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.40 | Extended chase: close-PDH 5.10 exceeds 0.50*ATR (1.40) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=908.13 (0.20%), target=913.59, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.29x (15d_median=17818) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.49x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=909.95, vwap=905.62 (aligned_diff=+0.478%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.09% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [16/83] 11:05-KOTAKBANK-#2 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:05_KOTAKBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-05_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.487.20 | SL - | Target - | 1-Bar Slot Vol 1.28x | Day RVOL 1.31x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.10 exceeds 0.50*ATR (0.56) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 2 more bar(s) (unlock_bar=23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.17 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=487.20, trigger=483.24 (PDH=483.10), day_low=481.50, chase=4.10/0.56 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.56 | Extended chase: close-PDH 4.10 exceeds 0.50*ATR (0.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=486.23 (0.20%), target=489.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=102, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 2 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.55x (15d_median=208909) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.31x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=487.20, vwap=484.45 (aligned_diff=+0.568%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.09% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [17/83] 11:05-ICICIBANK-#3 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:05_ICICIBANK_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-05_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1599.20 | SL - | Target - | 1-Bar Slot Vol 1.33x | Day RVOL 2.11x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=23) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1599.20 vs VWAP=1605.59 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.17 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1599.20, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=7.20/1.65 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.65 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1596.00 (0.20%), target=1605.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.96x (15d_median=110689) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1599.20, vwap=1605.59 (aligned_diff=-0.398%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1599.20 vs VWAP=1605.59 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.09% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [18/83] 11:10-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:10_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-10_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.85 | SL - | Target - | 1-Bar Slot Vol 6.48x | Day RVOL 3.54x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.00 exceeds 0.50*ATR (1.36) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.35 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.85, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.00/1.36 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.36 | Extended chase: close-PDH 5.00 exceeds 0.50*ATR (1.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=908.03 (0.20%), target=913.49, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.48x (15d_median=14244) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.54x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=909.85, vwap=905.76 (aligned_diff=+0.452%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.97% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [19/83] 11:10-KOTAKBANK-#2 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:10_KOTAKBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-10_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.487.20 | SL - | Target - | 1-Bar Slot Vol 1.29x | Day RVOL 1.29x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.10 exceeds 0.50*ATR (0.54) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.35 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=487.20, trigger=483.24 (PDH=483.10), day_low=481.50, chase=4.10/0.54 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.54 | Extended chase: close-PDH 4.10 exceeds 0.50*ATR (0.54) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=486.23 (0.20%), target=489.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=102, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.47x (15d_median=162147) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.29x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=487.20, vwap=484.51 (aligned_diff=+0.555%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.97% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [20/83] 11:10-ICICIBANK-#3 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-11_11:10_ICICIBANK_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-10_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1599.30 | SL - | Target - | 1-Bar Slot Vol 0.84x | Day RVOL 2.06x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=175776) with Day RVOL 2.06x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1599.30 vs VWAP=1605.50 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=52.35 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1599.30, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=7.30/1.60 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.60 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1596.10 (0.20%), target=1605.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.84x (15d_median=175776) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=175776) with Day RVOL 2.06x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.06x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1599.30, vwap=1605.50 (aligned_diff=-0.386%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1599.30 vs VWAP=1605.50 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.97% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [21/83] 11:15-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:15_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-15_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.910.25 | SL - | Target - | 1-Bar Slot Vol 3.72x | Day RVOL 3.51x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.40 exceeds 0.50*ATR (1.30)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=910.25, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.40/1.30 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.30 | Extended chase: close-PDH 5.40 exceeds 0.50*ATR (1.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=908.43 (0.20%), target=913.89, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.13x (15d_median=14134) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.51x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=910.25, vwap=905.84 (aligned_diff=+0.487%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.02% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [22/83] 11:15-ICICIBANK-#2 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:15_ICICIBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-15_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1598.90 | SL - | Target - | 1-Bar Slot Vol 0.91x | Day RVOL 2.01x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=152030) with Day RVOL 2.01x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1598.90 vs VWAP=1605.42 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1598.90, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=6.90/1.52 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.52 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1595.70 (0.20%), target=1605.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.94x (15d_median=152030) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=152030) with Day RVOL 2.01x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.01x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1598.90, vwap=1605.42 (aligned_diff=-0.406%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1598.90 vs VWAP=1605.42 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.02% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [23/83] 11:15-KOTAKBANK-#3 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:15_KOTAKBANK_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-15_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.487.20 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 1.27x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.10 exceeds 0.50*ATR (0.52) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=186498) with Day RVOL 1.27x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=487.20, trigger=483.24 (PDH=483.10), day_low=481.50, chase=4.10/0.52 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.52 | Extended chase: close-PDH 4.10 exceeds 0.50*ATR (0.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=486.23 (0.20%), target=489.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=102, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.98x (15d_median=186498) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=186498) with Day RVOL 1.27x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.27x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=487.20, vwap=484.55 (aligned_diff=+0.547%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.02% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [24/83] 11:20-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:20_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-20_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.908.65 | SL - | Target - | 1-Bar Slot Vol 15.16x | Day RVOL 3.66x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.80 exceeds 0.50*ATR (1.32) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=27)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=908.65, trigger=905.12 (PDH=904.85), day_low=899.75, chase=3.80/1.32 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.32 | Extended chase: close-PDH 3.80 exceeds 0.50*ATR (1.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=906.83 (0.20%), target=912.29, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=15.16x (15d_median=13311) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.66x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=908.65, vwap=906.06 (aligned_diff=+0.286%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.93% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [25/83] 11:20-KOTAKBANK-#2 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:20_KOTAKBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-20_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.487.90 | SL - | Target - | 1-Bar Slot Vol 1.18x | Day RVOL 1.25x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.80 exceeds 0.50*ATR (0.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=27) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.18x (15d median=210514) with Day RVOL 1.25x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=487.90, trigger=483.24 (PDH=483.10), day_low=481.50, chase=4.80/0.53 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.53 | Extended chase: close-PDH 4.80 exceeds 0.50*ATR (0.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=486.92 (0.20%), target=489.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=102, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.18x (15d_median=210514) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.18x (15d median=210514) with Day RVOL 1.25x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.25x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=487.90, vwap=484.64 (aligned_diff=+0.673%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.93% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [26/83] 11:20-ICICIBANK-#3 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:20_ICICIBANK_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-20_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1599.40 | SL - | Target - | 1-Bar Slot Vol 2.34x | Day RVOL 2.01x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=27) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1599.40 vs VWAP=1605.28 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1599.40, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=7.40/1.51 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.51 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1596.20 (0.20%), target=1605.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.34x (15d_median=114717) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.01x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1599.40, vwap=1605.28 (aligned_diff=-0.366%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1599.40 vs VWAP=1605.28 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.93% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [27/83] 11:25-ICICIBANK-#1 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:25_ICICIBANK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-25_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1597.80 | SL - | Target - | 1-Bar Slot Vol 1.69x | Day RVOL 2.0x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1595.20 > 1592.48 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=27) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1597.80 vs VWAP=1605.14 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1597.80, trigger=1592.48 (PDH=1592.00), day_low=1595.20, chase=5.80/1.49 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.49 | Untested gap-up: day_low_so_far 1595.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1594.60 (0.20%), target=1604.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:25, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.78x (15d_median=143554) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.00x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1597.80, vwap=1605.14 (aligned_diff=-0.457%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1597.80 vs VWAP=1605.14 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.01% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [28/83] 11:25-INDUSINDBK-#2 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:25_INDUSINDBK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-25_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.90 | SL - | Target - | 1-Bar Slot Vol 4.05x | Day RVOL 3.66x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.05 exceeds 0.50*ATR (1.30) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=27)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.90, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.05/1.30 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.30 | Extended chase: close-PDH 5.05 exceeds 0.50*ATR (1.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=908.08 (0.20%), target=913.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:25, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=9.43x (15d_median=13614) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.66x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=909.90, vwap=906.12 (aligned_diff=+0.417%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.01% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [29/83] 11:30-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:30_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-30_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.90 | SL - | Target - | 1-Bar Slot Vol 5.81x | Day RVOL 3.67x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.05 exceeds 0.50*ATR (1.23) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=27)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.90, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.05/1.23 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.23 | Extended chase: close-PDH 5.05 exceeds 0.50*ATR (1.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=908.08 (0.20%), target=913.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:30, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.81x (15d_median=16850) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.67x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=909.90, vwap=906.24 (aligned_diff=+0.404%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.12% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [30/83] 11:30-ICICIBANK-#2 (ICICIBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:30_ICICIBANK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-30_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1593.90 | SL - | Target - | 1-Bar Slot Vol 4.13x | Day RVOL 2.03x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 1593.20 > 1592.48 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=27) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=1593.90 vs VWAP=1604.82 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1593.90, trigger=1592.48 (PDH=1592.00), day_low=1593.20, chase=1.90/1.59 | close>=1592.48 (PDH+0.03%), day_low<=1592.48, chase<=1.59 | Untested gap-up: day_low_so_far 1593.20 > 1592.48 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1590.71 (0.20%), target=1600.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:30, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.13x (15d_median=99148) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.03x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1593.90, vwap=1604.82 (aligned_diff=-0.680%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=1593.90 vs VWAP=1604.82 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.12% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [31/83] 11:30-KOTAKBANK-#3 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:30_KOTAKBANK_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-30_Scan_71Stocks_3Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.487.75 | SL - | Target - | 1-Bar Slot Vol 1.59x | Day RVOL 1.22x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.65 exceeds 0.50*ATR (0.51) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=27)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=51.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=487.75, trigger=483.24 (PDH=483.10), day_low=481.50, chase=4.65/0.51 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.51 | Extended chase: close-PDH 4.65 exceeds 0.50*ATR (0.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=486.77 (0.20%), target=489.71, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:30, cap=50000, open_pos=0/3, qty=102, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.59x (15d_median=173960) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.22x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=487.75, vwap=484.79 (aligned_diff=+0.611%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.12% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [32/83] 11:35-MOTHERSON-#1 (MOTHERSON | Auto | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:35_MOTHERSON_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.165.37 | SL - | Target - | 1-Bar Slot Vol 0.92x | Day RVOL 1.49x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.09 exceeds 0.50*ATR (0.27) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.66 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=165.37, trigger=164.33 (PDH=164.28), day_low=162.49, chase=1.09/0.27 | close>=164.33 (PDH+0.03%), day_low<=164.33, chase<=0.27 | Extended chase: close-PDH 1.09 exceeds 0.50*ATR (0.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=165.04 (0.20%), target=166.03, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:35, cap=50000, open_pos=0/3, qty=302, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.62x (15d_median=108643) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.49x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=165.37, vwap=164.26 (aligned_diff=+0.676%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [33/83] 11:35-INDUSINDBK-#2 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:35_INDUSINDBK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.95 | SL - | Target - | 1-Bar Slot Vol 23.28x | Day RVOL 3.9x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.10 exceeds 0.50*ATR (1.20)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.66 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.95, trigger=905.12 (PDH=904.85), day_low=899.75, chase=5.10/1.20 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.20 | Extended chase: close-PDH 5.10 exceeds 0.50*ATR (1.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=908.13 (0.20%), target=913.59, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:35, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=23.28x (15d_median=12848) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.90x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=909.95, vwap=906.58 (aligned_diff=+0.372%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.05% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [34/83] 11:35-BHARATFORG-#3 (BHARATFORG | Auto | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:35_BHARATFORG_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1752.90 | SL - | Target - | 1-Bar Slot Vol 1.26x | Day RVOL 1.32x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 16.90 exceeds 0.50*ATR (2.16)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.66 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1752.90, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=16.90/2.16 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.16 | Extended chase: close-PDH 16.90 exceeds 0.50*ATR (2.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1749.39 (0.20%), target=1759.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:35, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.40x (15d_median=10411) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.32x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1752.90, vwap=1745.35 (aligned_diff=+0.433%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [35/83] 11:35-TMPV-#4 (TMPV | Auto | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:35_TMPV_LONG_#4  |  Micro S3 File: scans/2026-11-11/11-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.298.70 | SL - | Target - | 1-Bar Slot Vol 0.43x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 296.40 > 296.04 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=68697) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.66 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=298.70, trigger=296.04 (PDH=295.95), day_low=296.40, chase=2.75/0.27 | close>=296.04 (PDH+0.03%), day_low<=296.04, chase<=0.27 | Untested gap-up: day_low_so_far 296.40 > 296.04 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=298.10 (0.20%), target=299.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:35, cap=50000, open_pos=0/3, qty=167, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.66x (15d_median=68697) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=68697) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=298.70, vwap=298.05 (aligned_diff=+0.218%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [36/83] 11:40-MOTHERSON-#1 (MOTHERSON | Auto | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:40_MOTHERSON_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.166.04 | SL - | Target - | 1-Bar Slot Vol 4.65x | Day RVOL 1.5x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.76 exceeds 0.50*ATR (0.28) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=31)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.28 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=166.04, trigger=164.33 (PDH=164.28), day_low=162.49, chase=1.76/0.28 | close>=164.33 (PDH+0.03%), day_low<=164.33, chase<=0.28 | Extended chase: close-PDH 1.76 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=165.39 (0.39%), target=167.34, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:40, cap=50000, open_pos=0/3, qty=301, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=31) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.65x (15d_median=90189) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.50x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=166.04, vwap=164.32 (aligned_diff=+1.047%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [37/83] 11:40-INDUSINDBK-#2 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:40_INDUSINDBK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.913.55 | SL - | Target - | 1-Bar Slot Vol 24.54x | Day RVOL 4.23x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 8.70 exceeds 0.50*ATR (1.26) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=31)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.28 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=913.55, trigger=905.12 (PDH=904.85), day_low=899.75, chase=8.70/1.26 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.26 | Extended chase: close-PDH 8.70 exceeds 0.50*ATR (1.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=909.75 (0.42%), target=921.15, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:40, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=31) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=24.54x (15d_median=17816) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.23x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=913.55, vwap=907.20 (aligned_diff=+0.700%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.06% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [38/83] 11:40-BHARATFORG-#3 (BHARATFORG | Auto | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:40_BHARATFORG_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1755.00 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 1.3x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 19.00 exceeds 0.50*ATR (2.12) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=31) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=15070) with Day RVOL 1.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.28 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1755.00, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=19.00/2.12 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.12 | Extended chase: close-PDH 19.00 exceeds 0.50*ATR (2.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1751.49 (0.20%), target=1762.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:40, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=31) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=15070) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=15070) with Day RVOL 1.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.30x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1755.00, vwap=1745.57 (aligned_diff=+0.540%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [39/83] 11:40-BANDHANBNK-#4 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:40_BANDHANBNK_LONG_#4  |  Micro S3 File: scans/2026-11-11/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.171.62 | SL - | Target - | 1-Bar Slot Vol 3.03x | Day RVOL 2.04x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 169.62 > 168.65 | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=171.62 vs VWAP=171.85 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.28 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=171.62, trigger=168.65 (PDH=168.60), day_low=169.62, chase=3.02/0.31 | close>=168.65 (PDH+0.03%), day_low<=168.65, chase<=0.31 | Untested gap-up: day_low_so_far 169.62 > 168.65 |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=171.28 (0.20%), target=172.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:40, cap=50000, open_pos=0/3, qty=291, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.03x (15d_median=59392) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.04x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=171.62, vwap=171.85 (aligned_diff=-0.134%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=171.62 vs VWAP=171.85 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.06% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [40/83] 11:40-TMPV-#5 (TMPV | Auto | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:40_TMPV_LONG_#5  |  Micro S3 File: scans/2026-11-11/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.298.85 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 296.40 > 296.04 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=31) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=64033) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=50.28 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=298.85, trigger=296.04 (PDH=295.95), day_low=296.40, chase=2.90/0.26 | close>=296.04 (PDH+0.03%), day_low<=296.04, chase<=0.26 | Untested gap-up: day_low_so_far 296.40 > 296.04 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=298.25 (0.20%), target=300.05, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:40, cap=50000, open_pos=0/3, qty=167, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=31) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.75x (15d_median=64033) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=64033) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=298.85, vwap=298.06 (aligned_diff=+0.265%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [41/83] 11:45-DABUR-#1 (DABUR | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:45_DABUR_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.381.75 | SL - | Target - | 1-Bar Slot Vol 2.65x | Day RVOL 1.09x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.75 exceeds 0.50*ATR (0.32) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=381.75, trigger=380.11 (PDH=380.00), day_low=379.15, chase=1.75/0.32 | close>=380.11 (PDH+0.03%), day_low<=380.11, chase<=0.32 | Extended chase: close-PDH 1.75 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=380.99 (0.20%), target=383.27, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:45, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.65x (15d_median=12965) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.09x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=381.75, vwap=380.71 (aligned_diff=+0.273%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [42/83] 11:45-ITC-#2 (ITC | FMCG | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:45_ITC_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.285.15 | SL - | Target - | 1-Bar Slot Vol 3.46x | Day RVOL 1.22x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.75 exceeds 0.50*ATR (0.28)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=285.15, trigger=283.49 (PDH=283.40), day_low=280.70, chase=1.75/0.28 | close>=283.49 (PDH+0.03%), day_low<=283.49, chase<=0.28 | Extended chase: close-PDH 1.75 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=284.55 (0.21%), target=286.35, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:45, cap=50000, open_pos=0/3, qty=175, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.46x (15d_median=180598) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.22x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=285.15, vwap=282.89 (aligned_diff=+0.799%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [43/83] 11:45-UBL-#3 (UBL | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:45_UBL_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1235.80 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.19x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.90 exceeds 0.50*ATR (1.43) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1235.80, trigger=1230.27 (PDH=1229.90), day_low=1222.50, chase=5.90/1.43 | close>=1230.27 (PDH+0.03%), day_low<=1230.27, chase<=1.43 | Extended chase: close-PDH 5.90 exceeds 0.50*ATR (1.43) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1233.33 (0.20%), target=1240.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:45, cap=50000, open_pos=0/3, qty=40, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.63x (15d_median=1222) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.19x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1235.80, vwap=1231.43 (aligned_diff=+0.355%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 75.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [44/83] 11:45-INDUSINDBK-#4 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:45_INDUSINDBK_LONG_#4  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.914.60 | SL - | Target - | 1-Bar Slot Vol 3.89x | Day RVOL 4.11x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 9.75 exceeds 0.50*ATR (1.28) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=31)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=914.60, trigger=905.12 (PDH=904.85), day_low=899.75, chase=9.75/1.28 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.28 | Extended chase: close-PDH 9.75 exceeds 0.50*ATR (1.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=911.55 (0.33%), target=920.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:45, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=31) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=11.76x (15d_median=22280) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=914.60, vwap=907.33 (aligned_diff=+0.801%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.94% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [45/83] 11:45-MARICO-#5 (MARICO | FMCG | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:45_MARICO_LONG_#5  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.907.25 | SL - | Target - | 1-Bar Slot Vol 0.94x | Day RVOL 0.72x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.70 exceeds 0.50*ATR (0.67) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=23670) with Day RVOL 0.72x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=907.25, trigger=903.82 (PDH=903.55), day_low=903.25, chase=3.70/0.67 | close>=903.82 (PDH+0.03%), day_low<=903.82, chase<=0.67 | Extended chase: close-PDH 3.70 exceeds 0.50*ATR (0.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=905.44 (0.20%), target=910.87, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:45, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.98x (15d_median=23670) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=23670) with Day RVOL 0.72x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.72x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=907.25, vwap=906.56 (aligned_diff=+0.076%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [46/83] 11:45-BRITANNIA-#6 (BRITANNIA | FMCG | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:45_BRITANNIA_LONG_#6  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4874.00 | SL - | Target - | 1-Bar Slot Vol 1.71x | Day RVOL 0.98x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 44.00 exceeds 0.50*ATR (3.89)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=4874.00, trigger=4831.45 (PDH=4830.00), day_low=4805.50, chase=44.00/3.89 | close>=4831.45 (PDH+0.03%), day_low<=4831.45, chase<=3.89 | Extended chase: close-PDH 44.00 exceeds 0.50*ATR (3.89) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4864.20 (0.20%), target=4893.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:45, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.71x (15d_median=1545) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.98x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4874.00, vwap=4849.46 (aligned_diff=+0.506%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [47/83] 11:45-HINDUNILVR-#7 (HINDUNILVR | FMCG | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:45_HINDUNILVR_LONG_#7  |  Micro S3 File: scans/2026-11-11/11-45_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2024.10 | SL - | Target - | 1-Bar Slot Vol 4.29x | Day RVOL 1.13x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 20.90 exceeds 0.50*ATR (1.70)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.99 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2024.10, trigger=2003.80 (PDH=2003.20), day_low=2001.30, chase=20.90/1.70 | close>=2003.80 (PDH+0.03%), day_low<=2003.80, chase<=1.70 | Extended chase: close-PDH 20.90 exceeds 0.50*ATR (1.70) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2020.05 (0.20%), target=2032.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:45, cap=50000, open_pos=0/3, qty=24, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.29x (15d_median=11413) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.13x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2024.10, vwap=2014.18 (aligned_diff=+0.493%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [48/83] 11:50-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:50_INDUSINDBK_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-50_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.915.00 | SL - | Target - | 1-Bar Slot Vol 4.67x | Day RVOL 4.0x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 10.15 exceeds 0.50*ATR (1.22) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=31)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.65 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=915.00, trigger=905.12 (PDH=904.85), day_low=899.75, chase=10.15/1.22 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.22 | Extended chase: close-PDH 10.15 exceeds 0.50*ATR (1.22) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=913.17 (0.20%), target=918.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=31) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.00x (15d_median=16242) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.00x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=915.00, vwap=907.47 (aligned_diff=+0.830%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.97% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [49/83] 11:50-BANDHANBNK-#2 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:50_BANDHANBNK_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-50_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.171.37 | SL - | Target - | 1-Bar Slot Vol 8.33x | Day RVOL 2.12x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 169.62 > 168.65 | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 2 more bar(s) (unlock_bar=32) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=171.37 vs VWAP=171.83 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.65 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=171.37, trigger=168.65 (PDH=168.60), day_low=169.62, chase=2.77/0.30 | close>=168.65 (PDH+0.03%), day_low<=168.65, chase<=0.30 | Untested gap-up: day_low_so_far 169.62 > 168.65 |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=171.03 (0.20%), target=172.05, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=291, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 2 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=8.33x (15d_median=64238) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.12x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=171.37, vwap=171.83 (aligned_diff=-0.268%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=171.37 vs VWAP=171.83 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.97% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [50/83] 11:55-DABUR-#1 (DABUR | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:55_DABUR_LONG_#1  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.381.95 | SL - | Target - | 1-Bar Slot Vol 3.27x | Day RVOL 1.12x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.95 exceeds 0.50*ATR (0.31) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: DABUR suppressed for 2 more bar(s) (unlock_bar=33)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=381.95, trigger=380.11 (PDH=380.00), day_low=379.15, chase=1.95/0.31 | close>=380.11 (PDH+0.03%), day_low<=380.11, chase<=0.31 | Extended chase: close-PDH 1.95 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=381.19 (0.20%), target=383.47, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: DABUR suppressed for 2 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.27x (15d_median=11100) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.12x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=381.95, vwap=380.78 (aligned_diff=+0.307%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [51/83] 11:55-ITC-#2 (ITC | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_11:55_ITC_LONG_#2  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.285.45 | SL - | Target - | 1-Bar Slot Vol 0.88x | Day RVOL 1.23x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.05 exceeds 0.50*ATR (0.28) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ITC suppressed for 2 more bar(s) (unlock_bar=33)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=285.45, trigger=283.49 (PDH=283.40), day_low=280.70, chase=2.05/0.28 | close>=283.49 (PDH+0.03%), day_low<=283.49, chase<=0.28 | Extended chase: close-PDH 2.05 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=284.88 (0.20%), target=286.59, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=175, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ITC suppressed for 2 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.62x (15d_median=218498) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.23x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=285.45, vwap=283.04 (aligned_diff=+0.851%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [52/83] 11:55-MOTHERSON-#3 (MOTHERSON | Auto | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:55_MOTHERSON_LONG_#3  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.166.45 | SL - | Target - | 1-Bar Slot Vol 3.64x | Day RVOL 1.5x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.17 exceeds 0.50*ATR (0.28)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=166.45, trigger=164.33 (PDH=164.28), day_low=162.49, chase=2.17/0.28 | close>=164.33 (PDH+0.03%), day_low<=164.33, chase<=0.28 | Extended chase: close-PDH 2.17 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=166.09 (0.22%), target=167.17, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:55, cap=50000, open_pos=0/3, qty=300, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.64x (15d_median=105796) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.50x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=166.45, vwap=164.44 (aligned_diff=+1.222%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.47% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [53/83] 11:55-UBL-#4 (UBL | FMCG | LONG) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-11_11:55_UBL_LONG_#4  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1236.60 | SL - | Target - | 1-Bar Slot Vol 0.64x | Day RVOL 0.19x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 6.70 exceeds 0.50*ATR (1.34) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: UBL suppressed for 2 more bar(s) (unlock_bar=33) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=556) with Day RVOL 0.19x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1236.60, trigger=1230.27 (PDH=1229.90), day_low=1222.50, chase=6.70/1.34 | close>=1230.27 (PDH+0.03%), day_low<=1230.27, chase<=1.34 | Extended chase: close-PDH 6.70 exceeds 0.50*ATR (1.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1234.13 (0.20%), target=1241.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=40, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: UBL suppressed for 2 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=556) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=556) with Day RVOL 0.19x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.19x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1236.60, vwap=1231.51 (aligned_diff=+0.413%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [54/83] 11:55-BHARATFORG-#5 (BHARATFORG | Auto | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_11:55_BHARATFORG_LONG_#5  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1747.60 | SL - | Target - | 1-Bar Slot Vol 2.89x | Day RVOL 1.46x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 11.60 exceeds 0.50*ATR (2.07)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1747.60, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=11.60/2.07 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.07 | Extended chase: close-PDH 11.60 exceeds 0.50*ATR (2.07) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1744.10 (0.20%), target=1754.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:55, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.09x (15d_median=14385) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.46x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1747.60, vwap=1746.39 (aligned_diff=+0.069%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.47% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [55/83] 11:55-BRITANNIA-#6 (BRITANNIA | FMCG | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:55_BRITANNIA_LONG_#6  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4868.40 | SL - | Target - | 1-Bar Slot Vol 0.56x | Day RVOL 0.96x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 38.40 exceeds 0.50*ATR (3.86) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=33) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=2215) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=4868.40, trigger=4831.45 (PDH=4830.00), day_low=4805.50, chase=38.40/3.86 | close>=4831.45 (PDH+0.03%), day_low<=4831.45, chase<=3.86 | Extended chase: close-PDH 38.40 exceeds 0.50*ATR (3.86) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4858.66 (0.20%), target=4887.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=2215) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=2215) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.96x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4868.40, vwap=4849.90 (aligned_diff=+0.381%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [56/83] 11:55-MARICO-#7 (MARICO | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:55_MARICO_LONG_#7  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.907.70 | SL - | Target - | 1-Bar Slot Vol 1.79x | Day RVOL 0.73x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.15 exceeds 0.50*ATR (0.63) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=33)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=907.70, trigger=903.82 (PDH=903.55), day_low=903.25, chase=4.15/0.63 | close>=903.82 (PDH+0.03%), day_low<=903.82, chase<=0.63 | Extended chase: close-PDH 4.15 exceeds 0.50*ATR (0.63) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=905.88 (0.20%), target=911.34, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.79x (15d_median=13428) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.73x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=907.70, vwap=906.59 (aligned_diff=+0.122%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.37% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [57/83] 11:55-INDUSINDBK-#8 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_11:55_INDUSINDBK_LONG_#8  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.915.85 | SL - | Target - | 1-Bar Slot Vol 3.71x | Day RVOL 3.99x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 11.00 exceeds 0.50*ATR (1.20) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=915.85, trigger=905.12 (PDH=904.85), day_low=899.75, chase=11.00/1.20 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.20 | Extended chase: close-PDH 11.00 exceeds 0.50*ATR (1.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=914.02 (0.20%), target=919.51, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:55, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.31x (15d_median=15423) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.99x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=915.85, vwap=907.57 (aligned_diff=+0.912%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.99% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [58/83] 11:55-BANDHANBNK-#9 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_11:55_BANDHANBNK_LONG_#9  |  Micro S3 File: scans/2026-11-11/11-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.171.63 | SL - | Target - | 1-Bar Slot Vol 1.72x | Day RVOL 2.1x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-up: day_low_so_far 169.62 > 168.65 | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 1 more bar(s) (unlock_bar=32) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=171.63 vs VWAP=171.83 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=49.26 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=171.63, trigger=168.65 (PDH=168.60), day_low=169.62, chase=3.03/0.30 | close>=168.65 (PDH+0.03%), day_low<=168.65, chase<=0.30 | Untested gap-up: day_low_so_far 169.62 > 168.65 |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=171.29 (0.20%), target=172.31, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=291, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 1 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.48x (15d_median=102178) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.10x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=171.63, vwap=171.83 (aligned_diff=-0.116%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=171.63 vs VWAP=171.83 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.99% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [59/83] 12:00-DABUR-#1 (DABUR | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:00_DABUR_LONG_#1  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.382.00 | SL - | Target - | 1-Bar Slot Vol 2.54x | Day RVOL 1.13x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.00 exceeds 0.50*ATR (0.31) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: DABUR suppressed for 1 more bar(s) (unlock_bar=33)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=382.00, trigger=380.11 (PDH=380.00), day_low=379.15, chase=2.00/0.31 | close>=380.11 (PDH+0.03%), day_low<=380.11, chase<=0.31 | Extended chase: close-PDH 2.00 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=381.24 (0.20%), target=383.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: DABUR suppressed for 1 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.62x (15d_median=7728) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.13x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=382.00, vwap=380.80 (aligned_diff=+0.315%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.28% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [60/83] 12:00-ITC-#2 (ITC | FMCG | LONG) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-11_12:00_ITC_LONG_#2  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.285.35 | SL - | Target - | 1-Bar Slot Vol 0.87x | Day RVOL 1.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.95 exceeds 0.50*ATR (0.28) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ITC suppressed for 1 more bar(s) (unlock_bar=33) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.91x (15d median=201382) with Day RVOL 1.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=285.35, trigger=283.49 (PDH=283.40), day_low=280.70, chase=1.95/0.28 | close>=283.49 (PDH+0.03%), day_low<=283.49, chase<=0.28 | Extended chase: close-PDH 1.95 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=284.78 (0.20%), target=286.49, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=175, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ITC suppressed for 1 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.91x (15d_median=201382) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.91x (15d median=201382) with Day RVOL 1.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.22x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=285.35, vwap=283.07 (aligned_diff=+0.805%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.28% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [61/83] 12:00-UBL-#3 (UBL | FMCG | LONG) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-11_12:00_UBL_LONG_#3  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1234.80 | SL - | Target - | 1-Bar Slot Vol 1.03x | Day RVOL 0.19x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.90 exceeds 0.50*ATR (1.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: UBL suppressed for 1 more bar(s) (unlock_bar=33) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.03x (15d median=645) with Day RVOL 0.19x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1234.80, trigger=1230.27 (PDH=1229.90), day_low=1222.50, chase=4.90/1.34 | close>=1230.27 (PDH+0.03%), day_low<=1230.27, chase<=1.34 | Extended chase: close-PDH 4.90 exceeds 0.50*ATR (1.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1232.33 (0.20%), target=1239.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=40, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: UBL suppressed for 1 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.03x (15d_median=645) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.03x (15d median=645) with Day RVOL 0.19x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.19x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1234.80, vwap=1231.55 (aligned_diff=+0.264%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.28% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [62/83] 12:00-MOTHERSON-#4 (MOTHERSON | Auto | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:00_MOTHERSON_LONG_#4  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.166.79 | SL - | Target - | 1-Bar Slot Vol 6.02x | Day RVOL 1.52x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.51 exceeds 0.50*ATR (0.27) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=166.79, trigger=164.33 (PDH=164.28), day_low=162.49, chase=2.51/0.27 | close>=164.33 (PDH+0.03%), day_low<=164.33, chase<=0.27 | Extended chase: close-PDH 2.51 exceeds 0.50*ATR (0.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=166.39 (0.24%), target=167.59, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=299, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.02x (15d_median=64627) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.52x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=166.79, vwap=164.51 (aligned_diff=+1.386%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.42% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [63/83] 12:00-BHARATFORG-#5 (BHARATFORG | Auto | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:00_BHARATFORG_LONG_#5  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1750.50 | SL - | Target - | 1-Bar Slot Vol 1.29x | Day RVOL 1.43x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 14.50 exceeds 0.50*ATR (2.09) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1750.50, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=14.50/2.09 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.09 | Extended chase: close-PDH 14.50 exceeds 0.50*ATR (2.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1747.00 (0.20%), target=1757.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.44x (15d_median=11574) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.43x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1750.50, vwap=1746.47 (aligned_diff=+0.231%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.42% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [64/83] 12:00-BRITANNIA-#6 (BRITANNIA | FMCG | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-11_12:00_BRITANNIA_LONG_#6  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4869.20 | SL - | Target - | 1-Bar Slot Vol 0.32x | Day RVOL 0.94x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 39.20 exceeds 0.50*ATR (3.70) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 1 more bar(s) (unlock_bar=33) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.38x (15d median=2846) with Day RVOL 0.94x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=4869.20, trigger=4831.45 (PDH=4830.00), day_low=4805.50, chase=39.20/3.70 | close>=4831.45 (PDH+0.03%), day_low<=4831.45, chase<=3.70 | Extended chase: close-PDH 39.20 exceeds 0.50*ATR (3.70) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4859.46 (0.20%), target=4888.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 1 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.38x (15d_median=2846) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.38x (15d median=2846) with Day RVOL 0.94x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.94x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4869.20, vwap=4850.06 (aligned_diff=+0.395%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.28% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [65/83] 12:00-INDUSINDBK-#7 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:00_INDUSINDBK_LONG_#7  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.915.95 | SL - | Target - | 1-Bar Slot Vol 3.56x | Day RVOL 3.96x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 11.10 exceeds 0.50*ATR (1.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=915.95, trigger=905.12 (PDH=904.85), day_low=899.75, chase=11.10/1.18 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.18 | Extended chase: close-PDH 11.10 exceeds 0.50*ATR (1.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=914.12 (0.20%), target=919.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 3 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.63x (15d_median=15474) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.96x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=915.95, vwap=907.68 (aligned_diff=+0.911%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.95% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [66/83] 12:00-MARICO-#8 (MARICO | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:00_MARICO_LONG_#8  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.907.85 | SL - | Target - | 1-Bar Slot Vol 1.72x | Day RVOL 0.74x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.30 exceeds 0.50*ATR (0.62) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=33)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=907.85, trigger=903.82 (PDH=903.55), day_low=903.25, chase=4.30/0.62 | close>=903.82 (PDH+0.03%), day_low<=903.82, chase<=0.62 | Extended chase: close-PDH 4.30 exceeds 0.50*ATR (0.62) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=906.03 (0.20%), target=911.49, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.72x (15d_median=15069) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.74x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=907.85, vwap=906.62 (aligned_diff=+0.136%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.28% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [67/83] 12:00-HINDUNILVR-#9 (HINDUNILVR | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:00_HINDUNILVR_LONG_#9  |  Micro S3 File: scans/2026-11-11/12-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2023.70 | SL - | Target - | 1-Bar Slot Vol 1.61x | Day RVOL 1.14x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 20.50 exceeds 0.50*ATR (1.68) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDUNILVR suppressed for 1 more bar(s) (unlock_bar=33)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=48.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2023.70, trigger=2003.80 (PDH=2003.20), day_low=2001.30, chase=20.50/1.68 | close>=2003.80 (PDH+0.03%), day_low<=2003.80, chase<=1.68 | Extended chase: close-PDH 20.50 exceeds 0.50*ATR (1.68) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2019.65 (0.20%), target=2031.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=24, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDUNILVR suppressed for 1 more bar(s) (unlock_bar=33) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.74x (15d_median=11634) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.14x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2023.70, vwap=2014.93 (aligned_diff=+0.435%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.28% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [68/83] 12:05-DABUR-#1 (DABUR | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:05_DABUR_LONG_#1  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.381.90 | SL - | Target - | 1-Bar Slot Vol 1.06x | Day RVOL 1.11x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.90 exceeds 0.50*ATR (0.30) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=381.90, trigger=380.11 (PDH=380.00), day_low=379.15, chase=1.90/0.30 | close>=380.11 (PDH+0.03%), day_low<=380.11, chase<=0.30 | Extended chase: close-PDH 1.90 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=381.14 (0.20%), target=383.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:05, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.39x (15d_median=11367) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=381.90, vwap=380.81 (aligned_diff=+0.286%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [69/83] 12:05-ITC-#2 (ITC | FMCG | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_12:05_ITC_LONG_#2  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.285.05 | SL - | Target - | 1-Bar Slot Vol 1.89x | Day RVOL 1.21x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.65 exceeds 0.50*ATR (0.27)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=285.05, trigger=283.49 (PDH=283.40), day_low=280.70, chase=1.65/0.27 | close>=283.49 (PDH+0.03%), day_low<=283.49, chase<=0.27 | Extended chase: close-PDH 1.65 exceeds 0.50*ATR (0.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=284.48 (0.20%), target=286.19, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:05, cap=50000, open_pos=0/3, qty=175, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.89x (15d_median=105234) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.21x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=285.05, vwap=283.11 (aligned_diff=+0.685%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [70/83] 12:05-UBL-#3 (UBL | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:05_UBL_LONG_#3  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1236.70 | SL - | Target - | 1-Bar Slot Vol 1.82x | Day RVOL 0.19x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 6.80 exceeds 0.50*ATR (1.34) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1236.70, trigger=1230.27 (PDH=1229.90), day_low=1222.50, chase=6.80/1.34 | close>=1230.27 (PDH+0.03%), day_low<=1230.27, chase<=1.34 | Extended chase: close-PDH 6.80 exceeds 0.50*ATR (1.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1234.23 (0.20%), target=1241.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:05, cap=50000, open_pos=0/3, qty=40, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.82x (15d_median=769) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.19x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1236.70, vwap=1231.67 (aligned_diff=+0.408%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 75.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [71/83] 12:05-BHARATFORG-#4 (BHARATFORG | Auto | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:05_BHARATFORG_LONG_#4  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1750.20 | SL - | Target - | 1-Bar Slot Vol 6.21x | Day RVOL 1.51x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 14.20 exceeds 0.50*ATR (2.06) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 2 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1750.20, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=14.20/2.06 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.06 | Extended chase: close-PDH 14.20 exceeds 0.50*ATR (2.06) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1746.70 (0.20%), target=1757.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 2 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.21x (15d_median=10441) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.51x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1750.20, vwap=1746.75 (aligned_diff=+0.198%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.60% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [72/83] 12:05-BRITANNIA-#5 (BRITANNIA | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:05_BRITANNIA_LONG_#5  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4865.90 | SL - | Target - | 1-Bar Slot Vol 0.62x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 35.90 exceeds 0.50*ATR (3.61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=1978) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=4865.90, trigger=4831.45 (PDH=4830.00), day_low=4805.50, chase=35.90/3.61 | close>=4831.45 (PDH+0.03%), day_low<=4831.45, chase<=3.61 | Extended chase: close-PDH 35.90 exceeds 0.50*ATR (3.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4856.17 (0.20%), target=4885.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:05, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.62x (15d_median=1978) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=1978) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4865.90, vwap=4850.24 (aligned_diff=+0.323%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [73/83] 12:05-INDUSINDBK-#6 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:05_INDUSINDBK_LONG_#6  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.914.75 | SL - | Target - | 1-Bar Slot Vol 3.13x | Day RVOL 3.91x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 9.90 exceeds 0.50*ATR (1.18) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=914.75, trigger=905.12 (PDH=904.85), day_low=899.75, chase=9.90/1.18 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.18 | Extended chase: close-PDH 9.90 exceeds 0.50*ATR (1.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=912.92 (0.20%), target=918.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 2 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.33x (15d_median=15588) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.91x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=914.75, vwap=907.76 (aligned_diff=+0.770%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.84% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [74/83] 12:05-MARICO-#7 (MARICO | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:05_MARICO_LONG_#7  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.908.00 | SL - | Target - | 1-Bar Slot Vol 1.11x | Day RVOL 0.74x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.45 exceeds 0.50*ATR (0.62) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=26974) with Day RVOL 0.74x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=908.00, trigger=903.82 (PDH=903.55), day_low=903.25, chase=4.45/0.62 | close>=903.82 (PDH+0.03%), day_low<=903.82, chase<=0.62 | Extended chase: close-PDH 4.45 exceeds 0.50*ATR (0.62) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=906.18 (0.20%), target=911.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:05, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.11x (15d_median=26974) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=26974) with Day RVOL 0.74x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.74x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=908.00, vwap=906.65 (aligned_diff=+0.149%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [75/83] 12:05-HINDUNILVR-#8 (HINDUNILVR | FMCG | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-11_12:05_HINDUNILVR_LONG_#8  |  Micro S3 File: scans/2026-11-11/12-05_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2023.10 | SL - | Target - | 1-Bar Slot Vol 1.48x | Day RVOL 1.13x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 19.90 exceeds 0.50*ATR (1.60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=47.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2023.10, trigger=2003.80 (PDH=2003.20), day_low=2001.30, chase=19.90/1.60 | close>=2003.80 (PDH+0.03%), day_low<=2003.80, chase<=1.60 | Extended chase: close-PDH 19.90 exceeds 0.50*ATR (1.60) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2019.05 (0.20%), target=2031.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:05, cap=50000, open_pos=0/3, qty=24, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.92x (15d_median=7892) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.13x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2023.10, vwap=2015.05 (aligned_diff=+0.399%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.25% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [76/83] 12:10-DABUR-#1 (DABUR | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:10_DABUR_LONG_#1  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.382.00 | SL - | Target - | 1-Bar Slot Vol 1.48x | Day RVOL 1.11x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.00 exceeds 0.50*ATR (0.30) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: DABUR suppressed for 3 more bar(s) (unlock_bar=37)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=382.00, trigger=380.11 (PDH=380.00), day_low=379.15, chase=2.00/0.30 | close>=380.11 (PDH+0.03%), day_low<=380.11, chase<=0.30 | Extended chase: close-PDH 2.00 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=381.24 (0.20%), target=383.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: DABUR suppressed for 3 more bar(s) (unlock_bar=37) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.48x (15d_median=8860) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=382.00, vwap=380.83 (aligned_diff=+0.307%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.36% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [77/83] 12:10-ITC-#2 (ITC | FMCG | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:10_ITC_LONG_#2  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.285.15 | SL - | Target - | 1-Bar Slot Vol 6.32x | Day RVOL 1.26x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.75 exceeds 0.50*ATR (0.27) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ITC suppressed for 3 more bar(s) (unlock_bar=37)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=285.15, trigger=283.49 (PDH=283.40), day_low=280.70, chase=1.75/0.27 | close>=283.49 (PDH+0.03%), day_low<=283.49, chase<=0.27 | Extended chase: close-PDH 1.75 exceeds 0.50*ATR (0.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=284.58 (0.20%), target=286.29, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=175, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ITC suppressed for 3 more bar(s) (unlock_bar=37) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.32x (15d_median=116538) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.26x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=285.15, vwap=283.21 (aligned_diff=+0.685%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.36% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [78/83] 12:10-BHARATFORG-#3 (BHARATFORG | Auto | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-11_12:10_BHARATFORG_LONG_#3  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1747.00 | SL - | Target - | 1-Bar Slot Vol 4.1x | Day RVOL 1.58x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 11.00 exceeds 0.50*ATR (2.09) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 1 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1747.00, trigger=1736.52 (PDH=1736.00), day_low=1727.10, chase=11.00/2.09 | close>=1736.52 (PDH+0.03%), day_low<=1736.52, chase<=2.09 | Extended chase: close-PDH 11.00 exceeds 0.50*ATR (2.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1743.51 (0.20%), target=1753.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 1 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.24x (15d_median=14786) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.58x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1747.00, vwap=1746.88 (aligned_diff=+0.007%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.51% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [79/83] 12:10-UBL-#4 (UBL | FMCG | LONG) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-11_12:10_UBL_LONG_#4  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1237.90 | SL - | Target - | 1-Bar Slot Vol 0.23x | Day RVOL 0.19x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 8.00 exceeds 0.50*ATR (1.31) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: UBL suppressed for 3 more bar(s) (unlock_bar=37) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=1633) with Day RVOL 0.19x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1237.90, trigger=1230.27 (PDH=1229.90), day_low=1222.50, chase=8.00/1.31 | close>=1230.27 (PDH+0.03%), day_low<=1230.27, chase<=1.31 | Extended chase: close-PDH 8.00 exceeds 0.50*ATR (1.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1235.42 (0.20%), target=1242.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=40, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: UBL suppressed for 3 more bar(s) (unlock_bar=37) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.55x (15d_median=1633) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=1633) with Day RVOL 0.19x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.19x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.19x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1237.90, vwap=1231.71 (aligned_diff=+0.503%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.36% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [80/83] 12:10-BRITANNIA-#5 (BRITANNIA | FMCG | LONG) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-11_12:10_BRITANNIA_LONG_#5  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4867.50 | SL - | Target - | 1-Bar Slot Vol 0.91x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 37.50 exceeds 0.50*ATR (3.55) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=37) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=1198) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=4867.50, trigger=4831.45 (PDH=4830.00), day_low=4805.50, chase=37.50/3.55 | close>=4831.45 (PDH+0.03%), day_low<=4831.45, chase<=3.55 | Extended chase: close-PDH 37.50 exceeds 0.50*ATR (3.55) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=4857.77 (0.20%), target=4886.96, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=37) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.96x (15d_median=1198) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=1198) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4867.50, vwap=4850.41 (aligned_diff=+0.352%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.36% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [81/83] 12:10-INDUSINDBK-#6 (INDUSINDBK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:10_INDUSINDBK_LONG_#6  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.914.80 | SL - | Target - | 1-Bar Slot Vol 2.94x | Day RVOL 3.86x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 9.95 exceeds 0.50*ATR (1.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=914.80, trigger=905.12 (PDH=904.85), day_low=899.75, chase=9.95/1.16 | close>=905.12 (PDH+0.03%), day_low<=905.12, chase<=1.16 | Extended chase: close-PDH 9.95 exceeds 0.50*ATR (1.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=912.97 (0.20%), target=918.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.94x (15d_median=18362) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.86x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=914.80, vwap=907.84 (aligned_diff=+0.767%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.89% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [82/83] 12:10-MARICO-#7 (MARICO | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:10_MARICO_LONG_#7  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.908.95 | SL - | Target - | 1-Bar Slot Vol 1.32x | Day RVOL 0.74x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.40 exceeds 0.50*ATR (0.61) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=37)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=908.95, trigger=903.82 (PDH=903.55), day_low=903.25, chase=5.40/0.61 | close>=903.82 (PDH+0.03%), day_low<=903.82, chase<=0.61 | Extended chase: close-PDH 5.40 exceeds 0.50*ATR (0.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=907.13 (0.20%), target=912.59, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=37) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.42x (15d_median=19658) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.74x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=908.95, vwap=906.69 (aligned_diff=+0.249%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.36% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [83/83] 12:10-KOTAKBANK-#8 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-11_12:10_KOTAKBANK_LONG_#8  |  Micro S3 File: scans/2026-11-11/12-10_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.487.30 | SL - | Target - | 1-Bar Slot Vol 1.94x | Day RVOL 1.24x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.20 exceeds 0.50*ATR (0.58) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=45.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=487.30, trigger=483.24 (PDH=483.10), day_low=481.50, chase=4.20/0.58 | close>=483.24 (PDH+0.03%), day_low<=483.24, chase<=0.58 | Extended chase: close-PDH 4.20 exceeds 0.50*ATR (0.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=486.33 (0.20%), target=489.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=102, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.94x (15d_median=126329) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.24x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=487.30, vwap=485.63 (aligned_diff=+0.344%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.89% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

## 6. Complete AWS S3 Micro Scan File Inventory (20 Compiled Micro Files)

| Bar | Micro S3 File Name | Checked | Speed | Regime | Arm | Eval (P/R) | Evaluated Signals |
| :---: | :--- | :---: | ---: | :--- | ---: | :---: | :--- |
| 09:40 | 09-40_Scan_71Stocks_2Signals_0Passed.json | 16:37:18 | 209 ms | TREND_UP | 2 | 2 (0P / 2R) | 09:40-CANBK-#1 (rejected), 09:40-UNIONBANK-#2 (rejected) |
| 09:45 | 09-45_Scan_71Stocks_2Signals_0Passed.json | 16:37:19 | 190 ms | TREND_UP | 2 | 2 (0P / 2R) | 09:45-CANBK-#1 (rejected), 09:45-UNIONBANK-#2 (rejected) |
| 09:50 | 09-50_Scan_71Stocks_1Signals_0Passed.json | 16:37:19 | 99 ms | TREND_UP | 1 | 1 (0P / 1R) | 09:50-UNIONBANK-#1 (rejected) |
| 10:55 | 10-55_Scan_71Stocks_6Signals_0Passed.json | 16:37:20 | 556 ms | TREND_UP | 6 | 6 (0P / 6R) | 10:55-MOTHERSON-#1 (rejected), 10:55-INDUSINDBK-#2 (rejected), 10:55-BHARATFORG-#3 (rejected), 10:55-KOTAKBANK-#4 (rejected), 10:55-ICICIBANK-#5 (rejected), 10:55-TMPV-#6 (rejected) |
| 11:00 | 11-00_Scan_71Stocks_3Signals_0Passed.json | 16:37:21 | 304 ms | TREND_UP | 3 | 3 (0P / 3R) | 11:00-INDUSINDBK-#1 (rejected), 11:00-KOTAKBANK-#2 (rejected), 11:00-ICICIBANK-#3 (rejected) |
| 11:05 | 11-05_Scan_71Stocks_3Signals_0Passed.json | 16:37:22 | 285 ms | TREND_UP | 3 | 3 (0P / 3R) | 11:05-INDUSINDBK-#1 (rejected), 11:05-KOTAKBANK-#2 (rejected), 11:05-ICICIBANK-#3 (rejected) |
| 11:10 | 11-10_Scan_71Stocks_3Signals_0Passed.json | 16:37:22 | 299 ms | TREND_UP | 3 | 3 (0P / 3R) | 11:10-INDUSINDBK-#1 (rejected), 11:10-KOTAKBANK-#2 (rejected), 11:10-ICICIBANK-#3 (rejected) |
| 11:15 | 11-15_Scan_71Stocks_3Signals_0Passed.json | 16:37:23 | 278 ms | TREND_UP | 3 | 3 (0P / 3R) | 11:15-INDUSINDBK-#1 (rejected), 11:15-ICICIBANK-#2 (rejected), 11:15-KOTAKBANK-#3 (rejected) |
| 11:20 | 11-20_Scan_71Stocks_3Signals_0Passed.json | 16:37:23 | 302 ms | TREND_UP | 3 | 3 (0P / 3R) | 11:20-INDUSINDBK-#1 (rejected), 11:20-KOTAKBANK-#2 (rejected), 11:20-ICICIBANK-#3 (rejected) |
| 11:25 | 11-25_Scan_71Stocks_2Signals_0Passed.json | 16:37:24 | 240 ms | TREND_UP | 2 | 2 (0P / 2R) | 11:25-ICICIBANK-#1 (rejected), 11:25-INDUSINDBK-#2 (rejected) |
| 11:30 | 11-30_Scan_71Stocks_3Signals_0Passed.json | 16:37:24 | 275 ms | TREND_UP | 3 | 3 (0P / 3R) | 11:30-INDUSINDBK-#1 (rejected), 11:30-ICICIBANK-#2 (rejected), 11:30-KOTAKBANK-#3 (rejected) |
| 11:35 | 11-35_Scan_71Stocks_4Signals_0Passed.json | 16:37:25 | 368 ms | TREND_UP | 4 | 4 (0P / 4R) | 11:35-MOTHERSON-#1 (rejected), 11:35-INDUSINDBK-#2 (rejected), 11:35-BHARATFORG-#3 (rejected), 11:35-TMPV-#4 (rejected) |
| 11:40 | 11-40_Scan_71Stocks_5Signals_0Passed.json | 16:37:26 | 415 ms | TREND_UP | 5 | 5 (0P / 5R) | 11:40-MOTHERSON-#1 (rejected), 11:40-INDUSINDBK-#2 (rejected), 11:40-BHARATFORG-#3 (rejected), 11:40-BANDHANBNK-#4 (rejected), 11:40-TMPV-#5 (rejected) |
| 11:45 | 11-45_Scan_71Stocks_7Signals_0Passed.json | 16:37:27 | 596 ms | TREND_UP | 7 | 7 (0P / 7R) | 11:45-DABUR-#1 (rejected), 11:45-ITC-#2 (rejected), 11:45-UBL-#3 (rejected), 11:45-INDUSINDBK-#4 (rejected), 11:45-MARICO-#5 (rejected), 11:45-BRITANNIA-#6 (rejected), 11:45-HINDUNILVR-#7 (rejected) |
| 11:50 | 11-50_Scan_71Stocks_2Signals_0Passed.json | 16:37:27 | 215 ms | TREND_UP | 2 | 2 (0P / 2R) | 11:50-INDUSINDBK-#1 (rejected), 11:50-BANDHANBNK-#2 (rejected) |
| 11:55 | 11-55_Scan_71Stocks_9Signals_0Passed.json | 16:37:29 | 805 ms | TREND_UP | 9 | 9 (0P / 9R) | 11:55-DABUR-#1 (rejected), 11:55-ITC-#2 (rejected), 11:55-MOTHERSON-#3 (rejected), 11:55-UBL-#4 (rejected), 11:55-BHARATFORG-#5 (rejected), 11:55-BRITANNIA-#6 (rejected), 11:55-MARICO-#7 (rejected), 11:55-INDUSINDBK-#8 (rejected), 11:55-BANDHANBNK-#9 (rejected) |
| 12:00 | 12-00_Scan_71Stocks_9Signals_0Passed.json | 16:37:30 | 796 ms | TREND_UP | 9 | 9 (0P / 9R) | 12:00-DABUR-#1 (rejected), 12:00-ITC-#2 (rejected), 12:00-UBL-#3 (rejected), 12:00-MOTHERSON-#4 (rejected), 12:00-BHARATFORG-#5 (rejected), 12:00-BRITANNIA-#6 (rejected), 12:00-INDUSINDBK-#7 (rejected), 12:00-MARICO-#8 (rejected), 12:00-HINDUNILVR-#9 (rejected) |
| 12:05 | 12-05_Scan_71Stocks_8Signals_0Passed.json | 16:37:31 | 703 ms | TREND_UP | 8 | 8 (0P / 8R) | 12:05-DABUR-#1 (rejected), 12:05-ITC-#2 (rejected), 12:05-UBL-#3 (rejected), 12:05-BHARATFORG-#4 (rejected), 12:05-BRITANNIA-#5 (rejected), 12:05-INDUSINDBK-#6 (rejected), 12:05-MARICO-#7 (rejected), 12:05-HINDUNILVR-#8 (rejected) |
| 12:10 | 12-10_Scan_71Stocks_8Signals_0Passed.json | 16:37:32 | 595 ms | TREND_UP | 8 | 8 (0P / 8R) | 12:10-DABUR-#1 (rejected), 12:10-ITC-#2 (rejected), 12:10-BHARATFORG-#3 (rejected), 12:10-UBL-#4 (rejected), 12:10-BRITANNIA-#5 (rejected), 12:10-INDUSINDBK-#6 (rejected), 12:10-MARICO-#7 (rejected), 12:10-KOTAKBANK-#8 (rejected) |
| 15:30 | 15-30_Scan_71Stocks_0Signals_0Passed.json | 16:37:34 | 37 ms | CHOPPY | 0 | 0 (0P / 0R) | - |

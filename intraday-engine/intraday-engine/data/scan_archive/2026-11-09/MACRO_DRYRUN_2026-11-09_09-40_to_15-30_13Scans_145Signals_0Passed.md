# AWS S3 MACRO COMPILED DRY-TESTING REPORT — 2026-11-09 (09:40 to 15:30 IST)

> **Mode:** `DRYRUN` | **Testing Date:** `2026-11-09` | **Window:** `09:40 IST` to `15:30 IST` | **S3 Bucket:** `sunil-trading-signals` (`ap-south-2`)

## Architecture, File Naming & Strategy Configuration

- **Macro PDF File (Compiled):** `scans/2026-11-09/MACRO_DRYRUN_2026-11-09_09-40_to_15-30_13Scans_145Signals_0Passed.pdf`
- **Macro Markdown File (Compiled):** `scans/2026-11-09/MACRO_DRYRUN_2026-11-09_09-40_to_15-30_13Scans_145Signals_0Passed.md`
- **Micro S3 Files (Alag-Alag Har 5m Candle):** `scans/2026-11-09/<HH-MM>_Scan_71Stocks_<S>Signals_<P>Passed.json` (Total `13` Micro JSON files)
- **Live vs Dry Testing Rule:** Live trading candle-by-candle real time chalta hai, isliye live me sirf Micro files banti hain (Macro nahi). Dry Testing me poora date + time period replay hota hai, isliye Micro files ke saath ye Macro `.md` + `.pdf` files banti hain.
- **Context Note:** Compiled from 13 Micro 5m S3 scans for 2026-11-09 (09:40-15:30 IST).

### Strategy: `PDH Breakout` (`strategies/pdh_breakout_v1.002.py`)

- **Timeframe / Lookback:** `5m` | Lookback `50` bars | Sides `LONG, SHORT` | Active Regimes `TREND_UP, TREND_DOWN` (`CHOPPY` blocked)
- **Strategy Params:** `entry_start=09:15`, `entry_cutoff=14:30`, `squareoff_time=15:15`, `vwap_tolerance_pct=0.0005`, `buffer_pct=0.0003`, `vol_mult=1.2`, `vol_mult_strong=1.5`, `vol_baseline_sessions=15`, `rvol_min=0.65`, `rvol_strong=1.0`, `sector_rs_threshold_pct=0.25`, `min_confidence_score=70.0`, `max_chase_atr=0.5`, `atr_length=14`, `atr_stop_mult=0.5`, `min_stop_pct=0.002`, `max_stop_pct=0.015`, `target_r=2.0`, `min_rr=1.0`, `breakeven_at_r=1.0`, `cooldown_bars=3`, `adx_min=18.0`, `block_on_raw_choppy=True`, `breakeven_offset_pct=0.0`, `max_open_positions=5`, `min_capital=10000.0`, `require_level_test=True`, `risk_per_trade_pct=0.01`
- **Risk Rules:** Capital `Rs.50,000` | Product `MIS` (`5.0x`) | Risk/Trade `Rs.500` (Min `Rs.300`) | Notional Cap `Rs.83,333` | Max Open `3` | Max/Sector `2` | Max/Day `6` | Daily Loss Limit `Rs.1,500`

## 1. Macro Executive Summary & 8-Check Bottleneck Analysis

| Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| Testing Date & Window | 2026-11-09 (09:40 - 15:30 IST) | Micro S3 Scans Compiled | 13 JSON files (71 kept stocks/scan) |
| Total Signals Evaluated | 145 signals | Passed (WOULD TRADE) | 0 signal(s) (0.0%) |
| Rejected Signals | 145 signals (100.0%) | Regimes Observed | TREND_DOWN:11, TREND_UP:2 |

### Simulated Trade Execution & Outcome

- Session Summary Log: Dry run complete for 2026-11-09 (09:15–15:30): 75 bars, 0 would trade, 145 rejected | Trades: 0, Net P&L: ₹+0.00 (+0.00R). Bars discarded.

### Time-of-Day Breakdown (IST)

| Time Period (IST) | S3 Scans | Signals Eval | Passed | Rejected | Pass % |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Morning (09:15 - 11:30) | 11 | 139 | 0 | 139 | 0.0% |
| Midday (11:30 - 13:30) | 1 | 6 | 0 | 6 | 0.0% |
| Afternoon (13:30 - 15:30) | 1 | 0 | 0 | 0 | 0.0% |

### 8-Check Bottleneck Analysis (All Signals Combined)

| Step | Check Name | Passed | Failed | Pass % | Kya Samjha (Bottleneck Insight) |
| :---: | :--- | ---: | ---: | ---: | :--- |
| #1 | HG1_REGIME_ALIGNMENT | 145 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #2 | HG2_BREAKOUT_TRIGGER | 5 | 140 | 3.4% | MAIN BOTTLENECK (140 fails: 140 <=14:15, 0 >14:15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | 105 | 40 | 72.4% | Moderate filter (40 fails: 40 <=14:15, 0 >14:15) |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | 64 | 81 | 44.1% | Moderate filter (81 fails: 81 <=14:15, 0 >14:15) |
| #5 | WC1_SLOT_VOLUME | 47 | 98 | 32.4% | Moderate filter (98 fails: 98 <=14:15, 0 >14:15) |
| #6 | WC2_DAY_RVOL | 79 | 66 | 54.5% | Moderate filter (66 fails: 66 <=14:15, 0 >14:15) |
| #7 | WC3_VWAP_ALIGNMENT | 118 | 27 | 81.4% | Moderate filter (27 fails: 27 <=14:15, 0 >14:15) |
| #8 | WC4_SECTOR_STRENGTH | 145 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #9 | CG_WEIGHTED_CONFIDENCE | 47 | 98 | 32.4% | Moderate filter (98 fails: 98 <=14:15, 0 >14:15) |
| #10 | Sizing & Risk Gate | 143 | 2 | 98.6% | Moderate filter (2 fails: 2 <=14:15, 0 >14:15) |

## 2. Market Regime Dissection — Engine Ne Market Ko 'Kya Samjha' Aur 'Kyun Samjha'

### Box A: Engine Ka Current Formula / Approach (`engine/regime.py` + `config.yaml`)

1. **ADX(14) on 5m NIFTY:** Agar `ADX < 20` ho → Weak Trend / Choppy Vote #1.
2. **Session Mean & Crosses(12):** Typical Price `(H+L+C)/3` ka expanding mean from `09:15`. Last 12 bars me close `>= 4` baar Session Mean cross kare → Choppy Vote #2.
3. **Universe Breadth (Adv/Dec vs PDC):** Agar `0.80 <= Breadth <= 1.25` ho → Choppy Vote #3 (`>1.0` Bullish, `<1.0` Bearish).
4. **Decision Rule:** Agar `>= 2` Choppy Votes lage → `Raw = CHOPPY`. Warna agar `NIFTY Close > Session Mean & Breadth > 1.0` → `Raw = TREND_UP`; agar `NIFTY Close < Session Mean & Breadth < 1.0` → `Raw = TREND_DOWN`; warna (dono disagree karein) → `Raw = CHOPPY`.
5. **2-Bar Confirmation:** Active Regime tabhi badalta hai jab naya Raw Regime lagatar `2` consecutive 5m bars (`confirm_bars=2`) par aaye.

### Box B: Real Data Se Nikle Key Approach Insights (Baad Me Tune Karne Ke Liye)

- 1. Low-ADX Trend Calls: Is period me 3/13 scans me ADX(14) < 20 tha, fir bhi engine ne market ko TREND mana (kyunki Crosses < 4 aur Breadth 0.80-1.25 ke bahar tha, so sirf 1/3 choppy vote laga).
- 2. Raw vs Active (2-Bar Delay): 0/13 scans me Raw Regime Active Regime se alag tha (None).
- 3. 'Else' Branch CHOPPY Triggers: 0/13 scans me Choppy Votes < 2 hone ke bawajood Raw=CHOPPY aaya kyunki NIFTY Close Session Mean ke doosri taraf gaya jabki Breadth alag side thi (None).
- 4. Note on Missing Bar Gaps: Jahan 5m bar par 0 stocks ARMED the (ya regime CHOPPY tha), wahan S3 me alag signal-scan JSON save nahi hota (isliye activity feed me unka summary dikhta hai, aur last bar hamesha save hota hai).

| Time | NIFTY% | ADX14 | SessMean | Cross | Breadth (A/D) | Kya Samjha | Kyun Samjha (Exact Inputs & Rule) |
| :---: | ---: | ---: | ---: | :---: | :---: | :--- | :--- |
| 09:40 | -0.28% | 33.29 | 24944.7 | 2 | 0.690 (29/42) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (24944.66) & Breadth 0.69 < 1.0 -> Raw=TREND_DOWN. |
| 09:45 | -0.25% | 31.43 | 24938.6 | 2 | 0.614 (27/44) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (24938.62) & Breadth 0.614 < 1.0 -> Raw=TREND_DOWN. |
| 10:00 | -0.22% | 28.79 | 24937.0 | 4 | 0.732 (30/41) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (24936.95) & Breadth 0.732 < 1.0 -> Raw=TREND_DOWN. |
| 10:45 | -0.56% | 21.56 | 24928.1 | 3 | 0.614 (27/44) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (24928.09) & Breadth 0.614 < 1.0 -> Raw=TREND_DOWN. |
| 10:50 | -0.38% | 21.39 | 24925.5 | 2 | 0.628 (27/43) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (24925.47) & Breadth 0.628 < 1.0 -> Raw=TREND_DOWN. |
| 10:55 | -0.38% | 21.12 | 24923.8 | 2 | 0.651 (28/43) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (24923.75) & Breadth 0.651 < 1.0 -> Raw=TREND_DOWN. |
| 11:00 | -0.40% | 20.52 | 24922.3 | 2 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (24922.31) & Breadth 0.821 < 1.0 -> Raw=TREND_DOWN. |
| 11:05 | -0.45% | 20.36 | 24920.4 | 2 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (24920.4) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 11:10 | -0.48% | 20.55 | 24918.1 | 2 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (24918.14) & Breadth 0.821 < 1.0 -> Raw=TREND_DOWN. |
| 11:15 | -0.31% | 19.67 | 24917.0 | 1 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | 2/3 Choppy votes (ADX 19.67<20, Breadth 0.821 in 0.80-1.25) -> Raw=CHOPPY. [Note: ADX=19.67<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 11:20 | -0.33% | 18.40 | 24916.7 | 0 | 0.972 (35/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | 2/3 Choppy votes (ADX 18.4<20, Breadth 0.972 in 0.80-1.25) -> Raw=CHOPPY. [Note: ADX=18.4<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 12:15 | -0.20% | 18.31 | 24929.8 | 3 | 1.029 (36/35) | Active: TREND_UP<br>(Raw: TREND_UP) | 2/3 Choppy votes (ADX 18.31<20, Breadth 1.029 in 0.80-1.25) -> Raw=CHOPPY. [Note: ADX=18.31<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 15:30 | +0.23% | 25.90 | 24939.5 | 0 | 1.414 (41/29) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (24939.5) & Breadth 1.414 > 1.0 -> Raw=TREND_UP. |

## 3. Sector Rotation Dissection — Engine Ne Sectors Ko 'Kya Samjha' Aur 'Kyun Samjha'

> `Sector Return % = median(member return vs PDC)` | `RS % = Sector Return % - NIFTY %` | `RS >= +0.25% = STRONG`, `RS <= -0.25% = WEAK`.

| Sector (Eligible) | STRONG Scans | WEAK Scans | NEUTRAL Scans | RS % Range (Period) | Avg RS % |
| :--- | ---: | ---: | ---: | :---: | ---: |
| PSU Bank | 13 | 0 | 0 | +1.98% to +4.23% | +2.42% |
| Pharma | 12 | 0 | 1 | +0.11% to +1.53% | +1.03% |
| Energy | 10 | 0 | 3 | -0.05% to +1.18% | +0.70% |
| Realty | 10 | 0 | 3 | -0.14% to +1.00% | +0.65% |
| FMCG | 2 | 2 | 9 | -0.51% to +0.33% | -0.04% |
| Pvt Bank | 1 | 5 | 7 | -0.38% to +0.50% | -0.12% |
| Auto | 0 | 7 | 6 | -0.58% to +0.05% | -0.27% |
| Metal | 0 | 12 | 1 | -0.63% to -0.22% | -0.43% |
| IT | 0 | 13 | 0 | -1.59% to -0.71% | -1.15% |

### Sector Snapshot @ 09:40 IST | Regime: `TREND_DOWN` | NIFTY: `-0.28%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | PSU Bank | 7 | +2.16% | +2.44% | STRONG | Rank #1 & RS +2.44% >= +0.25% (Ret +2.16% vs NIFTY -0.28%) -> STRONG (LONG allowed) |
| #2 | Pharma | 7 | +0.42% | +0.70% | STRONG | Rank #2 & RS +0.70% >= +0.25% (Ret +0.42% vs NIFTY -0.28%) -> STRONG (LONG allowed) |
| #3 | Pvt Bank | 9 | -0.08% | +0.20% | NEUTRAL | Rank #3, RS +0.20% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #4 | Realty | 6 | -0.27% | +0.01% | NEUTRAL | Rank #4, RS +0.01% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | Energy | 9 | -0.33% | -0.05% | NEUTRAL | Rank #5, RS -0.05% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | Metal | 9 | -0.67% | -0.39% | WEAK | Rank #6 & RS -0.39% <= -0.25% (Ret -0.67% vs NIFTY -0.28%) -> WEAK (SHORT allowed) |
| #7 | Auto | 5 | -0.71% | -0.43% | WEAK | Rank #7 & RS -0.43% <= -0.25% (Ret -0.71% vs NIFTY -0.28%) -> WEAK (SHORT allowed) |
| #8 | FMCG | 10 | -0.79% | -0.51% | WEAK | Rank #8 & RS -0.51% <= -0.25% (Ret -0.79% vs NIFTY -0.28%) -> WEAK (SHORT allowed) |
| #9 | IT | 9 | -1.30% | -1.02% | WEAK | Rank #9 & RS -1.02% <= -0.25% (Ret -1.30% vs NIFTY -0.28%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 11:00 IST | Regime: `TREND_DOWN` | NIFTY: `-0.40%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | PSU Bank | 7 | +1.84% | +2.24% | STRONG | Rank #1 & RS +2.24% >= +0.25% (Ret +1.84% vs NIFTY -0.40%) -> STRONG (LONG allowed) |
| #2 | Pharma | 7 | +1.13% | +1.53% | STRONG | Rank #2 & RS +1.53% >= +0.25% (Ret +1.13% vs NIFTY -0.40%) -> STRONG (LONG allowed) |
| #3 | Realty | 6 | +0.53% | +0.93% | STRONG | Rank #3 & RS +0.93% >= +0.25% (Ret +0.53% vs NIFTY -0.40%) -> STRONG (LONG allowed) |
| #4 | Energy | 9 | +0.47% | +0.87% | STRONG | Rank #4 & RS +0.87% >= +0.25% (Ret +0.47% vs NIFTY -0.40%) -> STRONG (LONG allowed) |
| #5 | FMCG | 10 | -0.41% | -0.01% | NEUTRAL | Rank #5, RS -0.01% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | Auto | 5 | -0.54% | -0.14% | NEUTRAL | Rank #6, RS -0.14% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #7 | Pvt Bank | 9 | -0.66% | -0.26% | WEAK | Rank #7 & RS -0.26% <= -0.25% (Ret -0.66% vs NIFTY -0.40%) -> WEAK (SHORT allowed) |
| #8 | Metal | 9 | -0.76% | -0.36% | WEAK | Rank #8 & RS -0.36% <= -0.25% (Ret -0.76% vs NIFTY -0.40%) -> WEAK (SHORT allowed) |
| #9 | IT | 9 | -1.69% | -1.29% | WEAK | Rank #9 & RS -1.29% <= -0.25% (Ret -1.69% vs NIFTY -0.40%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 15:30 IST | Regime: `TREND_UP` | NIFTY: `+0.23%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | PSU Bank | 7 | +4.46% | +4.23% | STRONG | Rank #1 & RS +4.23% >= +0.25% (Ret +4.46% vs NIFTY +0.23%) -> STRONG (LONG allowed) |
| #2 | Energy | 9 | +1.21% | +0.98% | STRONG | Rank #2 & RS +0.98% >= +0.25% (Ret +1.21% vs NIFTY +0.23%) -> STRONG (LONG allowed) |
| #3 | Realty | 6 | +1.15% | +0.92% | STRONG | Rank #3 & RS +0.92% >= +0.25% (Ret +1.15% vs NIFTY +0.23%) -> STRONG (LONG allowed) |
| #4 | Pvt Bank | 9 | +0.73% | +0.50% | STRONG | Rank #4 & RS +0.50% >= +0.25% (Ret +0.73% vs NIFTY +0.23%) -> STRONG (LONG allowed) |
| #5 | Pharma | 7 | +0.34% | +0.11% | NEUTRAL | Rank #5, RS +0.11% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | FMCG | 10 | +0.16% | -0.07% | NEUTRAL | Rank #6, RS -0.07% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #7 | Auto | 5 | -0.10% | -0.33% | WEAK | Rank #7 & RS -0.33% <= -0.25% (Ret -0.10% vs NIFTY +0.23%) -> WEAK (SHORT allowed) |
| #8 | Metal | 9 | -0.30% | -0.53% | WEAK | Rank #8 & RS -0.53% <= -0.25% (Ret -0.30% vs NIFTY +0.23%) -> WEAK (SHORT allowed) |
| #9 | IT | 9 | -1.36% | -1.59% | WEAK | Rank #9 & RS -1.59% <= -0.25% (Ret -1.36% vs NIFTY +0.23%) -> WEAK (SHORT allowed) |

## 4. Scanner Funnel & Complete 71-Stock Dissection ('Kya Samjha' & 'Kyun Samjha')

> Showing full 71-stock dissection for closing scan @ 15:30 IST.

- **Funnel @ 15:30:** Universe `104` -> Kept `71` (Dropped `33`) -> Outside Window `71` -> Sector Filtered `0` -> Far (>0.5 ATR) `0` -> Outside Top-15 `0` -> Shortlisted `0` -> Armed `0` -> Evaluated `0` (`0` Passed)
- **Most Frequently ARMED Stocks (13 Scans):** LTTS (11x), NATIONALUM (10x), TECHM (10x), WIPRO (10x), JINDALSTEL (9x), VEDL (9x), TCS (9x), LTM (7x), COFORGE (6x), HINDALCO (6x), BHARATFORG (5x), TMPV (5x)
- **Most Frequently SHORTLISTED (Near Arm) Stocks:** COALINDIA (6x), ASHOKLEY (4x), SAIL (2x), KOTAKBANK (2x), RBLBANK (2x), M&M (1x), UBL (1x), BANDHANBNK (1x), TMPV (1x), FEDERALBNK (1x), ADANIGREEN (1x), BIOCON (1x)

| Try# | Symbol (Sector) | Stage (Kya) | Levels (Rs.) | Kyun Samjha (Why Taken / Why Not Taken) + Min Condition |
| :---: | :--- | :---: | :--- | :--- |
| #1 | ADANIENT<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2706.30<br>PDH: 2763.4<br>PDL: 2731.0<br>ATR: 69.17 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2763.40 ke 0.50 ATR (₹34.59) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2764.23) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #2 | ADANIGREEN<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1448.90<br>PDH: 1435.0<br>PDL: 1415.6<br>ATR: 39.53 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1435.00 ke 0.50 ATR (₹19.77) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1435.43) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #3 | ASHOKLEY<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 174.86<br>PDH: 178.32<br>PDL: 172.5<br>ATR: 5.21 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹178.32 ke 0.50 ATR (₹2.60) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹178.37) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #4 | AUBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 929.00<br>PDH: 935.7<br>PDL: 922.75<br>ATR: 29.61 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹935.70 ke 0.50 ATR (₹14.80) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹935.98) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #5 | AUROPHARMA<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1855.30<br>PDH: 1814.8<br>PDL: 1798.5<br>ATR: 42.32 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1814.80 ke 0.50 ATR (₹21.16) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1815.34) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #6 | AXISBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1310.70<br>PDH: 1324.3<br>PDL: 1313.9<br>ATR: 27.92 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1324.30 ke 0.50 ATR (₹13.96) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1324.70) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #7 | BANDHANBNK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 168.60<br>PDH: 167.37<br>PDL: 165.15<br>ATR: 6.3 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹167.37 ke 0.50 ATR (₹3.15) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹167.42) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #8 | BANKBARODA<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 260.01<br>PDH: 250.99<br>PDL: 248.51<br>ATR: 5.52 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹250.99 ke 0.50 ATR (₹2.76) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹251.07) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #9 | BANKINDIA<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 145.00<br>PDH: 139.39<br>PDL: 138.24<br>ATR: 3.89 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹139.39 ke 0.50 ATR (₹1.95) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹139.43) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #10 | BHARATFORG<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1725.00<br>PDH: 1754.9<br>PDL: 1735.0<br>ATR: 53.16 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1754.90 ke 0.50 ATR (₹26.58) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1755.43) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #11 | BIOCON<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 368.50<br>PDH: 367.95<br>PDL: 365.45<br>ATR: 9.17 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹367.95 ke 0.50 ATR (₹4.58) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹368.06) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #12 | BPCL<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 316.00<br>PDH: 320.95<br>PDL: 316.9<br>ATR: 8.2 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹320.95 ke 0.50 ATR (₹4.10) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹321.05) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #13 | BRITANNIA<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 4790.00<br>PDH: 4812.0<br>PDL: 4780.0<br>ATR: 119.95 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4812.00 ke 0.50 ATR (₹59.98) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4813.44) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #14 | CANBK<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 128.10<br>PDH: 123.8<br>PDL: 122.6<br>ATR: 3.19 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹123.80 ke 0.50 ATR (₹1.59) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹123.84) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #15 | CIPLA<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1403.80<br>PDH: 1416.0<br>PDL: 1405.8<br>ATR: 24.44 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1416.00 ke 0.50 ATR (₹12.22) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1416.42) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #16 | COALINDIA<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 401.50<br>PDH: 403.85<br>PDL: 400.2<br>ATR: 9.26 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹403.85 ke 0.50 ATR (₹4.63) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹403.97) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #17 | COFORGE<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2047.00<br>PDH: 2089.8<br>PDL: 2068.0<br>ATR: 66.43 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2089.80 ke 0.50 ATR (₹33.22) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2090.43) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #18 | COLPAL<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1695.00<br>PDH: 1698.0<br>PDL: 1682.2<br>ATR: 46.5 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1698.00 ke 0.50 ATR (₹23.25) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1698.51) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #19 | DABUR<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 375.25<br>PDH: 383.1<br>PDL: 380.95<br>ATR: 9.5 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹383.10 ke 0.50 ATR (₹4.75) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹383.21) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #20 | DLF<br>(Realty: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 755.00<br>PDH: 755.0<br>PDL: 745.0<br>ATR: 16.75 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹755.00 ke 0.50 ATR (₹8.38) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹755.23) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #21 | DRREDDY<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1385.00<br>PDH: 1380.6<br>PDL: 1368.0<br>ATR: 26.82 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1380.60 ke 0.50 ATR (₹13.41) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1381.01) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #22 | FEDERALBNK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 344.10<br>PDH: 339.9<br>PDL: 336.05<br>ATR: 8.71 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹339.90 ke 0.50 ATR (₹4.36) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹340.00) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #23 | GAIL<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 188.00<br>PDH: 186.94<br>PDL: 184.55<br>ATR: 4.13 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹186.94 ke 0.50 ATR (₹2.06) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹187.00) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #24 | GODREJCP<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 850.65<br>PDH: 854.75<br>PDL: 850.0<br>ATR: 23.07 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹854.75 ke 0.50 ATR (₹11.54) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹855.01) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #25 | GODREJPROP<br>(Realty: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1814.60<br>PDH: 1819.9<br>PDL: 1784.6<br>ATR: 58.4 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1819.90 ke 0.50 ATR (₹29.20) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1820.45) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #26 | HCLTECH<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1407.00<br>PDH: 1449.1<br>PDL: 1440.7<br>ATR: 39.76 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1449.10 ke 0.50 ATR (₹19.88) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1449.53) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #27 | HDFCBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 798.15<br>PDH: 795.0<br>PDL: 782.65<br>ATR: 16.6 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹795.00 ke 0.50 ATR (₹8.30) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹795.24) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #28 | HINDALCO<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 960.00<br>PDH: 971.2<br>PDL: 952.5<br>ATR: 24.68 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹971.20 ke 0.50 ATR (₹12.34) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹971.49) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #29 | HINDUNILVR<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1990.30<br>PDH: 2009.0<br>PDL: 1997.0<br>ATR: 44.62 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2009.00 ke 0.50 ATR (₹22.31) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2009.60) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #30 | ICICIBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1589.00<br>PDH: 1577.8<br>PDL: 1564.5<br>ATR: 32.71 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1577.80 ke 0.50 ATR (₹16.36) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1578.27) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #31 | INDIANB<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 933.70<br>PDH: 906.25<br>PDL: 892.0<br>ATR: 22.37 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹906.25 ke 0.50 ATR (₹11.19) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹906.52) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #32 | INDUSINDBK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 895.00<br>PDH: 914.4<br>PDL: 899.65<br>ATR: 25.2 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹914.40 ke 0.50 ATR (₹12.60) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹914.67) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #33 | INFY<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1154.10<br>PDH: 1180.5<br>PDL: 1171.6<br>ATR: 37.19 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1180.50 ke 0.50 ATR (₹18.59) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1180.85) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #34 | IOC<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 146.85<br>PDH: 146.84<br>PDL: 145.0<br>ATR: 3.17 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹146.84 ke 0.50 ATR (₹1.58) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹146.88) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #35 | ITC<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 278.80<br>PDH: 284.25<br>PDL: 282.7<br>ATR: 5.88 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹284.25 ke 0.50 ATR (₹2.94) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹284.34) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #36 | JINDALSTEL<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1146.00<br>PDH: 1170.6<br>PDL: 1151.8<br>ATR: 26.57 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1170.60 ke 0.50 ATR (₹13.29) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1170.95) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #37 | JSWSTEEL<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1347.00<br>PDH: 1369.3<br>PDL: 1351.1<br>ATR: 32.19 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1369.30 ke 0.50 ATR (₹16.09) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1369.71) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #38 | KOTAKBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 479.50<br>PDH: 481.85<br>PDL: 477.0<br>ATR: 9.71 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹481.85 ke 0.50 ATR (₹4.86) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹481.99) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #39 | LODHA<br>(Realty: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1195.00<br>PDH: 1194.0<br>PDL: 1165.5<br>ATR: 40.79 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1194.00 ke 0.50 ATR (₹20.39) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1194.36) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #40 | LTM<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 4318.20<br>PDH: 4369.5<br>PDL: 4324.2<br>ATR: 142.92 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4369.50 ke 0.50 ATR (₹71.46) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4370.81) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #41 | LTTS<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 4194.50<br>PDH: 4317.7<br>PDL: 4241.8<br>ATR: 158.6 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4317.70 ke 0.50 ATR (₹79.30) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4319.00) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #42 | LUPIN<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 2025.00<br>PDH: 2009.0<br>PDL: 1992.2<br>ATR: 38.26 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2009.00 ke 0.50 ATR (₹19.13) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2009.60) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #43 | M&M<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 3290.60<br>PDH: 3299.7<br>PDL: 3267.8<br>ATR: 74.53 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹3299.70 ke 0.50 ATR (₹37.27) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹3300.69) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #44 | MARICO<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 902.00<br>PDH: 904.0<br>PDL: 893.2<br>ATR: 19.37 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹904.00 ke 0.50 ATR (₹9.69) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹904.27) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #45 | MOTHERSON<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 161.91<br>PDH: 160.68<br>PDL: 159.0<br>ATR: 5.26 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹160.68 ke 0.50 ATR (₹2.63) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹160.73) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #46 | MPHASIS<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2455.00<br>PDH: 2536.7<br>PDL: 2515.4<br>ATR: 89.77 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2536.70 ke 0.50 ATR (₹44.88) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2537.46) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #47 | NATIONALUM<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 329.00<br>PDH: 328.0<br>PDL: 325.0<br>ATR: 10.6 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹328.00 ke 0.50 ATR (₹5.30) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹328.10) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #48 | NESTLEIND<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1297.80<br>PDH: 1285.9<br>PDL: 1273.5<br>ATR: 37.27 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1285.90 ke 0.50 ATR (₹18.64) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1286.29) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #49 | NTPC<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 328.75<br>PDH: 325.0<br>PDL: 321.45<br>ATR: 7.79 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹325.00 ke 0.50 ATR (₹3.90) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹325.10) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #50 | OBEROIRLTY<br>(Realty: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1775.00<br>PDH: 1753.7<br>PDL: 1734.4<br>ATR: 41.79 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1753.70 ke 0.50 ATR (₹20.89) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1754.23) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #51 | ONGC<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 233.50<br>PDH: 234.98<br>PDL: 233.37<br>ATR: 4.44 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹234.98 ke 0.50 ATR (₹2.22) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹235.05) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #52 | PHOENIXLTD<br>(Realty: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 2147.00<br>PDH: 2163.6<br>PDL: 2115.5<br>ATR: 53.73 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2163.60 ke 0.50 ATR (₹26.86) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2164.25) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #53 | PNB<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 132.17<br>PDH: 127.28<br>PDL: 125.03<br>ATR: 3.05 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹127.28 ke 0.50 ATR (₹1.52) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹127.32) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #54 | POWERGRID<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 257.95<br>PDH: 261.95<br>PDL: 260.3<br>ATR: 6.01 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹261.95 ke 0.50 ATR (₹3.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹262.03) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #55 | PRESTIGE<br>(Realty: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1597.50<br>PDH: 1649.9<br>PDL: 1600.0<br>ATR: 49.15 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1649.90 ke 0.50 ATR (₹24.57) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1650.39) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #56 | RBLBANK<br>(Pvt Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 379.00<br>PDH: 381.95<br>PDL: 375.4<br>ATR: 12.01 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹381.95 ke 0.50 ATR (₹6.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹382.06) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #57 | RELIANCE<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1324.40<br>PDH: 1324.6<br>PDL: 1314.8<br>ATR: 31.49 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1324.60 ke 0.50 ATR (₹15.74) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1325.00) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #58 | SAIL<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 169.59<br>PDH: 172.9<br>PDL: 171.0<br>ATR: 5.21 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹172.90 ke 0.50 ATR (₹2.60) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹172.95) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #59 | SBIN<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 1042.00<br>PDH: 1023.7<br>PDL: 1015.3<br>ATR: 20.57 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1023.70 ke 0.50 ATR (₹10.29) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1024.01) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #60 | SUNPHARMA<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1904.50<br>PDH: 1929.4<br>PDL: 1868.9<br>ATR: 42.3 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1929.40 ke 0.50 ATR (₹21.15) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1929.98) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #61 | TATACONSUM<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1083.90<br>PDH: 1089.4<br>PDL: 1080.0<br>ATR: 24.74 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1089.40 ke 0.50 ATR (₹12.37) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1089.73) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #62 | TATAPOWER<br>(Energy: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 360.00<br>PDH: 354.0<br>PDL: 351.6<br>ATR: 8.0 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹354.00 ke 0.50 ATR (₹4.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹354.11) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #63 | TATASTEEL<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 184.85<br>PDH: 192.03<br>PDL: 188.6<br>ATR: 4.7 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹192.03 ke 0.50 ATR (₹2.35) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹192.09) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #64 | TCS<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2475.40<br>PDH: 2513.0<br>PDL: 2493.0<br>ATR: 72.47 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2513.00 ke 0.50 ATR (₹36.23) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2513.75) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #65 | TECHM<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1805.00<br>PDH: 1840.0<br>PDL: 1826.0<br>ATR: 53.37 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1840.00 ke 0.50 ATR (₹26.68) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1840.55) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #66 | TMPV<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 295.00<br>PDH: 296.0<br>PDL: 293.75<br>ATR: 7.06 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹296.00 ke 0.50 ATR (₹3.53) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹296.09) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #67 | TORNTPHARM<br>(Pharma: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 4780.00<br>PDH: 4799.9<br>PDL: 4754.2<br>ATR: 97.88 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4799.90 ke 0.50 ATR (₹48.94) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4801.34) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #68 | UBL<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1224.00<br>PDH: 1210.0<br>PDL: 1196.2<br>ATR: 38.73 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1210.00 ke 0.50 ATR (₹19.36) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1210.36) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #69 | UNIONBANK<br>(PSU Bank: STRONG) | OUTSIDE_ENTRY_WINDOW | LTP: 197.00<br>PDH: 188.3<br>PDL: 186.13<br>ATR: 4.5 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹188.30 ke 0.50 ATR (₹2.25) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹188.36) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #70 | VEDL<br>(Metal: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 262.00<br>PDH: 264.88<br>PDL: 260.8<br>ATR: 7.67 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹264.88 ke 0.50 ATR (₹3.83) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹264.96) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #71 | WIPRO<br>(IT: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 199.00<br>PDH: 198.85<br>PDL: 197.36<br>ATR: 5.14 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹198.85 ke 0.50 ATR (₹2.57) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹198.91) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |

## 5. Complete Chronological Signal-by-Signal Dissection (All 145 Signals)

### [1/145] 09:40-LTTS-#1 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_09:40_LTTS_SHORT_#1  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4227.10 | SL - | Target - | 1-Bar Slot Vol 0.15x | Day RVOL 0.08x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=5618) with Day RVOL 0.08x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.08x < 0.65x (scored 0/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4227.10 vs VWAP=4205.64 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4227.10, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=14.70/10.85 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=10.85 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4237.95 (0.26%), target=4205.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=5618) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=5618) with Day RVOL 0.08x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.08x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.08x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4227.10, vwap=4205.64 (aligned_diff=-0.510%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4227.10 vs VWAP=4205.64 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 20.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [2/145] 09:40-TATASTEEL-#2 (TATASTEEL | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_09:40_TATASTEEL_SHORT_#2  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.187.50 | SL - | Target - | 1-Bar Slot Vol 3.03x | Day RVOL 3.69x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.50)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=187.50, trigger=188.54 (PDL=188.60), day_high=193.70, chase=1.10/0.50 | close<=188.54 (PDL-0.03%), day_high>=188.54, chase<=0.50 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=188.04 (0.29%), target=186.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=266, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.21x (15d_median=262646) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.69x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=187.50, vwap=189.19 (aligned_diff=+0.893%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [3/145] 09:40-TMPV-#3 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:40_TMPV_SHORT_#3  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.293.20 | SL - | Target - | 1-Bar Slot Vol 0.78x | Day RVOL 0.86x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.55 exceeds 0.50*ATR (0.42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=139725) with Day RVOL 0.86x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=293.20 vs VWAP=292.42 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=293.20, trigger=293.66 (PDL=293.75), day_high=295.05, chase=0.55/0.42 | close<=293.66 (PDL-0.03%), day_high>=293.66, chase<=0.42 | Extended chase: PDL-close 0.55 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.79 (0.20%), target=292.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=170, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=139725) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=139725) with Day RVOL 0.86x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.86x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=293.20, vwap=292.42 (aligned_diff=-0.267%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=293.20 vs VWAP=292.42 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 32.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [4/145] 09:40-COLPAL-#4 (COLPAL | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:40_COLPAL_SHORT_#4  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1668.90 | SL - | Target - | 1-Bar Slot Vol 0.65x | Day RVOL 0.26x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.30 exceeds 0.50*ATR (2.15) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=7162) with Day RVOL 0.26x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.26x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1668.90, trigger=1681.70 (PDL=1682.20), day_high=1691.00, chase=13.30/2.15 | close<=1681.70 (PDL-0.03%), day_high>=1681.70, chase<=2.15 | Extended chase: PDL-close 13.30 exceeds 0.50*ATR (2.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1672.24 (0.20%), target=1662.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=29, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=7162) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=7162) with Day RVOL 0.26x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.26x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.26x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1668.90, vwap=1674.60 (aligned_diff=+0.340%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [5/145] 09:40-TECHM-#5 (TECHM | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_09:40_TECHM_SHORT_#5  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1821.50 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.45x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (3.47) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=39170) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1821.50 vs VWAP=1813.55 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 25.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1821.50, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=4.50/3.47 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=3.47 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (3.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1825.14 (0.20%), target=1814.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.66x (15d_median=39170) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=39170) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.45x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1821.50, vwap=1813.55 (aligned_diff=-0.438%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1821.50 vs VWAP=1813.55 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 25.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 25.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [6/145] 09:40-NATIONALUM-#6 (NATIONALUM | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_09:40_NATIONALUM_SHORT_#6  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.00 | SL - | Target - | 1-Bar Slot Vol 0.65x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.00 exceeds 0.50*ATR (0.54) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=68419) with Day RVOL 0.95x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.00, trigger=324.90 (PDL=325.00), day_high=328.00, chase=2.00/0.54 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.54 | Extended chase: PDL-close 2.00 exceeds 0.50*ATR (0.54) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.65 (0.20%), target=321.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=154, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.75x (15d_median=68419) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=68419) with Day RVOL 0.95x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.00, vwap=324.88 (aligned_diff=+0.579%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [7/145] 09:40-COALINDIA-#7 (COALINDIA | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:40_COALINDIA_SHORT_#7  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.399.45 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.35x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=98728) with Day RVOL 0.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.35x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=399.45, trigger=400.08 (PDL=400.20), day_high=403.50, chase=0.75/0.34 | close<=400.08 (PDL-0.03%), day_high>=400.08, chase<=0.34 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=400.25 (0.20%), target=397.85, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=125, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=98728) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=98728) with Day RVOL 0.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.35x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.35x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=399.45, vwap=400.56 (aligned_diff=+0.277%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [8/145] 09:40-MPHASIS-#8 (MPHASIS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:40_MPHASIS_SHORT_#8  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2480.00 | SL - | Target - | 1-Bar Slot Vol 1.13x | Day RVOL 0.57x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 35.40 exceeds 0.50*ATR (6.28) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.27x (15d median=4384) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2480.00, trigger=2514.65 (PDL=2515.40), day_high=2515.10, chase=35.40/6.28 | close<=2514.65 (PDL-0.03%), day_high>=2514.65, chase<=6.28 | Extended chase: PDL-close 35.40 exceeds 0.50*ATR (6.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2486.28 (0.25%), target=2467.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.27x (15d_median=4384) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.27x (15d median=4384) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.57x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2480.00, vwap=2486.39 (aligned_diff=+0.257%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [9/145] 09:40-BRITANNIA-#9 (BRITANNIA | FMCG | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_09:40_BRITANNIA_SHORT_#9  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.4775.40 | SL Rs.4785.60 | Target Rs.4755.00 | 1-Bar Slot Vol 1.36x | Day RVOL 0.71x
- **Kya & Kyun Samjha (FAILED 2/10): Notional cap leaves risk ₹173 < min ₹300 | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4775.40 vs VWAP=4772.15 exceeds 0.05% tolerance | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=4775.40, trigger=4778.57 (PDL=4780.00), day_high=4790.50, chase=4.60/5.65 | close<=4778.57 (PDL-0.03%), day_high>=4778.57, chase<=5.65 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4785.60 (0.21%), target=4755.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.59x (15d_median=1843) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.71x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4775.40, vwap=4772.15 (aligned_diff=-0.068%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4775.40 vs VWAP=4772.15 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹173 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [10/145] 09:40-JINDALSTEL-#10 (JINDALSTEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:40_JINDALSTEL_SHORT_#10  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1147.00 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 1.07x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.80 exceeds 0.50*ATR (1.88) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=13540) with Day RVOL 1.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1147.00, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=4.80/1.88 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.88 | Extended chase: PDL-close 4.80 exceeds 0.50*ATR (1.88) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1149.29 (0.20%), target=1142.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.96x (15d_median=13540) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=13540) with Day RVOL 1.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.07x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1147.00, vwap=1150.18 (aligned_diff=+0.276%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [11/145] 09:40-VEDL-#11 (VEDL | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_09:40_VEDL_SHORT_#11  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.86 | SL - | Target - | 1-Bar Slot Vol 0.97x | Day RVOL 0.8x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.94 exceeds 0.50*ATR (0.42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.03x (15d median=183512) with Day RVOL 0.80x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.86, trigger=260.72 (PDL=260.80), day_high=263.97, chase=0.94/0.42 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.42 | Extended chase: PDL-close 0.94 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.45 (0.23%), target=258.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=192, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.03x (15d_median=183512) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.03x (15d median=183512) with Day RVOL 0.80x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.80x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.86, vwap=261.40 (aligned_diff=+0.589%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [12/145] 09:40-BHARATFORG-#12 (BHARATFORG | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_09:40_BHARATFORG_SHORT_#12  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1722.00 | SL - | Target - | 1-Bar Slot Vol 2.15x | Day RVOL 0.77x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.00 exceeds 0.50*ATR (2.72)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1722.00, trigger=1734.48 (PDL=1735.00), day_high=1734.60, chase=13.00/2.72 | close<=1734.48 (PDL-0.03%), day_high>=1734.48, chase<=2.72 | Extended chase: PDL-close 13.00 exceeds 0.50*ATR (2.72) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1726.80 (0.28%), target=1712.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=29, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.15x (15d_median=6876) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.77x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1722.00, vwap=1723.97 (aligned_diff=+0.114%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [13/145] 09:40-WIPRO-#13 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_09:40_WIPRO_SHORT_#13  |  Micro S3 File: scans/2026-11-09/09-40_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.62 | SL - | Target - | 1-Bar Slot Vol 0.29x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.74 exceeds 0.50*ATR (0.26) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=340252) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=196.62 vs VWAP=196.40 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.29 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.62, trigger=197.30 (PDL=197.36), day_high=197.61, chase=0.74/0.26 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.26 | Extended chase: PDL-close 0.74 exceeds 0.50*ATR (0.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=197.01 (0.20%), target=195.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:40, cap=50000, open_pos=0/3, qty=254, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.34x (15d_median=340252) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=340252) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=196.62, vwap=196.40 (aligned_diff=-0.112%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=196.62 vs VWAP=196.40 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 20.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [14/145] 09:45-INDUSINDBK-#1 (INDUSINDBK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_09:45_INDUSINDBK_SHORT_#1  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.898.00 | SL - | Target - | 1-Bar Slot Vol 1.2x | Day RVOL 0.86x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (1.55)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=898.00, trigger=899.38 (PDL=899.65), day_high=904.85, chase=1.65/1.55 | close<=899.38 (PDL-0.03%), day_high>=899.38, chase<=1.55 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (1.55) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=902.25 (0.47%), target=889.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.20x (15d_median=31536) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.86x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=898.00, vwap=901.19 (aligned_diff=+0.354%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [15/145] 09:45-LTTS-#2 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_09:45_LTTS_SHORT_#2  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4205.00 | SL - | Target - | 1-Bar Slot Vol 0.33x | Day RVOL 0.08x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 3 more bar(s) (unlock_bar=8) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=5724) with Day RVOL 0.08x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.08x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4205.00, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=36.80/11.13 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=11.13 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4229.60 (0.59%), target=4155.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.33x (15d_median=5724) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=5724) with Day RVOL 0.08x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.08x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.08x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4205.00, vwap=4206.28 (aligned_diff=+0.030%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [16/145] 09:45-TATASTEEL-#3 (TATASTEEL | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_09:45_TATASTEEL_SHORT_#3  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.187.46 | SL - | Target - | 1-Bar Slot Vol 2.86x | Day RVOL 3.58x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.14 exceeds 0.50*ATR (0.48) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATASTEEL suppressed for 3 more bar(s) (unlock_bar=8)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=187.46, trigger=188.54 (PDL=188.60), day_high=193.70, chase=1.14/0.48 | close<=188.54 (PDL-0.03%), day_high>=188.54, chase<=0.48 | Extended chase: PDL-close 1.14 exceeds 0.50*ATR (0.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=187.94 (0.26%), target=186.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=266, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATASTEEL suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.61x (15d_median=181921) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.58x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=187.46, vwap=189.11 (aligned_diff=+0.873%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [17/145] 09:45-TMPV-#4 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_09:45_TMPV_SHORT_#4  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.85 | SL - | Target - | 1-Bar Slot Vol 1.07x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.42) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=8) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=100564) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=292.85 vs VWAP=292.46 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.85, trigger=293.66 (PDL=293.75), day_high=295.05, chase=0.90/0.42 | close<=293.66 (PDL-0.03%), day_high>=293.66, chase<=0.42 | Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.44 (0.20%), target=291.67, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=170, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.07x (15d_median=100564) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=100564) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=292.85, vwap=292.46 (aligned_diff=-0.133%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=292.85 vs VWAP=292.46 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.58% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 32.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [18/145] 09:45-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_09:45_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.3265.90 | SL Rs.3272.43 | Target Rs.3252.84 | 1-Bar Slot Vol 1.82x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 1/10): Notional cap leaves risk ₹163 < min ₹300 | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=3265.90, trigger=3266.82 (PDL=3267.80), day_high=3302.20, chase=1.90/5.58 | close<=3266.82 (PDL-0.03%), day_high>=3266.82, chase<=5.58 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3272.43 (0.20%), target=3252.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=15, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.82x (15d_median=19180) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3265.90, vwap=3267.28 (aligned_diff=+0.042%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.58% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹163 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [19/145] 09:45-BRITANNIA-#6 (BRITANNIA | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:45_BRITANNIA_SHORT_#6  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4775.50 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 0.68x
- **Kya & Kyun Samjha (FAILED 4/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=8) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=1886) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4775.50 vs VWAP=4772.18 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=4775.50, trigger=4778.57 (PDL=4780.00), day_high=4790.50, chase=4.50/5.69 | close<=4778.57 (PDL-0.03%), day_high>=4778.57, chase<=5.69 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4785.05 (0.20%), target=4756.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.01x (15d_median=1886) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=1886) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.68x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4775.50, vwap=4772.18 (aligned_diff=-0.070%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4775.50 vs VWAP=4772.18 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.44% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 32.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [20/145] 09:45-AUBANK-#7 (AUBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:45_AUBANK_SHORT_#7  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.911.55 | SL - | Target - | 1-Bar Slot Vol 1.2x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.20 exceeds 0.50*ATR (1.46) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=27384) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=911.55, trigger=922.47 (PDL=922.75), day_high=930.50, chase=11.20/1.46 | close<=922.47 (PDL-0.03%), day_high>=922.47, chase<=1.46 | Extended chase: PDL-close 11.20 exceeds 0.50*ATR (1.46) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=914.85 (0.36%), target=904.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.20x (15d_median=27384) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=27384) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=911.55, vwap=918.45 (aligned_diff=+0.751%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [21/145] 09:45-JINDALSTEL-#8 (JINDALSTEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:45_JINDALSTEL_SHORT_#8  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1148.30 | SL - | Target - | 1-Bar Slot Vol 0.56x | Day RVOL 0.98x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.82) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=8) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=9760) with Day RVOL 0.98x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1148.30, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=3.50/1.82 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.82 | Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.82) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1150.60 (0.20%), target=1143.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.63x (15d_median=9760) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=9760) with Day RVOL 0.98x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.98x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1148.30, vwap=1150.09 (aligned_diff=+0.156%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [22/145] 09:45-NATIONALUM-#9 (NATIONALUM | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_09:45_NATIONALUM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.322.95 | SL - | Target - | 1-Bar Slot Vol 0.58x | Day RVOL 0.91x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.05 exceeds 0.50*ATR (0.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=8) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=73484) with Day RVOL 0.91x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=322.95, trigger=324.90 (PDL=325.00), day_high=328.00, chase=2.05/0.53 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.53 | Extended chase: PDL-close 2.05 exceeds 0.50*ATR (0.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.60 (0.20%), target=321.65, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=73484) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=73484) with Day RVOL 0.91x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.91x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=322.95, vwap=324.79 (aligned_diff=+0.567%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [23/145] 09:45-COLPAL-#10 (COLPAL | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_09:45_COLPAL_SHORT_#10  |  Micro S3 File: scans/2026-11-09/09-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1668.10 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.25x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 14.10 exceeds 0.50*ATR (2.09) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: COLPAL suppressed for 3 more bar(s) (unlock_bar=8) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.35x (15d median=10832) with Day RVOL 0.25x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.25x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1668.10, trigger=1681.70 (PDL=1682.20), day_high=1691.00, chase=14.10/2.09 | close<=1681.70 (PDL-0.03%), day_high>=1681.70, chase<=2.09 | Extended chase: PDL-close 14.10 exceeds 0.50*ATR (2.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1671.44 (0.20%), target=1661.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=29, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: COLPAL suppressed for 3 more bar(s) (unlock_bar=8) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.35x (15d_median=10832) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.35x (15d median=10832) with Day RVOL 0.25x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.25x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.25x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1668.10, vwap=1673.82 (aligned_diff=+0.342%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.44% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [24/145] 10:00-AUBANK-#1 (AUBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:00_AUBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.920.75 | SL - | Target - | 1-Bar Slot Vol 6.71x | Day RVOL 0.76x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.00 exceeds 0.50*ATR (1.67) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 1 more bar(s) (unlock_bar=9) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=920.75 vs VWAP=918.15 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=920.75, trigger=922.47 (PDL=922.75), day_high=930.50, chase=2.00/1.67 | close<=922.47 (PDL-0.03%), day_high>=922.47, chase<=1.67 | Extended chase: PDL-close 2.00 exceeds 0.50*ATR (1.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=922.59 (0.20%), target=917.07, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:00, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 1 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.71x (15d_median=22218) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.76x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=920.75, vwap=918.15 (aligned_diff=-0.283%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=920.75 vs VWAP=918.15 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [25/145] 10:00-LTTS-#2 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:00_LTTS_SHORT_#2  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4215.20 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 0.08x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.69x (15d median=1862) with Day RVOL 0.08x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.08x < 0.65x (scored 0/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4215.20 vs VWAP=4208.62 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4215.20, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=26.60/10.49 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=10.49 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4228.10 (0.31%), target=4189.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.69x (15d_median=1862) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.69x (15d median=1862) with Day RVOL 0.08x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.08x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.08x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4215.20, vwap=4208.62 (aligned_diff=-0.156%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4215.20 vs VWAP=4208.62 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 20.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [26/145] 10:00-INDUSINDBK-#3 (INDUSINDBK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_10:00_INDUSINDBK_SHORT_#3  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.896.05 | SL - | Target - | 1-Bar Slot Vol 1.61x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.56) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=896.05, trigger=899.38 (PDL=899.65), day_high=904.85, chase=3.60/1.56 | close<=899.38 (PDL-0.03%), day_high>=899.38, chase<=1.56 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=898.40 (0.26%), target=891.35, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:00, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDUSINDBK suppressed for 1 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.61x (15d_median=16876) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=896.05, vwap=900.47 (aligned_diff=+0.491%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [27/145] 10:00-TECHM-#4 (TECHM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:00_TECHM_SHORT_#4  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1821.00 | SL - | Target - | 1-Bar Slot Vol 0.4x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.00 exceeds 0.50*ATR (3.27) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=30228) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1821.00 vs VWAP=1815.05 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1821.00, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=5.00/3.27 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=3.27 | Extended chase: PDL-close 5.00 exceeds 0.50*ATR (3.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1824.64 (0.20%), target=1813.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.45x (15d_median=30228) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=30228) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1821.00, vwap=1815.05 (aligned_diff=-0.328%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1821.00 vs VWAP=1815.05 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 32.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [28/145] 10:00-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:00_FEDERALBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.335.05 | SL - | Target - | 1-Bar Slot Vol 0.82x | Day RVOL 0.99x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=335.05, trigger=335.95 (PDL=336.05), day_high=338.85, chase=1.00/0.48 | close<=335.95 (PDL-0.03%), day_high>=335.95, chase<=0.48 | Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=335.90 (0.25%), target=333.35, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=149, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.46x (15d_median=78475) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.99x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=335.05, vwap=335.11 (aligned_diff=+0.018%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [29/145] 10:00-BHARATFORG-#6 (BHARATFORG | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:00_BHARATFORG_SHORT_#6  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1721.20 | SL - | Target - | 1-Bar Slot Vol 0.42x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.80 exceeds 0.50*ATR (2.67) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=11350) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1721.20, trigger=1734.48 (PDL=1735.00), day_high=1734.60, chase=13.80/2.67 | close<=1734.48 (PDL-0.03%), day_high>=1734.48, chase<=2.67 | Extended chase: PDL-close 13.80 exceeds 0.50*ATR (2.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1724.64 (0.20%), target=1714.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=29, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.47x (15d_median=11350) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=11350) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1721.20, vwap=1721.97 (aligned_diff=+0.045%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [30/145] 10:00-TCS-#7 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:00_TCS_SHORT_#7  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2474.20 | SL - | Target - | 1-Bar Slot Vol 0.39x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 18.80 exceeds 0.50*ATR (3.89) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=46919) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=2474.20 vs VWAP=2468.98 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2474.20, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=18.80/3.89 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=3.89 | Extended chase: PDL-close 18.80 exceeds 0.50*ATR (3.89) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2479.15 (0.20%), target=2464.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=46919) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=46919) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=2474.20, vwap=2468.98 (aligned_diff=-0.211%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=2474.20 vs VWAP=2468.98 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 20.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [31/145] 10:00-M&M-#8 (M&M | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_10:00_M&M_SHORT_#8  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3261.40 | SL - | Target - | 1-Bar Slot Vol 1.44x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.40 exceeds 0.50*ATR (5.32) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3261.40, trigger=3266.82 (PDL=3267.80), day_high=3302.20, chase=6.40/5.32 | close<=3266.82 (PDL-0.03%), day_high>=3266.82, chase<=5.32 | Extended chase: PDL-close 6.40 exceeds 0.50*ATR (5.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3267.92 (0.20%), target=3248.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:00, cap=50000, open_pos=0/3, qty=15, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.44x (15d_median=18438) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3261.40, vwap=3267.02 (aligned_diff=+0.172%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [32/145] 10:00-COFORGE-#9 (COFORGE | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:00_COFORGE_SHORT_#9  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2039.00 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 2059.50 < 2067.38 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=37412) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2039.00, trigger=2067.38 (PDL=2068.00), day_high=2059.50, chase=29.00/3.85 | close<=2067.38 (PDL-0.03%), day_high>=2067.38, chase<=3.85 | Untested gap-down: day_high_so_far 2059.50 < 2067.38 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2043.08 (0.20%), target=2030.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=24, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=37412) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=37412) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2039.00, vwap=2040.98 (aligned_diff=+0.097%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [33/145] 10:00-WIPRO-#10 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:00_WIPRO_SHORT_#10  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.17 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.19 exceeds 0.50*ATR (0.24) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=260201) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.17, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.19/0.24 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.24 | Extended chase: PDL-close 1.19 exceeds 0.50*ATR (0.24) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.56 (0.20%), target=195.39, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=254, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.48x (15d_median=260201) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=260201) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.17, vwap=196.37 (aligned_diff=+0.102%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [34/145] 10:00-LTM-#11 (LTM | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:00_LTM_SHORT_#11  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4273.10 | SL - | Target - | 1-Bar Slot Vol 1.23x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.23x (15d median=5210) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4273.10, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=51.10/8.23 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=8.23 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4284.40 (0.26%), target=4250.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.23x (15d_median=5210) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.23x (15d median=5210) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4273.10, vwap=4271.89 (aligned_diff=-0.028%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [35/145] 10:00-AXISBANK-#12 (AXISBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:00_AXISBANK_SHORT_#12  |  Micro S3 File: scans/2026-11-09/10-00_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1302.40 | SL - | Target - | 1-Bar Slot Vol 1.18x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.50 exceeds 0.50*ATR (1.72) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.18x (15d median=40695) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1302.40, trigger=1313.51 (PDL=1313.90), day_high=1324.00, chase=11.50/1.72 | close<=1313.51 (PDL-0.03%), day_high>=1313.51, chase<=1.72 | Extended chase: PDL-close 11.50 exceeds 0.50*ATR (1.72) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1305.00 (0.20%), target=1297.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=0/3, qty=38, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.18x (15d_median=40695) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.18x (15d median=40695) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1302.40, vwap=1310.18 (aligned_diff=+0.594%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [36/145] 10:45-AUBANK-#1 (AUBANK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:45_AUBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.919.25 | SL - | Target - | 1-Bar Slot Vol 5.21x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=919.25, trigger=922.47 (PDL=922.75), day_high=930.50, chase=3.50/1.34 | close<=922.47 (PDL-0.03%), day_high>=922.47, chase<=1.34 | Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=921.09 (0.20%), target=915.57, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.21x (15d_median=20132) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=919.25, vwap=919.03 (aligned_diff=-0.024%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 87.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [37/145] 10:45-LTTS-#2 (LTTS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:45_LTTS_SHORT_#2  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4209.60 | SL - | Target - | 1-Bar Slot Vol 0.55x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=3075) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 35.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4209.60, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=32.20/8.28 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=8.28 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4218.02 (0.20%), target=4192.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.55x (15d_median=3075) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=3075) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4209.60, vwap=4208.28 (aligned_diff=-0.031%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 35.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 35.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [38/145] 10:45-RBLBANK-#3 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:45_RBLBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.374.65 | SL - | Target - | 1-Bar Slot Vol 2.55x | Day RVOL 1.07x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=374.65, trigger=375.29 (PDL=375.40), day_high=381.25, chase=0.75/0.56 | close<=375.29 (PDL-0.03%), day_high>=375.29, chase<=0.56 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=376.15 (0.40%), target=371.65, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=133, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.55x (15d_median=18756) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.07x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=374.65, vwap=378.52 (aligned_diff=+1.022%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [39/145] 10:45-KOTAKBANK-#4 (KOTAKBANK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:45_KOTAKBANK_SHORT_#4  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.475.15 | SL - | Target - | 1-Bar Slot Vol 2.38x | Day RVOL 0.86x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.67)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=475.15, trigger=476.86 (PDL=477.00), day_high=483.10, chase=1.85/0.67 | close<=476.86 (PDL-0.03%), day_high>=476.86, chase<=0.67 | Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=476.95 (0.38%), target=471.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=105, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.38x (15d_median=161432) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.86x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=475.15, vwap=478.75 (aligned_diff=+0.752%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [40/145] 10:45-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:45_FEDERALBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.335.20 | SL - | Target - | 1-Bar Slot Vol 0.97x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.97x (15d median=63273) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=335.20, trigger=335.95 (PDL=336.05), day_high=338.85, chase=0.85/0.48 | close<=335.95 (PDL-0.03%), day_high>=335.95, chase<=0.48 | Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=336.40 (0.36%), target=332.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=149, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.97x (15d_median=63273) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.97x (15d median=63273) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=335.20, vwap=335.42 (aligned_diff=+0.066%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [41/145] 10:45-VEDL-#6 (VEDL | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:45_VEDL_SHORT_#6  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.15 | SL - | Target - | 1-Bar Slot Vol 1.38x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.39)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.15, trigger=260.72 (PDL=260.80), day_high=263.97, chase=0.65/0.39 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.39 | Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.39) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.68 (0.20%), target=259.09, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=192, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.65x (15d_median=80300) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.15, vwap=261.14 (aligned_diff=+0.379%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [42/145] 10:45-TMPV-#7 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:45_TMPV_SHORT_#7  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.10 | SL - | Target - | 1-Bar Slot Vol 1.12x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.41) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.12x (15d median=70230) with Day RVOL 0.75x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.10, trigger=293.66 (PDL=293.75), day_high=295.05, chase=1.65/0.41 | close<=293.66 (PDL-0.03%), day_high>=293.66, chase<=0.41 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.41) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.15 (0.36%), target=290.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=171, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.12x (15d_median=70230) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.12x (15d median=70230) with Day RVOL 0.75x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.10, vwap=292.83 (aligned_diff=+0.249%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [43/145] 10:45-BANDHANBNK-#8 (BANDHANBNK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:45_BANDHANBNK_SHORT_#8  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.163.84 | SL - | Target - | 1-Bar Slot Vol 2.65x | Day RVOL 1.11x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.31 exceeds 0.50*ATR (0.31)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=163.84, trigger=165.10 (PDL=165.15), day_high=167.30, chase=1.31/0.31 | close<=165.10 (PDL-0.03%), day_high>=165.10, chase<=0.31 | Extended chase: PDL-close 1.31 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.53 (0.42%), target=162.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=305, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.65x (15d_median=59284) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=163.84, vwap=165.31 (aligned_diff=+0.889%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [44/145] 10:45-WIPRO-#9 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_10:45_WIPRO_SHORT_#9  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.54 | SL - | Target - | 1-Bar Slot Vol 1.32x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.82 exceeds 0.50*ATR (0.23) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.32x (15d median=153840) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=196.54 vs VWAP=196.34 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.54, trigger=197.30 (PDL=197.36), day_high=197.61, chase=0.82/0.23 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.23 | Extended chase: PDL-close 0.82 exceeds 0.50*ATR (0.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.93 (0.20%), target=195.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=254, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.32x (15d_median=153840) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.32x (15d median=153840) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=196.54, vwap=196.34 (aligned_diff=-0.102%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=196.54 vs VWAP=196.34 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [45/145] 10:45-NATIONALUM-#10 (NATIONALUM | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:45_NATIONALUM_SHORT_#10  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.321.85 | SL - | Target - | 1-Bar Slot Vol 1.07x | Day RVOL 0.68x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.15 exceeds 0.50*ATR (0.46) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=46523) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=321.85, trigger=324.90 (PDL=325.00), day_high=328.00, chase=3.15/0.46 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.46 | Extended chase: PDL-close 3.15 exceeds 0.50*ATR (0.46) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=322.95 (0.34%), target=319.65, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=155, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.07x (15d_median=46523) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=46523) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.68x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=321.85, vwap=324.35 (aligned_diff=+0.771%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [46/145] 10:45-BHARATFORG-#11 (BHARATFORG | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:45_BHARATFORG_SHORT_#11  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1721.20 | SL - | Target - | 1-Bar Slot Vol 0.94x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.80 exceeds 0.50*ATR (2.84) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=9266) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1721.20, trigger=1734.48 (PDL=1735.00), day_high=1736.00, chase=13.80/2.84 | close<=1734.48 (PDL-0.03%), day_high>=1734.48, chase<=2.84 | Extended chase: PDL-close 13.80 exceeds 0.50*ATR (2.84) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1731.80 (0.62%), target=1700.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=29, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.94x (15d_median=9266) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=9266) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1721.20, vwap=1724.41 (aligned_diff=+0.186%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [47/145] 10:45-TECHM-#12 (TECHM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:45_TECHM_SHORT_#12  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1812.40 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.60 exceeds 0.50*ATR (2.57) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=19840) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1812.40, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=13.60/2.57 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.57 | Extended chase: PDL-close 13.60 exceeds 0.50*ATR (2.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1816.02 (0.20%), target=1805.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.61x (15d_median=19840) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=19840) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1812.40, vwap=1815.90 (aligned_diff=+0.193%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [48/145] 10:45-TCS-#13 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:45_TCS_SHORT_#13  |  Micro S3 File: scans/2026-11-09/10-45_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2470.00 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.37x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.00 exceeds 0.50*ATR (3.18) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=40790) with Day RVOL 0.37x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.37x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.56 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2470.00, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=23.00/3.18 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=3.18 | Extended chase: PDL-close 23.00 exceeds 0.50*ATR (3.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2474.94 (0.20%), target=2460.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:45, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=40790) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=40790) with Day RVOL 0.37x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.37x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.37x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2470.00, vwap=2470.09 (aligned_diff=+0.004%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [49/145] 10:50-AUBANK-#1 (AUBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:50_AUBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.922.10 | SL - | Target - | 1-Bar Slot Vol 1.22x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 3/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 3 more bar(s) (unlock_bar=21) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=922.10 vs VWAP=919.10 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=922.10, trigger=922.47 (PDL=922.75), day_high=930.50, chase=0.65/1.36 | close<=922.47 (PDL-0.03%), day_high>=922.47, chase<=1.36 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=923.94 (0.20%), target=918.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.20x (15d_median=20243) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=922.10, vwap=919.10 (aligned_diff=-0.326%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=922.10 vs VWAP=919.10 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [50/145] 10:50-KOTAKBANK-#2 (KOTAKBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:50_KOTAKBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.475.85 | SL - | Target - | 1-Bar Slot Vol 0.6x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.66) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=475.85, trigger=476.86 (PDL=477.00), day_high=483.10, chase=1.15/0.66 | close<=476.86 (PDL-0.03%), day_high>=476.86, chase<=0.66 | Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.66) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=476.80 (0.20%), target=473.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=105, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.43x (15d_median=170938) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=475.85, vwap=478.69 (aligned_diff=+0.593%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [51/145] 10:50-LTTS-#3 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:50_LTTS_SHORT_#3  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4203.30 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=1204) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4203.30, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=38.50/8.10 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=8.10 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4211.71 (0.20%), target=4186.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.82x (15d_median=1204) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=1204) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4203.30, vwap=4208.23 (aligned_diff=+0.117%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [52/145] 10:50-TMPV-#4 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_10:50_TMPV_SHORT_#4  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.95 | SL - | Target - | 1-Bar Slot Vol 1.13x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.80 exceeds 0.50*ATR (0.41) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.95, trigger=293.66 (PDL=293.75), day_high=295.05, chase=0.80/0.41 | close<=293.66 (PDL-0.03%), day_high>=293.66, chase<=0.41 | Extended chase: PDL-close 0.80 exceeds 0.50*ATR (0.41) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.54 (0.20%), target=291.77, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=170, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.37x (15d_median=49170) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.95, vwap=292.83 (aligned_diff=-0.041%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 77.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [53/145] 10:50-BANDHANBNK-#5 (BANDHANBNK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_10:50_BANDHANBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.22 | SL - | Target - | 1-Bar Slot Vol 1.02x | Day RVOL 1.1x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.93 exceeds 0.50*ATR (0.31) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 3 more bar(s) (unlock_bar=21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.22, trigger=165.10 (PDL=165.15), day_high=167.30, chase=0.93/0.31 | close<=165.10 (PDL-0.03%), day_high>=165.10, chase<=0.31 | Extended chase: PDL-close 0.93 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.55 (0.20%), target=163.56, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=304, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.91x (15d_median=56226) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.10x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.22, vwap=165.30 (aligned_diff=+0.653%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [54/145] 10:50-NATIONALUM-#6 (NATIONALUM | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:50_NATIONALUM_SHORT_#6  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.322.85 | SL - | Target - | 1-Bar Slot Vol 0.58x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.15 exceeds 0.50*ATR (0.46) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=55758) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=322.85, trigger=324.90 (PDL=325.00), day_high=328.00, chase=2.15/0.46 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.46 | Extended chase: PDL-close 2.15 exceeds 0.50*ATR (0.46) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.50 (0.20%), target=321.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.74x (15d_median=55758) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=55758) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=322.85, vwap=324.30 (aligned_diff=+0.447%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [55/145] 10:50-VEDL-#7 (VEDL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:50_VEDL_SHORT_#7  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.35 | SL - | Target - | 1-Bar Slot Vol 1.0x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.37) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: VEDL suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=86746) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.35, trigger=260.72 (PDL=260.80), day_high=263.97, chase=0.45/0.37 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.37 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.87 (0.20%), target=259.31, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: VEDL suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.14x (15d_median=86746) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=86746) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.35, vwap=261.12 (aligned_diff=+0.295%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [56/145] 10:50-BHARATFORG-#8 (BHARATFORG | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_10:50_BHARATFORG_SHORT_#8  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1722.50 | SL - | Target - | 1-Bar Slot Vol 0.39x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.50 exceeds 0.50*ATR (2.70) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=8342) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1722.50, trigger=1734.48 (PDL=1735.00), day_high=1736.00, chase=12.50/2.70 | close<=1734.48 (PDL-0.03%), day_high>=1734.48, chase<=2.70 | Extended chase: PDL-close 12.50 exceeds 0.50*ATR (2.70) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1725.94 (0.20%), target=1715.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=29, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.72x (15d_median=8342) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=8342) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1722.50, vwap=1724.36 (aligned_diff=+0.108%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [57/145] 10:50-TECHM-#9 (TECHM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:50_TECHM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1814.70 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.30 exceeds 0.50*ATR (2.51) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=24004) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1814.70, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=11.30/2.51 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.51 | Extended chase: PDL-close 11.30 exceeds 0.50*ATR (2.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1818.33 (0.20%), target=1807.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.46x (15d_median=24004) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=24004) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1814.70, vwap=1815.87 (aligned_diff=+0.064%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [58/145] 10:50-TCS-#10 (TCS | IT | SHORT) — **REJECTED** (3/10 Pass, 7 Fail)

- Full ID: 2026-11-09_10:50_TCS_SHORT_#10  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2471.90 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.37x
- **Kya & Kyun Samjha (FAILED 7/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 21.10 exceeds 0.50*ATR (3.06) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=35217) with Day RVOL 0.37x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.37x < 0.65x (scored 0/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=2471.90 vs VWAP=2470.10 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2471.90, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=21.10/3.06 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=3.06 | Extended chase: PDL-close 21.10 exceeds 0.50*ATR (3.06) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2476.84 (0.20%), target=2462.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.41x (15d_median=35217) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=35217) with Day RVOL 0.37x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.37x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.37x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=2471.90, vwap=2470.10 (aligned_diff=-0.073%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=2471.90 vs VWAP=2470.10 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 20.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [59/145] 10:50-WIPRO-#11 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_10:50_WIPRO_SHORT_#11  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.42 | SL - | Target - | 1-Bar Slot Vol 0.93x | Day RVOL 0.43x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.94 exceeds 0.50*ATR (0.23) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=175236) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.42, trigger=197.30 (PDL=197.36), day_high=197.61, chase=0.94/0.23 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.23 | Extended chase: PDL-close 0.94 exceeds 0.50*ATR (0.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.81 (0.20%), target=195.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:50, cap=50000, open_pos=0/3, qty=254, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.04x (15d_median=175236) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=175236) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.43x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.42, vwap=196.34 (aligned_diff=-0.041%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [60/145] 10:50-JINDALSTEL-#12 (JINDALSTEL | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:50_JINDALSTEL_SHORT_#12  |  Micro S3 File: scans/2026-11-09/10-50_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1144.70 | SL - | Target - | 1-Bar Slot Vol 6.01x | Day RVOL 0.78x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.10 exceeds 0.50*ATR (1.86)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1144.70, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=7.10/1.86 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.86 | Extended chase: PDL-close 7.10 exceeds 0.50*ATR (1.86) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1146.99 (0.20%), target=1140.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:50, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.01x (15d_median=2498) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.78x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1144.70, vwap=1149.52 (aligned_diff=+0.419%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [61/145] 10:55-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:55_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.293.25 | SL - | Target - | 1-Bar Slot Vol 1.58x | Day RVOL 0.77x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.40) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=21) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=293.25 vs VWAP=292.85 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=293.25, trigger=293.66 (PDL=293.75), day_high=295.05, chase=0.50/0.40 | close<=293.66 (PDL-0.03%), day_high>=293.66, chase<=0.40 | Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.40) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.84 (0.20%), target=292.07, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=170, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.58x (15d_median=71729) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.77x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=293.25, vwap=292.85 (aligned_diff=-0.137%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=293.25 vs VWAP=292.85 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.31% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [62/145] 10:55-LTTS-#2 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:55_LTTS_SHORT_#2  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4201.90 | SL - | Target - | 1-Bar Slot Vol 0.36x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 2 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=3436) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4201.90, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=39.90/7.93 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=7.93 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4210.30 (0.20%), target=4185.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=3436) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=3436) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4201.90, vwap=4207.85 (aligned_diff=+0.141%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [63/145] 10:55-NATIONALUM-#3 (NATIONALUM | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:55_NATIONALUM_SHORT_#3  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.40 | SL - | Target - | 1-Bar Slot Vol 1.02x | Day RVOL 0.68x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.46) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 2 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.02x (15d median=37168) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.40, trigger=324.90 (PDL=325.00), day_high=328.00, chase=1.60/0.46 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.46 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.46) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=324.05 (0.20%), target=322.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.02x (15d_median=37168) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.02x (15d median=37168) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.68x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.40, vwap=324.27 (aligned_diff=+0.268%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [64/145] 10:55-VEDL-#4 (VEDL | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:55_VEDL_SHORT_#4  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.30 | SL - | Target - | 1-Bar Slot Vol 2.66x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.36) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: VEDL suppressed for 2 more bar(s) (unlock_bar=21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.30, trigger=260.72 (PDL=260.80), day_high=263.97, chase=0.50/0.36 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.36 | Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.82 (0.20%), target=259.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: VEDL suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.66x (15d_median=87110) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.30, vwap=261.06 (aligned_diff=+0.291%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [65/145] 10:55-HINDALCO-#5 (HINDALCO | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_10:55_HINDALCO_SHORT_#5  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.949.05 | SL - | Target - | 1-Bar Slot Vol 6.82x | Day RVOL 2.14x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 949.40 < 952.21 | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=949.05 vs VWAP=938.54 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=949.05, trigger=952.21 (PDL=952.50), day_high=949.40, chase=3.45/2.25 | close<=952.21 (PDL-0.03%), day_high>=952.21, chase<=2.25 | Untested gap-down: day_high_so_far 949.40 < 952.21 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=951.30 (0.24%), target=944.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=52, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.82x (15d_median=35279) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.14x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=949.05, vwap=938.54 (aligned_diff=-1.120%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=949.05 vs VWAP=938.54 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [66/145] 10:55-BHARATFORG-#6 (BHARATFORG | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:55_BHARATFORG_SHORT_#6  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1719.80 | SL - | Target - | 1-Bar Slot Vol 1.15x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 15.20 exceeds 0.50*ATR (2.69) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 2 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.15x (15d median=10334) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1719.80, trigger=1734.48 (PDL=1735.00), day_high=1736.00, chase=15.20/2.69 | close<=1734.48 (PDL-0.03%), day_high>=1734.48, chase<=2.69 | Extended chase: PDL-close 15.20 exceeds 0.50*ATR (2.69) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1723.24 (0.20%), target=1712.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=29, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.15x (15d_median=10334) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.15x (15d median=10334) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1719.80, vwap=1724.05 (aligned_diff=+0.247%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.31% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [67/145] 10:55-JINDALSTEL-#7 (JINDALSTEL | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_10:55_JINDALSTEL_SHORT_#7  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1145.40 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.77x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.40 exceeds 0.50*ATR (1.83) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=22)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1145.40, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=6.40/1.83 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.83 | Extended chase: PDL-close 6.40 exceeds 0.50*ATR (1.83) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1147.69 (0.20%), target=1140.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=22) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.01x (15d_median=4486) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.77x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1145.40, vwap=1149.47 (aligned_diff=+0.354%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [68/145] 10:55-TCS-#8 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:55_TCS_SHORT_#8  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2469.60 | SL - | Target - | 1-Bar Slot Vol 0.34x | Day RVOL 0.37x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.40 exceeds 0.50*ATR (2.98) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=37195) with Day RVOL 0.37x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.37x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2469.60, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=23.40/2.98 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=2.98 | Extended chase: PDL-close 23.40 exceeds 0.50*ATR (2.98) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2474.54 (0.20%), target=2459.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.34x (15d_median=37195) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=37195) with Day RVOL 0.37x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.37x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.37x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2469.60, vwap=2470.10 (aligned_diff=+0.020%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [69/145] 10:55-TECHM-#9 (TECHM | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_10:55_TECHM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1808.60 | SL - | Target - | 1-Bar Slot Vol 1.87x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 17.40 exceeds 0.50*ATR (2.58) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=21) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1808.60, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=17.40/2.58 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.58 | Extended chase: PDL-close 17.40 exceeds 0.50*ATR (2.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1814.60 (0.33%), target=1796.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.87x (15d_median=21530) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1808.60, vwap=1815.49 (aligned_diff=+0.380%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [70/145] 10:55-WIPRO-#10 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_10:55_WIPRO_SHORT_#10  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.17 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.19 exceeds 0.50*ATR (0.23) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=139264) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.17, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.19/0.23 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.23 | Extended chase: PDL-close 1.19 exceeds 0.50*ATR (0.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.56 (0.20%), target=195.39, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:55, cap=50000, open_pos=0/3, qty=254, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=139264) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=139264) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.17, vwap=196.34 (aligned_diff=+0.087%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [71/145] 10:55-LTM-#11 (LTM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:55_LTM_SHORT_#11  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4275.20 | SL - | Target - | 1-Bar Slot Vol 0.87x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=3232) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4275.20 vs VWAP=4272.55 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 25.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4275.20, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=49.00/6.79 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=6.79 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4283.75 (0.20%), target=4258.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.87x (15d_median=3232) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=3232) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4275.20, vwap=4272.55 (aligned_diff=-0.062%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4275.20 vs VWAP=4272.55 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 25.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 25.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [72/145] 10:55-COFORGE-#12 (COFORGE | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_10:55_COFORGE_SHORT_#12  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2036.80 | SL - | Target - | 1-Bar Slot Vol 0.43x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 2059.50 < 2067.38 | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=27988) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2036.80, trigger=2067.38 (PDL=2068.00), day_high=2059.50, chase=31.20/2.88 | close<=2067.38 (PDL-0.03%), day_high>=2067.38, chase<=2.88 | Untested gap-down: day_high_so_far 2059.50 < 2067.38 |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2040.87 (0.20%), target=2028.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=24, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=27988) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=27988) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2036.80, vwap=2040.64 (aligned_diff=+0.188%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [73/145] 10:55-SAIL-#13 (SAIL | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_10:55_SAIL_SHORT_#13  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.168.84 | SL - | Target - | 1-Bar Slot Vol 1.42x | Day RVOL 0.97x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.16 exceeds 0.50*ATR (0.30)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=168.84, trigger=170.95 (PDL=171.00), day_high=172.64, chase=2.16/0.30 | close<=170.95 (PDL-0.03%), day_high>=170.95, chase<=0.30 | Extended chase: PDL-close 2.16 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=169.18 (0.20%), target=168.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=296, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.42x (15d_median=139200) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.97x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=168.84, vwap=170.26 (aligned_diff=+0.834%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [74/145] 10:55-M&M-#14 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_10:55_M&M_SHORT_#14  |  Micro S3 File: scans/2026-11-09/10-55_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3249.90 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.64x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 17.90 exceeds 0.50*ATR (4.82) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=24733) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.12 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3249.90, trigger=3266.82 (PDL=3267.80), day_high=3302.20, chase=17.90/4.82 | close<=3266.82 (PDL-0.03%), day_high>=3266.82, chase<=4.82 | Extended chase: PDL-close 17.90 exceeds 0.50*ATR (4.82) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3256.40 (0.20%), target=3236.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:55, cap=50000, open_pos=0/3, qty=15, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.82x (15d_median=24733) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=24733) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.64x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3249.90, vwap=3262.70 (aligned_diff=+0.392%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.31% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [75/145] 11:00-AUBANK-#1 (AUBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:00_AUBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.921.80 | SL - | Target - | 1-Bar Slot Vol 0.29x | Day RVOL 0.71x
- **Kya & Kyun Samjha (FAILED 5/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.30x (15d median=17353) with Day RVOL 0.71x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=921.80 vs VWAP=919.14 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=921.80, trigger=922.47 (PDL=922.75), day_high=930.50, chase=0.95/1.27 | close<=922.47 (PDL-0.03%), day_high>=922.47, chase<=1.27 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=923.64 (0.20%), target=918.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=54, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.30x (15d_median=17353) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.30x (15d median=17353) with Day RVOL 0.71x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.71x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=921.80, vwap=919.14 (aligned_diff=-0.289%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=921.80 vs VWAP=919.14 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.26% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 32.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 32.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [76/145] 11:00-KOTAKBANK-#2 (KOTAKBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:00_KOTAKBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.476.00 | SL - | Target - | 1-Bar Slot Vol 0.55x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.62) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.56x (15d median=172054) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=476.00, trigger=476.86 (PDL=477.00), day_high=483.10, chase=1.00/0.62 | close<=476.86 (PDL-0.03%), day_high>=476.86, chase<=0.62 | Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.62) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=476.95 (0.20%), target=474.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=105, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.56x (15d_median=172054) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.56x (15d median=172054) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=476.00, vwap=478.60 (aligned_diff=+0.543%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.26% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [77/145] 11:00-LTTS-#3 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:00_LTTS_SHORT_#3  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4191.80 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=2365) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4191.80, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=50.00/7.83 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=7.83 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4204.90 (0.31%), target=4165.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=2365) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=2365) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4191.80, vwap=4207.66 (aligned_diff=+0.377%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [78/145] 11:00-BANDHANBNK-#4 (BANDHANBNK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:00_BANDHANBNK_SHORT_#4  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.31 | SL - | Target - | 1-Bar Slot Vol 1.67x | Day RVOL 1.09x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.84 exceeds 0.50*ATR (0.30) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 1 more bar(s) (unlock_bar=21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.31, trigger=165.10 (PDL=165.15), day_high=167.30, chase=0.84/0.30 | close<=165.10 (PDL-0.03%), day_high>=165.10, chase<=0.30 | Extended chase: PDL-close 0.84 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.69 (0.23%), target=163.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=304, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.67x (15d_median=74833) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.09x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.31, vwap=165.25 (aligned_diff=+0.569%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.26% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [79/145] 11:00-NATIONALUM-#5 (NATIONALUM | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:00_NATIONALUM_SHORT_#5  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.20 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.80 exceeds 0.50*ATR (0.45) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=37394) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.20, trigger=324.90 (PDL=325.00), day_high=328.00, chase=1.80/0.45 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.45 | Extended chase: PDL-close 1.80 exceeds 0.50*ATR (0.45) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.85 (0.20%), target=321.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=37394) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=37394) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.20, vwap=324.25 (aligned_diff=+0.324%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [80/145] 11:00-VEDL-#6 (VEDL | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:00_VEDL_SHORT_#6  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.22 | SL - | Target - | 1-Bar Slot Vol 1.32x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.58 exceeds 0.50*ATR (0.35) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: VEDL suppressed for 1 more bar(s) (unlock_bar=21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.22, trigger=260.72 (PDL=260.80), day_high=263.97, chase=0.58/0.35 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.35 | Extended chase: PDL-close 0.58 exceeds 0.50*ATR (0.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.74 (0.20%), target=259.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: VEDL suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.26x (15d_median=72559) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.22, vwap=261.04 (aligned_diff=+0.314%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [81/145] 11:00-JINDALSTEL-#7 (JINDALSTEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:00_JINDALSTEL_SHORT_#7  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1146.10 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.76x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.70 exceeds 0.50*ATR (1.75) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 2 more bar(s) (unlock_bar=22) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=4624) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1146.10, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=5.70/1.75 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.75 | Extended chase: PDL-close 5.70 exceeds 0.50*ATR (1.75) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1148.39 (0.20%), target=1141.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 2 more bar(s) (unlock_bar=22) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.45x (15d_median=4624) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=4624) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.76x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1146.10, vwap=1149.46 (aligned_diff=+0.292%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [82/145] 11:00-INDUSINDBK-#8 (INDUSINDBK | Pvt Bank | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_11:00_INDUSINDBK_SHORT_#8  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.891.30 | SL - | Target - | 1-Bar Slot Vol 0.81x | Day RVOL 1.07x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.35 exceeds 0.50*ATR (1.52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=891.30, trigger=899.38 (PDL=899.65), day_high=904.85, chase=8.35/1.52 | close<=899.38 (PDL-0.03%), day_high>=899.38, chase<=1.52 | Extended chase: PDL-close 8.35 exceeds 0.50*ATR (1.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=893.45 (0.24%), target=887.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:00, cap=50000, open_pos=0/3, qty=56, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.32x (15d_median=16798) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.07x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=891.30, vwap=896.57 (aligned_diff=+0.588%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.26% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [83/145] 11:00-WIPRO-#9 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:00_WIPRO_SHORT_#9  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.22 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.14 exceeds 0.50*ATR (0.22) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=117678) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.22, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.14/0.22 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.22 | Extended chase: PDL-close 1.14 exceeds 0.50*ATR (0.22) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.61 (0.20%), target=195.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=254, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.28x (15d_median=117678) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=117678) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.22, vwap=196.34 (aligned_diff=+0.061%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [84/145] 11:00-TCS-#10 (TCS | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:00_TCS_SHORT_#10  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2467.50 | SL - | Target - | 1-Bar Slot Vol 1.22x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 25.50 exceeds 0.50*ATR (3.02) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.22x (15d median=35362) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2467.50, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=25.50/3.02 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=3.02 | Extended chase: PDL-close 25.50 exceeds 0.50*ATR (3.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2472.43 (0.20%), target=2457.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.22x (15d_median=35362) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.22x (15d median=35362) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2467.50, vwap=2469.97 (aligned_diff=+0.100%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [85/145] 11:00-TECHM-#11 (TECHM | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:00_TECHM_SHORT_#11  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1806.90 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 19.10 exceeds 0.50*ATR (2.54) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=21) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.18x (15d median=23351) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1806.90, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=19.10/2.54 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.54 | Extended chase: PDL-close 19.10 exceeds 0.50*ATR (2.54) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1810.51 (0.20%), target=1799.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=21) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.18x (15d_median=23351) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.18x (15d median=23351) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1806.90, vwap=1815.30 (aligned_diff=+0.463%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [86/145] 11:00-HINDALCO-#12 (HINDALCO | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:00_HINDALCO_SHORT_#12  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.946.25 | SL - | Target - | 1-Bar Slot Vol 2.13x | Day RVOL 2.11x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 950.65 < 952.21 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=23) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=946.25 vs VWAP=938.81 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=946.25, trigger=952.21 (PDL=952.50), day_high=950.65, chase=6.25/2.25 | close<=952.21 (PDL-0.03%), day_high>=952.21, chase<=2.25 | Untested gap-down: day_high_so_far 950.65 < 952.21 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=950.65 (0.46%), target=937.45, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=52, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.47x (15d_median=50014) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=946.25, vwap=938.81 (aligned_diff=-0.792%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=946.25 vs VWAP=938.81 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [87/145] 11:00-LTM-#13 (LTM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:00_LTM_SHORT_#13  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4271.60 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTM suppressed for 3 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.77x (15d median=3542) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4271.60, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=52.60/6.68 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=6.68 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4280.70 (0.21%), target=4253.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTM suppressed for 3 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.77x (15d_median=3542) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.77x (15d median=3542) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4271.60, vwap=4272.59 (aligned_diff=+0.023%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [88/145] 11:00-COFORGE-#14 (COFORGE | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:00_COFORGE_SHORT_#14  |  Micro S3 File: scans/2026-11-09/11-00_Scan_71Stocks_14Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2035.90 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 2059.50 < 2067.38 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: COFORGE suppressed for 3 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=31682) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.52 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2035.90, trigger=2067.38 (PDL=2068.00), day_high=2059.50, chase=32.10/2.83 | close<=2067.38 (PDL-0.03%), day_high>=2067.38, chase<=2.83 | Untested gap-down: day_high_so_far 2059.50 < 2067.38 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2039.97 (0.20%), target=2027.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:00, cap=50000, open_pos=0/3, qty=24, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: COFORGE suppressed for 3 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.32x (15d_median=31682) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=31682) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2035.90, vwap=2040.57 (aligned_diff=+0.229%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [89/145] 11:05-LTTS-#1 (LTTS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:05_LTTS_SHORT_#1  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4187.70 | SL - | Target - | 1-Bar Slot Vol 0.45x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=2120) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4187.70, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=54.10/7.71 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=7.71 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4196.08 (0.20%), target=4170.94, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.45x (15d_median=2120) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=2120) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4187.70, vwap=4207.08 (aligned_diff=+0.461%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [90/145] 11:05-NATIONALUM-#2 (NATIONALUM | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:05_NATIONALUM_SHORT_#2  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.322.55 | SL - | Target - | 1-Bar Slot Vol 0.96x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.45 exceeds 0.50*ATR (0.44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=41414) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=322.55, trigger=324.90 (PDL=325.00), day_high=328.00, chase=2.45/0.44 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.44 | Extended chase: PDL-close 2.45 exceeds 0.50*ATR (0.44) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.20 (0.20%), target=321.25, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=155, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.96x (15d_median=41414) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=41414) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=322.55, vwap=324.21 (aligned_diff=+0.512%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [91/145] 11:05-VEDL-#3 (VEDL | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-09_11:05_VEDL_SHORT_#3  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.61 | SL - | Target - | 1-Bar Slot Vol 4.06x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.19 exceeds 0.50*ATR (0.36)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.61, trigger=260.72 (PDL=260.80), day_high=263.97, chase=1.19/0.36 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.36 | Extended chase: PDL-close 1.19 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.30 (0.27%), target=258.23, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=192, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.06x (15d_median=105088) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.61, vwap=260.90 (aligned_diff=+0.494%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [92/145] 11:05-JINDALSTEL-#4 (JINDALSTEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:05_JINDALSTEL_SHORT_#4  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1145.60 | SL - | Target - | 1-Bar Slot Vol 0.29x | Day RVOL 0.74x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.20 exceeds 0.50*ATR (1.67) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 1 more bar(s) (unlock_bar=22) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=4926) with Day RVOL 0.74x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1145.60, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=6.20/1.67 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.67 | Extended chase: PDL-close 6.20 exceeds 0.50*ATR (1.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1147.89 (0.20%), target=1141.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 1 more bar(s) (unlock_bar=22) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.29x (15d_median=4926) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=4926) with Day RVOL 0.74x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.74x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1145.60, vwap=1149.44 (aligned_diff=+0.334%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [93/145] 11:05-HINDALCO-#5 (HINDALCO | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:05_HINDALCO_SHORT_#5  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.947.20 | SL - | Target - | 1-Bar Slot Vol 1.48x | Day RVOL 2.08x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 950.65 < 952.21 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 2 more bar(s) (unlock_bar=23) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=947.20 vs VWAP=938.97 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=947.20, trigger=952.21 (PDL=952.50), day_high=950.65, chase=5.30/2.15 | close<=952.21 (PDL-0.03%), day_high>=952.21, chase<=2.15 | Untested gap-down: day_high_so_far 950.65 < 952.21 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=949.35 (0.23%), target=942.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=52, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 2 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.83x (15d_median=48972) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.08x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=947.20, vwap=938.97 (aligned_diff=-0.876%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=947.20 vs VWAP=938.97 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [94/145] 11:05-WIPRO-#6 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:05_WIPRO_SHORT_#6  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.14 | SL - | Target - | 1-Bar Slot Vol 0.18x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.22 exceeds 0.50*ATR (0.21) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.19x (15d median=161424) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.14, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.22/0.21 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.21 | Extended chase: PDL-close 1.22 exceeds 0.50*ATR (0.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.53 (0.20%), target=195.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=254, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.19x (15d_median=161424) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.19x (15d median=161424) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.14, vwap=196.34 (aligned_diff=+0.102%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [95/145] 11:05-TCS-#7 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:05_TCS_SHORT_#7  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2466.00 | SL - | Target - | 1-Bar Slot Vol 0.52x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 27.00 exceeds 0.50*ATR (2.94) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.95x (15d median=31078) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2466.00, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=27.00/2.94 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=2.94 | Extended chase: PDL-close 27.00 exceeds 0.50*ATR (2.94) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2470.93 (0.20%), target=2456.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.95x (15d_median=31078) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.95x (15d median=31078) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2466.00, vwap=2469.88 (aligned_diff=+0.157%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [96/145] 11:05-TECHM-#8 (TECHM | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:05_TECHM_SHORT_#8  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1804.60 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.57x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 21.40 exceeds 0.50*ATR (2.47) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=23084) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1804.60, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=21.40/2.47 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.47 | Extended chase: PDL-close 21.40 exceeds 0.50*ATR (2.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1808.21 (0.20%), target=1797.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.61x (15d_median=23084) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=23084) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.57x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1804.60, vwap=1815.08 (aligned_diff=+0.577%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [97/145] 11:05-LTM-#9 (LTM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:05_LTM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4270.50 | SL - | Target - | 1-Bar Slot Vol 1.03x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTM suppressed for 2 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.03x (15d median=2726) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4270.50, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=53.70/6.49 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=6.49 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4279.04 (0.20%), target=4253.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTM suppressed for 2 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.03x (15d_median=2726) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.03x (15d median=2726) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4270.50, vwap=4272.59 (aligned_diff=+0.049%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [98/145] 11:05-JSWSTEEL-#10 (JSWSTEEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:05_JSWSTEEL_SHORT_#10  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1341.80 | SL - | Target - | 1-Bar Slot Vol 0.33x | Day RVOL 1.69x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.30 exceeds 0.50*ATR (1.87) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.64x (15d median=14442) with Day RVOL 1.69x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1341.80, trigger=1350.69 (PDL=1351.10), day_high=1359.20, chase=9.30/1.87 | close<=1350.69 (PDL-0.03%), day_high>=1350.69, chase<=1.87 | Extended chase: PDL-close 9.30 exceeds 0.50*ATR (1.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1344.48 (0.20%), target=1336.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=37, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.64x (15d_median=14442) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.64x (15d median=14442) with Day RVOL 1.69x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.69x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1341.80, vwap=1343.81 (aligned_diff=+0.150%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [99/145] 11:05-SAIL-#11 (SAIL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:05_SAIL_SHORT_#11  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.168.65 | SL - | Target - | 1-Bar Slot Vol 1.05x | Day RVOL 0.96x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.35 exceeds 0.50*ATR (0.28) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SAIL suppressed for 2 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.05x (15d median=116468) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=168.65, trigger=170.95 (PDL=171.00), day_high=172.64, chase=2.35/0.28 | close<=170.95 (PDL-0.03%), day_high>=170.95, chase<=0.28 | Extended chase: PDL-close 2.35 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=168.99 (0.20%), target=167.97, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:05, cap=50000, open_pos=0/3, qty=296, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SAIL suppressed for 2 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.05x (15d_median=116468) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.05x (15d median=116468) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.96x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=168.65, vwap=170.19 (aligned_diff=+0.905%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [100/145] 11:05-ADANIENT-#12 (ADANIENT | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:05_ADANIENT_SHORT_#12  |  Micro S3 File: scans/2026-11-09/11-05_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2707.60 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.62x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.40 exceeds 0.50*ATR (3.59) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=10446) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.36 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2707.60, trigger=2730.18 (PDL=2731.00), day_high=2749.50, chase=23.40/3.59 | close<=2730.18 (PDL-0.03%), day_high>=2730.18, chase<=3.59 | Extended chase: PDL-close 23.40 exceeds 0.50*ATR (3.59) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2713.02 (0.20%), target=2696.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:05, cap=50000, open_pos=0/3, qty=18, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.26x (15d_median=10446) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=10446) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.62x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2707.60, vwap=2721.90 (aligned_diff=+0.525%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [101/145] 11:10-LTTS-#1 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:10_LTTS_SHORT_#1  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4188.00 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=2309) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4188.00, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=53.80/7.50 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=7.50 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4196.38 (0.20%), target=4171.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.32x (15d_median=2309) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=2309) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4188.00, vwap=4206.77 (aligned_diff=+0.446%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [102/145] 11:10-NATIONALUM-#2 (NATIONALUM | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:10_NATIONALUM_SHORT_#2  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.322.65 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.35 exceeds 0.50*ATR (0.42) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=42290) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=322.65, trigger=324.90 (PDL=325.00), day_high=328.00, chase=2.35/0.42 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.42 | Extended chase: PDL-close 2.35 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.30 (0.20%), target=321.35, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.72x (15d_median=42290) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=42290) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=322.65, vwap=324.18 (aligned_diff=+0.472%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [103/145] 11:10-VEDL-#3 (VEDL | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:10_VEDL_SHORT_#3  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.55 | SL - | Target - | 1-Bar Slot Vol 0.87x | Day RVOL 0.92x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.35) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: VEDL suppressed for 3 more bar(s) (unlock_bar=25)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.55, trigger=260.72 (PDL=260.80), day_high=263.97, chase=1.25/0.35 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.35 | Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.07 (0.20%), target=258.51, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: VEDL suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.88x (15d_median=87330) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.92x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.55, vwap=260.87 (aligned_diff=+0.506%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [104/145] 11:10-JINDALSTEL-#4 (JINDALSTEL | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:10_JINDALSTEL_SHORT_#4  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1145.00 | SL - | Target - | 1-Bar Slot Vol 0.23x | Day RVOL 0.72x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.80 exceeds 0.50*ATR (1.61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.23x (15d median=7744) with Day RVOL 0.72x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1145.00, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=6.80/1.61 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.61 | Extended chase: PDL-close 6.80 exceeds 0.50*ATR (1.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1147.29 (0.20%), target=1140.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:10, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.23x (15d_median=7744) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.23x (15d median=7744) with Day RVOL 0.72x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.72x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1145.00, vwap=1149.41 (aligned_diff=+0.384%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [105/145] 11:10-HINDALCO-#5 (HINDALCO | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:10_HINDALCO_SHORT_#5  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.946.80 | SL - | Target - | 1-Bar Slot Vol 1.76x | Day RVOL 2.06x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 950.65 < 952.21 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 1 more bar(s) (unlock_bar=23) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=946.80 vs VWAP=939.09 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=946.80, trigger=952.21 (PDL=952.50), day_high=950.65, chase=5.70/2.05 | close<=952.21 (PDL-0.03%), day_high>=952.21, chase<=2.05 | Untested gap-down: day_high_so_far 950.65 < 952.21 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=948.85 (0.22%), target=942.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=52, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.10x (15d_median=29804) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.06x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=946.80, vwap=939.09 (aligned_diff=-0.821%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=946.80 vs VWAP=939.09 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [106/145] 11:10-WIPRO-#6 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:10_WIPRO_SHORT_#6  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.04 | SL - | Target - | 1-Bar Slot Vol 0.18x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.32 exceeds 0.50*ATR (0.20) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.18x (15d median=174061) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.04, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.32/0.20 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.20 | Extended chase: PDL-close 1.32 exceeds 0.50*ATR (0.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.43 (0.20%), target=195.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.18x (15d_median=174061) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.18x (15d median=174061) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.04, vwap=196.34 (aligned_diff=+0.153%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [107/145] 11:10-TECHM-#7 (TECHM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:10_TECHM_SHORT_#7  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1805.40 | SL - | Target - | 1-Bar Slot Vol 0.29x | Day RVOL 0.57x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 20.60 exceeds 0.50*ATR (2.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=29612) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1805.40, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=20.60/2.38 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.38 | Extended chase: PDL-close 20.60 exceeds 0.50*ATR (2.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1809.01 (0.20%), target=1798.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=29612) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=29612) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.57x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1805.40, vwap=1814.94 (aligned_diff=+0.526%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [108/145] 11:10-TCS-#8 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:10_TCS_SHORT_#8  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2464.00 | SL - | Target - | 1-Bar Slot Vol 0.92x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 29.00 exceeds 0.50*ATR (2.87) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.92x (15d median=35235) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2464.00, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=29.00/2.87 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=2.87 | Extended chase: PDL-close 29.00 exceeds 0.50*ATR (2.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2468.93 (0.20%), target=2454.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.92x (15d_median=35235) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.92x (15d median=35235) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2464.00, vwap=2469.60 (aligned_diff=+0.227%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [109/145] 11:10-LTM-#9 (LTM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:10_LTM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4273.20 | SL - | Target - | 1-Bar Slot Vol 0.57x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTM suppressed for 1 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=2850) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4273.20, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=51.00/6.18 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=6.18 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4281.75 (0.20%), target=4256.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTM suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=2850) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=2850) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4273.20, vwap=4272.60 (aligned_diff=-0.014%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [110/145] 11:10-COFORGE-#10 (COFORGE | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:10_COFORGE_SHORT_#10  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2036.30 | SL - | Target - | 1-Bar Slot Vol 0.34x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 2059.50 < 2067.38 | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: COFORGE suppressed for 1 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=30187) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2036.30, trigger=2067.38 (PDL=2068.00), day_high=2059.50, chase=31.70/2.84 | close<=2067.38 (PDL-0.03%), day_high>=2067.38, chase<=2.84 | Untested gap-down: day_high_so_far 2059.50 < 2067.38 |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2040.37 (0.20%), target=2028.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=24, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: COFORGE suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.34x (15d_median=30187) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=30187) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2036.30, vwap=2040.30 (aligned_diff=+0.196%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [111/145] 11:10-SAIL-#11 (SAIL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:10_SAIL_SHORT_#11  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.168.65 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.94x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.35 exceeds 0.50*ATR (0.26) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SAIL suppressed for 1 more bar(s) (unlock_bar=23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=124968) with Day RVOL 0.94x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=168.65, trigger=170.95 (PDL=171.00), day_high=172.64, chase=2.35/0.26 | close<=170.95 (PDL-0.03%), day_high>=170.95, chase<=0.26 | Extended chase: PDL-close 2.35 exceeds 0.50*ATR (0.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=168.99 (0.20%), target=167.97, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=296, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SAIL suppressed for 1 more bar(s) (unlock_bar=23) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.74x (15d_median=124968) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=124968) with Day RVOL 0.94x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.94x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=168.65, vwap=170.17 (aligned_diff=+0.893%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [112/145] 11:10-JSWSTEEL-#12 (JSWSTEEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:10_JSWSTEEL_SHORT_#12  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1341.60 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 1.63x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.50 exceeds 0.50*ATR (1.78) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JSWSTEEL suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=14122) with Day RVOL 1.63x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1341.60, trigger=1350.69 (PDL=1351.10), day_high=1359.20, chase=9.50/1.78 | close<=1350.69 (PDL-0.03%), day_high>=1350.69, chase<=1.78 | Extended chase: PDL-close 9.50 exceeds 0.50*ATR (1.78) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1344.28 (0.20%), target=1336.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=37, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JSWSTEEL suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.44x (15d_median=14122) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=14122) with Day RVOL 1.63x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.63x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1341.60, vwap=1343.80 (aligned_diff=+0.164%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [113/145] 11:10-ADANIENT-#13 (ADANIENT | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:10_ADANIENT_SHORT_#13  |  Micro S3 File: scans/2026-11-09/11-10_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2705.20 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 25.80 exceeds 0.50*ATR (3.52) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ADANIENT suppressed for 3 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=11239) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.55 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2705.20, trigger=2730.18 (PDL=2731.00), day_high=2749.50, chase=25.80/3.52 | close<=2730.18 (PDL-0.03%), day_high>=2730.18, chase<=3.52 | Extended chase: PDL-close 25.80 exceeds 0.50*ATR (3.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2710.61 (0.20%), target=2694.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:10, cap=50000, open_pos=0/3, qty=18, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ADANIENT suppressed for 3 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.51x (15d_median=11239) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=11239) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2705.20, vwap=2721.61 (aligned_diff=+0.603%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [114/145] 11:15-LTTS-#1 (LTTS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:15_LTTS_SHORT_#1  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4200.00 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 2 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.69x (15d median=2295) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4200.00, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=41.80/7.51 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=7.51 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4208.40 (0.20%), target=4183.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.69x (15d_median=2295) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.69x (15d median=2295) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4200.00, vwap=4206.22 (aligned_diff=+0.148%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [115/145] 11:15-NATIONALUM-#2 (NATIONALUM | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:15_NATIONALUM_SHORT_#2  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.322.80 | SL - | Target - | 1-Bar Slot Vol 0.58x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.20 exceeds 0.50*ATR (0.42) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 2 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=32408) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=322.80, trigger=324.90 (PDL=325.00), day_high=328.00, chase=2.20/0.42 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.42 | Extended chase: PDL-close 2.20 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.45 (0.20%), target=321.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.62x (15d_median=32408) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=32408) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=322.80, vwap=324.16 (aligned_diff=+0.420%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [116/145] 11:15-VEDL-#3 (VEDL | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:15_VEDL_SHORT_#3  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.50 | SL - | Target - | 1-Bar Slot Vol 1.58x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: VEDL suppressed for 2 more bar(s) (unlock_bar=25)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.50, trigger=260.72 (PDL=260.80), day_high=263.97, chase=1.30/0.34 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.34 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.02 (0.20%), target=258.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: VEDL suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.58x (15d_median=63763) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.50, vwap=260.83 (aligned_diff=+0.510%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [117/145] 11:15-HINDALCO-#4 (HINDALCO | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:15_HINDALCO_SHORT_#4  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.948.90 | SL - | Target - | 1-Bar Slot Vol 1.99x | Day RVOL 2.06x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 950.65 < 952.21 | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=948.90 vs VWAP=939.22 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=948.90, trigger=952.21 (PDL=952.50), day_high=950.65, chase=3.60/2.02 | close<=952.21 (PDL-0.03%), day_high>=952.21, chase<=2.02 | Untested gap-down: day_high_so_far 950.65 < 952.21 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=950.92 (0.21%), target=944.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=52, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.99x (15d_median=28296) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.06x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=948.90, vwap=939.22 (aligned_diff=-1.031%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=948.90 vs VWAP=939.22 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [118/145] 11:15-TCS-#5 (TCS | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:15_TCS_SHORT_#5  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2469.90 | SL - | Target - | 1-Bar Slot Vol 1.77x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.10 exceeds 0.50*ATR (2.93) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=25) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2469.90, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=23.10/2.93 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=2.93 | Extended chase: PDL-close 23.10 exceeds 0.50*ATR (2.93) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2474.84 (0.20%), target=2460.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.77x (15d_median=36950) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2469.90, vwap=2469.47 (aligned_diff=-0.017%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 75.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [119/145] 11:15-JINDALSTEL-#6 (JINDALSTEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:15_JINDALSTEL_SHORT_#6  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1144.80 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.71x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.00 exceeds 0.50*ATR (1.57) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=26) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=5123) with Day RVOL 0.71x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1144.80, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=7.00/1.57 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.57 | Extended chase: PDL-close 7.00 exceeds 0.50*ATR (1.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1147.09 (0.20%), target=1140.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=26) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.48x (15d_median=5123) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=5123) with Day RVOL 0.71x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.71x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1144.80, vwap=1149.37 (aligned_diff=+0.398%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [120/145] 11:15-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:15_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.12 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.24 exceeds 0.50*ATR (0.20) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=129532) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.12, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.24/0.20 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.20 | Extended chase: PDL-close 1.24 exceeds 0.50*ATR (0.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.51 (0.20%), target=195.34, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=254, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.48x (15d_median=129532) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=129532) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.12, vwap=196.33 (aligned_diff=+0.107%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [121/145] 11:15-TECHM-#8 (TECHM | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:15_TECHM_SHORT_#8  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1805.30 | SL - | Target - | 1-Bar Slot Vol 4.18x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 20.70 exceeds 0.50*ATR (2.30) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=25) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1805.30, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=20.70/2.30 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.30 | Extended chase: PDL-close 20.70 exceeds 0.50*ATR (2.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1808.91 (0.20%), target=1798.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.18x (15d_median=15320) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1805.30, vwap=1813.97 (aligned_diff=+0.478%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [122/145] 11:15-LTM-#9 (LTM | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:15_LTM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4273.90 | SL - | Target - | 1-Bar Slot Vol 1.09x | Day RVOL 0.45x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.09x (15d median=2876) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4273.90, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=50.30/6.24 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=6.24 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4282.45 (0.20%), target=4256.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=11, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.09x (15d_median=2876) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.09x (15d median=2876) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.45x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4273.90, vwap=4272.55 (aligned_diff=-0.032%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [123/145] 11:15-COFORGE-#10 (COFORGE | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:15_COFORGE_SHORT_#10  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2036.80 | SL - | Target - | 1-Bar Slot Vol 0.2x | Day RVOL 0.29x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 2059.50 < 2067.38 | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=23893) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2036.80, trigger=2067.38 (PDL=2068.00), day_high=2059.50, chase=31.20/2.77 | close<=2067.38 (PDL-0.03%), day_high>=2067.38, chase<=2.77 | Untested gap-down: day_high_so_far 2059.50 < 2067.38 |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2040.87 (0.20%), target=2028.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=24, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.32x (15d_median=23893) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=23893) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.29x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2036.80, vwap=2040.25 (aligned_diff=+0.169%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [124/145] 11:15-SAIL-#11 (SAIL | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:15_SAIL_SHORT_#11  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.168.78 | SL - | Target - | 1-Bar Slot Vol 0.74x | Day RVOL 0.92x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.22 exceeds 0.50*ATR (0.26) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=108464) with Day RVOL 0.92x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=168.78, trigger=170.95 (PDL=171.00), day_high=172.64, chase=2.22/0.26 | close<=170.95 (PDL-0.03%), day_high>=170.95, chase<=0.26 | Extended chase: PDL-close 2.22 exceeds 0.50*ATR (0.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=169.12 (0.20%), target=168.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:15, cap=50000, open_pos=0/3, qty=296, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.74x (15d_median=108464) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=108464) with Day RVOL 0.92x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.92x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=168.78, vwap=170.14 (aligned_diff=+0.799%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [125/145] 11:15-JSWSTEEL-#12 (JSWSTEEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:15_JSWSTEEL_SHORT_#12  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1342.90 | SL - | Target - | 1-Bar Slot Vol 0.88x | Day RVOL 1.6x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.20 exceeds 0.50*ATR (1.74) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JSWSTEEL suppressed for 2 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=8840) with Day RVOL 1.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1342.90, trigger=1350.69 (PDL=1351.10), day_high=1359.20, chase=8.20/1.74 | close<=1350.69 (PDL-0.03%), day_high>=1350.69, chase<=1.74 | Extended chase: PDL-close 8.20 exceeds 0.50*ATR (1.74) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1345.59 (0.20%), target=1337.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=37, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JSWSTEEL suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.88x (15d_median=8840) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=8840) with Day RVOL 1.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.60x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1342.90, vwap=1343.79 (aligned_diff=+0.066%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [126/145] 11:15-ADANIENT-#13 (ADANIENT | Metal | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:15_ADANIENT_SHORT_#13  |  Micro S3 File: scans/2026-11-09/11-15_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2706.60 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 24.40 exceeds 0.50*ATR (3.50) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ADANIENT suppressed for 2 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=16513) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.67 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2706.60, trigger=2730.18 (PDL=2731.00), day_high=2749.50, chase=24.40/3.50 | close<=2730.18 (PDL-0.03%), day_high>=2730.18, chase<=3.50 | Extended chase: PDL-close 24.40 exceeds 0.50*ATR (3.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2712.01 (0.20%), target=2695.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:15, cap=50000, open_pos=0/3, qty=18, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ADANIENT suppressed for 2 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.48x (15d_median=16513) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=16513) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2706.60, vwap=2721.23 (aligned_diff=+0.538%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.57% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [127/145] 11:20-LTTS-#1 (LTTS | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:20_LTTS_SHORT_#1  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4214.50 | SL - | Target - | 1-Bar Slot Vol 0.94x | Day RVOL 0.07x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4233.70 < 4240.53 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTTS suppressed for 1 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=2470) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4214.50 vs VWAP=4206.60 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4214.50, trigger=4240.53 (PDL=4241.80), day_high=4233.70, chase=27.30/7.68 | close<=4240.53 (PDL-0.03%), day_high>=4240.53, chase<=7.68 | Untested gap-down: day_high_so_far 4233.70 < 4240.53 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4222.93 (0.20%), target=4197.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTTS suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.94x (15d_median=2470) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=2470) with Day RVOL 0.07x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.07x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.07x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4214.50, vwap=4206.60 (aligned_diff=-0.188%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4214.50 vs VWAP=4206.60 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 20.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 20.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [128/145] 11:20-NATIONALUM-#2 (NATIONALUM | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:20_NATIONALUM_SHORT_#2  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.60 | SL - | Target - | 1-Bar Slot Vol 2.67x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.43) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 1 more bar(s) (unlock_bar=25)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.60, trigger=324.90 (PDL=325.00), day_high=328.00, chase=1.40/0.43 | close<=324.90 (PDL-0.03%), day_high>=324.90, chase<=0.43 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.43) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=324.25 (0.20%), target=322.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.67x (15d_median=30826) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.60, vwap=324.12 (aligned_diff=+0.160%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [129/145] 11:20-HINDALCO-#3 (HINDALCO | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_11:20_HINDALCO_SHORT_#3  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.948.80 | SL - | Target - | 1-Bar Slot Vol 2.17x | Day RVOL 2.05x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 950.70 < 952.21 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=27) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=948.80 vs VWAP=939.43 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=948.80, trigger=952.21 (PDL=952.50), day_high=950.70, chase=3.70/2.00 | close<=952.21 (PDL-0.03%), day_high>=952.21, chase<=2.00 | Untested gap-down: day_high_so_far 950.70 < 952.21 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=950.80 (0.21%), target=944.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=52, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.17x (15d_median=37557) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.05x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=948.80, vwap=939.43 (aligned_diff=-0.997%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=948.80 vs VWAP=939.43 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [130/145] 11:20-VEDL-#4 (VEDL | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:20_VEDL_SHORT_#4  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.05 | SL - | Target - | 1-Bar Slot Vol 2.4x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: VEDL suppressed for 1 more bar(s) (unlock_bar=25)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.05, trigger=260.72 (PDL=260.80), day_high=263.97, chase=1.75/0.34 | close<=260.72 (PDL-0.03%), day_high>=260.72, chase<=0.34 | Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=259.72 (0.26%), target=257.71, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=193, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: VEDL suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.40x (15d_median=86586) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.05, vwap=260.76 (aligned_diff=+0.656%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [131/145] 11:20-TCS-#5 (TCS | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:20_TCS_SHORT_#5  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2467.50 | SL - | Target - | 1-Bar Slot Vol 0.52x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 25.50 exceeds 0.50*ATR (2.88) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=34856) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2467.50, trigger=2492.25 (PDL=2493.00), day_high=2495.60, chase=25.50/2.88 | close<=2492.25 (PDL-0.03%), day_high>=2492.25, chase<=2.88 | Extended chase: PDL-close 25.50 exceeds 0.50*ATR (2.88) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2472.43 (0.20%), target=2457.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.20x (15d_median=34856) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=34856) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2467.50, vwap=2469.45 (aligned_diff=+0.079%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [132/145] 11:20-COFORGE-#6 (COFORGE | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:20_COFORGE_SHORT_#6  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2038.70 | SL - | Target - | 1-Bar Slot Vol 0.29x | Day RVOL 0.29x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 2059.50 < 2067.38 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: COFORGE suppressed for 3 more bar(s) (unlock_bar=27) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=29422) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2038.70, trigger=2067.38 (PDL=2068.00), day_high=2059.50, chase=29.30/2.70 | close<=2067.38 (PDL-0.03%), day_high>=2067.38, chase<=2.70 | Untested gap-down: day_high_so_far 2059.50 < 2067.38 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2042.78 (0.20%), target=2030.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=24, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: COFORGE suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.29x (15d_median=29422) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=29422) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.29x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2038.70, vwap=2040.21 (aligned_diff=+0.074%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [133/145] 11:20-JINDALSTEL-#7 (JINDALSTEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_11:20_JINDALSTEL_SHORT_#7  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1144.00 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 0.7x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.80 exceeds 0.50*ATR (1.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 2 more bar(s) (unlock_bar=26) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=3334) with Day RVOL 0.70x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1144.00, trigger=1151.45 (PDL=1151.80), day_high=1160.70, chase=7.80/1.53 | close<=1151.45 (PDL-0.03%), day_high>=1151.45, chase<=1.53 | Extended chase: PDL-close 7.80 exceeds 0.50*ATR (1.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1146.29 (0.20%), target=1139.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 2 more bar(s) (unlock_bar=26) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.71x (15d_median=3334) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=3334) with Day RVOL 0.70x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.70x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1144.00, vwap=1149.33 (aligned_diff=+0.464%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [134/145] 11:20-TECHM-#8 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:20_TECHM_SHORT_#8  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1805.20 | SL - | Target - | 1-Bar Slot Vol 3.19x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 20.80 exceeds 0.50*ATR (2.22) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=25)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1805.20, trigger=1825.45 (PDL=1826.00), day_high=1829.00, chase=20.80/2.22 | close<=1825.45 (PDL-0.03%), day_high>=1825.45, chase<=2.22 | Extended chase: PDL-close 20.80 exceeds 0.50*ATR (2.22) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1808.81 (0.20%), target=1797.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.19x (15d_median=20180) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1805.20, vwap=1813.21 (aligned_diff=+0.442%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [135/145] 11:20-LTM-#9 (LTM | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:20_LTM_SHORT_#9  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4277.00 | SL - | Target - | 1-Bar Slot Vol 1.41x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Untested gap-down: day_high_so_far 4306.50 < 4322.90 | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LTM suppressed for 3 more bar(s) (unlock_bar=27) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.41x (15d median=2918) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=4277.00 vs VWAP=4272.77 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4277.00, trigger=4322.90 (PDL=4324.20), day_high=4306.50, chase=47.20/6.13 | close<=4322.90 (PDL-0.03%), day_high>=4322.90, chase<=6.13 | Untested gap-down: day_high_so_far 4306.50 < 4322.90 |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4285.55 (0.20%), target=4259.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=11, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LTM suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.41x (15d_median=2918) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.41x (15d median=2918) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=4277.00, vwap=4272.77 (aligned_diff=-0.099%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=4277.00 vs VWAP=4272.77 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [136/145] 11:20-WIPRO-#10 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-09_11:20_WIPRO_SHORT_#10  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.196.12 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.4x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.24 exceeds 0.50*ATR (0.19) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=117428) with Day RVOL 0.40x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.40x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=196.12, trigger=197.30 (PDL=197.36), day_high=197.61, chase=1.24/0.19 | close<=197.30 (PDL-0.03%), day_high>=197.30, chase<=0.19 | Extended chase: PDL-close 1.24 exceeds 0.50*ATR (0.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.51 (0.20%), target=195.34, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=254, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.39x (15d_median=117428) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=117428) with Day RVOL 0.40x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.40x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.40x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=196.12, vwap=196.33 (aligned_diff=+0.107%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [137/145] 11:20-SAIL-#11 (SAIL | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_11:20_SAIL_SHORT_#11  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.168.50 | SL - | Target - | 1-Bar Slot Vol 1.3x | Day RVOL 0.92x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.26) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SAIL suppressed for 3 more bar(s) (unlock_bar=27)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=168.50, trigger=170.95 (PDL=171.00), day_high=172.64, chase=2.50/0.26 | close<=170.95 (PDL-0.03%), day_high>=170.95, chase<=0.26 | Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=169.01 (0.30%), target=167.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=296, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SAIL suppressed for 3 more bar(s) (unlock_bar=27) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.30x (15d_median=184798) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.92x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=168.50, vwap=170.07 (aligned_diff=+0.923%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [138/145] 11:20-ADANIENT-#12 (ADANIENT | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:20_ADANIENT_SHORT_#12  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2709.00 | SL - | Target - | 1-Bar Slot Vol 0.88x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 22.00 exceeds 0.50*ATR (3.45) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ADANIENT suppressed for 1 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=11282) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2709.00, trigger=2730.18 (PDL=2731.00), day_high=2749.50, chase=22.00/3.45 | close<=2730.18 (PDL-0.03%), day_high>=2730.18, chase<=3.45 | Extended chase: PDL-close 22.00 exceeds 0.50*ATR (3.45) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2714.42 (0.20%), target=2698.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=18, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ADANIENT suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.88x (15d_median=11282) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=11282) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2709.00, vwap=2720.87 (aligned_diff=+0.436%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [139/145] 11:20-JSWSTEEL-#13 (JSWSTEEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-09_11:20_JSWSTEEL_SHORT_#13  |  Micro S3 File: scans/2026-11-09/11-20_Scan_71Stocks_13Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1341.60 | SL - | Target - | 1-Bar Slot Vol 0.8x | Day RVOL 1.57x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.50 exceeds 0.50*ATR (1.71) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JSWSTEEL suppressed for 1 more bar(s) (unlock_bar=25) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=12352) with Day RVOL 1.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1341.60, trigger=1350.69 (PDL=1351.10), day_high=1359.20, chase=9.50/1.71 | close<=1350.69 (PDL-0.03%), day_high>=1350.69, chase<=1.71 | Extended chase: PDL-close 9.50 exceeds 0.50*ATR (1.71) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1344.28 (0.20%), target=1336.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:20, cap=50000, open_pos=0/3, qty=37, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JSWSTEEL suppressed for 1 more bar(s) (unlock_bar=25) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.80x (15d_median=12352) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=12352) with Day RVOL 1.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.57x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1341.60, vwap=1343.77 (aligned_diff=+0.161%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [140/145] 12:15-IOC-#1 (IOC | Energy | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_12:15_IOC_LONG_#1  |  Micro S3 File: scans/2026-11-09/12-15_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.147.15 | SL - | Target - | 1-Bar Slot Vol 2.23x | Day RVOL 1.8x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 0.31 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.31 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=147.15, trigger=146.88 (PDH=146.84), day_low=145.81, chase=0.31/0.16 | close>=146.88 (PDH+0.03%), day_low<=146.88, chase<=0.16 | Extended chase: close-PDH 0.31 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=146.86 (0.20%), target=147.73, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=339, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.23x (15d_median=68990) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.80x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=147.15, vwap=146.76 (aligned_diff=+0.266%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.18% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [141/145] 12:15-INDIANB-#2 (INDIANB | PSU Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_12:15_INDIANB_LONG_#2  |  Micro S3 File: scans/2026-11-09/12-15_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.909.65 | SL - | Target - | 1-Bar Slot Vol 1.47x | Day RVOL 1.8x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.40 exceeds 0.50*ATR (1.38) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=909.65 vs VWAP=912.17 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.31 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=909.65, trigger=906.52 (PDH=906.25), day_low=897.05, chase=3.40/1.38 | close>=906.52 (PDH+0.03%), day_low<=906.52, chase<=1.38 | Extended chase: close-PDH 3.40 exceeds 0.50*ATR (1.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=907.65 (0.22%), target=913.65, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=54, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.47x (15d_median=10200) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.80x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=909.65, vwap=912.17 (aligned_diff=-0.276%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=909.65 vs VWAP=912.17 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.98% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 70.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [142/145] 12:15-NTPC-#3 (NTPC | Energy | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_12:15_NTPC_LONG_#3  |  Micro S3 File: scans/2026-11-09/12-15_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.325.85 | SL - | Target - | 1-Bar Slot Vol 0.72x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 0.85 exceeds 0.50*ATR (0.40) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.31 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=325.85, trigger=325.10 (PDH=325.00), day_low=322.10, chase=0.85/0.40 | close>=325.10 (PDH+0.03%), day_low<=325.10, chase<=0.40 | Extended chase: close-PDH 0.85 exceeds 0.50*ATR (0.40) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=325.20 (0.20%), target=327.15, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=153, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.61x (15d_median=76290) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=325.85, vwap=325.31 (aligned_diff=+0.166%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.18% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [143/145] 12:15-PNB-#4 (PNB | PSU Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-09_12:15_PNB_LONG_#4  |  Micro S3 File: scans/2026-11-09/12-15_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.128.62 | SL - | Target - | 1-Bar Slot Vol 1.04x | Day RVOL 1.27x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.34 exceeds 0.50*ATR (0.15) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=177627) with Day RVOL 1.27x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.31 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=128.62, trigger=127.32 (PDH=127.28), day_low=126.04, chase=1.34/0.15 | close>=127.32 (PDH+0.03%), day_low<=127.32, chase<=0.15 | Extended chase: close-PDH 1.34 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=128.36 (0.20%), target=129.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=388, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.04x (15d_median=177627) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=177627) with Day RVOL 1.27x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.27x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=128.62, vwap=128.03 (aligned_diff=+0.461%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.98% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [144/145] 12:15-UNIONBANK-#5 (UNIONBANK | PSU Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-09_12:15_UNIONBANK_LONG_#5  |  Micro S3 File: scans/2026-11-09/12-15_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.189.72 | SL - | Target - | 1-Bar Slot Vol 0.89x | Day RVOL 1.0x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.42 exceeds 0.50*ATR (0.23) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.89x (15d median=134954) with Day RVOL 1.00x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=189.72 vs VWAP=190.04 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.31 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=189.72, trigger=188.36 (PDH=188.30), day_low=187.39, chase=1.42/0.23 | close>=188.36 (PDH+0.03%), day_low<=188.36, chase<=0.23 | Extended chase: close-PDH 1.42 exceeds 0.50*ATR (0.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=189.34 (0.20%), target=190.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=263, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.89x (15d_median=134954) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.89x (15d median=134954) with Day RVOL 1.00x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.00x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=189.72, vwap=190.04 (aligned_diff=-0.168%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=189.72 vs VWAP=190.04 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.98% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [145/145] 12:15-UBL-#6 (UBL | FMCG | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-09_12:15_UBL_LONG_#6  |  Micro S3 File: scans/2026-11-09/12-15_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1222.80 | SL - | Target - | 1-Bar Slot Vol 4.69x | Day RVOL 0.4x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 12.80 exceeds 0.50*ATR (2.28) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.40x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.31 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1222.80, trigger=1210.36 (PDH=1210.00), day_low=1187.50, chase=12.80/2.28 | close>=1210.36 (PDH+0.03%), day_low<=1210.36, chase<=2.28 | Extended chase: close-PDH 12.80 exceeds 0.50*ATR (2.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1216.20 (0.54%), target=1236.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=40, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.69x (15d_median=956) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.40x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.40x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1222.80, vwap=1198.42 (aligned_diff=+2.034%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.29% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

## 6. Complete AWS S3 Micro Scan File Inventory (13 Compiled Micro Files)

| Bar | Micro S3 File Name | Checked | Speed | Regime | Arm | Eval (P/R) | Evaluated Signals |
| :---: | :--- | :---: | ---: | :--- | ---: | :---: | :--- |
| 09:40 | 09-40_Scan_71Stocks_13Signals_0Passed.json | 16:36:38 | 1135 ms | TREND_DOWN | 13 | 13 (0P / 13R) | 09:40-LTTS-#1 (rejected), 09:40-TATASTEEL-#2 (rejected), 09:40-TMPV-#3 (rejected), 09:40-COLPAL-#4 (rejected), 09:40-TECHM-#5 (rejected), 09:40-NATIONALUM-#6 (rejected), 09:40-COALINDIA-#7 (rejected), 09:40-MPHASIS-#8 (rejected), 09:40-BRITANNIA-#9 (rejected), 09:40-JINDALSTEL-#10 (rejected), 09:40-VEDL-#11 (rejected), 09:40-BHARATFORG-#12 (rejected), 09:40-WIPRO-#13 (rejected) |
| 09:45 | 09-45_Scan_71Stocks_10Signals_0Passed.json | 16:36:39 | 887 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 09:45-INDUSINDBK-#1 (rejected), 09:45-LTTS-#2 (rejected), 09:45-TATASTEEL-#3 (rejected), 09:45-TMPV-#4 (rejected), 09:45-M&M-#5 (rejected), 09:45-BRITANNIA-#6 (rejected), 09:45-AUBANK-#7 (rejected), 09:45-JINDALSTEL-#8 (rejected), 09:45-NATIONALUM-#9 (rejected), 09:45-COLPAL-#10 (rejected) |
| 10:00 | 10-00_Scan_71Stocks_12Signals_0Passed.json | 16:36:41 | 1048 ms | TREND_DOWN | 12 | 12 (0P / 12R) | 10:00-AUBANK-#1 (rejected), 10:00-LTTS-#2 (rejected), 10:00-INDUSINDBK-#3 (rejected), 10:00-TECHM-#4 (rejected), 10:00-FEDERALBNK-#5 (rejected), 10:00-BHARATFORG-#6 (rejected), 10:00-TCS-#7 (rejected), 10:00-M&M-#8 (rejected), 10:00-COFORGE-#9 (rejected), 10:00-WIPRO-#10 (rejected), 10:00-LTM-#11 (rejected), 10:00-AXISBANK-#12 (rejected) |
| 10:45 | 10-45_Scan_71Stocks_13Signals_0Passed.json | 16:36:43 | 1040 ms | TREND_DOWN | 13 | 13 (0P / 13R) | 10:45-AUBANK-#1 (rejected), 10:45-LTTS-#2 (rejected), 10:45-RBLBANK-#3 (rejected), 10:45-KOTAKBANK-#4 (rejected), 10:45-FEDERALBNK-#5 (rejected), 10:45-VEDL-#6 (rejected), 10:45-TMPV-#7 (rejected), 10:45-BANDHANBNK-#8 (rejected), 10:45-WIPRO-#9 (rejected), 10:45-NATIONALUM-#10 (rejected), 10:45-BHARATFORG-#11 (rejected), 10:45-TECHM-#12 (rejected), 10:45-TCS-#13 (rejected) |
| 10:50 | 10-50_Scan_71Stocks_12Signals_0Passed.json | 16:36:44 | 1032 ms | TREND_DOWN | 12 | 12 (0P / 12R) | 10:50-AUBANK-#1 (rejected), 10:50-KOTAKBANK-#2 (rejected), 10:50-LTTS-#3 (rejected), 10:50-TMPV-#4 (rejected), 10:50-BANDHANBNK-#5 (rejected), 10:50-NATIONALUM-#6 (rejected), 10:50-VEDL-#7 (rejected), 10:50-BHARATFORG-#8 (rejected), 10:50-TECHM-#9 (rejected), 10:50-TCS-#10 (rejected), 10:50-WIPRO-#11 (rejected), 10:50-JINDALSTEL-#12 (rejected) |
| 10:55 | 10-55_Scan_71Stocks_14Signals_0Passed.json | 16:36:46 | 1205 ms | TREND_DOWN | 14 | 14 (0P / 14R) | 10:55-TMPV-#1 (rejected), 10:55-LTTS-#2 (rejected), 10:55-NATIONALUM-#3 (rejected), 10:55-VEDL-#4 (rejected), 10:55-HINDALCO-#5 (rejected), 10:55-BHARATFORG-#6 (rejected), 10:55-JINDALSTEL-#7 (rejected), 10:55-TCS-#8 (rejected), 10:55-TECHM-#9 (rejected), 10:55-WIPRO-#10 (rejected), 10:55-LTM-#11 (rejected), 10:55-COFORGE-#12 (rejected), 10:55-SAIL-#13 (rejected), 10:55-M&M-#14 (rejected) |
| 11:00 | 11-00_Scan_71Stocks_14Signals_0Passed.json | 16:36:48 | 1273 ms | TREND_DOWN | 14 | 14 (0P / 14R) | 11:00-AUBANK-#1 (rejected), 11:00-KOTAKBANK-#2 (rejected), 11:00-LTTS-#3 (rejected), 11:00-BANDHANBNK-#4 (rejected), 11:00-NATIONALUM-#5 (rejected), 11:00-VEDL-#6 (rejected), 11:00-JINDALSTEL-#7 (rejected), 11:00-INDUSINDBK-#8 (rejected), 11:00-WIPRO-#9 (rejected), 11:00-TCS-#10 (rejected), 11:00-TECHM-#11 (rejected), 11:00-HINDALCO-#12 (rejected), 11:00-LTM-#13 (rejected), 11:00-COFORGE-#14 (rejected) |
| 11:05 | 11-05_Scan_71Stocks_12Signals_0Passed.json | 16:36:50 | 1085 ms | TREND_DOWN | 12 | 12 (0P / 12R) | 11:05-LTTS-#1 (rejected), 11:05-NATIONALUM-#2 (rejected), 11:05-VEDL-#3 (rejected), 11:05-JINDALSTEL-#4 (rejected), 11:05-HINDALCO-#5 (rejected), 11:05-WIPRO-#6 (rejected), 11:05-TCS-#7 (rejected), 11:05-TECHM-#8 (rejected), 11:05-LTM-#9 (rejected), 11:05-JSWSTEEL-#10 (rejected), 11:05-SAIL-#11 (rejected), 11:05-ADANIENT-#12 (rejected) |
| 11:10 | 11-10_Scan_71Stocks_13Signals_0Passed.json | 16:36:51 | 1043 ms | TREND_DOWN | 13 | 13 (0P / 13R) | 11:10-LTTS-#1 (rejected), 11:10-NATIONALUM-#2 (rejected), 11:10-VEDL-#3 (rejected), 11:10-JINDALSTEL-#4 (rejected), 11:10-HINDALCO-#5 (rejected), 11:10-WIPRO-#6 (rejected), 11:10-TECHM-#7 (rejected), 11:10-TCS-#8 (rejected), 11:10-LTM-#9 (rejected), 11:10-COFORGE-#10 (rejected), 11:10-SAIL-#11 (rejected), 11:10-JSWSTEEL-#12 (rejected), 11:10-ADANIENT-#13 (rejected) |
| 11:15 | 11-15_Scan_71Stocks_13Signals_0Passed.json | 16:36:53 | 1133 ms | TREND_DOWN | 13 | 13 (0P / 13R) | 11:15-LTTS-#1 (rejected), 11:15-NATIONALUM-#2 (rejected), 11:15-VEDL-#3 (rejected), 11:15-HINDALCO-#4 (rejected), 11:15-TCS-#5 (rejected), 11:15-JINDALSTEL-#6 (rejected), 11:15-WIPRO-#7 (rejected), 11:15-TECHM-#8 (rejected), 11:15-LTM-#9 (rejected), 11:15-COFORGE-#10 (rejected), 11:15-SAIL-#11 (rejected), 11:15-JSWSTEEL-#12 (rejected), 11:15-ADANIENT-#13 (rejected) |
| 11:20 | 11-20_Scan_71Stocks_13Signals_0Passed.json | 16:36:55 | 1156 ms | TREND_DOWN | 13 | 13 (0P / 13R) | 11:20-LTTS-#1 (rejected), 11:20-NATIONALUM-#2 (rejected), 11:20-HINDALCO-#3 (rejected), 11:20-VEDL-#4 (rejected), 11:20-TCS-#5 (rejected), 11:20-COFORGE-#6 (rejected), 11:20-JINDALSTEL-#7 (rejected), 11:20-TECHM-#8 (rejected), 11:20-LTM-#9 (rejected), 11:20-WIPRO-#10 (rejected), 11:20-SAIL-#11 (rejected), 11:20-ADANIENT-#12 (rejected), 11:20-JSWSTEEL-#13 (rejected) |
| 12:15 | 12-15_Scan_71Stocks_6Signals_0Passed.json | 16:36:56 | 514 ms | TREND_UP | 6 | 6 (0P / 6R) | 12:15-IOC-#1 (rejected), 12:15-INDIANB-#2 (rejected), 12:15-NTPC-#3 (rejected), 12:15-PNB-#4 (rejected), 12:15-UNIONBANK-#5 (rejected), 12:15-UBL-#6 (rejected) |
| 15:30 | 15-30_Scan_71Stocks_0Signals_0Passed.json | 16:36:58 | 25 ms | TREND_UP | 0 | 0 (0P / 0R) | - |

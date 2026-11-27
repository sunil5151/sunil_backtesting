# AWS S3 MACRO COMPILED DRY-TESTING REPORT — 2026-11-13 (11:40 to 15:30 IST)

> **Mode:** `DRYRUN` | **Testing Date:** `2026-11-13` | **Window:** `11:40 IST` to `15:30 IST` | **S3 Bucket:** `sunil-trading-signals` (`ap-south-2`)

## Architecture, File Naming & Strategy Configuration

- **Macro PDF File (Compiled):** `scans/2026-11-13/MACRO_DRYRUN_2026-11-13_11-40_to_15-30_31Scans_200Signals_0Passed.pdf`
- **Macro Markdown File (Compiled):** `scans/2026-11-13/MACRO_DRYRUN_2026-11-13_11-40_to_15-30_31Scans_200Signals_0Passed.md`
- **Micro S3 Files (Alag-Alag Har 5m Candle):** `scans/2026-11-13/<HH-MM>_Scan_71Stocks_<S>Signals_<P>Passed.json` (Total `31` Micro JSON files)
- **Live vs Dry Testing Rule:** Live trading candle-by-candle real time chalta hai, isliye live me sirf Micro files banti hain (Macro nahi). Dry Testing me poora date + time period replay hota hai, isliye Micro files ke saath ye Macro `.md` + `.pdf` files banti hain.
- **Context Note:** Compiled from 31 Micro 5m S3 scans for 2026-11-13 (11:40-15:30 IST).

### Strategy: `PDH Breakout` (`strategies/pdh_breakout_v1.002.py`)

- **Timeframe / Lookback:** `5m` | Lookback `50` bars | Sides `LONG, SHORT` | Active Regimes `TREND_UP, TREND_DOWN` (`CHOPPY` blocked)
- **Strategy Params:** `entry_start=09:15`, `entry_cutoff=14:30`, `squareoff_time=15:15`, `vwap_tolerance_pct=0.0005`, `buffer_pct=0.0003`, `vol_mult=1.2`, `vol_mult_strong=1.5`, `vol_baseline_sessions=15`, `rvol_min=0.65`, `rvol_strong=1.0`, `sector_rs_threshold_pct=0.25`, `min_confidence_score=70.0`, `max_chase_atr=0.5`, `atr_length=14`, `atr_stop_mult=0.5`, `min_stop_pct=0.002`, `max_stop_pct=0.015`, `target_r=2.0`, `min_rr=1.0`, `breakeven_at_r=1.0`, `cooldown_bars=3`, `adx_min=18.0`, `block_on_raw_choppy=True`, `breakeven_offset_pct=0.0`, `max_open_positions=5`, `min_capital=10000.0`, `require_level_test=True`, `risk_per_trade_pct=0.01`
- **Risk Rules:** Capital `Rs.50,000` | Product `MIS` (`5.0x`) | Risk/Trade `Rs.500` (Min `Rs.300`) | Notional Cap `Rs.83,333` | Max Open `3` | Max/Sector `2` | Max/Day `6` | Daily Loss Limit `Rs.1,500`

## 1. Macro Executive Summary & 8-Check Bottleneck Analysis

| Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| Testing Date & Window | 2026-11-13 (11:40 - 15:30 IST) | Micro S3 Scans Compiled | 31 JSON files (71 kept stocks/scan) |
| Total Signals Evaluated | 200 signals | Passed (WOULD TRADE) | 0 signal(s) (0.0%) |
| Rejected Signals | 200 signals (100.0%) | Regimes Observed | TREND_DOWN:30, CHOPPY:1 |

### Simulated Trade Execution & Outcome

- Session Summary Log: Dry run complete for 2026-11-13 (09:15–15:30): 75 bars, 0 would trade, 200 rejected | Trades: 0, Net P&L: ₹+0.00 (+0.00R). Bars discarded.

### Time-of-Day Breakdown (IST)

| Time Period (IST) | S3 Scans | Signals Eval | Passed | Rejected | Pass % |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Midday (11:30 - 13:30) | 22 | 127 | 0 | 127 | 0.0% |
| Afternoon (13:30 - 15:30) | 9 | 73 | 0 | 73 | 0.0% |

### 8-Check Bottleneck Analysis (All Signals Combined)

| Step | Check Name | Passed | Failed | Pass % | Kya Samjha (Bottleneck Insight) |
| :---: | :--- | ---: | ---: | ---: | :--- |
| #1 | HG1_REGIME_ALIGNMENT | 200 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #2 | HG2_BREAKOUT_TRIGGER | 17 | 183 | 8.5% | MAIN BOTTLENECK (183 fails: 155 <=14:15, 28 >14:15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | 142 | 58 | 71.0% | Moderate filter (58 fails: 53 <=14:15, 5 >14:15) |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | 65 | 135 | 32.5% | Moderate filter (135 fails: 116 <=14:15, 19 >14:15) |
| #5 | WC1_SLOT_VOLUME | 59 | 141 | 29.5% | Moderate filter (141 fails: 126 <=14:15, 15 >14:15) |
| #6 | WC2_DAY_RVOL | 56 | 144 | 28.0% | Moderate filter (144 fails: 128 <=14:15, 16 >14:15) |
| #7 | WC3_VWAP_ALIGNMENT | 199 | 1 | 99.5% | Moderate filter (1 fails: 1 <=14:15, 0 >14:15) |
| #8 | WC4_SECTOR_STRENGTH | 200 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #9 | CG_WEIGHTED_CONFIDENCE | 59 | 141 | 29.5% | Moderate filter (141 fails: 126 <=14:15, 15 >14:15) |
| #10 | Sizing & Risk Gate | 198 | 2 | 99.0% | Moderate filter (2 fails: 0 <=14:15, 2 >14:15) |

## 2. Market Regime Dissection — Engine Ne Market Ko 'Kya Samjha' Aur 'Kyun Samjha'

### Box A: Engine Ka Current Formula / Approach (`engine/regime.py` + `config.yaml`)

1. **ADX(14) on 5m NIFTY:** Agar `ADX < 20` ho → Weak Trend / Choppy Vote #1.
2. **Session Mean & Crosses(12):** Typical Price `(H+L+C)/3` ka expanding mean from `09:15`. Last 12 bars me close `>= 4` baar Session Mean cross kare → Choppy Vote #2.
3. **Universe Breadth (Adv/Dec vs PDC):** Agar `0.80 <= Breadth <= 1.25` ho → Choppy Vote #3 (`>1.0` Bullish, `<1.0` Bearish).
4. **Decision Rule:** Agar `>= 2` Choppy Votes lage → `Raw = CHOPPY`. Warna agar `NIFTY Close > Session Mean & Breadth > 1.0` → `Raw = TREND_UP`; agar `NIFTY Close < Session Mean & Breadth < 1.0` → `Raw = TREND_DOWN`; warna (dono disagree karein) → `Raw = CHOPPY`.
5. **2-Bar Confirmation:** Active Regime tabhi badalta hai jab naya Raw Regime lagatar `2` consecutive 5m bars (`confirm_bars=2`) par aaye.

### Box B: Real Data Se Nikle Key Approach Insights (Baad Me Tune Karne Ke Liye)

- 1. Low-ADX Trend Calls: Is period me 8/31 scans me ADX(14) < 20 tha, fir bhi engine ne market ko TREND mana (kyunki Crosses < 4 aur Breadth 0.80-1.25 ke bahar tha, so sirf 1/3 choppy vote laga).
- 2. Raw vs Active (2-Bar Delay): 0/31 scans me Raw Regime Active Regime se alag tha (None).
- 3. 'Else' Branch CHOPPY Triggers: 1/31 scans me Choppy Votes < 2 hone ke bawajood Raw=CHOPPY aaya kyunki NIFTY Close Session Mean ke doosri taraf gaya jabki Breadth alag side thi (15:30).
- 4. Note on Missing Bar Gaps: Jahan 5m bar par 0 stocks ARMED the (ya regime CHOPPY tha), wahan S3 me alag signal-scan JSON save nahi hota (isliye activity feed me unka summary dikhta hai, aur last bar hamesha save hota hai).

| Time | NIFTY% | ADX14 | SessMean | Cross | Breadth (A/D) | Kya Samjha | Kyun Samjha (Exact Inputs & Rule) |
| :---: | ---: | ---: | ---: | :---: | :---: | :--- | :--- |
| 11:40 | -0.52% | 18.84 | 25187.4 | 1 | 0.340 (18/53) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25187.44) & Breadth 0.34 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=18.84<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 11:45 | -0.55% | 19.41 | 25186.7 | 1 | 0.340 (18/53) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25186.66) & Breadth 0.34 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=19.41<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 11:50 | -0.59% | 20.45 | 25185.5 | 1 | 0.340 (18/53) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25185.53) & Breadth 0.34 < 1.0 -> Raw=TREND_DOWN. |
| 11:55 | -0.61% | 21.42 | 25184.4 | 1 | 0.291 (16/55) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25184.42) & Breadth 0.291 < 1.0 -> Raw=TREND_DOWN. |
| 12:00 | -0.60% | 22.68 | 25183.2 | 0 | 0.321 (17/53) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25183.17) & Breadth 0.321 < 1.0 -> Raw=TREND_DOWN. |
| 12:05 | -0.65% | 23.03 | 25182.0 | 0 | 0.315 (17/54) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25181.95) & Breadth 0.315 < 1.0 -> Raw=TREND_DOWN. |
| 12:10 | -0.72% | 24.04 | 25180.2 | 0 | 0.224 (13/58) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25180.24) & Breadth 0.224 < 1.0 -> Raw=TREND_DOWN. |
| 12:15 | -0.80% | 25.44 | 25178.1 | 0 | 0.203 (12/59) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25178.13) & Breadth 0.203 < 1.0 -> Raw=TREND_DOWN. |
| 12:20 | -0.85% | 27.14 | 25175.7 | 0 | 0.164 (10/61) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25175.69) & Breadth 0.164 < 1.0 -> Raw=TREND_DOWN. |
| 12:25 | -0.78% | 27.93 | 25173.6 | 0 | 0.164 (10/61) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25173.63) & Breadth 0.164 < 1.0 -> Raw=TREND_DOWN. |
| 12:30 | -0.74% | 27.91 | 25172.0 | 0 | 0.145 (9/62) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25171.97) & Breadth 0.145 < 1.0 -> Raw=TREND_DOWN. |
| 12:35 | -0.75% | 27.89 | 25170.5 | 0 | 0.145 (9/62) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25170.46) & Breadth 0.145 < 1.0 -> Raw=TREND_DOWN. |
| 12:40 | -0.71% | 27.11 | 25169.2 | 0 | 0.186 (11/59) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25169.23) & Breadth 0.186 < 1.0 -> Raw=TREND_DOWN. |
| 12:45 | -0.75% | 26.39 | 25167.9 | 0 | 0.164 (10/61) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25167.94) & Breadth 0.164 < 1.0 -> Raw=TREND_DOWN. |
| 12:50 | -0.80% | 26.25 | 25166.4 | 0 | 0.167 (10/60) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25166.41) & Breadth 0.167 < 1.0 -> Raw=TREND_DOWN. |
| 12:55 | -0.76% | 25.88 | 25165.0 | 0 | 0.167 (10/60) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25165.03) & Breadth 0.167 < 1.0 -> Raw=TREND_DOWN. |
| 13:00 | -0.74% | 25.25 | 25163.9 | 0 | 0.186 (11/59) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25163.86) & Breadth 0.186 < 1.0 -> Raw=TREND_DOWN. |
| 13:05 | -0.72% | 24.68 | 25162.8 | 0 | 0.186 (11/59) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25162.77) & Breadth 0.186 < 1.0 -> Raw=TREND_DOWN. |
| 13:10 | -0.74% | 23.86 | 25161.7 | 0 | 0.203 (12/59) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25161.73) & Breadth 0.203 < 1.0 -> Raw=TREND_DOWN. |
| 13:15 | -0.73% | 22.97 | 25160.8 | 0 | 0.250 (14/56) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25160.78) & Breadth 0.25 < 1.0 -> Raw=TREND_DOWN. |
| 13:20 | -0.66% | 21.40 | 25160.1 | 0 | 0.224 (13/58) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25160.08) & Breadth 0.224 < 1.0 -> Raw=TREND_DOWN. |
| 13:25 | -0.69% | 20.07 | 25159.5 | 0 | 0.246 (14/57) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25159.45) & Breadth 0.246 < 1.0 -> Raw=TREND_DOWN. |
| 13:30 | -0.71% | 18.75 | 25158.8 | 0 | 0.246 (14/57) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25158.75) & Breadth 0.246 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=18.75<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 13:35 | -0.74% | 18.30 | 25157.9 | 0 | 0.183 (11/60) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25157.88) & Breadth 0.183 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=18.3<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 14:05 | -0.88% | 18.60 | 25151.8 | 0 | 0.109 (7/64) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25151.76) & Breadth 0.109 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=18.6<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 14:10 | -0.86% | 19.05 | 25150.5 | 0 | 0.127 (8/63) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25150.55) & Breadth 0.127 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=19.05<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 14:15 | -0.89% | 19.09 | 25149.3 | 0 | 0.109 (7/64) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25149.35) & Breadth 0.109 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=19.09<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 14:20 | -0.90% | 19.38 | 25148.1 | 0 | 0.109 (7/64) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25148.1) & Breadth 0.109 < 1.0 -> Raw=TREND_DOWN. [Note: ADX=19.38<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 14:25 | -0.90% | 20.40 | 25146.8 | 0 | 0.109 (7/64) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25146.79) & Breadth 0.109 < 1.0 -> Raw=TREND_DOWN. |
| 14:30 | -0.84% | 20.05 | 25145.8 | 0 | 0.127 (8/63) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25145.78) & Breadth 0.127 < 1.0 -> Raw=TREND_DOWN. |
| 15:30 | -0.61% | 22.19 | 25141.6 | 1 | 0.148 (9/61) | Active: CHOPPY<br>(Raw: CHOPPY) | Choppy 0/3 (<2), par NIFTY Close bounced above SessMean 25141.61 while Breadth 0.148 < 1.0 -> 'else' branch se Raw=CHOPPY. |

## 3. Sector Rotation Dissection — Engine Ne Sectors Ko 'Kya Samjha' Aur 'Kyun Samjha'

> `Sector Return % = median(member return vs PDC)` | `RS % = Sector Return % - NIFTY %` | `RS >= +0.25% = STRONG`, `RS <= -0.25% = WEAK`.

| Sector (Eligible) | STRONG Scans | WEAK Scans | NEUTRAL Scans | RS % Range (Period) | Avg RS % |
| :--- | ---: | ---: | ---: | :---: | ---: |
| FMCG | 30 | 0 | 1 | +0.14% to +0.82% | +0.60% |
| IT | 27 | 0 | 4 | -0.02% to +0.60% | +0.38% |
| Pharma | 15 | 1 | 15 | -0.56% to +0.77% | +0.31% |
| PSU Bank | 15 | 5 | 11 | -0.33% to +0.58% | +0.13% |
| Metal | 0 | 5 | 26 | -0.39% to +0.14% | -0.07% |
| Energy | 1 | 6 | 24 | -0.65% to +0.27% | -0.09% |
| Realty | 0 | 18 | 13 | -1.02% to +0.12% | -0.39% |
| Pvt Bank | 0 | 31 | 0 | -0.63% to -0.28% | -0.42% |
| Auto | 0 | 31 | 0 | -1.33% to -0.71% | -0.85% |

### Sector Snapshot @ 11:40 IST | Regime: `TREND_DOWN` | NIFTY: `-0.52%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | Pharma | 7 | +0.18% | +0.70% | STRONG | Rank #1 & RS +0.70% >= +0.25% (Ret +0.18% vs NIFTY -0.52%) -> STRONG (LONG allowed) |
| #2 | IT | 9 | -0.04% | +0.48% | STRONG | Rank #2 & RS +0.48% >= +0.25% (Ret -0.04% vs NIFTY -0.52%) -> STRONG (LONG allowed) |
| #3 | FMCG | 10 | -0.19% | +0.33% | STRONG | Rank #3 & RS +0.33% >= +0.25% (Ret -0.19% vs NIFTY -0.52%) -> STRONG (LONG allowed) |
| #4 | Energy | 9 | -0.25% | +0.27% | STRONG | Rank #4 & RS +0.27% >= +0.25% (Ret -0.25% vs NIFTY -0.52%) -> STRONG (LONG allowed) |
| #5 | Realty | 6 | -0.40% | +0.12% | NEUTRAL | Rank #5, RS +0.12% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | Metal | 9 | -0.72% | -0.20% | NEUTRAL | Rank #6, RS -0.20% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #7 | PSU Bank | 7 | -0.81% | -0.29% | WEAK | Rank #7 & RS -0.29% <= -0.25% (Ret -0.81% vs NIFTY -0.52%) -> WEAK (SHORT allowed) |
| #8 | Pvt Bank | 9 | -0.88% | -0.36% | WEAK | Rank #8 & RS -0.36% <= -0.25% (Ret -0.88% vs NIFTY -0.52%) -> WEAK (SHORT allowed) |
| #9 | Auto | 5 | -1.31% | -0.79% | WEAK | Rank #9 & RS -0.79% <= -0.25% (Ret -1.31% vs NIFTY -0.52%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 12:55 IST | Regime: `TREND_DOWN` | NIFTY: `-0.76%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | FMCG | 10 | -0.06% | +0.70% | STRONG | Rank #1 & RS +0.70% >= +0.25% (Ret -0.06% vs NIFTY -0.76%) -> STRONG (LONG allowed) |
| #2 | IT | 9 | -0.28% | +0.48% | STRONG | Rank #2 & RS +0.48% >= +0.25% (Ret -0.28% vs NIFTY -0.76%) -> STRONG (LONG allowed) |
| #3 | PSU Bank | 7 | -0.38% | +0.38% | STRONG | Rank #3 & RS +0.38% >= +0.25% (Ret -0.38% vs NIFTY -0.76%) -> STRONG (LONG allowed) |
| #4 | Pharma | 7 | -0.57% | +0.19% | NEUTRAL | Rank #4, RS +0.19% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | Metal | 9 | -0.67% | +0.09% | NEUTRAL | Rank #5, RS +0.09% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | Energy | 9 | -0.79% | -0.03% | NEUTRAL | Rank #6, RS -0.03% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #7 | Realty | 6 | -1.10% | -0.34% | WEAK | Rank #7 & RS -0.34% <= -0.25% (Ret -1.10% vs NIFTY -0.76%) -> WEAK (SHORT allowed) |
| #8 | Pvt Bank | 9 | -1.22% | -0.46% | WEAK | Rank #8 & RS -0.46% <= -0.25% (Ret -1.22% vs NIFTY -0.76%) -> WEAK (SHORT allowed) |
| #9 | Auto | 5 | -1.59% | -0.83% | WEAK | Rank #9 & RS -0.83% <= -0.25% (Ret -1.59% vs NIFTY -0.76%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 15:30 IST | Regime: `CHOPPY` | NIFTY: `-0.61%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | FMCG | 10 | -0.47% | +0.14% | NEUTRAL | Rank #1, RS +0.14% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #2 | IT | 9 | -0.63% | -0.02% | NEUTRAL | Rank #2, RS -0.02% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #3 | PSU Bank | 7 | -0.68% | -0.07% | NEUTRAL | Rank #3, RS -0.07% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #4 | Metal | 9 | -0.70% | -0.09% | NEUTRAL | Rank #4, RS -0.09% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | Pvt Bank | 9 | -0.89% | -0.28% | WEAK | Rank #5 & RS -0.28% <= -0.25% (Ret -0.89% vs NIFTY -0.61%) -> WEAK (SHORT allowed) |
| #6 | Pharma | 7 | -1.17% | -0.56% | WEAK | Rank #6 & RS -0.56% <= -0.25% (Ret -1.17% vs NIFTY -0.61%) -> WEAK (SHORT allowed) |
| #7 | Energy | 9 | -1.21% | -0.60% | WEAK | Rank #7 & RS -0.60% <= -0.25% (Ret -1.21% vs NIFTY -0.61%) -> WEAK (SHORT allowed) |
| #8 | Realty | 6 | -1.34% | -0.73% | WEAK | Rank #8 & RS -0.73% <= -0.25% (Ret -1.34% vs NIFTY -0.61%) -> WEAK (SHORT allowed) |
| #9 | Auto | 5 | -1.94% | -1.33% | WEAK | Rank #9 & RS -1.33% <= -0.25% (Ret -1.94% vs NIFTY -0.61%) -> WEAK (SHORT allowed) |

## 4. Scanner Funnel & Complete 71-Stock Dissection ('Kya Samjha' & 'Kyun Samjha')

> Showing full 71-stock dissection for closing scan @ 15:30 IST.

- **Funnel @ 15:30:** Universe `104` -> Kept `71` (Dropped `33`) -> Outside Window `71` -> Sector Filtered `0` -> Far (>0.5 ATR) `0` -> Outside Top-15 `0` -> Shortlisted `0` -> Armed `0` -> Evaluated `0` (`0` Passed)
- **Most Frequently ARMED Stocks (31 Scans):** M&M (30x), TMPV (26x), ASHOKLEY (25x), FEDERALBNK (24x), ICICIBANK (23x), MOTHERSON (18x), RBLBANK (16x), AXISBANK (5x), BHARATFORG (5x), ADANIGREEN (5x), HINDALCO (5x), JINDALSTEL (5x)
- **Most Frequently SHORTLISTED (Near Arm) Stocks:** BANDHANBNK (30x), HDFCBANK (30x), AXISBANK (25x), KOTAKBANK (24x), BHARATFORG (21x), RBLBANK (14x), MOTHERSON (12x), ICICIBANK (7x), BANKBARODA (5x), CANBK (5x), FEDERALBNK (5x), GAIL (5x)

| Try# | Symbol (Sector) | Stage (Kya) | Levels (Rs.) | Kyun Samjha (Why Taken / Why Not Taken) + Min Condition |
| :---: | :--- | :---: | :--- | :--- |
| #1 | ADANIENT<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 2688.00<br>PDH: 2758.0<br>PDL: 2721.2<br>ATR: 73.95 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #2 | ADANIGREEN<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1403.00<br>PDH: 1426.3<br>PDL: 1407.9<br>ATR: 42.38 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #3 | ASHOKLEY<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 169.20<br>PDH: 175.93<br>PDL: 172.41<br>ATR: 5.8 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #4 | AUBANK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 967.00<br>PDH: 981.8<br>PDL: 950.9<br>ATR: 28.34 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #5 | AUROPHARMA<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1823.20<br>PDH: 1821.1<br>PDL: 1786.4<br>ATR: 41.03 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #6 | AXISBANK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1331.00<br>PDH: 1354.0<br>PDL: 1334.0<br>ATR: 26.66 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #7 | BANDHANBNK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 172.88<br>PDH: 178.36<br>PDL: 172.0<br>ATR: 6.07 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #8 | BANKBARODA<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 273.84<br>PDH: 276.85<br>PDL: 272.87<br>ATR: 6.74 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #9 | BANKINDIA<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 154.10<br>PDH: 151.95<br>PDL: 149.23<br>ATR: 4.52 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #10 | BHARATFORG<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1750.50<br>PDH: 1794.4<br>PDL: 1741.0<br>ATR: 50.0 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #11 | BIOCON<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 364.05<br>PDH: 372.15<br>PDL: 365.1<br>ATR: 8.8 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #12 | BPCL<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 302.00<br>PDH: 316.25<br>PDL: 309.95<br>ATR: 7.46 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #13 | BRITANNIA<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 4750.50<br>PDH: 4845.0<br>PDL: 4783.3<br>ATR: 115.25 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #14 | CANBK<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 130.91<br>PDH: 133.25<br>PDL: 131.12<br>ATR: 3.33 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #15 | CIPLA<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1391.80<br>PDH: 1417.4<br>PDL: 1399.5<br>ATR: 25.59 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #16 | COALINDIA<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 403.50<br>PDH: 406.0<br>PDL: 402.7<br>ATR: 8.38 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #17 | COFORGE<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 2028.00<br>PDH: 2039.0<br>PDL: 1984.1<br>ATR: 63.3 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #18 | COLPAL<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1714.00<br>PDH: 1757.7<br>PDL: 1721.4<br>ATR: 46.76 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #19 | DABUR<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 380.50<br>PDH: 386.65<br>PDL: 380.4<br>ATR: 9.09 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #20 | DLF<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 758.75<br>PDH: 770.05<br>PDL: 740.4<br>ATR: 17.62 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #21 | DRREDDY<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1380.00<br>PDH: 1388.0<br>PDL: 1372.2<br>ATR: 26.04 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #22 | FEDERALBNK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 360.95<br>PDH: 365.7<br>PDL: 360.6<br>ATR: 8.6 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #23 | GAIL<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 188.00<br>PDH: 189.32<br>PDL: 186.77<br>ATR: 3.86 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #24 | GODREJCP<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 870.75<br>PDH: 884.2<br>PDL: 870.15<br>ATR: 23.16 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #25 | GODREJPROP<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1854.90<br>PDH: 1880.9<br>PDL: 1794.9<br>ATR: 56.68 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #26 | HCLTECH<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1378.00<br>PDH: 1399.0<br>PDL: 1372.5<br>ATR: 35.85 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #27 | HDFCBANK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 804.00<br>PDH: 813.3<br>PDL: 799.0<br>ATR: 16.45 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #28 | HINDALCO<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 943.60<br>PDH: 970.65<br>PDL: 953.7<br>ATR: 25.5 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #29 | HINDUNILVR<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1992.90<br>PDH: 2010.5<br>PDL: 1969.0<br>ATR: 42.84 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #30 | ICICIBANK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1583.60<br>PDH: 1591.9<br>PDL: 1572.4<br>ATR: 29.87 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #31 | INDIANB<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 932.85<br>PDH: 948.4<br>PDL: 933.5<br>ATR: 22.19 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #32 | INDUSINDBK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 914.40<br>PDH: 931.35<br>PDL: 900.25<br>ATR: 24.74 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #33 | INFY<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1141.50<br>PDH: 1154.8<br>PDL: 1135.0<br>ATR: 32.72 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #34 | IOC<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 144.04<br>PDH: 148.05<br>PDL: 145.05<br>ATR: 3.27 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #35 | ITC<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 285.00<br>PDH: 290.25<br>PDL: 283.75<br>ATR: 6.66 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #36 | JINDALSTEL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1157.80<br>PDH: 1171.7<br>PDL: 1156.8<br>ATR: 28.93 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #37 | JSWSTEEL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1348.00<br>PDH: 1366.0<br>PDL: 1347.9<br>ATR: 29.31 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #38 | KOTAKBANK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 488.55<br>PDH: 494.0<br>PDL: 484.6<br>ATR: 10.22 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #39 | LODHA<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1220.00<br>PDH: 1227.8<br>PDL: 1174.4<br>ATR: 42.75 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #40 | LTM<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 4256.40<br>PDH: 4308.4<br>PDL: 4178.4<br>ATR: 132.83 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #41 | LTTS<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 4240.00<br>PDH: 4316.6<br>PDL: 4208.6<br>ATR: 126.81 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #42 | LUPIN<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1980.30<br>PDH: 2030.8<br>PDL: 2006.0<br>ATR: 40.75 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #43 | M&M<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 3333.00<br>PDH: 3429.2<br>PDL: 3368.5<br>ATR: 88.99 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #44 | MARICO<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 900.00<br>PDH: 913.9<br>PDL: 897.9<br>ATR: 19.41 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #45 | MOTHERSON<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 164.80<br>PDH: 169.36<br>PDL: 164.9<br>ATR: 5.84 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #46 | MPHASIS<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 2455.00<br>PDH: 2415.6<br>PDL: 2369.0<br>ATR: 83.55 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #47 | NATIONALUM<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 330.00<br>PDH: 334.7<br>PDL: 324.8<br>ATR: 10.99 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #48 | NESTLEIND<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1263.20<br>PDH: 1280.4<br>PDL: 1260.3<br>ATR: 31.98 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #49 | NTPC<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 319.10<br>PDH: 327.05<br>PDL: 321.9<br>ATR: 6.92 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #50 | OBEROIRLTY<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1797.60<br>PDH: 1833.6<br>PDL: 1743.7<br>ATR: 48.43 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #51 | ONGC<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 225.00<br>PDH: 227.71<br>PDL: 224.05<br>ATR: 4.32 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #52 | PHOENIXLTD<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 2255.00<br>PDH: 2292.0<br>PDL: 2164.0<br>ATR: 67.3 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #53 | PNB<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 142.81<br>PDH: 143.79<br>PDL: 137.76<br>ATR: 4.32 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #54 | POWERGRID<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 257.45<br>PDH: 264.5<br>PDL: 258.55<br>ATR: 6.17 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #55 | PRESTIGE<br>(Realty: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1650.00<br>PDH: 1695.0<br>PDL: 1601.6<br>ATR: 52.37 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #56 | RBLBANK<br>(Pvt Bank: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 385.75<br>PDH: 394.25<br>PDL: 384.6<br>ATR: 10.45 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #57 | RELIANCE<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1339.70<br>PDH: 1342.3<br>PDL: 1331.2<br>ATR: 28.1 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #58 | SAIL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 176.20<br>PDH: 181.2<br>PDL: 175.92<br>ATR: 5.89 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #59 | SBIN<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1080.00<br>PDH: 1089.0<br>PDL: 1059.85<br>ATR: 23.78 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #60 | SUNPHARMA<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 1880.00<br>PDH: 1895.9<br>PDL: 1874.4<br>ATR: 41.35 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #61 | TATACONSUM<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1079.00<br>PDH: 1096.2<br>PDL: 1077.4<br>ATR: 24.17 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #62 | TATAPOWER<br>(Energy: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 348.00<br>PDH: 367.4<br>PDL: 355.2<br>ATR: 8.54 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #63 | TATASTEEL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 186.68<br>PDH: 190.49<br>PDL: 187.65<br>ATR: 4.75 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #64 | TCS<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 2407.50<br>PDH: 2472.0<br>PDL: 2422.5<br>ATR: 61.55 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #65 | TECHM<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1764.00<br>PDH: 1790.0<br>PDL: 1762.2<br>ATR: 43.58 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #66 | TMPV<br>(Auto: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 287.40<br>PDH: 301.65<br>PDL: 293.65<br>ATR: 9.11 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #67 | TORNTPHARM<br>(Pharma: WEAK) | OUTSIDE_ENTRY_WINDOW | LTP: 4670.00<br>PDH: 4765.0<br>PDL: 4660.0<br>ATR: 94.04 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #68 | UBL<br>(FMCG: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 1214.30<br>PDH: 1235.0<br>PDL: 1213.2<br>ATR: 39.07 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #69 | UNIONBANK<br>(PSU Bank: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 203.00<br>PDH: 204.4<br>PDL: 199.8<br>ATR: 4.78 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #70 | VEDL<br>(Metal: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 259.68<br>PDH: 264.29<br>PDL: 259.13<br>ATR: 7.27 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |
| #71 | WIPRO<br>(IT: NEUTRAL) | OUTSIDE_ENTRY_WINDOW | LTP: 194.60<br>PDH: 197.37<br>PDL: 194.49<br>ATR: 4.73 | Bar time 15:30 entry window (09:30-14:30 IST) ke bahar hai, isliye new entries band hain.<br>[Min Cond: Market Regime TREND_UP ya TREND_DOWN hona zaroori hai (abhi CHOPPY hai).] |

## 5. Complete Chronological Signal-by-Signal Dissection (All 200 Signals)

### [1/200] 11:40-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_11:40_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.293.20 | SL - | Target - | 1-Bar Slot Vol 2.43x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.30)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.84 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=293.20, trigger=293.56 (PDL=293.65), day_high=295.50, chase=0.45/0.30 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.30 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.79 (0.20%), target=292.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:40, cap=50000, open_pos=0/3, qty=170, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.43x (15d_median=56981) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=293.20, vwap=294.02 (aligned_diff=+0.279%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.79% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [2/200] 11:40-RBLBANK-#2 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_11:40_RBLBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.383.90 | SL - | Target - | 1-Bar Slot Vol 1.93x | Day RVOL 0.51x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.41) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.84 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=383.90, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.70/0.41 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.41 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.41) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.67 (0.20%), target=382.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:40, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.02x (15d_median=11298) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.51x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=383.90, vwap=384.59 (aligned_diff=+0.179%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [3/200] 11:40-ASHOKLEY-#3 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:40_ASHOKLEY_SHORT_#3  |  Micro S3 File: scans/2026-11-13/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.67 | SL - | Target - | 1-Bar Slot Vol 0.83x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.74 exceeds 0.50*ATR (0.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.83x (15d median=118921) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.84 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.67, trigger=172.36 (PDL=172.41), day_high=173.09, chase=1.74/0.18 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.18 | Extended chase: PDL-close 1.74 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=171.01 (0.20%), target=169.99, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:40, cap=50000, open_pos=0/3, qty=292, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.83x (15d_median=118921) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.83x (15d median=118921) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.67, vwap=170.99 (aligned_diff=+0.187%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.79% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [4/200] 11:40-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_11:40_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3354.50 | SL - | Target - | 1-Bar Slot Vol 0.66x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 14.00 exceeds 0.50*ATR (3.63) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=20273) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.84 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3354.50, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=14.00/3.63 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.63 | Extended chase: PDL-close 14.00 exceeds 0.50*ATR (3.63) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3361.21 (0.20%), target=3341.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:40, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.71x (15d_median=20273) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=20273) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3354.50, vwap=3355.99 (aligned_diff=+0.044%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.79% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [5/200] 11:40-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_11:40_FEDERALBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-13/11-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.60 | SL - | Target - | 1-Bar Slot Vol 0.54x | Day RVOL 0.45x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=55088) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.84 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.60, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.00/0.34 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.34 | Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.32 (0.20%), target=358.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:40, cap=50000, open_pos=0/3, qty=139, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.54x (15d_median=55088) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=55088) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.45x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.60, vwap=360.90 (aligned_diff=+0.360%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [6/200] 11:45-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_11:45_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/11-45_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.293.00 | SL - | Target - | 1-Bar Slot Vol 0.62x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.29) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=32)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=293.00, trigger=293.56 (PDL=293.65), day_high=295.50, chase=0.65/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.59 (0.20%), target=291.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:45, cap=50000, open_pos=0/3, qty=170, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.25x (15d_median=74006) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=293.00, vwap=294.00 (aligned_diff=+0.340%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [7/200] 11:45-RBLBANK-#2 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_11:45_RBLBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/11-45_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.30 | SL - | Target - | 1-Bar Slot Vol 0.64x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 4/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=21807) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=384.30, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.30/0.40 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.40 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=385.07 (0.20%), target=382.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:45, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.82x (15d_median=21807) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=21807) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.30, vwap=384.58 (aligned_diff=+0.073%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [8/200] 11:45-M&M-#3 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:45_M&M_SHORT_#3  |  Micro S3 File: scans/2026-11-13/11-45_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3353.70 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 14.80 exceeds 0.50*ATR (3.47) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=19406) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3353.70, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=14.80/3.47 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.47 | Extended chase: PDL-close 14.80 exceeds 0.50*ATR (3.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3360.41 (0.20%), target=3340.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:45, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.61x (15d_median=19406) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=19406) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3353.70, vwap=3355.96 (aligned_diff=+0.067%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [9/200] 11:45-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_11:45_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/11-45_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.67 | SL - | Target - | 1-Bar Slot Vol 0.39x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.74 exceeds 0.50*ATR (0.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=130412) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.67, trigger=172.36 (PDL=172.41), day_high=173.09, chase=1.74/0.18 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.18 | Extended chase: PDL-close 1.74 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=171.01 (0.20%), target=169.99, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:45, cap=50000, open_pos=0/3, qty=292, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.58x (15d_median=130412) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=130412) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.67, vwap=170.98 (aligned_diff=+0.181%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [10/200] 11:45-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:45_FEDERALBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-13/11-45_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.90 | SL - | Target - | 1-Bar Slot Vol 0.4x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=48075) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.41 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.90, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.70/0.34 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.34 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.62 (0.20%), target=358.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:45, cap=50000, open_pos=0/3, qty=138, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.51x (15d_median=48075) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=48075) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.90, vwap=360.89 (aligned_diff=+0.274%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [11/200] 11:50-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_11:50_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/11-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.90 | SL - | Target - | 1-Bar Slot Vol 0.78x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.28) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=59948) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.90, trigger=293.56 (PDL=293.65), day_high=295.50, chase=0.75/0.28 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.28 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.49 (0.20%), target=291.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=170, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=59948) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=59948) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.90, vwap=293.99 (aligned_diff=+0.371%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [12/200] 11:50-RBLBANK-#2 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:50_RBLBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/11-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.15 | SL - | Target - | 1-Bar Slot Vol 0.54x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.39) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=16114) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=384.15, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.45/0.39 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.39 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.39) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.92 (0.20%), target=382.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=16114) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=16114) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.15, vwap=384.58 (aligned_diff=+0.112%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.40% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [13/200] 11:50-ASHOKLEY-#3 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_11:50_ASHOKLEY_SHORT_#3  |  Micro S3 File: scans/2026-11-13/11-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.51 | SL - | Target - | 1-Bar Slot Vol 0.5x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.90 exceeds 0.50*ATR (0.17) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.50x (15d median=103079) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.51, trigger=172.36 (PDL=172.41), day_high=173.09, chase=1.90/0.17 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.17 | Extended chase: PDL-close 1.90 exceeds 0.50*ATR (0.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.85 (0.20%), target=169.83, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.50x (15d_median=103079) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.50x (15d median=103079) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.51, vwap=170.98 (aligned_diff=+0.275%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [14/200] 11:50-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:50_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/11-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3350.90 | SL - | Target - | 1-Bar Slot Vol 0.62x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 17.60 exceeds 0.50*ATR (3.37) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=27640) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3350.90, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=17.60/3.37 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.37 | Extended chase: PDL-close 17.60 exceeds 0.50*ATR (3.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3357.60 (0.20%), target=3337.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.62x (15d_median=27640) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=27640) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3350.90, vwap=3355.87 (aligned_diff=+0.148%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [15/200] 11:50-MOTHERSON-#5 (MOTHERSON | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_11:50_MOTHERSON_SHORT_#5  |  Micro S3 File: scans/2026-11-13/11-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.67 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.23 exceeds 0.50*ATR (0.17) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.56x (15d median=164418) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.67, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.23/0.17 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.17 | Extended chase: PDL-close 0.23 exceeds 0.50*ATR (0.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=165.00 (0.20%), target=164.01, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=303, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.56x (15d_median=164418) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.56x (15d median=164418) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.67, vwap=165.65 (aligned_diff=+0.592%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [16/200] 11:50-FEDERALBNK-#6 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:50_FEDERALBNK_SHORT_#6  |  Micro S3 File: scans/2026-11-13/11-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.50 | SL - | Target - | 1-Bar Slot Vol 0.19x | Day RVOL 0.43x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.33) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.25x (15d median=60856) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.50, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.10/0.33 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.33 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.22 (0.20%), target=358.06, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:50, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.25x (15d_median=60856) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.25x (15d median=60856) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.43x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.50, vwap=360.87 (aligned_diff=+0.380%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.40% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [17/200] 11:55-INDIANB-#1 (INDIANB | PSU Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_11:55_INDIANB_SHORT_#1  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.933.05 | SL - | Target - | 1-Bar Slot Vol 1.11x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=12692) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=933.05, trigger=933.22 (PDL=933.50), day_high=941.70, chase=0.45/0.87 | close<=933.22 (PDL-0.03%), day_high>=933.22, chase<=0.87 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=934.92 (0.20%), target=929.31, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:55, cap=50000, open_pos=0/3, qty=53, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.11x (15d_median=12692) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=12692) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=933.05, vwap=936.07 (aligned_diff=+0.323%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.31% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [18/200] 11:55-RBLBANK-#2 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:55_RBLBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.20 | SL - | Target - | 1-Bar Slot Vol 1.25x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.40 exceeds 0.50*ATR (0.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 1 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.25x (15d median=17974) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=384.20, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.40/0.38 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.38 | Extended chase: PDL-close 0.40 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.97 (0.20%), target=382.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 1 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.25x (15d_median=17974) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.25x (15d median=17974) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.20, vwap=384.57 (aligned_diff=+0.096%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [19/200] 11:55-TMPV-#3 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_11:55_TMPV_SHORT_#3  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.40 | SL - | Target - | 1-Bar Slot Vol 2.4x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.29) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=32)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.40, trigger=293.56 (PDL=293.65), day_high=295.50, chase=1.25/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=293.20 (0.27%), target=290.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=170, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.40x (15d_median=57330) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.40, vwap=293.93 (aligned_diff=+0.521%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [20/200] 11:55-MOTHERSON-#4 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:55_MOTHERSON_SHORT_#4  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.61 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.29 exceeds 0.50*ATR (0.17) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=125208) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.61, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.29/0.17 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.17 | Extended chase: PDL-close 0.29 exceeds 0.50*ATR (0.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.94 (0.20%), target=163.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.47x (15d_median=125208) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=125208) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.61, vwap=165.64 (aligned_diff=+0.622%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [21/200] 11:55-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:55_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3348.20 | SL - | Target - | 1-Bar Slot Vol 0.93x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 20.30 exceeds 0.50*ATR (3.33) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=18954) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3348.20, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=20.30/3.33 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.33 | Extended chase: PDL-close 20.30 exceeds 0.50*ATR (3.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3354.90 (0.20%), target=3334.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.93x (15d_median=18954) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=18954) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3348.20, vwap=3355.74 (aligned_diff=+0.225%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [22/200] 11:55-ASHOKLEY-#6 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:55_ASHOKLEY_SHORT_#6  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.35 | SL - | Target - | 1-Bar Slot Vol 0.94x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.06 exceeds 0.50*ATR (0.18) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=99616) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.35, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.06/0.18 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.18 | Extended chase: PDL-close 2.06 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.77 (0.25%), target=169.51, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.94x (15d_median=99616) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=99616) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.35, vwap=170.97 (aligned_diff=+0.363%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [23/200] 11:55-FEDERALBNK-#7 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_11:55_FEDERALBNK_SHORT_#7  |  Micro S3 File: scans/2026-11-13/11-55_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.20 | SL - | Target - | 1-Bar Slot Vol 0.32x | Day RVOL 0.43x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.32) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=45336) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.20, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.40/0.32 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.32 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.92 (0.20%), target=357.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=32) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.32x (15d_median=45336) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=45336) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.43x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.20, vwap=360.86 (aligned_diff=+0.460%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [24/200] 12:00-INDIANB-#1 (INDIANB | PSU Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:00_INDIANB_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.932.95 | SL - | Target - | 1-Bar Slot Vol 0.94x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 4/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INDIANB suppressed for 3 more bar(s) (unlock_bar=35) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.19x (15d median=9710) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=932.95, trigger=933.22 (PDL=933.50), day_high=941.70, chase=0.55/0.87 | close<=933.22 (PDL-0.03%), day_high>=933.22, chase<=0.87 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=934.82 (0.20%), target=929.21, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=53, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INDIANB suppressed for 3 more bar(s) (unlock_bar=35) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.19x (15d_median=9710) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.19x (15d median=9710) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=932.95, vwap=935.99 (aligned_diff=+0.325%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [25/200] 12:00-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_12:00_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.95 | SL - | Target - | 1-Bar Slot Vol 2.46x | Day RVOL 0.88x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.70 exceeds 0.50*ATR (0.30)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.95, trigger=293.56 (PDL=293.65), day_high=295.50, chase=1.70/0.30 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.30 | Extended chase: PDL-close 1.70 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=292.55 (0.21%), target=290.75, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=171, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.46x (15d_median=81138) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.88x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.95, vwap=293.82 (aligned_diff=+0.636%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [26/200] 12:00-RBLBANK-#3 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:00_RBLBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.15 | SL - | Target - | 1-Bar Slot Vol 0.64x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.37) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.95x (15d median=17702) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=384.15, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.45/0.37 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.37 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.92 (0.20%), target=382.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.95x (15d_median=17702) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.95x (15d median=17702) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.15, vwap=384.56 (aligned_diff=+0.107%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [27/200] 12:00-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:00_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.30 | SL - | Target - | 1-Bar Slot Vol 0.73x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.11 exceeds 0.50*ATR (0.17) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.79x (15d median=110156) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.30, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.11/0.17 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.17 | Extended chase: PDL-close 2.11 exceeds 0.50*ATR (0.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.64 (0.20%), target=169.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=293, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.79x (15d_median=110156) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.79x (15d median=110156) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.30, vwap=170.97 (aligned_diff=+0.392%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [28/200] 12:00-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:00_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3349.40 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 19.10 exceeds 0.50*ATR (3.24) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=33426) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3349.40, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=19.10/3.24 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.24 | Extended chase: PDL-close 19.10 exceeds 0.50*ATR (3.24) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3356.10 (0.20%), target=3336.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.52x (15d_median=33426) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=33426) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3349.40, vwap=3355.60 (aligned_diff=+0.185%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [29/200] 12:00-MOTHERSON-#6 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:00_MOTHERSON_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.54 | SL - | Target - | 1-Bar Slot Vol 0.78x | Day RVOL 0.51x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.36 exceeds 0.50*ATR (0.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 2 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=67400) with Day RVOL 0.51x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.54, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.36/0.16 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.16 | Extended chase: PDL-close 0.36 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.87 (0.20%), target=163.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=67400) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=67400) with Day RVOL 0.51x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.51x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.54, vwap=165.63 (aligned_diff=+0.658%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [30/200] 12:00-FEDERALBNK-#7 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:00_FEDERALBNK_SHORT_#7  |  Micro S3 File: scans/2026-11-13/12-00_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.20 | SL - | Target - | 1-Bar Slot Vol 1.26x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.26x (15d median=51046) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.20, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.40/0.32 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.32 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.92 (0.20%), target=357.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=139, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.26x (15d_median=51046) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.26x (15d median=51046) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.20, vwap=360.77 (aligned_diff=+0.435%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [31/200] 12:05-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:05_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.10 | SL - | Target - | 1-Bar Slot Vol 0.7x | Day RVOL 0.88x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.29) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=36)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.03 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.10, trigger=293.56 (PDL=293.65), day_high=295.50, chase=1.55/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=292.68 (0.20%), target=290.94, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.62x (15d_median=78298) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.88x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.10, vwap=293.79 (aligned_diff=+0.575%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.81% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [32/200] 12:05-MOTHERSON-#2 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:05_MOTHERSON_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.48 | SL - | Target - | 1-Bar Slot Vol 0.55x | Day RVOL 0.51x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.42 exceeds 0.50*ATR (0.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=101342) with Day RVOL 0.51x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.03 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.48, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.42/0.16 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.16 | Extended chase: PDL-close 0.42 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.81 (0.20%), target=163.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.55x (15d_median=101342) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=101342) with Day RVOL 0.51x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.51x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.48, vwap=165.62 (aligned_diff=+0.688%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.81% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [33/200] 12:05-M&M-#3 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:05_M&M_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3349.50 | SL - | Target - | 1-Bar Slot Vol 0.5x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 19.00 exceeds 0.50*ATR (3.13) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=31925) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.03 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3349.50, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=19.00/3.13 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.13 | Extended chase: PDL-close 19.00 exceeds 0.50*ATR (3.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3356.20 (0.20%), target=3336.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.52x (15d_median=31925) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=31925) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3349.50, vwap=3355.50 (aligned_diff=+0.179%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.81% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [34/200] 12:05-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:05_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.36 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.05 exceeds 0.50*ATR (0.17) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=119985) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.03 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.36, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.05/0.17 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.17 | Extended chase: PDL-close 2.05 exceeds 0.50*ATR (0.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.70 (0.20%), target=169.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=119985) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=119985) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.36, vwap=170.96 (aligned_diff=+0.351%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.81% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [35/200] 12:05-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:05_FEDERALBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.358.95 | SL - | Target - | 1-Bar Slot Vol 1.14x | Day RVOL 0.45x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.32) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.21x (15d median=50496) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.03 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=358.95, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.65/0.32 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.32 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.67 (0.20%), target=357.51, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.21x (15d_median=50496) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.21x (15d median=50496) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.45x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=358.95, vwap=360.70 (aligned_diff=+0.485%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [36/200] 12:10-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:10_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-10_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.383.90 | SL - | Target - | 1-Bar Slot Vol 1.09x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.09x (15d median=19711) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.04 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=383.90, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.70/0.38 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.38 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.85 (0.25%), target=382.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.09x (15d_median=19711) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.09x (15d median=19711) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=383.90, vwap=384.55 (aligned_diff=+0.169%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [37/200] 12:10-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:10_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-10_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.80 | SL - | Target - | 1-Bar Slot Vol 1.77x | Day RVOL 0.89x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.29) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=36)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.04 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.80, trigger=293.56 (PDL=293.65), day_high=295.50, chase=1.85/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=292.38 (0.20%), target=290.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.77x (15d_median=60806) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.89x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.80, vwap=293.73 (aligned_diff=+0.657%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [38/200] 12:10-MOTHERSON-#3 (MOTHERSON | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:10_MOTHERSON_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-10_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.45 | SL - | Target - | 1-Bar Slot Vol 0.36x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.15) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=232880) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.04 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.45, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.45/0.15 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.15 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.78 (0.20%), target=163.79, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=304, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=232880) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=232880) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.45, vwap=165.60 (aligned_diff=+0.694%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [39/200] 12:10-FEDERALBNK-#4 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:10_FEDERALBNK_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-10_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.360.00 | SL - | Target - | 1-Bar Slot Vol 1.48x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.60 exceeds 0.50*ATR (0.36) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.48x (15d median=69658) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.04 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=360.00, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.60/0.36 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.36 | Extended chase: PDL-close 0.60 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.72 (0.20%), target=358.56, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=138, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.48x (15d_median=69658) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.48x (15d median=69658) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=360.00, vwap=360.64 (aligned_diff=+0.177%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [40/200] 12:10-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:10_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-10_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3347.30 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 21.20 exceeds 0.50*ATR (3.07) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=16544) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.04 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3347.30, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=21.20/3.07 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=3.07 | Extended chase: PDL-close 21.20 exceeds 0.50*ATR (3.07) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=3353.99 (0.20%), target=3333.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=16544) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=16544) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3347.30, vwap=3355.40 (aligned_diff=+0.241%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [41/200] 12:10-ASHOKLEY-#6 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:10_ASHOKLEY_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-10_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.20 | SL - | Target - | 1-Bar Slot Vol 1.22x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.21 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.22x (15d median=99538) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.04 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.20, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.21/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.21 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.54 (0.20%), target=169.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.22x (15d_median=99538) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.22x (15d median=99538) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.20, vwap=170.95 (aligned_diff=+0.439%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [42/200] 12:15-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:15_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.383.45 | SL - | Target - | 1-Bar Slot Vol 0.9x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 1 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.90x (15d median=24851) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=383.45, trigger=384.48 (PDL=384.60), day_high=386.95, chase=1.15/0.38 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.38 | Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.22 (0.20%), target=381.91, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 1 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.90x (15d_median=24851) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.90x (15d median=24851) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=383.45, vwap=384.52 (aligned_diff=+0.278%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.53% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [43/200] 12:15-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:15_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.40 | SL - | Target - | 1-Bar Slot Vol 1.63x | Day RVOL 0.9x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.25 exceeds 0.50*ATR (0.29) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=36)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.40, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.25/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 2.25 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.98 (0.20%), target=290.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.63x (15d_median=74992) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.90x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.40, vwap=293.66 (aligned_diff=+0.770%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [44/200] 12:15-ICICIBANK-#3 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:15_ICICIBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1568.80 | SL - | Target - | 1-Bar Slot Vol 1.7x | Day RVOL 0.51x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.03) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1568.80, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=3.60/1.03 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.03 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.03) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1573.20 (0.28%), target=1560.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.70x (15d_median=121949) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.51x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1568.80, vwap=1578.94 (aligned_diff=+0.642%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.53% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [45/200] 12:15-AXISBANK-#4 (AXISBANK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:15_AXISBANK_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1332.60 | SL - | Target - | 1-Bar Slot Vol 1.27x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (1.12) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1332.60 vs VWAP=1331.81 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1332.60, trigger=1333.60 (PDL=1334.00), day_high=1337.20, chase=1.40/1.12 | close<=1333.60 (PDL-0.03%), day_high>=1333.60, chase<=1.12 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (1.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1335.27 (0.20%), target=1327.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=37, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.60x (15d_median=49258) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1332.60, vwap=1331.81 (aligned_diff=-0.059%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1332.60 vs VWAP=1331.81 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.53% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [46/200] 12:15-MOTHERSON-#5 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:15_MOTHERSON_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.31 | SL - | Target - | 1-Bar Slot Vol 1.16x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.59 exceeds 0.50*ATR (0.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.16x (15d median=101574) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.31, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.59/0.15 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.15 | Extended chase: PDL-close 0.59 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.64 (0.20%), target=163.65, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=304, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.16x (15d_median=101574) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.16x (15d median=101574) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.31, vwap=165.57 (aligned_diff=+0.761%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [47/200] 12:15-M&M-#6 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:15_M&M_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3345.50 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.00 exceeds 0.50*ATR (2.97) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=27851) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3345.50, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=23.00/2.97 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.97 | Extended chase: PDL-close 23.00 exceeds 0.50*ATR (2.97) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3352.19 (0.20%), target=3332.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.63x (15d_median=27851) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=27851) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3345.50, vwap=3355.21 (aligned_diff=+0.289%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [48/200] 12:15-ASHOKLEY-#7 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:15_ASHOKLEY_SHORT_#7  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.169.96 | SL - | Target - | 1-Bar Slot Vol 1.45x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.45 exceeds 0.50*ATR (0.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.45x (15d median=147467) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=169.96, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.45/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.45 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.30 (0.20%), target=169.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=294, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.45x (15d_median=147467) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.45x (15d median=147467) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=169.96, vwap=170.93 (aligned_diff=+0.567%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [49/200] 12:15-FEDERALBNK-#8 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:15_FEDERALBNK_SHORT_#8  |  Micro S3 File: scans/2026-11-13/12-15_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.20 | SL - | Target - | 1-Bar Slot Vol 0.98x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.37) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.44x (15d median=54733) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.44 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.20, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.40/0.37 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.37 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.25 (0.29%), target=357.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.44x (15d_median=54733) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.44x (15d median=54733) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.20, vwap=360.60 (aligned_diff=+0.388%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.53% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [50/200] 12:20-KOTAKBANK-#1 (KOTAKBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:20_KOTAKBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.484.25 | SL - | Target - | 1-Bar Slot Vol 0.4x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.40x (15d median=303355) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=484.25, trigger=484.45 (PDL=484.60), day_high=489.85, chase=0.35/0.52 | close<=484.45 (PDL-0.03%), day_high>=484.45, chase<=0.52 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=485.40 (0.24%), target=481.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=103, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.40x (15d_median=303355) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.40x (15d median=303355) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=484.25, vwap=486.65 (aligned_diff=+0.493%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [51/200] 12:20-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:20_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.00 | SL - | Target - | 1-Bar Slot Vol 2.85x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.65 exceeds 0.50*ATR (0.29) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.00, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.65/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 2.65 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.58 (0.20%), target=289.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=171, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.85x (15d_median=70055) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.00, vwap=293.53 (aligned_diff=+0.862%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [52/200] 12:20-RBLBANK-#3 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:20_RBLBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.382.65 | SL - | Target - | 1-Bar Slot Vol 2.74x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.95 exceeds 0.50*ATR (0.41) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=382.65, trigger=384.48 (PDL=384.60), day_high=386.95, chase=1.95/0.41 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.41 | Extended chase: PDL-close 1.95 exceeds 0.50*ATR (0.41) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=383.45 (0.21%), target=381.05, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.74x (15d_median=14996) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=382.65, vwap=384.44 (aligned_diff=+0.466%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [53/200] 12:20-ICICIBANK-#4 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:20_ICICIBANK_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1568.70 | SL - | Target - | 1-Bar Slot Vol 2.25x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.70 exceeds 0.50*ATR (1.02) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=39) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1568.70, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=3.70/1.02 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.02 | Extended chase: PDL-close 3.70 exceeds 0.50*ATR (1.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1571.84 (0.20%), target=1562.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.25x (15d_median=96107) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1568.70, vwap=1578.42 (aligned_diff=+0.616%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [54/200] 12:20-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:20_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.169.92 | SL - | Target - | 1-Bar Slot Vol 0.54x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.49 exceeds 0.50*ATR (0.16) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=143996) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=169.92, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.49/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.49 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.26 (0.20%), target=169.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=294, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.01x (15d_median=143996) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=143996) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=169.92, vwap=170.92 (aligned_diff=+0.585%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [55/200] 12:20-M&M-#6 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:20_M&M_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3340.60 | SL - | Target - | 1-Bar Slot Vol 0.62x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 27.90 exceeds 0.50*ATR (2.95) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=31724) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3340.60, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=27.90/2.95 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.95 | Extended chase: PDL-close 27.90 exceeds 0.50*ATR (2.95) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3347.28 (0.20%), target=3327.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.62x (15d_median=31724) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=31724) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3340.60, vwap=3354.95 (aligned_diff=+0.428%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [56/200] 12:20-MOTHERSON-#7 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:20_MOTHERSON_SHORT_#7  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.39 | SL - | Target - | 1-Bar Slot Vol 0.9x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.51 exceeds 0.50*ATR (0.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.19x (15d median=80322) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.39, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.51/0.15 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.15 | Extended chase: PDL-close 0.51 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.72 (0.20%), target=163.73, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=304, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.19x (15d_median=80322) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.19x (15d median=80322) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.39, vwap=165.55 (aligned_diff=+0.701%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [57/200] 12:20-AXISBANK-#8 (AXISBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:20_AXISBANK_SHORT_#8  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1331.80 | SL - | Target - | 1-Bar Slot Vol 1.46x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.20 exceeds 0.50*ATR (1.09) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AXISBANK suppressed for 3 more bar(s) (unlock_bar=39)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1331.80, trigger=1333.60 (PDL=1334.00), day_high=1337.20, chase=2.20/1.09 | close<=1333.60 (PDL-0.03%), day_high>=1333.60, chase<=1.09 | Extended chase: PDL-close 2.20 exceeds 0.50*ATR (1.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1334.46 (0.20%), target=1326.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=37, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AXISBANK suppressed for 3 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.60x (15d_median=35852) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1331.80, vwap=1331.81 (aligned_diff=+0.001%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [58/200] 12:20-FEDERALBNK-#9 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:20_FEDERALBNK_SHORT_#9  |  Micro S3 File: scans/2026-11-13/12-20_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.358.55 | SL - | Target - | 1-Bar Slot Vol 1.56x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.05 exceeds 0.50*ATR (0.38) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.14 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=358.55, trigger=360.49 (PDL=360.60), day_high=362.35, chase=2.05/0.38 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.38 | Extended chase: PDL-close 2.05 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.27 (0.20%), target=357.11, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=139, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.56x (15d_median=46088) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=358.55, vwap=360.51 (aligned_diff=+0.544%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [59/200] 12:25-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:25_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.383.50 | SL - | Target - | 1-Bar Slot Vol 1.64x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.42) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=40) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=383.50, trigger=384.48 (PDL=384.60), day_high=386.95, chase=1.10/0.42 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.42 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.27 (0.20%), target=381.96, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.16x (15d_median=15340) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=383.50, vwap=384.41 (aligned_diff=+0.237%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [60/200] 12:25-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:25_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.45 | SL - | Target - | 1-Bar Slot Vol 2.94x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.20 exceeds 0.50*ATR (0.30) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=40)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.45, trigger=293.56 (PDL=293.65), day_high=295.50, chase=3.20/0.30 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.30 | Extended chase: PDL-close 3.20 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=291.40 (0.33%), target=288.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=172, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.68x (15d_median=45194) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.45, vwap=293.44 (aligned_diff=+1.019%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [61/200] 12:25-ICICIBANK-#3 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:25_ICICIBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.60 | SL - | Target - | 1-Bar Slot Vol 1.8x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.80 exceeds 0.50*ATR (1.01) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=39) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.60, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.80/1.01 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.01 | Extended chase: PDL-close 4.80 exceeds 0.50*ATR (1.01) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1570.74 (0.20%), target=1561.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.80x (15d_median=121005) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.60, vwap=1577.93 (aligned_diff=+0.655%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [62/200] 12:25-MOTHERSON-#4 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:25_MOTHERSON_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.65 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.25 exceeds 0.50*ATR (0.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=109963) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.65, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.25/0.16 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.16 | Extended chase: PDL-close 0.25 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.98 (0.20%), target=163.99, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=109963) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=109963) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.65, vwap=165.54 (aligned_diff=+0.538%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [63/200] 12:25-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:25_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.169.98 | SL - | Target - | 1-Bar Slot Vol 0.6x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.43 exceeds 0.50*ATR (0.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=97092) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=169.98, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.43/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.43 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.32 (0.20%), target=169.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=294, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=97092) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=97092) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=169.98, vwap=170.91 (aligned_diff=+0.544%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [64/200] 12:25-M&M-#6 (M&M | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:25_M&M_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3341.80 | SL - | Target - | 1-Bar Slot Vol 0.93x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 26.70 exceeds 0.50*ATR (2.94) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=22158) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3341.80, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=26.70/2.94 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.94 | Extended chase: PDL-close 26.70 exceeds 0.50*ATR (2.94) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=3348.48 (0.20%), target=3328.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.93x (15d_median=22158) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=22158) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3341.80, vwap=3354.65 (aligned_diff=+0.383%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [65/200] 12:25-FEDERALBNK-#7 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:25_FEDERALBNK_SHORT_#7  |  Micro S3 File: scans/2026-11-13/12-25_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.358.85 | SL - | Target - | 1-Bar Slot Vol 0.96x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.39) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=69594) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.93 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=358.85, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.75/0.39 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.39 | Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.39) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.57 (0.20%), target=357.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.00x (15d_median=69594) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=69594) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=358.85, vwap=360.45 (aligned_diff=+0.444%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [66/200] 12:30-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:30_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.10 | SL - | Target - | 1-Bar Slot Vol 0.64x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.42) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=30170) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=384.10, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.50/0.42 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.42 | Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.87 (0.20%), target=382.56, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.74x (15d_median=30170) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=30170) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.10, vwap=384.40 (aligned_diff=+0.078%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.52% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [67/200] 12:30-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:30_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1569.20 | SL - | Target - | 1-Bar Slot Vol 0.74x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=39) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.15x (15d median=139684) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1569.20, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=3.20/1.04 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.04 | Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1572.34 (0.20%), target=1562.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.15x (15d_median=139684) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.15x (15d median=139684) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1569.20, vwap=1577.73 (aligned_diff=+0.541%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.52% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [68/200] 12:30-TMPV-#3 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:30_TMPV_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.70 | SL - | Target - | 1-Bar Slot Vol 4.12x | Day RVOL 1.0x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.95 exceeds 0.50*ATR (0.32) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=40)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.70, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.95/0.32 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.32 | Extended chase: PDL-close 2.95 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.28 (0.20%), target=289.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.12x (15d_median=60480) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.00x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.70, vwap=293.26 (aligned_diff=+0.873%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [69/200] 12:30-MOTHERSON-#4 (MOTHERSON | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:30_MOTHERSON_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.75 | SL - | Target - | 1-Bar Slot Vol 0.39x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=160456) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=164.75, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.15/0.15 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.15 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=165.08 (0.20%), target=164.09, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=303, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.39x (15d_median=160456) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=160456) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.75, vwap=165.53 (aligned_diff=+0.471%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [70/200] 12:30-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:30_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3344.40 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 24.10 exceeds 0.50*ATR (2.91) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=25560) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3344.40, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=24.10/2.91 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.91 | Extended chase: PDL-close 24.10 exceeds 0.50*ATR (2.91) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3351.09 (0.20%), target=3331.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=25560) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=25560) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3344.40, vwap=3354.48 (aligned_diff=+0.300%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [71/200] 12:30-ASHOKLEY-#6 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:30_ASHOKLEY_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.09 | SL - | Target - | 1-Bar Slot Vol 1.04x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.32 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=77685) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.09, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.32/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.32 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.43 (0.20%), target=169.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.04x (15d_median=77685) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=77685) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.09, vwap=170.90 (aligned_diff=+0.474%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [72/200] 12:30-FEDERALBNK-#7 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:30_FEDERALBNK_SHORT_#7  |  Micro S3 File: scans/2026-11-13/12-30_Scan_71Stocks_7Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.10 | SL - | Target - | 1-Bar Slot Vol 0.87x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=58300) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.91 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.10, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.50/0.38 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.38 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.82 (0.20%), target=357.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.01x (15d_median=58300) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=58300) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.10, vwap=360.40 (aligned_diff=+0.361%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.52% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [73/200] 12:35-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:35_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.15 | SL - | Target - | 1-Bar Slot Vol 1.1x | Day RVOL 0.99x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.32) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=40)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.15, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.50/0.32 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.32 | Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.73 (0.20%), target=289.99, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.51x (15d_median=63508) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.99x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.15, vwap=293.22 (aligned_diff=+0.706%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [74/200] 12:35-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:35_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.30 | SL - | Target - | 1-Bar Slot Vol 0.93x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.10 exceeds 0.50*ATR (1.06) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=126160) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.30, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.10/1.06 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.06 | Extended chase: PDL-close 5.10 exceeds 0.50*ATR (1.06) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.43 (0.20%), target=1561.04, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:35, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.93x (15d_median=126160) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=126160) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.30, vwap=1577.48 (aligned_diff=+0.645%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.41% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [75/200] 12:35-MOTHERSON-#3 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:35_MOTHERSON_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.70 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.20 exceeds 0.50*ATR (0.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=134930) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.70, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.20/0.15 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.15 | Extended chase: PDL-close 0.20 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=165.03 (0.20%), target=164.04, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=134930) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=134930) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.70, vwap=165.53 (aligned_diff=+0.501%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [76/200] 12:35-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:35_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.20 | SL - | Target - | 1-Bar Slot Vol 0.81x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.21 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=87522) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.20, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.21/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.21 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.54 (0.20%), target=169.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.87x (15d_median=87522) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=87522) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.20, vwap=170.89 (aligned_diff=+0.404%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [77/200] 12:35-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:35_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3344.00 | SL - | Target - | 1-Bar Slot Vol 0.86x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 24.50 exceeds 0.50*ATR (2.87) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=25390) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3344.00, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=24.50/2.87 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.87 | Extended chase: PDL-close 24.50 exceeds 0.50*ATR (2.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3350.69 (0.20%), target=3330.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=25390) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=25390) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3344.00, vwap=3354.25 (aligned_diff=+0.306%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [78/200] 12:35-FEDERALBNK-#6 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:35_FEDERALBNK_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.20 | SL - | Target - | 1-Bar Slot Vol 0.3x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.65x (15d median=50906) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.20, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.40/0.38 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.38 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.92 (0.20%), target=357.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.65x (15d_median=50906) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.65x (15d median=50906) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.20, vwap=360.39 (aligned_diff=+0.330%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.41% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [79/200] 12:40-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:40_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.15 | SL - | Target - | 1-Bar Slot Vol 1.13x | Day RVOL 0.99x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.31) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.13x (15d median=61888) with Day RVOL 0.99x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.11 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.15, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.50/0.31 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.31 | Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.73 (0.20%), target=289.99, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:40, cap=50000, open_pos=0/3, qty=171, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.13x (15d_median=61888) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.13x (15d median=61888) with Day RVOL 0.99x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.99x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.15, vwap=293.19 (aligned_diff=+0.696%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [80/200] 12:40-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:40_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.10 | SL - | Target - | 1-Bar Slot Vol 1.83x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.30 exceeds 0.50*ATR (1.07) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=43) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.11 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.10, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.30/1.07 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.07 | Extended chase: PDL-close 5.30 exceeds 0.50*ATR (1.07) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.23 (0.20%), target=1560.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.83x (15d_median=81120) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.10, vwap=1577.18 (aligned_diff=+0.639%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [81/200] 12:40-FEDERALBNK-#3 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:40_FEDERALBNK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.85 | SL - | Target - | 1-Bar Slot Vol 0.45x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=50804) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.11 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.85, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.75/0.38 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.38 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.57 (0.20%), target=358.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:40, cap=50000, open_pos=0/3, qty=138, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.45x (15d_median=50804) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=50804) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.85, vwap=360.38 (aligned_diff=+0.147%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [82/200] 12:40-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:40_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3348.20 | SL - | Target - | 1-Bar Slot Vol 0.5x | Day RVOL 0.57x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 20.30 exceeds 0.50*ATR (2.88) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.64x (15d median=27447) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.11 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3348.20, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=20.30/2.88 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.88 | Extended chase: PDL-close 20.30 exceeds 0.50*ATR (2.88) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3354.90 (0.20%), target=3334.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:40, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.64x (15d_median=27447) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.64x (15d median=27447) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.57x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3348.20, vwap=3354.15 (aligned_diff=+0.177%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [83/200] 12:40-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:40_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-40_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.28 | SL - | Target - | 1-Bar Slot Vol 0.6x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.13 exceeds 0.50*ATR (0.15) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.60x (15d median=136978) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.11 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.28, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.13/0.15 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.15 | Extended chase: PDL-close 2.13 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.62 (0.20%), target=169.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:40, cap=50000, open_pos=0/3, qty=293, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.60x (15d_median=136978) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.60x (15d median=136978) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.28, vwap=170.89 (aligned_diff=+0.357%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [84/200] 12:45-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:45_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-45_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.40 | SL - | Target - | 1-Bar Slot Vol 0.34x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=18931) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=384.40, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.20/0.39 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.39 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=385.17 (0.20%), target=382.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:45, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.80x (15d_median=18931) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=18931) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.40, vwap=384.41 (aligned_diff=+0.003%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [85/200] 12:45-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_12:45_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-45_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.80 | SL - | Target - | 1-Bar Slot Vol 1.39x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.60 exceeds 0.50*ATR (1.09) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=43) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.80, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.60/1.09 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.09 | Extended chase: PDL-close 4.60 exceeds 0.50*ATR (1.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1570.94 (0.20%), target=1561.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.55x (15d_median=87172) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.80, vwap=1576.95 (aligned_diff=+0.580%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [86/200] 12:45-TMPV-#3 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_12:45_TMPV_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-45_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.50 | SL - | Target - | 1-Bar Slot Vol 1.21x | Day RVOL 0.99x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.15 exceeds 0.50*ATR (0.32) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=44)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.50, trigger=293.56 (PDL=293.65), day_high=295.50, chase=3.15/0.32 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.32 | Extended chase: PDL-close 3.15 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=291.35 (0.29%), target=288.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=172, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.26x (15d_median=53386) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.99x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.50, vwap=293.15 (aligned_diff=+0.904%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [87/200] 12:45-FEDERALBNK-#4 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:45_FEDERALBNK_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-45_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.90 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.37) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.67x (15d median=41398) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.90, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.70/0.37 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.37 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.62 (0.20%), target=358.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=138, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.67x (15d_median=41398) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.67x (15d median=41398) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.90, vwap=360.37 (aligned_diff=+0.130%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [88/200] 12:45-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:45_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-45_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.11 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.30 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=130500) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.11, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.30/0.16 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.16 | Extended chase: PDL-close 2.30 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.45 (0.20%), target=169.43, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.62x (15d_median=130500) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.62x (15d median=130500) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.11, vwap=170.88 (aligned_diff=+0.451%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [89/200] 12:45-M&M-#6 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:45_M&M_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-45_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3343.00 | SL - | Target - | 1-Bar Slot Vol 1.09x | Day RVOL 0.57x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 25.50 exceeds 0.50*ATR (2.92) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.09x (15d median=18612) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.39 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3343.00, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=25.50/2.92 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.92 | Extended chase: PDL-close 25.50 exceeds 0.50*ATR (2.92) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3349.70 (0.20%), target=3329.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.09x (15d_median=18612) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.09x (15d median=18612) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.57x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3343.00, vwap=3353.97 (aligned_diff=+0.327%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [90/200] 12:50-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:50_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.15 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.39) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=45) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=19616) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=384.15, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.45/0.39 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.39 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.39) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.92 (0.20%), target=382.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:50, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=45) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.51x (15d_median=19616) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=19616) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.15, vwap=384.40 (aligned_diff=+0.065%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [91/200] 12:50-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:50_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.55 | SL - | Target - | 1-Bar Slot Vol 0.78x | Day RVOL 0.98x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.10 exceeds 0.50*ATR (0.31) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=71444) with Day RVOL 0.98x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.55, trigger=293.56 (PDL=293.65), day_high=295.50, chase=3.10/0.31 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.31 | Extended chase: PDL-close 3.10 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.13 (0.20%), target=289.39, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:50, cap=50000, open_pos=0/3, qty=172, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.84x (15d_median=71444) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=71444) with Day RVOL 0.98x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.98x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.55, vwap=293.12 (aligned_diff=+0.877%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [92/200] 12:50-ICICIBANK-#3 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_12:50_ICICIBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.00 | SL - | Target - | 1-Bar Slot Vol 0.86x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.40 exceeds 0.50*ATR (1.09) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=43) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=110986) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.00, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.40/1.09 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.09 | Extended chase: PDL-close 5.40 exceeds 0.50*ATR (1.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.13 (0.20%), target=1560.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:50, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.98x (15d_median=110986) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=110986) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.00, vwap=1576.78 (aligned_diff=+0.620%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [93/200] 12:50-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:50_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.03 | SL - | Target - | 1-Bar Slot Vol 0.2x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.38 exceeds 0.50*ATR (0.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=126826) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.03, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.38/0.15 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.15 | Extended chase: PDL-close 2.38 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.37 (0.20%), target=169.35, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:50, cap=50000, open_pos=0/3, qty=294, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.41x (15d_median=126826) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=126826) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.03, vwap=170.88 (aligned_diff=+0.497%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [94/200] 12:50-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:50_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3343.20 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.57x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 25.30 exceeds 0.50*ATR (2.86) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=25979) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3343.20, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=25.30/2.86 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.86 | Extended chase: PDL-close 25.30 exceeds 0.50*ATR (2.86) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3349.89 (0.20%), target=3329.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:50, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.66x (15d_median=25979) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=25979) with Day RVOL 0.57x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.57x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.57x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3343.20, vwap=3353.84 (aligned_diff=+0.317%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [95/200] 12:50-FEDERALBNK-#6 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:50_FEDERALBNK_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.80 | SL - | Target - | 1-Bar Slot Vol 0.32x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.80 exceeds 0.50*ATR (0.36) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=61136) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=26.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.80, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.80/0.36 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.36 | Extended chase: PDL-close 0.80 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.52 (0.20%), target=358.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:50, cap=50000, open_pos=0/3, qty=138, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.39x (15d_median=61136) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=61136) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.80, vwap=360.37 (aligned_diff=+0.158%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [96/200] 12:55-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_12:55_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/12-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.25 | SL - | Target - | 1-Bar Slot Vol 1.06x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 4/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=45) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=28054) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=384.25, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.35/0.39 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.39 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=385.02 (0.20%), target=382.71, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:55, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 2 more bar(s) (unlock_bar=45) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.06x (15d_median=28054) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=28054) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.25, vwap=384.40 (aligned_diff=+0.039%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [97/200] 12:55-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:55_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/12-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.80 | SL - | Target - | 1-Bar Slot Vol 0.8x | Day RVOL 0.97x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.85 exceeds 0.50*ATR (0.30) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=81008) with Day RVOL 0.97x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.80, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.85/0.30 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.30 | Extended chase: PDL-close 2.85 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.38 (0.20%), target=289.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:55, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.80x (15d_median=81008) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=81008) with Day RVOL 0.97x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.97x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.80, vwap=293.09 (aligned_diff=+0.781%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [98/200] 12:55-ICICIBANK-#3 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:55_ICICIBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/12-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.50 | SL - | Target - | 1-Bar Slot Vol 0.97x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.97x (15d median=116949) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.50, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.90/1.11 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.11 | Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.63 (0.20%), target=1561.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:55, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.97x (15d_median=116949) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.97x (15d median=116949) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.50, vwap=1576.58 (aligned_diff=+0.576%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [99/200] 12:55-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:55_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/12-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3345.10 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.40 exceeds 0.50*ATR (2.87) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=25936) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3345.10, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=23.40/2.87 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.87 | Extended chase: PDL-close 23.40 exceeds 0.50*ATR (2.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3351.79 (0.20%), target=3331.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:55, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=25936) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=25936) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3345.10, vwap=3353.77 (aligned_diff=+0.259%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [100/200] 12:55-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:55_FEDERALBNK_SHORT_#5  |  Micro S3 File: scans/2026-11-13/12-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.65 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.95 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=74072) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.65, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.95/0.34 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.34 | Extended chase: PDL-close 0.95 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.37 (0.20%), target=358.21, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:55, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.27x (15d_median=74072) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=74072) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.65, vwap=360.36 (aligned_diff=+0.197%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [101/200] 12:55-ASHOKLEY-#6 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_12:55_ASHOKLEY_SHORT_#6  |  Micro S3 File: scans/2026-11-13/12-55_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.07 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.34 exceeds 0.50*ATR (0.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=152804) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.07, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.34/0.15 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.15 | Extended chase: PDL-close 2.34 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.41 (0.20%), target=169.39, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:55, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.26x (15d_median=152804) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=152804) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.07, vwap=170.87 (aligned_diff=+0.468%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.83% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [102/200] 13:00-ICICIBANK-#1 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:00_ICICIBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.50 | SL - | Target - | 1-Bar Slot Vol 0.79x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.08) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=47) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=118728) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.50, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.90/1.08 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.08 | Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.08) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.63 (0.20%), target=1561.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:00, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=47) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.87x (15d_median=118728) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=118728) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.50, vwap=1576.42 (aligned_diff=+0.566%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [103/200] 13:00-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_13:00_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.85 | SL - | Target - | 1-Bar Slot Vol 1.0x | Day RVOL 0.97x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.80 exceeds 0.50*ATR (0.29) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=65034) with Day RVOL 0.97x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.85, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.80/0.29 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.29 | Extended chase: PDL-close 2.80 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.43 (0.20%), target=289.69, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=171, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.00x (15d_median=65034) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=65034) with Day RVOL 0.97x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.97x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.85, vwap=293.06 (aligned_diff=+0.754%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [104/200] 13:00-FEDERALBNK-#3 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_13:00_FEDERALBNK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.360.35 | SL - | Target - | 1-Bar Slot Vol 1.13x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 4/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.13x (15d median=37904) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=360.35, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.25/0.35 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.35 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=361.07 (0.20%), target=358.91, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=138, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.13x (15d_median=37904) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.13x (15d median=37904) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=360.35, vwap=360.36 (aligned_diff=+0.003%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [105/200] 13:00-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_13:00_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3345.20 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 23.30 exceeds 0.50*ATR (2.80) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=17254) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3345.20, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=23.30/2.80 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.80 | Extended chase: PDL-close 23.30 exceeds 0.50*ATR (2.80) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3351.89 (0.20%), target=3331.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=17254) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=17254) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3345.20, vwap=3353.71 (aligned_diff=+0.254%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [106/200] 13:00-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:00_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/13-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.15 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.26 exceeds 0.50*ATR (0.15) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=128319) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.25 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.15, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.26/0.15 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.15 | Extended chase: PDL-close 2.26 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.49 (0.20%), target=169.47, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=293, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.53x (15d_median=128319) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=128319) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.15, vwap=170.87 (aligned_diff=+0.421%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [107/200] 13:05-ICICIBANK-#1 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:05_ICICIBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.90 | SL - | Target - | 1-Bar Slot Vol 0.73x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.07) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=47) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=124541) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.90, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.50/1.07 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.07 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.07) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1571.04 (0.20%), target=1561.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=47) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.74x (15d_median=124541) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.74x (15d median=124541) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.90, vwap=1576.27 (aligned_diff=+0.531%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [108/200] 13:05-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:05_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.80 | SL - | Target - | 1-Bar Slot Vol 0.77x | Day RVOL 0.96x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.85 exceeds 0.50*ATR (0.28) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=70872) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.80, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.85/0.28 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.28 | Extended chase: PDL-close 2.85 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.38 (0.20%), target=289.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=70872) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=70872) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.96x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.80, vwap=293.03 (aligned_diff=+0.761%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [109/200] 13:05-FEDERALBNK-#3 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:05_FEDERALBNK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.360.35 | SL - | Target - | 1-Bar Slot Vol 0.23x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 5/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=52133) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=360.35, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.25/0.34 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.34 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=361.07 (0.20%), target=358.91, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=138, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.52x (15d_median=52133) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=52133) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=360.35, vwap=360.36 (aligned_diff=+0.003%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [110/200] 13:05-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:05_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3348.70 | SL - | Target - | 1-Bar Slot Vol 0.37x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 19.80 exceeds 0.50*ATR (2.75) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=31452) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3348.70, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=19.80/2.75 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.75 | Extended chase: PDL-close 19.80 exceeds 0.50*ATR (2.75) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3355.40 (0.20%), target=3335.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=31452) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=31452) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3348.70, vwap=3353.64 (aligned_diff=+0.147%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [111/200] 13:05-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:05_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/13-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.15 | SL - | Target - | 1-Bar Slot Vol 0.33x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.26 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=224029) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.68 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.15, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.26/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 2.26 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.49 (0.20%), target=169.47, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.33x (15d_median=224029) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=224029) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.15, vwap=170.86 (aligned_diff=+0.416%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [112/200] 13:10-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:10_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-10_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.15 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.96x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.27) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=69841) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.15, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.50/0.27 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.27 | Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.73 (0.20%), target=289.99, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=69841) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=69841) with Day RVOL 0.96x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.96x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.15, vwap=293.01 (aligned_diff=+0.635%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [113/200] 13:10-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:10_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-10_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1566.80 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.60 exceeds 0.50*ATR (1.04) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=47) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.65x (15d median=116227) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1566.80, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.60/1.04 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.04 | Extended chase: PDL-close 5.60 exceeds 0.50*ATR (1.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1569.93 (0.20%), target=1560.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=47) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.65x (15d_median=116227) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.65x (15d median=116227) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1566.80, vwap=1576.17 (aligned_diff=+0.594%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.35% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [114/200] 13:10-M&M-#3 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:10_M&M_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-10_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3348.10 | SL - | Target - | 1-Bar Slot Vol 0.37x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 20.40 exceeds 0.50*ATR (2.64) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=25820) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3348.10, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=20.40/2.64 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.64 | Extended chase: PDL-close 20.40 exceeds 0.50*ATR (2.64) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3354.80 (0.20%), target=3334.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.41x (15d_median=25820) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=25820) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3348.10, vwap=3353.59 (aligned_diff=+0.164%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [115/200] 13:10-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:10_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-10_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.03 | SL - | Target - | 1-Bar Slot Vol 0.09x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.38 exceeds 0.50*ATR (0.14) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.17x (15d median=297294) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.86 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.03, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.38/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 2.38 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.37 (0.20%), target=169.35, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=294, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.17x (15d_median=297294) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.17x (15d median=297294) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.03, vwap=170.86 (aligned_diff=+0.486%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [116/200] 13:15-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_13:15_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-15_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.30 | SL - | Target - | 1-Bar Slot Vol 2.53x | Day RVOL 0.97x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.30) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.30, trigger=293.56 (PDL=293.65), day_high=295.50, chase=1.35/0.30 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.30 | Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=292.88 (0.20%), target=291.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.53x (15d_median=56246) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.97x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.30, vwap=292.97 (aligned_diff=+0.229%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [117/200] 13:15-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:15_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-15_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1566.90 | SL - | Target - | 1-Bar Slot Vol 0.73x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.50 exceeds 0.50*ATR (1.01) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.73x (15d median=190318) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1566.90, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.50/1.01 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.01 | Extended chase: PDL-close 5.50 exceeds 0.50*ATR (1.01) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.03 (0.20%), target=1560.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:15, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.73x (15d_median=190318) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.73x (15d median=190318) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1566.90, vwap=1575.95 (aligned_diff=+0.574%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.31% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [118/200] 13:15-M&M-#3 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:15_M&M_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-15_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3349.10 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 19.40 exceeds 0.50*ATR (2.57) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=32861) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3349.10, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=19.40/2.57 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.57 | Extended chase: PDL-close 19.40 exceeds 0.50*ATR (2.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3355.80 (0.20%), target=3335.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.44x (15d_median=32861) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=32861) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3349.10, vwap=3353.53 (aligned_diff=+0.132%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [119/200] 13:15-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:15_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-15_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.12 | SL - | Target - | 1-Bar Slot Vol 0.11x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.29 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.13x (15d median=164974) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.12, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.29/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 2.29 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.46 (0.20%), target=169.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.13x (15d_median=164974) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.13x (15d median=164974) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.12, vwap=170.86 (aligned_diff=+0.433%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [120/200] 13:20-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_13:20_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-20_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.292.45 | SL - | Target - | 1-Bar Slot Vol 1.09x | Day RVOL 0.97x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.30) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=292.45, trigger=293.56 (PDL=293.65), day_high=295.50, chase=1.20/0.30 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.30 | Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=293.03 (0.20%), target=291.29, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=170, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.48x (15d_median=75618) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.97x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=292.45, vwap=292.96 (aligned_diff=+0.174%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [121/200] 13:20-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:20_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-20_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1569.20 | SL - | Target - | 1-Bar Slot Vol 0.87x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.05) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=51) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.90x (15d median=149756) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1569.20, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=3.20/1.05 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.05 | Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.05) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1572.34 (0.20%), target=1562.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:20, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=51) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.90x (15d_median=149756) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.90x (15d median=149756) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1569.20, vwap=1575.78 (aligned_diff=+0.418%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [122/200] 13:20-M&M-#3 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:20_M&M_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-20_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3352.40 | SL - | Target - | 1-Bar Slot Vol 0.71x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 16.10 exceeds 0.50*ATR (2.55) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=25431) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3352.40, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=16.10/2.55 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.55 | Extended chase: PDL-close 16.10 exceeds 0.50*ATR (2.55) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=3359.10 (0.20%), target=3339.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.71x (15d_median=25431) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=25431) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3352.40, vwap=3353.49 (aligned_diff=+0.033%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [123/200] 13:20-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:20_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-20_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.37 | SL - | Target - | 1-Bar Slot Vol 0.16x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.04 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.16x (15d median=258316) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.37, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.04/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 2.04 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.71 (0.20%), target=169.69, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=293, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.16x (15d_median=258316) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.16x (15d median=258316) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.37, vwap=170.85 (aligned_diff=+0.281%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [124/200] 13:25-ICICIBANK-#1 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:25_ICICIBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-25_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.90 | SL - | Target - | 1-Bar Slot Vol 0.72x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=51) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=130492) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.07 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.90, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.50/1.04 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.04 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1571.04 (0.20%), target=1561.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=51) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=130492) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=130492) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.90, vwap=1575.66 (aligned_diff=+0.492%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.40% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [125/200] 13:25-TMPV-#2 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_13:25_TMPV_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-25_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.291.20 | SL - | Target - | 1-Bar Slot Vol 2.59x | Day RVOL 0.99x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.45 exceeds 0.50*ATR (0.33) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.07 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=291.20, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.45/0.33 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.33 | Extended chase: PDL-close 2.45 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=292.50 (0.45%), target=288.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.59x (15d_median=69235) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.99x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=291.20, vwap=292.91 (aligned_diff=+0.584%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [126/200] 13:25-M&M-#3 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:25_M&M_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-25_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3350.50 | SL - | Target - | 1-Bar Slot Vol 0.65x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 18.00 exceeds 0.50*ATR (2.50) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.79x (15d median=19604) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.07 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3350.50, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=18.00/2.50 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.50 | Extended chase: PDL-close 18.00 exceeds 0.50*ATR (2.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3357.20 (0.20%), target=3337.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.79x (15d_median=19604) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.79x (15d median=19604) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3350.50, vwap=3353.46 (aligned_diff=+0.088%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [127/200] 13:25-ASHOKLEY-#4 (ASHOKLEY | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_13:25_ASHOKLEY_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-25_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.43 | SL - | Target - | 1-Bar Slot Vol 1.82x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.98 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=52) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.07 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.43, trigger=172.36 (PDL=172.41), day_high=173.09, chase=1.98/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 1.98 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.77 (0.20%), target=169.75, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.82x (15d_median=141292) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.43, vwap=170.84 (aligned_diff=+0.240%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [128/200] 13:30-TMPV-#1 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_13:30_TMPV_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-30_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.90 | SL - | Target - | 1-Bar Slot Vol 3.61x | Day RVOL 1.01x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.75 exceeds 0.50*ATR (0.33) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.75 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.90, trigger=293.56 (PDL=293.65), day_high=295.50, chase=2.75/0.33 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.33 | Extended chase: PDL-close 2.75 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.48 (0.20%), target=289.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=171, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.61x (15d_median=58570) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.01x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.90, vwap=292.84 (aligned_diff=+0.662%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [129/200] 13:30-MOTHERSON-#2 (MOTHERSON | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_13:30_MOTHERSON_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-30_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.85 | SL - | Target - | 1-Bar Slot Vol 0.5x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=72007) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.75 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=164.85, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.05/0.13 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.13 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=165.18 (0.20%), target=164.19, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:30, cap=50000, open_pos=0/3, qty=303, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=72007) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=72007) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.85, vwap=165.48 (aligned_diff=+0.381%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [130/200] 13:30-ICICIBANK-#3 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:30_ICICIBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-30_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1566.90 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.50 exceeds 0.50*ATR (1.04) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=51) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=142667) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.75 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1566.90, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.50/1.04 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.04 | Extended chase: PDL-close 5.50 exceeds 0.50*ATR (1.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.03 (0.20%), target=1560.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=51) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=142667) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=142667) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1566.90, vwap=1575.57 (aligned_diff=+0.550%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [131/200] 13:30-M&M-#4 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:30_M&M_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-30_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3350.50 | SL - | Target - | 1-Bar Slot Vol 0.58x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 18.00 exceeds 0.50*ATR (2.37) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=13536) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.75 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3350.50, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=18.00/2.37 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.37 | Extended chase: PDL-close 18.00 exceeds 0.50*ATR (2.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3357.20 (0.20%), target=3337.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.76x (15d_median=13536) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=13536) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3350.50, vwap=3353.44 (aligned_diff=+0.088%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [132/200] 13:30-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:30_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/13-30_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.50 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.91 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.10x (15d median=152518) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.75 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.50, trigger=172.36 (PDL=172.41), day_high=173.09, chase=1.91/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 1.91 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.84 (0.20%), target=169.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.10x (15d_median=152518) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.10x (15d median=152518) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.50, vwap=170.84 (aligned_diff=+0.199%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [133/200] 13:35-MOTHERSON-#1 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:35_MOTHERSON_SHORT_#1  |  Micro S3 File: scans/2026-11-13/13-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.71 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.19 exceeds 0.50*ATR (0.13) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=54) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=116376) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.71, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.19/0.13 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.13 | Extended chase: PDL-close 0.19 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=165.04 (0.20%), target=164.05, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=54) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.26x (15d_median=116376) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=116376) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.71, vwap=165.47 (aligned_diff=+0.459%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [134/200] 13:35-ICICIBANK-#2 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:35_ICICIBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/13-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.00 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.40 exceeds 0.50*ATR (1.01) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=151434) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.00, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.40/1.01 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=1.01 | Extended chase: PDL-close 5.40 exceeds 0.50*ATR (1.01) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.13 (0.20%), target=1560.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:35, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=151434) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=151434) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.00, vwap=1575.46 (aligned_diff=+0.537%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [135/200] 13:35-TMPV-#3 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_13:35_TMPV_SHORT_#3  |  Micro S3 File: scans/2026-11-13/13-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.290.65 | SL - | Target - | 1-Bar Slot Vol 1.11x | Day RVOL 1.01x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.00 exceeds 0.50*ATR (0.32) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=290.65, trigger=293.56 (PDL=293.65), day_high=295.50, chase=3.00/0.32 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.32 | Extended chase: PDL-close 3.00 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=291.23 (0.20%), target=289.49, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=172, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.28x (15d_median=61082) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.01x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=290.65, vwap=292.81 (aligned_diff=+0.738%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [136/200] 13:35-FEDERALBNK-#4 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_13:35_FEDERALBNK_SHORT_#4  |  Micro S3 File: scans/2026-11-13/13-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.360.35 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 4/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.35x (15d median=52706) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=360.35, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.25/0.30 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.30 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=361.07 (0.20%), target=358.91, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:35, cap=50000, open_pos=0/3, qty=138, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.35x (15d_median=52706) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.35x (15d median=52706) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=360.35, vwap=360.37 (aligned_diff=+0.006%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [137/200] 13:35-M&M-#5 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_13:35_M&M_SHORT_#5  |  Micro S3 File: scans/2026-11-13/13-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3349.50 | SL - | Target - | 1-Bar Slot Vol 0.64x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 19.00 exceeds 0.50*ATR (2.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.64x (15d median=17144) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3349.50, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=19.00/2.34 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.34 | Extended chase: PDL-close 19.00 exceeds 0.50*ATR (2.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3356.20 (0.20%), target=3336.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.64x (15d_median=17144) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.64x (15d median=17144) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3349.50, vwap=3353.42 (aligned_diff=+0.117%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [138/200] 13:35-ASHOKLEY-#6 (ASHOKLEY | Auto | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_13:35_ASHOKLEY_SHORT_#6  |  Micro S3 File: scans/2026-11-13/13-35_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.170.45 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.96 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=159714) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.30 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=170.45, trigger=172.36 (PDL=172.41), day_high=173.09, chase=1.96/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 1.96 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=170.79 (0.20%), target=169.77, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=293, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ASHOKLEY suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=159714) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=159714) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=170.45, vwap=170.83 (aligned_diff=+0.222%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.72% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [139/200] 14:05-RBLBANK-#1 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:05_RBLBANK_SHORT_#1  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.40 | SL - | Target - | 1-Bar Slot Vol 1.06x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=26852) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=384.40, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.20/0.37 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.37 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=385.17 (0.20%), target=382.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.06x (15d_median=26852) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=26852) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.40, vwap=384.45 (aligned_diff=+0.013%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [140/200] 14:05-BHARATFORG-#2 (BHARATFORG | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:05_BHARATFORG_SHORT_#2  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1740.20 | SL - | Target - | 1-Bar Slot Vol 0.76x | Day RVOL 0.87x
- **Kya & Kyun Samjha (FAILED 2/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=24943) with Day RVOL 0.87x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1740.20, trigger=1740.48 (PDL=1741.00), day_high=1767.40, chase=0.80/1.66 | close<=1740.48 (PDL-0.03%), day_high>=1740.48, chase<=1.66 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1743.68 (0.20%), target=1733.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.76x (15d_median=24943) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=24943) with Day RVOL 0.87x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.87x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1740.20, vwap=1752.85 (aligned_diff=+0.722%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [141/200] 14:05-ICICIBANK-#3 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:05_ICICIBANK_SHORT_#3  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.60 | SL - | Target - | 1-Bar Slot Vol 1.0x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.80 exceeds 0.50*ATR (0.98) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.05x (15d median=107523) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.60, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.80/0.98 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=0.98 | Extended chase: PDL-close 4.80 exceeds 0.50*ATR (0.98) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1570.74 (0.20%), target=1561.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.05x (15d_median=107523) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.05x (15d median=107523) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.60, vwap=1574.80 (aligned_diff=+0.457%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [142/200] 14:05-TMPV-#4 (TMPV | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:05_TMPV_SHORT_#4  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.289.30 | SL - | Target - | 1-Bar Slot Vol 0.9x | Day RVOL 1.16x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.35 exceeds 0.50*ATR (0.42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=289.30, trigger=293.56 (PDL=293.65), day_high=295.50, chase=4.35/0.42 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.42 | Extended chase: PDL-close 4.35 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=289.88 (0.20%), target=288.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=172, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.30x (15d_median=71077) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.16x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=289.30, vwap=292.06 (aligned_diff=+0.945%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [143/200] 14:05-ASHOKLEY-#5 (ASHOKLEY | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:05_ASHOKLEY_SHORT_#5  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.169.77 | SL - | Target - | 1-Bar Slot Vol 0.36x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.64 exceeds 0.50*ATR (0.14) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=218760) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=169.77, trigger=172.36 (PDL=172.41), day_high=173.09, chase=2.64/0.14 | close<=172.36 (PDL-0.03%), day_high>=172.36, chase<=0.14 | Extended chase: PDL-close 2.64 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=170.11 (0.20%), target=169.09, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=294, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.51x (15d_median=218760) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=218760) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=169.77, vwap=170.76 (aligned_diff=+0.580%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [144/200] 14:05-MOTHERSON-#6 (MOTHERSON | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:05_MOTHERSON_SHORT_#6  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.52 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.45x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.38 exceeds 0.50*ATR (0.14) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=76866) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.52, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.38/0.14 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.14 | Extended chase: PDL-close 0.38 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.85 (0.20%), target=163.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=303, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.63x (15d_median=76866) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=76866) with Day RVOL 0.45x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.45x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.52, vwap=165.39 (aligned_diff=+0.526%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [145/200] 14:05-M&M-#7 (M&M | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:05_M&M_SHORT_#7  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3342.70 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 25.80 exceeds 0.50*ATR (2.50) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=22523) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3342.70, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=25.80/2.50 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.50 | Extended chase: PDL-close 25.80 exceeds 0.50*ATR (2.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3349.39 (0.20%), target=3329.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=22523) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=22523) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3342.70, vwap=3352.93 (aligned_diff=+0.305%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [146/200] 14:05-AXISBANK-#8 (AXISBANK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:05_AXISBANK_SHORT_#8  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1331.30 | SL - | Target - | 1-Bar Slot Vol 0.92x | Day RVOL 0.69x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.70 exceeds 0.50*ATR (1.03) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1331.30, trigger=1333.60 (PDL=1334.00), day_high=1339.90, chase=2.70/1.03 | close<=1333.60 (PDL-0.03%), day_high>=1333.60, chase<=1.03 | Extended chase: PDL-close 2.70 exceeds 0.50*ATR (1.03) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1333.96 (0.20%), target=1325.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=37, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.37x (15d_median=53773) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.69x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1331.30, vwap=1333.10 (aligned_diff=+0.135%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [147/200] 14:05-FEDERALBNK-#9 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:05_FEDERALBNK_SHORT_#9  |  Micro S3 File: scans/2026-11-13/14-05_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.360.10 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.43x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.28) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=54728) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.60 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=360.10, trigger=360.49 (PDL=360.60), day_high=362.35, chase=0.50/0.28 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.28 | Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.28) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=360.82 (0.20%), target=358.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=138, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.51x (15d_median=54728) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.51x (15d median=54728) with Day RVOL 0.43x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.43x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.43x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=360.10, vwap=360.35 (aligned_diff=+0.069%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [148/200] 14:10-NATIONALUM-#1 (NATIONALUM | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:10_NATIONALUM_SHORT_#1  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.60 | SL - | Target - | 1-Bar Slot Vol 0.79x | Day RVOL 0.91x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.32) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.79x (15d median=54758) with Day RVOL 0.91x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.60, trigger=324.70 (PDL=324.80), day_high=330.75, chase=1.20/0.32 | close<=324.70 (PDL-0.03%), day_high>=324.70, chase<=0.32 | Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=324.25 (0.20%), target=322.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:10, cap=50000, open_pos=0/3, qty=154, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.79x (15d_median=54758) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.79x (15d median=54758) with Day RVOL 0.91x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.91x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.60, vwap=327.09 (aligned_diff=+1.067%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [149/200] 14:10-RBLBANK-#2 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:10_RBLBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.40 | SL - | Target - | 1-Bar Slot Vol 0.74x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 4/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=31578) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=384.40, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.20/0.37 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.37 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=385.17 (0.20%), target=382.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=130, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: RBLBANK suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.82x (15d_median=31578) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=31578) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.40, vwap=384.45 (aligned_diff=+0.013%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.40% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [150/200] 14:10-BHARATFORG-#3 (BHARATFORG | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:10_BHARATFORG_SHORT_#3  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1739.20 | SL - | Target - | 1-Bar Slot Vol 1.45x | Day RVOL 0.87x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.80 exceeds 0.50*ATR (1.62) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=61)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1739.20, trigger=1740.48 (PDL=1741.00), day_high=1767.40, chase=1.80/1.62 | close<=1740.48 (PDL-0.03%), day_high>=1740.48, chase<=1.62 | Extended chase: PDL-close 1.80 exceeds 0.50*ATR (1.62) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1742.68 (0.20%), target=1732.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.51x (15d_median=12185) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.87x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1739.20, vwap=1752.62 (aligned_diff=+0.766%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [151/200] 14:10-SAIL-#4 (SAIL | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:10_SAIL_SHORT_#4  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.175.72 | SL - | Target - | 1-Bar Slot Vol 0.3x | Day RVOL 0.79x
- **Kya & Kyun Samjha (FAILED 1/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=175.72, trigger=175.87 (PDL=175.92), day_high=178.68, chase=0.20/0.21 | close<=175.87 (PDL-0.03%), day_high>=175.87, chase<=0.21 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=176.07 (0.20%), target=175.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:10, cap=50000, open_pos=0/3, qty=284, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.75x (15d_median=114430) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.79x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=175.72, vwap=176.31 (aligned_diff=+0.335%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [152/200] 14:10-ADANIGREEN-#5 (ADANIGREEN | Energy | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:10_ADANIGREEN_SHORT_#5  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1405.30 | SL - | Target - | 1-Bar Slot Vol 1.24x | Day RVOL 1.36x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.60 exceeds 0.50*ATR (1.61)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1405.30, trigger=1407.48 (PDL=1407.90), day_high=1441.50, chase=2.60/1.61 | close<=1407.48 (PDL-0.03%), day_high>=1407.48, chase<=1.61 | Extended chase: PDL-close 2.60 exceeds 0.50*ATR (1.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1408.20 (0.21%), target=1399.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:10, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.24x (15d_median=18121) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.36x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1405.30, vwap=1422.38 (aligned_diff=+1.201%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.31% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [153/200] 14:10-ICICIBANK-#6 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:10_ICICIBANK_SHORT_#6  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1568.00 | SL - | Target - | 1-Bar Slot Vol 2.07x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.40 exceeds 0.50*ATR (0.97) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=61) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1568.00, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.40/0.97 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=0.97 | Extended chase: PDL-close 4.40 exceeds 0.50*ATR (0.97) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1571.14 (0.20%), target=1561.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.07x (15d_median=130230) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1568.00, vwap=1574.51 (aligned_diff=+0.413%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.40% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [154/200] 14:10-MOTHERSON-#7 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:10_MOTHERSON_SHORT_#7  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.50 | SL - | Target - | 1-Bar Slot Vol 0.17x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.40 exceeds 0.50*ATR (0.14) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=99216) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.50, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.40/0.14 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.14 | Extended chase: PDL-close 0.40 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.83 (0.20%), target=163.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.33x (15d_median=99216) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=99216) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.50, vwap=165.38 (aligned_diff=+0.532%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [155/200] 14:10-AXISBANK-#8 (AXISBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:10_AXISBANK_SHORT_#8  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1331.70 | SL - | Target - | 1-Bar Slot Vol 0.79x | Day RVOL 0.68x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.30 exceeds 0.50*ATR (1.02) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AXISBANK suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=51005) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1331.70, trigger=1333.60 (PDL=1334.00), day_high=1339.90, chase=2.30/1.02 | close<=1333.60 (PDL-0.03%), day_high>=1333.60, chase<=1.02 | Extended chase: PDL-close 2.30 exceeds 0.50*ATR (1.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1334.36 (0.20%), target=1326.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=37, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AXISBANK suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.88x (15d_median=51005) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=51005) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.68x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1331.70, vwap=1333.08 (aligned_diff=+0.104%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.40% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [156/200] 14:10-JINDALSTEL-#9 (JINDALSTEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:10_JINDALSTEL_SHORT_#9  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1154.20 | SL - | Target - | 1-Bar Slot Vol 0.19x | Day RVOL 0.29x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.60 exceeds 0.50*ATR (1.08) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.21x (15d median=10256) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1154.20, trigger=1156.45 (PDL=1156.80), day_high=1167.10, chase=2.60/1.08 | close<=1156.45 (PDL-0.03%), day_high>=1156.45, chase<=1.08 | Extended chase: PDL-close 2.60 exceeds 0.50*ATR (1.08) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1156.51 (0.20%), target=1149.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:10, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.21x (15d_median=10256) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.21x (15d median=10256) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.29x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1154.20, vwap=1159.82 (aligned_diff=+0.485%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [157/200] 14:10-TMPV-#10 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:10_TMPV_SHORT_#10  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.289.40 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 1.15x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.25 exceeds 0.50*ATR (0.40) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=73364) with Day RVOL 1.15x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=289.40, trigger=293.56 (PDL=293.65), day_high=295.50, chase=4.25/0.40 | close<=293.56 (PDL-0.03%), day_high>=293.56, chase<=0.40 | Extended chase: PDL-close 4.25 exceeds 0.50*ATR (0.40) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=289.98 (0.20%), target=288.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=172, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=73364) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=73364) with Day RVOL 1.15x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.15x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=289.40, vwap=292.04 (aligned_diff=+0.904%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [158/200] 14:10-M&M-#11 (M&M | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:10_M&M_SHORT_#11  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3339.90 | SL - | Target - | 1-Bar Slot Vol 2.17x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 28.60 exceeds 0.50*ATR (2.48) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=61) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3339.90, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=28.60/2.48 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.48 | Extended chase: PDL-close 28.60 exceeds 0.50*ATR (2.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3346.58 (0.20%), target=3326.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.17x (15d_median=21223) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3339.90, vwap=3352.52 (aligned_diff=+0.376%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.88% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [159/200] 14:10-HINDALCO-#12 (HINDALCO | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:10_HINDALCO_SHORT_#12  |  Micro S3 File: scans/2026-11-13/14-10_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.943.40 | SL - | Target - | 1-Bar Slot Vol 2.62x | Day RVOL 1.45x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.30 exceeds 0.50*ATR (0.94)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=943.40, trigger=953.41 (PDL=953.70), day_high=962.25, chase=10.30/0.94 | close<=953.41 (PDL-0.03%), day_high>=953.41, chase<=0.94 | Extended chase: PDL-close 10.30 exceeds 0.50*ATR (0.94) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=945.29 (0.20%), target=939.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:10, cap=50000, open_pos=0/3, qty=52, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.62x (15d_median=55546) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.45x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=943.40, vwap=951.43 (aligned_diff=+0.844%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [160/200] 14:15-NATIONALUM-#1 (NATIONALUM | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:15_NATIONALUM_SHORT_#1  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.80 | SL - | Target - | 1-Bar Slot Vol 1.72x | Day RVOL 0.91x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.33) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.80, trigger=324.70 (PDL=324.80), day_high=330.75, chase=1.00/0.33 | close<=324.70 (PDL-0.03%), day_high>=324.70, chase<=0.33 | Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=324.45 (0.20%), target=322.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 3 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.72x (15d_median=36366) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.91x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.80, vwap=327.04 (aligned_diff=+0.991%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.28% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [161/200] 14:15-BHARATFORG-#2 (BHARATFORG | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:15_BHARATFORG_SHORT_#2  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1737.80 | SL - | Target - | 1-Bar Slot Vol 1.48x | Day RVOL 0.87x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.63) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 2 more bar(s) (unlock_bar=61)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1737.80, trigger=1740.48 (PDL=1741.00), day_high=1767.40, chase=3.20/1.63 | close<=1740.48 (PDL-0.03%), day_high>=1740.48, chase<=1.63 | Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.63) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1741.28 (0.20%), target=1730.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.48x (15d_median=13466) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.87x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1737.80, vwap=1752.34 (aligned_diff=+0.830%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [162/200] 14:15-SAIL-#3 (SAIL | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:15_SAIL_SHORT_#3  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.175.62 | SL - | Target - | 1-Bar Slot Vol 1.28x | Day RVOL 0.79x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.30 exceeds 0.50*ATR (0.21) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SAIL suppressed for 3 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=175.62, trigger=175.87 (PDL=175.92), day_high=178.68, chase=0.30/0.21 | close<=175.87 (PDL-0.03%), day_high>=175.87, chase<=0.21 | Extended chase: PDL-close 0.30 exceeds 0.50*ATR (0.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=175.97 (0.20%), target=174.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=284, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SAIL suppressed for 3 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.28x (15d_median=74709) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.79x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=175.62, vwap=176.30 (aligned_diff=+0.386%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.28% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [163/200] 14:15-ADANIGREEN-#4 (ADANIGREEN | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:15_ADANIGREEN_SHORT_#4  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1404.70 | SL - | Target - | 1-Bar Slot Vol 1.49x | Day RVOL 1.36x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.57) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ADANIGREEN suppressed for 3 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1404.70, trigger=1407.48 (PDL=1407.90), day_high=1441.50, chase=3.20/1.57 | close<=1407.48 (PDL-0.03%), day_high>=1407.48, chase<=1.57 | Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1407.51 (0.20%), target=1399.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ADANIGREEN suppressed for 3 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.62x (15d_median=12896) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.36x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1404.70, vwap=1422.20 (aligned_diff=+1.230%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [164/200] 14:15-ICICIBANK-#5 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:15_ICICIBANK_SHORT_#5  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1568.00 | SL - | Target - | 1-Bar Slot Vol 0.42x | Day RVOL 0.53x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.40 exceeds 0.50*ATR (0.94) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=206386) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1568.00, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.40/0.94 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=0.94 | Extended chase: PDL-close 4.40 exceeds 0.50*ATR (0.94) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1571.14 (0.20%), target=1561.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=206386) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=206386) with Day RVOL 0.53x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.53x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.53x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1568.00, vwap=1574.43 (aligned_diff=+0.408%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [165/200] 14:15-AXISBANK-#6 (AXISBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:15_AXISBANK_SHORT_#6  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1332.70 | SL - | Target - | 1-Bar Slot Vol 1.11x | Day RVOL 0.68x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (1.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AXISBANK suppressed for 2 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=53598) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1332.70, trigger=1333.60 (PDL=1334.00), day_high=1339.90, chase=1.30/1.04 | close<=1333.60 (PDL-0.03%), day_high>=1333.60, chase<=1.04 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (1.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1335.37 (0.20%), target=1327.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=37, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AXISBANK suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.11x (15d_median=53598) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=53598) with Day RVOL 0.68x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.68x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1332.70, vwap=1333.08 (aligned_diff=+0.029%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [166/200] 14:15-MOTHERSON-#7 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:15_MOTHERSON_SHORT_#7  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.53 | SL - | Target - | 1-Bar Slot Vol 1.08x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.37 exceeds 0.50*ATR (0.14) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 2 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.08x (15d median=95096) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.53, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.37/0.14 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.14 | Extended chase: PDL-close 0.37 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.86 (0.20%), target=163.87, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=303, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.08x (15d_median=95096) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.08x (15d median=95096) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.53, vwap=165.37 (aligned_diff=+0.508%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [167/200] 14:15-JINDALSTEL-#8 (JINDALSTEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:15_JINDALSTEL_SHORT_#8  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1153.80 | SL - | Target - | 1-Bar Slot Vol 0.12x | Day RVOL 0.28x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.00 exceeds 0.50*ATR (1.05) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=62) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.18x (15d median=7918) with Day RVOL 0.28x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.28x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1153.80, trigger=1156.45 (PDL=1156.80), day_high=1167.10, chase=3.00/1.05 | close<=1156.45 (PDL-0.03%), day_high>=1156.45, chase<=1.05 | Extended chase: PDL-close 3.00 exceeds 0.50*ATR (1.05) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1156.11 (0.20%), target=1149.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 3 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.18x (15d_median=7918) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.18x (15d median=7918) with Day RVOL 0.28x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.28x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.28x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1153.80, vwap=1159.80 (aligned_diff=+0.517%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.28% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [168/200] 14:15-HINDALCO-#9 (HINDALCO | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:15_HINDALCO_SHORT_#9  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.943.10 | SL - | Target - | 1-Bar Slot Vol 1.72x | Day RVOL 1.45x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.60 exceeds 0.50*ATR (0.93) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=943.10, trigger=953.41 (PDL=953.70), day_high=962.25, chase=10.60/0.93 | close<=953.41 (PDL-0.03%), day_high>=953.41, chase<=0.93 | Extended chase: PDL-close 10.60 exceeds 0.50*ATR (0.93) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=944.99 (0.20%), target=939.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=53, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.36x (15d_median=48602) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.45x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=943.10, vwap=951.33 (aligned_diff=+0.865%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.28% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [169/200] 14:15-FEDERALBNK-#10 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:15_FEDERALBNK_SHORT_#10  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.25 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.45x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.31) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=61) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.25, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.35/0.31 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.31 | Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.97 (0.20%), target=357.81, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.69x (15d_median=48808) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.45x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.45x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.25, vwap=360.28 (aligned_diff=+0.286%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [170/200] 14:15-M&M-#11 (M&M | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:15_M&M_SHORT_#11  |  Micro S3 File: scans/2026-11-13/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3334.20 | SL - | Target - | 1-Bar Slot Vol 2.39x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 34.30 exceeds 0.50*ATR (2.61) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=61) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3334.20, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=34.30/2.61 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.61 | Extended chase: PDL-close 34.30 exceeds 0.50*ATR (2.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3340.87 (0.20%), target=3320.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.39x (15d_median=22214) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3334.20, vwap=3351.84 (aligned_diff=+0.526%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [171/200] 14:20-NATIONALUM-#1 (NATIONALUM | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:20_NATIONALUM_SHORT_#1  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.25 | SL - | Target - | 1-Bar Slot Vol 3.8x | Day RVOL 0.94x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.33) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 2 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.25, trigger=324.70 (PDL=324.80), day_high=330.75, chase=1.55/0.33 | close<=324.70 (PDL-0.03%), day_high>=324.70, chase<=0.33 | Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=323.90 (0.20%), target=321.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 2 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.80x (15d_median=50820) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.94x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.25, vwap=326.87 (aligned_diff=+1.107%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.35% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [172/200] 14:20-BHARATFORG-#2 (BHARATFORG | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:20_BHARATFORG_SHORT_#2  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1738.60 | SL - | Target - | 1-Bar Slot Vol 0.14x | Day RVOL 0.86x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.40 exceeds 0.50*ATR (1.59) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 1 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=14443) with Day RVOL 0.86x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1738.60, trigger=1740.48 (PDL=1741.00), day_high=1767.40, chase=2.40/1.59 | close<=1740.48 (PDL-0.03%), day_high>=1740.48, chase<=1.59 | Extended chase: PDL-close 2.40 exceeds 0.50*ATR (1.59) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1742.08 (0.20%), target=1731.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BHARATFORG suppressed for 1 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.76x (15d_median=14443) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=14443) with Day RVOL 0.86x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.86x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1738.60, vwap=1752.31 (aligned_diff=+0.782%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [173/200] 14:20-SAIL-#3 (SAIL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:20_SAIL_SHORT_#3  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.175.47 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.78x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.20) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SAIL suppressed for 2 more bar(s) (unlock_bar=62) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=116982) with Day RVOL 0.78x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=175.47, trigger=175.87 (PDL=175.92), day_high=178.68, chase=0.45/0.20 | close<=175.87 (PDL-0.03%), day_high>=175.87, chase<=0.20 | Extended chase: PDL-close 0.45 exceeds 0.50*ATR (0.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=175.82 (0.20%), target=174.77, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=284, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SAIL suppressed for 2 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.58x (15d_median=116982) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=116982) with Day RVOL 0.78x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.78x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=175.47, vwap=176.30 (aligned_diff=+0.471%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.35% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [174/200] 14:20-ADANIGREEN-#4 (ADANIGREEN | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:20_ADANIGREEN_SHORT_#4  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.70 | SL - | Target - | 1-Bar Slot Vol 2.54x | Day RVOL 1.36x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.20 exceeds 0.50*ATR (1.58) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ADANIGREEN suppressed for 2 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.70, trigger=1407.48 (PDL=1407.90), day_high=1441.50, chase=5.20/1.58 | close<=1407.48 (PDL-0.03%), day_high>=1407.48, chase<=1.58 | Extended chase: PDL-close 5.20 exceeds 0.50*ATR (1.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.51 (0.20%), target=1397.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ADANIGREEN suppressed for 2 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.54x (15d_median=14424) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.36x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.70, vwap=1421.83 (aligned_diff=+1.345%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [175/200] 14:20-ICICIBANK-#5 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-13_14:20_ICICIBANK_SHORT_#5  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.40 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.00 exceeds 0.50*ATR (0.93) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=152610) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.40, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=5.00/0.93 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=0.93 | Extended chase: PDL-close 5.00 exceeds 0.50*ATR (0.93) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1570.53 (0.20%), target=1561.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 1 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.63x (15d_median=152610) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=152610) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.40, vwap=1574.34 (aligned_diff=+0.441%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [176/200] 14:20-MOTHERSON-#6 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:20_MOTHERSON_SHORT_#6  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.11 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.44x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.79 exceeds 0.50*ATR (0.14) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 1 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=107024) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.11, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.79/0.14 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.14 | Extended chase: PDL-close 0.79 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.53 (0.26%), target=163.27, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=304, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 1 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.78x (15d_median=107024) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.78x (15d median=107024) with Day RVOL 0.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.44x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.44x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.11, vwap=165.36 (aligned_diff=+0.756%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [177/200] 14:20-JINDALSTEL-#7 (JINDALSTEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:20_JINDALSTEL_SHORT_#7  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1153.20 | SL - | Target - | 1-Bar Slot Vol 0.1x | Day RVOL 0.27x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.00) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 2 more bar(s) (unlock_bar=62) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.10x (15d median=13612) with Day RVOL 0.27x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.27x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1153.20, trigger=1156.45 (PDL=1156.80), day_high=1167.10, chase=3.60/1.00 | close<=1156.45 (PDL-0.03%), day_high>=1156.45, chase<=1.00 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.00) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1155.51 (0.20%), target=1148.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 2 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.10x (15d_median=13612) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.10x (15d median=13612) with Day RVOL 0.27x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.27x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.27x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1153.20, vwap=1159.77 (aligned_diff=+0.566%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.35% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [178/200] 14:20-HINDALCO-#8 (HINDALCO | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:20_HINDALCO_SHORT_#8  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.943.80 | SL - | Target - | 1-Bar Slot Vol 1.21x | Day RVOL 1.44x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.90 exceeds 0.50*ATR (0.91) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 2 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=943.80, trigger=953.41 (PDL=953.70), day_high=962.25, chase=9.90/0.91 | close<=953.41 (PDL-0.03%), day_high>=953.41, chase<=0.91 | Extended chase: PDL-close 9.90 exceeds 0.50*ATR (0.91) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=945.69 (0.20%), target=940.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=52, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 2 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.38x (15d_median=54346) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.44x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=943.80, vwap=951.25 (aligned_diff=+0.783%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.35% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 90.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [179/200] 14:20-FEDERALBNK-#9 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:20_FEDERALBNK_SHORT_#9  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.05 | SL - | Target - | 1-Bar Slot Vol 1.77x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.30) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=61) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.05, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.55/0.30 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.30 | Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.77 (0.20%), target=357.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 1 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.77x (15d_median=55119) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.05, vwap=360.24 (aligned_diff=+0.330%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [180/200] 14:20-M&M-#10 (M&M | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:20_M&M_SHORT_#10  |  Micro S3 File: scans/2026-11-13/14-20_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3333.00 | SL - | Target - | 1-Bar Slot Vol 0.81x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 35.50 exceeds 0.50*ATR (2.52) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=61) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.38 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3333.00, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=35.50/2.52 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.52 | Extended chase: PDL-close 35.50 exceeds 0.50*ATR (2.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3339.67 (0.20%), target=3319.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:20, cap=50000, open_pos=0/3, qty=15, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 1 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.57x (15d_median=22867) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3333.00, vwap=3351.59 (aligned_diff=+0.555%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.04% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [181/200] 14:25-NATIONALUM-#1 (NATIONALUM | Metal | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:25_NATIONALUM_SHORT_#1  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.323.95 | SL - | Target - | 1-Bar Slot Vol 5.02x | Day RVOL 1.05x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 1 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=323.95, trigger=324.70 (PDL=324.80), day_high=330.75, chase=0.85/0.34 | close<=324.70 (PDL-0.03%), day_high>=324.70, chase<=0.34 | Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=324.60 (0.20%), target=322.65, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:25, cap=50000, open_pos=0/3, qty=154, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NATIONALUM suppressed for 1 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.02x (15d_median=45164) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.05x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=323.95, vwap=326.70 (aligned_diff=+0.842%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [182/200] 14:25-RBLBANK-#2 (RBLBANK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:25_RBLBANK_SHORT_#2  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.384.10 | SL - | Target - | 1-Bar Slot Vol 2.2x | Day RVOL 0.63x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.37) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.63x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=384.10, trigger=384.48 (PDL=384.60), day_high=386.95, chase=0.50/0.37 | close<=384.48 (PDL-0.03%), day_high>=384.48, chase<=0.37 | Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=384.87 (0.20%), target=382.56, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:25, cap=50000, open_pos=0/3, qty=130, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.20x (15d_median=52402) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.63x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.63x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=384.10, vwap=384.42 (aligned_diff=+0.083%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [183/200] 14:25-BHARATFORG-#3 (BHARATFORG | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:25_BHARATFORG_SHORT_#3  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.1739.40 | SL Rs.1742.88 | Target Rs.1732.44 | 1-Bar Slot Vol 1.51x | Day RVOL 0.92x
- **Kya & Kyun Samjha (FAILED 1/10): Notional cap leaves risk ₹164 < min ₹300 | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1739.40, trigger=1740.48 (PDL=1741.00), day_high=1767.40, chase=1.60/1.60 | close<=1740.48 (PDL-0.03%), day_high>=1740.48, chase<=1.60 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1742.88 (0.20%), target=1732.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:25, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.51x (15d_median=14992) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.92x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1739.40, vwap=1752.02 (aligned_diff=+0.720%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.97% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹164 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [184/200] 14:25-SAIL-#4 (SAIL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:25_SAIL_SHORT_#4  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.175.43 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.49 exceeds 0.50*ATR (0.20) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SAIL suppressed for 1 more bar(s) (unlock_bar=62) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=146088) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=175.43, trigger=175.87 (PDL=175.92), day_high=178.68, chase=0.49/0.20 | close<=175.87 (PDL-0.03%), day_high>=175.87, chase<=0.20 | Extended chase: PDL-close 0.49 exceeds 0.50*ATR (0.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=175.78 (0.20%), target=174.73, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:25, cap=50000, open_pos=0/3, qty=285, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SAIL suppressed for 1 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=146088) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=146088) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=175.43, vwap=176.29 (aligned_diff=+0.488%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [185/200] 14:25-ADANIGREEN-#5 (ADANIGREEN | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:25_ADANIGREEN_SHORT_#5  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1400.00 | SL - | Target - | 1-Bar Slot Vol 3.4x | Day RVOL 1.49x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.90 exceeds 0.50*ATR (1.65) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ADANIGREEN suppressed for 1 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1400.00, trigger=1407.48 (PDL=1407.90), day_high=1441.50, chase=7.90/1.65 | close<=1407.48 (PDL-0.03%), day_high>=1407.48, chase<=1.65 | Extended chase: PDL-close 7.90 exceeds 0.50*ATR (1.65) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1402.80 (0.20%), target=1394.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:25, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ADANIGREEN suppressed for 1 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.40x (15d_median=17558) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.49x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1400.00, vwap=1421.16 (aligned_diff=+1.489%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [186/200] 14:25-ICICIBANK-#6 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:25_ICICIBANK_SHORT_#6  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1567.70 | SL - | Target - | 1-Bar Slot Vol 0.66x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.70 exceeds 0.50*ATR (0.92) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=207862) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1567.70, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.70/0.92 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=0.92 | Extended chase: PDL-close 4.70 exceeds 0.50*ATR (0.92) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1570.84 (0.20%), target=1561.42, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:25, cap=50000, open_pos=0/3, qty=31, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.66x (15d_median=207862) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=207862) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1567.70, vwap=1574.21 (aligned_diff=+0.414%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [187/200] 14:25-HINDALCO-#7 (HINDALCO | Metal | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-13_14:25_HINDALCO_SHORT_#7  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.946.60 | SL - | Target - | 1-Bar Slot Vol 3.29x | Day RVOL 1.56x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.10 exceeds 0.50*ATR (0.99) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 1 more bar(s) (unlock_bar=62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=946.60, trigger=953.41 (PDL=953.70), day_high=962.25, chase=7.10/0.99 | close<=953.41 (PDL-0.03%), day_high>=953.41, chase<=0.99 | Extended chase: PDL-close 7.10 exceeds 0.50*ATR (0.99) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=948.49 (0.20%), target=942.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:25, cap=50000, open_pos=0/3, qty=52, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 1 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.29x (15d_median=58469) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.56x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=946.60, vwap=951.09 (aligned_diff=+0.472%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [188/200] 14:25-MOTHERSON-#8 (MOTHERSON | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:25_MOTHERSON_SHORT_#8  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.13 | SL - | Target - | 1-Bar Slot Vol 0.46x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.77 exceeds 0.50*ATR (0.14) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=151742) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.13, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.77/0.14 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.14 | Extended chase: PDL-close 0.77 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.46 (0.20%), target=163.47, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:25, cap=50000, open_pos=0/3, qty=304, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.46x (15d_median=151742) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=151742) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.13, vwap=165.35 (aligned_diff=+0.738%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.97% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [189/200] 14:25-JINDALSTEL-#9 (JINDALSTEL | Metal | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:25_JINDALSTEL_SHORT_#9  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1154.90 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.29x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.90 exceeds 0.50*ATR (1.03) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 1 more bar(s) (unlock_bar=62) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=14359) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1154.90, trigger=1156.45 (PDL=1156.80), day_high=1167.10, chase=1.90/1.03 | close<=1156.45 (PDL-0.03%), day_high>=1156.45, chase<=1.03 | Extended chase: PDL-close 1.90 exceeds 0.50*ATR (1.03) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1157.21 (0.20%), target=1150.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:25, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: JINDALSTEL suppressed for 1 more bar(s) (unlock_bar=62) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.48x (15d_median=14359) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.48x (15d median=14359) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.29x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1154.90, vwap=1159.62 (aligned_diff=+0.407%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.38% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [190/200] 14:25-M&M-#10 (M&M | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:25_M&M_SHORT_#10  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3335.60 | SL - | Target - | 1-Bar Slot Vol 1.79x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 32.90 exceeds 0.50*ATR (2.57) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3335.60, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=32.90/2.57 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.57 | Extended chase: PDL-close 32.90 exceeds 0.50*ATR (2.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3342.27 (0.20%), target=3322.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:25, cap=50000, open_pos=0/3, qty=14, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.79x (15d_median=20695) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3335.60, vwap=3351.13 (aligned_diff=+0.463%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.97% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [191/200] 14:25-FEDERALBNK-#11 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-13_14:25_FEDERALBNK_SHORT_#11  |  Micro S3 File: scans/2026-11-13/14-25_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.10 | SL - | Target - | 1-Bar Slot Vol 1.45x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.30) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.40 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.10, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.50/0.30 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.30 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.30) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.82 (0.20%), target=357.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:25, cap=50000, open_pos=0/3, qty=139, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.81x (15d_median=45141) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.10, vwap=360.20 (aligned_diff=+0.305%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.46% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [192/200] 14:30-NATIONALUM-#1 (NATIONALUM | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:30_NATIONALUM_SHORT_#1  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.324.50 | SL Rs.325.15 | Target Rs.323.20 | 1-Bar Slot Vol 3.67x | Day RVOL 1.08x
- **Kya & Kyun Samjha (FAILED 1/10): Notional cap leaves risk ₹166 < min ₹300 | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=324.50, trigger=324.70 (PDL=324.80), day_high=330.75, chase=0.30/0.35 | close<=324.70 (PDL-0.03%), day_high>=324.70, chase<=0.35 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=325.15 (0.20%), target=323.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:30, cap=50000, open_pos=0/3, qty=154, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.32x (15d_median=45647) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.08x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=324.50, vwap=326.62 (aligned_diff=+0.649%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹166 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [193/200] 14:30-SAIL-#2 (SAIL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:30_SAIL_SHORT_#2  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.175.51 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.41 exceeds 0.50*ATR (0.19) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.56x (15d median=160322) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=175.51, trigger=175.87 (PDL=175.92), day_high=178.68, chase=0.41/0.19 | close<=175.87 (PDL-0.03%), day_high>=175.87, chase<=0.19 | Extended chase: PDL-close 0.41 exceeds 0.50*ATR (0.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=175.86 (0.20%), target=174.81, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:30, cap=50000, open_pos=0/3, qty=284, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.56x (15d_median=160322) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.56x (15d median=160322) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=175.51, vwap=176.28 (aligned_diff=+0.437%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [194/200] 14:30-ADANIGREEN-#3 (ADANIGREEN | Energy | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:30_ADANIGREEN_SHORT_#3  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1403.00 | SL - | Target - | 1-Bar Slot Vol 1.05x | Day RVOL 1.47x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.66)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1403.00, trigger=1407.48 (PDL=1407.90), day_high=1441.50, chase=4.90/1.66 | close<=1407.48 (PDL-0.03%), day_high>=1407.48, chase<=1.66 | Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.66) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.81 (0.20%), target=1397.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:30, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.07x (15d_median=19335) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.47x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1403.00, vwap=1420.97 (aligned_diff=+1.265%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [195/200] 14:30-ICICIBANK-#4 (ICICIBANK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:30_ICICIBANK_SHORT_#4  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1568.00 | SL - | Target - | 1-Bar Slot Vol 0.77x | Day RVOL 0.56x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.40 exceeds 0.50*ATR (0.89) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=65) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.92x (15d median=128624) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1568.00, trigger=1571.93 (PDL=1572.40), day_high=1585.90, chase=4.40/0.89 | close<=1571.93 (PDL-0.03%), day_high>=1571.93, chase<=0.89 | Extended chase: PDL-close 4.40 exceeds 0.50*ATR (0.89) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1571.14 (0.20%), target=1561.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:30, cap=50000, open_pos=0/3, qty=31, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: ICICIBANK suppressed for 3 more bar(s) (unlock_bar=65) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.92x (15d_median=128624) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.92x (15d median=128624) with Day RVOL 0.56x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.56x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.56x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1568.00, vwap=1574.13 (aligned_diff=+0.389%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [196/200] 14:30-MOTHERSON-#5 (MOTHERSON | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:30_MOTHERSON_SHORT_#5  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.164.26 | SL - | Target - | 1-Bar Slot Vol 0.17x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.64 exceeds 0.50*ATR (0.13) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=65) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.23x (15d median=230505) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=164.26, trigger=164.85 (PDL=164.90), day_high=166.98, chase=0.64/0.13 | close<=164.85 (PDL-0.03%), day_high>=164.85, chase<=0.13 | Extended chase: PDL-close 0.64 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=164.59 (0.20%), target=163.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:30, cap=50000, open_pos=0/3, qty=304, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MOTHERSON suppressed for 3 more bar(s) (unlock_bar=65) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.23x (15d_median=230505) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.23x (15d median=230505) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=164.26, vwap=165.34 (aligned_diff=+0.653%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [197/200] 14:30-JINDALSTEL-#6 (JINDALSTEL | Metal | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-13_14:30_JINDALSTEL_SHORT_#6  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1155.10 | SL - | Target - | 1-Bar Slot Vol 0.38x | Day RVOL 0.29x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.70 exceeds 0.50*ATR (1.03) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=9072) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1155.10, trigger=1156.45 (PDL=1156.80), day_high=1167.10, chase=1.70/1.03 | close<=1156.45 (PDL-0.03%), day_high>=1156.45, chase<=1.03 | Extended chase: PDL-close 1.70 exceeds 0.50*ATR (1.03) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1157.41 (0.20%), target=1150.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:30, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=9072) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=9072) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.29x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1155.10, vwap=1159.56 (aligned_diff=+0.385%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [198/200] 14:30-HINDALCO-#7 (HINDALCO | Metal | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-13_14:30_HINDALCO_SHORT_#7  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.945.25 | SL - | Target - | 1-Bar Slot Vol 1.07x | Day RVOL 1.54x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.45 exceeds 0.50*ATR (1.00)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=945.25, trigger=953.41 (PDL=953.70), day_high=962.25, chase=8.45/1.00 | close<=953.41 (PDL-0.03%), day_high>=953.41, chase<=1.00 | Extended chase: PDL-close 8.45 exceeds 0.50*ATR (1.00) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=947.14 (0.20%), target=941.47, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:30, cap=50000, open_pos=0/3, qty=52, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.09x (15d_median=61958) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.54x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=945.25, vwap=951.04 (aligned_diff=+0.609%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.39% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [199/200] 14:30-M&M-#8 (M&M | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:30_M&M_SHORT_#8  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.3338.20 | SL - | Target - | 1-Bar Slot Vol 1.14x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 30.30 exceeds 0.50*ATR (2.59) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=65) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=32450) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=3338.20, trigger=3367.49 (PDL=3368.50), day_high=3378.60, chase=30.30/2.59 | close<=3367.49 (PDL-0.03%), day_high>=3367.49, chase<=2.59 | Extended chase: PDL-close 30.30 exceeds 0.50*ATR (2.59) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=3344.88 (0.20%), target=3324.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:30, cap=50000, open_pos=0/3, qty=14, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: M&M suppressed for 3 more bar(s) (unlock_bar=65) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.14x (15d_median=32450) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=32450) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=3338.20, vwap=3350.77 (aligned_diff=+0.375%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [200/200] 14:30-FEDERALBNK-#9 (FEDERALBNK | Pvt Bank | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-13_14:30_FEDERALBNK_SHORT_#9  |  Micro S3 File: scans/2026-11-13/14-30_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.359.15 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.45 exceeds 0.50*ATR (0.29) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=65) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=83495) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=20.05 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=359.15, trigger=360.49 (PDL=360.60), day_high=362.35, chase=1.45/0.29 | close<=360.49 (PDL-0.03%), day_high>=360.49, chase<=0.29 | Extended chase: PDL-close 1.45 exceeds 0.50*ATR (0.29) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=359.87 (0.20%), target=357.71, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:30, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=65) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.61x (15d_median=83495) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=83495) with Day RVOL 0.49x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=359.15, vwap=360.19 (aligned_diff=+0.289%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

## 6. Complete AWS S3 Micro Scan File Inventory (31 Compiled Micro Files)

| Bar | Micro S3 File Name | Checked | Speed | Regime | Arm | Eval (P/R) | Evaluated Signals |
| :---: | :--- | :---: | ---: | :--- | ---: | :---: | :--- |
| 11:40 | 11-40_Scan_71Stocks_5Signals_0Passed.json | 15:42:15 | 439 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 11:40-TMPV-#1 (rejected), 11:40-RBLBANK-#2 (rejected), 11:40-ASHOKLEY-#3 (rejected), 11:40-M&M-#4 (rejected), 11:40-FEDERALBNK-#5 (rejected) |
| 11:45 | 11-45_Scan_71Stocks_5Signals_0Passed.json | 15:42:16 | 619 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 11:45-TMPV-#1 (rejected), 11:45-RBLBANK-#2 (rejected), 11:45-M&M-#3 (rejected), 11:45-ASHOKLEY-#4 (rejected), 11:45-FEDERALBNK-#5 (rejected) |
| 11:50 | 11-50_Scan_71Stocks_6Signals_0Passed.json | 15:42:18 | 815 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 11:50-TMPV-#1 (rejected), 11:50-RBLBANK-#2 (rejected), 11:50-ASHOKLEY-#3 (rejected), 11:50-M&M-#4 (rejected), 11:50-MOTHERSON-#5 (rejected), 11:50-FEDERALBNK-#6 (rejected) |
| 11:55 | 11-55_Scan_71Stocks_7Signals_0Passed.json | 15:42:19 | 549 ms | TREND_DOWN | 7 | 7 (0P / 7R) | 11:55-INDIANB-#1 (rejected), 11:55-RBLBANK-#2 (rejected), 11:55-TMPV-#3 (rejected), 11:55-MOTHERSON-#4 (rejected), 11:55-M&M-#5 (rejected), 11:55-ASHOKLEY-#6 (rejected), 11:55-FEDERALBNK-#7 (rejected) |
| 12:00 | 12-00_Scan_71Stocks_7Signals_0Passed.json | 15:42:19 | 528 ms | TREND_DOWN | 7 | 7 (0P / 7R) | 12:00-INDIANB-#1 (rejected), 12:00-TMPV-#2 (rejected), 12:00-RBLBANK-#3 (rejected), 12:00-ASHOKLEY-#4 (rejected), 12:00-M&M-#5 (rejected), 12:00-MOTHERSON-#6 (rejected), 12:00-FEDERALBNK-#7 (rejected) |
| 12:05 | 12-05_Scan_71Stocks_5Signals_0Passed.json | 15:42:21 | 612 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 12:05-TMPV-#1 (rejected), 12:05-MOTHERSON-#2 (rejected), 12:05-M&M-#3 (rejected), 12:05-ASHOKLEY-#4 (rejected), 12:05-FEDERALBNK-#5 (rejected) |
| 12:10 | 12-10_Scan_71Stocks_6Signals_0Passed.json | 15:42:22 | 460 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 12:10-RBLBANK-#1 (rejected), 12:10-TMPV-#2 (rejected), 12:10-MOTHERSON-#3 (rejected), 12:10-FEDERALBNK-#4 (rejected), 12:10-M&M-#5 (rejected), 12:10-ASHOKLEY-#6 (rejected) |
| 12:15 | 12-15_Scan_71Stocks_8Signals_0Passed.json | 15:42:23 | 660 ms | TREND_DOWN | 8 | 8 (0P / 8R) | 12:15-RBLBANK-#1 (rejected), 12:15-TMPV-#2 (rejected), 12:15-ICICIBANK-#3 (rejected), 12:15-AXISBANK-#4 (rejected), 12:15-MOTHERSON-#5 (rejected), 12:15-M&M-#6 (rejected), 12:15-ASHOKLEY-#7 (rejected), 12:15-FEDERALBNK-#8 (rejected) |
| 12:20 | 12-20_Scan_71Stocks_9Signals_0Passed.json | 15:42:24 | 809 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 12:20-KOTAKBANK-#1 (rejected), 12:20-TMPV-#2 (rejected), 12:20-RBLBANK-#3 (rejected), 12:20-ICICIBANK-#4 (rejected), 12:20-ASHOKLEY-#5 (rejected), 12:20-M&M-#6 (rejected), 12:20-MOTHERSON-#7 (rejected), 12:20-AXISBANK-#8 (rejected), 12:20-FEDERALBNK-#9 (rejected) |
| 12:25 | 12-25_Scan_71Stocks_7Signals_0Passed.json | 15:42:25 | 538 ms | TREND_DOWN | 7 | 7 (0P / 7R) | 12:25-RBLBANK-#1 (rejected), 12:25-TMPV-#2 (rejected), 12:25-ICICIBANK-#3 (rejected), 12:25-MOTHERSON-#4 (rejected), 12:25-ASHOKLEY-#5 (rejected), 12:25-M&M-#6 (rejected), 12:25-FEDERALBNK-#7 (rejected) |
| 12:30 | 12-30_Scan_71Stocks_7Signals_0Passed.json | 15:42:25 | 590 ms | TREND_DOWN | 7 | 7 (0P / 7R) | 12:30-RBLBANK-#1 (rejected), 12:30-ICICIBANK-#2 (rejected), 12:30-TMPV-#3 (rejected), 12:30-MOTHERSON-#4 (rejected), 12:30-M&M-#5 (rejected), 12:30-ASHOKLEY-#6 (rejected), 12:30-FEDERALBNK-#7 (rejected) |
| 12:35 | 12-35_Scan_71Stocks_6Signals_0Passed.json | 15:42:26 | 559 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 12:35-TMPV-#1 (rejected), 12:35-ICICIBANK-#2 (rejected), 12:35-MOTHERSON-#3 (rejected), 12:35-ASHOKLEY-#4 (rejected), 12:35-M&M-#5 (rejected), 12:35-FEDERALBNK-#6 (rejected) |
| 12:40 | 12-40_Scan_71Stocks_5Signals_0Passed.json | 15:42:27 | 493 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 12:40-TMPV-#1 (rejected), 12:40-ICICIBANK-#2 (rejected), 12:40-FEDERALBNK-#3 (rejected), 12:40-M&M-#4 (rejected), 12:40-ASHOKLEY-#5 (rejected) |
| 12:45 | 12-45_Scan_71Stocks_6Signals_0Passed.json | 15:42:28 | 542 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 12:45-RBLBANK-#1 (rejected), 12:45-ICICIBANK-#2 (rejected), 12:45-TMPV-#3 (rejected), 12:45-FEDERALBNK-#4 (rejected), 12:45-ASHOKLEY-#5 (rejected), 12:45-M&M-#6 (rejected) |
| 12:50 | 12-50_Scan_71Stocks_6Signals_0Passed.json | 15:42:29 | 446 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 12:50-RBLBANK-#1 (rejected), 12:50-TMPV-#2 (rejected), 12:50-ICICIBANK-#3 (rejected), 12:50-ASHOKLEY-#4 (rejected), 12:50-M&M-#5 (rejected), 12:50-FEDERALBNK-#6 (rejected) |
| 12:55 | 12-55_Scan_71Stocks_6Signals_0Passed.json | 15:42:29 | 581 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 12:55-RBLBANK-#1 (rejected), 12:55-TMPV-#2 (rejected), 12:55-ICICIBANK-#3 (rejected), 12:55-M&M-#4 (rejected), 12:55-FEDERALBNK-#5 (rejected), 12:55-ASHOKLEY-#6 (rejected) |
| 13:00 | 13-00_Scan_71Stocks_5Signals_0Passed.json | 15:42:30 | 356 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 13:00-ICICIBANK-#1 (rejected), 13:00-TMPV-#2 (rejected), 13:00-FEDERALBNK-#3 (rejected), 13:00-M&M-#4 (rejected), 13:00-ASHOKLEY-#5 (rejected) |
| 13:05 | 13-05_Scan_71Stocks_5Signals_0Passed.json | 15:42:31 | 423 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 13:05-ICICIBANK-#1 (rejected), 13:05-TMPV-#2 (rejected), 13:05-FEDERALBNK-#3 (rejected), 13:05-M&M-#4 (rejected), 13:05-ASHOKLEY-#5 (rejected) |
| 13:10 | 13-10_Scan_71Stocks_4Signals_0Passed.json | 15:42:31 | 333 ms | TREND_DOWN | 4 | 4 (0P / 4R) | 13:10-TMPV-#1 (rejected), 13:10-ICICIBANK-#2 (rejected), 13:10-M&M-#3 (rejected), 13:10-ASHOKLEY-#4 (rejected) |
| 13:15 | 13-15_Scan_71Stocks_4Signals_0Passed.json | 15:42:32 | 370 ms | TREND_DOWN | 4 | 4 (0P / 4R) | 13:15-TMPV-#1 (rejected), 13:15-ICICIBANK-#2 (rejected), 13:15-M&M-#3 (rejected), 13:15-ASHOKLEY-#4 (rejected) |
| 13:20 | 13-20_Scan_71Stocks_4Signals_0Passed.json | 15:42:33 | 366 ms | TREND_DOWN | 4 | 4 (0P / 4R) | 13:20-TMPV-#1 (rejected), 13:20-ICICIBANK-#2 (rejected), 13:20-M&M-#3 (rejected), 13:20-ASHOKLEY-#4 (rejected) |
| 13:25 | 13-25_Scan_71Stocks_4Signals_0Passed.json | 15:42:33 | 359 ms | TREND_DOWN | 4 | 4 (0P / 4R) | 13:25-ICICIBANK-#1 (rejected), 13:25-TMPV-#2 (rejected), 13:25-M&M-#3 (rejected), 13:25-ASHOKLEY-#4 (rejected) |
| 13:30 | 13-30_Scan_71Stocks_5Signals_0Passed.json | 15:42:34 | 429 ms | TREND_DOWN | 5 | 5 (0P / 5R) | 13:30-TMPV-#1 (rejected), 13:30-MOTHERSON-#2 (rejected), 13:30-ICICIBANK-#3 (rejected), 13:30-M&M-#4 (rejected), 13:30-ASHOKLEY-#5 (rejected) |
| 13:35 | 13-35_Scan_71Stocks_6Signals_0Passed.json | 15:42:35 | 549 ms | TREND_DOWN | 6 | 6 (0P / 6R) | 13:35-MOTHERSON-#1 (rejected), 13:35-ICICIBANK-#2 (rejected), 13:35-TMPV-#3 (rejected), 13:35-FEDERALBNK-#4 (rejected), 13:35-M&M-#5 (rejected), 13:35-ASHOKLEY-#6 (rejected) |
| 14:05 | 14-05_Scan_71Stocks_9Signals_0Passed.json | 15:42:36 | 655 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 14:05-RBLBANK-#1 (rejected), 14:05-BHARATFORG-#2 (rejected), 14:05-ICICIBANK-#3 (rejected), 14:05-TMPV-#4 (rejected), 14:05-ASHOKLEY-#5 (rejected), 14:05-MOTHERSON-#6 (rejected), 14:05-M&M-#7 (rejected), 14:05-AXISBANK-#8 (rejected), 14:05-FEDERALBNK-#9 (rejected) |
| 14:10 | 14-10_Scan_71Stocks_12Signals_0Passed.json | 15:42:37 | 845 ms | TREND_DOWN | 12 | 12 (0P / 12R) | 14:10-NATIONALUM-#1 (rejected), 14:10-RBLBANK-#2 (rejected), 14:10-BHARATFORG-#3 (rejected), 14:10-SAIL-#4 (rejected), 14:10-ADANIGREEN-#5 (rejected), 14:10-ICICIBANK-#6 (rejected), 14:10-MOTHERSON-#7 (rejected), 14:10-AXISBANK-#8 (rejected), 14:10-JINDALSTEL-#9 (rejected), 14:10-TMPV-#10 (rejected), 14:10-M&M-#11 (rejected), 14:10-HINDALCO-#12 (rejected) |
| 14:15 | 14-15_Scan_71Stocks_11Signals_0Passed.json | 15:42:39 | 985 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 14:15-NATIONALUM-#1 (rejected), 14:15-BHARATFORG-#2 (rejected), 14:15-SAIL-#3 (rejected), 14:15-ADANIGREEN-#4 (rejected), 14:15-ICICIBANK-#5 (rejected), 14:15-AXISBANK-#6 (rejected), 14:15-MOTHERSON-#7 (rejected), 14:15-JINDALSTEL-#8 (rejected), 14:15-HINDALCO-#9 (rejected), 14:15-FEDERALBNK-#10 (rejected), 14:15-M&M-#11 (rejected) |
| 14:20 | 14-20_Scan_71Stocks_10Signals_0Passed.json | 15:42:44 | 859 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 14:20-NATIONALUM-#1 (rejected), 14:20-BHARATFORG-#2 (rejected), 14:20-SAIL-#3 (rejected), 14:20-ADANIGREEN-#4 (rejected), 14:20-ICICIBANK-#5 (rejected), 14:20-MOTHERSON-#6 (rejected), 14:20-JINDALSTEL-#7 (rejected), 14:20-HINDALCO-#8 (rejected), 14:20-FEDERALBNK-#9 (rejected), 14:20-M&M-#10 (rejected) |
| 14:25 | 14-25_Scan_71Stocks_11Signals_0Passed.json | 15:42:46 | 787 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 14:25-NATIONALUM-#1 (rejected), 14:25-RBLBANK-#2 (rejected), 14:25-BHARATFORG-#3 (rejected), 14:25-SAIL-#4 (rejected), 14:25-ADANIGREEN-#5 (rejected), 14:25-ICICIBANK-#6 (rejected), 14:25-HINDALCO-#7 (rejected), 14:25-MOTHERSON-#8 (rejected), 14:25-JINDALSTEL-#9 (rejected), 14:25-M&M-#10 (rejected), 14:25-FEDERALBNK-#11 (rejected) |
| 14:30 | 14-30_Scan_71Stocks_9Signals_0Passed.json | 15:42:47 | 688 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 14:30-NATIONALUM-#1 (rejected), 14:30-SAIL-#2 (rejected), 14:30-ADANIGREEN-#3 (rejected), 14:30-ICICIBANK-#4 (rejected), 14:30-MOTHERSON-#5 (rejected), 14:30-JINDALSTEL-#6 (rejected), 14:30-HINDALCO-#7 (rejected), 14:30-M&M-#8 (rejected), 14:30-FEDERALBNK-#9 (rejected) |
| 15:30 | 15-30_Scan_71Stocks_0Signals_0Passed.json | 15:42:48 | 24 ms | CHOPPY | 0 | 0 (0P / 0R) | - |

# AWS S3 MACRO COMPILED DRY-TESTING REPORT — 2026-11-12 (09:30 to 15:30 IST)

> **Mode:** `DRYRUN` | **Testing Date:** `2026-11-12` | **Window:** `09:30 IST` to `15:30 IST` | **S3 Bucket:** `sunil-trading-signals` (`ap-south-2`)

## Architecture, File Naming & Strategy Configuration

- **Macro PDF File (Compiled):** `scans/2026-11-12/MACRO_DRYRUN_2026-11-12_09-30_to_15-30_37Scans_322Signals_1Passed.pdf`
- **Macro Markdown File (Compiled):** `scans/2026-11-12/MACRO_DRYRUN_2026-11-12_09-30_to_15-30_37Scans_322Signals_1Passed.md`
- **Micro S3 Files (Alag-Alag Har 5m Candle):** `scans/2026-11-12/<HH-MM>_Scan_71Stocks_<S>Signals_<P>Passed.json` (Total `37` Micro JSON files)
- **Live vs Dry Testing Rule:** Live trading candle-by-candle real time chalta hai, isliye live me sirf Micro files banti hain (Macro nahi). Dry Testing me poora date + time period replay hota hai, isliye Micro files ke saath ye Macro `.md` + `.pdf` files banti hain.
- **Context Note:** Compiled from 37 Micro 5m S3 scans for 2026-11-12 (09:30-15:30 IST).

### Strategy: `PDH Breakout` (`strategies/pdh_breakout_v1.002.py`)

- **Timeframe / Lookback:** `5m` | Lookback `50` bars | Sides `LONG, SHORT` | Active Regimes `TREND_UP, TREND_DOWN` (`CHOPPY` blocked)
- **Strategy Params:** `entry_start=09:15`, `entry_cutoff=14:30`, `squareoff_time=15:15`, `vwap_tolerance_pct=0.0005`, `buffer_pct=0.0003`, `vol_mult=1.2`, `vol_mult_strong=1.5`, `vol_baseline_sessions=15`, `rvol_min=0.65`, `rvol_strong=1.0`, `sector_rs_threshold_pct=0.25`, `min_confidence_score=70.0`, `max_chase_atr=0.5`, `atr_length=14`, `atr_stop_mult=0.5`, `min_stop_pct=0.002`, `max_stop_pct=0.015`, `target_r=2.0`, `min_rr=1.0`, `breakeven_at_r=1.0`, `cooldown_bars=3`, `adx_min=18.0`, `block_on_raw_choppy=True`, `breakeven_offset_pct=0.0`, `max_open_positions=5`, `min_capital=10000.0`, `require_level_test=True`, `risk_per_trade_pct=0.01`
- **Risk Rules:** Capital `Rs.50,000` | Product `MIS` (`5.0x`) | Risk/Trade `Rs.500` (Min `Rs.300`) | Notional Cap `Rs.83,333` | Max Open `3` | Max/Sector `2` | Max/Day `6` | Daily Loss Limit `Rs.1,500`

## 1. Macro Executive Summary & 8-Check Bottleneck Analysis

| Metric | Value | Metric | Value |
| :--- | :--- | :--- | :--- |
| Testing Date & Window | 2026-11-12 (09:30 - 15:30 IST) | Micro S3 Scans Compiled | 37 JSON files (71 kept stocks/scan) |
| Total Signals Evaluated | 322 signals | Passed (WOULD TRADE) | 1 signal(s) (0.3%) |
| Rejected Signals | 321 signals (99.7%) | Regimes Observed | TREND_UP:8, TREND_DOWN:28, CHOPPY:1 |

### Simulated Trade Execution & Outcome

- Trade Event: [Dry run 2026-11-12] 09:55 OPENED LONG NATIONALUM x251 @ ₹331.35 (SL ₹329.55, Tgt ₹334.95, R:R 1:2.00)
- Trade Event: [Dry run 2026-11-12] 10:10 CLOSED LONG NATIONALUM (STOP) In ₹331.35 → Out ₹329.50 | Net ₹-548.87 (-1.03R)
- Session Summary Log: Dry run complete for 2026-11-12 (09:15–15:30): 75 bars, 1 would trade, 321 rejected | Trades: 1, Net P&L: ₹-548.87 (-1.10R). Bars discarded.

### Time-of-Day Breakdown (IST)

| Time Period (IST) | S3 Scans | Signals Eval | Passed | Rejected | Pass % |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Morning (09:15 - 11:30) | 8 | 41 | 1 | 40 | 2.4% |
| Midday (11:30 - 13:30) | 18 | 187 | 0 | 187 | 0.0% |
| Afternoon (13:30 - 15:30) | 11 | 94 | 0 | 94 | 0.0% |

### 8-Check Bottleneck Analysis (All Signals Combined)

| Step | Check Name | Passed | Failed | Pass % | Kya Samjha (Bottleneck Insight) |
| :---: | :--- | ---: | ---: | ---: | :--- |
| #1 | HG1_REGIME_ALIGNMENT | 322 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #2 | HG2_BREAKOUT_TRIGGER | 23 | 299 | 7.1% | MAIN BOTTLENECK (299 fails: 299 <=14:15, 0 >14:15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | 197 | 125 | 61.2% | Moderate filter (125 fails: 125 <=14:15, 0 >14:15) |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | 103 | 219 | 32.0% | Moderate filter (219 fails: 219 <=14:15, 0 >14:15) |
| #5 | WC1_SLOT_VOLUME | 143 | 179 | 44.4% | Moderate filter (179 fails: 179 <=14:15, 0 >14:15) |
| #6 | WC2_DAY_RVOL | 192 | 130 | 59.6% | Moderate filter (130 fails: 130 <=14:15, 0 >14:15) |
| #7 | WC3_VWAP_ALIGNMENT | 308 | 14 | 95.7% | Moderate filter (14 fails: 14 <=14:15, 0 >14:15) |
| #8 | WC4_SECTOR_STRENGTH | 322 | 0 | 100.0% | 100% pass - koi rukawat nahi aayi |
| #9 | CG_WEIGHTED_CONFIDENCE | 142 | 180 | 44.1% | Moderate filter (180 fails: 180 <=14:15, 0 >14:15) |
| #10 | Sizing & Risk Gate | 318 | 4 | 98.8% | Moderate filter (4 fails: 4 <=14:15, 0 >14:15) |

## 2. Market Regime Dissection — Engine Ne Market Ko 'Kya Samjha' Aur 'Kyun Samjha'

### Box A: Engine Ka Current Formula / Approach (`engine/regime.py` + `config.yaml`)

1. **ADX(14) on 5m NIFTY:** Agar `ADX < 20` ho → Weak Trend / Choppy Vote #1.
2. **Session Mean & Crosses(12):** Typical Price `(H+L+C)/3` ka expanding mean from `09:15`. Last 12 bars me close `>= 4` baar Session Mean cross kare → Choppy Vote #2.
3. **Universe Breadth (Adv/Dec vs PDC):** Agar `0.80 <= Breadth <= 1.25` ho → Choppy Vote #3 (`>1.0` Bullish, `<1.0` Bearish).
4. **Decision Rule:** Agar `>= 2` Choppy Votes lage → `Raw = CHOPPY`. Warna agar `NIFTY Close > Session Mean & Breadth > 1.0` → `Raw = TREND_UP`; agar `NIFTY Close < Session Mean & Breadth < 1.0` → `Raw = TREND_DOWN`; warna (dono disagree karein) → `Raw = CHOPPY`.
5. **2-Bar Confirmation:** Active Regime tabhi badalta hai jab naya Raw Regime lagatar `2` consecutive 5m bars (`confirm_bars=2`) par aaye.

### Box B: Real Data Se Nikle Key Approach Insights (Baad Me Tune Karne Ke Liye)

- 1. Low-ADX Trend Calls: Is period me 3/37 scans me ADX(14) < 20 tha, fir bhi engine ne market ko TREND mana (kyunki Crosses < 4 aur Breadth 0.80-1.25 ke bahar tha, so sirf 1/3 choppy vote laga).
- 2. Raw vs Active (2-Bar Delay): 0/37 scans me Raw Regime Active Regime se alag tha (None).
- 3. 'Else' Branch CHOPPY Triggers: 0/37 scans me Choppy Votes < 2 hone ke bawajood Raw=CHOPPY aaya kyunki NIFTY Close Session Mean ke doosri taraf gaya jabki Breadth alag side thi (None).
- 4. Note on Missing Bar Gaps: Jahan 5m bar par 0 stocks ARMED the (ya regime CHOPPY tha), wahan S3 me alag signal-scan JSON save nahi hota (isliye activity feed me unka summary dikhta hai, aur last bar hamesha save hota hai).

| Time | NIFTY% | ADX14 | SessMean | Cross | Breadth (A/D) | Kya Samjha | Kyun Samjha (Exact Inputs & Rule) |
| :---: | ---: | ---: | ---: | :---: | :---: | :--- | :--- |
| 09:30 | +0.27% | 25.70 | 25287.5 | 0 | 1.448 (42/29) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25287.53) & Breadth 1.448 > 1.0 -> Raw=TREND_UP. |
| 09:35 | +0.32% | 24.74 | 25299.0 | 0 | 1.258 (39/31) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25298.99) & Breadth 1.258 > 1.0 -> Raw=TREND_UP. |
| 09:40 | +0.37% | 23.48 | 25307.7 | 0 | 2.087 (48/23) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25307.72) & Breadth 2.087 > 1.0 -> Raw=TREND_UP. |
| 09:45 | +0.36% | 22.24 | 25314.5 | 0 | 1.958 (47/24) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25314.51) & Breadth 1.958 > 1.0 -> Raw=TREND_UP. |
| 09:50 | +0.33% | 21.87 | 25317.2 | 0 | 1.536 (43/28) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25317.2) & Breadth 1.536 > 1.0 -> Raw=TREND_UP. |
| 09:55 | +0.38% | 21.15 | 25320.8 | 0 | 1.800 (45/25) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25320.77) & Breadth 1.8 > 1.0 -> Raw=TREND_UP. |
| 10:00 | +0.46% | 20.06 | 25325.6 | 0 | 1.840 (46/25) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 0/3 (<2); NIFTY > SessMean (25325.61) & Breadth 1.84 > 1.0 -> Raw=TREND_UP. |
| 10:05 | +0.44% | 18.79 | 25330.0 | 0 | 1.840 (46/25) | Active: TREND_UP<br>(Raw: TREND_UP) | Choppy 1/3 (<2); NIFTY > SessMean (25329.99) & Breadth 1.84 > 1.0 -> Raw=TREND_UP. [Note: ADX=18.79<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 11:50 | +0.10% | 27.73 | 25324.1 | 0 | 0.842 (32/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25324.13) & Breadth 0.842 < 1.0 -> Raw=TREND_DOWN. |
| 11:55 | +0.11% | 28.43 | 25322.8 | 0 | 0.919 (34/37) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25322.84) & Breadth 0.919 < 1.0 -> Raw=TREND_DOWN. |
| 12:00 | +0.05% | 29.33 | 25321.3 | 0 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25321.32) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 12:05 | +0.01% | 30.45 | 25319.6 | 0 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25319.63) & Breadth 0.821 < 1.0 -> Raw=TREND_DOWN. |
| 12:10 | -0.03% | 32.23 | 25317.5 | 0 | 0.865 (32/37) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25317.5) & Breadth 0.865 < 1.0 -> Raw=TREND_DOWN. |
| 12:15 | -0.13% | 34.02 | 25315.1 | 0 | 0.732 (30/41) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25315.08) & Breadth 0.732 < 1.0 -> Raw=TREND_DOWN. |
| 12:20 | -0.09% | 35.90 | 25312.7 | 0 | 0.690 (29/42) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25312.68) & Breadth 0.69 < 1.0 -> Raw=TREND_DOWN. |
| 12:25 | -0.07% | 36.73 | 25310.7 | 0 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25310.73) & Breadth 0.821 < 1.0 -> Raw=TREND_DOWN. |
| 12:30 | -0.08% | 37.79 | 25308.7 | 0 | 0.842 (32/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25308.74) & Breadth 0.842 < 1.0 -> Raw=TREND_DOWN. |
| 12:35 | -0.12% | 38.77 | 25306.7 | 0 | 0.919 (34/37) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25306.72) & Breadth 0.919 < 1.0 -> Raw=TREND_DOWN. |
| 12:40 | -0.13% | 39.87 | 25304.7 | 0 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25304.66) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 12:45 | -0.11% | 40.97 | 25302.7 | 0 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25302.72) & Breadth 0.821 < 1.0 -> Raw=TREND_DOWN. |
| 13:00 | -0.01% | 37.10 | 25299.1 | 0 | 0.972 (35/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25299.08) & Breadth 0.972 < 1.0 -> Raw=TREND_DOWN. |
| 13:05 | +0.02% | 35.47 | 25298.2 | 0 | 0.972 (35/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25298.17) & Breadth 0.972 < 1.0 -> Raw=TREND_DOWN. |
| 13:10 | +0.05% | 33.77 | 25297.3 | 0 | 0.972 (35/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25297.35) & Breadth 0.972 < 1.0 -> Raw=TREND_DOWN. |
| 13:15 | -0.01% | 31.63 | 25296.5 | 0 | 0.944 (34/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25296.49) & Breadth 0.944 < 1.0 -> Raw=TREND_DOWN. |
| 13:20 | -0.10% | 30.27 | 25295.3 | 0 | 0.732 (30/41) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25295.28) & Breadth 0.732 < 1.0 -> Raw=TREND_DOWN. |
| 13:25 | -0.11% | 29.13 | 25294.0 | 0 | 0.750 (30/40) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 0/3 (<2); NIFTY < SessMean (25293.97) & Breadth 0.75 < 1.0 -> Raw=TREND_DOWN. |
| 13:30 | -0.07% | 27.54 | 25292.8 | 0 | 0.821 (32/39) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25292.83) & Breadth 0.821 < 1.0 -> Raw=TREND_DOWN. |
| 13:35 | -0.03% | 25.74 | 25291.9 | 0 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25291.91) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 13:40 | +0.04% | 24.89 | 25291.2 | 0 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25291.25) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 13:45 | -0.00% | 24.09 | 25290.6 | 0 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25290.61) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 13:50 | +0.05% | 23.42 | 25290.1 | 0 | 0.842 (32/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25290.07) & Breadth 0.842 < 1.0 -> Raw=TREND_DOWN. |
| 13:55 | +0.07% | 23.45 | 25289.8 | 0 | 0.919 (34/37) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25289.78) & Breadth 0.919 < 1.0 -> Raw=TREND_DOWN. |
| 14:00 | -0.02% | 22.22 | 25289.2 | 0 | 0.892 (33/37) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25289.2) & Breadth 0.892 < 1.0 -> Raw=TREND_DOWN. |
| 14:05 | -0.01% | 21.09 | 25288.6 | 0 | 0.868 (33/38) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | Choppy 1/3 (<2); NIFTY < SessMean (25288.6) & Breadth 0.868 < 1.0 -> Raw=TREND_DOWN. |
| 14:10 | +0.01% | 19.88 | 25288.0 | 0 | 0.972 (35/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | 2/3 Choppy votes (ADX 19.88<20, Breadth 0.972 in 0.80-1.25) -> Raw=CHOPPY. [Note: ADX=19.88<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 14:15 | +0.02% | 18.76 | 25287.6 | 0 | 0.944 (34/36) | Active: TREND_DOWN<br>(Raw: TREND_DOWN) | 2/3 Choppy votes (ADX 18.76<20, Breadth 0.944 in 0.80-1.25) -> Raw=CHOPPY. [Note: ADX=18.76<20 tha, fir bhi TREND mana kyunki 2/3 votes nahi lage] |
| 15:30 | +0.18% | 17.11 | 25282.2 | 1 | 1.152 (38/33) | Active: CHOPPY<br>(Raw: CHOPPY) | 2/3 Choppy votes (ADX 17.11<20, Breadth 1.152 in 0.80-1.25) -> Raw=CHOPPY. |

## 3. Sector Rotation Dissection — Engine Ne Sectors Ko 'Kya Samjha' Aur 'Kyun Samjha'

> `Sector Return % = median(member return vs PDC)` | `RS % = Sector Return % - NIFTY %` | `RS >= +0.25% = STRONG`, `RS <= -0.25% = WEAK`.

| Sector (Eligible) | STRONG Scans | WEAK Scans | NEUTRAL Scans | RS % Range (Period) | Avg RS % |
| :--- | ---: | ---: | ---: | :---: | ---: |
| Realty | 37 | 0 | 0 | +0.50% to +4.13% | +3.10% |
| Pvt Bank | 37 | 0 | 0 | +0.44% to +0.75% | +0.60% |
| PSU Bank | 21 | 6 | 10 | -0.45% to +0.93% | +0.31% |
| Metal | 20 | 0 | 17 | -0.18% to +0.62% | +0.26% |
| FMCG | 0 | 29 | 8 | -0.99% to +0.05% | -0.61% |
| IT | 0 | 36 | 1 | -0.99% to -0.18% | -0.73% |
| Auto | 2 | 29 | 6 | -1.56% to +0.32% | -0.86% |
| Pharma | 0 | 37 | 0 | -1.37% to -0.54% | -0.86% |
| Energy | 0 | 37 | 0 | -1.37% to -0.70% | -1.14% |

### Sector Snapshot @ 09:30 IST | Regime: `TREND_UP` | NIFTY: `+0.27%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | Pvt Bank | 9 | +1.02% | +0.75% | STRONG | Rank #1 & RS +0.75% >= +0.25% (Ret +1.02% vs NIFTY +0.27%) -> STRONG (LONG allowed) |
| #2 | Realty | 6 | +0.77% | +0.50% | STRONG | Rank #2 & RS +0.50% >= +0.25% (Ret +0.77% vs NIFTY +0.27%) -> STRONG (LONG allowed) |
| #3 | FMCG | 10 | +0.32% | +0.05% | NEUTRAL | Rank #3, RS +0.05% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #4 | Metal | 9 | +0.28% | +0.01% | NEUTRAL | Rank #4, RS +0.01% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | Auto | 5 | +0.20% | -0.07% | NEUTRAL | Rank #5, RS -0.07% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | PSU Bank | 7 | -0.15% | -0.42% | WEAK | Rank #6 & RS -0.42% <= -0.25% (Ret -0.15% vs NIFTY +0.27%) -> WEAK (SHORT allowed) |
| #7 | IT | 9 | -0.32% | -0.59% | WEAK | Rank #7 & RS -0.59% <= -0.25% (Ret -0.32% vs NIFTY +0.27%) -> WEAK (SHORT allowed) |
| #8 | Pharma | 7 | -0.38% | -0.65% | WEAK | Rank #8 & RS -0.65% <= -0.25% (Ret -0.38% vs NIFTY +0.27%) -> WEAK (SHORT allowed) |
| #9 | Energy | 9 | -0.43% | -0.70% | WEAK | Rank #9 & RS -0.70% <= -0.25% (Ret -0.43% vs NIFTY +0.27%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 09:55 IST | Regime: `TREND_UP` | NIFTY: `+0.38%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | Realty | 6 | +2.11% | +1.73% | STRONG | Rank #1 & RS +1.73% >= +0.25% (Ret +2.11% vs NIFTY +0.38%) -> STRONG (LONG allowed) |
| #2 | Pvt Bank | 9 | +1.10% | +0.72% | STRONG | Rank #2 & RS +0.72% >= +0.25% (Ret +1.10% vs NIFTY +0.38%) -> STRONG (LONG allowed) |
| #3 | Metal | 9 | +0.64% | +0.26% | STRONG | Rank #3 & RS +0.26% >= +0.25% (Ret +0.64% vs NIFTY +0.38%) -> STRONG (LONG allowed) |
| #4 | Auto | 5 | +0.50% | +0.12% | NEUTRAL | Rank #4, RS +0.12% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | FMCG | 10 | +0.20% | -0.18% | NEUTRAL | Rank #5, RS -0.18% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #6 | PSU Bank | 7 | +0.03% | -0.35% | WEAK | Rank #6 & RS -0.35% <= -0.25% (Ret +0.03% vs NIFTY +0.38%) -> WEAK (SHORT allowed) |
| #7 | IT | 9 | -0.19% | -0.57% | WEAK | Rank #7 & RS -0.57% <= -0.25% (Ret -0.19% vs NIFTY +0.38%) -> WEAK (SHORT allowed) |
| #8 | Pharma | 7 | -0.30% | -0.68% | WEAK | Rank #8 & RS -0.68% <= -0.25% (Ret -0.30% vs NIFTY +0.38%) -> WEAK (SHORT allowed) |
| #9 | Energy | 9 | -0.55% | -0.93% | WEAK | Rank #9 & RS -0.93% <= -0.25% (Ret -0.55% vs NIFTY +0.38%) -> WEAK (SHORT allowed) |

### Sector Snapshot @ 15:30 IST | Regime: `CHOPPY` | NIFTY: `+0.18%`

| Rank | Sector | Stocks | Med Ret% | RS % | Kya Samjha | Kyun Samjha (RS Formula & Cut) |
| :---: | :--- | ---: | ---: | ---: | :---: | :--- |
| #1 | Realty | 6 | +4.31% | +4.13% | STRONG | Rank #1 & RS +4.13% >= +0.25% (Ret +4.31% vs NIFTY +0.18%) -> STRONG (LONG allowed) |
| #2 | PSU Bank | 7 | +1.09% | +0.91% | STRONG | Rank #2 & RS +0.91% >= +0.25% (Ret +1.09% vs NIFTY +0.18%) -> STRONG (LONG allowed) |
| #3 | Pvt Bank | 9 | +0.71% | +0.53% | STRONG | Rank #3 & RS +0.53% >= +0.25% (Ret +0.71% vs NIFTY +0.18%) -> STRONG (LONG allowed) |
| #4 | Metal | 9 | +0.12% | -0.06% | NEUTRAL | Rank #4, RS -0.06% within +/-0.25% threshold -> NEUTRAL (Filtered) |
| #5 | IT | 9 | -0.33% | -0.51% | WEAK | Rank #5 & RS -0.51% <= -0.25% (Ret -0.33% vs NIFTY +0.18%) -> WEAK (SHORT allowed) |
| #6 | FMCG | 10 | -0.59% | -0.77% | WEAK | Rank #6 & RS -0.77% <= -0.25% (Ret -0.59% vs NIFTY +0.18%) -> WEAK (SHORT allowed) |
| #7 | Auto | 5 | -0.67% | -0.85% | WEAK | Rank #7 & RS -0.85% <= -0.25% (Ret -0.67% vs NIFTY +0.18%) -> WEAK (SHORT allowed) |
| #8 | Pharma | 7 | -0.71% | -0.89% | WEAK | Rank #8 & RS -0.89% <= -0.25% (Ret -0.71% vs NIFTY +0.18%) -> WEAK (SHORT allowed) |
| #9 | Energy | 9 | -1.19% | -1.37% | WEAK | Rank #9 & RS -1.37% <= -0.25% (Ret -1.19% vs NIFTY +0.18%) -> WEAK (SHORT allowed) |

## 4. Scanner Funnel & Complete 71-Stock Dissection ('Kya Samjha' & 'Kyun Samjha')

> Showing active TREND scan @ 09:55 (kyunki closing scan @ 15:30 par koi actionable candidate nahi tha).

- **Funnel @ 09:55:** Universe `104` -> Kept `71` (Dropped `33`) -> Sector Filtered `47` -> Far (>0.5 ATR) `3` -> Outside Top-15 `6` -> Shortlisted `15` -> Armed `7` -> Evaluated `7` (`1` Passed)
- **Most Frequently ARMED Stocks (37 Scans):** TCS (28x), WIPRO (28x), AUROPHARMA (27x), CIPLA (23x), NESTLEIND (23x), TMPV (21x), TATAPOWER (21x), MARICO (21x), TATACONSUM (19x), POWERGRID (15x), BRITANNIA (13x), TECHM (13x)
- **Most Frequently SHORTLISTED (Near Arm) Stocks:** GAIL (24x), INFY (22x), M&M (18x), TECHM (15x), ASHOKLEY (13x), UBL (10x), TATACONSUM (9x), INDUSINDBK (8x), RBLBANK (8x), GODREJPROP (7x), MARICO (7x), TMPV (7x)

| Try# | Symbol (Sector) | Stage (Kya) | Levels (Rs.) | Kyun Samjha (Why Taken / Why Not Taken) + Min Condition |
| :---: | :--- | :---: | :--- | :--- |
| #1 | AUBANK<br>(Pvt Bank: STRONG) | ARMED | LTP: 975.20<br>PDH: 971.25<br>PDL: 934.5<br>ATR: 29.83 | ARMED par Signal REJECTED (7/10 checks pass, 3 fail): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.95 exceeds 0.50*ATR (1.95) \| #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.02x (15d median=33648) with Day RVOL 1.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge \| #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹971.25 ke 0.50 ATR (₹14.91) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹971.54) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #2 | HINDALCO<br>(Metal: STRONG) | ARMED | LTP: 968.15<br>PDH: 965.0<br>PDL: 946.7<br>ATR: 25.79 | ARMED par Signal REJECTED (8/10 checks pass, 2 fail): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.15 exceeds 0.50*ATR (1.23) \| #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=10)<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹965.00 ke 0.50 ATR (₹12.89) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹965.29) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #3 | JSWSTEEL<br>(Metal: STRONG) | ARMED | LTP: 1365.00<br>PDH: 1364.5<br>PDL: 1343.7<br>ATR: 30.75 | ARMED par Signal REJECTED (9/10 checks pass, 1 fail): #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1364.50 ke 0.50 ATR (₹15.38) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1364.91) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #4 | KOTAKBANK<br>(Pvt Bank: STRONG) | ARMED | LTP: 492.45<br>PDH: 490.9<br>PDL: 481.5<br>ATR: 9.75 | ARMED par Signal REJECTED (8/10 checks pass, 2 fail): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.55 exceeds 0.50*ATR (0.77) \| #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 2 more bar(s) (unlock_bar=9)<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹490.90 ke 0.50 ATR (₹4.88) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹491.05) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #5 | NATIONALUM<br>(Metal: STRONG) | ARMED | LTP: 331.35<br>PDH: 331.2<br>PDL: 322.75<br>ATR: 10.22 | PASSED (10/10 checks): Entry signal pass hua (ENTER_LONG (score=92/100, R:R 1:2.00)).<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹331.20 ke 0.50 ATR (₹5.11) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹331.30) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #6 | PHOENIXLTD<br>(Realty: STRONG) | ARMED | LTP: 2216.10<br>PDH: 2203.0<br>PDL: 2104.1<br>ATR: 55.05 | ARMED par Signal REJECTED (8/10 checks pass, 2 fail): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 13.10 exceeds 0.50*ATR (4.80) \| #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 2 more bar(s) (unlock_bar=9)<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2203.00 ke 0.50 ATR (₹27.52) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2203.66) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #7 | SAIL<br>(Metal: STRONG) | ARMED | LTP: 179.12<br>PDH: 176.77<br>PDL: 170.69<br>ATR: 5.33 | ARMED par Signal REJECTED (9/10 checks pass, 1 fail): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.35 exceeds 0.50*ATR (0.38)<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹176.77 ke 0.50 ATR (₹2.67) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹176.82) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #8 | DLF<br>(Realty: STRONG) | SHORTLIST | LTP: 756.20<br>PDH: 759.4<br>PDL: 734.2<br>ATR: 17.12 | Top-15 Shortlist me tha (Score 0.83, Prox 0.187 ATR), par Armed nahi hua kyunki LTP ₹756.20 abhi arm level (> ₹759.63) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹759.40 ke 0.50 ATR (₹8.56) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹759.63) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #9 | FEDERALBNK<br>(Pvt Bank: STRONG) | SHORTLIST | LTP: 361.80<br>PDH: 362.0<br>PDL: 344.0<br>ATR: 9.51 | Top-15 Shortlist me tha (Score -0.11, Prox 0.021 ATR), par Armed nahi hua kyunki LTP ₹361.80 abhi arm level (> ₹362.11) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹362.00 ke 0.50 ATR (₹4.75) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹362.11) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #10 | GODREJPROP<br>(Realty: STRONG) | SHORTLIST | LTP: 1838.10<br>PDH: 1851.0<br>PDL: 1787.3<br>ATR: 57.95 | Top-15 Shortlist me tha (Score 1.02, Prox 0.223 ATR), par Armed nahi hua kyunki LTP ₹1838.10 abhi arm level (> ₹1851.56) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1851.00 ke 0.50 ATR (₹28.98) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1851.56) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #11 | INDUSINDBK<br>(Pvt Bank: STRONG) | SHORTLIST | LTP: 911.60<br>PDH: 916.85<br>PDL: 899.75<br>ATR: 24.48 | Top-15 Shortlist me tha (Score -0.01, Prox 0.214 ATR), par Armed nahi hua kyunki LTP ₹911.60 abhi arm level (> ₹917.13) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹916.85 ke 0.50 ATR (₹12.24) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹917.13) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #12 | LODHA<br>(Realty: STRONG) | SHORTLIST | LTP: 1194.10<br>PDH: 1198.8<br>PDL: 1162.5<br>ATR: 40.87 | Top-15 Shortlist me tha (Score 1.15, Prox 0.115 ATR), par Armed nahi hua kyunki LTP ₹1194.10 abhi arm level (> ₹1199.16) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1198.80 ke 0.50 ATR (₹20.43) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1199.16) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #13 | OBEROIRLTY<br>(Realty: STRONG) | SHORTLIST | LTP: 1784.20<br>PDH: 1787.0<br>PDL: 1733.6<br>ATR: 44.64 | Top-15 Shortlist me tha (Score 2.26, Prox 0.063 ATR), par Armed nahi hua kyunki LTP ₹1784.20 abhi arm level (> ₹1787.54) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1787.00 ke 0.50 ATR (₹22.32) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1787.54) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #14 | RBLBANK<br>(Pvt Bank: STRONG) | SHORTLIST | LTP: 393.75<br>PDH: 394.55<br>PDL: 381.65<br>ATR: 11.92 | Top-15 Shortlist me tha (Score 1.32, Prox 0.067 ATR), par Armed nahi hua kyunki LTP ₹393.75 abhi arm level (> ₹394.67) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹394.55 ke 0.50 ATR (₹5.96) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹394.67) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #15 | TATASTEEL<br>(Metal: STRONG) | SHORTLIST | LTP: 189.41<br>PDH: 189.72<br>PDL: 185.99<br>ATR: 5.02 | Top-15 Shortlist me tha (Score -0.38, Prox 0.062 ATR), par Armed nahi hua kyunki LTP ₹189.41 abhi arm level (> ₹189.78) tak nahi pahuncha.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹189.72 ke 0.50 ATR (₹2.51) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹189.78) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #16 | ADANIENT<br>(Metal: STRONG) | OUTSIDE_SHORTLIST | LTP: 2744.80<br>PDH: 2775.1<br>PDL: 2698.0<br>ATR: 68.76 | Level ke paas tha (0.44 ATR <= 0.50 ATR), par Top-15 Shortlist score me nahi aaya.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2775.10 ke 0.50 ATR (₹34.38) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2775.93) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #17 | AXISBANK<br>(Pvt Bank: STRONG) | OUTSIDE_SHORTLIST | LTP: 1349.00<br>PDH: 1360.0<br>PDL: 1326.7<br>ATR: 29.51 | Level ke paas tha (0.37 ATR <= 0.50 ATR), par Top-15 Shortlist score me nahi aaya.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1360.00 ke 0.50 ATR (₹14.76) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1360.41) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #18 | COALINDIA<br>(Metal: STRONG) | OUTSIDE_SHORTLIST | LTP: 405.00<br>PDH: 408.2<br>PDL: 402.4<br>ATR: 8.78 | Level ke paas tha (0.36 ATR <= 0.50 ATR), par Top-15 Shortlist score me nahi aaya.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹408.20 ke 0.50 ATR (₹4.39) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹408.32) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #19 | HDFCBANK<br>(Pvt Bank: STRONG) | OUTSIDE_SHORTLIST | LTP: 810.40<br>PDH: 817.85<br>PDL: 800.55<br>ATR: 16.9 | Level ke paas tha (0.44 ATR <= 0.50 ATR), par Top-15 Shortlist score me nahi aaya.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹817.85 ke 0.50 ATR (₹8.45) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹818.10) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #20 | JINDALSTEL<br>(Metal: STRONG) | OUTSIDE_SHORTLIST | LTP: 1169.10<br>PDH: 1175.2<br>PDL: 1147.2<br>ATR: 26.84 | Level ke paas tha (0.23 ATR <= 0.50 ATR), par Top-15 Shortlist score me nahi aaya.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1175.20 ke 0.50 ATR (₹13.42) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1175.55) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #21 | VEDL<br>(Metal: STRONG) | OUTSIDE_SHORTLIST | LTP: 263.27<br>PDH: 263.97<br>PDL: 260.85<br>ATR: 7.21 | Level ke paas tha (0.10 ATR <= 0.50 ATR), par Top-15 Shortlist score me nahi aaya.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹263.97 ke 0.50 ATR (₹3.60) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹264.05) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #22 | BANDHANBNK<br>(Pvt Bank: STRONG) | FAR_FROM_LEVEL | LTP: 178.30<br>PDH: 173.89<br>PDL: 169.62<br>ATR: 6.13 | Breakout level (PDH ₹173.89) se bahut door tha: Actual distance 0.72 ATR (₹4.41), jabki Shortlist ke liye <= 0.50 ATR (<= ₹3.06) chahiye.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹173.89 ke 0.50 ATR (₹3.06) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹173.94) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #23 | ICICIBANK<br>(Pvt Bank: STRONG) | FAR_FROM_LEVEL | LTP: 1588.90<br>PDH: 1613.5<br>PDL: 1564.0<br>ATR: 33.53 | Breakout level (PDH ₹1613.50) se bahut door tha: Actual distance 0.73 ATR (₹24.60), jabki Shortlist ke liye <= 0.50 ATR (<= ₹16.77) chahiye.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1613.50 ke 0.50 ATR (₹16.77) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1613.98) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #24 | PRESTIGE<br>(Realty: STRONG) | FAR_FROM_LEVEL | LTP: 1659.80<br>PDH: 1625.0<br>PDL: 1572.7<br>ATR: 49.24 | Breakout level (PDH ₹1625.00) se bahut door tha: Actual distance 0.71 ATR (₹34.80), jabki Shortlist ke liye <= 0.50 ATR (<= ₹24.62) chahiye.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1625.00 ke 0.50 ATR (₹24.62) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1625.49) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #25 | ADANIGREEN<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 1421.00<br>PDH: 1479.0<br>PDL: 1398.4<br>ATR: 41.99 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1479.00 ke 0.50 ATR (₹21.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1479.44) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #26 | ASHOKLEY<br>(Auto: NEUTRAL) | SECTOR_FILTERED | LTP: 175.85<br>PDH: 177.3<br>PDL: 173.11<br>ATR: 5.16 | Sector 'Auto' abhi NEUTRAL hai (Rank #4, RS 0.12%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹177.30 ke 0.50 ATR (₹2.58) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹177.35) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #27 | AUROPHARMA<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 1810.20<br>PDH: 1854.2<br>PDL: 1807.0<br>ATR: 43.5 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1854.20 ke 0.50 ATR (₹21.75) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1854.76) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #28 | BANKBARODA<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 274.52<br>PDH: 275.56<br>PDL: 262.33<br>ATR: 6.65 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹275.56 ke 0.50 ATR (₹3.33) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹275.64) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #29 | BANKINDIA<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 150.64<br>PDH: 152.36<br>PDL: 145.81<br>ATR: 4.3 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹152.36 ke 0.50 ATR (₹2.15) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹152.41) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #30 | BHARATFORG<br>(Auto: NEUTRAL) | SECTOR_FILTERED | LTP: 1777.70<br>PDH: 1757.8<br>PDL: 1727.1<br>ATR: 49.99 | Sector 'Auto' abhi NEUTRAL hai (Rank #4, RS 0.12%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1757.80 ke 0.50 ATR (₹25.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1758.33) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #31 | BIOCON<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 371.25<br>PDH: 373.1<br>PDL: 367.55<br>ATR: 8.89 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹373.10 ke 0.50 ATR (₹4.45) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹373.21) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #32 | BPCL<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 314.10<br>PDH: 322.8<br>PDL: 315.25<br>ATR: 7.93 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹322.80 ke 0.50 ATR (₹3.96) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹322.90) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #33 | BRITANNIA<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 4830.80<br>PDH: 4874.0<br>PDL: 4805.5<br>ATR: 115.26 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4874.00 ke 0.50 ATR (₹57.63) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4875.46) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #34 | CANBK<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 132.30<br>PDH: 133.29<br>PDL: 128.66<br>ATR: 3.46 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹133.29 ke 0.50 ATR (₹1.73) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹133.33) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #35 | CIPLA<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 1412.00<br>PDH: 1420.1<br>PDL: 1406.5<br>ATR: 23.78 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1420.10 ke 0.50 ATR (₹11.89) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1420.53) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #36 | COFORGE<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 2024.30<br>PDH: 2069.0<br>PDL: 2004.3<br>ATR: 65.56 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2069.00 ke 0.50 ATR (₹32.78) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2069.62) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #37 | COLPAL<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 1747.30<br>PDH: 1744.5<br>PDL: 1701.4<br>ATR: 45.54 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1744.50 ke 0.50 ATR (₹22.77) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1745.02) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #38 | DABUR<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 385.30<br>PDH: 382.7<br>PDL: 379.15<br>ATR: 9.31 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹382.70 ke 0.50 ATR (₹4.66) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹382.81) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #39 | DRREDDY<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 1380.10<br>PDH: 1388.3<br>PDL: 1372.4<br>ATR: 25.65 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1388.30 ke 0.50 ATR (₹12.82) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1388.72) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #40 | GAIL<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 188.71<br>PDH: 189.9<br>PDL: 186.97<br>ATR: 3.99 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹189.90 ke 0.50 ATR (₹2.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹189.96) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #41 | GODREJCP<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 881.00<br>PDH: 879.7<br>PDL: 860.35<br>ATR: 23.24 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹879.70 ke 0.50 ATR (₹11.62) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹879.96) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #42 | HCLTECH<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 1392.30<br>PDH: 1429.8<br>PDL: 1389.5<br>ATR: 40.31 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1429.80 ke 0.50 ATR (₹20.16) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1430.23) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #43 | HINDUNILVR<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 2001.10<br>PDH: 2026.5<br>PDL: 2001.3<br>ATR: 42.6 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2026.50 ke 0.50 ATR (₹21.30) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2027.11) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #44 | INDIANB<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 941.00<br>PDH: 958.85<br>PDL: 929.45<br>ATR: 24.0 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹958.85 ke 0.50 ATR (₹12.00) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹959.14) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #45 | INFY<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 1149.00<br>PDH: 1169.7<br>PDL: 1144.0<br>ATR: 36.04 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1169.70 ke 0.50 ATR (₹18.02) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1170.05) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #46 | IOC<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 146.59<br>PDH: 150.0<br>PDL: 146.85<br>ATR: 3.22 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹150.00 ke 0.50 ATR (₹1.61) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹150.04) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #47 | ITC<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 287.45<br>PDH: 285.95<br>PDL: 280.7<br>ATR: 5.95 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹285.95 ke 0.50 ATR (₹2.98) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹286.04) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #48 | LTM<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 4236.30<br>PDH: 4337.4<br>PDL: 4205.5<br>ATR: 138.3 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4337.40 ke 0.50 ATR (₹69.15) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4338.70) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #49 | LTTS<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 4236.10<br>PDH: 4275.2<br>PDL: 4191.0<br>ATR: 150.82 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4275.20 ke 0.50 ATR (₹75.41) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4276.48) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #50 | LUPIN<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 2020.20<br>PDH: 2026.1<br>PDL: 1998.1<br>ATR: 37.91 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2026.10 ke 0.50 ATR (₹18.95) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2026.71) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #51 | M&M<br>(Auto: NEUTRAL) | SECTOR_FILTERED | LTP: 3422.90<br>PDH: 3465.0<br>PDL: 3347.7<br>ATR: 80.82 | Sector 'Auto' abhi NEUTRAL hai (Rank #4, RS 0.12%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹3465.00 ke 0.50 ATR (₹40.41) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹3466.04) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #52 | MARICO<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 906.90<br>PDH: 925.0<br>PDL: 903.25<br>ATR: 19.17 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹925.00 ke 0.50 ATR (₹9.59) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹925.28) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #53 | MOTHERSON<br>(Auto: NEUTRAL) | SECTOR_FILTERED | LTP: 168.08<br>PDH: 169.69<br>PDL: 162.49<br>ATR: 5.44 | Sector 'Auto' abhi NEUTRAL hai (Rank #4, RS 0.12%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹169.69 ke 0.50 ATR (₹2.72) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹169.74) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #54 | MPHASIS<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 2403.90<br>PDH: 2475.0<br>PDL: 2371.7<br>ATR: 91.81 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2475.00 ke 0.50 ATR (₹45.91) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2475.74) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #55 | NESTLEIND<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 1271.40<br>PDH: 1309.6<br>PDL: 1275.7<br>ATR: 37.35 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1309.60 ke 0.50 ATR (₹18.68) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1309.99) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #56 | NTPC<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 324.60<br>PDH: 333.8<br>PDL: 325.85<br>ATR: 7.73 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹333.80 ke 0.50 ATR (₹3.87) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹333.90) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #57 | ONGC<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 227.36<br>PDH: 235.95<br>PDL: 233.92<br>ATR: 4.24 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹235.95 ke 0.50 ATR (₹2.12) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹236.02) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #58 | PNB<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 139.53<br>PDH: 139.0<br>PDL: 132.84<br>ATR: 3.58 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹139.00 ke 0.50 ATR (₹1.79) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹139.04) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #59 | POWERGRID<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 262.30<br>PDH: 266.5<br>PDL: 261.5<br>ATR: 6.12 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹266.50 ke 0.50 ATR (₹3.06) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹266.58) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #60 | RELIANCE<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 1341.40<br>PDH: 1349.3<br>PDL: 1327.2<br>ATR: 30.57 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1349.30 ke 0.50 ATR (₹15.29) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1349.70) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #61 | SBIN<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 1073.80<br>PDH: 1077.9<br>PDL: 1052.85<br>ATR: 22.46 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1077.90 ke 0.50 ATR (₹11.23) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1078.22) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #62 | SUNPHARMA<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 1885.70<br>PDH: 1935.2<br>PDL: 1890.4<br>ATR: 42.54 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1935.20 ke 0.50 ATR (₹21.27) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1935.78) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #63 | TATACONSUM<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 1094.90<br>PDH: 1099.6<br>PDL: 1082.2<br>ATR: 23.82 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1099.60 ke 0.50 ATR (₹11.91) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1099.93) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #64 | TATAPOWER<br>(Energy: WEAK) | SECTOR_FILTERED | LTP: 362.25<br>PDH: 370.2<br>PDL: 358.0<br>ATR: 8.37 | Sector 'Energy' abhi WEAK hai (Rank #9, RS -0.93%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹370.20 ke 0.50 ATR (₹4.18) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹370.31) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #65 | TCS<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 2462.50<br>PDH: 2506.0<br>PDL: 2442.1<br>ATR: 70.32 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹2506.00 ke 0.50 ATR (₹35.16) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹2506.75) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #66 | TECHM<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 1774.80<br>PDH: 1819.0<br>PDL: 1773.5<br>ATR: 51.64 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1819.00 ke 0.50 ATR (₹25.82) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1819.55) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #67 | TMPV<br>(Auto: NEUTRAL) | SECTOR_FILTERED | LTP: 300.75<br>PDH: 300.95<br>PDL: 296.4<br>ATR: 6.84 | Sector 'Auto' abhi NEUTRAL hai (Rank #4, RS 0.12%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹300.95 ke 0.50 ATR (₹3.42) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹301.04) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #68 | TORNTPHARM<br>(Pharma: WEAK) | SECTOR_FILTERED | LTP: 4746.60<br>PDH: 4792.0<br>PDL: 4740.0<br>ATR: 94.78 | Sector 'Pharma' abhi WEAK hai (Rank #8, RS -0.68%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹4792.00 ke 0.50 ATR (₹47.39) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹4793.44) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #69 | UBL<br>(FMCG: NEUTRAL) | SECTOR_FILTERED | LTP: 1228.00<br>PDH: 1240.0<br>PDL: 1218.0<br>ATR: 37.78 | Sector 'FMCG' abhi NEUTRAL hai (Rank #5, RS -0.18%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹1240.00 ke 0.50 ATR (₹18.89) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹1240.37) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #70 | UNIONBANK<br>(PSU Bank: WEAK) | SECTOR_FILTERED | LTP: 201.68<br>PDH: 202.19<br>PDL: 197.37<br>ATR: 4.94 | Sector 'PSU Bank' abhi WEAK hai (Rank #6, RS -0.35%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹202.19 ke 0.50 ATR (₹2.47) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹202.25) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |
| #71 | WIPRO<br>(IT: WEAK) | SECTOR_FILTERED | LTP: 196.30<br>PDH: 200.91<br>PDL: 196.34<br>ATR: 5.04 | Sector 'IT' abhi WEAK hai (Rank #7, RS -0.57%). LONG trade ke liye sirf STRONG sector ke stocks allow hain.<br>[Min Cond: LONG Arm & Entry ke liye: (1) Sector STRONG ho (RS >= +0.25%), (2) LTP PDH ₹200.91 ke 0.50 ATR (₹2.52) ke andar ho, (3) Top-15 score me aaye aur PDH+0.03% (₹200.97) ke paas arm ho, (4) Hard Gates + Confidence >= 70/100 pass kare.] |

## 5. Complete Chronological Signal-by-Signal Dissection (All 322 Signals)

### [1/322] 09:30-BANDHANBNK-#1 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:30_BANDHANBNK_LONG_#1  |  Micro S3 File: scans/2026-11-12/09-30_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.174.80 | SL - | Target - | 1-Bar Slot Vol 8.76x | Day RVOL 2.15x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 0.91 exceeds 0.50*ATR (0.36)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=25.70 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=174.80, trigger=173.94 (PDH=173.89), day_low=172.00, chase=0.91/0.36 | close>=173.94 (PDH+0.03%), day_low<=173.94, chase<=0.36 | Extended chase: close-PDH 0.91 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=174.15 (0.37%), target=176.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:30, cap=50000, open_pos=0/3, qty=286, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=8.76x (15d_median=149352) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.15x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=174.80, vwap=174.21 (aligned_diff=+0.339%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [2/322] 09:30-PRESTIGE-#2 (PRESTIGE | Realty | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:30_PRESTIGE_LONG_#2  |  Micro S3 File: scans/2026-11-12/09-30_Scan_71Stocks_2Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1631.80 | SL - | Target - | 1-Bar Slot Vol 4.5x | Day RVOL 2.01x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 6.80 exceeds 0.50*ATR (3.69)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=25.70 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1631.80, trigger=1625.49 (PDH=1625.00), day_low=1601.60, chase=6.80/3.69 | close>=1625.49 (PDH+0.03%), day_low<=1625.49, chase<=3.69 | Extended chase: close-PDH 6.80 exceeds 0.50*ATR (3.69) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1625.00 (0.42%), target=1645.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:30, cap=50000, open_pos=0/3, qty=30, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.50x (15d_median=4488) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.01x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1631.80, vwap=1623.98 (aligned_diff=+0.482%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.50% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [3/322] 09:35-AUBANK-#1 (AUBANK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:35_AUBANK_LONG_#1  |  Micro S3 File: scans/2026-11-12/09-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.974.00 | SL - | Target - | 1-Bar Slot Vol 2.06x | Day RVOL 1.82x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.75 exceeds 0.50*ATR (1.82)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=24.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=974.00, trigger=971.54 (PDH=971.25), day_low=950.90, chase=2.75/1.82 | close>=971.54 (PDH+0.03%), day_low<=971.54, chase<=1.82 | Extended chase: close-PDH 2.75 exceeds 0.50*ATR (1.82) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=967.00 (0.72%), target=988.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:35, cap=50000, open_pos=0/3, qty=51, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.06x (15d_median=28566) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.82x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=974.00, vwap=966.57 (aligned_diff=+0.769%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [4/322] 09:35-BANDHANBNK-#2 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:35_BANDHANBNK_LONG_#2  |  Micro S3 File: scans/2026-11-12/09-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.174.75 | SL - | Target - | 1-Bar Slot Vol 0.6x | Day RVOL 1.86x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 0.86 exceeds 0.50*ATR (0.35) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 3 more bar(s) (unlock_bar=6)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=24.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=174.75, trigger=173.94 (PDH=173.89), day_low=172.00, chase=0.86/0.35 | close>=173.94 (PDH+0.03%), day_low<=173.94, chase<=0.35 | Extended chase: close-PDH 0.86 exceeds 0.50*ATR (0.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=174.40 (0.20%), target=175.45, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:35, cap=50000, open_pos=0/3, qty=286, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 3 more bar(s) (unlock_bar=6) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.96x (15d_median=178770) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.86x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=174.75, vwap=174.23 (aligned_diff=+0.298%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [5/322] 09:35-FEDERALBNK-#3 (FEDERALBNK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:35_FEDERALBNK_LONG_#3  |  Micro S3 File: scans/2026-11-12/09-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.362.70 | SL - | Target - | 1-Bar Slot Vol 1.69x | Day RVOL 1.7x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 0.70 exceeds 0.50*ATR (0.49)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=24.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=362.70, trigger=362.11 (PDH=362.00), day_low=360.60, chase=0.70/0.49 | close>=362.11 (PDH+0.03%), day_low<=362.11, chase<=0.49 | Extended chase: close-PDH 0.70 exceeds 0.50*ATR (0.49) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=361.70 (0.28%), target=364.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:35, cap=50000, open_pos=0/3, qty=137, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.46x (15d_median=103874) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.70x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=362.70, vwap=362.30 (aligned_diff=+0.110%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [6/322] 09:35-PRESTIGE-#4 (PRESTIGE | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:35_PRESTIGE_LONG_#4  |  Micro S3 File: scans/2026-11-12/09-35_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1632.60 | SL - | Target - | 1-Bar Slot Vol 2.7x | Day RVOL 1.98x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 7.60 exceeds 0.50*ATR (3.56) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PRESTIGE suppressed for 3 more bar(s) (unlock_bar=6)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=24.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1632.60, trigger=1625.49 (PDH=1625.00), day_low=1601.60, chase=7.60/3.56 | close>=1625.49 (PDH+0.03%), day_low<=1625.49, chase<=3.56 | Extended chase: close-PDH 7.60 exceeds 0.50*ATR (3.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1629.04 (0.22%), target=1639.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:35, cap=50000, open_pos=0/3, qty=30, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: PRESTIGE suppressed for 3 more bar(s) (unlock_bar=6) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.09x (15d_median=3682) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.98x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1632.60, vwap=1625.44 (aligned_diff=+0.440%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.52% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [7/322] 09:40-AUBANK-#1 (AUBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:40_AUBANK_LONG_#1  |  Micro S3 File: scans/2026-11-12/09-40_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.976.00 | SL - | Target - | 1-Bar Slot Vol 3.6x | Day RVOL 1.82x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.75 exceeds 0.50*ATR (1.91) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 3 more bar(s) (unlock_bar=7)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=23.48 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=976.00, trigger=971.54 (PDH=971.25), day_low=950.90, chase=4.75/1.91 | close>=971.54 (PDH+0.03%), day_low<=971.54, chase<=1.91 | Extended chase: close-PDH 4.75 exceeds 0.50*ATR (1.91) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=972.90 (0.32%), target=982.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:40, cap=50000, open_pos=0/3, qty=51, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 3 more bar(s) (unlock_bar=7) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.60x (15d_median=27160) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.82x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=976.00, vwap=967.89 (aligned_diff=+0.838%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [8/322] 09:40-BANDHANBNK-#2 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:40_BANDHANBNK_LONG_#2  |  Micro S3 File: scans/2026-11-12/09-40_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.175.76 | SL - | Target - | 1-Bar Slot Vol 2.53x | Day RVOL 1.84x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.87 exceeds 0.50*ATR (0.37) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 2 more bar(s) (unlock_bar=6)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=23.48 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=175.76, trigger=173.94 (PDH=173.89), day_low=172.00, chase=1.87/0.37 | close>=173.94 (PDH+0.03%), day_low<=173.94, chase<=0.37 | Extended chase: close-PDH 1.87 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=175.00 (0.43%), target=177.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:40, cap=50000, open_pos=0/3, qty=284, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 2 more bar(s) (unlock_bar=6) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.53x (15d_median=195202) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.84x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=175.76, vwap=174.41 (aligned_diff=+0.774%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [9/322] 09:40-PRESTIGE-#3 (PRESTIGE | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:40_PRESTIGE_LONG_#3  |  Micro S3 File: scans/2026-11-12/09-40_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1634.70 | SL - | Target - | 1-Bar Slot Vol 4.9x | Day RVOL 1.92x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 9.70 exceeds 0.50*ATR (3.57) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PRESTIGE suppressed for 2 more bar(s) (unlock_bar=6)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=23.48 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1634.70, trigger=1625.49 (PDH=1625.00), day_low=1601.60, chase=9.70/3.57 | close>=1625.49 (PDH+0.03%), day_low<=1625.49, chase<=3.57 | Extended chase: close-PDH 9.70 exceeds 0.50*ATR (3.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1628.30 (0.39%), target=1647.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:40, cap=50000, open_pos=0/3, qty=30, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: PRESTIGE suppressed for 2 more bar(s) (unlock_bar=6) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.90x (15d_median=2657) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.92x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1634.70, vwap=1626.69 (aligned_diff=+0.492%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.82% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [10/322] 09:40-FEDERALBNK-#4 (FEDERALBNK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:40_FEDERALBNK_LONG_#4  |  Micro S3 File: scans/2026-11-12/09-40_Scan_71Stocks_4Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.364.70 | SL - | Target - | 1-Bar Slot Vol 5.41x | Day RVOL 2.11x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.70 exceeds 0.50*ATR (0.56) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=7)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=23.48 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=364.70, trigger=362.11 (PDH=362.00), day_low=360.60, chase=2.70/0.56 | close>=362.11 (PDH+0.03%), day_low<=362.11, chase<=0.56 | Extended chase: close-PDH 2.70 exceeds 0.50*ATR (0.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=362.60 (0.58%), target=368.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:40, cap=50000, open_pos=0/3, qty=137, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 3 more bar(s) (unlock_bar=7) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.41x (15d_median=101726) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=364.70, vwap=362.93 (aligned_diff=+0.488%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.75% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [11/322] 09:45-AUBANK-#1 (AUBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:45_AUBANK_LONG_#1  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.974.35 | SL - | Target - | 1-Bar Slot Vol 1.2x | Day RVOL 1.61x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.10 exceeds 0.50*ATR (1.90) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 2 more bar(s) (unlock_bar=7)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=974.35, trigger=971.54 (PDH=971.25), day_low=950.90, chase=3.10/1.90 | close>=971.54 (PDH+0.03%), day_low<=971.54, chase<=1.90 | Extended chase: close-PDH 3.10 exceeds 0.50*ATR (1.90) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=972.40 (0.20%), target=978.25, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=51, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 2 more bar(s) (unlock_bar=7) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.21x (15d_median=30276) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.61x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=974.35, vwap=968.23 (aligned_diff=+0.632%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.70% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [12/322] 09:45-PHOENIXLTD-#2 (PHOENIXLTD | Realty | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:45_PHOENIXLTD_LONG_#2  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2208.00 | SL - | Target - | 1-Bar Slot Vol 2.56x | Day RVOL 1.02x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 5.00 exceeds 0.50*ATR (4.69)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2208.00, trigger=2203.66 (PDH=2203.00), day_low=2164.00, chase=5.00/4.69 | close>=2203.66 (PDH+0.03%), day_low<=2203.66, chase<=4.69 | Extended chase: close-PDH 5.00 exceeds 0.50*ATR (4.69) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2195.30 (0.58%), target=2233.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=22, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.56x (15d_median=4792) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.02x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2208.00, vwap=2191.63 (aligned_diff=+0.747%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.18% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [13/322] 09:45-TMPV-#3 (TMPV | Auto | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:45_TMPV_LONG_#3  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.301.10 | SL - | Target - | 1-Bar Slot Vol 1.5x | Day RVOL 0.7x
- **Kya & Kyun Samjha (FAILED 1/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=301.10, trigger=301.04 (PDH=300.95), day_low=297.30, chase=0.15/0.36 | close>=301.04 (PDH+0.03%), day_low<=301.04, chase<=0.36 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=300.50 (0.20%), target=302.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=166, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.50x (15d_median=105536) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.70x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=301.10, vwap=299.69 (aligned_diff=+0.470%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.26% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [14/322] 09:45-BANDHANBNK-#4 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:45_BANDHANBNK_LONG_#4  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.176.73 | SL - | Target - | 1-Bar Slot Vol 5.72x | Day RVOL 2.04x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.84 exceeds 0.50*ATR (0.40) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 1 more bar(s) (unlock_bar=6)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=176.73, trigger=173.94 (PDH=173.89), day_low=172.00, chase=2.84/0.40 | close>=173.94 (PDH+0.03%), day_low<=173.94, chase<=0.40 | Extended chase: close-PDH 2.84 exceeds 0.50*ATR (0.40) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=175.71 (0.58%), target=178.77, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=282, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BANDHANBNK suppressed for 1 more bar(s) (unlock_bar=6) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.72x (15d_median=146122) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.04x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=176.73, vwap=174.81 (aligned_diff=+1.098%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.70% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [15/322] 09:45-KOTAKBANK-#5 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:45_KOTAKBANK_LONG_#5  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.491.55 | SL Rs.490.05 | Target Rs.494.55 | 1-Bar Slot Vol 2.2x | Day RVOL 1.56x
- **Kya & Kyun Samjha (FAILED 1/10): Notional cap leaves risk ₹254 < min ₹300 | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=491.55, trigger=491.05 (PDH=490.90), day_low=484.60, chase=0.65/0.78 | close>=491.05 (PDH+0.03%), day_low<=491.05, chase<=0.78 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=490.05 (0.31%), target=494.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=101, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.20x (15d_median=242871) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.56x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=491.55, vwap=489.19 (aligned_diff=+0.482%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.70% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹254 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [16/322] 09:45-FEDERALBNK-#6 (FEDERALBNK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:45_FEDERALBNK_LONG_#6  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.364.15 | SL - | Target - | 1-Bar Slot Vol 3.18x | Day RVOL 2.16x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.15 exceeds 0.50*ATR (0.57) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=7)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=364.15, trigger=362.11 (PDH=362.00), day_low=360.60, chase=2.15/0.57 | close>=362.11 (PDH+0.03%), day_low<=362.11, chase<=0.57 | Extended chase: close-PDH 2.15 exceeds 0.50*ATR (0.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=363.42 (0.20%), target=365.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=137, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: FEDERALBNK suppressed for 2 more bar(s) (unlock_bar=7) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.07x (15d_median=79070) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.16x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=364.15, vwap=363.12 (aligned_diff=+0.284%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.70% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [17/322] 09:45-BHARATFORG-#7 (BHARATFORG | Auto | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:45_BHARATFORG_LONG_#7  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1780.20 | SL - | Target - | 1-Bar Slot Vol 2.64x | Day RVOL 1.03x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 22.40 exceeds 0.50*ATR (2.74)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1780.20, trigger=1758.33 (PDH=1757.80), day_low=1741.00, chase=22.40/2.74 | close>=1758.33 (PDH+0.03%), day_low<=1758.33, chase<=2.74 | Extended chase: close-PDH 22.40 exceeds 0.50*ATR (2.74) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1776.00 (0.24%), target=1788.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:45, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.64x (15d_median=10746) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.03x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1780.20, vwap=1765.41 (aligned_diff=+0.838%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.26% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [18/322] 09:45-PRESTIGE-#8 (PRESTIGE | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:45_PRESTIGE_LONG_#8  |  Micro S3 File: scans/2026-11-12/09-45_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1643.90 | SL - | Target - | 1-Bar Slot Vol 5.19x | Day RVOL 2.18x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 18.90 exceeds 0.50*ATR (3.66) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PRESTIGE suppressed for 1 more bar(s) (unlock_bar=6)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=22.24 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1643.90, trigger=1625.49 (PDH=1625.00), day_low=1601.60, chase=18.90/3.66 | close>=1625.49 (PDH+0.03%), day_low<=1625.49, chase<=3.66 | Extended chase: close-PDH 18.90 exceeds 0.50*ATR (3.66) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1634.90 (0.55%), target=1661.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:45, cap=50000, open_pos=0/3, qty=30, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: PRESTIGE suppressed for 1 more bar(s) (unlock_bar=6) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.19x (15d_median=4000) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.18x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1643.90, vwap=1629.73 (aligned_diff=+0.869%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.18% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [19/322] 09:50-AUBANK-#1 (AUBANK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:50_AUBANK_LONG_#1  |  Micro S3 File: scans/2026-11-12/09-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.973.00 | SL - | Target - | 1-Bar Slot Vol 1.89x | Day RVOL 1.56x
- **Kya & Kyun Samjha (FAILED 1/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 1 more bar(s) (unlock_bar=7)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=973.00, trigger=971.54 (PDH=971.25), day_low=950.90, chase=1.75/1.93 | close>=971.54 (PDH+0.03%), day_low<=971.54, chase<=1.93 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=971.05 (0.20%), target=976.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:50, cap=50000, open_pos=0/3, qty=51, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 1 more bar(s) (unlock_bar=7) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.89x (15d_median=28060) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.56x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=973.00, vwap=968.62 (aligned_diff=+0.452%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.67% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [20/322] 09:50-PHOENIXLTD-#2 (PHOENIXLTD | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:50_PHOENIXLTD_LONG_#2  |  Micro S3 File: scans/2026-11-12/09-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2211.20 | SL - | Target - | 1-Bar Slot Vol 1.67x | Day RVOL 1.05x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 8.20 exceeds 0.50*ATR (4.67) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 3 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2211.20, trigger=2203.66 (PDH=2203.00), day_low=2164.00, chase=8.20/4.67 | close>=2203.66 (PDH+0.03%), day_low<=2203.66, chase<=4.67 | Extended chase: close-PDH 8.20 exceeds 0.50*ATR (4.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2204.10 (0.32%), target=2225.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:50, cap=50000, open_pos=0/3, qty=22, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 3 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.06x (15d_median=5018) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.05x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2211.20, vwap=2193.63 (aligned_diff=+0.801%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.54% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [21/322] 09:50-TMPV-#3 (TMPV | Auto | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_09:50_TMPV_LONG_#3  |  Micro S3 File: scans/2026-11-12/09-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.301.20 | SL - | Target - | 1-Bar Slot Vol 0.68x | Day RVOL 0.69x
- **Kya & Kyun Samjha (FAILED 3/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=9) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=132730) with Day RVOL 0.69x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=301.20, trigger=301.04 (PDH=300.95), day_low=297.30, chase=0.25/0.36 | close>=301.04 (PDH+0.03%), day_low<=301.04, chase<=0.36 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=300.40 (0.27%), target=302.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:50, cap=50000, open_pos=0/3, qty=166, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.93x (15d_median=132730) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=132730) with Day RVOL 0.69x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.69x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=301.20, vwap=299.79 (aligned_diff=+0.470%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.32% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [22/322] 09:50-KOTAKBANK-#4 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:50_KOTAKBANK_LONG_#4  |  Micro S3 File: scans/2026-11-12/09-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.491.50 | SL - | Target - | 1-Bar Slot Vol 2.04x | Day RVOL 1.59x
- **Kya & Kyun Samjha (FAILED 2/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=491.50, trigger=491.05 (PDH=490.90), day_low=484.60, chase=0.60/0.77 | close>=491.05 (PDH+0.03%), day_low<=491.05, chase<=0.77 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=490.52 (0.20%), target=493.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:50, cap=50000, open_pos=0/3, qty=101, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 3 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.13x (15d_median=240258) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.59x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=491.50, vwap=489.39 (aligned_diff=+0.431%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.67% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [23/322] 09:50-BANDHANBNK-#5 (BANDHANBNK | Pvt Bank | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:50_BANDHANBNK_LONG_#5  |  Micro S3 File: scans/2026-11-12/09-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.176.59 | SL - | Target - | 1-Bar Slot Vol 4.71x | Day RVOL 2.17x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.70 exceeds 0.50*ATR (0.42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=176.59, trigger=173.94 (PDH=173.89), day_low=172.00, chase=2.70/0.42 | close>=173.94 (PDH+0.03%), day_low<=173.94, chase<=0.42 | Extended chase: close-PDH 2.70 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=176.17 (0.24%), target=177.43, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:50, cap=50000, open_pos=0/3, qty=283, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.29x (15d_median=142418) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.17x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=176.59, vwap=175.09 (aligned_diff=+0.857%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.67% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [24/322] 09:50-HINDALCO-#6 (HINDALCO | Metal | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:50_HINDALCO_LONG_#6  |  Micro S3 File: scans/2026-11-12/09-50_Scan_71Stocks_6Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.966.60 | SL - | Target - | 1-Bar Slot Vol 10.44x | Day RVOL 2.41x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.60 exceeds 0.50*ATR (1.23)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=966.60, trigger=965.29 (PDH=965.00), day_low=953.70, chase=1.60/1.23 | close>=965.29 (PDH+0.03%), day_low<=965.29, chase<=1.23 | Extended chase: close-PDH 1.60 exceeds 0.50*ATR (1.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=963.40 (0.33%), target=973.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:50, cap=50000, open_pos=0/3, qty=51, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=10.44x (15d_median=58541) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.41x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=966.60, vwap=963.03 (aligned_diff=+0.371%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.46% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [25/322] 09:55-AUBANK-#1 (AUBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_09:55_AUBANK_LONG_#1  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty - | Entry Rs.975.20 | SL - | Target - | 1-Bar Slot Vol 0.47x | Day RVOL 1.46x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.95 exceeds 0.50*ATR (1.95) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.02x (15d median=33648) with Day RVOL 1.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=975.20, trigger=971.54 (PDH=971.25), day_low=950.90, chase=3.95/1.95 | close>=971.54 (PDH+0.03%), day_low<=971.54, chase<=1.95 | Extended chase: close-PDH 3.95 exceeds 0.50*ATR (1.95) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=971.40 (0.39%), target=982.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:55, cap=50000, open_pos=0/3, qty=51, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.02x (15d_median=33648) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.02x (15d median=33648) with Day RVOL 1.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.46x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=975.20, vwap=968.73 (aligned_diff=+0.668%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.72% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [26/322] 09:55-NATIONALUM-#2 (NATIONALUM | Metal | LONG) — **WOULD TRADE** (10/10 Pass, 0 Fail)

- Full ID: 2026-11-12_09:55_NATIONALUM_LONG_#2  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty 251 | Entry Rs.331.35 | SL Rs.329.55 | Target Rs.334.95 | R:R 1:2.00 | Risk Rs.452 -> Reward Rs.904 | 1-Bar Slot Vol 3.38x | Day RVOL 0.91x
- **Kya & Kyun Samjha (PASSED): ENTER_LONG (score=92/100, R:R 1:2.00)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=331.35, trigger=331.30 (PDH=331.20), day_low=324.80, chase=0.15/0.50 | close>=331.30 (PDH+0.03%), day_low<=331.30, chase<=0.50 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=329.55 (0.54%), target=334.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:55, cap=50000, open_pos=0/3, qty=150, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.38x (15d_median=67084) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.91x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=331.35, vwap=328.47 (aligned_diff=+0.877%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.26% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty 251 \| WOULD TRADE | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [27/322] 09:55-JSWSTEEL-#3 (JSWSTEEL | Metal | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:55_JSWSTEEL_LONG_#3  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty 0 | Entry Rs.1365.00 | SL Rs.1362.27 | Target Rs.1370.46 | 1-Bar Slot Vol 3.01x | Day RVOL 1.17x
- **Kya & Kyun Samjha (FAILED 1/10): Notional cap leaves risk ₹167 < min ₹300 | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | LONG close=1365.00, trigger=1364.91 (PDH=1364.50), day_low=1352.80, chase=0.50/1.42 | close>=1364.91 (PDH+0.03%), day_low<=1364.91, chase<=1.42 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1362.27 (0.20%), target=1370.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:55, cap=50000, open_pos=1/3, qty=36, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.01x (15d_median=16271) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.17x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1365.00, vwap=1360.02 (aligned_diff=+0.366%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.26% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹167 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [28/322] 09:55-PHOENIXLTD-#4 (PHOENIXLTD | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:55_PHOENIXLTD_LONG_#4  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty - | Entry Rs.2216.10 | SL - | Target - | 1-Bar Slot Vol 4.23x | Day RVOL 1.24x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 13.10 exceeds 0.50*ATR (4.80) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 2 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2216.10, trigger=2203.66 (PDH=2203.00), day_low=2164.00, chase=13.10/4.80 | close>=2203.66 (PDH+0.03%), day_low<=2203.66, chase<=4.80 | Extended chase: close-PDH 13.10 exceeds 0.50*ATR (4.80) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2207.00 (0.41%), target=2234.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:55, cap=50000, open_pos=1/3, qty=22, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 2 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.23x (15d_median=5020) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.24x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2216.10, vwap=2198.21 (aligned_diff=+0.814%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.73% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [29/322] 09:55-KOTAKBANK-#5 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:55_KOTAKBANK_LONG_#5  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty - | Entry Rs.492.45 | SL - | Target - | 1-Bar Slot Vol 1.84x | Day RVOL 1.59x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.55 exceeds 0.50*ATR (0.77) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 2 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=492.45, trigger=491.05 (PDH=490.90), day_low=484.60, chase=1.55/0.77 | close>=491.05 (PDH+0.03%), day_low<=491.05, chase<=0.77 | Extended chase: close-PDH 1.55 exceeds 0.50*ATR (0.77) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=491.05 (0.28%), target=495.25, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:55, cap=50000, open_pos=1/3, qty=101, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 2 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.99x (15d_median=228576) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.59x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=492.45, vwap=489.59 (aligned_diff=+0.584%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.72% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [30/322] 09:55-HINDALCO-#6 (HINDALCO | Metal | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_09:55_HINDALCO_LONG_#6  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty - | Entry Rs.968.15 | SL - | Target - | 1-Bar Slot Vol 7.49x | Day RVOL 2.61x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.15 exceeds 0.50*ATR (1.23) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=10)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=968.15, trigger=965.29 (PDH=965.00), day_low=953.70, chase=3.15/1.23 | close>=965.29 (PDH+0.03%), day_low<=965.29, chase<=1.23 | Extended chase: close-PDH 3.15 exceeds 0.50*ATR (1.23) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=966.21 (0.20%), target=972.03, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=09:55, cap=50000, open_pos=1/3, qty=51, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HINDALCO suppressed for 3 more bar(s) (unlock_bar=10) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=8.88x (15d_median=59529) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.61x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=968.15, vwap=963.70 (aligned_diff=+0.462%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.26% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [31/322] 09:55-SAIL-#7 (SAIL | Metal | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_09:55_SAIL_LONG_#7  |  Micro S3 File: scans/2026-11-12/09-55_Scan_71Stocks_7Signals_1Passed.json
- Order Specs: Qty - | Entry Rs.179.12 | SL - | Target - | 1-Bar Slot Vol 3.63x | Day RVOL 2.06x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.35 exceeds 0.50*ATR (0.38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=21.15 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=179.12, trigger=176.82 (PDH=176.77), day_low=175.92, chase=2.35/0.38 | close>=176.82 (PDH+0.03%), day_low<=176.82, chase<=0.38 | Extended chase: close-PDH 2.35 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=178.74 (0.21%), target=179.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=09:55, cap=50000, open_pos=1/3, qty=279, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.94x (15d_median=188690) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.06x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=179.12, vwap=178.28 (aligned_diff=+0.471%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.26% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [32/322] 10:00-OBEROIRLTY-#1 (OBEROIRLTY | Realty | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_10:00_OBEROIRLTY_LONG_#1  |  Micro S3 File: scans/2026-11-12/10-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1790.40 | SL - | Target - | 1-Bar Slot Vol 6.22x | Day RVOL 1.43x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.40 exceeds 0.50*ATR (2.79)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=20.06 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1790.40, trigger=1787.54 (PDH=1787.00), day_low=1743.70, chase=3.40/2.79 | close>=1787.54 (PDH+0.03%), day_low<=1787.54, chase<=2.79 | Extended chase: close-PDH 3.40 exceeds 0.50*ATR (2.79) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1782.00 (0.47%), target=1807.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=1/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.22x (15d_median=2814) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.43x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1790.40, vwap=1773.53 (aligned_diff=+0.951%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.87% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [33/322] 10:00-LODHA-#2 (LODHA | Realty | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_10:00_LODHA_LONG_#2  |  Micro S3 File: scans/2026-11-12/10-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1202.30 | SL - | Target - | 1-Bar Slot Vol 2.86x | Day RVOL 1.08x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.50 exceeds 0.50*ATR (2.58)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=20.06 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1202.30, trigger=1199.16 (PDH=1198.80), day_low=1174.40, chase=3.50/2.58 | close>=1199.16 (PDH+0.03%), day_low<=1199.16, chase<=2.58 | Extended chase: close-PDH 3.50 exceeds 0.50*ATR (2.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1194.40 (0.66%), target=1218.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:00, cap=50000, open_pos=1/3, qty=41, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.86x (15d_median=17838) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.08x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1202.30, vwap=1189.72 (aligned_diff=+1.057%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.87% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [34/322] 10:00-AUBANK-#3 (AUBANK | Pvt Bank | LONG) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_10:00_AUBANK_LONG_#3  |  Micro S3 File: scans/2026-11-12/10-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.975.35 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 1.35x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.10 exceeds 0.50*ATR (1.87) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUBANK suppressed for 3 more bar(s) (unlock_bar=11) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=26200) with Day RVOL 1.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=20.06 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=975.35, trigger=971.54 (PDH=971.25), day_low=950.90, chase=4.10/1.87 | close>=971.54 (PDH+0.03%), day_low<=971.54, chase<=1.87 | Extended chase: close-PDH 4.10 exceeds 0.50*ATR (1.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=973.40 (0.20%), target=979.25, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:00, cap=50000, open_pos=1/3, qty=51, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUBANK suppressed for 3 more bar(s) (unlock_bar=11) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.61x (15d_median=26200) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=26200) with Day RVOL 1.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.35x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=975.35, vwap=968.85 (aligned_diff=+0.671%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.63% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [35/322] 10:00-PHOENIXLTD-#4 (PHOENIXLTD | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_10:00_PHOENIXLTD_LONG_#4  |  Micro S3 File: scans/2026-11-12/10-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2220.60 | SL - | Target - | 1-Bar Slot Vol 2.12x | Day RVOL 1.26x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 17.60 exceeds 0.50*ATR (4.73) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 1 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=20.06 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=2220.60, trigger=2203.66 (PDH=2203.00), day_low=2164.00, chase=17.60/4.73 | close>=2203.66 (PDH+0.03%), day_low<=2203.66, chase<=4.73 | Extended chase: close-PDH 17.60 exceeds 0.50*ATR (4.73) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2214.20 (0.29%), target=2233.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:00, cap=50000, open_pos=1/3, qty=22, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: PHOENIXLTD suppressed for 1 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.56x (15d_median=4256) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.26x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2220.60, vwap=2199.98 (aligned_diff=+0.937%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+1.87% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [36/322] 10:00-KOTAKBANK-#5 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_10:00_KOTAKBANK_LONG_#5  |  Micro S3 File: scans/2026-11-12/10-00_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.492.10 | SL - | Target - | 1-Bar Slot Vol 1.38x | Day RVOL 1.49x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.20 exceeds 0.50*ATR (0.74) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=9)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=20.06 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=492.10, trigger=491.05 (PDH=490.90), day_low=484.60, chase=1.20/0.74 | close>=491.05 (PDH+0.03%), day_low<=491.05, chase<=0.74 | Extended chase: close-PDH 1.20 exceeds 0.50*ATR (0.74) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=491.12 (0.20%), target=494.06, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:00, cap=50000, open_pos=1/3, qty=101, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: KOTAKBANK suppressed for 1 more bar(s) (unlock_bar=9) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.66x (15d_median=216204) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.49x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=492.10, vwap=489.73 (aligned_diff=+0.484%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.63% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [37/322] 10:05-OBEROIRLTY-#1 (OBEROIRLTY | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_10:05_OBEROIRLTY_LONG_#1  |  Micro S3 File: scans/2026-11-12/10-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1791.30 | SL - | Target - | 1-Bar Slot Vol 19.81x | Day RVOL 2.47x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 4.30 exceeds 0.50*ATR (3.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: OBEROIRLTY suppressed for 3 more bar(s) (unlock_bar=12)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1791.30, trigger=1787.54 (PDH=1787.00), day_low=1743.70, chase=4.30/3.04 | close>=1787.54 (PDH+0.03%), day_low<=1787.54, chase<=3.04 | Extended chase: close-PDH 4.30 exceeds 0.50*ATR (3.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1779.50 (0.66%), target=1814.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:05, cap=50000, open_pos=1/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: OBEROIRLTY suppressed for 3 more bar(s) (unlock_bar=12) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=19.81x (15d_median=3672) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.47x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1791.30, vwap=1780.08 (aligned_diff=+0.630%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+2.11% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [38/322] 10:05-LODHA-#2 (LODHA | Realty | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_10:05_LODHA_LONG_#2  |  Micro S3 File: scans/2026-11-12/10-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1202.40 | SL - | Target - | 1-Bar Slot Vol 1.74x | Day RVOL 1.11x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 3.60 exceeds 0.50*ATR (2.64) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: LODHA suppressed for 3 more bar(s) (unlock_bar=12)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=1202.40, trigger=1199.16 (PDH=1198.80), day_low=1174.40, chase=3.60/2.64 | close>=1199.16 (PDH+0.03%), day_low<=1199.16, chase<=2.64 | Extended chase: close-PDH 3.60 exceeds 0.50*ATR (2.64) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1197.00 (0.45%), target=1213.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=10:05, cap=50000, open_pos=1/3, qty=41, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: LODHA suppressed for 3 more bar(s) (unlock_bar=12) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.88x (15d_median=25194) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.11x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1202.40, vwap=1190.89 (aligned_diff=+0.967%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+2.11% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [39/322] 10:05-DLF-#3 (DLF | Realty | LONG) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_10:05_DLF_LONG_#3  |  Micro S3 File: scans/2026-11-12/10-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.761.50 | SL - | Target - | 1-Bar Slot Vol 7.04x | Day RVOL 1.43x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 2.10 exceeds 0.50*ATR (1.37)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=761.50, trigger=759.63 (PDH=759.40), day_low=740.40, chase=2.10/1.37 | close>=759.63 (PDH+0.03%), day_low<=759.63, chase<=1.37 | Extended chase: close-PDH 2.10 exceeds 0.50*ATR (1.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=757.45 (0.53%), target=769.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:05, cap=50000, open_pos=1/3, qty=65, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.04x (15d_median=27064) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.43x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=761.50, vwap=754.26 (aligned_diff=+0.960%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+2.11% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [40/322] 10:05-KOTAKBANK-#4 (KOTAKBANK | Pvt Bank | LONG) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_10:05_KOTAKBANK_LONG_#4  |  Micro S3 File: scans/2026-11-12/10-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.492.55 | SL - | Target - | 1-Bar Slot Vol 0.99x | Day RVOL 1.44x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 1.65 exceeds 0.50*ATR (0.71) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=261934) with Day RVOL 1.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=492.55, trigger=491.05 (PDH=490.90), day_low=484.60, chase=1.65/0.71 | close>=491.05 (PDH+0.03%), day_low<=491.05, chase<=0.71 | Extended chase: close-PDH 1.65 exceeds 0.50*ATR (0.71) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=491.56 (0.20%), target=494.53, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:05, cap=50000, open_pos=1/3, qty=101, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.07x (15d_median=261934) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=261934) with Day RVOL 1.44x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.44x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=492.55, vwap=489.84 (aligned_diff=+0.553%) -> 20/20 pts | LONG aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.55% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [41/322] 10:05-FEDERALBNK-#5 (FEDERALBNK | Pvt Bank | LONG) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_10:05_FEDERALBNK_LONG_#5  |  Micro S3 File: scans/2026-11-12/10-05_Scan_71Stocks_5Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.362.65 | SL - | Target - | 1-Bar Slot Vol 3.57x | Day RVOL 2.14x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: close-PDH 0.65 exceeds 0.50*ATR (0.61) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: LONG close=362.65 vs VWAP=362.96 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_UP, raw=TREND_UP, ADX=18.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | LONG close=362.65, trigger=362.11 (PDH=362.00), day_low=360.60, chase=0.65/0.61 | close>=362.11 (PDH+0.03%), day_low<=362.11, chase<=0.61 | Extended chase: close-PDH 0.65 exceeds 0.50*ATR (0.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=361.85 (0.22%), target=364.25, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=10:05, cap=50000, open_pos=1/3, qty=137, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.57x (15d_median=65676) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=2.14x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=362.65, vwap=362.96 (aligned_diff=-0.085%) -> 0/20 pts | LONG aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: LONG close=362.65 vs VWAP=362.96 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=+0.55% -> 20/20 pts | LONG sector_rs>=+0.25% STRONG (>=-0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [42/322] 11:50-TCS-#1 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_11:50_TCS_SHORT_#1  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2438.40 | SL - | Target - | 1-Bar Slot Vol 0.33x | Day RVOL 0.55x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.70 exceeds 0.50*ATR (2.46) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=26550) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2438.40, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=3.70/2.46 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.46 | Extended chase: PDL-close 3.70 exceeds 0.50*ATR (2.46) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2443.28 (0.20%), target=2428.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=26550) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=26550) with Day RVOL 0.55x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.55x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.55x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2438.40, vwap=2451.57 (aligned_diff=+0.537%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [43/322] 11:50-WIPRO-#2 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:50_WIPRO_SHORT_#2  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.93 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.41 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.25x (15d median=125280) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.93, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.41/0.16 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.16 | Extended chase: PDL-close 0.41 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.32 (0.20%), target=195.15, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.25x (15d_median=125280) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.25x (15d median=125280) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.93, vwap=196.20 (aligned_diff=+0.138%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [44/322] 11:50-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_11:50_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1800.00 | SL - | Target - | 1-Bar Slot Vol 1.64x | Day RVOL 1.75x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.00 exceeds 0.50*ATR (2.18)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1800.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=7.00/2.18 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=2.18 | Extended chase: PDL-close 7.00 exceeds 0.50*ATR (2.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1803.60 (0.20%), target=1792.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.67x (15d_median=6236) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.75x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1800.00, vwap=1804.01 (aligned_diff=+0.222%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [45/322] 11:50-CIPLA-#4 (CIPLA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_11:50_CIPLA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.90 | SL - | Target - | 1-Bar Slot Vol 3.62x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.22)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.90, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.60/1.22 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.22 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.22) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1406.50 (0.26%), target=1395.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.62x (15d_median=10346) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.90, vwap=1409.90 (aligned_diff=+0.496%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [46/322] 11:50-POWERGRID-#5 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_11:50_POWERGRID_SHORT_#5  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.45 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.21) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=82158) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.45, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.05/0.21 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.21 | Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.97 (0.20%), target=259.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=191, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.88x (15d_median=82158) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=82158) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.45, vwap=262.01 (aligned_diff=+0.595%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [47/322] 11:50-NESTLEIND-#6 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_11:50_NESTLEIND_SHORT_#6  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1266.50 | SL - | Target - | 1-Bar Slot Vol 0.99x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.20 exceeds 0.50*ATR (0.95) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.99x (15d median=9394) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1266.50, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=9.20/0.95 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.95 | Extended chase: PDL-close 9.20 exceeds 0.50*ATR (0.95) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1269.03 (0.20%), target=1261.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.99x (15d_median=9394) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.99x (15d median=9394) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1266.50, vwap=1271.88 (aligned_diff=+0.423%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [48/322] 11:50-BRITANNIA-#7 (BRITANNIA | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_11:50_BRITANNIA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4796.40 | SL - | Target - | 1-Bar Slot Vol 0.38x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.10 exceeds 0.50*ATR (3.43) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=1336) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4796.40, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=9.10/3.43 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.43 | Extended chase: PDL-close 9.10 exceeds 0.50*ATR (3.43) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4805.99 (0.20%), target=4777.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=1336) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=1336) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4796.40, vwap=4819.97 (aligned_diff=+0.489%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.48% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [49/322] 11:50-TATAPOWER-#8 (TATAPOWER | Energy | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_11:50_TATAPOWER_SHORT_#8  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.40 | SL - | Target - | 1-Bar Slot Vol 9.7x | Day RVOL 6.78x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.65)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.40, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.60/0.65 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.65 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.65) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=357.60 (0.34%), target=354.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=140, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=9.70x (15d_median=33766) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=6.78x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.40, vwap=362.03 (aligned_diff=+1.555%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [50/322] 11:50-BIOCON-#9 (BIOCON | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_11:50_BIOCON_SHORT_#9  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.366.85 | SL - | Target - | 1-Bar Slot Vol 0.89x | Day RVOL 0.7x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.36) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.92x (15d median=17016) with Day RVOL 0.70x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=366.85, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.70/0.36 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.36 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.58 (0.20%), target=365.39, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=136, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.92x (15d_median=17016) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.92x (15d median=17016) with Day RVOL 0.70x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.70x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=366.85, vwap=368.57 (aligned_diff=+0.467%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [51/322] 11:50-HCLTECH-#10 (HCLTECH | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:50_HCLTECH_SHORT_#10  |  Micro S3 File: scans/2026-11-12/11-50_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1380.80 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.70 exceeds 0.50*ATR (1.31) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=23152) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1380.80, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=8.70/1.31 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.31 | Extended chase: PDL-close 8.70 exceeds 0.50*ATR (1.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1383.56 (0.20%), target=1375.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=11:50, cap=50000, open_pos=0/3, qty=36, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.41x (15d_median=23152) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.41x (15d median=23152) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1380.80, vwap=1387.43 (aligned_diff=+0.478%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [52/322] 11:55-TCS-#1 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:55_TCS_SHORT_#1  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2438.10 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.00 exceeds 0.50*ATR (2.35) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=38550) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2438.10, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=4.00/2.35 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.35 | Extended chase: PDL-close 4.00 exceeds 0.50*ATR (2.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2442.98 (0.20%), target=2428.34, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.22x (15d_median=38550) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=38550) with Day RVOL 0.54x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2438.10, vwap=2451.46 (aligned_diff=+0.545%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [53/322] 11:55-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_11:55_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1802.50 | SL - | Target - | 1-Bar Slot Vol 4.71x | Day RVOL 1.78x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (2.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1802.50, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=4.50/2.15 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=2.15 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (2.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1806.11 (0.20%), target=1795.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.71x (15d_median=9058) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.78x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1802.50, vwap=1803.91 (aligned_diff=+0.078%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.37% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [54/322] 11:55-WIPRO-#3 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_11:55_WIPRO_SHORT_#3  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.90 | SL - | Target - | 1-Bar Slot Vol 0.33x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.44 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=123022) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.90, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.44/0.16 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.16 | Extended chase: PDL-close 0.44 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.29 (0.20%), target=195.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.33x (15d_median=123022) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.33x (15d median=123022) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.90, vwap=196.20 (aligned_diff=+0.153%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [55/322] 11:55-POWERGRID-#4 (POWERGRID | Energy | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:55_POWERGRID_SHORT_#4  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.45 | SL - | Target - | 1-Bar Slot Vol 0.79x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.21) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=72472) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.45, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.05/0.21 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.21 | Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.97 (0.20%), target=259.41, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=191, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.88x (15d_median=72472) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.88x (15d median=72472) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.45, vwap=261.98 (aligned_diff=+0.584%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [56/322] 11:55-TATAPOWER-#5 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_11:55_TATAPOWER_SHORT_#5  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.25 | SL - | Target - | 1-Bar Slot Vol 6.2x | Day RVOL 6.33x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.65) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.25, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.75/0.65 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.65 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.65) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.96 (0.20%), target=355.83, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=8.02x (15d_median=33263) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=6.33x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.25, vwap=361.95 (aligned_diff=+1.299%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [57/322] 11:55-NESTLEIND-#6 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_11:55_NESTLEIND_SHORT_#6  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1265.90 | SL - | Target - | 1-Bar Slot Vol 5.04x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.80 exceeds 0.50*ATR (0.93) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1265.90, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=9.80/0.93 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.93 | Extended chase: PDL-close 9.80 exceeds 0.50*ATR (0.93) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1268.43 (0.20%), target=1260.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.04x (15d_median=7372) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1265.90, vwap=1271.52 (aligned_diff=+0.442%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.55% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [58/322] 11:55-BRITANNIA-#7 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:55_BRITANNIA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4793.90 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.60 exceeds 0.50*ATR (3.39) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=1857) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4793.90, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=11.60/3.39 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.39 | Extended chase: PDL-close 11.60 exceeds 0.50*ATR (3.39) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4803.49 (0.20%), target=4774.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=1857) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=1857) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4793.90, vwap=4819.21 (aligned_diff=+0.525%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.55% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [59/322] 11:55-CIPLA-#8 (CIPLA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_11:55_CIPLA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1400.50 | SL - | Target - | 1-Bar Slot Vol 1.35x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.00 exceeds 0.50*ATR (1.24) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1400.50, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=6.00/1.24 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.24 | Extended chase: PDL-close 6.00 exceeds 0.50*ATR (1.24) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1403.60 (0.22%), target=1394.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.63x (15d_median=9558) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1400.50, vwap=1409.68 (aligned_diff=+0.651%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.37% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [60/322] 11:55-BIOCON-#9 (BIOCON | Pharma | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:55_BIOCON_SHORT_#9  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.366.90 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.7x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.36) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BIOCON suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=21643) with Day RVOL 0.70x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=366.90, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.65/0.36 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.36 | Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.63 (0.20%), target=365.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=136, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BIOCON suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.66x (15d_median=21643) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=21643) with Day RVOL 0.70x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.70x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=366.90, vwap=368.55 (aligned_diff=+0.448%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.37% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [61/322] 11:55-HCLTECH-#10 (HCLTECH | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_11:55_HCLTECH_SHORT_#10  |  Micro S3 File: scans/2026-11-12/11-55_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1380.40 | SL - | Target - | 1-Bar Slot Vol 0.54x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.10 exceeds 0.50*ATR (1.26) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HCLTECH suppressed for 3 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=31004) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=28.43 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1380.40, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=9.10/1.26 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.26 | Extended chase: PDL-close 9.10 exceeds 0.50*ATR (1.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1383.16 (0.20%), target=1374.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=11:55, cap=50000, open_pos=0/3, qty=36, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HCLTECH suppressed for 3 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.54x (15d_median=31004) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=31004) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1380.40, vwap=1387.27 (aligned_diff=+0.495%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [62/322] 12:00-INFY-#1 (INFY | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:00_INFY_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1142.50 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (1.02) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=109880) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1142.50, trigger=1143.66 (PDL=1144.00), day_high=1154.80, chase=1.50/1.02 | close<=1143.66 (PDL-0.03%), day_high>=1143.66, chase<=1.02 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (1.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1144.79 (0.20%), target=1137.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=109880) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=109880) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1142.50, vwap=1146.87 (aligned_diff=+0.381%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.94% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [63/322] 12:00-TECHM-#2 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:00_TECHM_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.1772.60 | SL Rs.1776.15 | Target Rs.1765.50 | 1-Bar Slot Vol 2.33x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 2/10): Notional cap leaves risk ₹167 < min ₹300 | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1772.60, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=0.90/1.81 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.81 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1776.15 (0.20%), target=1765.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:00, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.33x (15d_median=20230) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1772.60, vwap=1776.97 (aligned_diff=+0.246%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.94% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹167 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [64/322] 12:00-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:00_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2431.60 | SL - | Target - | 1-Bar Slot Vol 7.16x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.50 exceeds 0.50*ATR (2.50) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2431.60, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=10.50/2.50 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.50 | Extended chase: PDL-close 10.50 exceeds 0.50*ATR (2.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2438.80 (0.30%), target=2417.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.16x (15d_median=33936) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2431.60, vwap=2448.03 (aligned_diff=+0.671%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.94% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [65/322] 12:00-AUROPHARMA-#4 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:00_AUROPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1800.00 | SL - | Target - | 1-Bar Slot Vol 4.96x | Day RVOL 1.78x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.00 exceeds 0.50*ATR (2.21) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1800.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=7.00/2.21 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=2.21 | Extended chase: PDL-close 7.00 exceeds 0.50*ATR (2.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1805.30 (0.29%), target=1789.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.23x (15d_median=7748) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.78x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1800.00, vwap=1803.81 (aligned_diff=+0.211%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [66/322] 12:00-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:00_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.61 | SL - | Target - | 1-Bar Slot Vol 0.84x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.73 exceeds 0.50*ATR (0.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=97311) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.61, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.73/0.16 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.16 | Extended chase: PDL-close 0.73 exceeds 0.50*ATR (0.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.00 (0.20%), target=194.83, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.84x (15d_median=97311) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=97311) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.61, vwap=196.18 (aligned_diff=+0.291%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.94% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [67/322] 12:00-POWERGRID-#6 (POWERGRID | Energy | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:00_POWERGRID_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.35 | SL - | Target - | 1-Bar Slot Vol 1.0x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.20) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=68944) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.35, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.15/0.20 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.20 | Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.87 (0.20%), target=259.31, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.00x (15d_median=68944) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=68944) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.35, vwap=261.95 (aligned_diff=+0.611%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [68/322] 12:00-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:00_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.10 | SL - | Target - | 1-Bar Slot Vol 1.72x | Day RVOL 6.13x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.63) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.10, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.90/0.63 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.63 | Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.63) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.81 (0.20%), target=355.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.24x (15d_median=74946) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=6.13x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.10, vwap=361.90 (aligned_diff=+1.326%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [69/322] 12:00-NESTLEIND-#8 (NESTLEIND | FMCG | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:00_NESTLEIND_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1265.30 | SL - | Target - | 1-Bar Slot Vol 0.89x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.40 exceeds 0.50*ATR (0.90) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1265.30, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=10.40/0.90 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.90 | Extended chase: PDL-close 10.40 exceeds 0.50*ATR (0.90) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1267.83 (0.20%), target=1260.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.42x (15d_median=9444) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1265.30, vwap=1271.44 (aligned_diff=+0.483%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [70/322] 12:00-CIPLA-#9 (CIPLA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:00_CIPLA_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1401.70 | SL - | Target - | 1-Bar Slot Vol 1.23x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.80 exceeds 0.50*ATR (1.21) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1401.70, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.80/1.21 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.21 | Extended chase: PDL-close 4.80 exceeds 0.50*ATR (1.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1404.50 (0.20%), target=1396.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.51x (15d_median=7242) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1401.70, vwap=1409.53 (aligned_diff=+0.556%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [71/322] 12:00-BRITANNIA-#10 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:00_BRITANNIA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4797.20 | SL - | Target - | 1-Bar Slot Vol 0.19x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.30 exceeds 0.50*ATR (3.37) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=2062) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4797.20, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=8.30/3.37 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.37 | Extended chase: PDL-close 8.30 exceeds 0.50*ATR (3.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4806.79 (0.20%), target=4778.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=2062) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=2062) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4797.20, vwap=4818.95 (aligned_diff=+0.451%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.45% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [72/322] 12:00-BIOCON-#11 (BIOCON | Pharma | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:00_BIOCON_SHORT_#11  |  Micro S3 File: scans/2026-11-12/12-00_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.366.80 | SL - | Target - | 1-Bar Slot Vol 0.2x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.35) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BIOCON suppressed for 2 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=25222) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.33 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=366.80, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.75/0.35 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.35 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.53 (0.20%), target=365.34, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:00, cap=50000, open_pos=0/3, qty=136, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BIOCON suppressed for 2 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=25222) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=25222) with Day RVOL 0.67x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=366.80, vwap=368.54 (aligned_diff=+0.472%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.33% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [73/322] 12:05-INFY-#1 (INFY | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:05_INFY_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1142.50 | SL - | Target - | 1-Bar Slot Vol 0.21x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.97) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INFY suppressed for 3 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=146510) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1142.50, trigger=1143.66 (PDL=1144.00), day_high=1154.80, chase=1.50/0.97 | close<=1143.66 (PDL-0.03%), day_high>=1143.66, chase<=0.97 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.97) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1144.79 (0.20%), target=1137.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INFY suppressed for 3 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=146510) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=146510) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1142.50, vwap=1146.82 (aligned_diff=+0.377%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [74/322] 12:05-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:05_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2432.80 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.30 exceeds 0.50*ATR (2.50) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2432.80, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=9.30/2.50 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.50 | Extended chase: PDL-close 9.30 exceeds 0.50*ATR (2.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2437.67 (0.20%), target=2423.06, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.26x (15d_median=31314) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2432.80, vwap=2447.75 (aligned_diff=+0.611%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [75/322] 12:05-TECHM-#3 (TECHM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:05_TECHM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1772.30 | SL - | Target - | 1-Bar Slot Vol 0.18x | Day RVOL 0.48x
- **Kya & Kyun Samjha (FAILED 5/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=28136) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1772.30, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=1.20/1.74 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.74 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1775.84 (0.20%), target=1765.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.93x (15d_median=28136) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.93x (15d median=28136) with Day RVOL 0.48x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.48x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.48x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1772.30, vwap=1776.93 (aligned_diff=+0.261%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [76/322] 12:05-AUROPHARMA-#4 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:05_AUROPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1800.10 | SL - | Target - | 1-Bar Slot Vol 1.92x | Day RVOL 1.74x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.90 exceeds 0.50*ATR (2.08) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1800.10, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=6.90/2.08 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=2.08 | Extended chase: PDL-close 6.90 exceeds 0.50*ATR (2.08) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1803.70 (0.20%), target=1792.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.15x (15d_median=8770) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.74x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1800.10, vwap=1803.74 (aligned_diff=+0.202%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [77/322] 12:05-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:05_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.63 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.23x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.71 exceeds 0.50*ATR (0.15) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=128687) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.63, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.71/0.15 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.15 | Extended chase: PDL-close 0.71 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.02 (0.20%), target=194.85, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=128687) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=128687) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.23x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.63, vwap=196.16 (aligned_diff=+0.270%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [78/322] 12:05-CIPLA-#6 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:05_CIPLA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1403.10 | SL - | Target - | 1-Bar Slot Vol 1.01x | Day RVOL 0.94x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.40 exceeds 0.50*ATR (1.22) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=11330) with Day RVOL 0.94x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1403.10, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.40/1.22 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.22 | Extended chase: PDL-close 3.40 exceeds 0.50*ATR (1.22) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.91 (0.20%), target=1397.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.01x (15d_median=11330) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=11330) with Day RVOL 0.94x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.94x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1403.10, vwap=1409.37 (aligned_diff=+0.445%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [79/322] 12:05-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:05_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.30 | SL - | Target - | 1-Bar Slot Vol 14.7x | Day RVOL 6.03x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.63) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=34)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.30, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.70/0.63 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.63 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.63) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=358.55 (0.35%), target=354.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=14.70x (15d_median=34252) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=6.03x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.30, vwap=361.74 (aligned_diff=+1.227%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [80/322] 12:05-POWERGRID-#8 (POWERGRID | Energy | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:05_POWERGRID_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.35 | SL - | Target - | 1-Bar Slot Vol 0.64x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.19) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=86118) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.35, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.15/0.19 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.19 | Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.87 (0.20%), target=259.31, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.72x (15d_median=86118) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=86118) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.35, vwap=261.92 (aligned_diff=+0.599%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [81/322] 12:05-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:05_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1265.60 | SL - | Target - | 1-Bar Slot Vol 0.52x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.10 exceeds 0.50*ATR (0.87) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=13268) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1265.60, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=10.10/0.87 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.87 | Extended chase: PDL-close 10.10 exceeds 0.50*ATR (0.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1268.13 (0.20%), target=1260.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.58x (15d_median=13268) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=13268) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1265.60, vwap=1271.37 (aligned_diff=+0.454%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [82/322] 12:05-BRITANNIA-#10 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:05_BRITANNIA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4799.40 | SL - | Target - | 1-Bar Slot Vol 0.71x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.10 exceeds 0.50*ATR (3.48) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=1736) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4799.40, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=6.10/3.48 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.48 | Extended chase: PDL-close 6.10 exceeds 0.50*ATR (3.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4809.00 (0.20%), target=4780.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.71x (15d_median=1736) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=1736) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4799.40, vwap=4818.31 (aligned_diff=+0.392%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [83/322] 12:05-BIOCON-#11 (BIOCON | Pharma | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:05_BIOCON_SHORT_#11  |  Micro S3 File: scans/2026-11-12/12-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.366.75 | SL - | Target - | 1-Bar Slot Vol 0.16x | Day RVOL 0.64x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.80 exceeds 0.50*ATR (0.33) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BIOCON suppressed for 1 more bar(s) (unlock_bar=34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.16x (15d median=50934) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=366.75, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.80/0.33 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.33 | Extended chase: PDL-close 0.80 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.48 (0.20%), target=365.29, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:05, cap=50000, open_pos=0/3, qty=136, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BIOCON suppressed for 1 more bar(s) (unlock_bar=34) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.16x (15d_median=50934) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.16x (15d median=50934) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.64x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=366.75, vwap=368.53 (aligned_diff=+0.483%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [84/322] 12:10-TCS-#1 (TCS | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:10_TCS_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2434.90 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.20 exceeds 0.50*ATR (2.43) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=24771) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2434.90, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=7.20/2.43 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.43 | Extended chase: PDL-close 7.20 exceeds 0.50*ATR (2.43) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2439.77 (0.20%), target=2425.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=24771) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=24771) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2434.90, vwap=2447.64 (aligned_diff=+0.521%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [85/322] 12:10-INFY-#2 (INFY | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:10_INFY_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1142.90 | SL - | Target - | 1-Bar Slot Vol 0.3x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.93) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INFY suppressed for 2 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.30x (15d median=158992) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1142.90, trigger=1143.66 (PDL=1144.00), day_high=1154.80, chase=1.10/0.93 | close<=1143.66 (PDL-0.03%), day_high>=1143.66, chase<=0.93 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.93) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1145.19 (0.20%), target=1138.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:10, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INFY suppressed for 2 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.30x (15d_median=158992) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.30x (15d median=158992) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1142.90, vwap=1146.76 (aligned_diff=+0.337%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [86/322] 12:10-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_12:10_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1800.40 | SL - | Target - | 1-Bar Slot Vol 5.08x | Day RVOL 1.7x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.60 exceeds 0.50*ATR (1.99)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1800.40, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=6.60/1.99 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.99 | Extended chase: PDL-close 6.60 exceeds 0.50*ATR (1.99) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1804.00 (0.20%), target=1793.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.08x (15d_median=5814) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.70x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1800.40, vwap=1803.63 (aligned_diff=+0.179%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.08% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [87/322] 12:10-CIPLA-#4 (CIPLA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_12:10_CIPLA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1404.10 | SL - | Target - | 1-Bar Slot Vol 3.17x | Day RVOL 0.97x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.40 exceeds 0.50*ATR (1.21)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1404.10, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=2.40/1.21 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.21 | Extended chase: PDL-close 2.40 exceeds 0.50*ATR (1.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1406.91 (0.20%), target=1398.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.17x (15d_median=8462) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.97x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1404.10, vwap=1409.07 (aligned_diff=+0.353%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.08% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [88/322] 12:10-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:10_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.62 | SL - | Target - | 1-Bar Slot Vol 0.32x | Day RVOL 0.23x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.72 exceeds 0.50*ATR (0.15) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=121574) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.62, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.72/0.15 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.15 | Extended chase: PDL-close 0.72 exceeds 0.50*ATR (0.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.01 (0.20%), target=194.84, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=121574) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=121574) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.23x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.62, vwap=196.15 (aligned_diff=+0.270%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [89/322] 12:10-POWERGRID-#6 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:10_POWERGRID_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.40 | SL - | Target - | 1-Bar Slot Vol 0.98x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=66594) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.40, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.10/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.92 (0.20%), target=259.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=192, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.98x (15d_median=66594) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=66594) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.40, vwap=261.90 (aligned_diff=+0.573%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.17% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [90/322] 12:10-NESTLEIND-#7 (NESTLEIND | FMCG | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_12:10_NESTLEIND_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1264.80 | SL - | Target - | 1-Bar Slot Vol 2.01x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.90 exceeds 0.50*ATR (0.87)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1264.80, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=10.90/0.87 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.87 | Extended chase: PDL-close 10.90 exceeds 0.50*ATR (0.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1267.33 (0.20%), target=1259.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.01x (15d_median=12516) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1264.80, vwap=1271.12 (aligned_diff=+0.497%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.44% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [91/322] 12:10-BRITANNIA-#8 (BRITANNIA | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:10_BRITANNIA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4800.10 | SL - | Target - | 1-Bar Slot Vol 0.55x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.40 exceeds 0.50*ATR (3.46) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=1088) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4800.10, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=5.40/3.46 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.46 | Extended chase: PDL-close 5.40 exceeds 0.50*ATR (3.46) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4809.70 (0.20%), target=4780.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=1088) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=1088) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4800.10, vwap=4818.01 (aligned_diff=+0.372%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.44% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [92/322] 12:10-HCLTECH-#9 (HCLTECH | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:10_HCLTECH_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-10_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1381.10 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.47x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.40 exceeds 0.50*ATR (1.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=29643) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=32.23 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1381.10, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=8.40/1.18 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.18 | Extended chase: PDL-close 8.40 exceeds 0.50*ATR (1.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1383.86 (0.20%), target=1375.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:10, cap=50000, open_pos=0/3, qty=36, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.28x (15d_median=29643) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=29643) with Day RVOL 0.47x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.47x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.47x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1381.10, vwap=1387.04 (aligned_diff=+0.428%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.84% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [93/322] 12:15-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:15_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.902.80 | SL - | Target - | 1-Bar Slot Vol 1.06x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=29416) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=902.80, trigger=902.98 (PDL=903.25), day_high=913.90, chase=0.45/0.61 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.61 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=904.61 (0.20%), target=899.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.06x (15d_median=29416) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=29416) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=902.80, vwap=906.96 (aligned_diff=+0.459%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [94/322] 12:15-INFY-#2 (INFY | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:15_INFY_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1142.70 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.91) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: INFY suppressed for 1 more bar(s) (unlock_bar=36) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=164032) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1142.70, trigger=1143.66 (PDL=1144.00), day_high=1154.80, chase=1.30/0.91 | close<=1143.66 (PDL-0.03%), day_high>=1143.66, chase<=0.91 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.91) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1144.99 (0.20%), target=1138.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=43, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: INFY suppressed for 1 more bar(s) (unlock_bar=36) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.27x (15d_median=164032) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=164032) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1142.70, vwap=1146.71 (aligned_diff=+0.350%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.70% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [95/322] 12:15-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:15_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2432.60 | SL - | Target - | 1-Bar Slot Vol 0.36x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.50 exceeds 0.50*ATR (2.36) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=31028) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2432.60, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=9.50/2.36 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.36 | Extended chase: PDL-close 9.50 exceeds 0.50*ATR (2.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2437.47 (0.20%), target=2422.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=31028) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=31028) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2432.60, vwap=2447.51 (aligned_diff=+0.609%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.70% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [96/322] 12:15-CIPLA-#4 (CIPLA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:15_CIPLA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1404.40 | SL - | Target - | 1-Bar Slot Vol 0.79x | Day RVOL 0.95x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.10 exceeds 0.50*ATR (1.20) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1404.40, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=2.10/1.20 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.20 | Extended chase: PDL-close 2.10 exceeds 0.50*ATR (1.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1407.21 (0.20%), target=1398.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.71x (15d_median=10251) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.95x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1404.40, vwap=1409.00 (aligned_diff=+0.326%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [97/322] 12:15-AUROPHARMA-#5 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:15_AUROPHARMA_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1798.90 | SL - | Target - | 1-Bar Slot Vol 2.36x | Day RVOL 1.69x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.10 exceeds 0.50*ATR (1.94) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1798.90, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=8.10/1.94 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.94 | Extended chase: PDL-close 8.10 exceeds 0.50*ATR (1.94) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1802.50 (0.20%), target=1791.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.01x (15d_median=8079) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.69x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1798.90, vwap=1803.54 (aligned_diff=+0.257%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [98/322] 12:15-WIPRO-#6 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:15_WIPRO_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.55 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.23x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.79 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=103995) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.55, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.79/0.14 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.14 | Extended chase: PDL-close 0.79 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.94 (0.20%), target=194.77, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=103995) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=103995) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.23x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.55, vwap=196.15 (aligned_diff=+0.306%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.70% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [99/322] 12:15-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_12:15_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.30 | SL - | Target - | 1-Bar Slot Vol 0.89x | Day RVOL 5.71x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.62)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.30, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.70/0.62 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.62 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.62) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=358.05 (0.21%), target=355.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:15, cap=50000, open_pos=0/3, qty=139, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.88x (15d_median=44400) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=5.71x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.30, vwap=361.64 (aligned_diff=+1.200%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.08% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [100/322] 12:15-POWERGRID-#8 (POWERGRID | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:15_POWERGRID_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.15 | SL - | Target - | 1-Bar Slot Vol 1.88x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.15, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.35/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.67 (0.20%), target=259.11, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.88x (15d_median=66796) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.15, vwap=261.84 (aligned_diff=+0.645%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.08% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [101/322] 12:15-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:15_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1264.10 | SL - | Target - | 1-Bar Slot Vol 0.66x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.60 exceeds 0.50*ATR (0.86) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1264.10, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=11.60/0.86 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.86 | Extended chase: PDL-close 11.60 exceeds 0.50*ATR (0.86) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1266.63 (0.20%), target=1259.04, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.34x (15d_median=12436) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1264.10, vwap=1271.03 (aligned_diff=+0.545%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [102/322] 12:15-BRITANNIA-#10 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:15_BRITANNIA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4796.80 | SL - | Target - | 1-Bar Slot Vol 0.16x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.70 exceeds 0.50*ATR (3.35) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.20x (15d median=2644) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4796.80, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=8.70/3.35 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.35 | Extended chase: PDL-close 8.70 exceeds 0.50*ATR (3.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4806.39 (0.20%), target=4777.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.20x (15d_median=2644) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.20x (15d median=2644) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4796.80, vwap=4817.78 (aligned_diff=+0.435%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [103/322] 12:15-HCLTECH-#11 (HCLTECH | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:15_HCLTECH_SHORT_#11  |  Micro S3 File: scans/2026-11-12/12-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1379.70 | SL - | Target - | 1-Bar Slot Vol 0.4x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.80 exceeds 0.50*ATR (1.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HCLTECH suppressed for 3 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.40x (15d median=25214) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=34.02 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1379.70, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=9.80/1.16 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.16 | Extended chase: PDL-close 9.80 exceeds 0.50*ATR (1.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1382.46 (0.20%), target=1374.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:15, cap=50000, open_pos=0/3, qty=36, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HCLTECH suppressed for 3 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.40x (15d_median=25214) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.40x (15d median=25214) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1379.70, vwap=1386.94 (aligned_diff=+0.522%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.70% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [104/322] 12:20-TCS-#1 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:20_TCS_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2435.00 | SL - | Target - | 1-Bar Slot Vol 0.55x | Day RVOL 0.64x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.10 exceeds 0.50*ATR (2.33) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=25472) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2435.00, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=7.10/2.33 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.33 | Extended chase: PDL-close 7.10 exceeds 0.50*ATR (2.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2439.87 (0.20%), target=2425.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.55x (15d_median=25472) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.55x (15d median=25472) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.64x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2435.00, vwap=2447.37 (aligned_diff=+0.505%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [105/322] 12:20-TATACONSUM-#2 (TATACONSUM | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:20_TATACONSUM_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1081.60 | SL - | Target - | 1-Bar Slot Vol 1.25x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 4/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.25x (15d median=15219) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1081.60, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=0.60/0.86 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.86 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1083.76 (0.20%), target=1077.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=46, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.25x (15d_median=15219) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.25x (15d median=15219) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1081.60, vwap=1089.67 (aligned_diff=+0.741%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [106/322] 12:20-TECHM-#3 (TECHM | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:20_TECHM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1772.60 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.5x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=25008) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1772.60, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=0.90/1.61 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.61 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1776.15 (0.20%), target=1765.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:20, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.28x (15d_median=25008) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=25008) with Day RVOL 0.50x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.50x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.50x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1772.60, vwap=1776.45 (aligned_diff=+0.217%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [107/322] 12:20-AUROPHARMA-#4 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:20_AUROPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1799.50 | SL - | Target - | 1-Bar Slot Vol 0.46x | Day RVOL 1.66x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.50 exceeds 0.50*ATR (1.86) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=11785) with Day RVOL 1.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1799.50, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=7.50/1.86 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.86 | Extended chase: PDL-close 7.50 exceeds 0.50*ATR (1.86) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1803.10 (0.20%), target=1792.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.04x (15d_median=11785) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=11785) with Day RVOL 1.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.66x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1799.50, vwap=1803.52 (aligned_diff=+0.223%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [108/322] 12:20-CIPLA-#5 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:20_CIPLA_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1403.40 | SL - | Target - | 1-Bar Slot Vol 0.62x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.16) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=10053) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1403.40, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.10/1.16 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.16 | Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1406.21 (0.20%), target=1397.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.72x (15d_median=10053) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.72x (15d median=10053) with Day RVOL 0.93x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1403.40, vwap=1408.94 (aligned_diff=+0.393%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [109/322] 12:20-WIPRO-#6 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:20_WIPRO_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.59 | SL - | Target - | 1-Bar Slot Vol 0.15x | Day RVOL 0.23x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=124218) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.59, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.75/0.14 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.14 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.98 (0.20%), target=194.81, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.22x (15d_median=124218) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=124218) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.23x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.59, vwap=196.14 (aligned_diff=+0.280%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [110/322] 12:20-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:20_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.40 | SL - | Target - | 1-Bar Slot Vol 1.71x | Day RVOL 5.49x
- **Kya & Kyun Samjha (FAILED 2/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=39)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=357.40, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.60/0.60 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.60 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=358.11 (0.20%), target=355.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.71x (15d_median=57744) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=5.49x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.40, vwap=361.61 (aligned_diff=+1.164%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [111/322] 12:20-NESTLEIND-#8 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:20_NESTLEIND_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.70 | SL - | Target - | 1-Bar Slot Vol 1.06x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.00 exceeds 0.50*ATR (0.84) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=13136) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.70, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.00/0.84 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.84 | Extended chase: PDL-close 12.00 exceeds 0.50*ATR (0.84) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1266.23 (0.20%), target=1258.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.06x (15d_median=13136) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.06x (15d median=13136) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.70, vwap=1270.89 (aligned_diff=+0.566%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [112/322] 12:20-POWERGRID-#9 (POWERGRID | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:20_POWERGRID_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.15 | SL - | Target - | 1-Bar Slot Vol 1.68x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.19) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.15, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.35/0.19 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.19 | Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.67 (0.20%), target=259.11, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.68x (15d_median=80725) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.15, vwap=261.77 (aligned_diff=+0.619%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.02% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [113/322] 12:20-BRITANNIA-#10 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:20_BRITANNIA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4799.30 | SL - | Target - | 1-Bar Slot Vol 0.15x | Day RVOL 0.29x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.20 exceeds 0.50*ATR (3.27) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.20x (15d median=1680) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4799.30, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=6.20/3.27 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.27 | Extended chase: PDL-close 6.20 exceeds 0.50*ATR (3.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4808.90 (0.20%), target=4780.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.20x (15d_median=1680) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.20x (15d median=1680) with Day RVOL 0.29x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.29x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.29x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4799.30, vwap=4817.66 (aligned_diff=+0.381%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.47% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [114/322] 12:20-HCLTECH-#11 (HCLTECH | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:20_HCLTECH_SHORT_#11  |  Micro S3 File: scans/2026-11-12/12-20_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1381.40 | SL - | Target - | 1-Bar Slot Vol 0.43x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.10 exceeds 0.50*ATR (1.16) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HCLTECH suppressed for 2 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=24952) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.90 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1381.40, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=8.10/1.16 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.16 | Extended chase: PDL-close 8.10 exceeds 0.50*ATR (1.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1384.16 (0.20%), target=1375.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:20, cap=50000, open_pos=0/3, qty=36, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HCLTECH suppressed for 2 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=24952) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=24952) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1381.40, vwap=1386.86 (aligned_diff=+0.394%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [115/322] 12:25-TCS-#1 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:25_TCS_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2434.40 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.64x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.70 exceeds 0.50*ATR (2.24) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=23642) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2434.40, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=7.70/2.24 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.24 | Extended chase: PDL-close 7.70 exceeds 0.50*ATR (2.24) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2439.27 (0.20%), target=2424.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.47x (15d_median=23642) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=23642) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.64x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2434.40, vwap=2447.29 (aligned_diff=+0.527%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [116/322] 12:25-TATACONSUM-#2 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:25_TATACONSUM_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1081.80 | SL - | Target - | 1-Bar Slot Vol 0.57x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 5/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=16078) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1081.80, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=0.40/0.85 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.85 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1083.96 (0.20%), target=1077.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.87x (15d_median=16078) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=16078) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1081.80, vwap=1089.47 (aligned_diff=+0.704%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [117/322] 12:25-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:25_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1802.00 | SL - | Target - | 1-Bar Slot Vol 2.24x | Day RVOL 1.66x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.00 exceeds 0.50*ATR (1.87) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1802.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=5.00/1.87 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.87 | Extended chase: PDL-close 5.00 exceeds 0.50*ATR (1.87) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1805.60 (0.20%), target=1794.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.24x (15d_median=6192) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.66x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1802.00, vwap=1803.49 (aligned_diff=+0.083%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.13% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [118/322] 12:25-WIPRO-#4 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:25_WIPRO_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.60 | SL - | Target - | 1-Bar Slot Vol 0.11x | Day RVOL 0.23x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.74 exceeds 0.50*ATR (0.13) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.12x (15d median=134070) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.60, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.74/0.13 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.13 | Extended chase: PDL-close 0.74 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.99 (0.20%), target=194.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.12x (15d_median=134070) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.12x (15d median=134070) with Day RVOL 0.23x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.23x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.23x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.60, vwap=196.14 (aligned_diff=+0.275%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [119/322] 12:25-CIPLA-#5 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:25_CIPLA_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.80 | SL - | Target - | 1-Bar Slot Vol 0.26x | Day RVOL 0.9x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.70 exceeds 0.50*ATR (1.17) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=21162) with Day RVOL 0.90x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.80, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.70/1.17 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.17 | Extended chase: PDL-close 3.70 exceeds 0.50*ATR (1.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.61 (0.20%), target=1397.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.28x (15d_median=21162) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=21162) with Day RVOL 0.90x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.90x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.80, vwap=1408.88 (aligned_diff=+0.432%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.13% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [120/322] 12:25-TATAPOWER-#6 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:25_TATAPOWER_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.45 | SL - | Target - | 1-Bar Slot Vol 3.45x | Day RVOL 5.39x
- **Kya & Kyun Samjha (FAILED 2/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=39)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=357.45, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.55/0.58 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.58 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=358.16 (0.20%), target=356.03, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.45x (15d_median=30615) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=5.39x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.45, vwap=361.58 (aligned_diff=+1.142%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [121/322] 12:25-NESTLEIND-#7 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:25_NESTLEIND_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1264.10 | SL - | Target - | 1-Bar Slot Vol 0.73x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.60 exceeds 0.50*ATR (0.81) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=10864) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1264.10, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=11.60/0.81 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.81 | Extended chase: PDL-close 11.60 exceeds 0.50*ATR (0.81) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1266.63 (0.20%), target=1259.04, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.01x (15d_median=10864) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.01x (15d median=10864) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1264.10, vwap=1270.81 (aligned_diff=+0.528%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [122/322] 12:25-POWERGRID-#8 (POWERGRID | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:25_POWERGRID_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.20 | SL - | Target - | 1-Bar Slot Vol 1.34x | Day RVOL 0.67x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.18) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 1 more bar(s) (unlock_bar=38)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.20, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.30/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.72 (0.20%), target=259.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.87x (15d_median=56750) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.67x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.20, vwap=261.74 (aligned_diff=+0.588%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [123/322] 12:25-BRITANNIA-#9 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:25_BRITANNIA_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4797.60 | SL - | Target - | 1-Bar Slot Vol 0.96x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.90 exceeds 0.50*ATR (3.31) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=1208) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4797.60, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=7.90/3.31 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.31 | Extended chase: PDL-close 7.90 exceeds 0.50*ATR (3.31) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4807.20 (0.20%), target=4778.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.96x (15d_median=1208) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=1208) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4797.60, vwap=4817.09 (aligned_diff=+0.405%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.51% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [124/322] 12:25-HCLTECH-#10 (HCLTECH | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:25_HCLTECH_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1381.50 | SL - | Target - | 1-Bar Slot Vol 0.94x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.00 exceeds 0.50*ATR (1.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: HCLTECH suppressed for 1 more bar(s) (unlock_bar=38) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=18504) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=36.73 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1381.50, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=8.00/1.12 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.12 | Extended chase: PDL-close 8.00 exceeds 0.50*ATR (1.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1384.26 (0.20%), target=1375.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:25, cap=50000, open_pos=0/3, qty=36, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: HCLTECH suppressed for 1 more bar(s) (unlock_bar=38) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.94x (15d_median=18504) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.94x (15d median=18504) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1381.50, vwap=1386.74 (aligned_diff=+0.378%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [125/322] 12:30-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:30_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.902.10 | SL - | Target - | 1-Bar Slot Vol 1.14x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.60) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=39) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=16910) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=902.10, trigger=902.98 (PDL=903.25), day_high=913.90, chase=1.15/0.60 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.60 | Extended chase: PDL-close 1.15 exceeds 0.50*ATR (0.60) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=903.90 (0.20%), target=898.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.14x (15d_median=16910) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=16910) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=902.10, vwap=906.73 (aligned_diff=+0.511%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [126/322] 12:30-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:30_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2434.40 | SL - | Target - | 1-Bar Slot Vol 0.17x | Day RVOL 0.63x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.70 exceeds 0.50*ATR (2.16) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.19x (15d median=40572) with Day RVOL 0.63x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.63x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2434.40, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=7.70/2.16 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.16 | Extended chase: PDL-close 7.70 exceeds 0.50*ATR (2.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2439.27 (0.20%), target=2424.66, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.19x (15d_median=40572) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.19x (15d median=40572) with Day RVOL 0.63x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.63x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.63x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2434.40, vwap=2447.22 (aligned_diff=+0.524%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.67% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [127/322] 12:30-TATACONSUM-#3 (TATACONSUM | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:30_TATACONSUM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1081.10 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.84) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.50x (15d median=15460) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1081.10, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=1.10/0.84 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.84 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.84) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1083.26 (0.20%), target=1076.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.50x (15d_median=15460) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.50x (15d median=15460) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1081.10, vwap=1089.34 (aligned_diff=+0.756%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [128/322] 12:30-AUROPHARMA-#4 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_12:30_AUROPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1798.40 | SL - | Target - | 1-Bar Slot Vol 6.16x | Day RVOL 1.68x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.60 exceeds 0.50*ATR (1.91)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1798.40, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=8.60/1.91 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.91 | Extended chase: PDL-close 8.60 exceeds 0.50*ATR (1.91) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1803.00 (0.26%), target=1789.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.16x (15d_median=9007) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.68x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1798.40, vwap=1803.29 (aligned_diff=+0.271%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.10% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [129/322] 12:30-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:30_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.68 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.66 exceeds 0.50*ATR (0.13) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.24x (15d median=122896) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.68, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.66/0.13 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.13 | Extended chase: PDL-close 0.66 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.07 (0.20%), target=194.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.24x (15d_median=122896) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.24x (15d median=122896) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.68, vwap=196.13 (aligned_diff=+0.229%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.67% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [130/322] 12:30-CIPLA-#6 (CIPLA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:30_CIPLA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1403.20 | SL - | Target - | 1-Bar Slot Vol 0.77x | Day RVOL 0.88x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.30 exceeds 0.50*ATR (1.16) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.77x (15d median=11574) with Day RVOL 0.88x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1403.20, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.30/1.16 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.16 | Extended chase: PDL-close 3.30 exceeds 0.50*ATR (1.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1406.01 (0.20%), target=1397.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.77x (15d_median=11574) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.77x (15d median=11574) with Day RVOL 0.88x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.88x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1403.20, vwap=1408.78 (aligned_diff=+0.396%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.10% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [131/322] 12:30-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:30_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.00 | SL - | Target - | 1-Bar Slot Vol 1.93x | Day RVOL 5.25x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.56) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=39)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.00, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.00/0.56 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.56 | Extended chase: PDL-close 1.00 exceeds 0.50*ATR (0.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.71 (0.20%), target=355.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:30, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=39) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.88x (15d_median=27558) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=5.25x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.00, vwap=361.56 (aligned_diff=+1.261%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.03% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [132/322] 12:30-POWERGRID-#8 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:30_POWERGRID_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.20 | SL - | Target - | 1-Bar Slot Vol 0.79x | Day RVOL 0.66x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.19) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.97x (15d median=66158) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.20, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.30/0.19 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.19 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=260.72 (0.20%), target=259.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=192, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.97x (15d_median=66158) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.97x (15d median=66158) with Day RVOL 0.66x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.66x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.20, vwap=261.72 (aligned_diff=+0.581%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.03% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [133/322] 12:30-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:30_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.70 | SL - | Target - | 1-Bar Slot Vol 1.04x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.00 exceeds 0.50*ATR (0.83) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=13041) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.70, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=13.00/0.83 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.83 | Extended chase: PDL-close 13.00 exceeds 0.50*ATR (0.83) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.23 (0.20%), target=1257.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.04x (15d_median=13041) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.04x (15d median=13041) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.70, vwap=1270.66 (aligned_diff=+0.626%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [134/322] 12:30-BRITANNIA-#10 (BRITANNIA | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:30_BRITANNIA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4792.10 | SL - | Target - | 1-Bar Slot Vol 0.51x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.40 exceeds 0.50*ATR (3.34) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=1290) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4792.10, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=13.40/3.34 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.34 | Extended chase: PDL-close 13.40 exceeds 0.50*ATR (3.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4801.68 (0.20%), target=4772.94, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.70x (15d_median=1290) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.70x (15d median=1290) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4792.10, vwap=4816.70 (aligned_diff=+0.511%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [135/322] 12:30-HCLTECH-#11 (HCLTECH | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:30_HCLTECH_SHORT_#11  |  Micro S3 File: scans/2026-11-12/12-30_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1380.70 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.46x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.80 exceeds 0.50*ATR (1.09) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=31042) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.79 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1380.70, trigger=1389.08 (PDL=1389.50), day_high=1399.00, chase=8.80/1.09 | close<=1389.08 (PDL-0.03%), day_high>=1389.08, chase<=1.09 | Extended chase: PDL-close 8.80 exceeds 0.50*ATR (1.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1383.46 (0.20%), target=1375.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:30, cap=50000, open_pos=0/3, qty=36, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.46x (15d_median=31042) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=31042) with Day RVOL 0.46x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.46x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.46x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1380.70, vwap=1386.66 (aligned_diff=+0.430%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.67% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [136/322] 12:35-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:35_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.902.40 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.60) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=20638) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=902.40, trigger=902.98 (PDL=903.25), day_high=913.90, chase=0.85/0.60 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.60 | Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.60) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=904.20 (0.20%), target=898.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:35, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.71x (15d_median=20638) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=20638) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=902.40, vwap=906.66 (aligned_diff=+0.470%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.62% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [137/322] 12:35-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:35_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2434.10 | SL - | Target - | 1-Bar Slot Vol 0.39x | Day RVOL 0.62x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.00 exceeds 0.50*ATR (2.09) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=31972) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2434.10, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=8.00/2.09 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.09 | Extended chase: PDL-close 8.00 exceeds 0.50*ATR (2.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2438.97 (0.20%), target=2424.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.39x (15d_median=31972) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=31972) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.62x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2434.10, vwap=2447.10 (aligned_diff=+0.531%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.66% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [138/322] 12:35-TMPV-#3 (TMPV | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_12:35_TMPV_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty 0 | Entry Rs.296.10 | SL Rs.296.85 | Target Rs.294.60 | 1-Bar Slot Vol 1.24x | Day RVOL 0.73x
- **Kya & Kyun Samjha (FAILED 1/10): Notional cap leaves risk ₹211 < min ₹300 | #10 Sizing & Risk Gate: Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=296.10, trigger=296.31 (PDL=296.40), day_high=301.65, chase=0.30/0.30 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.30 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=296.85 (0.25%), target=294.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:35, cap=50000, open_pos=0/3, qty=168, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.38x (15d_median=62270) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.73x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=296.10, vwap=298.96 (aligned_diff=+0.957%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | FAIL | Qty 0 \| REJECTED: Notional cap leaves risk ₹211 < min ₹300 | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | Sizing Gate: Calculated qty=0 (Risk/Notional cap check failed) |

### [139/322] 12:35-TATACONSUM-#4 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:35_TATACONSUM_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.90 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.30 exceeds 0.50*ATR (0.84) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 1 more bar(s) (unlock_bar=40) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=15615) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.90, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=2.30/0.84 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.84 | Extended chase: PDL-close 2.30 exceeds 0.50*ATR (0.84) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1082.06 (0.20%), target=1075.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 1 more bar(s) (unlock_bar=40) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.53x (15d_median=15615) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=15615) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.90, vwap=1089.15 (aligned_diff=+0.849%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.62% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [140/322] 12:35-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:35_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.70 | SL - | Target - | 1-Bar Slot Vol 0.11x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.64 exceeds 0.50*ATR (0.13) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.15x (15d median=156088) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.70, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.64/0.13 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.13 | Extended chase: PDL-close 0.64 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.09 (0.20%), target=194.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.15x (15d_median=156088) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.15x (15d median=156088) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.70, vwap=196.13 (aligned_diff=+0.219%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.66% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [141/322] 12:35-AUROPHARMA-#6 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:35_AUROPHARMA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1798.30 | SL - | Target - | 1-Bar Slot Vol 1.91x | Day RVOL 1.65x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 8.70 exceeds 0.50*ATR (1.88) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1798.30, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=8.70/1.88 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.88 | Extended chase: PDL-close 8.70 exceeds 0.50*ATR (1.88) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1801.90 (0.20%), target=1791.10, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.98x (15d_median=9174) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.65x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1798.30, vwap=1803.21 (aligned_diff=+0.272%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.14% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [142/322] 12:35-CIPLA-#7 (CIPLA | Pharma | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:35_CIPLA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.00 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=16134) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.00, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.50/1.14 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.14 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1404.80 (0.20%), target=1396.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=16134) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=16134) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.00, vwap=1408.73 (aligned_diff=+0.478%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.14% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [143/322] 12:35-TATAPOWER-#8 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:35_TATAPOWER_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.70 | SL - | Target - | 1-Bar Slot Vol 2.2x | Day RVOL 5.14x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.54) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.70, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.30/0.54 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.54 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (0.54) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.41 (0.20%), target=355.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:35, cap=50000, open_pos=0/3, qty=140, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.20x (15d_median=25400) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=5.14x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.70, vwap=361.54 (aligned_diff=+1.339%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [144/322] 12:35-POWERGRID-#9 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:35_POWERGRID_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.00 | SL - | Target - | 1-Bar Slot Vol 0.6x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.19) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=80372) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.00, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.50/0.19 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.19 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.52 (0.20%), target=258.96, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.63x (15d_median=80372) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=80372) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.00, vwap=261.70 (aligned_diff=+0.650%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [145/322] 12:35-BRITANNIA-#10 (BRITANNIA | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:35_BRITANNIA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4792.70 | SL - | Target - | 1-Bar Slot Vol 2.14x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.80 exceeds 0.50*ATR (3.24) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=42) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4792.70, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=12.80/3.24 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.24 | Extended chase: PDL-close 12.80 exceeds 0.50*ATR (3.24) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4802.29 (0.20%), target=4773.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.14x (15d_median=1020) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4792.70, vwap=4815.43 (aligned_diff=+0.472%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.62% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 75.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [146/322] 12:35-NESTLEIND-#11 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:35_NESTLEIND_SHORT_#11  |  Micro S3 File: scans/2026-11-12/12-35_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.40 | SL - | Target - | 1-Bar Slot Vol 1.32x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.30 exceeds 0.50*ATR (0.84) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=38.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.40, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=13.30/0.84 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.84 | Extended chase: PDL-close 13.30 exceeds 0.50*ATR (0.84) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1264.92 (0.20%), target=1257.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:35, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.32x (15d_median=13620) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.40, vwap=1270.45 (aligned_diff=+0.634%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.62% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [147/322] 12:40-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:40_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.901.60 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.60) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=43) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=18165) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=901.60, trigger=902.98 (PDL=903.25), day_high=913.90, chase=1.65/0.60 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.60 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.60) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=903.40 (0.20%), target=898.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.52x (15d_median=18165) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.52x (15d median=18165) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=901.60, vwap=906.61 (aligned_diff=+0.553%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [148/322] 12:40-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:40_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2435.80 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.62x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.30 exceeds 0.50*ATR (2.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=27582) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2435.80, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=6.30/2.04 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.04 | Extended chase: PDL-close 6.30 exceeds 0.50*ATR (2.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2440.67 (0.20%), target=2426.06, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=27582) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=27582) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.62x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2435.80, vwap=2447.04 (aligned_diff=+0.459%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [149/322] 12:40-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:40_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1800.00 | SL - | Target - | 1-Bar Slot Vol 2.47x | Day RVOL 1.62x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.00 exceeds 0.50*ATR (1.85) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1800.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=7.00/1.85 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.85 | Extended chase: PDL-close 7.00 exceeds 0.50*ATR (1.85) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1803.60 (0.20%), target=1792.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.47x (15d_median=7668) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.62x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1800.00, vwap=1803.14 (aligned_diff=+0.174%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.06% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [150/322] 12:40-TATACONSUM-#4 (TATACONSUM | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:40_TATACONSUM_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.20 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.00 exceeds 0.50*ATR (0.82) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.89x (15d median=8860) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.20, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=3.00/0.82 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.82 | Extended chase: PDL-close 3.00 exceeds 0.50*ATR (0.82) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1081.36 (0.20%), target=1074.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=12:40, cap=50000, open_pos=0/3, qty=46, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.89x (15d_median=8860) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.89x (15d median=8860) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.20, vwap=1088.97 (aligned_diff=+0.897%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [151/322] 12:40-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:40_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.60 | SL - | Target - | 1-Bar Slot Vol 0.37x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.74 exceeds 0.50*ATR (0.13) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=144272) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.60, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.74/0.13 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.13 | Extended chase: PDL-close 0.74 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.99 (0.20%), target=194.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=144272) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=144272) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.60, vwap=196.12 (aligned_diff=+0.265%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [152/322] 12:40-CIPLA-#6 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:40_CIPLA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.50 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.13) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=9102) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.50, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.00/1.13 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.13 | Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.31 (0.20%), target=1396.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=9102) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=9102) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.50, vwap=1408.67 (aligned_diff=+0.438%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.06% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [153/322] 12:40-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:40_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.60 | SL - | Target - | 1-Bar Slot Vol 1.46x | Day RVOL 5.05x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.53) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=43)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.60, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.40/0.53 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.53 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.31 (0.20%), target=355.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.56x (15d_median=33635) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=5.05x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.60, vwap=361.52 (aligned_diff=+1.361%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [154/322] 12:40-BRITANNIA-#8 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:40_BRITANNIA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4788.20 | SL - | Target - | 1-Bar Slot Vol 0.56x | Day RVOL 0.31x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 17.30 exceeds 0.50*ATR (3.17) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=1194) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4788.20, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=17.30/3.17 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.17 | Extended chase: PDL-close 17.30 exceeds 0.50*ATR (3.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4797.78 (0.20%), target=4769.04, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.20x (15d_median=1194) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=1194) with Day RVOL 0.31x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.31x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.31x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4788.20, vwap=4815.02 (aligned_diff=+0.557%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [155/322] 12:40-POWERGRID-#9 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:40_POWERGRID_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.80 | SL - | Target - | 1-Bar Slot Vol 1.2x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.70 exceeds 0.50*ATR (0.18) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=54324) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.80, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.70/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.70 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.32 (0.20%), target=258.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.20x (15d_median=54324) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.20x (15d median=54324) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.80, vwap=261.67 (aligned_diff=+0.715%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.96% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [156/322] 12:40-TMPV-#10 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:40_TMPV_SHORT_#10  |  Micro S3 File: scans/2026-11-12/12-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.294.20 | SL - | Target - | 1-Bar Slot Vol 7.58x | Day RVOL 0.81x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.20 exceeds 0.50*ATR (0.36) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=43)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=39.87 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=294.20, trigger=296.31 (PDL=296.40), day_high=301.65, chase=2.20/0.36 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.36 | Extended chase: PDL-close 2.20 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=296.15 (0.66%), target=290.30, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:40, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.58x (15d_median=55775) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.81x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=294.20, vwap=298.48 (aligned_diff=+1.434%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.56% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [157/322] 12:45-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:45_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.901.15 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.10 exceeds 0.50*ATR (0.58) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=43) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=15604) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=901.15, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.10/0.58 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.58 | Extended chase: PDL-close 2.10 exceeds 0.50*ATR (0.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=902.95 (0.20%), target=897.55, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=15604) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=15604) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=901.15, vwap=906.56 (aligned_diff=+0.597%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [158/322] 12:45-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:45_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2435.60 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.50 exceeds 0.50*ATR (1.96) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=35660) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2435.60, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=6.50/1.96 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=1.96 | Extended chase: PDL-close 6.50 exceeds 0.50*ATR (1.96) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2440.47 (0.20%), target=2425.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=35660) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=35660) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2435.60, vwap=2446.86 (aligned_diff=+0.460%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [159/322] 12:45-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:45_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1799.80 | SL - | Target - | 1-Bar Slot Vol 7.46x | Day RVOL 1.66x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 7.20 exceeds 0.50*ATR (1.78) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1799.80, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=7.20/1.78 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.78 | Extended chase: PDL-close 7.20 exceeds 0.50*ATR (1.78) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1803.40 (0.20%), target=1792.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.46x (15d_median=8052) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.66x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1799.80, vwap=1802.95 (aligned_diff=+0.175%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [160/322] 12:45-WIPRO-#4 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_12:45_WIPRO_SHORT_#4  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.73 | SL - | Target - | 1-Bar Slot Vol 0.14x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.61 exceeds 0.50*ATR (0.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=130509) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.73, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.61/0.12 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.12 | Extended chase: PDL-close 0.61 exceeds 0.50*ATR (0.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.12 (0.20%), target=194.95, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.27x (15d_median=130509) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=130509) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.73, vwap=196.12 (aligned_diff=+0.199%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.50% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [161/322] 12:45-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_12:45_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1078.50 | SL - | Target - | 1-Bar Slot Vol 0.58x | Day RVOL 0.32x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.70 exceeds 0.50*ATR (0.81) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=44) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.73x (15d median=8557) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1078.50, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=3.70/0.81 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.81 | Extended chase: PDL-close 3.70 exceeds 0.50*ATR (0.81) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1080.66 (0.20%), target=1074.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=44) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.73x (15d_median=8557) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.73x (15d median=8557) with Day RVOL 0.32x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.32x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.32x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1078.50, vwap=1088.85 (aligned_diff=+0.951%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [162/322] 12:45-CIPLA-#6 (CIPLA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:45_CIPLA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1401.60 | SL - | Target - | 1-Bar Slot Vol 2.66x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.14) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=42)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1401.60, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.90/1.14 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.14 | Extended chase: PDL-close 4.90 exceeds 0.50*ATR (1.14) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1404.40 (0.20%), target=1396.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.66x (15d_median=8856) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1401.60, vwap=1408.39 (aligned_diff=+0.482%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.07% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [163/322] 12:45-TMPV-#7 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_12:45_TMPV_SHORT_#7  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.294.65 | SL - | Target - | 1-Bar Slot Vol 2.54x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.38) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=43)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=294.65, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.75/0.38 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.38 | Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=295.24 (0.20%), target=293.47, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.49x (15d_median=50030) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=294.65, vwap=298.35 (aligned_diff=+1.240%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.43% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [164/322] 12:45-TATAPOWER-#8 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_12:45_TATAPOWER_SHORT_#8  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.40 | SL - | Target - | 1-Bar Slot Vol 1.95x | Day RVOL 4.94x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.51) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=43)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.40, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.60/0.51 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.51 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.11 (0.20%), target=354.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=43) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.01x (15d_median=23547) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.94x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.40, vwap=361.51 (aligned_diff=+1.414%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.12% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [165/322] 12:45-POWERGRID-#9 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_12:45_POWERGRID_SHORT_#9  |  Micro S3 File: scans/2026-11-12/12-45_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.85 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.18) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 1 more bar(s) (unlock_bar=42) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=81385) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=40.97 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.85, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.65/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.37 (0.20%), target=258.81, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=12:45, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 1 more bar(s) (unlock_bar=42) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.71x (15d_median=81385) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.71x (15d median=81385) with Day RVOL 0.65x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.85, vwap=261.65 (aligned_diff=+0.688%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.12% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [166/322] 13:00-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:00_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.00 | SL - | Target - | 1-Bar Slot Vol 0.54x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.25 exceeds 0.50*ATR (0.57) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=16563) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.00, trigger=902.98 (PDL=903.25), day_high=913.90, chase=3.25/0.57 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.57 | Extended chase: PDL-close 3.25 exceeds 0.50*ATR (0.57) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=901.80 (0.20%), target=896.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=16563) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=16563) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.00, vwap=906.28 (aligned_diff=+0.693%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [167/322] 13:00-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:00_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2441.00 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.62x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=29734) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=2441.00, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=1.10/2.00 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.00 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2445.88 (0.20%), target=2431.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=29734) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=29734) with Day RVOL 0.62x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.62x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.62x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2441.00, vwap=2446.53 (aligned_diff=+0.226%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.68% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [168/322] 13:00-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:00_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1805.00 | SL - | Target - | 1-Bar Slot Vol 5.21x | Day RVOL 1.62x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.00 exceeds 0.50*ATR (1.73) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1805.00 vs VWAP=1802.85 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1805.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=2.00/1.73 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.73 | Extended chase: PDL-close 2.00 exceeds 0.50*ATR (1.73) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1808.61 (0.20%), target=1797.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.64x (15d_median=8046) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.62x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1805.00, vwap=1802.85 (aligned_diff=-0.119%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1805.00 vs VWAP=1802.85 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.82% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [169/322] 13:00-TATACONSUM-#4 (TATACONSUM | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:00_TATACONSUM_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.90 | SL - | Target - | 1-Bar Slot Vol 0.46x | Day RVOL 0.33x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.30 exceeds 0.50*ATR (0.80) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=12902) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.90, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=2.30/0.80 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.80 | Extended chase: PDL-close 2.30 exceeds 0.50*ATR (0.80) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1082.06 (0.20%), target=1075.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=46, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.49x (15d_median=12902) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.49x (15d median=12902) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.33x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.90, vwap=1088.22 (aligned_diff=+0.765%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [170/322] 13:00-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:00_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.98 | SL - | Target - | 1-Bar Slot Vol 0.16x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.36 exceeds 0.50*ATR (0.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.20x (15d median=104374) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.98, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.36/0.12 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.12 | Extended chase: PDL-close 0.36 exceeds 0.50*ATR (0.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.37 (0.20%), target=195.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.20x (15d_median=104374) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.20x (15d median=104374) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.98, vwap=196.11 (aligned_diff=+0.066%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.68% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [171/322] 13:00-SUNPHARMA-#6 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:00_SUNPHARMA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1886.50 | SL - | Target - | 1-Bar Slot Vol 2.1x | Day RVOL 1.0x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.72) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1886.50 vs VWAP=1882.24 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1886.50, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=3.90/1.72 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.72 | Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.72) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1890.27 (0.20%), target=1878.96, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=26, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.31x (15d_median=16344) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.00x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1886.50, vwap=1882.24 (aligned_diff=-0.226%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1886.50 vs VWAP=1882.24 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.82% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [172/322] 13:00-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:00_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.10 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 4.79x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.50) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=33886) with Day RVOL 4.79x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.10, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.90/0.50 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.50 | Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.81 (0.20%), target=355.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=140, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.11x (15d_median=33886) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.11x (15d median=33886) with Day RVOL 4.79x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.79x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.10, vwap=361.47 (aligned_diff=+1.209%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [173/322] 13:00-POWERGRID-#8 (POWERGRID | Energy | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:00_POWERGRID_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.10 | SL - | Target - | 1-Bar Slot Vol 0.83x | Day RVOL 0.64x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.18) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.83x (15d median=66824) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.10, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.40/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.62 (0.20%), target=259.06, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=192, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.83x (15d_median=66824) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.83x (15d median=66824) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.64x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.10, vwap=261.59 (aligned_diff=+0.570%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [174/322] 13:00-TMPV-#9 (TMPV | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_13:00_TMPV_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.294.55 | SL - | Target - | 1-Bar Slot Vol 1.18x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.37)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=294.55, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.85/0.37 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.37 | Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=295.14 (0.20%), target=293.37, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=169, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.52x (15d_median=65034) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=294.55, vwap=298.08 (aligned_diff=+1.184%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.56% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [175/322] 13:00-NESTLEIND-#10 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:00_NESTLEIND_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-00_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.80 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.90 exceeds 0.50*ATR (0.84) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=20342) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=37.10 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.80, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.90/0.84 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.84 | Extended chase: PDL-close 12.90 exceeds 0.50*ATR (0.84) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.33 (0.20%), target=1257.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:00, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.53x (15d_median=20342) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=20342) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.80, vwap=1269.75 (aligned_diff=+0.547%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [176/322] 13:05-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:05_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.60 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.65 exceeds 0.50*ATR (0.56) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=16156) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.60, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.65/0.56 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.56 | Extended chase: PDL-close 2.65 exceeds 0.50*ATR (0.56) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=902.40 (0.20%), target=897.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=16156) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=16156) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.60, vwap=906.25 (aligned_diff=+0.623%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [177/322] 13:05-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:05_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2438.30 | SL - | Target - | 1-Bar Slot Vol 0.39x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.80 exceeds 0.50*ATR (2.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=35965) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2438.30, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=3.80/2.04 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.04 | Extended chase: PDL-close 3.80 exceeds 0.50*ATR (2.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2443.18 (0.20%), target=2428.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.44x (15d_median=35965) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=35965) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2438.30, vwap=2446.46 (aligned_diff=+0.334%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [178/322] 13:05-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:05_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1804.60 | SL - | Target - | 1-Bar Slot Vol 2.85x | Day RVOL 1.61x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.40 exceeds 0.50*ATR (1.68) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=48) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1804.60 vs VWAP=1802.88 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1804.60, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=2.40/1.68 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.68 | Extended chase: PDL-close 2.40 exceeds 0.50*ATR (1.68) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1808.21 (0.20%), target=1797.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.36x (15d_median=10809) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.61x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1804.60, vwap=1802.88 (aligned_diff=-0.095%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1804.60 vs VWAP=1802.88 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [179/322] 13:05-TATACONSUM-#4 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:05_TATACONSUM_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.60 | SL - | Target - | 1-Bar Slot Vol 0.59x | Day RVOL 0.33x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.60 exceeds 0.50*ATR (0.76) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=11451) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.60, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=2.60/0.76 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.76 | Extended chase: PDL-close 2.60 exceeds 0.50*ATR (0.76) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1081.76 (0.20%), target=1075.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=11451) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=11451) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.33x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.60, vwap=1088.09 (aligned_diff=+0.780%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [180/322] 13:05-WIPRO-#5 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:05_WIPRO_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.90 | SL - | Target - | 1-Bar Slot Vol 0.23x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.44 exceeds 0.50*ATR (0.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.23x (15d median=116812) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.90, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.44/0.12 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.12 | Extended chase: PDL-close 0.44 exceeds 0.50*ATR (0.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.29 (0.20%), target=195.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.23x (15d_median=116812) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.23x (15d median=116812) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.90, vwap=196.11 (aligned_diff=+0.107%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [181/322] 13:05-TMPV-#6 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:05_TMPV_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.20 | SL - | Target - | 1-Bar Slot Vol 1.1x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.38) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.12x (15d median=67204) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.20, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.20/0.38 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.38 | Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.79 (0.20%), target=294.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.12x (15d_median=67204) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.12x (15d median=67204) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.20, vwap=298.03 (aligned_diff=+0.950%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.37% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [182/322] 13:05-SUNPHARMA-#7 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:05_SUNPHARMA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1886.30 | SL - | Target - | 1-Bar Slot Vol 3.16x | Day RVOL 1.02x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.10 exceeds 0.50*ATR (1.68) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 3 more bar(s) (unlock_bar=48) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1886.30 vs VWAP=1882.41 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1886.30, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=4.10/1.68 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.68 | Extended chase: PDL-close 4.10 exceeds 0.50*ATR (1.68) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1890.07 (0.20%), target=1878.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.16x (15d_median=16879) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.02x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1886.30, vwap=1882.41 (aligned_diff=-0.207%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1886.30 vs VWAP=1882.41 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [183/322] 13:05-TATAPOWER-#8 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:05_TATAPOWER_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.25 | SL - | Target - | 1-Bar Slot Vol 1.96x | Day RVOL 4.72x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.48) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=357.25, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.75/0.48 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.48 | Extended chase: PDL-close 0.75 exceeds 0.50*ATR (0.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.96 (0.20%), target=355.83, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.96x (15d_median=45248) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.72x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.25, vwap=361.44 (aligned_diff=+1.159%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.26% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [184/322] 13:05-POWERGRID-#9 (POWERGRID | Energy | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:05_POWERGRID_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.260.10 | SL - | Target - | 1-Bar Slot Vol 0.69x | Day RVOL 0.64x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.18) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=68480) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=260.10, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.40/0.18 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.18 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.18) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.62 (0.20%), target=259.06, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.75x (15d_median=68480) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=68480) with Day RVOL 0.64x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.64x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.64x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=260.10, vwap=261.58 (aligned_diff=+0.566%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.26% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [185/322] 13:05-NESTLEIND-#10 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:05_NESTLEIND_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.10 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.60 exceeds 0.50*ATR (0.83) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.67x (15d median=16243) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.10, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.60/0.83 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.83 | Extended chase: PDL-close 12.60 exceeds 0.50*ATR (0.83) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.63 (0.20%), target=1258.04, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:05, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.67x (15d_median=16243) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.67x (15d median=16243) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.10, vwap=1269.66 (aligned_diff=+0.517%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [186/322] 13:05-BRITANNIA-#11 (BRITANNIA | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:05_BRITANNIA_SHORT_#11  |  Micro S3 File: scans/2026-11-12/13-05_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4790.60 | SL - | Target - | 1-Bar Slot Vol 0.43x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 14.90 exceeds 0.50*ATR (3.20) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=1312) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=35.47 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4790.60, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=14.90/3.20 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.20 | Extended chase: PDL-close 14.90 exceeds 0.50*ATR (3.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4800.18 (0.20%), target=4771.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:05, cap=50000, open_pos=0/3, qty=10, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=1312) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=1312) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4790.60, vwap=4812.38 (aligned_diff=+0.453%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [187/322] 13:10-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:10_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.65 | SL - | Target - | 1-Bar Slot Vol 0.19x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.60 exceeds 0.50*ATR (0.55) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.19x (15d median=35406) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.65, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.60/0.55 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.55 | Extended chase: PDL-close 2.60 exceeds 0.50*ATR (0.55) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=902.45 (0.20%), target=897.05, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.19x (15d_median=35406) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.19x (15d median=35406) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.65, vwap=906.20 (aligned_diff=+0.612%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [188/322] 13:10-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:10_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1806.20 | SL - | Target - | 1-Bar Slot Vol 4.04x | Day RVOL 1.63x
- **Kya & Kyun Samjha (FAILED 3/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=48) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1806.20 vs VWAP=1802.97 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1806.20, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=0.80/1.68 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.68 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1809.81 (0.20%), target=1798.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.04x (15d_median=9300) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.63x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1806.20, vwap=1802.97 (aligned_diff=-0.179%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1806.20 vs VWAP=1802.97 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.91% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [189/322] 13:10-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:10_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2437.00 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.10 exceeds 0.50*ATR (2.02) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=34113) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2437.00, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=5.10/2.02 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.02 | Extended chase: PDL-close 5.10 exceeds 0.50*ATR (2.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=2441.87 (0.20%), target=2427.26, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=34113) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=34113) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2437.00, vwap=2446.30 (aligned_diff=+0.380%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [190/322] 13:10-TMPV-#4 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:10_TMPV_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.75 | SL - | Target - | 1-Bar Slot Vol 1.63x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.38) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.75, trigger=296.31 (PDL=296.40), day_high=301.65, chase=0.65/0.38 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.38 | Extended chase: PDL-close 0.65 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=296.34 (0.20%), target=294.57, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.63x (15d_median=64248) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.75, vwap=297.97 (aligned_diff=+0.745%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.22% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [191/322] 13:10-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:10_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.80 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.33x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.40 exceeds 0.50*ATR (0.72) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.50x (15d median=11508) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.80, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=2.40/0.72 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.72 | Extended chase: PDL-close 2.40 exceeds 0.50*ATR (0.72) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1081.96 (0.20%), target=1075.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.50x (15d_median=11508) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.50x (15d median=11508) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.33x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.80, vwap=1088.01 (aligned_diff=+0.755%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [192/322] 13:10-WIPRO-#6 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:10_WIPRO_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.68 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.66 exceeds 0.50*ATR (0.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=139904) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.68, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.66/0.12 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.12 | Extended chase: PDL-close 0.66 exceeds 0.50*ATR (0.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.07 (0.20%), target=194.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.22x (15d_median=139904) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=139904) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.68, vwap=196.10 (aligned_diff=+0.214%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [193/322] 13:10-TATAPOWER-#7 (TATAPOWER | Energy | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_13:10_TATAPOWER_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.357.55 | SL - | Target - | 1-Bar Slot Vol 2.54x | Day RVOL 4.64x
- **Kya & Kyun Samjha (FAILED 1/10): #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=357.55, trigger=357.89 (PDL=358.00), day_high=367.40, chase=0.45/0.47 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.47 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=358.27 (0.20%), target=356.11, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=139, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.54x (15d_median=36607) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.64x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=357.55, vwap=361.42 (aligned_diff=+1.071%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [194/322] 13:10-SUNPHARMA-#8 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:10_SUNPHARMA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1885.90 | SL - | Target - | 1-Bar Slot Vol 1.4x | Day RVOL 1.03x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.63) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 2 more bar(s) (unlock_bar=48) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1885.90 vs VWAP=1882.47 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1885.90, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=4.50/1.63 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.63 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.63) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1889.67 (0.20%), target=1878.36, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.42x (15d_median=15519) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.03x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1885.90, vwap=1882.47 (aligned_diff=-0.182%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1885.90 vs VWAP=1882.47 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.91% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [195/322] 13:10-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:10_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.20 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.50 exceeds 0.50*ATR (0.83) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=14850) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.20, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.50/0.83 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.83 | Extended chase: PDL-close 12.50 exceeds 0.50*ATR (0.83) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.73 (0.20%), target=1258.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.63x (15d_median=14850) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.63x (15d median=14850) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.20, vwap=1269.59 (aligned_diff=+0.503%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [196/322] 13:10-POWERGRID-#10 (POWERGRID | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:10_POWERGRID_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.259.90 | SL - | Target - | 1-Bar Slot Vol 2.24x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.20) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=33.77 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=259.90, trigger=261.42 (PDL=261.50), day_high=264.50, chase=1.60/0.20 | close<=261.42 (PDL-0.03%), day_high>=261.42, chase<=0.20 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.20) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=260.42 (0.20%), target=258.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:10, cap=50000, open_pos=0/3, qty=192, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: POWERGRID suppressed for 2 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.24x (15d_median=51138) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=259.90, vwap=261.53 (aligned_diff=+0.623%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.32% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [197/322] 13:15-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:15_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.45 | SL - | Target - | 1-Bar Slot Vol 0.38x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.80 exceeds 0.50*ATR (0.55) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.38x (15d median=24584) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.45, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.80/0.55 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.55 | Extended chase: PDL-close 2.80 exceeds 0.50*ATR (0.55) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=902.25 (0.20%), target=896.85, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.38x (15d_median=24584) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.38x (15d median=24584) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.45, vwap=906.13 (aligned_diff=+0.627%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [198/322] 13:15-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:15_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2435.70 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 6.40 exceeds 0.50*ATR (1.95) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.68x (15d median=33374) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2435.70, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=6.40/1.95 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=1.95 | Extended chase: PDL-close 6.40 exceeds 0.50*ATR (1.95) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2440.57 (0.20%), target=2425.96, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.68x (15d_median=33374) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.68x (15d median=33374) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2435.70, vwap=2446.18 (aligned_diff=+0.428%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [199/322] 13:15-CIPLA-#3 (CIPLA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_13:15_CIPLA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1404.70 | SL - | Target - | 1-Bar Slot Vol 4.82x | Day RVOL 0.91x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.80 exceeds 0.50*ATR (1.24)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1404.70, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=1.80/1.24 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.24 | Extended chase: PDL-close 1.80 exceeds 0.50*ATR (1.24) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1407.51 (0.20%), target=1399.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:15, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.82x (15d_median=11554) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.91x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1404.70, vwap=1407.64 (aligned_diff=+0.209%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [200/322] 13:15-TMPV-#4 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:15_TMPV_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.50 | SL - | Target - | 1-Bar Slot Vol 0.85x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.38) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.50, trigger=296.31 (PDL=296.40), day_high=301.65, chase=0.90/0.38 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.38 | Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=296.09 (0.20%), target=294.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.35x (15d_median=56246) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.50, vwap=297.95 (aligned_diff=+0.822%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [201/322] 13:15-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:15_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1078.60 | SL - | Target - | 1-Bar Slot Vol 1.32x | Day RVOL 0.33x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (0.74) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.32x (15d median=7816) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1078.60, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=3.60/0.74 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.74 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (0.74) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1080.76 (0.20%), target=1074.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.32x (15d_median=7816) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.32x (15d median=7816) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.33x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1078.60, vwap=1087.80 (aligned_diff=+0.846%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 60.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 60.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [202/322] 13:15-SUNPHARMA-#6 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:15_SUNPHARMA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1886.00 | SL - | Target - | 1-Bar Slot Vol 3.23x | Day RVOL 1.05x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.40 exceeds 0.50*ATR (1.60) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 1 more bar(s) (unlock_bar=48) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1886.00 vs VWAP=1882.61 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1886.00, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=4.40/1.60 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.60 | Extended chase: PDL-close 4.40 exceeds 0.50*ATR (1.60) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1889.77 (0.20%), target=1878.46, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.23x (15d_median=18264) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.05x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1886.00, vwap=1882.61 (aligned_diff=-0.180%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1886.00 vs VWAP=1882.61 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [203/322] 13:15-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:15_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.42 | SL - | Target - | 1-Bar Slot Vol 0.42x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.92 exceeds 0.50*ATR (0.13) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=111122) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.42, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.92/0.13 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.13 | Extended chase: PDL-close 0.92 exceeds 0.50*ATR (0.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.81 (0.20%), target=194.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.42x (15d_median=111122) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.42x (15d median=111122) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.42, vwap=196.09 (aligned_diff=+0.342%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.78% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [204/322] 13:15-BRITANNIA-#8 (BRITANNIA | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:15_BRITANNIA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.4792.70 | SL - | Target - | 1-Bar Slot Vol 0.84x | Day RVOL 0.3x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.80 exceeds 0.50*ATR (3.05) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=49) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=1407) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=4792.70, trigger=4804.06 (PDL=4805.50), day_high=4845.00, chase=12.80/3.05 | close<=4804.06 (PDL-0.03%), day_high>=4804.06, chase<=3.05 | Extended chase: PDL-close 12.80 exceeds 0.50*ATR (3.05) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=4802.29 (0.20%), target=4773.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=10, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BRITANNIA suppressed for 2 more bar(s) (unlock_bar=49) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.84x (15d_median=1407) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=1407) with Day RVOL 0.30x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.30x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.30x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=4792.70, vwap=4811.76 (aligned_diff=+0.396%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [205/322] 13:15-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:15_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.60 | SL - | Target - | 1-Bar Slot Vol 0.57x | Day RVOL 0.81x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.10 exceeds 0.50*ATR (0.83) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=48) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=13328) with Day RVOL 0.81x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.60, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=13.10/0.83 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.83 | Extended chase: PDL-close 13.10 exceeds 0.50*ATR (0.83) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.13 (0.20%), target=1257.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.58x (15d_median=13328) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=13328) with Day RVOL 0.81x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.81x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.60, vwap=1269.53 (aligned_diff=+0.546%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [206/322] 13:15-TATAPOWER-#10 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:15_TATAPOWER_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-15_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.40 | SL - | Target - | 1-Bar Slot Vol 6.25x | Day RVOL 4.62x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.49) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=48)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=31.63 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.40, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.60/0.49 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.49 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.49) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=357.80 (0.39%), target=353.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:15, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=48) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=6.25x (15d_median=30876) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.62x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.40, vwap=361.36 (aligned_diff=+1.373%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.29% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [207/322] 13:20-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:20_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.30 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.95 exceeds 0.50*ATR (0.52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=22646) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.30, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.95/0.52 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.52 | Extended chase: PDL-close 2.95 exceeds 0.50*ATR (0.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=902.10 (0.20%), target=896.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=22646) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=22646) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.30, vwap=906.08 (aligned_diff=+0.638%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [208/322] 13:20-INFY-#2 (INFY | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:20_INFY_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1143.30 | SL - | Target - | 1-Bar Slot Vol 0.57x | Day RVOL 0.42x
- **Kya & Kyun Samjha (FAILED 3/10): #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=125140) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1143.30, trigger=1143.66 (PDL=1144.00), day_high=1154.80, chase=0.70/0.84 | close<=1143.66 (PDL-0.03%), day_high>=1143.66, chase<=0.84 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1145.59 (0.20%), target=1138.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=125140) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=125140) with Day RVOL 0.42x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.42x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.42x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1143.30, vwap=1146.31 (aligned_diff=+0.263%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.82% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [209/322] 13:20-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:20_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2432.70 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.40 exceeds 0.50*ATR (2.02) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=35999) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2432.70, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=9.40/2.02 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.02 | Extended chase: PDL-close 9.40 exceeds 0.50*ATR (2.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2437.57 (0.20%), target=2422.96, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.75x (15d_median=35999) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.75x (15d median=35999) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2432.70, vwap=2445.97 (aligned_diff=+0.543%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.82% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [210/322] 13:20-AUROPHARMA-#4 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_13:20_AUROPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.10 | SL - | Target - | 1-Bar Slot Vol 7.58x | Day RVOL 1.67x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.70)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.10, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.90/1.70 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.70 | Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.70) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1807.30 (0.23%), target=1794.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.58x (15d_median=4698) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.67x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.10, vwap=1803.07 (aligned_diff=-0.002%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [211/322] 13:20-TECHM-#5 (TECHM | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:20_TECHM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1772.00 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 4/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=24800) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1772.00, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=1.50/1.52 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.52 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1775.54 (0.20%), target=1764.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.58x (15d_median=24800) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=24800) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1772.00, vwap=1776.41 (aligned_diff=+0.248%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.82% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [212/322] 13:20-TATACONSUM-#6 (TATACONSUM | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:20_TATACONSUM_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1078.80 | SL - | Target - | 1-Bar Slot Vol 0.38x | Day RVOL 0.33x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.40 exceeds 0.50*ATR (0.71) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=12916) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1078.80, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=3.40/0.71 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.71 | Extended chase: PDL-close 3.40 exceeds 0.50*ATR (0.71) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1080.96 (0.20%), target=1074.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=46, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=12916) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=12916) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.33x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1078.80, vwap=1087.71 (aligned_diff=+0.819%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [213/322] 13:20-TMPV-#7 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:20_TMPV_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.35 | SL - | Target - | 1-Bar Slot Vol 0.49x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.36) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=81936) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.35, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.05/0.36 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.36 | Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.94 (0.20%), target=294.17, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=169, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.54x (15d_median=81936) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=81936) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.35, vwap=297.92 (aligned_diff=+0.863%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.20% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [214/322] 13:20-SUNPHARMA-#8 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:20_SUNPHARMA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1886.40 | SL - | Target - | 1-Bar Slot Vol 1.05x | Day RVOL 1.05x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.58) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1886.40 vs VWAP=1882.66 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1886.40, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=4.00/1.58 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.58 | Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.58) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1890.17 (0.20%), target=1878.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=26, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.01x (15d_median=19850) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.05x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1886.40, vwap=1882.66 (aligned_diff=-0.199%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1886.40 vs VWAP=1882.66 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [215/322] 13:20-WIPRO-#9 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:20_WIPRO_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.48 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.86 exceeds 0.50*ATR (0.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=87834) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.48, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.86/0.12 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.12 | Extended chase: PDL-close 0.86 exceeds 0.50*ATR (0.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.87 (0.20%), target=194.70, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.53x (15d_median=87834) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=87834) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.48, vwap=196.08 (aligned_diff=+0.306%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.82% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [216/322] 13:20-CIPLA-#10 (CIPLA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:20_CIPLA_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.40 | SL - | Target - | 1-Bar Slot Vol 1.2x | Day RVOL 0.91x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.10 exceeds 0.50*ATR (1.25) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=51)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.40, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.10/1.25 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.25 | Extended chase: PDL-close 4.10 exceeds 0.50*ATR (1.25) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1405.20 (0.20%), target=1396.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:20, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=51) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.97x (15d_median=20394) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.91x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.40, vwap=1407.49 (aligned_diff=+0.362%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [217/322] 13:20-NESTLEIND-#11 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:20_NESTLEIND_SHORT_#11  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.50 | SL - | Target - | 1-Bar Slot Vol 1.0x | Day RVOL 0.81x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.20 exceeds 0.50*ATR (0.82) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=10808) with Day RVOL 0.81x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.50, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=13.20/0.82 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.82 | Extended chase: PDL-close 13.20 exceeds 0.50*ATR (0.82) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.03 (0.20%), target=1257.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.00x (15d_median=10808) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=10808) with Day RVOL 0.81x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.81x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.50, vwap=1269.43 (aligned_diff=+0.546%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [218/322] 13:20-TATAPOWER-#12 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:20_TATAPOWER_SHORT_#12  |  Micro S3 File: scans/2026-11-12/13-20_Scan_71Stocks_12Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.35 | SL - | Target - | 1-Bar Slot Vol 1.98x | Day RVOL 4.58x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.47) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=30.27 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.35, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.65/0.47 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.47 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.06 (0.20%), target=354.93, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:20, cap=50000, open_pos=0/3, qty=140, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.28x (15d_median=29408) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.58x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.35, vwap=361.34 (aligned_diff=+1.381%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.17% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [219/322] 13:25-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:25_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.899.50 | SL - | Target - | 1-Bar Slot Vol 0.4x | Day RVOL 0.41x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.75 exceeds 0.50*ATR (0.54) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.40x (15d median=27291) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=899.50, trigger=902.98 (PDL=903.25), day_high=913.90, chase=3.75/0.54 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.54 | Extended chase: PDL-close 3.75 exceeds 0.50*ATR (0.54) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=901.30 (0.20%), target=895.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.40x (15d_median=27291) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.40x (15d median=27291) with Day RVOL 0.41x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.41x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.41x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=899.50, vwap=906.00 (aligned_diff=+0.717%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [220/322] 13:25-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:25_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.80 | SL - | Target - | 1-Bar Slot Vol 3.23x | Day RVOL 1.69x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.64) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.80, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.20/1.64 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.64 | Extended chase: PDL-close 3.20 exceeds 0.50*ATR (1.64) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1807.41 (0.20%), target=1796.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.50x (15d_median=9478) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.69x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.80, vwap=1803.08 (aligned_diff=-0.040%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.67% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [221/322] 13:25-TECHM-#3 (TECHM | IT | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:25_TECHM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1772.30 | SL - | Target - | 1-Bar Slot Vol 2.02x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 3/10): #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=52) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1772.30, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=1.20/1.47 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.47 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1775.84 (0.20%), target=1765.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.02x (15d_median=23235) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1772.30, vwap=1776.20 (aligned_diff=+0.220%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [222/322] 13:25-TCS-#4 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:25_TCS_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2429.60 | SL - | Target - | 1-Bar Slot Vol 0.78x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.50 exceeds 0.50*ATR (2.02) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=29142) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2429.60, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=12.50/2.02 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.02 | Extended chase: PDL-close 12.50 exceeds 0.50*ATR (2.02) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2434.46 (0.20%), target=2419.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.85x (15d_median=29142) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.85x (15d median=29142) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2429.60, vwap=2445.74 (aligned_diff=+0.660%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [223/322] 13:25-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:25_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1078.60 | SL - | Target - | 1-Bar Slot Vol 0.8x | Day RVOL 0.33x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (0.69) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=10920) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1078.60, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=3.60/0.69 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.69 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (0.69) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1080.76 (0.20%), target=1074.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.80x (15d_median=10920) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.80x (15d median=10920) with Day RVOL 0.33x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.33x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.33x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1078.60, vwap=1087.54 (aligned_diff=+0.822%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [224/322] 13:25-TMPV-#6 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:25_TMPV_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.35 | SL - | Target - | 1-Bar Slot Vol 0.9x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.34) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.90x (15d median=69235) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.35, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.05/0.34 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.34 | Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.94 (0.20%), target=294.17, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.90x (15d_median=69235) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.90x (15d median=69235) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.35, vwap=297.89 (aligned_diff=+0.853%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.19% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [225/322] 13:25-SUNPHARMA-#7 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:25_SUNPHARMA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1887.50 | SL - | Target - | 1-Bar Slot Vol 2.68x | Day RVOL 1.06x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.90 exceeds 0.50*ATR (1.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 3 more bar(s) (unlock_bar=52) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1887.50 vs VWAP=1882.80 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1887.50, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=2.90/1.53 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.53 | Extended chase: PDL-close 2.90 exceeds 0.50*ATR (1.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1891.28 (0.20%), target=1879.94, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.68x (15d_median=15460) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.06x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1887.50, vwap=1882.80 (aligned_diff=-0.250%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1887.50 vs VWAP=1882.80 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.67% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [226/322] 13:25-CIPLA-#8 (CIPLA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:25_CIPLA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.50 | SL - | Target - | 1-Bar Slot Vol 0.63x | Day RVOL 0.88x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.21) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=51)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.50, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.00/1.21 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.21 | Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.31 (0.20%), target=1396.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=51) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.51x (15d_median=10264) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.88x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.50, vwap=1407.45 (aligned_diff=+0.352%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.67% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [227/322] 13:25-WIPRO-#9 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:25_WIPRO_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.30 | SL - | Target - | 1-Bar Slot Vol 0.19x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.04 exceeds 0.50*ATR (0.12) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=148402) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.30, trigger=196.28 (PDL=196.34), day_high=197.37, chase=1.04/0.12 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.12 | Extended chase: PDL-close 1.04 exceeds 0.50*ATR (0.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.69 (0.20%), target=194.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=256, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.26x (15d_median=148402) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=148402) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.30, vwap=196.07 (aligned_diff=+0.393%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [228/322] 13:25-NESTLEIND-#10 (NESTLEIND | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:25_NESTLEIND_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-25_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.20 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.8x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.50 exceeds 0.50*ATR (0.78) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=11208) with Day RVOL 0.80x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=29.13 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.20, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=13.50/0.78 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.78 | Extended chase: PDL-close 13.50 exceeds 0.50*ATR (0.78) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1264.72 (0.20%), target=1257.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:25, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.82x (15d_median=11208) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.82x (15d median=11208) with Day RVOL 0.80x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.80x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.20, vwap=1269.37 (aligned_diff=+0.565%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [229/322] 13:30-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:30_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.899.80 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.4x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.45 exceeds 0.50*ATR (0.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=30966) with Day RVOL 0.40x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.40x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=899.80, trigger=902.98 (PDL=903.25), day_high=913.90, chase=3.45/0.53 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.53 | Extended chase: PDL-close 3.45 exceeds 0.50*ATR (0.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=901.60 (0.20%), target=896.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.29x (15d_median=30966) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=30966) with Day RVOL 0.40x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.40x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.40x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=899.80, vwap=905.95 (aligned_diff=+0.679%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.94% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [230/322] 13:30-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:30_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.10 | SL - | Target - | 1-Bar Slot Vol 3.03x | Day RVOL 1.69x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.61) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.10, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.90/1.61 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.61 | Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.61) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1806.71 (0.20%), target=1795.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.03x (15d_median=10300) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.69x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.10, vwap=1803.08 (aligned_diff=-0.001%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [231/322] 13:30-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:30_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2428.90 | SL - | Target - | 1-Bar Slot Vol 0.65x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.20 exceeds 0.50*ATR (2.04) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.69x (15d median=31110) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2428.90, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=13.20/2.04 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.04 | Extended chase: PDL-close 13.20 exceeds 0.50*ATR (2.04) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2433.76 (0.20%), target=2419.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.69x (15d_median=31110) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.69x (15d median=31110) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2428.90, vwap=2445.53 (aligned_diff=+0.680%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [232/322] 13:30-TMPV-#4 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:30_TMPV_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.30 | SL - | Target - | 1-Bar Slot Vol 0.93x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.35) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=60946) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.30, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.10/0.35 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.35 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.89 (0.20%), target=294.12, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.98x (15d_median=60946) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=60946) with Day RVOL 0.83x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.30, vwap=297.85 (aligned_diff=+0.856%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [233/322] 13:30-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:30_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1077.90 | SL - | Target - | 1-Bar Slot Vol 1.52x | Day RVOL 0.34x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.30 exceeds 0.50*ATR (0.72) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=52) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1077.90, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=4.30/0.72 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.72 | Extended chase: PDL-close 4.30 exceeds 0.50*ATR (0.72) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1080.06 (0.20%), target=1073.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.52x (15d_median=9599) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.34x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1077.90, vwap=1087.26 (aligned_diff=+0.861%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.94% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 75.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [234/322] 13:30-SUNPHARMA-#6 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:30_SUNPHARMA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1887.40 | SL - | Target - | 1-Bar Slot Vol 1.23x | Day RVOL 1.06x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.00 exceeds 0.50*ATR (1.47) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 2 more bar(s) (unlock_bar=52) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1887.40 vs VWAP=1882.86 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1887.40, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=3.00/1.47 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.47 | Extended chase: PDL-close 3.00 exceeds 0.50*ATR (1.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1891.17 (0.20%), target=1879.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.00x (15d_median=14948) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.06x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1887.40, vwap=1882.86 (aligned_diff=-0.241%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1887.40 vs VWAP=1882.86 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [235/322] 13:30-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:30_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.35 | SL - | Target - | 1-Bar Slot Vol 0.17x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.99 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.24x (15d median=93531) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.35, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.99/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.99 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.74 (0.20%), target=194.57, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.24x (15d_median=93531) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.24x (15d median=93531) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.35, vwap=196.07 (aligned_diff=+0.367%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [236/322] 13:30-CIPLA-#8 (CIPLA | Pharma | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:30_CIPLA_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-30_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1401.50 | SL - | Target - | 1-Bar Slot Vol 0.66x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.00 exceeds 0.50*ATR (1.19) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=51) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=12710) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=27.54 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1401.50, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=5.00/1.19 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.19 | Extended chase: PDL-close 5.00 exceeds 0.50*ATR (1.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1404.30 (0.20%), target=1395.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:30, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=51) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.66x (15d_median=12710) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.66x (15d median=12710) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1401.50, vwap=1407.39 (aligned_diff=+0.419%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [237/322] 13:35-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:35_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.899.80 | SL - | Target - | 1-Bar Slot Vol 0.47x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.45 exceeds 0.50*ATR (0.52) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=19126) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=899.80, trigger=902.98 (PDL=903.25), day_high=913.90, chase=3.45/0.52 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.52 | Extended chase: PDL-close 3.45 exceeds 0.50*ATR (0.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=901.60 (0.20%), target=896.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.47x (15d_median=19126) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.47x (15d median=19126) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=899.80, vwap=905.88 (aligned_diff=+0.671%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.81% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [238/322] 13:35-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:35_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.20 | SL - | Target - | 1-Bar Slot Vol 3.31x | Day RVOL 1.7x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.80 exceeds 0.50*ATR (1.55) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.20, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.80/1.55 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.55 | Extended chase: PDL-close 3.80 exceeds 0.50*ATR (1.55) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1806.81 (0.20%), target=1795.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.37x (15d_median=9100) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.70x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.20, vwap=1803.08 (aligned_diff=-0.007%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [239/322] 13:35-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:35_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2430.10 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.00 exceeds 0.50*ATR (2.01) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=29301) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2430.10, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=12.00/2.01 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.01 | Extended chase: PDL-close 12.00 exceeds 0.50*ATR (2.01) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2434.96 (0.20%), target=2420.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=29301) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=29301) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2430.10, vwap=2445.41 (aligned_diff=+0.626%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [240/322] 13:35-SUNPHARMA-#4 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:35_SUNPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1887.30 | SL - | Target - | 1-Bar Slot Vol 1.55x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.43) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 1 more bar(s) (unlock_bar=52) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1887.30 vs VWAP=1882.98 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1887.30, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=3.10/1.43 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.43 | Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.43) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1891.07 (0.20%), target=1879.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.55x (15d_median=20866) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1887.30, vwap=1882.98 (aligned_diff=-0.229%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1887.30 vs VWAP=1882.98 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [241/322] 13:35-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:35_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1078.10 | SL - | Target - | 1-Bar Slot Vol 0.42x | Day RVOL 0.34x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.10 exceeds 0.50*ATR (0.69) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 1 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.05x (15d median=8718) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1078.10, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=4.10/0.69 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.69 | Extended chase: PDL-close 4.10 exceeds 0.50*ATR (0.69) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1080.26 (0.20%), target=1073.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.05x (15d_median=8718) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.05x (15d median=8718) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.34x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1078.10, vwap=1087.19 (aligned_diff=+0.836%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.81% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [242/322] 13:35-TMPV-#6 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:35_TMPV_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.15 | SL - | Target - | 1-Bar Slot Vol 2.17x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.36) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=52)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.15, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.25/0.36 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.36 | Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.74 (0.20%), target=293.97, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.17x (15d_median=55175) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.15, vwap=297.78 (aligned_diff=+0.883%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.34% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [243/322] 13:35-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:35_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.36 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.98 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=52) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=113457) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.36, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.98/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.98 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.75 (0.20%), target=194.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:35, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=52) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.27x (15d_median=113457) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=113457) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.36, vwap=196.06 (aligned_diff=+0.357%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [244/322] 13:35-BIOCON-#8 (BIOCON | Pharma | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:35_BIOCON_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-35_Scan_71Stocks_8Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.367.05 | SL - | Target - | 1-Bar Slot Vol 0.32x | Day RVOL 0.52x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.26) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=33250) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=25.74 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=367.05, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.50/0.26 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.26 | Extended chase: PDL-close 0.50 exceeds 0.50*ATR (0.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.78 (0.20%), target=365.59, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:35, cap=50000, open_pos=0/3, qty=136, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=33250) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=33250) with Day RVOL 0.52x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.52x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.52x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=367.05, vwap=368.25 (aligned_diff=+0.326%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.76% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [245/322] 13:40-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:40_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.00 | SL - | Target - | 1-Bar Slot Vol 0.28x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.25 exceeds 0.50*ATR (0.49) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=24962) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.00, trigger=902.98 (PDL=903.25), day_high=913.90, chase=3.25/0.49 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.49 | Extended chase: PDL-close 3.25 exceeds 0.50*ATR (0.49) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=901.80 (0.20%), target=896.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.32x (15d_median=24962) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.32x (15d median=24962) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.00, vwap=905.83 (aligned_diff=+0.644%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [246/322] 13:40-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_13:40_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.00 | SL - | Target - | 1-Bar Slot Vol 3.66x | Day RVOL 1.7x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.51)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=4.00/1.51 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.51 | Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1806.61 (0.20%), target=1795.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.66x (15d_median=8826) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.70x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.00, vwap=1803.06 (aligned_diff=+0.003%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [247/322] 13:40-TECHM-#3 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:40_TECHM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1771.40 | SL - | Target - | 1-Bar Slot Vol 2.43x | Day RVOL 0.65x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.10 exceeds 0.50*ATR (1.51) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1771.40, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=2.10/1.51 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.51 | Extended chase: PDL-close 2.10 exceeds 0.50*ATR (1.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1774.94 (0.20%), target=1764.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.83x (15d_median=20256) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.65x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1771.40, vwap=1775.75 (aligned_diff=+0.245%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [248/322] 13:40-TCS-#4 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:40_TCS_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2428.80 | SL - | Target - | 1-Bar Slot Vol 1.24x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.30 exceeds 0.50*ATR (2.16) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.24x (15d median=30848) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2428.80, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=13.30/2.16 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.16 | Extended chase: PDL-close 13.30 exceeds 0.50*ATR (2.16) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2433.66 (0.20%), target=2419.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.24x (15d_median=30848) -> 20/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.24x (15d median=30848) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2428.80, vwap=2444.99 (aligned_diff=+0.662%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 65.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 65.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [249/322] 13:40-SUNPHARMA-#5 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:40_SUNPHARMA_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1889.00 | SL - | Target - | 1-Bar Slot Vol 1.23x | Day RVOL 0.93x
- **Kya & Kyun Samjha (FAILED 2/10): Confidence 62.0/100 < 70.0 | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1889.00 vs VWAP=1883.07 exceeds 0.05% tolerance | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 62.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | PASS | SHORT close=1889.00, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=1.40/1.42 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.42 | - |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1892.78 (0.20%), target=1881.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=26, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.37x (15d_median=21350) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.93x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1889.00, vwap=1883.07 (aligned_diff=-0.315%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1889.00 vs VWAP=1883.07 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 62.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 62.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [250/322] 13:40-TATACONSUM-#6 (TATACONSUM | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:40_TATACONSUM_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.10 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.34x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.10 exceeds 0.50*ATR (0.71) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.67x (15d median=10822) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.10, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=3.10/0.71 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.71 | Extended chase: PDL-close 3.10 exceeds 0.50*ATR (0.71) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1081.26 (0.20%), target=1074.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=46, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.67x (15d_median=10822) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.67x (15d median=10822) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.34x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.10, vwap=1087.07 (aligned_diff=+0.733%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [251/322] 13:40-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:40_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.47 | SL - | Target - | 1-Bar Slot Vol 0.46x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.87 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=122575) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.47, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.87/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.87 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.86 (0.20%), target=194.69, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.46x (15d_median=122575) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=122575) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.47, vwap=196.05 (aligned_diff=+0.296%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [252/322] 13:40-TMPV-#8 (TMPV | Auto | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_13:40_TMPV_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.05 | SL - | Target - | 1-Bar Slot Vol 1.5x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.35)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.05, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.35/0.35 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.35 | Extended chase: PDL-close 1.35 exceeds 0.50*ATR (0.35) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=295.64 (0.20%), target=293.87, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=169, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.79x (15d_median=57878) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.05, vwap=297.73 (aligned_diff=+0.900%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.44% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [253/322] 13:40-BIOCON-#9 (BIOCON | Pharma | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:40_BIOCON_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.367.15 | SL - | Target - | 1-Bar Slot Vol 0.48x | Day RVOL 0.51x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.40 exceeds 0.50*ATR (0.26) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: BIOCON suppressed for 3 more bar(s) (unlock_bar=55) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=18168) with Day RVOL 0.51x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=367.15, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.40/0.26 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.26 | Extended chase: PDL-close 0.40 exceeds 0.50*ATR (0.26) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.88 (0.20%), target=365.69, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:40, cap=50000, open_pos=0/3, qty=136, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: BIOCON suppressed for 3 more bar(s) (unlock_bar=55) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.54x (15d_median=18168) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.54x (15d median=18168) with Day RVOL 0.51x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.51x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.51x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=367.15, vwap=368.25 (aligned_diff=+0.299%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.74% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [254/322] 13:40-TATAPOWER-#10 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:40_TATAPOWER_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-40_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.60 | SL - | Target - | 1-Bar Slot Vol 1.48x | Day RVOL 4.23x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.42) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.89 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.60, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.40/0.42 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.42 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.31 (0.20%), target=355.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:40, cap=50000, open_pos=0/3, qty=140, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.86x (15d_median=26454) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=4.23x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.60, vwap=361.28 (aligned_diff=+1.295%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.30% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [255/322] 13:45-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:45_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.00 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.25 exceeds 0.50*ATR (0.47) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.35x (15d median=25628) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.00, trigger=902.98 (PDL=903.25), day_high=913.90, chase=3.25/0.47 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.47 | Extended chase: PDL-close 3.25 exceeds 0.50*ATR (0.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=901.80 (0.20%), target=896.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.35x (15d_median=25628) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.35x (15d median=25628) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.00, vwap=905.77 (aligned_diff=+0.637%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [256/322] 13:45-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:45_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.10 | SL - | Target - | 1-Bar Slot Vol 4.37x | Day RVOL 1.71x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.50) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.10, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.90/1.50 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.50 | Extended chase: PDL-close 3.90 exceeds 0.50*ATR (1.50) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1806.71 (0.20%), target=1795.88, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.44x (15d_median=7187) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.71x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.10, vwap=1803.05 (aligned_diff=-0.003%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.79% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [257/322] 13:45-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:45_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2429.70 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.61x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.40 exceeds 0.50*ATR (2.15) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=33069) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2429.70, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=12.40/2.15 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.15 | Extended chase: PDL-close 12.40 exceeds 0.50*ATR (2.15) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2434.56 (0.20%), target=2419.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.84x (15d_median=33069) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.84x (15d median=33069) with Day RVOL 0.61x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.61x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.61x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2429.70, vwap=2444.82 (aligned_diff=+0.618%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [258/322] 13:45-TECHM-#4 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:45_TECHM_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1769.70 | SL - | Target - | 1-Bar Slot Vol 4.71x | Day RVOL 0.7x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.80 exceeds 0.50*ATR (1.49) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1769.70, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=3.80/1.49 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.49 | Extended chase: PDL-close 3.80 exceeds 0.50*ATR (1.49) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1773.24 (0.20%), target=1762.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=4.71x (15d_median=22003) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.70x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1769.70, vwap=1775.29 (aligned_diff=+0.315%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [259/322] 13:45-TATACONSUM-#5 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:45_TATACONSUM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1079.70 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.34x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.70) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=11454) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1079.70, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=2.50/0.70 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.70 | Extended chase: PDL-close 2.50 exceeds 0.50*ATR (0.70) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1081.86 (0.20%), target=1075.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.58x (15d_median=11454) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.58x (15d median=11454) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.34x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1079.70, vwap=1086.98 (aligned_diff=+0.670%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [260/322] 13:45-SUNPHARMA-#6 (SUNPHARMA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:45_SUNPHARMA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1887.30 | SL - | Target - | 1-Bar Slot Vol 1.79x | Day RVOL 0.94x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.42) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 3 more bar(s) (unlock_bar=56) | #7 WC3_VWAP_ALIGNMENT: VWAP_MISALIGNED: SHORT close=1887.30 vs VWAP=1883.23 exceeds 0.05% tolerance**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1887.30, trigger=1889.83 (PDL=1890.40), day_high=1895.90, chase=3.10/1.42 | close<=1889.83 (PDL-0.03%), day_high>=1889.83, chase<=1.42 | Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.42) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1891.07 (0.20%), target=1879.76, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=26, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: SUNPHARMA suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.79x (15d_median=23725) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.94x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | FAIL | close=1887.30, vwap=1883.23 (aligned_diff=-0.216%) -> 0/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | VWAP_MISALIGNED: SHORT close=1887.30 vs VWAP=1883.23 exceeds 0.05% tolerance |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.79% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 72.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [261/322] 13:45-TMPV-#7 (TMPV | Auto | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:45_TMPV_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.00 | SL - | Target - | 1-Bar Slot Vol 0.74x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.10x (15d median=59917) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.00, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.40/0.34 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.34 | Extended chase: PDL-close 1.40 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=295.59 (0.20%), target=293.82, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.10x (15d_median=59917) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.10x (15d median=59917) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.00, vwap=297.71 (aligned_diff=+0.910%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [262/322] 13:45-WIPRO-#8 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:45_WIPRO_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.40 | SL - | Target - | 1-Bar Slot Vol 0.21x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.94 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=121308) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.40, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.94/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.94 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.79 (0.20%), target=194.62, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:45, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.34x (15d_median=121308) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=121308) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.40, vwap=196.04 (aligned_diff=+0.326%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.87% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [263/322] 13:45-CIPLA-#9 (CIPLA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:45_CIPLA_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1400.80 | SL - | Target - | 1-Bar Slot Vol 2.26x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.70 exceeds 0.50*ATR (1.09) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1400.80, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=5.70/1.09 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.09 | Extended chase: PDL-close 5.70 exceeds 0.50*ATR (1.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1403.60 (0.20%), target=1395.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:45, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.85x (15d_median=8888) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1400.80, vwap=1406.92 (aligned_diff=+0.435%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.79% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [264/322] 13:45-NESTLEIND-#10 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:45_NESTLEIND_SHORT_#10  |  Micro S3 File: scans/2026-11-12/13-45_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1262.80 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.76x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.90 exceeds 0.50*ATR (0.75) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=25328) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=24.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1262.80, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.90/0.75 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.75 | Extended chase: PDL-close 12.90 exceeds 0.50*ATR (0.75) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.33 (0.20%), target=1257.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:45, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.29x (15d_median=25328) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.29x (15d median=25328) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.76x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1262.80, vwap=1269.07 (aligned_diff=+0.494%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.86% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [265/322] 13:50-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:50_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.65 | SL - | Target - | 1-Bar Slot Vol 0.44x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.60 exceeds 0.50*ATR (0.48) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=24479) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.65, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.60/0.48 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.48 | Extended chase: PDL-close 2.60 exceeds 0.50*ATR (0.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=902.45 (0.20%), target=897.05, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.44x (15d_median=24479) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.44x (15d median=24479) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.65, vwap=905.70 (aligned_diff=+0.558%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [266/322] 13:50-TCS-#2 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:50_TCS_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2432.90 | SL - | Target - | 1-Bar Slot Vol 0.76x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 9.20 exceeds 0.50*ATR (2.21) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=25010) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2432.90, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=9.20/2.21 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.21 | Extended chase: PDL-close 9.20 exceeds 0.50*ATR (2.21) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2437.77 (0.20%), target=2423.16, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.76x (15d_median=25010) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.76x (15d median=25010) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2432.90, vwap=2444.67 (aligned_diff=+0.481%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [267/322] 13:50-TATACONSUM-#3 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:50_TATACONSUM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1080.50 | SL - | Target - | 1-Bar Slot Vol 0.65x | Day RVOL 0.34x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.70 exceeds 0.50*ATR (0.71) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.65x (15d median=10691) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1080.50, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=1.70/0.71 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.71 | Extended chase: PDL-close 1.70 exceeds 0.50*ATR (0.71) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1082.66 (0.20%), target=1076.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.65x (15d_median=10691) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.65x (15d median=10691) with Day RVOL 0.34x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.34x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.34x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1080.50, vwap=1086.89 (aligned_diff=+0.588%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [268/322] 13:50-AUROPHARMA-#4 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:50_AUROPHARMA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1801.60 | SL - | Target - | 1-Bar Slot Vol 3.36x | Day RVOL 1.71x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.40 exceeds 0.50*ATR (1.51) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1801.60, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=5.40/1.51 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.51 | Extended chase: PDL-close 5.40 exceeds 0.50*ATR (1.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1805.20 (0.20%), target=1794.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.41x (15d_median=9096) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.71x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1801.60, vwap=1803.04 (aligned_diff=+0.080%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [269/322] 13:50-TECHM-#5 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:50_TECHM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1770.00 | SL - | Target - | 1-Bar Slot Vol 4.52x | Day RVOL 0.73x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.48) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1770.00, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=3.50/1.48 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.48 | Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1773.54 (0.20%), target=1762.92, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.40x (15d_median=16484) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.73x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1770.00, vwap=1775.01 (aligned_diff=+0.282%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [270/322] 13:50-WIPRO-#6 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:50_WIPRO_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.64 | SL - | Target - | 1-Bar Slot Vol 0.28x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=110145) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.64, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.70/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=196.03 (0.20%), target=194.86, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.28x (15d_median=110145) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.28x (15d median=110145) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.64, vwap=196.04 (aligned_diff=+0.204%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.80% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [271/322] 13:50-CIPLA-#7 (CIPLA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:50_CIPLA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.90 | SL - | Target - | 1-Bar Slot Vol 1.07x | Day RVOL 0.83x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.10) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=57)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.90, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.60/1.10 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.10 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.10) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.71 (0.20%), target=1397.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=57) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.80x (15d_median=7934) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.83x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.90, vwap=1406.88 (aligned_diff=+0.283%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.71% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [272/322] 13:50-TMPV-#8 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:50_TMPV_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.294.95 | SL - | Target - | 1-Bar Slot Vol 1.43x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.45 exceeds 0.50*ATR (0.34) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=294.95, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.45/0.34 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.34 | Extended chase: PDL-close 1.45 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=295.54 (0.20%), target=293.77, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.43x (15d_median=57346) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=294.95, vwap=297.66 (aligned_diff=+0.910%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.49% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [273/322] 13:50-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:50_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-50_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.80 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.76x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.90 exceeds 0.50*ATR (0.77) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=57) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=15066) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.42 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.80, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=11.90/0.77 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.77 | Extended chase: PDL-close 11.90 exceeds 0.50*ATR (0.77) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1266.33 (0.20%), target=1258.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:50, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=57) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.61x (15d_median=15066) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.61x (15d median=15066) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.76x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.80, vwap=1269.01 (aligned_diff=+0.411%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [274/322] 13:55-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:55_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.901.50 | SL - | Target - | 1-Bar Slot Vol 0.41x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.49) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=24346) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=901.50, trigger=902.98 (PDL=903.25), day_high=913.90, chase=1.75/0.49 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.49 | Extended chase: PDL-close 1.75 exceeds 0.50*ATR (0.49) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=903.30 (0.20%), target=897.90, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=24346) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=24346) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=901.50, vwap=905.65 (aligned_diff=+0.458%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [275/322] 13:55-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:55_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.00 | SL - | Target - | 1-Bar Slot Vol 5.8x | Day RVOL 1.73x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.51) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=4.00/1.51 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.51 | Extended chase: PDL-close 4.00 exceeds 0.50*ATR (1.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1806.61 (0.20%), target=1795.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.80x (15d_median=5442) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.73x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.00, vwap=1803.03 (aligned_diff=+0.002%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.70% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [276/322] 13:55-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:55_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2431.00 | SL - | Target - | 1-Bar Slot Vol 0.32x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.10 exceeds 0.50*ATR (2.19) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=31659) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2431.00, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=11.10/2.19 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.19 | Extended chase: PDL-close 11.10 exceeds 0.50*ATR (2.19) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2435.86 (0.20%), target=2421.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.46x (15d_median=31659) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.46x (15d median=31659) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2431.00, vwap=2444.60 (aligned_diff=+0.556%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [277/322] 13:55-TECHM-#4 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_13:55_TECHM_SHORT_#4  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1769.00 | SL - | Target - | 1-Bar Slot Vol 5.92x | Day RVOL 0.79x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=56)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1769.00, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=4.50/1.53 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.53 | Extended chase: PDL-close 4.50 exceeds 0.50*ATR (1.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1772.90 (0.22%), target=1761.20, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.92x (15d_median=21996) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.79x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1769.00, vwap=1774.57 (aligned_diff=+0.314%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [278/322] 13:55-TMPV-#5 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_13:55_TMPV_SHORT_#5  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.20 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.33) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=59232) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.20, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.20/0.33 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.33 | Extended chase: PDL-close 1.20 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.79 (0.20%), target=294.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.07x (15d_median=59232) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.07x (15d median=59232) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.20, vwap=297.64 (aligned_diff=+0.820%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.42% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [279/322] 13:55-CIPLA-#6 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:55_CIPLA_SHORT_#6  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1403.00 | SL - | Target - | 1-Bar Slot Vol 1.0x | Day RVOL 0.82x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.09) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=57) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=9504) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1403.00, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=3.50/1.09 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.09 | Extended chase: PDL-close 3.50 exceeds 0.50*ATR (1.09) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.81 (0.20%), target=1397.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=57) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.00x (15d_median=9504) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.00x (15d median=9504) with Day RVOL 0.82x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.82x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1403.00, vwap=1406.84 (aligned_diff=+0.273%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.70% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [280/322] 13:55-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_13:55_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.50 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.84 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=56) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=106104) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.50, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.84/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.84 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.89 (0.20%), target=194.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=56) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.27x (15d_median=106104) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=106104) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.50, vwap=196.04 (aligned_diff=+0.275%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.99% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [281/322] 13:55-NESTLEIND-#8 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_13:55_NESTLEIND_SHORT_#8  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1264.70 | SL - | Target - | 1-Bar Slot Vol 0.87x | Day RVOL 0.76x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 11.00 exceeds 0.50*ATR (0.79) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=57) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=14020) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1264.70, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=11.00/0.79 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.79 | Extended chase: PDL-close 11.00 exceeds 0.50*ATR (0.79) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1267.23 (0.20%), target=1259.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=13:55, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=57) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.87x (15d_median=14020) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.87x (15d median=14020) with Day RVOL 0.76x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.76x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1264.70, vwap=1268.95 (aligned_diff=+0.335%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [282/322] 13:55-UBL-#9 (UBL | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_13:55_UBL_SHORT_#9  |  Micro S3 File: scans/2026-11-12/13-55_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1216.10 | SL - | Target - | 1-Bar Slot Vol 1.8x | Day RVOL 0.13x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.90 exceeds 0.50*ATR (0.88) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.13x < 0.65x (scored 0/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=23.45 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1216.10, trigger=1217.63 (PDL=1218.00), day_high=1235.00, chase=1.90/0.88 | close<=1217.63 (PDL-0.03%), day_high>=1217.63, chase<=0.88 | Extended chase: PDL-close 1.90 exceeds 0.50*ATR (0.88) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1218.53 (0.20%), target=1211.24, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=13:55, cap=50000, open_pos=0/3, qty=41, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.80x (15d_median=722) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.13x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.13x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1216.10, vwap=1226.14 (aligned_diff=+0.819%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 75.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [283/322] 14:00-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:00_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.901.40 | SL - | Target - | 1-Bar Slot Vol 0.27x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.47) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=24166) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=901.40, trigger=902.98 (PDL=903.25), day_high=913.90, chase=1.85/0.47 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.47 | Extended chase: PDL-close 1.85 exceeds 0.50*ATR (0.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=903.20 (0.20%), target=897.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=55, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.34x (15d_median=24166) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.34x (15d median=24166) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=901.40, vwap=905.62 (aligned_diff=+0.466%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [284/322] 14:00-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_14:00_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.40 | SL - | Target - | 1-Bar Slot Vol 3.08x | Day RVOL 1.72x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.49)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.40, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.60/1.49 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.49 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.49) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1807.01 (0.20%), target=1796.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=27, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.24x (15d_median=9293) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.72x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.40, vwap=1803.04 (aligned_diff=-0.020%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [285/322] 14:00-TCS-#3 (TCS | IT | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_14:00_TCS_SHORT_#3  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2429.00 | SL - | Target - | 1-Bar Slot Vol 0.45x | Day RVOL 0.6x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 13.10 exceeds 0.50*ATR (2.17) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=28162) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2429.00, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=13.10/2.17 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.17 | Extended chase: PDL-close 13.10 exceeds 0.50*ATR (2.17) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2433.86 (0.20%), target=2419.28, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=20, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.45x (15d_median=28162) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.45x (15d median=28162) with Day RVOL 0.60x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.60x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.60x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2429.00, vwap=2444.49 (aligned_diff=+0.634%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [286/322] 14:00-CIPLA-#4 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_14:00_CIPLA_SHORT_#4  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1405.00 | SL - | Target - | 1-Bar Slot Vol 1.14x | Day RVOL 0.81x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (1.12) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=57) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=10032) with Day RVOL 0.81x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1405.00, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=1.50/1.12 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.12 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (1.12) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1407.81 (0.20%), target=1399.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:00, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 1 more bar(s) (unlock_bar=57) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.14x (15d_median=10032) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.14x (15d median=10032) with Day RVOL 0.81x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.81x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1405.00, vwap=1406.81 (aligned_diff=+0.129%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.63% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [287/322] 14:00-TECHM-#5 (TECHM | IT | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_14:00_TECHM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1767.60 | SL - | Target - | 1-Bar Slot Vol 1.35x | Day RVOL 0.79x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.90 exceeds 0.50*ATR (1.51)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1767.60, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=5.90/1.51 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.51 | Extended chase: PDL-close 5.90 exceeds 0.50*ATR (1.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1771.14 (0.20%), target=1760.52, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=28, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.07x (15d_median=27170) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.79x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1767.60, vwap=1774.42 (aligned_diff=+0.384%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [288/322] 14:00-TMPV-#6 (TMPV | Auto | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:00_TMPV_SHORT_#6  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.35 | SL - | Target - | 1-Bar Slot Vol 1.37x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.33) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.35, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.05/0.33 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.33 | Extended chase: PDL-close 1.05 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.94 (0.20%), target=294.17, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=169, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.37x (15d_median=71206) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.35, vwap=297.59 (aligned_diff=+0.753%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.28% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [289/322] 14:00-WIPRO-#7 (WIPRO | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:00_WIPRO_SHORT_#7  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.36 | SL - | Target - | 1-Bar Slot Vol 0.22x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.98 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=114182) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.36, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.98/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.98 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.75 (0.20%), target=194.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=255, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.22x (15d_median=114182) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.22x (15d median=114182) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.36, vwap=196.03 (aligned_diff=+0.342%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.85% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [290/322] 14:00-NESTLEIND-#8 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_14:00_NESTLEIND_SHORT_#8  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1264.80 | SL - | Target - | 1-Bar Slot Vol 0.5x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 10.90 exceeds 0.50*ATR (0.79) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=57) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=19375) with Day RVOL 0.75x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1264.80, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=10.90/0.79 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.79 | Extended chase: PDL-close 10.90 exceeds 0.50*ATR (0.79) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1267.33 (0.20%), target=1259.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:00, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 1 more bar(s) (unlock_bar=57) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.57x (15d_median=19375) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.57x (15d median=19375) with Day RVOL 0.75x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1264.80, vwap=1268.90 (aligned_diff=+0.323%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.77% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [291/322] 14:00-TATAPOWER-#9 (TATAPOWER | Energy | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:00_TATAPOWER_SHORT_#9  |  Micro S3 File: scans/2026-11-12/14-00_Scan_71Stocks_9Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.40 | SL - | Target - | 1-Bar Slot Vol 2.01x | Day RVOL 3.99x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.38) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%]**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=22.22 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.40, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.60/0.38 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.38 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.38) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.11 (0.20%), target=354.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:00, cap=50000, open_pos=0/3, qty=140, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.01x (15d_median=24856) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.99x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.40, vwap=361.22 (aligned_diff=+1.334%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.24% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [292/322] 14:05-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:05_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.900.85 | SL - | Target - | 1-Bar Slot Vol 0.36x | Day RVOL 0.39x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.40 exceeds 0.50*ATR (0.47) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=24166) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=900.85, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.40/0.47 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.47 | Extended chase: PDL-close 2.40 exceeds 0.50*ATR (0.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=902.65 (0.20%), target=897.25, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.36x (15d_median=24166) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.36x (15d median=24166) with Day RVOL 0.39x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.39x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.39x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=900.85, vwap=905.57 (aligned_diff=+0.521%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [293/322] 14:05-TATACONSUM-#2 (TATACONSUM | FMCG | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:05_TATACONSUM_SHORT_#2  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1081.10 | SL - | Target - | 1-Bar Slot Vol 0.61x | Day RVOL 0.35x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.68) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=8322) with Day RVOL 0.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.35x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1081.10, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=1.10/0.68 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.68 | Extended chase: PDL-close 1.10 exceeds 0.50*ATR (0.68) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1083.26 (0.20%), target=1076.78, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=46, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.98x (15d_median=8322) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.98x (15d median=8322) with Day RVOL 0.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.35x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.35x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1081.10, vwap=1086.64 (aligned_diff=+0.510%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [294/322] 14:05-AUROPHARMA-#3 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:05_AUROPHARMA_SHORT_#3  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1802.00 | SL - | Target - | 1-Bar Slot Vol 7.16x | Day RVOL 1.74x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 5.00 exceeds 0.50*ATR (1.53) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1802.00, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=5.00/1.53 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.53 | Extended chase: PDL-close 5.00 exceeds 0.50*ATR (1.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1805.60 (0.20%), target=1794.80, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=7.16x (15d_median=4770) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.74x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1802.00, vwap=1803.02 (aligned_diff=+0.057%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.61% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [295/322] 14:05-TCS-#4 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:05_TCS_SHORT_#4  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2429.20 | SL - | Target - | 1-Bar Slot Vol 0.35x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.90 exceeds 0.50*ATR (2.13) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=29145) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2429.20, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=12.90/2.13 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.13 | Extended chase: PDL-close 12.90 exceeds 0.50*ATR (2.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2434.06 (0.20%), target=2419.48, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.39x (15d_median=29145) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.39x (15d median=29145) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2429.20, vwap=2444.40 (aligned_diff=+0.622%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [296/322] 14:05-CIPLA-#5 (CIPLA | Pharma | SHORT) — **REJECTED** (9/10 Pass, 1 Fail)

- Full ID: 2026-11-12_14:05_CIPLA_SHORT_#5  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1405.00 | SL - | Target - | 1-Bar Slot Vol 1.4x | Day RVOL 0.81x
- **Kya & Kyun Samjha (FAILED 1/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (1.11)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1405.00, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=1.50/1.11 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.11 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (1.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1407.81 (0.20%), target=1399.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=35, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.40x (15d_median=11518) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.81x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1405.00, vwap=1406.77 (aligned_diff=+0.126%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.61% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [297/322] 14:05-TECHM-#6 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:05_TECHM_SHORT_#6  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1769.10 | SL - | Target - | 1-Bar Slot Vol 5.46x | Day RVOL 0.86x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.40 exceeds 0.50*ATR (1.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1769.10, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=4.40/1.53 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.53 | Extended chase: PDL-close 4.40 exceeds 0.50*ATR (1.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1772.64 (0.20%), target=1762.02, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=5.46x (15d_median=27439) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.86x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1769.10, vwap=1773.92 (aligned_diff=+0.272%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [298/322] 14:05-TMPV-#7 (TMPV | Auto | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:05_TMPV_SHORT_#7  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.15 | SL - | Target - | 1-Bar Slot Vol 0.67x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.32) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=77484) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.15, trigger=296.31 (PDL=296.40), day_high=301.65, chase=1.25/0.32 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.32 | Extended chase: PDL-close 1.25 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=295.74 (0.20%), target=293.97, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.96x (15d_median=77484) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.96x (15d median=77484) with Day RVOL 0.84x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.15, vwap=297.57 (aligned_diff=+0.813%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.36% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [299/322] 14:05-WIPRO-#8 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:05_WIPRO_SHORT_#8  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.35 | SL - | Target - | 1-Bar Slot Vol 0.24x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.99 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.24x (15d median=144967) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.35, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.99/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.99 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.74 (0.20%), target=194.57, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.24x (15d_median=144967) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.24x (15d median=144967) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.35, vwap=196.02 (aligned_diff=+0.342%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.95% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [300/322] 14:05-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:05_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.50 | SL - | Target - | 1-Bar Slot Vol 0.47x | Day RVOL 0.75x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.20 exceeds 0.50*ATR (0.79) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=13723) with Day RVOL 0.75x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.50, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.20/0.79 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.79 | Extended chase: PDL-close 12.20 exceeds 0.50*ATR (0.79) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1266.03 (0.20%), target=1258.44, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:05, cap=50000, open_pos=0/3, qty=39, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.59x (15d_median=13723) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.59x (15d median=13723) with Day RVOL 0.75x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.75x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.50, vwap=1268.86 (aligned_diff=+0.422%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.90% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [301/322] 14:05-TATAPOWER-#10 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:05_TATAPOWER_SHORT_#10  |  Micro S3 File: scans/2026-11-12/14-05_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.50 | SL - | Target - | 1-Bar Slot Vol 1.82x | Day RVOL 3.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.37) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=21.09 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.50, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.50/0.37 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.37 | Extended chase: PDL-close 1.50 exceeds 0.50*ATR (0.37) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.21 (0.20%), target=355.08, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:05, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 3 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.18x (15d_median=19646) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.84x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.50, vwap=361.20 (aligned_diff=+1.301%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [302/322] 14:10-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:10_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.901.10 | SL - | Target - | 1-Bar Slot Vol 0.37x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.15 exceeds 0.50*ATR (0.47) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=23806) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=901.10, trigger=902.98 (PDL=903.25), day_high=913.90, chase=2.15/0.47 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.47 | Extended chase: PDL-close 2.15 exceeds 0.50*ATR (0.47) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=902.90 (0.20%), target=897.50, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.37x (15d_median=23806) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.37x (15d median=23806) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=901.10, vwap=905.53 (aligned_diff=+0.489%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [303/322] 14:10-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:10_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.90 | SL - | Target - | 1-Bar Slot Vol 3.21x | Day RVOL 1.74x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.52) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.90, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.10/1.52 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.52 | Extended chase: PDL-close 3.10 exceeds 0.50*ATR (1.52) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1807.51 (0.20%), target=1796.68, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.55x (15d_median=8806) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.74x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.90, vwap=1803.02 (aligned_diff=-0.049%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [304/322] 14:10-TATACONSUM-#3 (TATACONSUM | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:10_TATACONSUM_SHORT_#3  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1081.50 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.35x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.67) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.31x (15d median=16014) with Day RVOL 0.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.35x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1081.50, trigger=1081.88 (PDL=1082.20), day_high=1096.20, chase=0.70/0.67 | close<=1081.88 (PDL-0.03%), day_high>=1081.88, chase<=0.67 | Extended chase: PDL-close 0.70 exceeds 0.50*ATR (0.67) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1083.66 (0.20%), target=1077.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=46, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATACONSUM suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.31x (15d_median=16014) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.31x (15d median=16014) with Day RVOL 0.35x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.35x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.35x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1081.50, vwap=1086.59 (aligned_diff=+0.468%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [305/322] 14:10-TCS-#4 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:10_TCS_SHORT_#4  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2429.70 | SL - | Target - | 1-Bar Slot Vol 0.21x | Day RVOL 0.59x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.40 exceeds 0.50*ATR (2.05) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=34480) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2429.70, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=12.40/2.05 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=2.05 | Extended chase: PDL-close 12.40 exceeds 0.50*ATR (2.05) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2434.56 (0.20%), target=2419.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.26x (15d_median=34480) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.26x (15d median=34480) with Day RVOL 0.59x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.59x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.59x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2429.70, vwap=2444.34 (aligned_diff=+0.599%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [306/322] 14:10-CIPLA-#5 (CIPLA | Pharma | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_14:10_CIPLA_SHORT_#5  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1405.20 | SL - | Target - | 1-Bar Slot Vol 0.55x | Day RVOL 0.8x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.30 exceeds 0.50*ATR (1.08) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=13686) with Day RVOL 0.80x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1405.20, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=1.30/1.08 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.08 | Extended chase: PDL-close 1.30 exceeds 0.50*ATR (1.08) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1408.01 (0.20%), target=1399.58, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.86x (15d_median=13686) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.86x (15d median=13686) with Day RVOL 0.80x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.80x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1405.20, vwap=1406.75 (aligned_diff=+0.110%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.65% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [307/322] 14:10-TECHM-#6 (TECHM | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:10_TECHM_SHORT_#6  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1770.80 | SL - | Target - | 1-Bar Slot Vol 1.09x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.70 exceeds 0.50*ATR (1.53) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1770.80, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=2.70/1.53 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.53 | Extended chase: PDL-close 2.70 exceeds 0.50*ATR (1.53) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1774.34 (0.20%), target=1763.72, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.66x (15d_median=24078) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1770.80, vwap=1773.86 (aligned_diff=+0.173%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [308/322] 14:10-TMPV-#7 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:10_TMPV_SHORT_#7  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.55 | SL - | Target - | 1-Bar Slot Vol 1.74x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.33) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.55, trigger=296.31 (PDL=296.40), day_high=301.65, chase=0.85/0.33 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.33 | Extended chase: PDL-close 0.85 exceeds 0.50*ATR (0.33) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=296.14 (0.20%), target=294.37, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.74x (15d_median=67886) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.55, vwap=297.52 (aligned_diff=+0.662%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.25% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [309/322] 14:10-WIPRO-#8 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:10_WIPRO_SHORT_#8  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.42 | SL - | Target - | 1-Bar Slot Vol 0.31x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.92 exceeds 0.50*ATR (0.11) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.31x (15d median=119741) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.42, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.92/0.11 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.11 | Extended chase: PDL-close 0.92 exceeds 0.50*ATR (0.11) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.81 (0.20%), target=194.64, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.31x (15d_median=119741) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.31x (15d median=119741) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.42, vwap=196.01 (aligned_diff=+0.301%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.93% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [310/322] 14:10-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_14:10_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.20 | SL - | Target - | 1-Bar Slot Vol 0.43x | Day RVOL 0.74x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.50 exceeds 0.50*ATR (0.77) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=18934) with Day RVOL 0.74x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.20, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.50/0.77 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.77 | Extended chase: PDL-close 12.50 exceeds 0.50*ATR (0.77) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1265.73 (0.20%), target=1258.14, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 3 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.43x (15d_median=18934) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.43x (15d median=18934) with Day RVOL 0.74x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.74x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.20, vwap=1268.81 (aligned_diff=+0.442%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.92% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [311/322] 14:10-TATAPOWER-#10 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:10_TATAPOWER_SHORT_#10  |  Micro S3 File: scans/2026-11-12/14-10_Scan_71Stocks_10Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.40 | SL - | Target - | 1-Bar Slot Vol 2.2x | Day RVOL 3.8x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.36) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=19.88 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.40, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.60/0.36 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.36 | Extended chase: PDL-close 1.60 exceeds 0.50*ATR (0.36) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.11 (0.20%), target=354.98, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:10, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 2 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.20x (15d_median=24806) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.80x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.40, vwap=361.19 (aligned_diff=+1.326%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.28% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [312/322] 14:15-MARICO-#1 (MARICO | FMCG | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:15_MARICO_SHORT_#1  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.901.60 | SL - | Target - | 1-Bar Slot Vol 0.28x | Day RVOL 0.38x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.48) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.31x (15d median=26056) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=901.60, trigger=902.98 (PDL=903.25), day_high=913.90, chase=1.65/0.48 | close<=902.98 (PDL-0.03%), day_high>=902.98, chase<=0.48 | Extended chase: PDL-close 1.65 exceeds 0.50*ATR (0.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=903.40 (0.20%), target=898.00, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=55, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: MARICO suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.31x (15d_median=26056) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.31x (15d median=26056) with Day RVOL 0.38x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.38x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.38x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=901.60, vwap=905.49 (aligned_diff=+0.430%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.91% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [313/322] 14:15-AUROPHARMA-#2 (AUROPHARMA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:15_AUROPHARMA_SHORT_#2  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1803.40 | SL - | Target - | 1-Bar Slot Vol 3.02x | Day RVOL 1.76x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.51) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1803.40, trigger=1806.46 (PDL=1807.00), day_high=1821.10, chase=3.60/1.51 | close<=1806.46 (PDL-0.03%), day_high>=1806.46, chase<=1.51 | Extended chase: PDL-close 3.60 exceeds 0.50*ATR (1.51) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1807.01 (0.20%), target=1796.18, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=27, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: AUROPHARMA suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.02x (15d_median=11198) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=1.76x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1803.40, vwap=1803.03 (aligned_diff=-0.021%) -> 15/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.60% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 95.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [314/322] 14:15-INFY-#3 (INFY | IT | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:15_INFY_SHORT_#3  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1142.00 | SL - | Target - | 1-Bar Slot Vol 2.15x | Day RVOL 0.49x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.00 exceeds 0.50*ATR (0.96) | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1142.00, trigger=1143.66 (PDL=1144.00), day_high=1154.80, chase=2.00/0.96 | close<=1143.66 (PDL-0.03%), day_high>=1143.66, chase<=0.96 | Extended chase: PDL-close 2.00 exceeds 0.50*ATR (0.96) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1144.30 (0.20%), target=1137.40, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:15, cap=50000, open_pos=0/3, qty=43, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.15x (15d_median=151675) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.49x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.49x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1142.00, vwap=1145.81 (aligned_diff=+0.333%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.98% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [315/322] 14:15-TCS-#4 (TCS | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:15_TCS_SHORT_#4  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.2430.10 | SL - | Target - | 1-Bar Slot Vol 0.3x | Day RVOL 0.58x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.00 exceeds 0.50*ATR (1.96) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.30x (15d median=25334) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=2430.10, trigger=2441.37 (PDL=2442.10), day_high=2472.00, chase=12.00/1.96 | close<=2441.37 (PDL-0.03%), day_high>=2441.37, chase<=1.96 | Extended chase: PDL-close 12.00 exceeds 0.50*ATR (1.96) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=2434.96 (0.20%), target=2420.38, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=20, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TCS suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.30x (15d_median=25334) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.30x (15d median=25334) with Day RVOL 0.58x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.58x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.58x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=2430.10, vwap=2444.27 (aligned_diff=+0.580%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.98% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 45.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 45.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [316/322] 14:15-TECHM-#5 (TECHM | IT | SHORT) — **REJECTED** (5/10 Pass, 5 Fail)

- Full ID: 2026-11-12_14:15_TECHM_SHORT_#5  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1771.30 | SL - | Target - | 1-Bar Slot Vol 0.91x | Day RVOL 0.85x
- **Kya & Kyun Samjha (FAILED 5/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 2.20 exceeds 0.50*ATR (1.48) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 1.16x (15d median=18726) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1771.30, trigger=1772.97 (PDL=1773.50), day_high=1790.00, chase=2.20/1.48 | close<=1772.97 (PDL-0.03%), day_high>=1772.97, chase<=1.48 | Extended chase: PDL-close 2.20 exceeds 0.50*ATR (1.48) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=1774.84 (0.20%), target=1764.22, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=28, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TECHM suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=1.16x (15d_median=18726) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 1.16x (15d median=18726) with Day RVOL 0.85x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.85x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1771.30, vwap=1773.83 (aligned_diff=+0.143%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.98% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [317/322] 14:15-TMPV-#6 (TMPV | Auto | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:15_TMPV_SHORT_#6  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.295.50 | SL - | Target - | 1-Bar Slot Vol 0.75x | Day RVOL 0.84x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.32) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=295.50, trigger=296.31 (PDL=296.40), day_high=301.65, chase=0.90/0.32 | close<=296.31 (PDL-0.03%), day_high>=296.31, chase<=0.32 | Extended chase: PDL-close 0.90 exceeds 0.50*ATR (0.32) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=296.09 (0.20%), target=294.32, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=169, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TMPV suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.29x (15d_median=64745) -> 30/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.84x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=295.50, vwap=297.50 (aligned_diff=+0.672%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.27% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 82.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [318/322] 14:15-CIPLA-#7 (CIPLA | Pharma | SHORT) — **REJECTED** (8/10 Pass, 2 Fail)

- Full ID: 2026-11-12_14:15_CIPLA_SHORT_#7  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1402.40 | SL - | Target - | 1-Bar Slot Vol 1.71x | Day RVOL 0.81x
- **Kya & Kyun Samjha (FAILED 2/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 4.10 exceeds 0.50*ATR (1.13) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=61)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1402.40, trigger=1406.08 (PDL=1406.50), day_high=1417.40, chase=4.10/1.13 | close<=1406.08 (PDL-0.03%), day_high>=1406.08, chase<=1.13 | Extended chase: PDL-close 4.10 exceeds 0.50*ATR (1.13) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1405.80 (0.24%), target=1395.60, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=35, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: CIPLA suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=1.71x (15d_median=13404) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.81x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1402.40, vwap=1406.67 (aligned_diff=+0.304%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.60% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 92.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [319/322] 14:15-WIPRO-#8 (WIPRO | IT | SHORT) — **REJECTED** (4/10 Pass, 6 Fail)

- Full ID: 2026-11-12_14:15_WIPRO_SHORT_#8  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.195.39 | SL - | Target - | 1-Bar Slot Vol 0.23x | Day RVOL 0.22x
- **Kya & Kyun Samjha (FAILED 6/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.95 exceeds 0.50*ATR (0.10) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=60) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=122129) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=195.39, trigger=196.28 (PDL=196.34), day_high=197.37, chase=0.95/0.10 | close<=196.28 (PDL-0.03%), day_high>=196.28, chase<=0.10 | Extended chase: PDL-close 0.95 exceeds 0.50*ATR (0.10) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=195.78 (0.20%), target=194.61, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=255, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: WIPRO suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.27x (15d_median=122129) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.27x (15d median=122129) with Day RVOL 0.22x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.22x -> 0/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.22x < 0.65x (scored 0/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=195.39, vwap=196.01 (aligned_diff=+0.316%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.98% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 40.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 40.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [320/322] 14:15-NESTLEIND-#9 (NESTLEIND | FMCG | SHORT) — **REJECTED** (6/10 Pass, 4 Fail)

- Full ID: 2026-11-12_14:15_NESTLEIND_SHORT_#9  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.1263.60 | SL - | Target - | 1-Bar Slot Vol 0.53x | Day RVOL 0.73x
- **Kya & Kyun Samjha (FAILED 4/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 12.10 exceeds 0.50*ATR (0.74) | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=61) | #5 WC1_SLOT_VOLUME: LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=15220) with Day RVOL 0.73x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge | #9 CG_WEIGHTED_CONFIDENCE: LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=1263.60, trigger=1275.32 (PDL=1275.70), day_high=1280.40, chase=12.10/0.74 | close<=1275.32 (PDL-0.03%), day_high>=1275.32, chase<=0.74 | Extended chase: PDL-close 12.10 exceeds 0.50*ATR (0.74) |
| #3 | HG3_STOP_AND_RISK_WIDTH | PASS | stop=1266.13 (0.20%), target=1258.54, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | - |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=39, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: NESTLEIND suppressed for 2 more bar(s) (unlock_bar=61) |
| #5 | WC1_SLOT_VOLUME | FAIL | slot_vol=0.53x (15d_median=15220) -> 0/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | LOW_VOL_REJECT: 5m slot volume 0.53x (15d median=15220) with Day RVOL 0.73x below >=1.20x (with RVOL>=0.65x) or >=1.50x surge |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=0.73x -> 12/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=1263.60, vwap=1268.77 (aligned_diff=+0.407%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.91% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | FAIL | 52.0/100.0 | >=70.0/100.0 | LOW_CONFIDENCE_SCORE: 52.0/100 < required 70.0/100 |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [321/322] 14:15-BIOCON-#10 (BIOCON | Pharma | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:15_BIOCON_SHORT_#10  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.367.20 | SL - | Target - | 1-Bar Slot Vol 2.84x | Day RVOL 0.54x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 0.35 exceeds 0.50*ATR (0.27) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #6 WC2_DAY_RVOL: Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=367.20, trigger=367.44 (PDL=367.55), day_high=372.15, chase=0.35/0.27 | close<=367.44 (PDL-0.03%), day_high>=367.44, chase<=0.27 | Extended chase: PDL-close 0.35 exceeds 0.50*ATR (0.27) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=367.93 (0.20%), target=365.74, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | PASS | time=14:15, cap=50000, open_pos=0/3, qty=136, cooldown=False | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | - |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=3.31x (15d_median=19868) -> 35/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | FAIL | day_rvol=0.54x -> 5/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | Quiet cumulative Day RVOL 0.54x < 0.65x (scored 5/20 pts, non-blocking) |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=367.20, vwap=368.13 (aligned_diff=+0.253%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-0.60% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 80.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

### [322/322] 14:15-TATAPOWER-#11 (TATAPOWER | Energy | SHORT) — **REJECTED** (7/10 Pass, 3 Fail)

- Full ID: 2026-11-12_14:15_TATAPOWER_SHORT_#11  |  Micro S3 File: scans/2026-11-12/14-15_Scan_71Stocks_11Signals_0Passed.json
- Order Specs: Qty - | Entry Rs.356.45 | SL - | Target - | 1-Bar Slot Vol 2.38x | Day RVOL 3.73x
- **Kya & Kyun Samjha (FAILED 3/10): #2 HG2_BREAKOUT_TRIGGER: Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.34) | #3 HG3_STOP_AND_RISK_WIDTH: Stop width 0.20% outside allowed [0.20%, 1.50%] | #4 HG4_TIME_CAPITAL_COOLDOWN: COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=60)**

| # | Check | Result | Actual | Minimum Required | Why Failed |
| :---: | :--- | :---: | :--- | :--- | :--- |
| #1 | HG1_REGIME_ALIGNMENT | PASS | active=TREND_DOWN, raw=TREND_DOWN, ADX=18.76 | active in ('TREND_UP', 'TREND_DOWN'), raw!='CHOPPY', ADX>=18.0 | - |
| #2 | HG2_BREAKOUT_TRIGGER | FAIL | SHORT close=356.45, trigger=357.89 (PDL=358.00), day_high=367.40, chase=1.55/0.34 | close<=357.89 (PDL-0.03%), day_high>=357.89, chase<=0.34 | Extended chase: PDL-close 1.55 exceeds 0.50*ATR (0.34) |
| #3 | HG3_STOP_AND_RISK_WIDTH | FAIL | stop=357.16 (0.20%), target=355.03, R:R=2.00 | stop_loss>0, width in [0.20%, 1.50%], R:R>=1.00 | Stop width 0.20% outside allowed [0.20%, 1.50%] |
| #4 | HG4_TIME_CAPITAL_COOLDOWN | FAIL | time=14:15, cap=50000, open_pos=0/3, qty=140, cooldown=True | time in 09:15-14:30, cap>=10000, open_pos<3, qty>=1, cooldown=False | COOLDOWN_SUPPRESSED: TATAPOWER suppressed for 1 more bar(s) (unlock_bar=60) |
| #5 | WC1_SLOT_VOLUME | PASS | slot_vol=2.55x (15d_median=19986) -> 40/40 pts | >=1.20x (with Day RVOL>=0.65x) or >=1.50x 15d median | - |
| #6 | WC2_DAY_RVOL | PASS | day_rvol=3.73x -> 20/20 pts | >=0.65x preferred (>=1.00x full 20 pts; non-blocking) | - |
| #7 | WC3_VWAP_ALIGNMENT | PASS | close=356.45, vwap=361.17 (aligned_diff=+1.307%) -> 20/20 pts | SHORT aligned with VWAP +/-0.05% tolerance | - |
| #8 | WC4_SECTOR_STRENGTH | PASS | sector_rs=-1.37% -> 20/20 pts | SHORT sector_rs<=-0.25% WEAK (<=+0.10% NEUTRAL) | - |
| #9 | CG_WEIGHTED_CONFIDENCE | PASS | 100.0/100.0 | >=70.0/100.0 | - |
| #10 | Sizing & Risk Gate | PASS | Qty - \| REJECTED | Qty > 0 (risk ₹500, cap ₹83,333), time 09:30–14:30, limits OK | - |

## 6. Complete AWS S3 Micro Scan File Inventory (37 Compiled Micro Files)

| Bar | Micro S3 File Name | Checked | Speed | Regime | Arm | Eval (P/R) | Evaluated Signals |
| :---: | :--- | :---: | ---: | :--- | ---: | :---: | :--- |
| 09:30 | 09-30_Scan_71Stocks_2Signals_0Passed.json | 16:37:47 | 263 ms | TREND_UP | 2 | 2 (0P / 2R) | 09:30-BANDHANBNK-#1 (rejected), 09:30-PRESTIGE-#2 (rejected) |
| 09:35 | 09-35_Scan_71Stocks_4Signals_0Passed.json | 16:37:47 | 501 ms | TREND_UP | 4 | 4 (0P / 4R) | 09:35-AUBANK-#1 (rejected), 09:35-BANDHANBNK-#2 (rejected), 09:35-FEDERALBNK-#3 (rejected), 09:35-PRESTIGE-#4 (rejected) |
| 09:40 | 09-40_Scan_71Stocks_4Signals_0Passed.json | 16:37:48 | 346 ms | TREND_UP | 4 | 4 (0P / 4R) | 09:40-AUBANK-#1 (rejected), 09:40-BANDHANBNK-#2 (rejected), 09:40-PRESTIGE-#3 (rejected), 09:40-FEDERALBNK-#4 (rejected) |
| 09:45 | 09-45_Scan_71Stocks_8Signals_0Passed.json | 16:37:49 | 655 ms | TREND_UP | 8 | 8 (0P / 8R) | 09:45-AUBANK-#1 (rejected), 09:45-PHOENIXLTD-#2 (rejected), 09:45-TMPV-#3 (rejected), 09:45-BANDHANBNK-#4 (rejected), 09:45-KOTAKBANK-#5 (rejected), 09:45-FEDERALBNK-#6 (rejected), 09:45-BHARATFORG-#7 (rejected), 09:45-PRESTIGE-#8 (rejected) |
| 09:50 | 09-50_Scan_71Stocks_6Signals_0Passed.json | 16:37:50 | 544 ms | TREND_UP | 6 | 6 (0P / 6R) | 09:50-AUBANK-#1 (rejected), 09:50-PHOENIXLTD-#2 (rejected), 09:50-TMPV-#3 (rejected), 09:50-KOTAKBANK-#4 (rejected), 09:50-BANDHANBNK-#5 (rejected), 09:50-HINDALCO-#6 (rejected) |
| 09:55 | 09-55_Scan_71Stocks_7Signals_1Passed.json | 16:37:52 | 557 ms | TREND_UP | 7 | 7 (1P / 6R) | 09:55-AUBANK-#1 (rejected), 09:55-NATIONALUM-#2 (would trade), 09:55-JSWSTEEL-#3 (rejected), 09:55-PHOENIXLTD-#4 (rejected), 09:55-KOTAKBANK-#5 (rejected), 09:55-HINDALCO-#6 (rejected), 09:55-SAIL-#7 (rejected) |
| 10:00 | 10-00_Scan_71Stocks_5Signals_0Passed.json | 16:37:52 | 391 ms | TREND_UP | 5 | 5 (0P / 5R) | 10:00-OBEROIRLTY-#1 (rejected), 10:00-LODHA-#2 (rejected), 10:00-AUBANK-#3 (rejected), 10:00-PHOENIXLTD-#4 (rejected), 10:00-KOTAKBANK-#5 (rejected) |
| 10:05 | 10-05_Scan_71Stocks_5Signals_0Passed.json | 16:37:53 | 462 ms | TREND_UP | 5 | 5 (0P / 5R) | 10:05-OBEROIRLTY-#1 (rejected), 10:05-LODHA-#2 (rejected), 10:05-DLF-#3 (rejected), 10:05-KOTAKBANK-#4 (rejected), 10:05-FEDERALBNK-#5 (rejected) |
| 11:50 | 11-50_Scan_71Stocks_10Signals_0Passed.json | 16:37:55 | 845 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 11:50-TCS-#1 (rejected), 11:50-WIPRO-#2 (rejected), 11:50-AUROPHARMA-#3 (rejected), 11:50-CIPLA-#4 (rejected), 11:50-POWERGRID-#5 (rejected), 11:50-NESTLEIND-#6 (rejected), 11:50-BRITANNIA-#7 (rejected), 11:50-TATAPOWER-#8 (rejected), 11:50-BIOCON-#9 (rejected), 11:50-HCLTECH-#10 (rejected) |
| 11:55 | 11-55_Scan_71Stocks_10Signals_0Passed.json | 16:37:56 | 879 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 11:55-TCS-#1 (rejected), 11:55-AUROPHARMA-#2 (rejected), 11:55-WIPRO-#3 (rejected), 11:55-POWERGRID-#4 (rejected), 11:55-TATAPOWER-#5 (rejected), 11:55-NESTLEIND-#6 (rejected), 11:55-BRITANNIA-#7 (rejected), 11:55-CIPLA-#8 (rejected), 11:55-BIOCON-#9 (rejected), 11:55-HCLTECH-#10 (rejected) |
| 12:00 | 12-00_Scan_71Stocks_11Signals_0Passed.json | 16:37:58 | 1051 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 12:00-INFY-#1 (rejected), 12:00-TECHM-#2 (rejected), 12:00-TCS-#3 (rejected), 12:00-AUROPHARMA-#4 (rejected), 12:00-WIPRO-#5 (rejected), 12:00-POWERGRID-#6 (rejected), 12:00-TATAPOWER-#7 (rejected), 12:00-NESTLEIND-#8 (rejected), 12:00-CIPLA-#9 (rejected), 12:00-BRITANNIA-#10 (rejected), 12:00-BIOCON-#11 (rejected) |
| 12:05 | 12-05_Scan_71Stocks_11Signals_0Passed.json | 16:38:00 | 1122 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 12:05-INFY-#1 (rejected), 12:05-TCS-#2 (rejected), 12:05-TECHM-#3 (rejected), 12:05-AUROPHARMA-#4 (rejected), 12:05-WIPRO-#5 (rejected), 12:05-CIPLA-#6 (rejected), 12:05-TATAPOWER-#7 (rejected), 12:05-POWERGRID-#8 (rejected), 12:05-NESTLEIND-#9 (rejected), 12:05-BRITANNIA-#10 (rejected), 12:05-BIOCON-#11 (rejected) |
| 12:10 | 12-10_Scan_71Stocks_9Signals_0Passed.json | 16:38:01 | 1019 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 12:10-TCS-#1 (rejected), 12:10-INFY-#2 (rejected), 12:10-AUROPHARMA-#3 (rejected), 12:10-CIPLA-#4 (rejected), 12:10-WIPRO-#5 (rejected), 12:10-POWERGRID-#6 (rejected), 12:10-NESTLEIND-#7 (rejected), 12:10-BRITANNIA-#8 (rejected), 12:10-HCLTECH-#9 (rejected) |
| 12:15 | 12-15_Scan_71Stocks_11Signals_0Passed.json | 16:38:03 | 1251 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 12:15-MARICO-#1 (rejected), 12:15-INFY-#2 (rejected), 12:15-TCS-#3 (rejected), 12:15-CIPLA-#4 (rejected), 12:15-AUROPHARMA-#5 (rejected), 12:15-WIPRO-#6 (rejected), 12:15-TATAPOWER-#7 (rejected), 12:15-POWERGRID-#8 (rejected), 12:15-NESTLEIND-#9 (rejected), 12:15-BRITANNIA-#10 (rejected), 12:15-HCLTECH-#11 (rejected) |
| 12:20 | 12-20_Scan_71Stocks_11Signals_0Passed.json | 16:38:05 | 952 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 12:20-TCS-#1 (rejected), 12:20-TATACONSUM-#2 (rejected), 12:20-TECHM-#3 (rejected), 12:20-AUROPHARMA-#4 (rejected), 12:20-CIPLA-#5 (rejected), 12:20-WIPRO-#6 (rejected), 12:20-TATAPOWER-#7 (rejected), 12:20-NESTLEIND-#8 (rejected), 12:20-POWERGRID-#9 (rejected), 12:20-BRITANNIA-#10 (rejected), 12:20-HCLTECH-#11 (rejected) |
| 12:25 | 12-25_Scan_71Stocks_10Signals_0Passed.json | 16:38:06 | 862 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 12:25-TCS-#1 (rejected), 12:25-TATACONSUM-#2 (rejected), 12:25-AUROPHARMA-#3 (rejected), 12:25-WIPRO-#4 (rejected), 12:25-CIPLA-#5 (rejected), 12:25-TATAPOWER-#6 (rejected), 12:25-NESTLEIND-#7 (rejected), 12:25-POWERGRID-#8 (rejected), 12:25-BRITANNIA-#9 (rejected), 12:25-HCLTECH-#10 (rejected) |
| 12:30 | 12-30_Scan_71Stocks_11Signals_0Passed.json | 16:38:08 | 853 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 12:30-MARICO-#1 (rejected), 12:30-TCS-#2 (rejected), 12:30-TATACONSUM-#3 (rejected), 12:30-AUROPHARMA-#4 (rejected), 12:30-WIPRO-#5 (rejected), 12:30-CIPLA-#6 (rejected), 12:30-TATAPOWER-#7 (rejected), 12:30-POWERGRID-#8 (rejected), 12:30-NESTLEIND-#9 (rejected), 12:30-BRITANNIA-#10 (rejected), 12:30-HCLTECH-#11 (rejected) |
| 12:35 | 12-35_Scan_71Stocks_11Signals_0Passed.json | 16:38:09 | 937 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 12:35-MARICO-#1 (rejected), 12:35-TCS-#2 (rejected), 12:35-TMPV-#3 (rejected), 12:35-TATACONSUM-#4 (rejected), 12:35-WIPRO-#5 (rejected), 12:35-AUROPHARMA-#6 (rejected), 12:35-CIPLA-#7 (rejected), 12:35-TATAPOWER-#8 (rejected), 12:35-POWERGRID-#9 (rejected), 12:35-BRITANNIA-#10 (rejected), 12:35-NESTLEIND-#11 (rejected) |
| 12:40 | 12-40_Scan_71Stocks_10Signals_0Passed.json | 16:38:11 | 1183 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 12:40-MARICO-#1 (rejected), 12:40-TCS-#2 (rejected), 12:40-AUROPHARMA-#3 (rejected), 12:40-TATACONSUM-#4 (rejected), 12:40-WIPRO-#5 (rejected), 12:40-CIPLA-#6 (rejected), 12:40-TATAPOWER-#7 (rejected), 12:40-BRITANNIA-#8 (rejected), 12:40-POWERGRID-#9 (rejected), 12:40-TMPV-#10 (rejected) |
| 12:45 | 12-45_Scan_71Stocks_9Signals_0Passed.json | 16:38:12 | 827 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 12:45-MARICO-#1 (rejected), 12:45-TCS-#2 (rejected), 12:45-AUROPHARMA-#3 (rejected), 12:45-WIPRO-#4 (rejected), 12:45-TATACONSUM-#5 (rejected), 12:45-CIPLA-#6 (rejected), 12:45-TMPV-#7 (rejected), 12:45-TATAPOWER-#8 (rejected), 12:45-POWERGRID-#9 (rejected) |
| 13:00 | 13-00_Scan_71Stocks_10Signals_0Passed.json | 16:38:14 | 944 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 13:00-MARICO-#1 (rejected), 13:00-TCS-#2 (rejected), 13:00-AUROPHARMA-#3 (rejected), 13:00-TATACONSUM-#4 (rejected), 13:00-WIPRO-#5 (rejected), 13:00-SUNPHARMA-#6 (rejected), 13:00-TATAPOWER-#7 (rejected), 13:00-POWERGRID-#8 (rejected), 13:00-TMPV-#9 (rejected), 13:00-NESTLEIND-#10 (rejected) |
| 13:05 | 13-05_Scan_71Stocks_11Signals_0Passed.json | 16:38:15 | 950 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 13:05-MARICO-#1 (rejected), 13:05-TCS-#2 (rejected), 13:05-AUROPHARMA-#3 (rejected), 13:05-TATACONSUM-#4 (rejected), 13:05-WIPRO-#5 (rejected), 13:05-TMPV-#6 (rejected), 13:05-SUNPHARMA-#7 (rejected), 13:05-TATAPOWER-#8 (rejected), 13:05-POWERGRID-#9 (rejected), 13:05-NESTLEIND-#10 (rejected), 13:05-BRITANNIA-#11 (rejected) |
| 13:10 | 13-10_Scan_71Stocks_10Signals_0Passed.json | 16:38:17 | 877 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 13:10-MARICO-#1 (rejected), 13:10-AUROPHARMA-#2 (rejected), 13:10-TCS-#3 (rejected), 13:10-TMPV-#4 (rejected), 13:10-TATACONSUM-#5 (rejected), 13:10-WIPRO-#6 (rejected), 13:10-TATAPOWER-#7 (rejected), 13:10-SUNPHARMA-#8 (rejected), 13:10-NESTLEIND-#9 (rejected), 13:10-POWERGRID-#10 (rejected) |
| 13:15 | 13-15_Scan_71Stocks_10Signals_0Passed.json | 16:38:18 | 952 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 13:15-MARICO-#1 (rejected), 13:15-TCS-#2 (rejected), 13:15-CIPLA-#3 (rejected), 13:15-TMPV-#4 (rejected), 13:15-TATACONSUM-#5 (rejected), 13:15-SUNPHARMA-#6 (rejected), 13:15-WIPRO-#7 (rejected), 13:15-BRITANNIA-#8 (rejected), 13:15-NESTLEIND-#9 (rejected), 13:15-TATAPOWER-#10 (rejected) |
| 13:20 | 13-20_Scan_71Stocks_12Signals_0Passed.json | 16:38:20 | 1100 ms | TREND_DOWN | 12 | 12 (0P / 12R) | 13:20-MARICO-#1 (rejected), 13:20-INFY-#2 (rejected), 13:20-TCS-#3 (rejected), 13:20-AUROPHARMA-#4 (rejected), 13:20-TECHM-#5 (rejected), 13:20-TATACONSUM-#6 (rejected), 13:20-TMPV-#7 (rejected), 13:20-SUNPHARMA-#8 (rejected), 13:20-WIPRO-#9 (rejected), 13:20-CIPLA-#10 (rejected), 13:20-NESTLEIND-#11 (rejected), 13:20-TATAPOWER-#12 (rejected) |
| 13:25 | 13-25_Scan_71Stocks_10Signals_0Passed.json | 16:38:21 | 819 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 13:25-MARICO-#1 (rejected), 13:25-AUROPHARMA-#2 (rejected), 13:25-TECHM-#3 (rejected), 13:25-TCS-#4 (rejected), 13:25-TATACONSUM-#5 (rejected), 13:25-TMPV-#6 (rejected), 13:25-SUNPHARMA-#7 (rejected), 13:25-CIPLA-#8 (rejected), 13:25-WIPRO-#9 (rejected), 13:25-NESTLEIND-#10 (rejected) |
| 13:30 | 13-30_Scan_71Stocks_8Signals_0Passed.json | 16:38:22 | 710 ms | TREND_DOWN | 8 | 8 (0P / 8R) | 13:30-MARICO-#1 (rejected), 13:30-AUROPHARMA-#2 (rejected), 13:30-TCS-#3 (rejected), 13:30-TMPV-#4 (rejected), 13:30-TATACONSUM-#5 (rejected), 13:30-SUNPHARMA-#6 (rejected), 13:30-WIPRO-#7 (rejected), 13:30-CIPLA-#8 (rejected) |
| 13:35 | 13-35_Scan_71Stocks_8Signals_0Passed.json | 16:38:24 | 746 ms | TREND_DOWN | 8 | 8 (0P / 8R) | 13:35-MARICO-#1 (rejected), 13:35-AUROPHARMA-#2 (rejected), 13:35-TCS-#3 (rejected), 13:35-SUNPHARMA-#4 (rejected), 13:35-TATACONSUM-#5 (rejected), 13:35-TMPV-#6 (rejected), 13:35-WIPRO-#7 (rejected), 13:35-BIOCON-#8 (rejected) |
| 13:40 | 13-40_Scan_71Stocks_10Signals_0Passed.json | 16:38:25 | 837 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 13:40-MARICO-#1 (rejected), 13:40-AUROPHARMA-#2 (rejected), 13:40-TECHM-#3 (rejected), 13:40-TCS-#4 (rejected), 13:40-SUNPHARMA-#5 (rejected), 13:40-TATACONSUM-#6 (rejected), 13:40-WIPRO-#7 (rejected), 13:40-TMPV-#8 (rejected), 13:40-BIOCON-#9 (rejected), 13:40-TATAPOWER-#10 (rejected) |
| 13:45 | 13-45_Scan_71Stocks_10Signals_0Passed.json | 16:38:27 | 928 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 13:45-MARICO-#1 (rejected), 13:45-AUROPHARMA-#2 (rejected), 13:45-TCS-#3 (rejected), 13:45-TECHM-#4 (rejected), 13:45-TATACONSUM-#5 (rejected), 13:45-SUNPHARMA-#6 (rejected), 13:45-TMPV-#7 (rejected), 13:45-WIPRO-#8 (rejected), 13:45-CIPLA-#9 (rejected), 13:45-NESTLEIND-#10 (rejected) |
| 13:50 | 13-50_Scan_71Stocks_9Signals_0Passed.json | 16:38:28 | 794 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 13:50-MARICO-#1 (rejected), 13:50-TCS-#2 (rejected), 13:50-TATACONSUM-#3 (rejected), 13:50-AUROPHARMA-#4 (rejected), 13:50-TECHM-#5 (rejected), 13:50-WIPRO-#6 (rejected), 13:50-CIPLA-#7 (rejected), 13:50-TMPV-#8 (rejected), 13:50-NESTLEIND-#9 (rejected) |
| 13:55 | 13-55_Scan_71Stocks_9Signals_0Passed.json | 16:38:30 | 752 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 13:55-MARICO-#1 (rejected), 13:55-AUROPHARMA-#2 (rejected), 13:55-TCS-#3 (rejected), 13:55-TECHM-#4 (rejected), 13:55-TMPV-#5 (rejected), 13:55-CIPLA-#6 (rejected), 13:55-WIPRO-#7 (rejected), 13:55-NESTLEIND-#8 (rejected), 13:55-UBL-#9 (rejected) |
| 14:00 | 14-00_Scan_71Stocks_9Signals_0Passed.json | 16:38:31 | 772 ms | TREND_DOWN | 9 | 9 (0P / 9R) | 14:00-MARICO-#1 (rejected), 14:00-AUROPHARMA-#2 (rejected), 14:00-TCS-#3 (rejected), 14:00-CIPLA-#4 (rejected), 14:00-TECHM-#5 (rejected), 14:00-TMPV-#6 (rejected), 14:00-WIPRO-#7 (rejected), 14:00-NESTLEIND-#8 (rejected), 14:00-TATAPOWER-#9 (rejected) |
| 14:05 | 14-05_Scan_71Stocks_10Signals_0Passed.json | 16:38:33 | 898 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 14:05-MARICO-#1 (rejected), 14:05-TATACONSUM-#2 (rejected), 14:05-AUROPHARMA-#3 (rejected), 14:05-TCS-#4 (rejected), 14:05-CIPLA-#5 (rejected), 14:05-TECHM-#6 (rejected), 14:05-TMPV-#7 (rejected), 14:05-WIPRO-#8 (rejected), 14:05-NESTLEIND-#9 (rejected), 14:05-TATAPOWER-#10 (rejected) |
| 14:10 | 14-10_Scan_71Stocks_10Signals_0Passed.json | 16:38:34 | 893 ms | TREND_DOWN | 10 | 10 (0P / 10R) | 14:10-MARICO-#1 (rejected), 14:10-AUROPHARMA-#2 (rejected), 14:10-TATACONSUM-#3 (rejected), 14:10-TCS-#4 (rejected), 14:10-CIPLA-#5 (rejected), 14:10-TECHM-#6 (rejected), 14:10-TMPV-#7 (rejected), 14:10-WIPRO-#8 (rejected), 14:10-NESTLEIND-#9 (rejected), 14:10-TATAPOWER-#10 (rejected) |
| 14:15 | 14-15_Scan_71Stocks_11Signals_0Passed.json | 16:38:36 | 952 ms | TREND_DOWN | 11 | 11 (0P / 11R) | 14:15-MARICO-#1 (rejected), 14:15-AUROPHARMA-#2 (rejected), 14:15-INFY-#3 (rejected), 14:15-TCS-#4 (rejected), 14:15-TECHM-#5 (rejected), 14:15-TMPV-#6 (rejected), 14:15-CIPLA-#7 (rejected), 14:15-WIPRO-#8 (rejected), 14:15-NESTLEIND-#9 (rejected), 14:15-BIOCON-#10 (rejected), 14:15-TATAPOWER-#11 (rejected) |
| 15:30 | 15-30_Scan_71Stocks_0Signals_0Passed.json | 16:38:37 | 32 ms | CHOPPY | 0 | 0 (0P / 0R) | - |

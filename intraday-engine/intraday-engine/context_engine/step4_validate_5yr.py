"""Step 4: Pure vectorized pandas + SciPy 5-year historical validation suite (5 gates)."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, ttest_1samp

from context_engine.settings import IST, SECTOR_INDEX_MAP, load_settings
from context_engine.step1a_nse_archives import backfill_nse_5yr
from context_engine.step2a_quant_matrix import compute_factor_panels
from context_engine.universe_builder import build_or_load_universe_map

MIN_TRADING_DAYS_UNLOCK = 1000


def _daily_ic_and_spread(
    panel_df: pd.DataFrame,
    entity_col: str,
    close_wide: pd.DataFrame,
    top_k: int,
    horizon: int = 5,
) -> dict:
    """Compute daily cross-sectional Spearman IC and Top-K vs Bottom-K forward spread."""
    fwd = (close_wide.shift(-horizon) / close_wide - 1.0).stack(future_stack=True).rename("fwd_ret")
    fwd_df = fwd.reset_index()
    fwd_df.columns = ["date", entity_col, "fwd_ret"]
    merged = panel_df[["date", entity_col, "numeric_composite"]].merge(
        fwd_df,
        on=["date", entity_col],
        how="inner",
    ).dropna(subset=["numeric_composite", "fwd_ret"])

    ics, spreads = [], []
    for _, grp in merged.groupby("date"):
        if len(grp) < max(4, top_k * 2):
            continue
        rho, _ = spearmanr(grp["numeric_composite"], grp["fwd_ret"])
        if pd.notna(rho):
            ics.append(float(rho))
        ordered = grp.sort_values("numeric_composite", ascending=False)
        spreads.append(float(ordered.head(top_k)["fwd_ret"].mean() - ordered.tail(top_k)["fwd_ret"].mean()))

    if not ics:
        return {"mean_ic": None, "t_stat": None, "mean_spread_pct": None, "days": 0}
    t_res = ttest_1samp(ics, 0.0, nan_policy="omit") if len(ics) >= 2 else None
    t_val = float(t_res.statistic) if (t_res is not None and pd.notna(t_res.statistic)) else 0.0
    return {
        "mean_ic": round(float(np.mean(ics)), 4),
        "t_stat": round(t_val, 3),
        "mean_spread_pct": round(float(np.mean(spreads) * 100.0), 3),
        "days": len(ics),
    }


def _eval_market_gates(mkt_df: pd.DataFrame) -> tuple[dict, dict, dict]:
    """Evaluate Gates 1 (Trend), 2 (Choppy), and 3 (Volatility) with strictly shifted T+1/T+5 targets."""
    m = mkt_df.sort_values("date").reset_index(drop=True).copy()
    m["ret_t1"] = m["nifty_close"].shift(-1) / m["nifty_close"] - 1.0
    m["ret_t5"] = m["nifty_close"].shift(-5) / m["nifty_close"] - 1.0
    m["next_open"] = m["nifty_open"].shift(-1)
    m["next_high"] = m["nifty_high"].shift(-1)
    m["next_low"] = m["nifty_low"].shift(-1)
    m["next_close"] = m["nifty_close"].shift(-1)
    m["next_range"] = (m["next_high"] - m["next_low"]) / m["next_open"].replace(0.0, np.nan)

    # Gate 1: Trend Separation
    up = m[m["trend_state"] == "UPTREND"]
    dn = m[m["trend_state"] == "DOWNTREND"]
    up1, dn1 = up["ret_t1"].mean(), dn["ret_t1"].mean()
    up5, dn5 = up["ret_t5"].mean(), dn["ret_t5"].mean()
    g1_ok = bool(pd.notna(up1) and pd.notna(dn1) and pd.notna(up5) and pd.notna(dn5) and up1 > dn1 and up5 > dn5)
    g1 = {
        "gate": 1, "name": "Trend Separation", "passed": g1_ok,
        "uptrend_t1_pct": None if pd.isna(up1) else round(float(up1 * 100), 3),
        "downtrend_t1_pct": None if pd.isna(dn1) else round(float(dn1 * 100), 3),
        "uptrend_t5_pct": None if pd.isna(up5) else round(float(up5 * 100), 3),
        "downtrend_t5_pct": None if pd.isna(dn5) else round(float(dn5 * 100), 3),
        "requirement": "Mean T+1 and T+5 UPTREND > DOWNTREND",
    }

    # Gate 2: Choppy Breakout Failure Rate
    brk = m[m["next_high"] > m["nifty_high"]].copy()
    brk["failed"] = brk["next_close"] < brk["next_open"]
    ch_fail = brk[brk["trend_state"] == "CHOPPY"]["failed"].mean()
    tr_fail = brk[brk["trend_state"].isin(["UPTREND", "DOWNTREND"])]["failed"].mean()
    g2_ok = bool(pd.notna(ch_fail) and pd.notna(tr_fail) and ch_fail > tr_fail)
    g2 = {
        "gate": 2, "name": "Choppy Filter", "passed": g2_ok,
        "choppy_fail_rate": None if pd.isna(ch_fail) else round(float(ch_fail), 4),
        "trending_fail_rate": None if pd.isna(tr_fail) else round(float(tr_fail), 4),
        "requirement": "Breakout failure rate CHOPPY > TRENDING",
    }

    # Gate 3: Volatility Calibration
    hi_r = m[m["volatility_regime"] == "HIGH_VOL"]["next_range"].mean()
    lo_r = m[m["volatility_regime"] == "LOW_VOL"]["next_range"].mean()
    ratio = (float(hi_r) / float(lo_r)) if (pd.notna(hi_r) and pd.notna(lo_r) and lo_r > 0) else None
    g3 = {
        "gate": 3, "name": "Volatility Calibration", "passed": bool(ratio is not None and ratio >= 1.5),
        "high_vol_range_pct": None if pd.isna(hi_r) else round(float(hi_r * 100), 3),
        "low_vol_range_pct": None if pd.isna(lo_r) else round(float(lo_r * 100), 3),
        "range_ratio": None if ratio is None else round(ratio, 3),
        "requirement": "HIGH_VOL realized range >= 1.5x LOW_VOL",
    }
    return g1, g2, g3


def evaluate_5_gates(
    panels: dict[str, pd.DataFrame],
    stocks_df: pd.DataFrame,
    indices_df: pd.DataFrame,
) -> dict:
    """Run all 5 historical quantitative validation gates across cached factor panels."""
    mkt = panels["market"]
    g1, g2, g3 = _eval_market_gates(mkt)

    # Gate 4: Sector Spread
    rev_map = {v: k for k, v in SECTOR_INDEX_MAP.items()}
    idx_w = indices_df.drop_duplicates(["date", "index_name"]).pivot(index="date", columns="index_name", values="close").sort_index()
    sec_w = idx_w[[c for c in rev_map if c in idx_w.columns]].rename(columns=rev_map)
    s_stat = _daily_ic_and_spread(panels["sector"], "sector", sec_w, top_k=2, horizon=5)
    g4_ok = bool(
        s_stat["mean_ic"] is not None and s_stat["mean_ic"] > 0.03
        and s_stat["mean_spread_pct"] is not None and s_stat["mean_spread_pct"] > 0
    )
    g4 = {
        "gate": 4, "name": "Sector Spread", "passed": g4_ok,
        **s_stat, "requirement": "Sector Spearman IC > 0.03 & Top-2 > Bottom-2",
    }

    # Gate 5: Stock Spread
    stk_w = stocks_df.drop_duplicates(["date", "symbol"]).pivot(index="date", columns="symbol", values="close").sort_index()
    k_stat = _daily_ic_and_spread(panels["stock"], "symbol", stk_w, top_k=5, horizon=5)
    g5_ok = bool(
        k_stat["mean_ic"] is not None and k_stat["mean_ic"] > 0.03
        and k_stat["t_stat"] is not None and k_stat["t_stat"] > 2.0
        and k_stat["mean_spread_pct"] is not None and k_stat["mean_spread_pct"] > 0
    )
    g5 = {
        "gate": 5, "name": "Stock Spread", "passed": g5_ok,
        **k_stat, "requirement": "Stock Spearman IC > 0.03, t > 2.0 & Top-5 > Bottom-5",
    }

    days_eval = int(len(mkt))
    sample_ok = days_eval >= MIN_TRADING_DAYS_UNLOCK
    gates = [g1, g2, g3, g4, g5]
    all_ok = sample_ok and all(g["passed"] for g in gates)
    return {
        "generated_at_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST"),
        "trading_days_evaluated": days_eval,
        "min_days_required": MIN_TRADING_DAYS_UNLOCK,
        "sample_sufficient": sample_ok,
        "gates_passed_count": sum(1 for g in gates if g["passed"]),
        "all_gates_passed": all_ok,
        "phase2_unlocked": all_ok,
        "gates": gates,
    }


def _render_report_md(report: dict) -> str:
    lines = [
        "# 5-Year Quantitative Validation Report",
        "",
        f"- **Generated:** {report['generated_at_ist']}",
        f"- **Trading Days Evaluated:** {report['trading_days_evaluated']} (Minimum required: {report['min_days_required']})",
        f"- **Phase 2 Live Gating Unlocked:** `{report['phase2_unlocked']}` ({report['gates_passed_count']}/5 gates passed)",
        "",
        "| Gate | Name | Status | Requirement | Key Metrics |",
        "|---:|---|---|---|---|",
    ]
    for g in report["gates"]:
        status = "PASS" if g["passed"] else "FAIL"
        metrics = ", ".join(f"{k}={v}" for k, v in g.items() if k not in {"gate", "name", "passed", "requirement"})
        lines.append(f"| {g['gate']} | {g['name']} | `{status}` | {g['requirement']} | {metrics} |")
    if not report["sample_sufficient"]:
        lines.extend(["", "> **Action Required:** Run `python -m context_engine.step4_validate_5yr --backfill-years 5` to cache >= 1,000 trading days."])
    return "\n".join(lines) + "\n"


def run_validation(backfill_years: int = 0, quant_root: Path | None = None) -> dict:
    """Load cached NSE EOD panels (optionally backfilling N years first) and save 5-gate report."""
    settings = load_settings(quant_root=quant_root)
    if backfill_years > 0:
        backfill_nse_5yr(years=backfill_years, quant_root=settings.quant_root)

    raw = settings.raw_dir
    stocks_df = pd.read_parquet(raw / "stocks_eod.parquet")
    indices_df = pd.read_parquet(raw / "indices_eod.parquet")
    breadth_df = pd.read_parquet(raw / "breadth_eod.parquet") if (raw / "breadth_eod.parquet").exists() else pd.DataFrame()
    fao_df = pd.read_parquet(raw / "fii_dii_eod.parquet") if (raw / "fii_dii_eod.parquet").exists() else pd.DataFrame()
    universe_df = build_or_load_universe_map()

    panels = compute_factor_panels(stocks_df, indices_df, breadth_df, fao_df, universe_df)
    report = evaluate_5_gates(panels, stocks_df, indices_df)

    (settings.results_dir / "validation_5yr_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (settings.results_dir / "validation_5yr_report.md").write_text(_render_report_md(report), encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="5-Year NSE Quant Context Validation Suite")
    parser.add_argument("--backfill-years", type=int, default=0, help="Download N years of NSE EOD history before validating")
    parser.add_argument("--quick", action="store_true", help="Validate currently cached EOD Parquet panels only")
    args = parser.parse_args()
    years = 0 if args.quick else args.backfill_years
    rep = run_validation(backfill_years=years)
    print(f"Validation complete: days={rep['trading_days_evaluated']}, passed={rep['gates_passed_count']}/5, unlocked={rep['phase2_unlocked']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""[16] Pure Math Engine: 10-Sector & 100-Stock NSE EOD Quant Factors (from [05] + [14])."""
from __future__ import annotations

import io
import time
from typing import Any

import numpy as np
import pandas as pd

from shared import PipelineContext, add_scored_entry

TAG = "16"
NAME = "Math Engine: 10-Sector & 100-Stock EOD Quant Factors"
LAYER = "math"


def compute_nse_eod_factors(ctx: PipelineContext, eod_raw: dict[str, Any]) -> tuple[float, str, dict[str, Any]]:
    valid_days_sorted = eod_raw["valid_days_sorted"]
    eod_date = eod_raw["eod_as_of_date"]
    ind_all: pd.DataFrame = eod_raw["ind_all"]
    bhav_all: pd.DataFrame = eod_raw["bhav_all"]
    fao_txt_latest = eod_raw.get("fao_txt_latest")

    latest_eq = bhav_all[bhav_all["date"] == eod_date]
    adv = int((latest_eq["close"] > latest_eq["prev_close"]).sum())
    dec = int((latest_eq["close"] < latest_eq["prev_close"]).sum())
    avg_deliv = float(latest_eq["deliv_pct"].dropna().mean()) if latest_eq["deliv_pct"].notna().any() else np.nan

    fii_idx_net = np.nan
    if fao_txt_latest:
        lines = str(fao_txt_latest).splitlines()
        hdr = next((i for i, ln in enumerate(lines) if ln.strip().startswith("Client Type")), None)
        if hdr is not None:
            fdf = pd.read_csv(io.StringIO("\n".join(lines[hdr:])), dtype=str)
            fdf.columns = [c.strip() for c in fdf.columns]
            fdf["Client Type"] = fdf["Client Type"].astype(str).str.strip().str.upper()
            fii_r = fdf[fdf["Client Type"] == "FII"]
            if not fii_r.empty:
                lng = pd.to_numeric(fii_r["Future Index Long"].iloc[0], errors="coerce")
                sht = pd.to_numeric(fii_r["Future Index Short"].iloc[0], errors="coerce")
                if pd.notna(lng) and pd.notna(sht):
                    fii_idx_net = float(lng - sht)

    idx_piv = ind_all.pivot_table(index="date", columns="Index Name", values="close", aggfunc="last").sort_index()
    chg_piv = ind_all.pivot_table(index="date", columns="Index Name", values="chg_pct", aggfunc="last").sort_index()
    n50_ser = idx_piv["Nifty 50"] if "Nifty 50" in idx_piv.columns else pd.Series(dtype=float)
    n50_1d = float(chg_piv["Nifty 50"].iloc[-1]) if ("Nifty 50" in chg_piv.columns and not chg_piv.empty) else 0.0
    n50_5d = float((n50_ser.iloc[-1] / n50_ser.iloc[0] - 1.0) * 100.0) if len(n50_ser.dropna()) >= 2 else n50_1d

    sec_rows = []
    for sec_short, idx_name in ctx.sector_index_map.items():
        if idx_name not in idx_piv.columns:
            continue
        s_ser = idx_piv[idx_name].dropna()
        if s_ser.empty:
            continue
        s_close = float(s_ser.iloc[-1])
        s_1d = float(chg_piv[idx_name].iloc[-1]) if idx_name in chg_piv.columns and pd.notna(chg_piv[idx_name].iloc[-1]) else 0.0
        s_5d = float((s_ser.iloc[-1] / s_ser.iloc[0] - 1.0) * 100.0) if len(s_ser) >= 2 else s_1d
        ema3 = float(s_ser.ewm(span=3, adjust=False).mean().iloc[-1])
        ema_gap = (s_close / ema3 - 1.0) * 100.0 if ema3 > 0 else 0.0
        sec_trend = float(np.tanh(0.60 * (s_5d / 2.5) + 0.40 * (ema_gap / 1.2)))
        ex_blend = 0.45 * (s_1d - n50_1d) + 0.55 * (s_5d - n50_5d)
        sec_rs = float(np.tanh(ex_blend / 1.8))
        sec_rows.append({
            "sector": sec_short,
            "index_name": idx_name,
            "close": round(s_close, 2),
            "ret_1d_pct": round(s_1d, 2),
            "ret_5d_pct": round(s_5d, 2),
            "sector_trend": round(sec_trend, 4),
            "sector_rs": round(sec_rs, 4),
        })
    ctx.eod_sector_base = pd.DataFrame(sec_rows)
    sec_1d_lookup = dict(zip(ctx.eod_sector_base["sector"], ctx.eod_sector_base["ret_1d_pct"])) if not ctx.eod_sector_base.empty else {}
    sec_5d_lookup = dict(zip(ctx.eod_sector_base["sector"], ctx.eod_sector_base["ret_5d_pct"])) if not ctx.eod_sector_base.empty else {}

    sub_100 = bhav_all[bhav_all["SYMBOL"].isin(ctx.nifty100_symbols)].copy()
    c_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="close", aggfunc="last").sort_index()
    pc_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="prev_close", aggfunc="last").sort_index()
    v_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="volume", aggfunc="last").sort_index()
    d_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="deliv_pct", aggfunc="last").sort_index()

    stk_rows = []
    for sym in ctx.nifty100_symbols:
        sec = ctx.symbol_to_sector.get(sym, "Infra")
        live_q = ctx.live_quotes.get(sym)
        s_c = c_piv[sym].dropna() if sym in c_piv.columns else pd.Series(dtype=float)
        s_pc = pc_piv[sym].dropna() if sym in pc_piv.columns else pd.Series(dtype=float)
        s_v = v_piv[sym].dropna() if sym in v_piv.columns else pd.Series(dtype=float)
        s_d = d_piv[sym].dropna() if sym in d_piv.columns else pd.Series(dtype=float)

        px_now = float(live_q["ltp"]) if live_q and live_q.get("ltp") else (float(s_c.iloc[-1]) if not s_c.empty else np.nan)
        if live_q and pd.notna(live_q.get("chg_pct")):
            ret_1d = float(live_q["chg_pct"])
        elif not s_c.empty and not s_pc.empty and float(s_pc.iloc[-1]) > 0:
            ret_1d = (float(s_c.iloc[-1]) - float(s_pc.iloc[-1])) / float(s_pc.iloc[-1]) * 100.0
        else:
            ret_1d = np.nan

        if len(s_c) >= 2 and pd.notna(px_now) and float(s_c.iloc[0]) > 0:
            ret_5d = (px_now - float(s_c.iloc[0])) / float(s_c.iloc[0]) * 100.0
            ema3_s = float(s_c.ewm(span=3, adjust=False).mean().iloc[-1])
            ema_gap_s = (px_now / ema3_s - 1.0) * 100.0 if ema3_s > 0 else 0.0
            st_trend = float(np.tanh(0.55 * (ret_5d / 3.5) + 0.45 * (ema_gap_s / 1.8)))
        elif pd.notna(ret_1d):
            ret_5d = ret_1d
            st_trend = float(np.tanh(ret_1d / 2.5))
        else:
            ret_5d, st_trend = np.nan, np.nan

        sec_1d = sec_1d_lookup.get(sec, n50_1d)
        sec_5d = sec_5d_lookup.get(sec, n50_5d)
        if pd.notna(ret_1d) and pd.notna(ret_5d):
            ex_st = 0.45 * (ret_1d - sec_1d) + 0.55 * (ret_5d - sec_5d)
            st_rs = float(np.tanh(ex_st / 2.5))
        else:
            st_rs = np.nan

        if len(s_v) >= 2 and float(s_v.mean()) > 0 and pd.notna(ret_1d):
            rvol_ratio = float(s_v.iloc[-1]) / float(s_v.mean())
            log_rv = float(np.log(max(rvol_ratio, 0.1)))
            dlv_now = float(s_d.iloc[-1]) if not s_d.empty else 50.0
            sign_d = 1.0 if ret_1d >= 0 else -1.0
            rvol_dlv = float(np.tanh(sign_d * (0.55 * (log_rv / 0.35) + 0.45 * ((dlv_now - 50.0) / 18.0))))
        else:
            rvol_dlv = np.nan

        stk_rows.append({
            "symbol": sym,
            "sector": sec,
            "close": round(px_now, 2) if pd.notna(px_now) else np.nan,
            "ret_1d_pct": round(ret_1d, 2) if pd.notna(ret_1d) else np.nan,
            "stock_trend": round(st_trend, 4) if pd.notna(st_trend) else np.nan,
            "stock_rs": round(st_rs, 4) if pd.notna(st_rs) else np.nan,
            "rvol_dlv": round(rvol_dlv, 4) if pd.notna(rvol_dlv) else np.nan,
        })
    ctx.eod_stock_base = pd.DataFrame(stk_rows)
    ctx.eod_as_of_date = eod_date

    ad_score = ((adv - dec) / max(adv + dec, 1)) if (adv + dec) > 0 else 0.0
    fii_score = float(np.tanh(fii_idx_net / 75000.0)) if pd.notna(fii_idx_net) else 0.0
    sec_mean = float(ctx.eod_sector_base["sector_trend"].mean()) if not ctx.eod_sector_base.empty else 0.0
    eod_score = 0.40 * fii_score + 0.35 * ad_score + 0.25 * sec_mean
    deliv_txt = f"{avg_deliv:.1f}%" if pd.notna(avg_deliv) else "N/A"
    fii_txt = f"{fii_idx_net:+,.0f}" if pd.notna(fii_idx_net) else "N/A"
    summary = f"{len(valid_days_sorted)}d window ({valid_days_sorted[0]}..{eod_date}) | NSE {adv} Adv/{dec} Dec (Deliv {deliv_txt}) | FII Fut Net={fii_txt}."
    metrics = {"eod_date": eod_date, "advancers": adv, "decliners": dec, "fii_idx_net": None if pd.isna(fii_idx_net) else fii_idx_net}
    return float(eod_score), summary, metrics


def run(ctx: PipelineContext, cfg: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    eod_raw = ctx.raw.get("05")
    if not isinstance(eod_raw, dict):
        return {"status": "SKIPPED_NO_DATA", "summary": "No NSE EOD payload ([05]) available.", "latency_ms": (time.perf_counter() - t0) * 1000.0}

    eod_score, summary, metrics = compute_nse_eod_factors(ctx, eod_raw)
    ms = (time.perf_counter() - t0) * 1000.0
    src_cfg = ctx.module_cfg("05")
    weight = float(src_cfg.get("weight", cfg.get("weight", 1.5)))
    add_scored_entry(
        ctx,
        tag=TAG,
        source_tag="05",
        step_id="[16←05] 5_nse_eod_archives",
        api_name="NSE EOD Archives (10 Sectors + 100 Stocks + FII OI)",
        pillar=str(cfg.get("pillar", "B. Institutional EOD Positioning")),
        score=eod_score,
        weight=weight,
        summary=summary,
        metrics=metrics,
        latency_ms=float((ctx.module_audit.get("05") or {}).get("latency_ms", 0.0)),
    )
    return {"status": "OK", "score": eod_score, "summary": summary, "latency_ms": ms}

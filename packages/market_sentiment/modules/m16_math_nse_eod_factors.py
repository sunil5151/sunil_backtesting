"""[16] Pure Math Engine: 10-Sector & 100-Stock NSE EOD Quant Factors (60d Indicators)."""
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


def _ema(ser: pd.Series, span: int) -> pd.Series:
    return ser.ewm(span=span, adjust=False).mean()


def _rsi(close: pd.Series, period: int = 14) -> float:
    if len(close) < period + 1:
        return float("nan")
    delta = close.diff()
    gain = delta.clip(lower=0.0).ewm(alpha=1.0 / period, adjust=False).mean()
    loss = (-delta.clip(upper=0.0)).ewm(alpha=1.0 / period, adjust=False).mean()
    last_gain, last_loss = float(gain.iloc[-1]), float(loss.iloc[-1])
    if last_loss == 0.0:
        return 100.0 if last_gain > 0 else 50.0
    rs = last_gain / last_loss
    return round(100.0 - (100.0 / (1.0 + rs)), 2)


def _macd_hist_pct(close: pd.Series) -> float:
    if len(close) < 26 or float(close.iloc[-1]) <= 0:
        return float("nan")
    macd_line = _ema(close, 12) - _ema(close, 26)
    signal = _ema(macd_line, 9)
    hist = float((macd_line - signal).iloc[-1])
    return round((hist / float(close.iloc[-1])) * 100.0, 4)


def _true_range(high: pd.Series, low: pd.Series, close: pd.Series) -> pd.Series:
    prev_c = close.shift(1)
    tr1 = high - low
    tr2 = (high - prev_c).abs()
    tr3 = (low - prev_c).abs()
    return pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)


def _atr_pct(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> float:
    if len(close) < 2 or len(high) != len(close) or len(low) != len(close) or float(close.iloc[-1]) <= 0:
        return float("nan")
    tr = _true_range(high, low, close)
    atr = float(tr.ewm(alpha=1.0 / min(period, len(tr)), adjust=False).mean().iloc[-1])
    return round((atr / float(close.iloc[-1])) * 100.0, 2)


def _adx(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> float:
    if len(close) < period + 2 or len(high) != len(close) or len(low) != len(close):
        return float("nan")
    up_move = high.diff()
    down_move = -low.diff()
    plus_dm = up_move.where((up_move > down_move) & (up_move > 0), 0.0)
    minus_dm = down_move.where((down_move > up_move) & (down_move > 0), 0.0)
    atr = _true_range(high, low, close).ewm(alpha=1.0 / period, adjust=False).mean()
    plus_di = 100.0 * (plus_dm.ewm(alpha=1.0 / period, adjust=False).mean() / atr.replace(0.0, np.nan))
    minus_di = 100.0 * (minus_dm.ewm(alpha=1.0 / period, adjust=False).mean() / atr.replace(0.0, np.nan))
    dx = 100.0 * ((plus_di - minus_di).abs() / (plus_di + minus_di).replace(0.0, np.nan))
    adx_val = float(dx.ewm(alpha=1.0 / period, adjust=False).mean().iloc[-1])
    return round(adx_val, 2) if pd.notna(adx_val) else float("nan")


def _close_loc_val(high_v: float, low_v: float, close_v: float) -> float:
    if pd.isna(high_v) or pd.isna(low_v) or pd.isna(close_v) or high_v <= low_v:
        return float("nan")
    return float(np.clip(((close_v - low_v) / (high_v - low_v)) * 2.0 - 1.0, -1.0, 1.0))


def _apply_overbought_guard(raw_trend: float, rsi_val: float) -> float:
    if pd.isna(rsi_val):
        return raw_trend
    if raw_trend > 0 and rsi_val > 72.0:
        return raw_trend * max(0.35, 1.0 - (rsi_val - 72.0) / 15.0)
    if raw_trend < 0 and rsi_val < 28.0:
        return raw_trend * max(0.35, 1.0 - (28.0 - rsi_val) / 15.0)
    return raw_trend


def _aligned_ohlc(c_ser: pd.Series, h_piv: pd.DataFrame, l_piv: pd.DataFrame, col: str) -> tuple[pd.Series, pd.Series]:
    if col not in h_piv.columns or col not in l_piv.columns:
        return pd.Series(dtype=float), pd.Series(dtype=float)
    df = pd.DataFrame({"c": c_ser, "h": h_piv[col], "l": l_piv[col]}).dropna()
    return df["h"], df["l"]


def _extract_market_summary(eod_raw: dict[str, Any], latest_eq: pd.DataFrame) -> dict[str, Any]:
    msum = eod_raw.get("market_summary")
    fii_idx_net, fii_chg_1d, fii_chg_5d = np.nan, np.nan, np.nan
    if isinstance(msum, pd.DataFrame) and not msum.empty:
        ms_sorted = msum.sort_values("date").reset_index(drop=True)
        last_r = ms_sorted.iloc[-1]
        adv = int(pd.to_numeric(last_r.get("advancers"), errors="coerce") or 0)
        dec = int(pd.to_numeric(last_r.get("decliners"), errors="coerce") or 0)
        avg_deliv = pd.to_numeric(last_r.get("avg_deliv_pct"), errors="coerce")
        fii_ser = pd.to_numeric(ms_sorted.get("fii_idx_net"), errors="coerce").dropna()
        if not fii_ser.empty:
            fii_idx_net = float(fii_ser.iloc[-1])
            if len(fii_ser) >= 2:
                fii_chg_1d = float(fii_ser.iloc[-1] - fii_ser.iloc[-2])
            if len(fii_ser) >= 3:
                fii_chg_5d = float(fii_ser.iloc[-1] - fii_ser.iloc[-min(6, len(fii_ser))])
    else:
        adv = int((latest_eq["close"] > latest_eq["prev_close"]).sum())
        dec = int((latest_eq["close"] < latest_eq["prev_close"]).sum())
        avg_deliv = float(latest_eq["deliv_pct"].dropna().mean()) if latest_eq["deliv_pct"].notna().any() else np.nan
        fao_txt = eod_raw.get("fao_txt_latest")
        if fao_txt:
            lines = str(fao_txt).splitlines()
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

    if pd.notna(fii_chg_5d) and pd.notna(fii_chg_1d):
        fii_score = 0.55 * float(np.tanh(fii_chg_5d / 35000.0)) + 0.25 * float(np.tanh(fii_chg_1d / 15000.0)) + 0.20 * float(np.tanh(fii_idx_net / 75000.0))
    elif pd.notna(fii_idx_net):
        fii_score = float(np.tanh(fii_idx_net / 75000.0))
    else:
        fii_score = 0.0
    return {
        "adv": adv, "dec": dec, "avg_deliv": avg_deliv,
        "fii_idx_net": fii_idx_net, "fii_chg_1d": fii_chg_1d, "fii_chg_5d": fii_chg_5d,
        "fii_score": fii_score,
    }


def _compute_sector_table(
    ctx: PipelineContext,
    idx_piv: pd.DataFrame,
    hi_piv: pd.DataFrame,
    lo_piv: pd.DataFrame,
    chg_piv: pd.DataFrame,
) -> tuple[pd.DataFrame, float, float, float]:
    n50_ser = idx_piv["Nifty 50"].dropna() if "Nifty 50" in idx_piv.columns else pd.Series(dtype=float)
    n50_1d = float(chg_piv["Nifty 50"].iloc[-1]) if ("Nifty 50" in chg_piv.columns and not chg_piv.empty and pd.notna(chg_piv["Nifty 50"].iloc[-1])) else 0.0
    n50_5d = float((n50_ser.iloc[-1] / n50_ser.iloc[-min(5, len(n50_ser))] - 1.0) * 100.0) if len(n50_ser) >= 2 else n50_1d
    n50_20d = float((n50_ser.iloc[-1] / n50_ser.iloc[-min(20, len(n50_ser))] - 1.0) * 100.0) if len(n50_ser) >= 5 else n50_5d

    sec_rows = []
    for sec_short, idx_name in ctx.sector_index_map.items():
        if idx_name not in idx_piv.columns:
            continue
        s_ser = idx_piv[idx_name].dropna()
        if s_ser.empty:
            continue
        s_close = float(s_ser.iloc[-1])
        s_1d = float(chg_piv[idx_name].iloc[-1]) if idx_name in chg_piv.columns and pd.notna(chg_piv[idx_name].iloc[-1]) else 0.0
        s_5d = float((s_ser.iloc[-1] / s_ser.iloc[-min(5, len(s_ser))] - 1.0) * 100.0) if len(s_ser) >= 2 else s_1d
        s_20d = float((s_ser.iloc[-1] / s_ser.iloc[-min(20, len(s_ser))] - 1.0) * 100.0) if len(s_ser) >= 5 else s_5d

        h_ser, l_ser = _aligned_ohlc(s_ser, hi_piv, lo_piv, idx_name)
        rsi_val = _rsi(s_ser, 14)
        macd_h = _macd_hist_pct(s_ser)
        atr_val = _atr_pct(h_ser, l_ser, s_ser, 14) if len(h_ser) == len(s_ser) else np.nan
        adx_val = _adx(h_ser, l_ser, s_ser, 14) if len(h_ser) == len(s_ser) else np.nan

        if len(s_ser) >= 20:
            ema20 = float(_ema(s_ser, 20).iloc[-1])
            ema50 = float(_ema(s_ser, min(50, len(s_ser))).iloc[-1])
            ema_gap = (s_close / ema20 - 1.0) * 100.0 if ema20 > 0 else 0.0
            ema_align = (ema20 / ema50 - 1.0) * 100.0 if ema50 > 0 else 0.0
            m_term = float(np.tanh(macd_h / 0.35)) if pd.notna(macd_h) else float(np.tanh(s_5d / 2.5))
            raw_tr = float(np.tanh(0.45 * (0.6 * (ema_gap / 2.5) + 0.4 * (ema_align / 2.5)) + 0.30 * m_term + 0.25 * (s_20d / 6.0)))
            raw_tr = _apply_overbought_guard(raw_tr, rsi_val)
            if pd.notna(adx_val) and adx_val < 18.0:
                raw_tr *= 0.80
            sec_trend = float(raw_tr)
            sec_rs = float(np.tanh((0.45 * (s_5d - n50_5d) + 0.55 * (s_20d - n50_20d)) / 3.0))
        else:
            ema3 = float(_ema(s_ser, 3).iloc[-1])
            ema_gap = (s_close / ema3 - 1.0) * 100.0 if ema3 > 0 else 0.0
            sec_trend = float(np.tanh(0.60 * (s_5d / 2.5) + 0.40 * (ema_gap / 1.2)))
            sec_rs = float(np.tanh((0.45 * (s_1d - n50_1d) + 0.55 * (s_5d - n50_5d)) / 1.8))

        sec_rows.append({
            "sector": sec_short, "index_name": idx_name, "close": round(s_close, 2),
            "ret_1d_pct": round(s_1d, 2), "ret_5d_pct": round(s_5d, 2), "ret_20d_pct": round(s_20d, 2),
            "sector_trend": round(sec_trend, 4), "sector_rs": round(sec_rs, 4),
            "rsi_14": rsi_val, "atr_pct": atr_val, "adx_14": adx_val, "macd_hist_pct": macd_h,
        })
    return pd.DataFrame(sec_rows), n50_1d, n50_5d, n50_20d


def _compute_stock_table(
    ctx: PipelineContext,
    bhav_all: pd.DataFrame,
    sec_df: pd.DataFrame,
    n50_rets: tuple[float, float, float],
) -> pd.DataFrame:
    n50_1d, n50_5d, n50_20d = n50_rets
    sec_1d_map = dict(zip(sec_df["sector"], sec_df["ret_1d_pct"])) if not sec_df.empty else {}
    sec_5d_map = dict(zip(sec_df["sector"], sec_df["ret_5d_pct"])) if not sec_df.empty else {}
    sec_20d_map = dict(zip(sec_df["sector"], sec_df["ret_20d_pct"])) if not sec_df.empty else {}

    sub_100 = bhav_all[bhav_all["SYMBOL"].isin(ctx.nifty100_symbols)].copy()
    c_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="close", aggfunc="last").sort_index()
    pc_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="prev_close", aggfunc="last").sort_index()
    v_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="volume", aggfunc="last").sort_index()
    d_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="deliv_pct", aggfunc="last").sort_index()
    h_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="high", aggfunc="last").sort_index() if "high" in sub_100.columns else pd.DataFrame()
    l_piv = sub_100.pivot_table(index="date", columns="SYMBOL", values="low", aggfunc="last").sort_index() if "low" in sub_100.columns else pd.DataFrame()

    stk_rows = []
    for sym in ctx.nifty100_symbols:
        sec = ctx.symbol_to_sector.get(sym, "Infra")
        live_q = ctx.live_quotes.get(sym)
        s_c = c_piv[sym].dropna() if sym in c_piv.columns else pd.Series(dtype=float)
        s_pc = pc_piv[sym].dropna() if sym in pc_piv.columns else pd.Series(dtype=float)
        s_v = v_piv[sym].dropna() if sym in v_piv.columns else pd.Series(dtype=float)
        s_d = d_piv[sym].dropna() if sym in d_piv.columns else pd.Series(dtype=float)
        s_h, s_l = _aligned_ohlc(s_c, h_piv, l_piv, sym)

        px_now = float(live_q["ltp"]) if live_q and live_q.get("ltp") else (float(s_c.iloc[-1]) if not s_c.empty else np.nan)
        if live_q and pd.notna(live_q.get("chg_pct")):
            ret_1d = float(live_q["chg_pct"])
        elif not s_c.empty and not s_pc.empty and float(s_pc.iloc[-1]) > 0:
            ret_1d = (float(s_c.iloc[-1]) - float(s_pc.iloc[-1])) / float(s_pc.iloc[-1]) * 100.0
        else:
            ret_1d = np.nan

        ret_5d = (px_now / float(s_c.iloc[-min(5, len(s_c))]) - 1.0) * 100.0 if (len(s_c) >= 2 and pd.notna(px_now) and float(s_c.iloc[-min(5, len(s_c))]) > 0) else ret_1d
        ret_20d = (px_now / float(s_c.iloc[-min(20, len(s_c))]) - 1.0) * 100.0 if (len(s_c) >= 5 and pd.notna(px_now) and float(s_c.iloc[-min(20, len(s_c))]) > 0) else ret_5d

        rsi_val = _rsi(s_c, 14)
        macd_h = _macd_hist_pct(s_c)
        atr_val = _atr_pct(s_h, s_l, s_c, 14) if len(s_h) == len(s_c) else np.nan
        adx_val = _adx(s_h, s_l, s_c, 14) if len(s_h) == len(s_c) else np.nan
        clv = _close_loc_val(float(s_h.iloc[-1]), float(s_l.iloc[-1]), float(s_c.iloc[-1])) if (not s_c.empty and len(s_h) == len(s_c)) else np.nan

        if len(s_c) >= 20 and pd.notna(px_now):
            ema20 = float(_ema(s_c, 20).iloc[-1])
            ema50 = float(_ema(s_c, min(50, len(s_c))).iloc[-1])
            ema_gap = (px_now / ema20 - 1.0) * 100.0 if ema20 > 0 else 0.0
            ema_align = (ema20 / ema50 - 1.0) * 100.0 if ema50 > 0 else 0.0
            ema_part = float(np.tanh(0.6 * (ema_gap / 3.5) + 0.4 * (ema_align / 3.5)))
            macd_part = float(np.tanh(macd_h / 0.45)) if pd.notna(macd_h) else float(np.tanh(ret_5d / 3.5))
            ret20_part = float(np.tanh(ret_20d / 8.0))
            if pd.notna(clv):
                raw_st = 0.45 * ema_part + 0.25 * macd_part + 0.15 * ret20_part + 0.15 * clv
            else:
                raw_st = (0.45 * ema_part + 0.25 * macd_part + 0.15 * ret20_part) / 0.85
            raw_st = _apply_overbought_guard(raw_st, rsi_val)
            if pd.notna(adx_val) and adx_val < 18.0:
                raw_st *= 0.85
            st_trend = float(np.clip(raw_st, -1.0, 1.0))
        elif len(s_c) >= 2 and pd.notna(px_now) and float(s_c.iloc[0]) > 0:
            ema3_s = float(_ema(s_c, 3).iloc[-1])
            ema_gap_s = (px_now / ema3_s - 1.0) * 100.0 if ema3_s > 0 else 0.0
            st_trend = float(np.tanh(0.55 * (ret_5d / 3.5) + 0.45 * (ema_gap_s / 1.8)))
        elif pd.notna(ret_1d):
            st_trend = float(np.tanh(ret_1d / 2.5))
        else:
            st_trend = np.nan

        sec_1d, sec_5d, sec_20d = sec_1d_map.get(sec, n50_1d), sec_5d_map.get(sec, n50_5d), sec_20d_map.get(sec, n50_20d)
        if len(s_c) >= 20 and pd.notna(ret_5d) and pd.notna(ret_20d):
            st_rs = float(np.tanh((0.45 * (ret_5d - sec_5d) + 0.55 * (ret_20d - sec_20d)) / 4.5))
        elif pd.notna(ret_1d) and pd.notna(ret_5d):
            st_rs = float(np.tanh((0.45 * (ret_1d - sec_1d) + 0.55 * (ret_5d - sec_5d)) / 2.5))
        else:
            st_rs = np.nan

        if len(s_v) >= 2 and float(s_v.mean()) > 0 and pd.notna(ret_1d):
            v_base = float(s_v.iloc[-21:-1].mean()) if len(s_v) >= 5 else float(s_v.mean())
            rvol_ratio = float(s_v.iloc[-1]) / max(v_base, 1.0)
            log_rv = float(np.log(max(rvol_ratio, 0.1)))
            dlv_base = float(s_d.iloc[-21:-1].mean()) if len(s_d) >= 4 else 50.0
            dlv_now = float(s_d.iloc[-1]) if not s_d.empty else dlv_base
            dir_sig = (0.5 * clv + 0.5 * float(np.tanh(ret_1d / 0.8))) if pd.notna(clv) else float(np.tanh(ret_1d / 0.8))
            rvol_dlv = float(np.tanh(dir_sig * (0.55 * (log_rv / 0.45) + 0.45 * ((dlv_now - dlv_base) / 15.0))))
        else:
            rvol_dlv = np.nan

        stk_rows.append({
            "symbol": sym, "sector": sec,
            "close": round(px_now, 2) if pd.notna(px_now) else np.nan,
            "ret_1d_pct": round(ret_1d, 2) if pd.notna(ret_1d) else np.nan,
            "stock_trend": round(st_trend, 4) if pd.notna(st_trend) else np.nan,
            "stock_rs": round(st_rs, 4) if pd.notna(st_rs) else np.nan,
            "rvol_dlv": round(rvol_dlv, 4) if pd.notna(rvol_dlv) else np.nan,
            "rsi_14": rsi_val, "atr_pct": atr_val, "adx_14": adx_val, "macd_hist_pct": macd_h,
        })
    return pd.DataFrame(stk_rows)


def compute_nse_eod_factors(ctx: PipelineContext, eod_raw: dict[str, Any]) -> tuple[float, str, dict[str, Any]]:
    valid_days_sorted = eod_raw["valid_days_sorted"]
    eod_date = eod_raw["eod_as_of_date"]
    ind_all: pd.DataFrame = eod_raw["ind_all"]
    bhav_all: pd.DataFrame = eod_raw["bhav_all"]

    latest_eq = bhav_all[bhav_all["date"] == eod_date]
    mkt = _extract_market_summary(eod_raw, latest_eq)

    idx_piv = ind_all.pivot_table(index="date", columns="Index Name", values="close", aggfunc="last").sort_index()
    chg_piv = ind_all.pivot_table(index="date", columns="Index Name", values="chg_pct", aggfunc="last").sort_index()
    hi_piv = ind_all.pivot_table(index="date", columns="Index Name", values="high", aggfunc="last").sort_index() if "high" in ind_all.columns else pd.DataFrame()
    lo_piv = ind_all.pivot_table(index="date", columns="Index Name", values="low", aggfunc="last").sort_index() if "low" in ind_all.columns else pd.DataFrame()

    ctx.eod_sector_base, n50_1d, n50_5d, n50_20d = _compute_sector_table(ctx, idx_piv, hi_piv, lo_piv, chg_piv)
    ctx.eod_stock_base = _compute_stock_table(ctx, bhav_all, ctx.eod_sector_base, (n50_1d, n50_5d, n50_20d))
    ctx.eod_as_of_date = eod_date

    adv, dec = mkt["adv"], mkt["dec"]
    ad_score = ((adv - dec) / max(adv + dec, 1)) if (adv + dec) > 0 else 0.0
    sec_mean = float(ctx.eod_sector_base["sector_trend"].mean()) if not ctx.eod_sector_base.empty else 0.0
    eod_score = 0.40 * mkt["fii_score"] + 0.30 * ad_score + 0.30 * sec_mean

    deliv_txt = f"{mkt['avg_deliv']:.1f}%" if pd.notna(mkt["avg_deliv"]) else "N/A"
    fii_txt = f"{mkt['fii_idx_net']:+,.0f}" if pd.notna(mkt["fii_idx_net"]) else "N/A"
    fii_1d_txt = f" (1D {mkt['fii_chg_1d']:+,.0f})" if pd.notna(mkt["fii_chg_1d"]) else ""
    summary = f"{len(valid_days_sorted)}d window ({valid_days_sorted[0]}..{eod_date}) | NSE {adv} Adv/{dec} Dec (Deliv {deliv_txt}) | FII Net={fii_txt}{fii_1d_txt}."
    metrics = {
        "eod_date": eod_date, "window_days": len(valid_days_sorted),
        "advancers": adv, "decliners": dec,
        "fii_idx_net": None if pd.isna(mkt["fii_idx_net"]) else mkt["fii_idx_net"],
        "fii_chg_1d": None if pd.isna(mkt["fii_chg_1d"]) else mkt["fii_chg_1d"],
        "fii_chg_5d": None if pd.isna(mkt["fii_chg_5d"]) else mkt["fii_chg_5d"],
    }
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
        ctx, tag=TAG, source_tag="05", step_id="[16←05] 5_nse_eod_archives",
        api_name="NSE EOD Archives (60d EMA/RSI/MACD/ADX + FII OI)",
        pillar=str(cfg.get("pillar", "B. Institutional EOD Positioning")),
        score=eod_score, weight=weight, summary=summary, metrics=metrics,
        latency_ms=float((ctx.module_audit.get("05") or {}).get("latency_ms", 0.0)),
    )
    return {"status": "OK", "score": eod_score, "summary": summary, "latency_ms": ms}

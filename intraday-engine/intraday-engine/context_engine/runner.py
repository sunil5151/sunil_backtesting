"""Daily subprocess orchestrator for Steps 1A -> 1B -> 2A -> 2B -> 3."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import time

from context_engine.settings import IST, load_settings
from context_engine.step1a_global_macro import fetch_global_macro
from context_engine.step1a_nse_archives import sync_nse_eod_window
from context_engine.step1b_fetch_text import fetch_fresh_text
from context_engine.step2a_quant_matrix import run_step2a
from context_engine.step2b_openrouter_scorer import run_openrouter_scorer
from context_engine.step3_context_builder import build_three_tier_context
from context_engine.universe_builder import build_or_load_universe_map

STEP_NAMES = [
    (1, "Universe Map (Nifty 100)"),
    (2, "Step 1A: NSE EOD Archives"),
    (3, "Step 1A: Global Macro & FX"),
    (4, "Step 1B: Fresh News & Transcripts"),
    (5, "Step 2A: 5-Factor Quant Matrix"),
    (6, "Step 2B: OpenRouter Text Scorer"),
    (7, "Step 3: 3-Tier Context Builder"),
]


def _write_status(status_path: Path, state: dict) -> None:
    tmp = status_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp.replace(status_path)


def _exec_step(state: dict, status_path: Path, idx: int, fn) -> tuple[bool, object]:
    step = state["steps"][idx]
    step["status"] = "RUNNING"
    state["current_step"] = step["name"]
    _write_status(status_path, state)
    t0 = time.perf_counter()
    try:
        res, detail = fn()
        step["status"] = "OK"
        step["duration_s"] = round(time.perf_counter() - t0, 2)
        step["detail"] = detail
        _write_status(status_path, state)
        return True, res
    except Exception as exc:
        step["status"] = "FAILED"
        step["duration_s"] = round(time.perf_counter() - t0, 2)
        step["detail"] = f"{type(exc).__name__}: {exc}"
        _write_status(status_path, state)
        return False, None


def _finalize_state(state: dict, status_path: Path, ok: bool, label: str) -> dict:
    state["running"] = False
    state["ok"] = ok
    state["current_step"] = label
    state["finished_at"] = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST")
    _write_status(status_path, state)
    return state


def run_daily_pipeline(target_day_iso: str | None = None, quant_root: Path | None = None) -> dict:
    """Execute the full daily 3-Tier Context pipeline and stream progress to pipeline_status.json."""
    now_ist = datetime.now(IST)
    day_iso = target_day_iso or now_ist.date().isoformat()
    settings = load_settings(quant_root=quant_root)
    status_path = settings.context_dir / "pipeline_status.json"
    state = {
        "running": True, "ok": None, "context_date": day_iso, "eod_as_of_date": "",
        "started_at": now_ist.strftime("%Y-%m-%d %H:%M:%S IST"), "finished_at": "",
        "current_step": STEP_NAMES[0][1],
        "steps": [{"num": n, "name": lbl, "status": "PENDING", "duration_s": None, "detail": ""} for n, lbl in STEP_NAMES],
    }
    _write_status(status_path, state)

    ok_u, _ = _exec_step(state, status_path, 0, lambda: (build_or_load_universe_map(), "100 stocks mapped to 10 sectors"))
    if not ok_u:
        return _finalize_state(state, status_path, False, "Failed at Universe Map")

    ok1, nse_info = _exec_step(state, status_path, 1, lambda: (
        (r := sync_nse_eod_window(end_date=datetime.strptime(day_iso, "%Y-%m-%d").date(), quant_root=settings.quant_root)),
        f"EOD {r['latest_eod_date']} ({r['trading_days_cached']}d cached, +{r['newly_fetched_days']} new)",
    ))
    eod_day = (nse_info or {}).get("latest_eod_date") or day_iso
    state["eod_as_of_date"] = eod_day

    _exec_step(state, status_path, 2, lambda: (
        (df := fetch_global_macro(as_of_ist=now_ist, quant_root=settings.quant_root)),
        f"{int((df['status'] == 'OK').sum()) if not df.empty else 0}/{len(df)} tickers OK (NaN guarded)",
    ))
    _, text_payload = _exec_step(state, status_path, 3, lambda: (
        (p := fetch_fresh_text(as_of_ist=now_ist, quant_root=settings.quant_root)),
        f"{p['headline_count']} fresh headlines (<16h), {p['manual_count']} manual excerpts",
    ))
    if not ok1:
        return _finalize_state(state, status_path, False, "Failed at NSE EOD Archives")

    ok2a, res2a = _exec_step(state, status_path, 4, lambda: (
        run_step2a(day_iso, eod_day_iso=eod_day, quant_root=settings.quant_root),
        f"5 numeric factors computed for {eod_day}",
    ))
    _, res2b = _exec_step(state, status_path, 5, lambda: (
        (r := run_openrouter_scorer(day_iso, text_payload=text_payload, quant_root=settings.quant_root)),
        f"Status: {r['status']} (verified={r['verified']})",
    ))

    ok3 = False
    if ok2a:
        ok3, _ = _exec_step(state, status_path, 6, lambda: (
            (b := build_three_tier_context(day_iso, step2a_res=res2a, step2b_res=res2b, quant_root=settings.quant_root)),
            f"Mode={b['tier1_market']['allowed_mode']} | {len(b['tier2_sectors'])} sectors | {len(b['tier3_stocks'])} stocks",
        ))
    else:
        state["steps"][6]["status"] = "SKIPPED"
        state["steps"][6]["detail"] = "Skipped because Step 2A failed."

    final_ok = bool(ok1 and ok2a and ok3)
    return _finalize_state(state, status_path, final_ok, "Complete" if final_ok else "Finished with warnings")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Daily 3-Tier NSE Quant Context Pipeline")
    parser.add_argument("--date", default=None, help="Target context date YYYY-MM-DD (default: today IST)")
    args = parser.parse_args()
    st = run_daily_pipeline(target_day_iso=args.date)
    print(f"Pipeline finished: ok={st['ok']} eod={st['eod_as_of_date']} current={st['current_step']}")
    return 0 if st["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

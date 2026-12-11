"""Stdlib-only bridge between live engine (:8800) and context_engine subprocess/snapshots."""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
import sys
import threading
import time

from engine.levels import load_or_build_levels
from engine.oa import IST

DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SNAP_FILE_RE = re.compile(r"^SNAP_[0-9A-Za-z_-]+\.(png|json)$")


def _quant_root(cfg) -> Path:
    return Path(cfg.root) / "data" / "quant_context"


def _read_json_safe(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def load_quant_bundle(cfg) -> dict:
    """Read pipeline status, latest 3-tier context, 5-yr validation summary, and snapshots via stdlib JSON."""
    qroot = _quant_root(cfg)
    status = _read_json_safe(qroot / "context" / "pipeline_status.json", {
        "running": False, "ok": None, "context_date": "", "eod_as_of_date": "",
        "started_at": "", "finished_at": "", "current_step": "Not initialized yet", "steps": [],
    })
    ctx = _read_json_safe(qroot / "context" / "latest_context.json", None)
    val = _read_json_safe(qroot / "results" / "validation_5yr_report.json", None)
    val_summary = None
    if isinstance(val, dict):
        val_summary = {
            "trading_days_evaluated": val.get("trading_days_evaluated", 0),
            "min_days_required": val.get("min_days_required", 1000),
            "sample_sufficient": bool(val.get("sample_sufficient", False)),
            "gates_passed_count": val.get("gates_passed_count", 0),
            "all_gates_passed": bool(val.get("all_gates_passed", False)),
            "phase2_unlocked": bool(val.get("phase2_unlocked", False)),
            "gates": val.get("gates", []),
        }
    snaps = _read_json_safe(qroot / "snapshots" / "INDEX.json", [])
    return {
        "status": status,
        "context": ctx,
        "validation": val_summary,
        "snapshots": snaps[:20] if isinstance(snaps, list) else [],
        "snapshots_total": len(snaps) if isinstance(snaps, list) else 0,
    }


def _poll_runner_process(controller, proc: subprocess.Popen) -> int:
    while proc.poll() is None:
        if controller._stop.is_set():
            proc.terminate()
            break
        qb = load_quant_bundle(controller.cfg)
        step_lbl = (qb.get("status") or {}).get("current_step") or "Initializing context"
        with controller._lock:
            controller.quant_bundle = qb
            controller.busy = f"Initialize Day: {step_lbl}"
        controller._refresh()
        time.sleep(0.6)
    return proc.wait()


def _init_worker(controller, target_day: str | None) -> None:
    cfg = controller.cfg
    try:
        cmd = [sys.executable, "-m", "context_engine.runner"]
        if target_day and DAY_RE.match(target_day):
            cmd.extend(["--date", target_day])
        proc = subprocess.Popen(cmd, cwd=str(cfg.root), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        rc = _poll_runner_process(controller, proc)

        qb = load_quant_bundle(cfg)
        with controller._lock:
            controller.quant_bundle = qb
            controller.busy = "Initialize Day: Running OpenAlgo check"
        controller._refresh()

        controller._do_check()
        if controller.link.reachable and controller.link.key_ok:
            with controller._lock:
                controller.busy = "Initialize Day: Loading daily levels"
            controller._refresh()
            rows, _ = load_or_build_levels(cfg, controller.link, controller.store, stop_event=controller._stop)
            with controller._lock:
                controller.levels_rows = rows

        qb_final = load_quant_bundle(cfg)
        with controller._lock:
            controller.quant_bundle = qb_final
        t1 = ((qb_final.get("context") or {}).get("tier1_market") or {})
        mode = t1.get("allowed_mode", "N/A")
        controller.store.add_activity(
            f"Daily initialization finished (pipeline rc={rc}, mode={mode}).",
            "good" if rc == 0 else "warn",
        )
    except Exception:
        controller.log.exception("daily initialization failed")
        controller.store.add_activity("Daily initialization failed. See logs/engine.log.", "bad")
    finally:
        with controller._lock:
            controller.busy = ""
        controller._refresh()


def trigger_daily_init(controller, target_day: str | None = None) -> tuple[bool, str]:
    """Start the daily context pipeline + OpenAlgo check + levels warmup in a background worker."""
    with controller._lock:
        if controller.busy:
            return False, "Please wait: " + controller.busy
        controller.busy = "Initialize Day: Starting 3-Tier Context"
    controller._refresh()
    threading.Thread(target=_init_worker, args=(controller, target_day), name="daily-init", daemon=True).start()
    return True, "Daily initialization started."


def trigger_snapshot_capture(
    controller,
    label: str = "manual",
    note: str = "",
    ui_url: str | None = None,
) -> dict:
    """Capture a full-page dashboard PNG + JSON snapshot via context_engine.snapshotter."""
    from context_engine.snapshotter import capture_dashboard_snapshot

    cfg = controller.cfg
    url = ui_url or f"http://127.0.0.1:{cfg.ui_port}/"
    try:
        engine_state = json.loads(controller.snapshot_bytes().decode("utf-8"))
    except Exception:
        engine_state = {}
    quant_ctx = ((controller.quant_bundle or {}).get("context")) or {}

    res = capture_dashboard_snapshot(
        ui_url=url,
        engine_state=engine_state,
        quant_ctx=quant_ctx,
        label=label,
        note=note,
        quant_root=_quant_root(cfg),
    )
    with controller._lock:
        controller.quant_bundle = load_quant_bundle(cfg)
    snap = res.get("snapshot") or {}
    controller.store.add_activity(
        f"Snapshot photo saved: {snap.get('day', '')}/{snap.get('png_file', '')} ({snap.get('capture_method', '')}).",
        "good",
    )
    controller._refresh()
    return res


def get_snapshots_index(cfg) -> dict:
    """Return full saved snapshot index for the gallery modal."""
    qroot = _quant_root(cfg)
    items = _read_json_safe(qroot / "snapshots" / "INDEX.json", [])
    return {
        "ok": True,
        "count": len(items) if isinstance(items, list) else 0,
        "items": items if isinstance(items, list) else [],
        "snapshots_dir": str(qroot / "snapshots"),
    }


def read_snapshot_asset(cfg, day: str, filename: str) -> tuple[bytes | None, str]:
    """Safely read a validated PNG or JSON snapshot file from data/quant_context/snapshots/."""
    d_clean = (day or "").strip()
    f_clean = (filename or "").strip()
    if not DAY_RE.match(d_clean) or not SNAP_FILE_RE.match(f_clean):
        return None, "text/plain"
    target = (_quant_root(cfg) / "snapshots" / d_clean / f_clean).resolve()
    base = (_quant_root(cfg) / "snapshots").resolve()
    if base not in target.parents or not target.exists() or not target.is_file():
        return None, "text/plain"
    ctype = "image/png" if f_clean.endswith(".png") else "application/json; charset=utf-8"
    return target.read_bytes(), ctype

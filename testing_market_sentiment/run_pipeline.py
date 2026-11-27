"""Tagged 01-22 modular pipeline orchestrator and CLI for testing_market_sentiment."""
from __future__ import annotations

import argparse
import copy
import importlib
import json
from pathlib import Path
import sys
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from shared import (  # noqa: E402
    PipelineContext,
    load_env_keys,
    load_universe,
    rebuild_headlines_pool,
    record_audit,
)

DEFAULT_REGISTRY_PATH = BASE_DIR / "registry.json"


def load_registry(registry_path: Path | None = None) -> dict[str, Any]:
    path = registry_path or DEFAULT_REGISTRY_PATH
    return json.loads(path.read_text(encoding="utf-8"))


def save_registry(registry: dict[str, Any], registry_path: Path | None = None) -> None:
    path = registry_path or DEFAULT_REGISTRY_PATH
    path.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")


def print_registry_table(registry: dict[str, Any]) -> None:
    print(f"{'Tag':<4} {'State':<5} {'Layer':<10} {'Wt':>4}  {'Feeds':<12} {'Name'}")
    print("-" * 86)
    for mod in registry.get("modules", []):
        tag = str(mod["tag"])
        state = "ON" if mod.get("enabled") else "OFF"
        layer = str(mod.get("layer", ""))
        wt = f"{float(mod.get('weight', 1.0)):.1f}"
        feeds = ",".join(mod.get("feeds_into") or []) or "-"
        print(f"[{tag}] {state:<5} {layer:<10} {wt:>4}  {feeds:<12} {mod['name']}")


def _run_module(ctx: PipelineContext, cfg: dict[str, Any]) -> None:
    tag = str(cfg["tag"])
    if not cfg.get("enabled", False):
        record_audit(ctx, cfg, "SKIPPED_OFF", None, "Disabled in registry.json.")
        return

    req_any = cfg.get("requires_any") or []
    if req_any and not any(t in ctx.raw for t in req_any):
        record_audit(ctx, cfg, "SKIPPED_NO_DATA", None, f"Upstream {req_any} absent.")
        return

    mod = importlib.import_module(cfg["module"])
    res = mod.run(ctx, cfg) or {}
    status = str(res.get("status", "OK"))
    score = res.get("score")
    summary = str(res.get("summary", ""))
    latency_ms = float(res.get("latency_ms", 0.0))
    entry = record_audit(ctx, cfg, status, score, summary, latency_ms)

    if status == "OK":
        sc_txt = f"{entry['score']:+.2f} ({entry['signal']})" if entry["score"] is not None else "OK"
        print(f"[OK] [{tag}] ({latency_ms/1000:.2f}s) -> {sc_txt} | {summary[:110]}")
    elif status == "ERROR":
        print(f"[ERROR] [{tag}] ({latency_ms/1000:.2f}s) -> {summary[:140]}")


def run_pipeline(
    overrides: dict[str, bool] | None = None,
    settings_overrides: dict[str, Any] | None = None,
    registry_path: Path | None = None,
    output_dir: Path | None = None,
) -> PipelineContext:
    """Execute tagged modules 01..22 in deterministic layer order."""
    reg = copy.deepcopy(load_registry(registry_path))
    if overrides:
        norm = {str(k).zfill(2): bool(v) for k, v in overrides.items()}
        for mod in reg.get("modules", []):
            t = str(mod["tag"]).zfill(2)
            if t in norm:
                mod["enabled"] = norm[t]

    settings = dict(reg.get("settings") or {})
    if settings_overrides:
        settings.update(settings_overrides)

    universe_df, nifty100_symbols, symbol_to_sector = load_universe(BASE_DIR)
    ctx = PipelineContext(
        base_dir=BASE_DIR,
        output_dir=output_dir or (BASE_DIR / "output"),
        registry=reg,
        settings=settings,
        api_keys=load_env_keys(BASE_DIR),
        universe_df=universe_df,
        nifty100_symbols=nifty100_symbols,
        symbol_to_sector=symbol_to_sector,
    )

    modules = sorted(reg.get("modules", []), key=lambda m: int(m["tag"]))
    for mod_cfg in modules:
        if mod_cfg.get("layer") == "fetcher":
            _run_module(ctx, mod_cfg)

    rebuild_headlines_pool(ctx)

    for layer_name in ("math", "nlp", "aggregator", "output"):
        for mod_cfg in modules:
            if mod_cfg.get("layer") == layer_name:
                _run_module(ctx, mod_cfg)

    return ctx


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Modular Tagged (01-22) Market Sentiment Runner")
    parser.add_argument("--list", action="store_true", help="Print numbered 01-22 module table and exit")
    parser.add_argument("--on", nargs="*", default=[], help="Module tags to enable (e.g. --on 01 13)")
    parser.add_argument("--off", nargs="*", default=[], help="Module tags to disable (e.g. --off 06 07)")
    parser.add_argument("--save", action="store_true", help="Persist --on/--off changes into registry.json")
    parser.add_argument("--no-png", action="store_true", help="Skip Playwright PNG export")
    parser.add_argument("--no-save", action="store_true", help="Skip saving local output files to disk")
    parser.add_argument("--save-local", action="store_true", help="Save output files locally into output/")
    parser.add_argument("--no-s3-upload", action="store_true", help="Skip direct S3 upload of timestamped run outputs")
    parser.add_argument("--show-audit", action="store_true", help="Include Section 1 module audit table")
    args = parser.parse_args(argv)

    reg = load_registry()
    overrides: dict[str, bool] = {}
    for t in args.on:
        overrides[str(t).zfill(2)] = True
    for t in args.off:
        overrides[str(t).zfill(2)] = False

    if overrides:
        for mod in reg.get("modules", []):
            t = str(mod["tag"]).zfill(2)
            if t in overrides:
                mod["enabled"] = overrides[t]
        if args.save:
            save_registry(reg)
            print("Saved toggles to registry.json.")

    if args.list:
        print_registry_table(reg)
        return 0

    settings_overrides: dict[str, Any] = {}
    if args.no_png:
        settings_overrides["SAVE_DASHBOARD_PNG"] = False
    if args.save_local:
        settings_overrides["SAVE_OUTPUT_FILES"] = True
    if args.no_save:
        settings_overrides["SAVE_OUTPUT_FILES"] = False
    if args.no_s3_upload:
        settings_overrides["UPLOAD_OUTPUTS_TO_S3"] = False
    if args.show_audit:
        settings_overrides["SHOW_API_AUDIT_TABLE"] = True

    ctx = run_pipeline(overrides=overrides, settings_overrides=settings_overrides)
    m = ctx.matrix
    print(f"Done: Mode={m.get('allowed_mode')} | Score={m.get('final_score', 0.0):+.3f} | Pool={len(ctx.headlines_pool)} headlines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

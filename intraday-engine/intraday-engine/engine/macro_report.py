"""Dual-format Giant Macro Dry-Run Report compiler & renderer (.md + .pdf).

Triggered only at the end of a Dry Run (never during live market hours).
Compiles all Micro 5-minute scan documents and ACTIVITY items for the testing
window once via `engine.macro_compiler.compile_macro_data`, then renders both:
  1. GitHub-Flavored Markdown (.md) via `engine.macro_markdown.render_macro_markdown`
  2. Visual A4 Giant PDF (.pdf) via `engine.macro_pdf.render_macro_pdf`

Saves copies locally (data/scan_archive/<YYYY-MM-DD>/) and uploads both files
to AWS S3 (`scans/<YYYY-MM-DD>/MACRO_DRYRUN_...md` and `.pdf`), registering them
in `INDEX.json` under `macro_report` and `macro_reports`.
"""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

from engine.macro_compiler import (
    _derive_scans_meta,
    compile_macro_data,
    describe_regime_why,
    describe_sector_why,
    make_macro_filenames,
    time_bucket,
)
from engine.macro_markdown import _md_cell, _md_table, render_macro_markdown
from engine.macro_pdf import MacroReportPDF, render_macro_pdf, safe
from engine.s3_archive import (
    _load_local_index_obj,
    _local_dir,
    _s3_get_json,
    _s3_head_or_get_meta,
    _s3_put_bytes,
    _s3_put_json,
)

IST = ZoneInfo("Asia/Kolkata")

__all__ = [
    "IST",
    "MacroReportPDF",
    "_derive_scans_meta",
    "_md_cell",
    "_md_table",
    "compile_macro_data",
    "describe_regime_why",
    "describe_sector_why",
    "generate_and_save_macro_report",
    "make_macro_filenames",
    "render_macro_markdown",
    "render_macro_pdf",
    "safe",
    "time_bucket",
]


def _load_json_file(path: Path) -> dict | None:
    if path.exists():
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(obj, dict):
                return obj
        except Exception:
            pass
    return None


def _load_day_inputs(
    cfg,
    day: str,
    cache_dir: Path | None = None,
) -> tuple[list[dict], list[dict], list[dict]]:
    """Load Micro scan docs, INDEX scans list, and ACTIVITY items from cache/local/S3."""
    ldir = _local_dir(cfg, day)
    cdir = (cache_dir / day) if cache_dir else None

    idx_obj = _load_json_file(cdir / "INDEX.json") if cdir else None
    if idx_obj is None:
        s3_idx, _ = _s3_get_json(cfg, f"scans/{day}/INDEX.json")
        if isinstance(s3_idx, dict):
            idx_obj = s3_idx
    if idx_obj is None:
        idx_obj = _load_local_index_obj(ldir / "INDEX.json")

    scans_meta = sorted(idx_obj.get("scans", []) if isinstance(idx_obj, dict) else [], key=lambda x: x.get("bar_time", ""))

    docs: list[dict] = []
    for m in scans_meta:
        sf = m.get("scan_file")
        if not sf:
            continue
        doc = _load_json_file(cdir / sf) if cdir else None
        if doc is None:
            doc = _load_json_file(ldir / sf)
        if doc is None:
            doc, _ = _s3_get_json(cfg, f"scans/{day}/{sf}")
        if isinstance(doc, dict):
            docs.append(doc)

    # Also fallback to scanning local JSONs if INDEX.json was absent
    if not docs:
        for p in sorted(ldir.glob("*_Scan_*.json")):
            doc = _load_json_file(p)
            if doc:
                docs.append(doc)

    act_obj = _load_json_file(cdir / "ACTIVITY.json") if cdir else None
    if act_obj is None:
        act_obj, _ = _s3_get_json(cfg, f"scans/{day}/ACTIVITY.json")
    act_items = act_obj.get("items", []) if isinstance(act_obj, dict) else []
    return docs, scans_meta, act_items


def _update_macro_index(
    cfg,
    day: str,
    ldir: Path,
    cache_dir: Path | None,
    data: dict[str, Any],
    md_s3_key: str,
    pdf_s3_key: str,
    md_bytes: bytes,
    pdf_bytes: bytes,
    ok_md: bool,
    ok_pdf: bool,
) -> tuple[bool, str]:
    """Register generated Macro .md/.pdf artifacts in local and S3 INDEX.json."""
    idx_path = ldir / "INDEX.json"
    s3_idx, _ = _s3_get_json(cfg, f"scans/{day}/INDEX.json")
    prev_idx = s3_idx if isinstance(s3_idx, dict) else _load_local_index_obj(idx_path)
    if (not prev_idx or not prev_idx.get("scans")) and cache_dir:
        cached_idx = _load_json_file(Path(cache_dir) / day / "INDEX.json")
        if cached_idx:
            prev_idx = cached_idx

    scans_list = prev_idx.get("scans", []) if isinstance(prev_idx.get("scans"), list) else []
    if not scans_list:
        scans_list = list(reversed(data["scans_meta"]))

    macro_entry = {
        "base_name": data["base_name"],
        "md_file": data["md_file"],
        "pdf_file": data["pdf_file"],
        "md_s3_key": md_s3_key,
        "pdf_s3_key": pdf_s3_key,
        "md_size_bytes": len(md_bytes),
        "pdf_size_bytes": len(pdf_bytes),
        "pdf_pages": data.get("pdf_pages", 0),
        "ok_md_s3": ok_md,
        "ok_pdf_s3": ok_pdf,
        "start_time": data["start_hhmm"],
        "end_time": data["end_hhmm"],
        "scans_count": data["scan_count"],
        "signals_count": data["sig_count"],
        "passed_count": data["pass_count"],
        "generated_at": datetime.now(IST).isoformat(),
    }

    existing_macros = prev_idx.get("macro_reports", []) if isinstance(prev_idx.get("macro_reports"), list) else []
    deduped = [macro_entry] + [
        m for m in existing_macros
        if isinstance(m, dict) and m.get("base_name") != macro_entry["base_name"]
    ]
    idx_obj = {
        "day": day,
        "bucket": cfg.s3_bucket,
        "region": cfg.s3_region,
        "scans": scans_list,
        "macro_report": macro_entry,
        "macro_reports": deduped,
    }
    idx_path.write_text(json.dumps(idx_obj, ensure_ascii=False), encoding="utf-8")
    return _s3_put_json(cfg, f"scans/{day}/INDEX.json", idx_obj)


def generate_and_save_macro_report(
    cfg,
    day: str,
    docs: list[dict] | None = None,
    activity_items: list[dict] | None = None,
    cache_dir: Path | None = None,
    extra_out_dir: Path | None = None,
    cross_day_note: str = "",
) -> dict[str, Any]:
    """Compile Dry-Run data, render .md + .pdf, save locally + upload to S3, and update INDEX.json."""
    index_scans: list[dict] | None = None
    if docs is None:
        docs, index_scans, fetched_act = _load_day_inputs(cfg, day, cache_dir=cache_dir)
        if activity_items is None:
            activity_items = fetched_act
    elif activity_items is None:
        _, _, activity_items = _load_day_inputs(cfg, day, cache_dir=cache_dir)

    if not docs:
        return {"ok": False, "day": day, "error": f"No scan documents found for {day}"}

    data = compile_macro_data(
        day=day,
        docs=docs,
        activity_items=activity_items,
        bucket=cfg.s3_bucket or os.getenv("S3_BUCKET_NAME", ""),
        region=cfg.s3_region or "ap-south-2",
        cross_day_note=cross_day_note,
        index_scans=index_scans,
    )

    md_bytes = render_macro_markdown(data).encode("utf-8")
    pdf_bytes = render_macro_pdf(data)

    md_file, pdf_file = data["md_file"], data["pdf_file"]
    ldir = _local_dir(cfg, day)
    local_md_path, local_pdf_path = ldir / md_file, ldir / pdf_file
    local_md_path.write_bytes(md_bytes)
    local_pdf_path.write_bytes(pdf_bytes)

    if extra_out_dir is not None:
        edir = Path(extra_out_dir)
        edir.mkdir(parents=True, exist_ok=True)
        (edir / md_file).write_bytes(md_bytes)
        (edir / pdf_file).write_bytes(pdf_bytes)

    md_s3_key, pdf_s3_key = f"scans/{day}/{md_file}", f"scans/{day}/{pdf_file}"
    ok_md, msg_md = _s3_put_bytes(cfg, md_s3_key, md_bytes, content_type="text/markdown; charset=utf-8", timeout=25)
    ok_pdf, msg_pdf = _s3_put_bytes(cfg, pdf_s3_key, pdf_bytes, content_type="application/pdf", timeout=30)
    ok_idx, msg_idx = _update_macro_index(
        cfg, day, ldir, cache_dir, data, md_s3_key, pdf_s3_key, md_bytes, pdf_bytes, ok_md, ok_pdf,
    )

    return {
        "ok": ok_md and ok_pdf,
        "day": day,
        "base_name": data["base_name"],
        "md_file": md_file,
        "pdf_file": pdf_file,
        "md_s3_key": md_s3_key,
        "pdf_s3_key": pdf_s3_key,
        "ok_md": ok_md,
        "msg_md": msg_md,
        "ok_pdf": ok_pdf,
        "msg_pdf": msg_pdf,
        "ok_index": ok_idx,
        "msg_index": msg_idx,
        "md_size_bytes": len(md_bytes),
        "pdf_size_bytes": len(pdf_bytes),
        "pdf_pages": data.get("pdf_pages", 0),
        "local_md_path": str(local_md_path),
        "local_pdf_path": str(local_pdf_path),
    }


def _main():
    from engine.config import load_config

    parser = argparse.ArgumentParser(description="Generate & upload Macro Dry-Run reports (.md + .pdf) to AWS S3.")
    parser.add_argument("--days", nargs="+", default=["2026-11-13", "2026-11-11"], help="Dates (YYYY-MM-DD) to process.")
    parser.add_argument("--cache-dir", type=Path, default=None, help="Optional cached Micro JSON folder.")
    parser.add_argument("--out-dir", type=Path, default=None, help="Optional extra folder to copy .md and .pdf outputs.")
    parser.add_argument("--verify", action="store_true", help="Verify uploaded S3 objects via HEAD and INDEX.json GET.")
    args = parser.parse_args()

    cfg = load_config()
    cross_notes = {
        "2026-11-13": "2026-11-11 (22 scans, 56 signals, 1 WOULD TRADE: 12:05 BHARATFORG LONG) bhi separate Giant Macro PDF + MD me compiled hai.",
        "2026-11-11": "2026-11-13 (52 scans, 101 signals, 0 WOULD TRADE) bhi separate Giant Macro PDF + MD me compiled hai.",
    }

    for day in args.days:
        res = generate_and_save_macro_report(
            cfg,
            day=day,
            cache_dir=args.cache_dir,
            extra_out_dir=args.out_dir,
            cross_day_note=cross_notes.get(day, ""),
        )
        print(json.dumps(res, indent=2))
        if args.verify and res.get("ok"):
            h_md = _s3_head_or_get_meta(cfg, res["md_s3_key"])
            h_pdf = _s3_head_or_get_meta(cfg, res["pdf_s3_key"])
            idx_doc, idx_msg = _s3_get_json(cfg, f"scans/{day}/INDEX.json")
            macro_meta = (idx_doc or {}).get("macro_report")
            print(f"[VERIFY {day}] HEAD MD:  {h_md}")
            print(f"[VERIFY {day}] HEAD PDF: {h_pdf}")
            print(f"[VERIFY {day}] S3 INDEX macro_report ({idx_msg}): {json.dumps(macro_meta)}")


if __name__ == "__main__":
    _main()

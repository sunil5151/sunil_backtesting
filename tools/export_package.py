"""Export any standalone package from sunil_backtesting into an isolated folder."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import shutil
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
PACKAGES_DIR = REPO_ROOT / "packages"
SHARED_DATA_DIR = REPO_ROOT / "shared_data"

IGNORE_NAMES = {
    "__pycache__",
    ".pytest_cache",
    ".specstory",
    ".vscode",
    ".env",
    "config.yaml",
    "scan_archive",
    "quant_context",
    "_staging",
    "logs",
}
IGNORE_SUFFIXES = {".pyc", ".pyo", ".db", ".db-wal", ".db-shm", ".log"}


@dataclass(frozen=True)
class PackageSpec:
    name: str
    description: str
    shared_files: tuple[str, ...]
    env_vars: tuple[tuple[str, str], ...]


PACKAGE_SPECS: dict[str, PackageSpec] = {
    "groww_research": PackageSpec(
        name="groww_research",
        description="Read-only Groww Trading API v1 client, CLI, and Stdio MCP server.",
        shared_files=(),
        env_vars=(
            ("GROWW_API_KEY", "your_groww_api_key_here"),
            ("GROWW_ACCESS_SECRET", "your_groww_access_secret_here"),
            ("GROWW_TOTP_SECRET", ""),
            ("GROWW_ACCESS_TOKEN", ""),
        ),
    ),
    "market_intel_db": PackageSpec(
        name="market_intel_db",
        description="2-year NSE & Global Market Intelligence Google Sheets ETL, validator & HTML dashboard.",
        shared_files=(),
        env_vars=(
            ("FRED_API_KEY", "your_fred_api_key_here"),
            ("MARKET_INTEL_SPREADSHEET_ID", "your_google_spreadsheet_id_here"),
            ("MARKET_INTEL_STAGING_DIR", ""),
        ),
    ),
    "market_sentiment": PackageSpec(
        name="market_sentiment",
        description="22-module Market Sentiment pipeline with 60-day S3 RAM cache and AWS CodeBuild support.",
        shared_files=("nifty100_isin_map.csv",),
        env_vars=(
            ("OPENROUTER_API_KEY", "your_openrouter_api_key_here"),
            ("FRED_API_KEY", "your_fred_api_key_here"),
            ("GROWW_API_KEY", "your_groww_api_key_here"),
            ("GROWW_ACCESS_SECRET", "your_groww_access_secret_here"),
            ("S3_BUCKET_NAME", "your_s3_bucket_name"),
            ("S3_REGION", "ap-south-2"),
            ("AWS_ACCESS_KEY_ID", "your_aws_access_key_id"),
            ("AWS_SECRET_ACCESS_KEY", "your_aws_secret_access_key"),
        ),
    ),
    "intraday_engine": PackageSpec(
        name="intraday_engine",
        description="Paper/Analyze-mode NSE intraday trading engine, Strategy Socket, and 3-tier quant context.",
        shared_files=("nifty100_isin_map.csv",),
        env_vars=(
            ("OPENALGO_API_KEY", "your_openalgo_api_key_here"),
            ("OPENALGO_HOST", "http://127.0.0.1:5000"),
            ("WEBSOCKET_URL", "ws://127.0.0.1:8765"),
            ("OPENROUTER_API_KEY", "your_openrouter_api_key_here"),
            ("OPENROUTER_MODEL", "GLM 5.3 Flash"),
            ("S3_BUCKET_NAME", "your_s3_bucket_name"),
            ("S3_REGION", "ap-south-2"),
            ("AWS_ACCESS_KEY_ID", "your_aws_access_key_id"),
            ("AWS_SECRET_ACCESS_KEY", "your_aws_secret_access_key"),
        ),
    ),
}


def _should_skip(path: Path) -> bool:
    if path.name in IGNORE_NAMES:
        return True
    if path.suffix.lower() in IGNORE_SUFFIXES:
        return True
    if path.name.startswith("engine.db"):
        return True
    return False


def _copy_tree_filtered(src: Path, dst: Path) -> int:
    copied = 0
    for item in src.rglob("*"):
        rel = item.relative_to(src)
        if any(_should_skip(part_path) for part_path in [item, *item.parents]):
            continue
        if any(part in IGNORE_NAMES for part in rel.parts):
            continue
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)
        copied += 1
    return copied


def export_package(package_name: str, out_dir: Path, overwrite: bool = False) -> dict[str, object]:
    """Export one standalone package with its requirements, shared data, and trimmed .env.example."""
    if package_name not in PACKAGE_SPECS:
        raise ValueError(f"Unknown package '{package_name}'. Available: {', '.join(sorted(PACKAGE_SPECS))}")

    spec = PACKAGE_SPECS[package_name]
    src_pkg = PACKAGES_DIR / spec.name
    if not src_pkg.is_dir():
        raise FileNotFoundError(f"Source package directory missing: {src_pkg}")

    out_dir = out_dir.resolve()
    dst_pkg = out_dir / spec.name
    if dst_pkg.exists() and not overwrite:
        raise FileExistsError(f"Destination already exists (pass --overwrite): {dst_pkg}")
    if dst_pkg.exists() and overwrite:
        shutil.rmtree(dst_pkg)

    out_dir.mkdir(parents=True, exist_ok=True)
    files_copied = _copy_tree_filtered(src_pkg, dst_pkg)

    # Copy top-level README.md and requirements.txt next to package for clean standalone setup
    for meta_name in ("README.md", "requirements.txt"):
        meta_src = src_pkg / meta_name
        if meta_src.exists():
            shutil.copy2(meta_src, out_dir / f"{spec.name}_{meta_name}" if (out_dir / meta_name).exists() else out_dir / meta_name)

    shared_copied: list[str] = []
    if spec.shared_files:
        dst_shared = out_dir / "shared_data"
        dst_shared.mkdir(parents=True, exist_ok=True)
        for fname in spec.shared_files:
            sfile = SHARED_DATA_DIR / fname
            if not sfile.exists():
                raise FileNotFoundError(f"Missing shared data file: {sfile}")
            shutil.copy2(sfile, dst_shared / fname)
            shared_copied.append(fname)

    env_lines = [
        f"# Standalone .env template for {spec.name}",
        "# Copy to .env and fill in credentials. Never commit .env.",
        "",
        *[f"{k}={v}" for k, v in spec.env_vars],
        "",
    ]
    (out_dir / ".env.example").write_text("\n".join(env_lines), encoding="utf-8")

    return {
        "package": spec.name,
        "out_dir": str(out_dir),
        "package_dir": str(dst_pkg),
        "files_copied": files_copied,
        "shared_files": shared_copied,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export a standalone package from sunil_backtesting")
    parser.add_argument("package", nargs="?", help="Package name to export")
    parser.add_argument("--out", help="Destination directory for standalone export")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing exported package folder")
    parser.add_argument("--list", action="store_true", help="List available exportable packages")
    args = parser.parse_args(argv)

    if args.list or not args.package:
        for spec in PACKAGE_SPECS.values():
            print(f"{spec.name:18s} - {spec.description}")
        return 0 if args.list else 1

    if not args.out:
        print("ERROR: --out <dest_dir> is required when exporting a package.", file=sys.stderr)
        return 1

    result = export_package(args.package, Path(args.out), overwrite=args.overwrite)
    print(
        f"Exported '{result['package']}' -> {result['package_dir']} "
        f"({result['files_copied']} files, shared={result['shared_files']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

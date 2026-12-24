"""Run from the repository root with python -B -m poc."""
import argparse
import json
import sys
from pathlib import Path

from .describe import describe
from .ingest import load, require
from .search import search
from .storage import export_metadata, metadata, replay


def run(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "describe", "search", "replay", "manifest", "export", "handoff"):
        cmd = commands.add_parser(name)
        cmd.add_argument("--fixture", choices=("chapter9", "worksheet"), default="chapter9")
        cmd.add_argument("--lang", choices=("vi", "en"), default="vi")
        if name in ("describe", "search"):
            cmd.add_argument("--hide-speed", action="store_true")
        if name in ("describe", "replay"):
            cmd.add_argument("--scene", required=True)
        if name == "search":
            cmd.add_argument("--query", required=True)
            cmd.add_argument("--top-k", type=int, default=3)
        if name == "export":
            cmd.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    rows, channel = load(args.fixture, args.lang)
    if getattr(args, "hide_speed", False):
        channel = None
    if args.command == "validate":
        return {"schema": "0.4", "fixture": args.fixture, "scenes": [r["scene_id"] for r in rows],
                "channel": channel and channel["source_id"]}
    if args.command == "manifest":
        return rows
    if args.command == "export":
        require(args.out.suffix == ".parquet", "Use a new .parquet path")
        export_metadata(rows, args.out)
        return {"file": str(args.out), "rows": len(rows)}
    if args.command == "handoff":
        # No real or training-approved data is present in either fixture.
        return {"schema": "0.4", "fixture": args.fixture, "language": args.lang,
                "training": [], "reason": "synthetic_development_only",
                "testing": [dict(metadata(r), scenario_groups=r["scenario_groups"]) for r in rows]}
    if args.command == "search":
        return search(rows, channel, args.query, args.top_k, args.lang)
    result = replay(rows, args.scene)
    row = next(r for r in rows if r["scene_id"] == args.scene)
    if args.command == "replay":
        return dict(result, timeline=row["frames"], events=row["observation"]["event_intervals"])
    return describe(row, channel, args.lang)


if __name__ == "__main__":
    try:
        print(json.dumps(run(sys.argv[1:]), ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError, ImportError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)

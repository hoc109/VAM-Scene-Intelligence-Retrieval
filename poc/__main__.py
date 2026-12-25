"""Run from the repository root with python -B -m poc."""
import argparse
import json
import sys
from pathlib import Path

from .describe import describe
from .ingest import load, load_bundle, load_local_scenes, read, registry, require
from .scenarios import classify
from .search import search
from .storage import export_metadata, metadata, replay, select_segment, split_manifest


def run(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("registry")
    for name in ("review", "evaluate"):
        cmd = commands.add_parser(name)
        cmd.add_argument("--out", type=Path, help="Save a new UTF-8 JSON file")
        cmd.add_argument("--top-k", type=int, choices=(1, 3, 5), default=3)
        cmd.add_argument("--hide-speed", action="store_true")
        if name == "evaluate":
            cmd.add_argument("--review", type=Path)
            cmd.add_argument("--raw", action="store_true")
    for name in ("validate", "describe", "search", "replay", "manifest", "splits", "export", "handoff"):
        cmd = commands.add_parser(name)
        source = cmd.add_mutually_exclusive_group()
        source.add_argument("--fixture", choices=("chapter9", "worksheet", "day01"))
        if name != "handoff":
            source.add_argument("--bundle", type=Path, help="Local D1 JSON with scope and access declaration")
        if name in ("validate", "describe", "replay", "search"):
            source.add_argument("--approved-local-scenes", type=Path,
                                help="Use an authorized local D1 list for development only")
        cmd.add_argument("--lang", choices=("vi", "en"), default="vi")
        if name in ("describe", "search"):
            cmd.add_argument("--hide-speed", action="store_true")
        if name in ("describe", "replay"):
            cmd.add_argument("--scene", required=True)
            cmd.add_argument("--sensor")
            cmd.add_argument("--segment")
        if name == "search":
            cmd.add_argument("--clip-dir", type=Path, help="Local quantized CLIP files for day01")
            cmd.add_argument("--query", required=True)
            cmd.add_argument("--top-k", type=int, default=3)
        if name == "export":
            cmd.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "registry":
        return registry()
    if args.command in ("review", "evaluate"):
        if args.command == "review":
            from .development import collect
            result = collect(args.top_k, args.hide_speed)
        else:
            from .evaluation import evaluate
            result = evaluate(args.top_k, args.hide_speed, read(args.review) if args.review else None, args.raw)
        if args.out is None:
            return result
        require(args.out.suffix.lower() == ".json", "Use a new .json path")
        data = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
        with args.out.open("x", encoding="utf-8") as output:
            output.write(data + "\n")
        return {"file": str(args.out), "scope": result["scope"]}
    local_path = getattr(args, "approved_local_scenes", None)
    if local_path is not None:
        rows, channel, split = load_local_scenes(local_path)
    elif getattr(args, "bundle", None) is not None:
        rows, channel, split = load_bundle(args.bundle)
    else:
        args.fixture = args.fixture or "chapter9"
        rows, channel = load(args.fixture, args.lang)
        split = "dev"
    if getattr(args, "hide_speed", False):
        channel = None
    if args.command == "validate" and local_path is not None:
        from collections import Counter
        return {"schema": "0.4", "split": split, "records": len(rows),
                "sources": dict(Counter(r["dataset_id"] for r in rows)),
                "time_basis": dict(Counter(r.get("time_basis", "scene_relative") for r in rows))}
    if args.command == "validate":
        return {"schema": "0.4", "fixture": args.fixture, "split": split,
                "dataset": rows[0]["dataset_id"], "scenes": [r["scene_id"] for r in rows],
                "channel": channel and channel["source_id"]}
    if args.command == "manifest":
        return rows
    if args.command == "splits":
        return split_manifest({split: rows})
    if args.command == "export":
        require(args.out.suffix == ".parquet", "Use a new .parquet path")
        export_metadata(rows, args.out)
        return {"file": str(args.out), "rows": len(rows)}
    if args.command == "handoff":
        # No fixture has been approved for training.
        return {"schema": "0.4", "fixture": args.fixture, "language": args.lang,
                "training": [], "reason": "synthetic_development_only",
                "testing": [dict(metadata(r), scenario_groups=classify(r)) for r in rows]}
    if args.command == "search":
        require(args.clip_dir is None or args.fixture == "day01", "Only day01 includes PNG frames")
        return search(rows, channel, args.query, args.top_k, args.lang, clip_dir=args.clip_dir)
    row = select_segment(rows, args.scene, args.sensor, args.segment)
    if args.command == "replay":
        result = replay([row], args.scene)
        return dict(result, timeline=row["frames"], events=row["observation"]["event_intervals"])
    return describe(row, channel, args.lang)


if __name__ == "__main__":
    try:
        print(json.dumps(run(sys.argv[1:]), ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError, ImportError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)

"""Local evidence lookup and optional metadata export for synthetic scenes."""
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory

from .day01 import VERSION, paths
from .ingest import KEY, TEAM, check_split, interval, key, require
from .scenarios import classify


def select_segment(rows, scene_id, sensor_id=None, segment_id=None):
    matches = [r for r in rows if r["scene_id"] == scene_id
               and (sensor_id is None or r["sensor_id"] == sensor_id)
               and (segment_id is None or r["segment_id"] == segment_id)]
    require(len(matches) == 1, "Scene missing or ambiguous, check sensor and segment")
    return matches[0]


def replay(rows, scene_id, sensor_id=None, segment_id=None):
    row = select_segment(rows, scene_id, sensor_id, segment_id)
    preview = next((f for f in row["frames"] if f["frame_idx"] == row["representative_frame_idx"]), None)
    require(preview is not None and row["start_us"] <= preview["timestamp_us"] < row["end_us"],
            "Invalid preview")
    result = {**{k: row[k] for k in KEY}, "playback_us": list(interval(row)), "preview": preview,
              "media_status": "timeline_only", "is_synthetic": row["is_synthetic"]}
    if row["dataset_id"] == "synthetic" and row["dataset_version"] == VERSION:
        image = paths(row)[preview["frame_idx"]]
        result.update(media_status="local_frame", preview_path=image.relative_to(TEAM.parent).as_posix())
    return result


def split_manifest(partitions):
    roots, seen, segments = {}, set(), []
    for split, rows in partitions.items():
        check_split(split, rows)
        for row in rows:
            root = row["dataset_id"], row["scene_id"]
            require(roots.setdefault(root, split) == split, "Scene crosses splits")
            require(key(row) not in seen, "Duplicate segment key")
            seen.add(key(row))
            segments.append(dict(metadata(row), split=split, scenario_groups=classify(row)))
    return dict(manifest_version="1", root_count=len(roots), segments=segments)


def metadata(row):
    fields = (*KEY, "schema_version", "is_synthetic", "start_us", "end_us", "representative_frame_idx")
    return {k: row[k] for k in fields}


def export_metadata(rows, path):
    import duckdb
    require(bool(rows), "Empty export")
    fields = list(metadata(rows[0]))
    with duckdb.connect(":memory:") as db:
        db.execute("CREATE TABLE segments (dataset_id VARCHAR, dataset_version VARCHAR, scene_id VARCHAR,"
                   "sensor_id VARCHAR, segment_id VARCHAR, schema_version VARCHAR, is_synthetic BOOLEAN,"
                   "start_us BIGINT, end_us BIGINT, representative_frame_idx BIGINT)")
        db.executemany("INSERT INTO segments VALUES (" + ",".join("?" for _ in fields) + ")",
                       [list(metadata(row).values()) for row in rows])
        with TemporaryDirectory() as tmp:
            draft = Path(tmp) / "segments.parquet"
            db.table("segments").write_parquet(str(draft))
            with draft.open("rb") as source, path.open("xb") as output:
                copyfileobj(source, output)

"""Local evidence lookup and optional metadata export for synthetic scenes."""
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory

from .ingest import KEY, interval, require


def replay(rows, scene_id, sensor_id=None, segment_id=None):
    matches = [r for r in rows if r["scene_id"] == scene_id
               and (sensor_id is None or r["sensor_id"] == sensor_id)
               and (segment_id is None or r["segment_id"] == segment_id)]
    require(len(matches) == 1, "Scene missing or ambiguous, check sensor and segment")
    row = matches[0]
    preview = next((f for f in row["frames"] if f["frame_idx"] == row["representative_frame_idx"]), None)
    require(preview is not None and row["start_us"] <= preview["timestamp_us"] < row["end_us"],
            "Invalid preview")
    return {**{k: row[k] for k in KEY}, "playback_us": list(interval(row)), "preview": preview,
            "media_status": "timeline_only", "is_synthetic": row["is_synthetic"]}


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

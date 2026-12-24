"""Separate, manually annotated adapter for the two four-frame Day 1 drawings."""
from .ingest import TEAM, interval, read, require

BASE = TEAM / "samples" / "day01"
VERSION = "t4-day01-synthetic-v1"


def paths(row):
    require(row["dataset_id"] == "synthetic" and row["dataset_version"] == VERSION
            and row["sensor_id"] == "SIM_FIXED" and row["segment_id"] in ("A", "B"),
            "No Day 1 images for this key")
    stem = {"A": "001", "B": "002"}[row["segment_id"]]
    require(row["scene_id"] == "t4_sim_" + stem, "Mismatched Day 1 scene")
    return [BASE / "frames" / f"{stem}_{i:02d}.png" for i in range(4)]


def adapt_day01():
    rows = []
    for source in read(BASE / "segments.json"):
        row = dict(source, dataset_id="synthetic")
        images = paths(row)
        require(interval(row) == (0, 4000000) and row["is_synthetic"] is True
                and row["representative_frame_id"] == "f02" and len(row["frames"]) == 4,
                "Recheck Day 1 annotation against source")
        frames = []
        for i, (image, frame) in enumerate(zip(images, row["frames"], strict=True)):
            require(image.is_file() and image == BASE / frame["path"] and frame["frame_id"] == f"f{i:02d}"
                    and frame["timestamp_us"] == i * 1000000, "Missing or shifted Day 1 frame")
            frames.append(dict(frame_id=frame["frame_id"], frame_idx=i, timestamp_us=frame["timestamp_us"]))

        def evidence(indices):
            return dict(evidence_status="supported", provenance=dict(
                source_type="manual", ref=source["scene_id"], frame_indices=indices))

        def event(label, start, end, actor="p1"):
            span = dict(start_us=start * 1000000, end_us=end * 1000000)
            return dict(event_id=label, label=label, actor_id=actor, target_id=None,
                        start_us=span["start_us"] if start else None,
                        end_us=span["end_us"] if end < 4 else None,
                        tracklet_ids=["p1-t1"] if actor else [], observed_intervals=[span],
                        gap_intervals=[], **evidence(list(range(start, end))))

        # The scripted state at each whole second holds for its one-second display bin.
        events = [event("standing_by_crosswalk", 0, 4)]
        if source["segment_id"] == "A":
            events = [event("standing_by_crosswalk", 0, 1), event("crossing_on_crosswalk", 1, 4)]
        obs = dict(observation_text=row.pop("caption"), event_intervals=events,
                   objects=[dict(agent_id="p1", label="pedestrian", **evidence([0, 1, 2, 3]))],
                   traffic_control=[event("crosswalk", 0, 4, None)], agent_interaction=[], traffic_conditions=[],
                   ego=dict(event_id="ego-motion", ego_motion_available=False, ego_behavior=None,
                            start_us=None, end_us=None, evidence_status="unknown",
                            provenance=dict(source_type="missing", ref="no-motion-channel", frame_indices=[2])))
        row.pop("representative_frame_id")
        rows.append(dict(row, schema_version="0.4", frames=frames, representative_frame_idx=2,
                         observation=obs, recommended_ego_action=None, rare_tag=None,
                         scenario_groups=["normal"], challenge_reasons=[]))
    require([r["segment_id"] for r in rows] == ["A", "B"], "Unexpected Day 1 scope")
    return rows

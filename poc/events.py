"""Time and source checks for the synthetic examples, not calibrated sensor thresholds."""
from .ingest import interval, validate_channel


def covered(event, start, end):
    if any(a < end and b > start for a, b in map(interval, event["gap_intervals"])):
        return False
    cursor = start
    for a, b in map(interval, event["observed_intervals"]):
        if a > cursor:
            break
        cursor = max(cursor, b)
    return cursor >= end


def supported(item):
    return item["evidence_status"] == "supported" and item["provenance"]["source_type"] != "missing"


def observable(event):
    """Check the observed portion only, without inventing censored boundaries."""
    if not event or not supported(event) or not event["observed_intervals"]:
        return False
    start, end = interval(event)
    spans = event["observed_intervals"]
    return covered(event, spans[0]["start_us"] if start is None else start,
                   spans[-1]["end_us"] if end is None else end)


def precedes(first, second):
    if (not observable(first) or not observable(second) or not first["actor_id"]
            or first["actor_id"] != second["actor_id"]
            or first["end_us"] is None or second["start_us"] is None):
        return None
    return first["end_us"] <= second["start_us"]


def ordered_pairs(obs):
    actors = {o["agent_id"] for o in obs["objects"] if supported(o)} | {"ego"}
    events = [e for e in obs["event_intervals"] if e["actor_id"] in actors and observable(e)]
    return [(a, b) for a in events for b in events if a is not b and precedes(a, b)]


def motion(row, channel):
    ego = row["observation"]["ego"]
    source = ego["provenance"]
    if (not channel or not row["is_synthetic"] or row["dataset_id"] != "synthetic"
            or (row["dataset_version"], row["scene_id"], source["ref"]) != ("fixture-v1", "S-C", "sim-speed-01")
            or not ego["ego_motion_available"] or source["source_type"] != "telemetry"
            or channel.get("source_id") != source["ref"]
            or any(row[k] != channel.get(k) for k in ("dataset_id", "dataset_version", "scene_id"))
            or None in interval(ego)):
        return None
    validate_channel(channel)
    if ([(s["sample_idx"], s["timestamp_us"]) for s in channel["samples"]]
            != [(i, i * 1000000) for i in range(5)]):
        return None
    times = {f["frame_idx"]: f["timestamp_us"] for f in row["frames"]}
    if ([times.get(i) for i in source["frame_indices"]] != [2000000, 3000000]
            or interval(ego) != (2000000, 4000000)):
        return None
    start, end = interval(ego)
    speeds = [s["speed_mps"] for s in channel["samples"] if start <= s["timestamp_us"] <= end]
    if len(set(speeds)) == 1:
        return "steady_speed"
    if (speeds[0] - speeds[-1] >= 1 and
            all(a > b for a, b in zip(speeds, speeds[1:]))):
        return "decelerating"
    return None

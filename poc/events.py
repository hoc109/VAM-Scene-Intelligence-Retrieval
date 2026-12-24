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


def motion(row, channel):
    ego = row["observation"]["ego"]
    source = ego["provenance"]
    if (not channel or not ego["ego_motion_available"] or source["source_type"] != "telemetry"
            or channel.get("source_id") != source["ref"]
            or any(row[k] != channel.get(k) for k in ("dataset_id", "dataset_version", "scene_id"))
            or None in interval(ego)):
        return None
    validate_channel(channel)
    start, end = interval(ego)
    samples = {s["timestamp_us"]: s["speed_mps"] for s in channel["samples"]
               if start <= s["timestamp_us"] <= end}
    # The fixture provides a complete 1 Hz signal, including both boundaries.
    if not samples or list(samples) != list(range(start, end + 1, 1000000)) or end not in samples:
        return None
    speeds = list(samples.values())
    if len(set(speeds)) == 1:
        return "steady_speed"
    if (speeds[0] - speeds[-1] >= 1 and
            all(a > b for a, b in zip(speeds, speeds[1:]))):
        return "decelerating"
    return None

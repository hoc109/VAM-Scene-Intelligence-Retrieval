"""Phép thử quy tắc ở Chương 10. Đầu vào là ý định có cấu trúc, không phân tích câu tự do."""
import math
from itertools import combinations

CROSS = "crossing_on_crosswalk"
STAND = "standing_by_crosswalk"
YES, NO, UNKNOWN = "supported", "contradicted", "unknown"


def known(fact):
    return (fact["evidence_status"] == YES and fact["start_us"] is not None
            and fact["end_us"] is not None)


def ordered(facts, first, second):
    pairs = [(a, b) for a in facts for b in facts
             if a["label"] == first and b["label"] == second
             and a["actor_id"] == b["actor_id"] and known(a) and known(b)]
    if not pairs:
        return UNKNOWN
    return YES if any(a["end_us"] <= b["start_us"] for a, b in pairs) else NO


def throughout(fact, lo, hi):
    if fact["evidence_status"] != YES:
        return fact["evidence_status"]
    # Giữ biên bị cắt của worksheet khi quan sát phủ trọn cửa sổ như Q4.
    if ("start_bounds_us" in fact or "end_bounds_us" in fact
            or (fact["start_us"] is not None and fact["start_us"] > lo)
            or (fact["end_us"] is not None and fact["end_us"] < hi)):
        return UNKNOWN
    if any(g["start_us"] < hi and g["end_us"] > lo for g in fact["gap_intervals"]):
        return UNKNOWN
    edge = lo
    for part in sorted(fact["observed_intervals"], key=lambda p: p["start_us"]):
        if part["start_us"] > edge:
            return UNKNOWN
        edge = max(edge, part["end_us"])
    return YES if edge >= hi else UNKNOWN


def simultaneous(facts, pedestrians):
    """Chỉ so phần qua vạch thực sự quan sát được, giữ riêng các khoảng mất dấu."""
    spans = []
    for fact in facts:
        if fact["label"] != CROSS or not known(fact) or fact["actor_id"] not in pedestrians:
            continue
        for part in fact["observed_intervals"]:
            start = max(fact["start_us"], part["start_us"])
            end = min(fact["end_us"], part["end_us"])
            if start < end:
                spans.append((fact["actor_id"], start, end))
    return any(a != b and max(start_a, start_b) < min(end_a, end_b)
               for (a, start_a, end_a), (b, start_b, end_b) in combinations(spans, 2))


def speed_at_crossing(row, signal):
    """D10 chỉ dùng trên tín hiệu giả lập 1 Hz đồng bộ."""
    obs = row["observation"]
    ego = obs["ego"]
    if not signal or signal.get("unit") != "m/s" or signal.get("source_id") != ego["provenance"]["ref"]:
        return UNKNOWN
    if any(signal.get(k) != row[k] for k in ("dataset_id", "dataset_version", "scene_id")):
        return UNKNOWN
    a, b = ego["start_us"], ego["end_us"]
    if not row["is_synthetic"] or not known(ego) or b - a != 2000000:
        return UNKNOWN
    ped = {o["agent_id"] for o in obs["objects"] if o["label"] == "pedestrian"
           and o["evidence_status"] == YES}
    if not any(f["actor_id"] in ped and f["label"] == CROSS and known(f) and
               a <= f["start_us"] < b for f in obs["event_intervals"]):
        return UNKNOWN
    samples = signal.get("samples", [])
    if len(samples) != 5:
        return UNKNOWN
    speeds = {}
    for i, sample in enumerate(samples):
        t, idx, v = (sample.get(k) for k in ("timestamp_us", "sample_idx", "speed_mps"))
        if (type(idx) is not int or idx != i or type(t) is not int or t != 1000000*i
                or type(v) not in (int, float) or not math.isfinite(v) or v < 0):
            return UNKNOWN
        speeds[t] = v
    stamps = {f["frame_idx"]: f["timestamp_us"] for f in row["frames"]}
    ticks = [stamps.get(i) for i in ego["provenance"]["frame_indices"]] + [b]
    if ticks != [a, a+1000000, b] or any(t not in speeds for t in ticks):
        return UNKNOWN
    x, y, z = (speeds[t] for t in ticks)
    if x > y > z and x-z >= 1:
        return YES
    return NO if x == y == z else UNKNOWN


def judge(intent, row, signal=None):
    obs = row["observation"]
    facts = obs["event_intervals"]
    objects = {o["agent_id"]: o["label"] for o in obs["objects"] if o["evidence_status"] == YES}
    if row.get("time_basis") == "snapshot":
        return UNKNOWN
    if intent in ("D05", "D06"):
        labels = (STAND, CROSS) if intent == "D05" else (CROSS, STAND)
        return ordered([f for f in facts if objects.get(f["actor_id"]) == "pedestrian"], *labels)
    if intent == "D08":
        return ordered(facts, "emerge_from_occlusion", CROSS) if row["rare_tag"] else UNKNOWN
    if intent in ("D09", "D10"):
        return speed_at_crossing(row, signal)
    if intent == "D13":
        red = [f for f in obs["traffic_control"] if f["label"] == "red_light" and known(f)]
        if any(objects.get(f["target_id"]) == "motorcycle" for f in red):
            return YES
        return NO if red else UNKNOWN
    if intent == "REG-01":
        if any(f["label"] == STAND and objects.get(f["actor_id"]) == "pedestrian"
               and throughout(f, row["start_us"], row["end_us"]) == YES
               and not any(e["actor_id"] == f["actor_id"] and e["label"] == CROSS
                           and e["evidence_status"] == YES for e in facts) for f in facts):
            return YES
        return UNKNOWN
    if intent == "Q11":
        # Kiểm cả thứ tự lẫn mã vật. Không suy ra quan hệ giữa hai góc máy.
        drops = [f for f in facts if f["label"] == "fall_from_vehicle" and known(f)
                 and objects.get(f["actor_id"]) == "object" and objects.get(f["target_id"]) == "truck"]
        avoids = [f for f in facts if f["label"] == "avoid_object" and known(f)
                  and objects.get(f["actor_id"]) == "motorcycle"]
        if any(d["actor_id"] == v["target_id"] and d["end_us"] <= v["start_us"]
               for d in drops for v in avoids):
            return YES
        return UNKNOWN
    if intent == "E19":
        people = {i for i, k in objects.items() if k == "pedestrian"}
        return YES if simultaneous(facts, people) else UNKNOWN
    raise ValueError(f"Ý định chưa hỗ trợ trong phép thử: {intent}")


def probe(intent, rows, signal=None):
    checks = [] if intent == "D12" else [
        dict(candidate=r["scene_id"], verdict=judge(intent, r, signal)) for r in rows]
    hits = sorted({x["candidate"] for x in checks if x["verdict"] == YES})
    reason = "ok" if hits else "no_match"
    if not hits and any(x["verdict"] == UNKNOWN for x in checks):
        reason = "insufficient_evidence"
    if intent == "D12":
        reason = "clarification_needed"
    return dict(results=hits, reason_code=reason, scope=[r["scene_id"] for r in rows],
                candidates_considered=len(checks), candidate_checks=checks)

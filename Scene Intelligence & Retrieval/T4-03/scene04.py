"""Đọc bản ghi 0.4. Các kiểm tra liên kết ở đây bổ sung cho Draft 2020-12."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator

TEAM = Path(__file__).resolve().parents[1]
LAB = TEAM / "Nghien-cuu"
SCHEMA = LAB / "scene.schema.json"
CHANNELS = ("event_intervals", "agent_interaction", "traffic_conditions", "traffic_control")
EVENTS = dict(zip((f"E{i:02d}" for i in range(1, 11)), (
    "standing_by_crosswalk", "crossing_on_crosswalk", "reached_opposite_curb", "cut_in",
    "stop", "turns_green", "decelerating", "resume_motion", "fall_from_vehicle", "avoid_object"
)))


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def load(path):
    return json.loads(read(path))


def dump(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                          encoding="utf-8")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(items, message):
    seq = list(items)
    require(len(seq) == len(set(seq)), message)
    return set(seq)


def check_numbers(value, key=""):
    # JSON Schema chấp nhận 1.0 cho integer, tầng đọc chỉ nhận số nguyên thực sự.
    if isinstance(value, dict):
        for k, v in value.items():
            check_numbers(v, k)
    elif isinstance(value, list):
        for v in value:
            check_numbers(v, key)
    elif value is not None and (key.endswith("_us") or key in {
        "frame_idx", "representative_frame_idx", "frame_indices", "positive", "eligible"
    }):
        require(type(value) is int and value >= 0, f"{key} phải là số nguyên không âm")


def check_window(fact, lo, hi):
    def bounds(side):
        point = fact[side + "_us"]
        band = fact.get(side + "_bounds_us")
        if band is not None:
            a, b = band
            require(point is None and lo <= a < b <= hi, "Biên bất định sai")
            return a + 1, b
        if point is None:
            return lo, hi
        require(lo <= point <= hi, "Mốc sự kiện ngoài đoạn")
        return point, point

    first, _ = bounds("start")
    _, last = bounds("end")
    require(first < last, "Biên đảo hoặc khoảng rỗng")
    spans = []
    for kind in ("observed_intervals", "gap_intervals"):
        for item in fact.get(kind, []):
            a, b = item["start_us"], item["end_us"]
            require(lo <= a < b <= hi, "Khoảng con ngoài đoạn")
            if kind == "observed_intervals":
                require(first <= a < b <= last, "Quan sát ngoài sự kiện")
            spans.append((a, b))
    spans.sort()
    require(all(x[1] <= y[0] for x, y in zip(spans, spans[1:])), "Các khoảng chồng lấn")


def check_scene(row):
    check_numbers(row)
    frames = row["frames"]
    idx = unique((f["frame_idx"] for f in frames), "Trùng chỉ số khung")
    unique((f["frame_id"] for f in frames), "Trùng mã khung")
    require(row["representative_frame_idx"] in idx, "Thiếu khung đại diện")
    lo, hi = row["start_us"], row["end_us"]
    if row.get("time_basis") != "snapshot":
        require(lo < hi, "Đoạn rỗng hoặc đảo")
        last_i = last_t = -1
        for frame in frames:
            i, t = frame["frame_idx"], frame["timestamp_us"]
            require(i > last_i and last_t < t and lo <= t < hi, "Sai thứ tự hoặc mốc khung")
            last_i, last_t = i, t

    obs = row["observation"]
    objects = obs["objects"]
    ids = unique((o["agent_id"] for o in objects), "Trùng agent_id")
    require("ego" not in ids, "ego là mã dành riêng")
    ids.add("ego")
    facts = [f for channel in CHANNELS for f in obs[channel]]
    ego = obs["ego"]
    events = unique((f["event_id"] for f in facts + [ego]), "Trùng event_id")
    kinds = {o["agent_id"]: o["label"] for o in objects if o["evidence_status"] == "supported"}
    vehicles = {"car", "truck", "bus", "motorcycle", "bicycle", "other_vehicle", "trailer"}
    tracks = {}
    for f in objects + facts + [ego]:
        require(set(f["provenance"]["frame_indices"]) <= idx, "Tham chiếu khung lạ")
        if f["evidence_status"] != "unknown":
            require(f["provenance"]["source_type"] != "missing", "Thiếu nguồn")
    for f in facts:
        actor, target = f["actor_id"], f["target_id"]
        require({actor, target} <= ids | {None}, "Chủ thể hoặc đích lạ")
        require(actor is None or actor != target, "Tương tác tự trỏ")
        if f["evidence_status"] == "supported":
            if f["label"] == "fall_from_vehicle":
                require(kinds.get(actor) == "object" and kinds.get(target) in vehicles,
                        "E09 cần vật và xe nguồn đã xác nhận")
            elif f["label"] == "avoid_object":
                require(kinds.get(actor) in vehicles and kinds.get(target) == "object",
                        "E10 cần xe và vật được tránh đã xác nhận")
        for track in f["tracklet_ids"]:
            require(tracks.setdefault(track, actor) == actor, "Một tracklet có nhiều chủ thể")
        check_window(f, lo, hi)
    if ego["ego_motion_available"]:
        check_window(ego, lo, hi)
    advice = row["recommended_ego_action"]
    if advice:
        require(set(advice["reason_event_ids"]) <= events, "Đề xuất sai mã sự kiện")
        require(advice["condition"] not in obs["observation_text"], "Lẫn đề xuất trong quan sát")
    tag = row["rare_tag"]
    if tag:
        require(0 < tag["positive"] <= tag["eligible"] and
                tag["positive"] / tag["eligible"] < tag["threshold"], "Nhãn hiếm thiếu căn cứ")


def validate(rows, schema=None):
    require(isinstance(rows, list) and rows, "Cần danh sách cảnh khác rỗng")
    schema = load(SCHEMA) if schema is None else schema
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    segments, frames, by_id = set(), {}, {}
    for i, row in enumerate(rows):
        err = next(validator.iter_errors(row), None)
        if err:
            raise ValueError(f"[{i}] {err.json_path}: {err.message[:180]}")
        try:
            check_scene(row)
            stream = tuple(row[k] for k in ("dataset_id", "dataset_version", "scene_id", "sensor_id"))
            key = stream + (row["segment_id"],)
            require(key not in segments, "Trùng khóa đoạn")
            segments.add(key)
            for frame in row["frames"]:
                num, fid = frame["frame_idx"], frame["frame_id"]
                key = stream + (num,)
                require(frames.setdefault(key, frame) == frame, "Mâu thuẫn chỉ số giữa các đoạn")
                require(by_id.setdefault(stream + (fid,), num) == num, "Mâu thuẫn mã khung")
        except ValueError as e:
            raise ValueError(f"[{i}] {e}") from e


def new_scene(dataset, version, scene, sensor, segment, frames, caption, end=None):
    """Tín hiệu Ego phải được liên kết và kiểm trước khi gán hành vi."""
    mid = frames[len(frames) // 2]["frame_idx"]
    ego = dict(event_id="ego-0", ego_motion_available=False, ego_behavior=None,
               start_us=None, end_us=None, evidence_status="unknown",
               provenance=dict(source_type="missing", ref="no-aligned-ego", frame_indices=[mid]))
    obs = dict(observation_text=caption, objects=[], ego=ego, **{k: [] for k in CHANNELS})
    return dict(schema_version="0.4", taxonomy_version="0.4", language="vi",
                description_origin="rule", dataset_id=dataset, dataset_version=version,
                scene_id=scene, segment_id=segment, sensor_id=sensor, is_synthetic=dataset == "synthetic",
                time_basis="snapshot" if end is None else "scene_relative",
                start_us=frames[0]["timestamp_us"], end_us=end, representative_frame_idx=mid,
                frames=frames, scenario_groups=[], challenge_reasons=[], rare_tag=None,
                observation=obs, recommended_ego_action=None)


def migrate_example(old):
    """Chiếu mẫu A/B cũ sang 0.4. Giữ phiếu gốc cho claims, quan hệ và đề xuất tự do."""
    Draft202012Validator(load(LAB / "scene-legacy.schema.json")).validate(old)
    require(old["dataset_id"] == "t4-worksheet" and old["is_synthetic"] and
            old["scene_id"] in ("SIM-A", "SIM-B") and not old["gaps"] and
            old["ego_observed"]["status"] == "unknown", "Chỉ hỗ trợ phiếu minh họa A/B")
    frames = [dict(frame_idx=i, timestamp_us=e["timestamp_us"], frame_id=e["source_ref"])
              for i, e in enumerate(old["evidence"])]
    mapping = {e["evidence_id"]: i for i, e in enumerate(old["evidence"])}

    def proof(e):
        return dict(source_type="rule", ref=old["scene_id"] + "/" + old["schema_version"],
                    frame_indices=[mapping[x] for x in e["evidence_ids"]])

    row = new_scene("synthetic", old["dataset_version"], old["scene_id"], old["sensor_id"],
                    old["segment_id"], frames, old["caption"], old["end_us"])
    row["description_origin"], row["language"] = "script", old["language"]
    row["representative_frame_idx"] = next(f["frame_idx"] for f in frames
                                           if f["frame_id"] == old["representative_frame_id"])
    obs = row["observation"]
    for e in old["entities"]:
        if e["kind"] == "pedestrian":
            obs["objects"].append(dict(agent_id=e["entity_id"], label="pedestrian",
                                       evidence_status="supported", provenance=proof(e)))
    for e in old["events"] + old["controls"]:
        actor = e.get("subject_id")
        is_event = "label" in e
        require((is_event and e["label"] in ("E01", "E02")) or
                (not is_event and e["name"] == "visibility" and e["value"] == "visible"),
                "Thiếu ánh xạ nhãn")
        fact = dict(event_id=e["event_id"] if is_event else e["entity_id"],
                    label=EVENTS[e["label"]] if is_event else "crosswalk",
                    actor_id=actor, target_id=None, tracklet_ids=[actor + "-t1"] if actor else [],
                    start_us=None if e.get("left_censored") else e["start_us"],
                    end_us=None if e.get("right_censored") else e["end_us"],
                    observed_intervals=[dict(start_us=e["start_us"], end_us=e["end_us"])],
                    gap_intervals=[], evidence_status="supported", provenance=proof(e))
        obs["event_intervals" if is_event else "traffic_control"].append(fact)
    return row

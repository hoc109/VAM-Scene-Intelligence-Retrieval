"""Read the chapter 9 contract and the two versioned research worksheets."""
import copy
import json
import math
import re
from functools import lru_cache
from pathlib import Path

from jsonschema import Draft202012Validator, validators

TEAM = Path(__file__).resolve().parents[1] / "Scene Intelligence & Retrieval"
LAB = TEAM / "Nghien-cuu"
KEY = ("dataset_id", "dataset_version", "scene_id", "sensor_id", "segment_id")
FACTS = ("event_intervals", "agent_interaction", "traffic_conditions", "traffic_control")
LABELS = {"E01": "standing_by_crosswalk", "E02": "crossing_on_crosswalk"}
Strict = validators.extend(Draft202012Validator, type_checker=Draft202012Validator.TYPE_CHECKER.redefine(
    "integer", lambda _, value: type(value) is int))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


@lru_cache
def chapter():
    design = (TEAM / "Team4_Research_and_Technical_Design.md").read_text(encoding="utf-8")
    section = design.split('<a id="ch09"', 1)[-1].split('<a id="ch10"', 1)[0]
    blocks = re.findall(r'^```json\s*\n(.*?)^\x60{3}', section, re.M | re.S)
    require(len(blocks) == 5, "Chapter 9 must have exactly five JSON blocks")
    schema, *rows, channel = map(json.loads, blocks)
    Draft202012Validator.check_schema(schema)
    require([r["scene_id"] for r in rows] == ["S-N", "S-R", "S-C"], "Unexpected fixture order")
    return Strict(schema), rows, channel


def schema_check(validator, row):
    error = next(validator.iter_errors(row), None)
    if error:
        raise ValueError(f"{error.json_path}: {error.message}")


def registry():
    """Read the closed label sets from D1 so the CLI tracks the schema revision."""
    schema = chapter()[0].schema
    defs = schema["$defs"]
    fields = defs["observation"]["properties"]
    labels = {g: fields[g]["items"]["allOf"][1]["properties"]["label"]["enum"] for g in FACTS}
    labels["objects"] = defs["object"]["properties"]["label"]["enum"]
    labels["ego_behavior"] = defs["ego"]["properties"]["ego_behavior"]["enum"]
    return {"schema_version": schema["properties"]["schema_version"]["const"],
            "scenario_groups": schema["properties"]["scenario_groups"]["items"]["enum"],
            "labels": labels, "recommendations": defs["advice"]["properties"]["action"]["enum"],
            "worksheet_mapping": LABELS}


def unique(rows, field):
    ids = {r[field] for r in rows}
    require(len(ids) == len(rows), f"Duplicate {field}")
    return ids


def key(row):
    return tuple(row[k] for k in KEY)


def interval(item):
    return item["start_us"], item["end_us"]


def check_window(fact, lo, hi):
    start, end = interval(fact)
    for edge in ("start", "end"):
        value = fact[edge + "_us"]
        bounds = fact.get(edge + "_bounds_us")
        if value is not None:
            require(lo <= value <= hi, "Event outside segment")
        if bounds:
            require(value is None and lo <= bounds[0] < bounds[1] <= hi, "Invalid " + edge + " bounds")
    require((lo if start is None else start) < (hi if end is None else end), "Invalid event duration")
    observed = fact["observed_intervals"]
    gaps = fact["gap_intervals"]
    for windows in (observed, gaps):
        previous = lo
        for window in windows:
            a, b = interval(window)
            require(previous <= a < b <= hi, "Unsorted or invalid coverage")
            previous = b
    for a, b in map(interval, observed):
        for c, d in map(interval, gaps):
            require(b <= c or d <= a, "Overlap between coverage and gap")


def validate(rows, cameras):
    validator = chapter()[0]
    segments, frames, names = set(), {}, {}
    tracks = {}
    for row in rows:
        schema_check(validator, row)
        scope = key(row)
        require(scope not in segments, "Duplicate segment")
        segments.add(scope)
        require(row["sensor_id"] in cameras, "Undeclared camera")
        lo, hi = interval(row)
        last_idx, last_time = -1, lo - 1
        indices = unique(row["frames"], "frame_idx")
        unique(row["frames"], "frame_id")
        require(row["representative_frame_idx"] in indices, "Unknown preview")
        for frame in row["frames"]:
            idx, ts = frame["frame_idx"], frame["timestamp_us"]
            require(last_idx < idx and last_time < ts < hi, "Invalid frame order or time")
            last_idx, last_time = idx, ts
            fid = frame["frame_id"]
            require(frames.setdefault((*scope[:-1], idx), (fid, ts)) == (fid, ts), "Conflicting frame")
            require(names.setdefault((*scope[:-1], fid), idx) == idx, "Conflicting frame ID")
        obs = row["observation"]
        if tag := row["rare_tag"]:
            require(tag["positive"] / tag["eligible"] < tag["threshold"], "Invalid rarity threshold")
        times = {f["frame_idx"]: f["timestamp_us"] for f in row["frames"]}
        actors = unique(obs["objects"], "agent_id")
        require("ego" not in actors, "Reserved agent ID")
        ego = obs["ego"]
        facts = [item for group in FACTS for item in obs[group]]
        unique(facts + [ego], "event_id")
        for item in facts + obs["objects"] + [ego]:
            require(set(item["provenance"]["frame_indices"]) <= indices, "Unknown evidence frame")
        for fact in facts:
            roles = [fact[k] for k in ("actor_id", "target_id") if fact[k] is not None]
            require(set(roles) <= actors | {"ego"} and len(roles) == len(set(roles)), "Invalid roles")
            check_window(fact, lo, hi)
            for track in fact["tracklet_ids"]:
                actor = fact["actor_id"]
                require(tracks.setdefault((*scope[:-1], track), actor) == actor,
                        "Track assigned to multiple actors")
            if fact["evidence_status"] == "supported":
                # Boundary frames may sit outside the event, but at least one must witness it.
                start = lo if fact["start_us"] is None else fact["start_us"]
                end = hi if fact["end_us"] is None else fact["end_us"]
                require(any(max(start, a) <= times[i] < min(end, b)
                            for a, b in map(interval, fact["observed_intervals"])
                            for i in fact["provenance"]["frame_indices"]),
                        f"{fact['event_id']}: no evidence in observed interval")
        if ego["ego_motion_available"] and interval(ego) != (None, None):
            a, b = interval(ego)
            require(None not in (a, b) and lo <= a < b <= hi, "Invalid Ego interval")
            require(any(a <= times[i] < b for i in ego["provenance"]["frame_indices"]),
                    "Ego evidence not aligned with interval")
        if advice := row["recommended_ego_action"]:
            supported = {f["event_id"] for f in facts if f["evidence_status"] == "supported"}
            require(set(advice["reason_event_ids"]) <= supported, "Unconfirmed recommendation source")


def validate_channel(channel):
    require(isinstance(channel, dict) and isinstance(channel.get("samples"), list)
            and channel["samples"] and channel.get("unit") == "m/s", "Missing speed samples or unit")
    index, time = -1, -1
    for sample in channel["samples"]:
        require(isinstance(sample, dict) and {"sample_idx", "timestamp_us", "speed_mps"} <= sample.keys(),
                "Incomplete speed sample")
        i, t, speed = sample["sample_idx"], sample["timestamp_us"], sample["speed_mps"]
        require(type(i) is int and type(t) is int and i > index and t > time, "Invalid telemetry key")
        require(type(speed) in (int, float) and math.isfinite(speed) and speed >= 0, "Invalid speed")
        index, time = i, t


def check_split(split, rows):
    require(split in ("dev", "regression", "eval"), "Unknown split")
    require(split != "eval" or all(not row["is_synthetic"] for row in rows),
            "Synthetic rows are for development or regression only")


def load_bundle(path):
    """Read a locally prepared D1 batch. Raw video decoding stays outside this adapter."""
    bundle = read(path)
    require(isinstance(bundle, dict) and set(bundle) == {
        "rows", "channel", "cameras", "split", "approved_for_local_use"}, "Invalid D1 bundle")
    require(bundle["approved_for_local_use"] is True, "Local use not confirmed")
    rows, cameras, channel = bundle["rows"], bundle["cameras"], bundle["channel"]
    require(isinstance(rows, list) and rows and isinstance(cameras, list)
            and all(isinstance(c, str) and c for c in cameras), "Missing rows or cameras")
    validate(rows, set(cameras))
    check_split(bundle["split"], rows)
    require(len({key(r)[:2] for r in rows}) == 1, "Use one source revision per bundle")
    if channel is not None:
        validate_channel(channel)
        require(any(all(channel.get(k) == r[k] for k in KEY[:3])
                    and channel.get("source_id") == r["observation"]["ego"]["provenance"]["ref"]
                    and r["observation"]["ego"]["provenance"]["source_type"] == "telemetry"
                    for r in rows), "Unbound speed channel")
    return rows, channel, bundle["split"]


def worksheet(lang):
    require(lang in ("vi", "en"), "Unknown language")
    name = "canh-0.2-en.json" if lang == "en" else "canh-0.2.json"
    return read(LAB / "mau" / name)


def adapt(row):
    """Explicit mapping for continuous 3 s A/B scripts only. Keep original text in source."""
    schema_check(Strict(read(LAB / "scene.schema.json")), row)
    require(row["schema_version"] == "0.2" and row["is_synthetic"]
            and row["dataset_id"] == "t4-worksheet" and row["dataset_version"] == "demo-day1"
            and row["sensor_id"] == "CAM_FRONT_DEMO" and interval(row) == (0, 3000000)
            and row["segment_id"] in ("A", "B") and row["scene_id"] == "SIM-" + row["segment_id"]
            and not row["gaps"] and row["ego_observed"]["status"] == "unknown", "Not an A/B script")
    evidence = row["evidence"]
    unique(evidence, "evidence_id")
    frames = [dict(frame_idx=i, frame_id=e["source_ref"], timestamp_us=e["timestamp_us"])
              for i, e in enumerate(evidence)]
    ids = {e["evidence_id"]: i for i, e in enumerate(evidence)}
    previews = {f["frame_id"]: f["frame_idx"] for f in frames}
    require(row["representative_frame_id"] in previews, "Unknown source preview")

    def proof(ref, item):
        refs = item["evidence_ids"]
        require(refs and set(refs) <= ids.keys(), "Missing worksheet evidence")
        return dict(evidence_status="supported", provenance=dict(
            source_type="manual", ref=ref, frame_indices=[ids[e] for e in refs]))

    def fact(item, ref, label, actor):
        return dict(event_id=ref, label=label, actor_id=actor, target_id=None,
                    start_us=None if item.get("left_censored") else item["start_us"],
                    end_us=None if item.get("right_censored") else item["end_us"],
                    observed_intervals=[dict(start_us=item["start_us"], end_us=item["end_us"])],
                    gap_intervals=[], tracklet_ids=[actor + "-t1"] if actor else [], **proof(ref, item))

    unique(row["entities"], "entity_id")
    entities = {e["entity_id"]: e for e in row["entities"]}
    objects = [dict(agent_id=k, label="pedestrian", **proof(k, e))
               for k, e in entities.items() if e["kind"] == "pedestrian"]
    require(len(objects) == 1 and len(row["controls"]) == 1, "Expected one person and one crosswalk")
    control = row["controls"][0]
    z = control["entity_id"]
    require(entities.get(z, {}).get("kind") == "crosswalk" and control["status"] == "observed"
            and control["value"] == "visible", "Crosswalk not observed")
    events = []
    for e in row["events"]:
        require(e["label"] in LABELS and e["subject_id"] == objects[0]["agent_id"] and
                e["relations"] == [{"role": "crosswalk", "entity_id": z}], "Unmapped worksheet event")
        events.append(fact(e, e["event_id"], LABELS[e["label"]], e["subject_id"]))
    claims = row["extensions"]["claims"]
    for claim in claims:
        proof("claim", claim)
    require(row["caption"] == " ".join(c["text"] for c in claims), "Unattributed caption")
    ego = dict(event_id="ego-motion", ego_motion_available=False, ego_behavior=None, start_us=None,
               end_us=None, evidence_status="unknown", provenance=dict(source_type="missing",
               ref="no-motion-channel", frame_indices=list(ids.values())))
    obs = dict(observation_text=row["caption"], objects=objects, event_intervals=events,
               traffic_control=[fact(control, z, "crosswalk", None)],
               agent_interaction=[], traffic_conditions=[], ego=ego)
    # Free-form worksheet advice has no validated action code. Retain it only in the source.
    return dict({k: row[k] for k in (*KEY[1:], "start_us", "end_us")}, schema_version="0.4",
                dataset_id="synthetic", is_synthetic=True, frames=frames,
                representative_frame_idx=previews[row["representative_frame_id"]],
                scenario_groups=["normal"], challenge_reasons=[], rare_tag=None,
                observation=obs, recommended_ego_action=None)


def load(fixture, lang="vi"):
    if fixture == "day01":
        from .day01 import adapt_day01
        rows = adapt_day01()
        validate(rows, {"SIM_FIXED"})
        return rows, None
    if fixture == "chapter9":
        _, rows, channel = chapter()
        rows, channel = copy.deepcopy((rows, channel))
        validate_channel(channel)
        validate(rows, {"front"})
        return rows, channel
    require(fixture == "worksheet", "Unknown fixture")
    source = worksheet(lang)
    require([r["segment_id"] for r in source] == ["A", "B"] and
            all(r["language"] == lang for r in source), "Unexpected worksheet scope")
    rows = [adapt(row) for row in source]
    validate(rows, {"CAM_FRONT_DEMO"})
    return rows, None

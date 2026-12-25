"""Read the chapter 9 contract and the two versioned research worksheets."""
import copy
import json
import math
from functools import lru_cache
from importlib import import_module
from pathlib import Path

TEAM = Path(__file__).resolve().parents[1] / "Scene Intelligence & Retrieval"
LAB = TEAM / "Nghien-cuu"
KEY = ("dataset_id", "dataset_version", "scene_id", "sensor_id", "segment_id")
contract = import_module(f"{TEAM.name}.T4-03.scene04")
FACTS = contract.CHANNELS
LABELS = {code: contract.EVENTS[code] for code in ("E01", "E02")}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


@lru_cache
def chapter():
    samples = LAB / "mau"
    rows = read(samples / "canh-0.4.json")
    channel = read(samples / "sim-speed-01.json")
    require([r["scene_id"] for r in rows] == ["S-N", "S-R", "S-C"], "Unexpected fixture order")
    return contract.validator_for(), rows, channel


def registry():
    """Read the closed label sets from D1 so the CLI tracks the schema revision."""
    schema = contract.validator_for().schema
    defs = schema["$defs"]
    fields = defs["observation"]["properties"]
    labels = {g: fields[g]["items"]["allOf"][1]["properties"]["label"]["enum"] for g in FACTS}
    labels["objects"] = defs["object"]["properties"]["label"]["enum"]
    labels["ego_behavior"] = defs["ego"]["properties"]["ego_behavior"]["enum"]
    return {"time_basis": schema["properties"]["time_basis"]["enum"],
            "schema_version": schema["properties"]["schema_version"]["const"],
            "scenario_groups": schema["properties"]["scenario_groups"]["items"]["enum"],
            "labels": labels, "recommendations": defs["advice"]["properties"]["action"]["enum"],
            "worksheet_mapping": LABELS}


def key(row):
    return tuple(row[k] for k in KEY)


def interval(item):
    return item["start_us"], item["end_us"]


def validate(rows, cameras):
    """Use the same D1 constraints as T4-03, the lead scorer and sample audit."""
    contract.validate(rows)
    require(all(row["sensor_id"] in cameras for row in rows), "Undeclared camera")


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


def load_local_scenes(path):
    """Explicit local-only dev input from the Phase 1 audit, without an Ego channel."""
    rows = read(path)
    contract.validate(rows)
    return rows, None, "dev"


def worksheet(lang):
    require(lang in ("vi", "en"), "Unknown language")
    name = "canh-0.2-en.json" if lang == "en" else "canh-0.2.json"
    return read(LAB / "mau" / name)


def adapt(row):
    """Explicit mapping for continuous 3 s A/B scripts only. Keep original text in source."""
    require(row.get("schema_version") == "0.2", "Expected the frozen 0.2 worksheet")
    return contract.migrate_example(row)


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

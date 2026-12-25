"""Rank the two frozen script captions. Never read judgments or score recommendations."""
import argparse
import hashlib
import json
import sys
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import numpy as np
from jsonschema import Draft202012Validator

from Day01.run_demo import score


HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "Nghien-cuu"


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


PLAN = read(HERE / "protocol.json")
SCHEMA = Draft202012Validator(read(LAB / "scene-legacy.schema.json"))


def unique_ids(items, key):
    result = {item[key] for item in items}
    if len(items) != len(result):
        raise ValueError(f"Duplicate {key}")
    return result


def project(rows):
    """Validate local worksheet references and return only the text used for ranking."""
    unique_ids(rows, "segment_id")
    docs = {}
    for row in rows:
        if error := next(SCHEMA.iter_errors(row), None):
            raise ValueError(error.message)
        if not row["is_synthetic"] or any(
            row[k] != PLAN[k] for k in ("dataset_id", "dataset_version", "schema_version", "language")
        ):
            raise ValueError("Unexpected source or version")
        start, end = row["start_us"], row["end_us"]
        if not start < end or any(not start <= e["timestamp_us"] < end for e in row["evidence"]):
            raise ValueError("Evidence outside the segment")
        if row["representative_frame_id"] not in {e["source_ref"] for e in row["evidence"]}:
            raise ValueError("Missing preview")
        evidence = unique_ids(row["evidence"], "evidence_id")
        entities = unique_ids(row["entities"], "entity_id")
        events = unique_ids(row["events"], "event_id")
        if not set(row["ego_observed"]["event_ids"]) <= events:
            raise ValueError("Unknown Ego event")
        for event in row["events"]:
            actors = {event["subject_id"]} | {r["entity_id"] for r in event["relations"]}
            if not actors <= entities:
                raise ValueError("Unknown participant")
        claims = row["extensions"]["claims"]
        interaction = row["extensions"]["vehicle_interaction"]
        intervals = row["events"] + row["context"] + row["controls"] + row["gaps"] + [interaction]
        for item in intervals:
            if not start <= item["start_us"] < item["end_us"] <= end:
                raise ValueError("Invalid interval")
        for item in intervals + claims + row["entities"] + [row["ego_recommendation"] or {}]:
            if not set(item.get("evidence_ids", [])) <= evidence:
                raise ValueError("Unknown evidence")
        if row["caption"] != " ".join(c["text"] for c in claims):
            raise ValueError("Caption differs from observation list")
        docs[row["segment_id"]] = row["caption"]
    return docs


def fingerprint(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    return hashlib.sha256(data).hexdigest()


def frozen_inputs(rows, queries):
    docs = project(rows)
    # Preserve provenance independently of the text projection passed to the encoders.
    observations = [{k: v for k, v in row.items() if k != "ego_recommendation"} for row in rows]
    if fingerprint(observations) != PLAN["observations_sha256"]:
        raise ValueError("Source, evidence or observations differ from the frozen run")
    unique_ids(queries, "query_id")
    selected = {q["query_id"]: q["query"] for q in queries
                if q["query_id"] in PLAN["query_ids"] and q["language"] == PLAN["language"]}
    if (list(docs) != PLAN["segment_ids"] or list(selected) != PLAN["query_ids"]
            or fingerprint([docs, selected]) != PLAN["input_sha256"]):
        raise ValueError("Input differs from the frozen run")
    return docs, selected


def rank(docs, values):
    if not np.isfinite(values).all():
        raise ValueError("Invalid score")
    pairs = sorted(zip(docs, values, strict=True), key=lambda p: (-p[1], p[0]))
    counts = Counter(values)
    return [{"rank": i, "segment_id": key, "score": float(value), "tie": counts[value] > 1}
            for i, (key, value) in enumerate(pairs, 1)]


def lexical(docs, queries):
    matrix = score(list(queries), list(docs.values()))
    return [rank(docs, row) if row.any() else [] for row in matrix]


def pool(hidden, mask):
    means = (hidden * mask[:, :, None]).sum(axis=1) / mask.sum(axis=1, keepdims=True)
    lengths = np.linalg.norm(means, axis=1, keepdims=True)
    if not np.isfinite(lengths).all() or (lengths == 0).any():
        raise ValueError("No usable embedding")
    return means / lengths


def dense(docs, queries, directory):
    import onnxruntime as ort
    from tokenizers import Tokenizer

    cfg = PLAN["dense"]
    for filename, digest in cfg["sha256"].items():
        with (directory / filename).open("rb") as f:
            checksum = hashlib.sha256()
            for block in iter(lambda: f.read(1024 * 1024), b""):
                checksum.update(block)
        if checksum.hexdigest() != digest:
            raise ValueError(f"Wrong model file: {filename}")
    tokenizer = Tokenizer.from_file(str(directory / "tokenizer.json"))
    tokenizer.enable_truncation(max_length=cfg["max_tokens"])
    batch = tokenizer.encode_batch([*docs.values(), *queries])
    inputs = {name: np.array([getattr(item, field) for item in batch], dtype=np.int64)
              for name, field in (("input_ids", "ids"), ("attention_mask", "attention_mask"),
                                  ("token_type_ids", "type_ids"))}
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = cfg["intra_op_threads"]
    session = ort.InferenceSession(str(directory / "model_quint8_avx2.onnx"), opts,
                                   providers=[cfg["provider"]])
    output = session.run(None, inputs)[0]
    vectors = pool(output, inputs["attention_mask"])
    if vectors.shape != (len(batch), cfg["dimensions"]):
        raise ValueError("Unexpected embedding shape")
    matrix = vectors[len(docs):] @ vectors[:len(docs)].T
    return [rank(docs, row) for row in matrix]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, help="Local directory with both pinned MiniLM files")
    args = parser.parse_args()
    docs, queries = frozen_inputs(read(LAB / "mau/canh-0.2.json"), read(LAB / "mau/truy-van.json"))
    methods = {"tfidf": lexical(docs, queries.values())}
    packages = ["numpy", "scikit-learn", "jsonschema"]
    if args.model_dir:
        methods["minilm"] = dense(docs, queries.values(), args.model_dir)
        packages.extend(["onnxruntime", "tokenizers"])
    report = {
        "run_id": PLAN["run_id"],
        "observations_sha256": PLAN["observations_sha256"],
        "input_sha256": PLAN["input_sha256"],
        "python": sys.version.split()[0],
        "packages": {p: version(p) for p in packages},
        "rankings": {name: dict(zip(queries, rows, strict=True)) for name, rows in methods.items()},
    }
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()

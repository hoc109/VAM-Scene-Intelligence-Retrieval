"""Reproduce Day 1 or rank a custom set of captions with TF-IDF."""

import argparse
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer

HERE = Path(__file__).resolve().parent
SAMPLES = HERE.parents[1] / "samples" / "day01" / "segments.json"
QUERIES = HERE / "queries.json"


def load_captions(manifest):
    """Validate the frames and assumptions specific to the original experiment."""
    segments = json.loads(manifest.read_text(encoding="utf-8"))
    captions = {}
    frame_keys = set()
    for segment in segments:
        name = segment["segment_id"]
        if name in captions or segment["is_synthetic"] is not True:
            raise ValueError(f"Expected a unique synthetic segment: {name}")
        camera = segment.get("sensor_id")
        if not isinstance(camera, str) or not camera.strip():
            raise ValueError("Missing sensor_id")
        frames = segment["frames"]
        times = [frame["timestamp_us"] for frame in frames]
        if (
            any(type(t) is not int or t < 0 for t in times + [segment["start_us"], segment["end_us"]])
            or len(times) < 3
            or times != sorted(set(times))
            or not segment["start_us"] <= times[0] <= times[-1] < segment["end_us"]
        ):
            raise ValueError(f"Invalid frame timeline: {name}")
        if segment["representative_frame_id"] not in {f["frame_id"] for f in frames}:
            raise ValueError(f"Missing representative frame: {name}")

        for frame in frames:
            key = (segment["dataset_version"], segment["scene_id"], camera, frame["frame_id"])
            if key in frame_keys:
                raise ValueError(f"Duplicate frame: {key}")
            frame_keys.add(key)
            path = manifest.parent / frame["path"]
            if not path.is_file():
                raise FileNotFoundError(path)
        captions[name] = segment["caption"]

    if set(captions) != {"A", "B"}:
        raise ValueError("This demo needs segments A and B")
    return captions


def score(queries, captions, *, sparse=False):
    vectorizer = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    docs = vectorizer.fit_transform(captions)
    scores = vectorizer.transform(queries) @ docs.T
    return scores.tocsr() if sparse else scores.toarray()


def read_texts(path, id_key, text_key):
    rows = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path}: expected a non-empty JSON array")
    texts = {}
    for number, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"{path}: item {number} must be a JSON object")
        for key in (id_key, text_key):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"{path}: item {number} needs a non-empty string for {key}")
        name = row[id_key]
        if name in texts:
            raise ValueError(f"{path}: duplicate {id_key} {name!r}")
        texts[name] = row[text_key]
    return texts


def run_day01(queries, captions):
    a, b = captions["A"], captions["B"]
    edited = b.replace("Qua các khung", "Trong các khung", 1)
    if edited == b:
        raise ValueError("Caption B no longer contains the test phrase")

    texts = list(queries.values())
    first = score(texts, [a, b])
    second = score(texts, [a, edited])
    print("Synthetic A/B | TF-IDF | captions only")
    print("Query    A (1)   B (1)   A (2)   B (2)")
    for query_id, before, after in zip(queries, first, second):
        values = "  ".join(f"{v:.4f}" for v in (*before, *after))
        print(f"{query_id:<7}  {values}")


def run_ranking(queries, captions):
    names = list(captions)
    scores = score(list(queries.values()), list(captions.values()), sparse=True)
    print("TF-IDF | captions only | positive scores")
    for query_id, row in zip(queries, scores):
        # Sort only matching captions, breaking ties by input position.
        ranked = sorted(zip(row.indices, row.data), key=lambda item: (-item[1], item[0]))
        results = [f"{names[i]} ({value:.4f})" for i, value in ranked if value > 0]
        print(f"{query_id}  " + (", ".join(results) or "No shared terms"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--captions", type=Path, help="JSON array with segment_id and caption")
    parser.add_argument("--queries", type=Path, help="JSON array with query_id and query")
    args = parser.parse_args()
    try:
        queries = read_texts(args.queries or QUERIES, "query_id", "query")
        if args.captions is None and args.queries is None:
            run_day01(queries, load_captions(SAMPLES))
        else:
            captions = read_texts(args.captions or SAMPLES, "segment_id", "caption")
            run_ranking(queries, captions)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

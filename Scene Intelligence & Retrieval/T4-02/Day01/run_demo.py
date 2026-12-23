"""Check Team 4's synthetic frames and reproduce the two Day 1 TF-IDF runs."""

import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer

HERE = Path(__file__).resolve().parent
SAMPLES = HERE.parents[1] / "samples" / "day01" / "segments.json"


def load_captions(manifest):
    segments = json.loads(manifest.read_text(encoding="utf-8"))
    captions = {}
    frame_keys = set()
    for segment in segments:
        name = segment["segment_id"]
        if name in captions or segment["is_synthetic"] is not True:
            raise ValueError(f"Expected a unique synthetic segment: {name}")
        frames = segment["frames"]
        times = [frame["timestamp_us"] for frame in frames]
        if (
            len(times) < 3
            or times != sorted(set(times))
            or not segment["start_us"] <= times[0] <= times[-1] < segment["end_us"]
        ):
            raise ValueError(f"Invalid frame timeline: {name}")
        if segment["representative_frame_id"] not in {f["frame_id"] for f in frames}:
            raise ValueError(f"Missing representative frame: {name}")

        for frame in frames:
            key = (segment["dataset_version"], segment["scene_id"], frame["frame_id"])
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


def score(queries, captions):
    vectorizer = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    docs = vectorizer.fit_transform(captions)
    return (vectorizer.transform(queries) @ docs.T).toarray()


def main():
    rows = json.loads((HERE / "queries.json").read_text(encoding="utf-8"))
    queries = [row["query"] for row in rows]
    captions = load_captions(SAMPLES)
    a, b = captions["A"], captions["B"]
    edited = b.replace("Qua các khung", "Trong các khung", 1)
    if edited == b:
        raise ValueError("Caption B no longer contains the test phrase")

    first = score(queries, [a, b])
    second = score(queries, [a, edited])
    print("Synthetic A/B | TF-IDF | captions only")
    print("Query    A (1)   B (1)   A (2)   B (2)")
    for row, before, after in zip(rows, first, second):
        values = "  ".join(f"{v:.4f}" for v in (*before, *after))
        print(f"{row['query_id']:<7}  {values}")


if __name__ == "__main__":
    main()

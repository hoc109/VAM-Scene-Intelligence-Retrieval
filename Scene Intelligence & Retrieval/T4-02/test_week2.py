"""Regression tests for the three-second research exercise, not the Day01 demo."""
import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

LAB = Path(__file__).resolve().parents[1] / "Nghien-cuu"


def read(name):
    return json.loads((LAB / name).read_text(encoding="utf-8-sig"))


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.schema = Draft202012Validator(read("scene-legacy.schema.json"))
        self.rows = read("mau/canh-0.2.json")

    def test_both_revisions_validate_and_keep_source_evidence(self):
        self.schema.check_schema(self.schema.schema)
        originals = read("mau/canh.json")
        self.assertEqual([r["segment_id"] for r in self.rows], ["A", "B"])
        for old, row in zip(originals, self.rows, strict=True):
            self.schema.validate(old)
            self.schema.validate(row)
            self.assertEqual(row["schema_version"], "0.2")
            self.assertEqual(row["evidence"], old["evidence"])
            self.assertEqual(row["events"], old["events"])
            self.assertEqual(row["ego_observed"]["status"], "unknown")
            self.assertTrue(row["is_synthetic"])
            self.assertEqual(row["caption"], " ".join(c["text"] for c in row["extensions"]["claims"]))

    def test_no_gold_boolean_time_or_claim_without_source(self):
        for change in [
            lambda r: r.update(query_id="Q4"),
            lambda r: r["extensions"].update(gold=True),
            lambda r: r.update(start_us=True),
            lambda r: r["extensions"]["claims"][0].update(evidence_ids=[]),
            lambda r: r["extensions"]["claims"][0].update(answer=True),
            lambda r: r.pop("extensions"),
        ]:
            row = copy.deepcopy(self.rows[0])
            change(row)
            self.assertFalse(self.schema.is_valid(row), change)

    def test_bad_refs_invalid_intervals_and_unknown_labels_stop_run(self):
        from run_week2 import project
        for change in [
            lambda r: r["events"][0].update(subject_id="P99"),
            lambda r: r["events"][0].update(label="E99"),
            lambda r: r["events"][1].update(end_us=1000000),
            lambda r: r["evidence"][2].update(timestamp_us=3000000),
            lambda r: r["extensions"]["claims"][0].update(evidence_ids=["lost"]),
            lambda r: r.update(caption=r["caption"] + " Ego đã phanh."),
        ]:
            rows = copy.deepcopy(self.rows)
            change(rows[0])
            with self.assertRaises(ValueError):
                project(rows)


class RankingTests(unittest.TestCase):
    def test_frozen_run_rejects_changed_source_or_evidence_even_when_words_stay_the_same(self):
        from run_week2 import frozen_inputs
        queries = read("mau/truy-van.json")
        changes = {
            "scene": lambda r: r.update(scene_id="SIM-B"),
            "camera": lambda r: r.update(sensor_id="WRONG"),
            "window": lambda r: r.update(end_us=4000000),
            "control": lambda r: r["controls"][0].update(entity_id="Z99"),
            "gap": lambda r: r["gaps"].append(
                dict(subject_id="P99", start_us=0, end_us=1, reason="lost")),
            "ego": lambda r: r["ego_observed"].update(status="observed", event_ids=["A-1"]),
            "claim": lambda r: r["extensions"]["claims"][0].update(evidence_ids=["t2"]),
        }
        for key, change in changes.items():
            with self.subTest(key=key):
                rows = read("mau/canh-0.2.json")
                change(rows[0])
                with self.assertRaises(ValueError):
                    frozen_inputs(rows, queries)

    def test_protocol_rejects_silent_caption_or_query_change(self):
        from run_week2 import frozen_inputs
        rows = read("mau/canh-0.2.json")
        queries = read("mau/truy-van.json")
        docs, selected = frozen_inputs(rows, queries)
        self.assertEqual(list(docs), ["A", "B"])
        self.assertEqual(list(selected), ["Q1", "Q4"])
        rows[0]["extensions"]["claims"][0]["text"] = "Ego đã phanh."
        rows[0]["caption"] = " ".join(c["text"] for c in rows[0]["extensions"]["claims"])
        with self.assertRaises(ValueError):
            frozen_inputs(rows, queries)
        queries[0]["query"] += " hôm qua"
        with self.assertRaises(ValueError):
            frozen_inputs(read("mau/canh-0.2.json"), queries)

    def test_cross_language_uses_opposite_captions_without_answer_fallback(self):
        from run_week2 import cross_language, fingerprint, frozen_inputs
        vi = frozen_inputs(read("mau/canh-0.2.json"), read("mau/truy-van.json"))
        en = frozen_inputs(read("mau/canh-0.2-en.json"), read("mau/truy-van-en.json"), language="en")
        report = cross_language(vi, en)
        self.assertEqual(report["scope"], "synthetic_dev_only")
        self.assertEqual(report["k"], 1)
        forward, reverse = report["runs"]
        for result, src, dst, docs, queries in ((forward, "vi", "en", en[0], vi[1]),
                                                (reverse, "en", "vi", vi[0], en[1])):
            self.assertEqual((result["query_language"], result["caption_language"]), (src, dst))
            self.assertEqual(result["input_sha256"], fingerprint([docs, queries]))
            self.assertEqual(result["rankings"], {"tfidf": {"Q1": [], "Q4": []}})

    def test_frozen_english_requires_correct_language_and_observations(self):
        from run_week2 import frozen_inputs
        rows = read("mau/canh-0.2-en.json")
        queries = read("mau/truy-van-en.json")
        with self.assertRaises(ValueError):
            frozen_inputs(rows, queries)
        with self.assertRaises(ValueError):
            frozen_inputs(rows, read("mau/truy-van.json"), language="en")
        rows[0]["extensions"]["claims"][0]["text"] += " Additional text."
        rows[0]["caption"] = " ".join(c["text"] for c in rows[0]["extensions"]["claims"])
        with self.assertRaises(ValueError):
            frozen_inputs(rows, queries, language="en")

    def test_mask_ignores_padding_and_cosine_is_length_invariant(self):
        import numpy as np
        from run_week2 import pool
        result = pool(np.array([[[6., 8.], [999., 0.]], [[2., 4.], [1., 0.]]]),
                      np.array([[1, 0], [1, 1]]))
        np.testing.assert_allclose(result, [[0.6, 0.8], [0.6, 0.8]])

    def test_changes_to_recommendation_do_not_affect_inputs_or_ranks(self):
        from run_week2 import frozen_inputs, lexical
        rows = read("mau/canh-0.2.json")
        queries = read("mau/truy-van.json")
        original, selected = frozen_inputs(rows, queries)
        rows[0]["ego_recommendation"]["text"] = "đứng cạnh vạch TEST_SECRET"
        other, _ = frozen_inputs(rows, queries)
        self.assertEqual(other, original)
        self.assertNotIn("TEST_SECRET", str(other))
        self.assertEqual(lexical(other, selected.values()), lexical(original, selected.values()))

    def test_tie_is_visible_and_oov_does_not_pick_first(self):
        from run_week2 import lexical
        ranks, empty = lexical({"B": "xe", "A": "xe"}, ["xe", "tàu"])
        self.assertEqual([r["segment_id"] for r in ranks], ["A", "B"])
        self.assertTrue(all(r["tie"] for r in ranks))
        self.assertEqual(empty, [])

    def test_baseline_reproduces_historical_scores_on_original_text(self):
        from run_week2 import lexical
        docs = {r["segment_id"]: r["caption"] for r in read("mau/canh.json")}
        queries = [r["query"] for r in read("mau/truy-van.json") if r["query_id"] in ("Q1", "Q4")]
        ranks = lexical(docs, queries)
        self.assertEqual([[round(r["score"], 4) for r in q] for q in ranks],
                         [[0.6339, 0.3479], [0.8645, 0.3323]])

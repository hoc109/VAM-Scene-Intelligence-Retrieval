"""RC5 and Phase 1 contracts, exercised without private media or annotations."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from poc import ingest
from poc.__main__ import run
from poc.describe import PHRASES, describe
from poc.evaluation import grade_descriptions, metrics
from poc.search import search
from poc.storage import metadata, replay


def snapshot():
    return ingest.contract.new_scene(
        "waymo_e2e", "test", "still", "front", "one",
        [{"frame_id": "frame", "frame_idx": 7, "timestamp_us": None}],
        "Ảnh đơn, chưa xác nhận hành vi trong khung này.")


class IntegratedContract(unittest.TestCase):
    def test_same_worksheet_output_as_lead(self):
        for lang, suffix in (("vi", ""), ("en", "-en")):
            rows, _ = ingest.load("worksheet", lang)
            self.assertEqual(rows, ingest.read(ingest.LAB / "mau" / f"ab-0.4{suffix}.json"))
            self.assertEqual(metrics.validate_scene_records(rows), ([], []))

    def test_labels_cover_registry(self):
        registry = ingest.registry()
        self.assertEqual(set(registry["time_basis"]), {"snapshot", "scene_relative"})
        labels = {label for group in registry["labels"].values() for label in group if label}
        self.assertFalse(labels.difference(PHRASES))

    def test_cli_reads_snapshot_without_fabricating_a_clock(self):
        row = snapshot()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "rows.json"
            path.write_text(json.dumps([row]), encoding="utf-8")
            args = ["--approved-local-scenes", str(path)]
            self.assertEqual(run(["validate", *args])["time_basis"], {"snapshot": 1})
            result = run(["replay", *args, "--scene", "still"])
            self.assertEqual(result["media_status"], "snapshot")
            self.assertIsNone(result["playback_us"])
            self.assertIsNone(result["preview"]["timestamp_us"])
            self.assertEqual(metadata(row)["time_basis"], "snapshot")
            self.assertEqual(run(["search", *args, "--query", "D09"])["reason_code"],
                             "insufficient_evidence")
            description = run(["describe", *args, "--scene", "still"])
            self.assertEqual(description["description_basis"], "source_rule_summary")
            self.assertEqual(description["observation_text"], row["observation"]["observation_text"])
            self.assertEqual(description["claims"], [])
            self.assertIsNone(description["ego_behavior"])

    def test_multicamera_bundle_accepts_distinct_snapshot_keys(self):
        row = snapshot()
        bundle = dict(rows=[row, dict(row, sensor_id="side")], cameras=["front", "side"],
                      split="dev", channel=None, approved_for_local_use=True)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bundle.json"
            path.write_text(json.dumps(bundle), encoding="utf-8")
            rows, _, _ = ingest.load_bundle(path)
            with self.assertRaises(ValueError):
                replay(rows, "still")
            self.assertEqual(replay(rows, "still", "side")["sensor_id"], "side")

    def test_snapshot_refuses_fictitious_zero_and_foreign_evidence(self):
        for field in ("timestamp", "reference"):
            row = snapshot()
            if field == "timestamp":
                row["frames"][0]["timestamp_us"] = 0
            else:
                row["observation"]["ego"]["provenance"]["frame_indices"] = [0]
            with self.assertRaises(ValueError):
                ingest.validate([row], {"front"})
            self.assertTrue(metrics.validate_scene_records([row])[0])

    def test_summary_never_supplies_evidence_or_ranking_text(self):
        row = snapshot()
        row["observation"]["observation_text"] = "Trời mưa."
        report = search([row], None, "D04")
        self.assertEqual(report["results"], [])
        self.assertEqual(report["candidate_checks"][0]["score"], 0)
        self.assertEqual(report["reason_code"], "insufficient_evidence")
        self.assertEqual(describe(row, None, "en")["description_basis"], "insufficient_evidence")
        row["description_origin"] = "model"
        result = describe(row, None)
        self.assertNotIn("Trời mưa", result["observation_text"])
        self.assertEqual(result["claims"], [])

    def test_supported_fact_needs_evidence_inside_action(self):
        row = ingest.load("chapter9")[0][0]
        fact = row["observation"]["event_intervals"][0]
        fact["observed_intervals"][0]["end_us"] = row["end_us"]
        ingest.validate([row], {"front"})
        fact["provenance"]["frame_indices"] = [3]
        with self.assertRaises(ValueError):
            ingest.validate([row], {"front"})
        self.assertTrue(metrics.validate_scene_records([row])[0])

    def test_track_cannot_change_actor_across_windows(self):
        row = ingest.load("chapter9")[0][2]
        other = deepcopy(row)
        other["segment_id"] = "another"
        for item in other["observation"]["objects"]:
            if item["agent_id"] == "m1":
                item["agent_id"] = "m2"
        for group in ingest.FACTS:
            for event in other["observation"][group]:
                if event["actor_id"] == "m1":
                    event["actor_id"] = "m2"
        ingest.validate([other], {"front"})
        with self.assertRaises(ValueError):
            ingest.validate([row, other], {"front"})


class IntegratedEvaluation(unittest.TestCase):
    def test_temporal_pair_must_be_consistent(self):
        rows, channel = ingest.load("chapter9")
        outputs = [describe(row, channel) for row in rows]
        ab, ba = ["n1", "n2"], ["n2", "n1"]
        for pairs, expected in [([ab, ab], 1), ([ba, ab], 0), ([ab, ba], 0), ([], 0),
                                ([ab, ["n2", "z1"], ["z1", "n1"]], 0)]:
            with self.subTest(pairs=pairs):
                outputs[0]["before"] = pairs
                by_scene, overall = grade_descriptions(outputs)
                self.assertEqual(by_scene["S-N"]["temporal_consistency"], expected)
                self.assertEqual(overall["temporal_consistency"], (1 + expected) / 2)
                self.assertEqual(overall["event_completeness"], 1)
                self.assertIsNone(by_scene["S-C"]["temporal_consistency"])

    def test_q9_unknown_is_not_q12_empty(self):
        judgments = [dict(segment_id="A", scene_id="S1", relevance="unknown"),
                     dict(segment_id="B", scene_id="S2", relevance="not_relevant")]
        for predictions in ([], [{"segment_id": "B"}]):
            score = metrics.score_single_query_ranking(predictions, judgments, 1)
            self.assertEqual(score["status"], "insufficient_evidence")
            self.assertIsNone(score["empty_returned_correctly"])
            self.assertIsNone(score["R"])
        judgments[0]["relevance"] = "not_relevant"
        score = metrics.score_single_query_ranking([], judgments, 1)
        self.assertEqual(score["status"], "empty_ground_truth")
        self.assertTrue(score["empty_returned_correctly"])

"""Regression checks for the CPU pipeline and evaluation boundary."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from poc import storage
from poc.__main__ import run
from poc.describe import describe
from poc.ingest import load
from poc.search import search


class Pipeline(unittest.TestCase):
    def test_registry_keeps_advice_separate_from_observation(self):
        registry = run(["registry"])
        self.assertIn("motorcycle", registry["labels"]["objects"])
        self.assertIn("decelerating", registry["labels"]["ego_behavior"])
        self.assertIn("consider_yielding", registry["recommendations"])
        self.assertNotIn("consider_yielding", json.dumps(registry["labels"]))

    def test_multicamera_bundle_requires_unambiguous_replay_and_description(self):
        side = dict(self.normal, sensor_id="left", segment_id="other")
        data = dict(approved_for_local_use=True, rows=[self.normal, side], cameras=["front", "left"],
                    split="dev", channel=None)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "two.json"
            path.write_text(json.dumps(data))
            for command in ("replay", "describe"):
                args = [command, "--bundle", str(path), "--scene", "S-N"]
                with self.assertRaises(ValueError):
                    run(args)
                result = run(args + ["--sensor", "left", "--segment", "other"])
                self.assertEqual((result["sensor_id"], result["segment_id"]), ("left", "other"))

    def test_roundtrip_utf8_review_and_raw_report_do_not_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            sheet = Path(tmp) / "phiếu.json"
            report = Path(tmp) / "báo cáo.json"
            run(["review", "--out", str(sheet)])
            with self.assertRaises(FileExistsError):
                run(["review", "--out", str(sheet)])
            data = json.loads(sheet.read_text(encoding="utf-8"))
            data["reviewer"] = "T4-01"
            sheet.write_text(json.dumps(data), encoding="utf-8")
            run(["evaluate", "--review", str(sheet), "--raw", "--out", str(report)])
            saved = json.loads(report.read_text(encoding="utf-8"))
            self.assertEqual(saved["manual_review"]["reviewer"], "T4-01")
            self.assertEqual(saved["run"]["items"][0]["id"], "S-N")

    def test_existing_clearance_survives_only_with_its_support(self):
        advice = self.rare["recommended_ego_action"]
        for status in ("pending", "reviewed"):
            advice["review_status"] = status
            self.assertEqual(describe(self.rare, None)["recommended_ego_action"], advice)
        self.rare["observation"]["event_intervals"][0]["evidence_status"] = "unknown"
        replacement = describe(self.rare, None)["recommended_ego_action"]
        self.assertEqual(replacement["review_status"], "pending")
        self.assertEqual(replacement["reason_event_ids"], ["r2"])

    def test_speed_threshold_fixture_only_and_all_samples_required(self):
        for dataset in ("covla", "waymo_e2e", "bdd100k"):
            row = dict(self.ego, dataset_id=dataset, is_synthetic=False)
            channel = dict(self.signal, dataset_id=dataset)
            self.assertIsNone(describe(row, channel)["ego_behavior"])
        self.signal["samples"].pop(0)
        self.assertIsNone(describe(self.ego, self.signal)["ego_behavior"])

    def test_development_rows_cannot_be_evaluation(self):
        with self.assertRaises(ValueError):
            storage.split_manifest({"eval": self.rows})

    def test_unproven_event_does_not_contradict_cohort(self):
        self.rare["observation"]["event_intervals"][0]["evidence_status"] = "unknown"
        reply = search([self.rare], None, "D08")
        self.assertEqual(reply["reason_code"], "insufficient_evidence")
        self.assertEqual(reply["candidate_checks"][0]["verdict"], "unknown")

    def test_local_d1_input_has_explicit_scope_and_isolated_splits(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d1.json"
            bundle = dict(rows=self.rows, channel=self.signal, cameras=["front"], split="dev",
                          approved_for_local_use=True)
            args = ["--bundle", str(path)]
            path.write_text(json.dumps(bundle))
            self.assertEqual(run(["search", *args, "--query", "D10"])["results"][0]["scene_id"], "S-C")
            self.assertEqual(run(["splits", *args])["root_count"], 3)
            bundle["approved_for_local_use"] = False
            path.write_text(json.dumps(bundle))
            with self.assertRaises(ValueError):
                run(["validate", *args])
            bundle.update(approved_for_local_use=True, cameras=["side"])
            path.write_text(json.dumps(bundle))
            with self.assertRaises(ValueError):
                run(["validate", *args])

    def test_invalid_or_contradictory_rare_annotation_rejected(self):
        from poc.ingest import validate
        self.rare["rare_tag"]["positive"] = 70
        with self.assertRaises(ValueError):
            validate([self.rare], {"front"})

    def test_dev_report_separates_controls_and_missing_reviews(self):
        result = run(["evaluate", "--top-k", "3"])
        self.assertEqual(result["scope"], "synthetic_dev_only")
        self.assertEqual(result["manual_review"]["completed"], 0)
        self.assertEqual(len(result["queries"]), 13)
        self.assertEqual(result["queries"]["D08"]["precision_at_k"], 1 / 3)
        self.assertEqual(result["queries"]["D08"]["recall_at_k"], 1)
        self.assertIsNone(result["queries"]["D09"]["precision_at_k"])
        self.assertTrue(result["queries"]["D09"]["control_passed"])
        self.assertTrue(result["queries"]["D12"]["control_passed"])
        self.assertEqual(result["queries"]["D06"]["hits"], 1)
        self.assertEqual(result["queries"]["D13"]["hits"], 1)
        self.assertEqual(result["description"]["event_completeness"], 1)
        self.assertIsNone(result["scenes"]["S-C"]["temporal_consistency"])
        self.assertEqual(result["description"]["temporal_consistency"], 1)
        self.assertEqual(result["description"]["claim_accuracy_verifiable"], 1)
        hidden = run(["evaluate", "--hide-speed"])
        self.assertEqual(hidden["queries"]["D10"]["recall_at_k"], 0)
        self.assertLess(hidden["retrieval"]["recall_at_k"], 1)

    def test_description_metrics_resist_wrong_role_missing_and_reversed_claims(self):
        from poc.evaluation import grade_descriptions
        descriptions = [describe(row, self.signal) for row in self.rows]
        descriptions[0]["before"] = [["n2", "n1"]]
        descriptions[1]["claims"] = []
        descriptions[1]["observation_text"] = ""
        descriptions[2]["claims"][1]["target_id"] = "p1"
        descriptions[2]["claims"].append(copy.deepcopy(descriptions[2]["claims"][0]))
        by_scene, overall = grade_descriptions(descriptions)
        self.assertEqual(overall["temporal_consistency"], 0)
        self.assertIsNone(by_scene["S-R"]["claim_accuracy_verifiable"])
        self.assertEqual(by_scene["S-R"]["event_completeness"], 0)
        self.assertLess(by_scene["S-C"]["claim_accuracy_verifiable"], 1)
        self.assertLess(overall["event_completeness"], 1)

    def test_review_rejects_drift_and_keeps_unjudged_separate(self):
        from poc.evaluation import summarize_reviews
        sheet = run(["review"])
        filled = json.loads(json.dumps(sheet))
        filled["reviewer"] = "T4-04"
        filled["items"][0]["ratings"].update(accuracy="unknown", completeness="pass")
        self.assertEqual(summarize_reviews(sheet, filled)["completed"], 1)
        filled["items"][0]["output"]["scene_id"] = "wrong"
        with self.assertRaises(ValueError):
            summarize_reviews(sheet, filled)

    def test_manifest_records_revision_and_rejects_leakage(self):
        other = dict(self.normal, sensor_id="left", segment_id="part2")
        with self.assertRaises(ValueError):
            storage.split_manifest({"dev": [self.normal], "regression": [other]})
        with self.assertRaises(ValueError):
            storage.split_manifest({"dev": [self.normal], "regression": [dict(other, dataset_version="v2")]})
        manifest = run(["splits"])
        self.assertEqual(manifest["segments"][1]["split"], "dev")
        self.assertEqual(manifest["segments"][1]["dataset_version"], "fixture-v1")
        self.assertEqual(manifest["segments"][1]["scenario_groups"], ["rare", "challenging"])
        self.assertEqual(run(["registry"])["labels"]["agent_interaction"][0], "cuts_in_front_of")

    def test_day01_own_camera_and_images(self):
        rows, signal = load("day01")
        self.assertEqual(rows[0]["sensor_id"], "SIM_FIXED")
        self.assertEqual(rows[0]["end_us"], 4000000)
        self.assertEqual(run(["replay", "--fixture", "day01", "--scene", "t4_sim_001"])
                         ["preview_path"].split("/")[-1], "001_02.png")
        self.assertEqual(search(rows, signal, "Q4")["results"][0]["segment_id"], "B")
        self.assertEqual(search(rows, signal, "Q1")["results"][0]["segment_id"], "A")

    def test_hybrid_uses_both_ranks_and_preserves_gate(self):
        from poc.visual import fuse, cosine
        self.assertAlmostEqual(fuse([0.9, 0.2], [0.1, 0.7], 0)[0], 1.5)
        with self.assertRaises(ValueError):
            cosine([1, 2], [[1, 2, 3]])
        with self.assertRaises(ValueError):
            cosine([1, 2], [[0, 0]])
        result = search(self.rows, self.signal, "D08", visual_scores=[1.0, -1.0, 0.5])
        self.assertEqual([r["scene_id"] for r in result["results"]], ["S-R"])
        self.assertEqual(result["ranking"], "tfidf_clip_rrf60")
        metadata = search(self.rows, None, "D11", visual_scores=[1.0, -1.0, 0.5])
        self.assertIsNone(metadata["results"][0]["score"])

    def setUp(self):
        self.rows, self.signal = load("chapter9")
        self.normal, self.rare, self.ego = self.rows

    def test_scenario_rules_before_search(self):
        self.rare["scenario_groups"] = []
        self.assertEqual(search(self.rows, None, "D08")["results"][0]["scenario_groups"],
                         ["rare", "challenging"])
        self.rare["rare_tag"] = None
        self.assertEqual(describe(self.rare, None)["scenario_groups"], ["challenging"])
        self.assertEqual(search([self.rare], None, "D08")["reason_code"], "insufficient_evidence")
        self.ego["scenario_groups"] = []
        self.assertEqual(describe(self.ego, None)["scenario_groups"], ["interaction-heavy"])
        relations = self.ego["observation"]["agent_interaction"]
        relations[1] = dict(relations[0], event_id="duplicate")
        self.assertEqual(describe(self.ego, None)["scenario_groups"], [])
        self.normal["scenario_groups"] = []
        self.assertEqual(describe(self.normal, None)["scenario_groups"], [])

    def test_temporal_edges_require_shared_identity_and_coverage(self):
        self.rare["recommended_ego_action"] = None
        self.assertEqual(describe(self.rare, None)["before"], [["r1", "r2"]])
        item = self.rare["observation"]["event_intervals"][1]
        item["actor_id"] = "p2"
        self.assertEqual(describe(self.rare, None)["before"], [])
        item.update(actor_id="p1", gap_intervals=[dict(start_us=2000000, end_us=3000000)])
        result = describe(self.rare, None)
        self.assertEqual(result["before"], [])
        self.assertNotIn("rare", result["scenario_groups"])
        self.assertIsNone(result["recommended_ego_action"])

    def test_suggestion_grounded_without_observed_speed(self):
        self.ego["recommended_ego_action"] = None
        report = describe(self.ego, None)
        self.assertIsNone(report["ego_behavior"])
        advice = report["recommended_ego_action"]
        self.assertEqual(advice["reason_event_ids"], ["c02"])
        self.assertEqual(advice["review_status"], "pending")
        self.assertNotIn(advice["action"], report["observation_text"])
        self.ego["observation"]["event_intervals"][1]["evidence_status"] = "unknown"
        self.assertIsNone(describe(self.ego, self.signal)["recommended_ego_action"])

    def test_query_rewrite_preserves_constraints(self):
        for text in ("Tìm cảnh hiếm có người lộ ra rồi qua vạch.",
                     "Tìm cảnh hiếm có người đi bộ bước ra từ chỗ bị che rồi băng qua vạch!",
                     "  CHỈ LẤY  cảnh hiếm có người lộ ra rồi qua vạch ? "):
            result = search(self.rows, None, text)
            self.assertEqual([r["scene_id"] for r in result["results"]], ["S-R"])
        for text in ("Tìm cảnh hiếm có người không lộ ra rồi qua vạch.",
                     "Tìm cảnh hiếm có người qua vạch rồi lộ ra."):
            self.assertEqual(search(self.rows, None, text)["reason_code"], "unsupported_query")

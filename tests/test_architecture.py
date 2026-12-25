"""Acceptance examples for the local synthetic slice of the six-layer design."""
import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from poc import ingest
from poc.describe import describe
from poc.search import search
from poc.storage import export_metadata, replay


def ids(reply):
    return [r["scene_id"] for r in reply["results"]]


class Architecture(unittest.TestCase):
    def test_same_words_as_d09_scan_full_scope_unless_explicitly_restricted(self):
        query = "Tìm đoạn Ego giảm tốc khi có người bước lên vạch."
        self.assertEqual(ids(search(self.rows, self.channel, query)), ["S-C"])
        self.assertEqual(search(self.rows, self.channel, "D09")["candidates_considered"], 2)

    def test_cli_handoff_separates_testing_from_training(self):
        from poc.__main__ import run
        manifest = run(["handoff", "--fixture", "worksheet"])
        self.assertEqual(manifest["training"], [])
        self.assertEqual(len(manifest["testing"]), 2)
        self.assertNotIn("ego_recommendation", json.dumps(manifest))
        self.assertEqual(run(["replay", "--scene", "S-C"])["preview"]["frame_id"], "f02")
        self.assertIsNone(run(["describe", "--scene", "S-C", "--hide-speed"])["ego_behavior"])

    def setUp(self):
        self.rows, self.channel = ingest.load("chapter9")
        self.normal, self.rare, self.ego = self.rows

    def test_both_worksheet_languages_keep_evidence_and_open_bounds(self):
        for lang in ("vi", "en"):
            rows, signal = ingest.load("worksheet", lang)
            self.assertIsNone(signal)
            a, b = rows
            self.assertEqual(a["sensor_id"], "CAM_FRONT_DEMO")
            self.assertEqual(a["observation"]["event_intervals"][0]["start_us"], None)
            self.assertEqual(a["observation"]["event_intervals"][1]["end_us"], None)
            self.assertEqual(b["observation"]["ego"]["evidence_status"], "unknown")
            self.assertEqual(replay(rows, "SIM-A")["preview"]["frame_id"], "SIM-A-F02")
            self.assertEqual(ids(search(rows, signal, "Q1")), ["SIM-A"])
            self.assertEqual(ids(search(rows, signal, "Q4")), ["SIM-B"])
            self.assertEqual(search(rows, signal, "D09")["reason_code"], "insufficient_evidence")
            self.assertEqual(ids(search(rows, signal, "D05")), ["SIM-A"])

    def test_adapter_does_not_invent_support(self):
        for change in [
            lambda a: a["events"][0].update(label="E10"),
            lambda a: a["events"][0].update(subject_id="ghost"),
            lambda a: a["events"][0].update(start_us=0.0),
            lambda a: a["events"][1].update(evidence_ids=["foreign"]),
            lambda a: a["evidence"][0].update(timestamp_us=False),
            lambda a: a["controls"][0].update(status="unknown", value=None),
        ]:
            a = ingest.worksheet("vi")[0]
            change(a)
            with self.assertRaises(ValueError):
                ingest.adapt(a)

    def test_strict_nested_types_keys_and_times(self):
        for change in [
            lambda a: a["frames"][0].update(frame_idx=False),
            lambda a: a["frames"][1].update(timestamp_us=1000000.0),
            lambda a: a["frames"][2].update(timestamp_us=4000000),
            lambda a: a["frames"][1].update(frame_idx=0),
            lambda a: a["observation"]["traffic_control"][0].update(target_id="ghost"),
            lambda a: a["observation"]["objects"][0]["provenance"].update(frame_indices=[2.0]),
            lambda a: a["observation"]["event_intervals"][0]["observed_intervals"][0].update(start_us=0.0),
            lambda a: a["observation"]["event_intervals"][0].update(
                gap_intervals=[dict(start_us=0, end_us=100, reason="occlusion")]),
            lambda a: a.update(representative_frame_idx=55),
            lambda a: a.update(answer="S-N"),
        ]:
            sample = copy.deepcopy(self.normal)
            change(sample)
            with self.assertRaises(ValueError):
                ingest.validate([sample], {"front"})

    def test_camera_is_part_of_key(self):
        side = dict(self.normal, sensor_id="left")
        ingest.validate([self.normal, side], {"front", "left"})
        with self.assertRaises(ValueError):
            ingest.validate([self.normal, side], {"front"})
        with self.assertRaises(ValueError):
            ingest.validate([self.normal, self.normal], {"front"})

    def test_order_swap_same_vocabulary(self):
        swapped = copy.deepcopy(self.normal)
        swapped.update(scene_id="reverse")
        x, y = swapped["observation"]["event_intervals"]
        x["label"], y["label"] = y["label"], x["label"]
        pool = [self.normal, swapped]
        self.assertEqual(ids(search(pool, None, "D05")), ["S-N"])
        self.assertEqual(ids(search(pool, None, "D06")), ["reverse"])
        swapped["observation"]["objects"].append(dict(swapped["observation"]["objects"][0], agent_id="p2"))
        y.update(actor_id="p2", tracklet_ids=["p2-t1"])
        self.assertEqual(ids(search(pool, None, "D06")), [])

    def test_coverage_gap_does_not_prove_full_duration(self):
        b = ingest.load("worksheet")[0][1]
        event = b["observation"]["event_intervals"][0]
        event.update(tracklet_ids=["t1", "t2"], gap_intervals=[
            dict(start_us=1000000, end_us=2000000, reason="occlusion")],
            observed_intervals=[dict(start_us=0, end_us=1000000), dict(start_us=2000000, end_us=3000000)])
        ingest.validate([b], {"CAM_FRONT_DEMO"})
        reply = search([b], None, "Q4")
        self.assertEqual(reply["reason_code"], "insufficient_evidence")
        self.assertEqual(reply["candidate_checks"][0]["verdict"], "unknown")

    def test_unresolved_start_bounds_do_not_prove_full_duration(self):
        b = ingest.load("worksheet")[0][1]
        event = b["observation"]["event_intervals"][0]
        event["start_bounds_us"] = [0, 500000]
        ingest.validate([b], {"CAM_FRONT_DEMO"})
        self.assertEqual(search([b], None, "Q4")["reason_code"], "insufficient_evidence")

    def test_evidence_must_intersect_observed_time(self):
        self.normal["observation"]["event_intervals"][0]["provenance"]["frame_indices"] = [3]
        with self.assertRaises(ValueError):
            ingest.validate([self.normal], {"front"})

    def test_misplaced_telemetry_cannot_be_used_as_aligned_evidence(self):
        self.ego["observation"]["ego"]["provenance"]["frame_indices"] = [0, 1]
        with self.assertRaises(ValueError):
            ingest.validate([self.ego], {"front"})

    def test_d13_requires_correct_light_target_and_en_query_matches(self):
        red = self.ego["observation"]["traffic_control"][0]
        red.update(label="red_light", target_id="ego")
        self.assertEqual(ids(search([self.ego], None, "D13")), [])
        red["target_id"] = "m1"
        self.assertEqual(ids(search([self.ego], None, "D13")), ["S-C"])
        rows, _ = ingest.load("worksheet", "en")
        self.assertEqual(ids(search(rows, None,
            "Find segments where a pedestrian is crossing the street on a crosswalk.", lang="en")), ["SIM-A"])

    def test_metadata_has_no_score_and_keeps_key_order(self):
        other = dict(self.rare, scene_id="A")
        actual = search([self.rare, other], None, "D11")
        self.assertEqual(ids(actual), ["A", "S-R"])
        self.assertTrue(all(r["score"] is None for r in actual["results"]))

    def test_track_cannot_belong_to_two_people(self):
        self.ego["observation"]["event_intervals"][0]["tracklet_ids"] = ["p1-t1"]
        with self.assertRaises(ValueError):
            ingest.validate([self.ego], {"front"})

    def test_raw_channel_overrides_cached_claim_and_advice(self):
        good = search(self.rows, self.channel, "D10", k=1)
        self.assertEqual(ids(good), ["S-C"])
        self.assertEqual(good["candidates_considered"], 3)
        self.ego["recommended_ego_action"]["condition"] = "SECRET"
        self.ego["observation"]["observation_text"] = "SECRET"
        self.assertEqual(search(self.rows, self.channel, "D10", k=1), good)
        self.assertNotIn("SECRET", json.dumps(good))
        self.assertNotIn("giảm tốc", describe(self.ego, None)["observation_text"])
        self.assertEqual(search(self.rows, None, "D10")["reason_code"], "insufficient_evidence")
        self.assertEqual(search([self.ego], dict(self.channel, scene_id="other"), "D10")["results"], [])
        for sample in self.channel["samples"]:
            sample.update(speed_mps=8)
        no = search([self.ego], self.channel, "D10")
        self.assertEqual(no["reason_code"], "no_match")
        self.assertEqual(no["candidate_checks"][0]["verdict"], "contradicted")
        self.assertEqual(search(self.rows, self.channel, "D10")["reason_code"], "insufficient_evidence")

    def test_description_uses_specific_interaction_once_and_orders_the_verified_ego_fact(self):
        result = describe(self.ego, self.channel)
        text = result["observation_text"]
        self.assertEqual(text.count("nhập làn"), 1)
        self.assertEqual(text.count("dừng"), 1)
        self.assertLess(text.index("Ego giảm tốc"), text.index("dừng gần"))
        self.assertIn("Xe máy m1 nhập làn trước Ego.", text)
        refs = {c["event_id"] for c in result["claims"]}
        self.assertTrue({"c01", "i1", "c03", "i2", "g1"} <= refs)
        self.assertNotIn("consider_yielding", text)
        self.assertEqual(result["ego_status"], "supported")
        self.assertEqual(describe(self.ego, None)["ego_status"], "unknown")

    def test_telemetry_missing_samples_or_invalid_types(self):
        self.channel["samples"].pop(3)
        self.assertEqual(search(self.rows, self.channel, "D10")["results"], [])
        self.channel["samples"][0]["sample_idx"] = True
        with self.assertRaises(ValueError):
            ingest.validate_channel(self.channel)

    def test_rare_temporal_query_and_replay(self):
        reply = search(self.rows, self.channel, "Chỉ lấy cảnh hiếm có người lộ ra rồi qua vạch.", k=3)
        self.assertEqual(ids(reply), ["S-R"])
        result = reply["results"][0]
        self.assertEqual(result["event_ids"], ["r1", "r2"])
        self.assertEqual(result["preview"]["timestamp_us"], 2000000)
        self.assertEqual(result["preview"]["frame_id"], "f02")
        self.assertEqual(result["rare_tag"]["eligible"], 100)
        self.assertEqual(result["playback_us"], [0, 4000000])
        self.assertEqual(result["event_us"], [1000000, 4000000])
        self.rare["rare_tag"]["positive"] = 50
        self.assertEqual(ids(search(self.rows, self.channel, "D08")), [])

    def test_deduplicate_before_k_and_reject_ambiguous_replay(self):
        duplicate = dict(self.rare, segment_id="other-window")
        self.assertEqual(ids(search(self.rows + [duplicate], self.channel, "D08")), ["S-R"])
        with self.assertRaises(ValueError):
            replay(self.rows + [duplicate], "S-R")
        with self.assertRaises(ValueError):
            replay(self.rows, "wrong")
        self.assertEqual(replay(self.rows, "S-N")["media_status"], "timeline_only")

    def test_metadata_sort_and_ambiguous_question(self):
        self.assertEqual(ids(search(self.rows, None, "D11")), ["S-R"])
        self.assertEqual(search(self.rows, None, "Q5")["candidates_considered"], 0)
        self.assertEqual(search(self.rows, None, "Xe đó đi thế nào?")["reason_code"], "clarification_needed")
        with self.assertRaises(ValueError):
            search(self.rows, None, "Q1", k=0)

    @unittest.skipUnless(importlib.util.find_spec("duckdb"), "optional Parquet backend")
    def test_metadata_roundtrip_without_labels_or_advice(self):
        import duckdb
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "metadata.parquet"
            export_metadata(self.rows, path)
            table = duckdb.read_parquet(str(path))
            self.assertEqual(table.filter("scene_id = 'S-R'").project("segment_id").fetchall(), [("S-R-01",)])
            self.assertFalse({"recommended_ego_action", "query_id", "answer"} & set(table.columns))
            with self.assertRaises(FileExistsError):
                export_metadata(self.rows, path)

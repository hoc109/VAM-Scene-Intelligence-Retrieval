"""Kiểm chứng kỹ thuật Phase 1, không phụ thuộc vào 15 mẫu riêng."""
import copy
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scene04 import LAB, TEAM, SCHEMA, EVENTS, load, read, migrate_example, validate
from evidence import probe, YES, NO, UNKNOWN, CROSS
sys.path.insert(0, str(TEAM / "T4-04"))
from check_integrity_and_metrics import score_scene_to_text_claims, score_single_query_ranking
from check_integrity_and_metrics import validate_scene_records

FIXTURES = LAB / "mau"


class Contract(unittest.TestCase):
    def setUp(self):
        self.n, self.r, self.c = load(FIXTURES / "canh-0.4.json")
        self.signal = load(FIXTURES / "sim-speed-01.json")

    def test_design_schema_and_five_json_blocks(self):
        text = read(TEAM / "Team4_Research_and_Technical_Design.md")
        chapter = text.split('id="ch09" name=', 1)[1].split('id="ch10" name=', 1)[0]
        fence = chr(96)*3
        blocks = re.findall(fence + r"json\n(.*?)\n" + fence, chapter, re.S)
        self.assertEqual(list(map(json.loads, blocks)),
                         [load(SCHEMA), self.n, self.r, self.c, self.signal])
        validate([self.n, self.r, self.c])
        self.assertFalse(validate_scene_records([self.n, self.r, self.c])[0])
        fields = load(SCHEMA)["$defs"]["observation"]["properties"]
        labels = set()
        for field in ("event_intervals", "traffic_control"):
            labels.update(fields[field]["items"]["allOf"][1]["properties"]["label"]["enum"])
        self.assertLessEqual(set(EVENTS.values()), labels)

    def test_migrate_four_legacy_worksheets(self):
        for lang in ("", "-en"):
            for version in ("", "-0.2"):
                old = load(FIXTURES / f"canh{version}{lang}.json")
                new = [migrate_example(r) for r in old]
                validate(new)
                if version:
                    self.assertEqual(new, load(FIXTURES / f"ab-0.4{lang}.json"))
                self.assertEqual([x["caption"] for x in old],
                                 [x["observation"]["observation_text"] for x in new])
                self.assertTrue(all(x["recommended_ego_action"] is None for x in new))

    def test_p103_reject_bad_inputs(self):
        e = ["observation", "event_intervals", 0]
        for path, bad in [
            (["frames", 0, "frame_idx"], False), (["frames", 1, "frame_idx"], 1.0),
            (["frames", 1, "timestamp_us"], 1000000.0), (["frames", 1, "timestamp_us"], 1.5),
            (["frames", 1, "frame_idx"], 0), (["frames", 1, "timestamp_us"], 4000000),
            (["frames", 1, "frame_id"], "f00"), (["sensor_id"], "  "),
            (["representative_frame_idx"], 20), (["answer"], "yes"),
            (e+["start_us"], 3000000), (e+["end_us"], 5000000), (e+["actor_id"], "alien"),
            (e+["provenance","frame_indices"], [2.0]), (e+["provenance","frame_indices"], [40]),
            (e+["observed_intervals",0,"end_us"], 2.0),
            (e+["gap_intervals"], [dict(start_us=0, end_us=1, reason="lost_track")]),
            (e+["start_bounds_us"], [0, 1000]),
            (["observation","ego","ego_behavior"], "decelerating"),
            (["observation","ego","evidence_status"], "supported"),
            (["observation","recommended_ego_action"], None)
        ]:
            with self.subTest(path=path, bad=bad):
                row = copy.deepcopy(self.n)
                cur = row
                for key in path[:-1]:
                    cur = cur[key]
                cur[path[-1]] = bad
                with self.assertRaises(ValueError):
                    validate([row])

    def test_demo_times_and_cameras(self):
        import tempfile
        sys.path.insert(0, str(TEAM / "T4-02"))
        from Day01.run_demo import load_captions
        src = TEAM / "samples/day01"
        raw = load(src / "segments.json")
        for row in raw:
            for f in row["frames"]:
                f["path"] = str(src / f["path"])
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "synthetic.json"
            for bad in (False, 1000000.5, 1000000.0):
                altered = copy.deepcopy(raw)
                altered[0]["frames"][1]["timestamp_us"] = bad
                path.write_text(json.dumps(altered), encoding="utf-8")
                with self.assertRaises(ValueError):
                    load_captions(path)
            raw[1].update(scene_id=raw[0]["scene_id"], sensor_id="rear")
            path.write_text(json.dumps(raw), encoding="utf-8")
            self.assertEqual(set(load_captions(path)), {"A","B"})
            del raw[0]["sensor_id"]
            path.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_captions(path)

    def test_camera_and_refs(self):
        other = copy.deepcopy(self.n)
        with self.assertRaises(ValueError):
            validate([self.n, other])
        other["sensor_id"] = "rear"
        validate([self.n, other])
        del other["sensor_id"]
        with self.assertRaises(ValueError):
            validate([other])
        self.c["observation"]["ego"]["provenance"]["source_type"] = "manual"
        with self.assertRaises(ValueError):
            validate([self.c])

    def test_snapshot_no_fake_clock(self):
        row = copy.deepcopy(self.n)
        row.update(time_basis="snapshot", start_us=None, end_us=None, representative_frame_idx=0,
                   frames=[dict(frame_id="view", frame_idx=0, timestamp_us=None)])
        obs = row["observation"]
        obs.update(objects=[], event_intervals=[], traffic_control=[], observation_text="")
        obs["ego"]["provenance"]["frame_indices"] = [0]
        validate([row])
        row["frames"][0]["timestamp_us"] = 0
        with self.assertRaises(ValueError):
            validate([row])

    def test_d05_d06_order_swap(self):
        rev = copy.deepcopy(self.n)
        left, right = rev["observation"]["event_intervals"]
        left["label"], right["label"] = right["label"], left["label"]
        for q, expected in (("D05", [YES, NO]), ("D06", [NO, YES])):
            checks = probe(q, [self.n, rev])["candidate_checks"]
            self.assertEqual([x["verdict"] for x in checks], expected)
        left["actor_id"] = "other"
        self.assertEqual(probe("D06", [rev])["results"], [])

    def test_d08_d09_d10_d12(self):
        corpus = [self.n, self.r, self.c]
        self.assertEqual(probe("D08", corpus)["results"], ["S-R"])
        self.assertEqual(probe("D09", corpus[:2])["reason_code"], "insufficient_evidence")
        self.assertEqual(probe("D12", corpus)["reason_code"], "clarification_needed")
        self.assertEqual(probe("D10", corpus, self.signal)["results"], ["S-C"])
        self.c["recommended_ego_action"] = None
        self.assertEqual(probe("D10", corpus, self.signal)["results"], ["S-C"])
        self.assertEqual(probe("D10", [self.c])["reason_code"], "insufficient_evidence")
        for v in self.signal["samples"]:
            v["speed_mps"] = 8
        self.assertEqual(probe("D10", [self.c], self.signal)["reason_code"], "no_match")
        self.signal["unit"] = "km/h"
        self.assertEqual(probe("D10", [self.c], self.signal)["reason_code"], "insufficient_evidence")

    def test_d13_directed_light(self):
        light = self.c["observation"]["traffic_control"][0]
        light.update(label="red_light", target_id="m1")
        validate([self.c])
        self.assertEqual(probe("D13", [self.c])["results"], ["S-C"])
        light["target_id"] = "ego"
        self.assertEqual(probe("D13", [self.c])["results"], [])
        for bad in (None, "ghost"):
            light["target_id"] = bad
            with self.assertRaises(ValueError):
                validate([self.c])

    def crossing_pair(self):
        obs = self.n["observation"]
        first, second = obs["event_intervals"]
        first["label"] = CROSS
        obs["objects"].append(dict(obs["objects"][0], agent_id="p2"))
        second.update(actor_id="p2", tracklet_ids=["p2-t1"])
        return first, second

    def test_e19_distinct_people_positive_overlap(self):
        first, second = self.crossing_pair()
        self.assertEqual(probe("E19", [self.n])["results"], [])
        first["end_us"] = first["observed_intervals"][0]["end_us"] = 3000000
        validate([self.n])
        self.assertEqual(probe("E19", [self.n])["results"], ["S-N"])
        self.n["observation"]["event_intervals"].reverse()
        self.assertEqual(probe("E19", [self.n])["results"], ["S-N"])
        second["actor_id"] = "p1"
        self.assertEqual(probe("E19", [self.n])["results"], [])

    def test_e19_tracking_overlap_does_not_extend_actions(self):
        first, second = self.crossing_pair()
        # Hai lượt qua vạch [0, 2) và [2, 4) chỉ chạm biên dù theo dõi lâu hơn.
        for stop, start in ((3000000, 2000000), (2000000, 1000000), (3000000, 1000000)):
            with self.subTest(stop=stop, start=start):
                first["observed_intervals"][0]["end_us"] = stop
                second["observed_intervals"][0]["start_us"] = start
                validate([self.n])
                self.assertEqual(probe("E19", [self.n])["results"], [])

    def test_e19_requires_observation_during_shared_action(self):
        first, second = self.crossing_pair()
        first.update(end_us=3000000,
                     observed_intervals=[dict(start_us=0, end_us=2000000),
                                         dict(start_us=3000000, end_us=4000000)],
                     gap_intervals=[dict(start_us=2000000, end_us=3000000, reason="occlusion")])
        validate([self.n])
        self.assertEqual(probe("E19", [self.n])["reason_code"], "insufficient_evidence")
        # Quan sát lại ở khoảng thứ hai, giao dương đúng 1 µs.
        first["end_us"] = 3000001
        first["provenance"]["frame_indices"].append(3)
        validate([self.n])
        self.assertEqual(probe("E19", [self.n])["results"], ["S-N"])
        second["start_us"] = None
        validate([self.n])
        self.assertEqual(probe("E19", [self.n])["candidate_checks"][0]["verdict"], UNKNOWN)

    def test_q11_shared_object_and_time(self):
        obs = self.n["observation"]
        base = obs["objects"][0]
        obs["objects"] = [dict(base, agent_id=i, label=k) for i, k in
                          (("box", "object"), ("other", "object"), ("van", "truck"), ("bike", "motorcycle"))]
        obs["observation_text"] = "Vật rơi từ xe tải xuống làn. Xe máy đi vòng qua vật đó."
        obs["traffic_control"] = []
        drop, avoid = obs["event_intervals"]
        drop.update(label="fall_from_vehicle", actor_id="box", target_id="van", tracklet_ids=["box-t"])
        avoid.update(label="avoid_object", actor_id="bike", target_id="box", tracklet_ids=["bike-t"])
        validate([self.n])
        self.assertEqual(probe("Q11", [self.n])["results"], ["S-N"])
        avoid["target_id"] = "other"
        validate([self.n])
        self.assertEqual(probe("Q11", [self.n])["results"], [])
        for target in (None, "van", "ghost"):
            avoid["target_id"] = target
            with self.assertRaises(ValueError):
                validate([self.n])
        avoid["target_id"] = "box"
        avoid["start_us"], drop["end_us"] = 1000000, 3000000
        validate([self.n])
        self.assertEqual(probe("Q11", [self.n])["results"], [])

    def test_reg01_tracking_is_not_proof_of_standing_throughout(self):
        row = load(FIXTURES / "ab-0.4.json")[1]
        for change in (dict(start_us=1000000), dict(end_us=2000000),
                       dict(start_bounds_us=[0, 1000000]), dict(end_bounds_us=[2000000, 3000000])):
            with self.subTest(change=change):
                sample = copy.deepcopy(row)
                sample["observation"]["event_intervals"][0].update(change)
                validate([sample])
                self.assertEqual(probe("REG-01", [sample])["reason_code"], "insufficient_evidence")
        row["observation"]["event_intervals"][0].update(start_us=0, end_us=3000000)
        validate([row])
        self.assertEqual(probe("REG-01", [row])["results"], ["SIM-B"])

    def test_reg01_gap(self):
        row = load(FIXTURES / "ab-0.4.json")[1]
        self.assertEqual(probe("REG-01", [row])["results"], ["SIM-B"])
        event = row["observation"]["event_intervals"][0]
        event.update(observed_intervals=[dict(start_us=0,end_us=1000000),
                                         dict(start_us=2000000,end_us=3000000)],
                     gap_intervals=[dict(start_us=1000000,end_us=2000000,reason="occlusion")])
        validate([row])
        self.assertEqual(probe("REG-01", [row])["candidate_checks"][0]["verdict"], UNKNOWN)


class Evaluation(unittest.TestCase):
    def test_q9_vs_q12(self):
        for status in (True, False):
            pool = [dict(segment_id="A",scene_id="S1",relevance="unknown"),
                    dict(segment_id="B",scene_id="S2",relevance="not_relevant")]
            for predicted in ([], [{"segment_id":"A"}]):
                result = score_single_query_ranking(predicted, pool, 3, status)
                self.assertEqual(result["status"], "insufficient_evidence")
                for field in ("R", "empty_returned_correctly", "precision_at_k", "recall_at_k"):
                    self.assertIsNone(result[field])
        pool[0]["relevance"] = "not_relevant"
        self.assertTrue(score_single_query_ranking([],pool,3)["empty_returned_correctly"])
        self.assertFalse(score_single_query_ranking([{"segment_id":"A"}],pool,3)["empty_returned_correctly"])
        self.assertEqual(score_single_query_ranking([],pool,3,False)["status"], "incomplete_pool")
        self.assertEqual(score_single_query_ranking([],[],3)["status"], "incomplete_pool")
        self.assertEqual(score_single_query_ranking([{"segment_id":"Z"}],pool,3)["status"], "unjudged_prediction")

    def test_five_metrics(self):
        gold = [dict(scene_id=k,segment_id=k,gt_event_uid=k,relevance="relevant") for k in "ABCD"]
        for ids in ("AB", "AAB"):
            stats = score_single_query_ranking([dict(segment_id=k) for k in ids],gold,3)
            self.assertEqual((stats["precision_at_k"],stats["recall_at_k"]),(2/3,2/4))
        self.assertEqual(score_single_query_ranking([],gold,3)["recall_at_k"],0)
        gen = score_scene_to_text_claims(["correct"]*4+["wrong","unknown","unknown"],3,2,4,2)
        self.assertEqual([gen[k] for k in ("claim_accuracy_verifiable","event_completeness",
                                          "temporal_consistency")],[4/5,2/3,2/4])
        with self.assertRaises(ValueError):
            score_single_query_ranking([],gold,True)

    def test_split_and_intents(self):
        text = read(TEAM / "Team4_Research_and_Technical_Design.md")
        q = text.split("### 10.1 ")[1].split("### 10.2 ")[0]
        ids = re.findall(r"^\| (D\d\d|E\d\d|REG-01)\b", q, re.M)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), {"REG-01"} | {f"D{i:02d}" for i in range(1,14)}
                         | {f"E{i:02d}" for i in range(2,20)})
        vi, en = [load(FIXTURES / name) for name in ("truy-van.json","truy-van-en.json")]
        self.assertEqual([(r["query_id"], r["family"]) for r in vi],
                         [(r["query_id"], r["family"]) for r in en])


if __name__ == "__main__":
    unittest.main()

"""Công cụ dành cho T4-04 (Lead) & T4-03:
1. Kiểm tra toàn vẹn logic sâu hơn JSON Schema cho bản ghi cảnh (02-schema.md Mục 5).
2. Tính chỉ số đánh giá Scene-to-Text và Text-to-Scene (Precision@K, Recall@K, Hit@K,
   Trả rỗng đúng, tIoU và ghép 1-1 chống đếm trùng sự kiện theo 06-danh-gia.md).
3. Chạy self-test kiểm chứng 7 ca lỗi giả định và các bài tính mẫu trong tài liệu nhóm.
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
NGHIEN_CUU = HERE.parent / "Nghien-cuu"
DEFAULT_SCHEMA = NGHIEN_CUU / "scene.schema.json"
LEGACY_SCHEMA = NGHIEN_CUU / "scene-legacy.schema.json"
DEFAULT_SCENES = NGHIEN_CUU / "mau" / "canh.json"
DEFAULT_SCENES_EN = NGHIEN_CUU / "mau" / "canh-en.json"
DEFAULT_SCENES_V02 = NGHIEN_CUU / "mau" / "canh-0.2.json"
DEFAULT_SCENES_V02_EN = NGHIEN_CUU / "mau" / "canh-0.2-en.json"

ALLOWED_LANGUAGES = {"vi", "en"}

ALLOWED_ENTITY_KINDS_V01 = {
    "ego",
    "pedestrian",
    "car",
    "motorcycle",
    "bicycle",
    "truck",
    "bus",
    "crosswalk",
    "traffic_light",
    "traffic_sign",
    "stop_line",
    "lane_marking",
    "lane",
    "object",
}

ALLOWED_EVENT_LABELS_V01 = {f"E{i:02d}" for i in range(1, 11)}

FORBIDDEN_INDEX_FIELDS = {
    "query_id",
    "relevance",
    "is_relevant",
    "ground_truth",
    "qrels",
    "expected_queries",
}


def temporal_iou(start_a: int, end_a: int, start_b: int, end_b: int) -> float:
    """Tính tIoU trên hai khoảng nửa mở [start, end)."""
    if end_a <= start_a or end_b <= start_b:
        raise ValueError(f"Khoảng thời gian không hợp lệ: [{start_a}, {end_a}) vs [{start_b}, {end_b})")
    inter = max(0, min(end_a, end_b) - max(start_a, start_b))
    if inter == 0:
        return 0.0
    union = (end_a - start_a) + (end_b - start_b) - inter
    return inter / union


def validate_scene_records(
    records: list[dict[str, Any]],
    schema: dict[str, Any] | None = None,
) -> tuple[list[str], list[str]]:
    """Trả về (errors, warnings) cho mảng bản ghi cảnh theo chuẩn 01-taxonomy & 02-schema."""
    errors: list[str] = []
    warnings: list[str] = []

    import jsonschema as jsonschema_mod

    if not isinstance(records, list) or not records:
        return ["Tệp bản ghi cảnh phải là mảng JSON khác rỗng."], warnings

    if any(isinstance(rec, dict) and rec.get("schema_version") == "0.4" for rec in records):
        sys.path.insert(0, str(HERE.parent / "T4-03"))
        try:
            from scene04 import validate
            validate(records, schema)
        except (ValueError, ImportError) as exc:
            errors.append(str(exc))
        finally:
            sys.path.pop(0)
        return errors, warnings
    if schema is None:
        schema = json.loads(LEGACY_SCHEMA.read_text(encoding="utf-8"))

    seen_segment_ids: set[str] = set()
    scene_to_segments: dict[tuple[str, str], list[str]] = defaultdict(list)

    for idx, rec in enumerate(records):
        prefix = f"Record[{idx}]"
        if not isinstance(rec, dict):
            errors.append(f"{prefix}: Phải là JSON object.")
            continue

        seg_id = rec.get("segment_id", f"#{idx}")
        prefix = f"Segment[{seg_id}]"

        # 1. Chống lộ đáp án vào dữ liệu chỉ mục
        leaked = FORBIDDEN_INDEX_FIELDS.intersection(rec.keys())
        if leaked:
            errors.append(f"{prefix}: Chứa trường bị cấm trong bản ghi cảnh/chỉ mục: {sorted(leaked)}")

        # 2. Kiểm tra JSON Schema Draft 2020-12 nếu có
        if jsonschema_mod is not None and schema is not None:
            validator = jsonschema_mod.Draft202012Validator(schema)
            for err in validator.iter_errors(rec):
                loc = ".".join(str(p) for p in err.absolute_path) or "<root>"
                errors.append(f"{prefix} [schema:{loc}]: {err.message}")

        # 3. Định danh & khóa
        if isinstance(seg_id, str):
            if seg_id in seen_segment_ids:
                errors.append(f"{prefix}: Trùng lặp segment_id '{seg_id}'.")
            seen_segment_ids.add(seg_id)

        ds_ver = rec.get("dataset_version")
        sc_id = rec.get("scene_id")
        if isinstance(ds_ver, str) and isinstance(sc_id, str):
            scene_to_segments[(ds_ver, sc_id)].append(str(seg_id))

        # 4. Khoảng thời gian của đoạn
        start_us = rec.get("start_us")
        end_us = rec.get("end_us")
        if not (isinstance(start_us, int) and isinstance(end_us, int)):
            errors.append(f"{prefix}: start_us và end_us phải là số nguyên microgiây.")
            continue
        if start_us < 0 or start_us >= end_us:
            errors.append(f"{prefix}: Vi phạm 0 <= start_us < end_us ({start_us} vs {end_us}).")

        # 5. Kiểm tra evidence & khung đại diện
        evidences = rec.get("evidence")
        evidence_map: dict[str, dict[str, Any]] = {}
        source_ref_times: dict[str, list[int]] = defaultdict(list)
        if not isinstance(evidences, list) or not evidences:
            errors.append(f"{prefix}: Mảng 'evidence' bắt buộc có ít nhất 1 phần tử.")
        else:
            for ev in evidences:
                if not isinstance(ev, dict):
                    continue
                eid = ev.get("evidence_id")
                ts = ev.get("timestamp_us")
                sref = ev.get("source_ref")
                if not isinstance(eid, str) or not eid.strip():
                    errors.append(f"{prefix}: evidence thiếu evidence_id hợp lệ.")
                    continue
                if eid in evidence_map:
                    errors.append(f"{prefix}: Trùng evidence_id '{eid}'.")
                evidence_map[eid] = ev
                if not isinstance(ts, int) or not (start_us <= ts < end_us):
                    errors.append(
                        f"{prefix}: evidence '{eid}' có timestamp_us={ts} nằm ngoài cửa sổ [{start_us}, {end_us})."
                    )
                elif isinstance(sref, str):
                    source_ref_times[sref].append(ts)

        rep_frame = rec.get("representative_frame_id")
        if rep_frame is not None:
            if not isinstance(rep_frame, str) or rep_frame not in source_ref_times:
                errors.append(
                    f"{prefix}: representative_frame_id='{rep_frame}' không khớp với source_ref hợp lệ nào trong evidence."
                )

        # 6. Kiểm tra entities
        entity_map: dict[str, str] = {}
        for ent in rec.get("entities", []) or []:
            if not isinstance(ent, dict):
                continue
            ent_id = ent.get("entity_id")
            kind = ent.get("kind")
            if not isinstance(ent_id, str) or not ent_id.strip():
                errors.append(f"{prefix}: entity thiếu entity_id.")
                continue
            if ent_id in entity_map:
                errors.append(f"{prefix}: Trùng entity_id '{ent_id}'.")
            entity_map[ent_id] = str(kind)
            if kind not in ALLOWED_ENTITY_KINDS_V01:
                warnings.append(
                    f"{prefix}: entity '{ent_id}' dùng kind='{kind}' chưa có trong Controlled Vocabulary v0.1."
                )
            for evid in ent.get("evidence_ids", []) or []:
                if evid not in evidence_map:
                    errors.append(f"{prefix}: entity '{ent_id}' trỏ tới evidence_id không tồn tại '{evid}'.")

        # 7. Kiểm tra context & controls
        for section_name in ("context", "controls"):
            for item in rec.get(section_name, []) or []:
                if not isinstance(item, dict):
                    continue
                iname = item.get("name", "?")
                st = item.get("status")
                val = item.get("value")
                a_start = item.get("start_us")
                a_end = item.get("end_us")
                ev_ids = item.get("evidence_ids", [])
                if not (isinstance(a_start, int) and isinstance(a_end, int) and start_us <= a_start < a_end <= end_us):
                    errors.append(
                        f"{prefix}: {section_name} '{iname}' có khoảng [{a_start}, {a_end}) không hợp lệ trong [{start_us}, {end_us})."
                    )
                if st in ("observed", "absent"):
                    if not isinstance(val, str) or not val.strip() or not ev_ids:
                        errors.append(
                            f"{prefix}: {section_name} '{iname}' có status='{st}' nhưng thiếu value chuỗi hoặc evidence_ids."
                        )
                elif st in ("unknown", "not_applicable"):
                    if val is not None:
                        errors.append(f"{prefix}: {section_name} '{iname}' có status='{st}' nhưng value không phải null.")
                for evid in ev_ids or []:
                    if evid not in evidence_map:
                        errors.append(f"{prefix}: {section_name} '{iname}' trỏ tới evidence_id lạ '{evid}'.")
                if section_name == "controls":
                    ctrl_ent = item.get("entity_id")
                    if ctrl_ent not in entity_map:
                        errors.append(f"{prefix}: control '{iname}' trỏ tới entity_id không tồn tại '{ctrl_ent}'.")

        # 8. Kiểm tra gaps
        gaps_by_subject: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for gap in rec.get("gaps", []) or []:
            if not isinstance(gap, dict):
                continue
            subj = gap.get("subject_id")
            g_start = gap.get("start_us")
            g_end = gap.get("end_us")
            if subj not in entity_map:
                errors.append(f"{prefix}: gap trỏ tới subject_id không tồn tại '{subj}'.")
            if not (isinstance(g_start, int) and isinstance(g_end, int) and start_us <= g_start < g_end <= end_us):
                errors.append(f"{prefix}: gap của '{subj}' có khoảng [{g_start}, {g_end}) không hợp lệ.")
            elif isinstance(subj, str):
                gaps_by_subject[subj].append((g_start, g_end))

        # 9. Kiểm tra events
        event_map: dict[str, dict[str, Any]] = {}
        for ev in rec.get("events", []) or []:
            if not isinstance(ev, dict):
                continue
            ev_id = ev.get("event_id")
            label = ev.get("label")
            subj = ev.get("subject_id")
            e_start = ev.get("start_us")
            e_end = ev.get("end_us")
            if not isinstance(ev_id, str) or not ev_id.strip():
                errors.append(f"{prefix}: event thiếu event_id.")
                continue
            if ev_id in event_map:
                errors.append(f"{prefix}: Trùng event_id '{ev_id}'.")
            event_map[ev_id] = ev

            if label not in ALLOWED_EVENT_LABELS_V01:
                errors.append(f"{prefix}: event '{ev_id}' dùng nhãn '{label}' ngoài danh mục v0.1 (E01–E10).")
            if subj not in entity_map:
                errors.append(f"{prefix}: event '{ev_id}' có subject_id='{subj}' không tồn tại trong entities.")
            if not (isinstance(e_start, int) and isinstance(e_end, int) and start_us <= e_start < e_end <= end_us):
                errors.append(
                    f"{prefix}: event '{ev_id}' có khoảng [{e_start}, {e_end}) không hợp lệ trong [{start_us}, {end_us})."
                )
            elif isinstance(subj, str):
                for g_start, g_end in gaps_by_subject.get(subj, []):
                    if max(e_start, g_start) < min(e_end, g_end):
                        errors.append(
                            f"{prefix}: event '{ev_id}' của '{subj}' chồng lấn khoảng mất quan sát gap [{g_start}, {g_end})."
                        )
            for rel in ev.get("relations", []) or []:
                rel_ent = rel.get("entity_id") if isinstance(rel, dict) else None
                if rel_ent not in entity_map:
                    errors.append(f"{prefix}: event '{ev_id}' có relation trỏ tới entity_id không tồn tại '{rel_ent}'.")
            for evid in ev.get("evidence_ids", []) or []:
                if evid not in evidence_map:
                    errors.append(f"{prefix}: event '{ev_id}' trỏ tới evidence_id lạ '{evid}'.")

        # 10. Kiểm tra ego_observed & ego_recommendation (chống trộn khuyến nghị vào quan sát)
        ego_obs = rec.get("ego_observed")
        if isinstance(ego_obs, dict):
            ego_status = ego_obs.get("status")
            ego_ev_ids = ego_obs.get("event_ids", []) or []
            if ego_status == "observed" and not ego_ev_ids:
                errors.append(f"{prefix}: ego_observed.status='observed' nhưng event_ids rỗng.")
            if ego_status != "observed" and ego_ev_ids:
                errors.append(f"{prefix}: ego_observed.status='{ego_status}' nhưng lại chứa event_ids={ego_ev_ids}.")
            for eid in ego_ev_ids:
                if eid not in event_map:
                    errors.append(f"{prefix}: ego_observed trỏ tới event_id không tồn tại '{eid}'.")
                else:
                    ev_subj = event_map[eid].get("subject_id")
                    if entity_map.get(str(ev_subj)) != "ego":
                        errors.append(
                            f"{prefix}: ego_observed trỏ tới event '{eid}' có chủ thể '{ev_subj}' không phải kind='ego'."
                        )

        ego_rec = rec.get("ego_recommendation")
        lang = rec.get("language")
        caption = rec.get("caption", "")
        captions_i18n = rec.get("captions_i18n")

        if lang not in ALLOWED_LANGUAGES:
            errors.append(f"{prefix}: language='{lang}' không thuộc tập hỗ trợ {sorted(ALLOWED_LANGUAGES)}.")

        all_captions_to_check = [str(caption)]
        if captions_i18n is not None:
            if not isinstance(captions_i18n, dict) or not captions_i18n:
                errors.append(f"{prefix}: captions_i18n phải là object không rỗng chứa khóa 'vi' và/hoặc 'en'.")
            else:
                bad_langs = set(captions_i18n.keys()) - ALLOWED_LANGUAGES
                if bad_langs:
                    errors.append(f"{prefix}: captions_i18n chứa mã ngôn ngữ không hỗ trợ: {sorted(bad_langs)}.")
                if isinstance(lang, str) and lang in captions_i18n and captions_i18n[lang] != caption:
                    errors.append(
                        f"{prefix}: captions_i18n['{lang}'] không khớp với trường 'caption' chính của bản ghi."
                    )
                all_captions_to_check.extend(str(v) for v in captions_i18n.values())

        if isinstance(ego_rec, dict):
            rec_texts = [str(ego_rec.get("text", ""))]
            rec_i18n = ego_rec.get("text_i18n")
            if isinstance(rec_i18n, dict):
                bad_rec_langs = set(rec_i18n.keys()) - ALLOWED_LANGUAGES
                if bad_rec_langs:
                    errors.append(
                        f"{prefix}: ego_recommendation.text_i18n chứa mã ngôn ngữ lạ: {sorted(bad_rec_langs)}."
                    )
                if isinstance(lang, str) and lang in rec_i18n and rec_i18n[lang] != ego_rec.get("text"):
                    errors.append(
                        f"{prefix}: ego_recommendation.text_i18n['{lang}'] không khớp với ego_recommendation.text."
                    )
                rec_texts.extend(str(v) for v in rec_i18n.values())

            for r_txt in rec_texts:
                r_clean = r_txt.strip()
                if r_clean and any(r_clean in c_txt for c_txt in all_captions_to_check):
                    errors.append(
                        f"{prefix}: Văn bản khuyến nghị ego_recommendation ('{r_clean[:30]}...') bị chép lẫn vào mô tả quan sát."
                    )
                    break

            for evid in ego_rec.get("evidence_ids", []) or []:
                if evid not in evidence_map:
                    errors.append(f"{prefix}: ego_recommendation trỏ tới evidence_id lạ '{evid}'.")

        # 11. Kiểm tra bổ sung riêng cho schema_version == "0.2" (claims & vehicle_interaction)
        if rec.get("schema_version") == "0.2":
            if rec.get("taxonomy_version") != "0.2":
                errors.append(f"{prefix}: schema_version='0.2' yêu cầu taxonomy_version='0.2'.")
            ext = rec.get("extensions")
            if not isinstance(ext, dict):
                errors.append(f"{prefix}: schema_version='0.2' bắt buộc có object 'extensions'.")
            else:
                claims = ext.get("claims")
                if not isinstance(claims, list) or not claims:
                    errors.append(f"{prefix}: extensions.claims phải là mảng khác rỗng ở bản 0.2.")
                else:
                    joined_claims = " ".join(
                        str(c.get("text", "")) for c in claims if isinstance(c, dict)
                    )
                    if joined_claims != caption:
                        errors.append(
                            f"{prefix}: Ghép extensions.claims theo thứ tự không khớp đúng với trường 'caption'."
                        )
                    for c_idx, claim in enumerate(claims):
                        if not isinstance(claim, dict):
                            continue
                        c_eids = claim.get("evidence_ids", [])
                        if not c_eids:
                            errors.append(f"{prefix}: claim[{c_idx}] thiếu evidence_ids.")
                        for evid in c_eids or []:
                            if evid not in evidence_map:
                                errors.append(f"{prefix}: claim[{c_idx}] trỏ tới evidence_id lạ '{evid}'.")

                vi_attr = ext.get("vehicle_interaction")
                if not isinstance(vi_attr, dict):
                    errors.append(f"{prefix}: extensions.vehicle_interaction bắt buộc có ở bản 0.2.")
                else:
                    vi_s = vi_attr.get("start_us")
                    vi_e = vi_attr.get("end_us")
                    if not (isinstance(vi_s, int) and isinstance(vi_e, int) and start_us <= vi_s < vi_e <= end_us):
                        errors.append(
                            f"{prefix}: vehicle_interaction có khoảng [{vi_s}, {vi_e}) nằm ngoài [{start_us}, {end_us})."
                        )
                    for evid in vi_attr.get("evidence_ids", []) or []:
                        if evid not in evidence_map:
                            errors.append(f"{prefix}: vehicle_interaction trỏ tới evidence_id lạ '{evid}'.")

    for (ds_ver, sc_id), segs in scene_to_segments.items():
        if len(segs) > 1:
            warnings.append(
                f"Cảnh gốc ({ds_ver}, {sc_id}) có nhiều đoạn {segs}: nhớ giữ cùng một tập (dev hoặc eval_holdout) khi chia dữ liệu."
            )

    return errors, warnings


def score_scene_to_text_claims(
    claim_verdicts: list[str],
    gt_events_total: int,
    matched_gt_events: int,
    mandatory_relations_total: int,
    mandatory_relations_correct: int,
    mentioned_pairs_checked: int | None = None,
) -> dict[str, Any]:
    """Tính 3 chỉ số Scene-to-Text theo đúng quy ước DL20 (06-danh-gia.md Mục 2 & T4-01.md#cv33)."""
    for matched, total in ((matched_gt_events, gt_events_total),
                           (mandatory_relations_correct, mandatory_relations_total)):
        if type(matched) is not int or type(total) is not int or not 0 <= matched <= total:
            raise ValueError("Tử số và mẫu số không hợp lệ")
    n_correct = sum(1 for v in claim_verdicts if v == "correct")
    n_wrong = sum(1 for v in claim_verdicts if v == "wrong")
    n_unknown = sum(1 for v in claim_verdicts if v == "unknown")
    n_total = len(claim_verdicts)
    if n_correct + n_wrong + n_unknown != n_total:
        raise ValueError("Mỗi phán xét nhận xét đơn phải thuộc {'correct', 'wrong', 'unknown'}.")

    verifiable = n_correct + n_wrong
    if mentioned_pairs_checked is None:
        mentioned_pairs_checked = mandatory_relations_total
    if (type(mentioned_pairs_checked) is not int or
            not mandatory_relations_correct <= mentioned_pairs_checked <= mandatory_relations_total):
        raise ValueError("Số quan hệ đã kiểm không hợp lệ")
    return {
        "claim_accuracy_verifiable": (n_correct / verifiable) if verifiable > 0 else None,
        "claim_accuracy_total": (n_correct / n_total) if n_total > 0 else None,
        "verifiable_coverage": (verifiable / n_total) if n_total > 0 else None,
        "unknown_ratio": (n_unknown / n_total) if n_total > 0 else None,
        "counts": {"correct": n_correct, "wrong": n_wrong, "unknown": n_unknown, "total": n_total},
        "event_completeness": (matched_gt_events / gt_events_total) if gt_events_total > 0 else None,
        "temporal_consistency": (
            (mandatory_relations_correct / mandatory_relations_total) if mandatory_relations_total > 0 else None
        ),
        "temporal_order_accuracy_mentioned_only": (
            (mandatory_relations_correct / mentioned_pairs_checked) if mentioned_pairs_checked > 0 else None
        ),
    }


def score_single_query_ranking(
    ranked_predictions: list[dict[str, Any]],
    judgments_for_query: list[dict[str, Any]],
    k: int,
    exhaustive_pool_judged: bool = True,
    tiou_threshold: float | None = None,
) -> dict[str, Any]:
    """Tính Precision@K, Recall@K, Hit@K với quy tắc ghép 1-1 trên gt_event_uid (06-danh-gia.md Mục 3).

    Mỗi phần tử của ranked_predictions có:
      - segment_id: str
      - pred_action_start_us / pred_action_end_us (tùy chọn nếu chấm Mức 2 Temporal Grounding)
    """
    if type(k) is not int or k <= 0:
        raise ValueError("K phải nguyên dương.")

    if type(exhaustive_pool_judged) is not bool:
        raise ValueError("Cờ chấm đủ phải là boolean")
    if tiou_threshold is not None and (
        type(tiou_threshold) not in (int, float) or not 0 < tiou_threshold <= 1
    ):
        raise ValueError("Ngưỡng tIoU phải trong (0, 1]")
    if len({j.get("query_id") for j in judgments_for_query}) > 1:
        raise ValueError("Chỉ chấm một truy vấn mỗi lần")
    if any(j["relevance"] not in {"relevant", "not_relevant", "unknown"}
           for j in judgments_for_query):
        raise ValueError("Phán xét ngoài bộ mã")
    # Mã đoạn chỉ có ý nghĩa trong cảnh. Nếu trùng, yêu cầu khóa trả về rõ ràng.
    scenes_by_seg = defaultdict(set)
    for j in judgments_for_query:
        scenes_by_seg[j["segment_id"]].add(j["scene_id"])
    if any(len(scenes) > 1 for scenes in scenes_by_seg.values()):
        raise ValueError("Cần chuẩn hóa segment_id theo nguồn, cảnh và camera trước khi chấm")
    j_by_seg: dict[str, list[dict[str, Any]]] = defaultdict(list)
    all_relevant_uids: set[str] = set()
    for j in judgments_for_query:
        j_by_seg[j["segment_id"]].append(j)
        if j["relevance"] == "relevant":
            uid = j.get("gt_event_uid") or f"{j['scene_id']}#{j['segment_id']}"
            all_relevant_uids.add(uid)

    r_total = len(all_relevant_uids)
    top_k = ranked_predictions[:k]

    # Q9: thiếu bằng chứng không xác lập R=0, kể cả khi top K trống.
    # Kiểm tra toàn bộ tập tham chiếu trước nhánh trả rỗng của Q12.
    unresolved = any(j["relevance"] == "unknown" for j in judgments_for_query)
    unjudged = any(p["segment_id"] not in j_by_seg or
                   ("scene_id" in p and p["scene_id"] not in scenes_by_seg[p["segment_id"]])
                   for p in top_k)
    if unresolved or not exhaustive_pool_judged or not judgments_for_query or unjudged:
        if unresolved:
            reason = "insufficient_evidence"
        elif unjudged:
            reason = "unjudged_prediction"
        else:
            reason = "incomplete_pool"
        return dict(k=k, R=None, H=None, returned_count=len(top_k),
                    empty_slots=k-len(top_k), empty_returned_correctly=None,
                    precision_at_k=None, max_possible_precision_at_k=None,
                    recall_at_k=None, hit_at_k=None, status=reason)

    if r_total == 0:
        return {
            "k": k,
            "R": 0,
            "returned_count": len(top_k),
            "empty_returned_correctly": len(ranked_predictions) == 0,
            "precision_at_k": None,
            "max_possible_precision_at_k": 0.0,
            "recall_at_k": None,
            "hit_at_k": None,
            "status": "empty_ground_truth",
        }

    matched_uids: set[str] = set()

    for pred in top_k:
        seg_id = pred["segment_id"]
        candidates = j_by_seg[seg_id]
        rel_candidates = [c for c in candidates if c["relevance"] == "relevant"]
        best_uid: str | None = None
        best_iou = -1.0
        for c in sorted(rel_candidates, key=lambda item: item.get("gt_event_uid") or ""):
            uid = c.get("gt_event_uid") or f"{c['scene_id']}#{c['segment_id']}"
            if uid in matched_uids:
                continue
            if tiou_threshold is not None:
                p_s = pred.get("pred_action_start_us")
                p_e = pred.get("pred_action_end_us")
                g_s = c.get("gt_action_start_us")
                g_e = c.get("gt_action_end_us")
                if None in (p_s, p_e, g_s, g_e):
                    raise ValueError(f"Thiếu biên thời gian hành động để tính tIoU cho segment '{seg_id}'.")
                if any(type(x) is not int or x < 0 for x in (p_s, p_e, g_s, g_e)):
                    raise ValueError("Biên tIoU phải là số nguyên không âm")
                iou = temporal_iou(p_s, p_e, g_s, g_e)
                if iou >= tiou_threshold and iou > best_iou:
                    best_iou = iou
                    best_uid = uid
            else:
                best_uid = uid
                break

        if best_uid is not None:
            matched_uids.add(best_uid)

    h_hits = len(matched_uids)
    p_at_k = h_hits / k
    max_p_at_k = (min(r_total, k) / k) if exhaustive_pool_judged else 1.0
    r_at_k = (h_hits / r_total) if (exhaustive_pool_judged and r_total > 0) else None

    return {
        "k": k,
        "R": r_total if exhaustive_pool_judged else None,
        "H": h_hits,
        "returned_count": len(top_k),
        "empty_slots": max(0, k - len(top_k)),
        "precision_at_k": p_at_k,
        "max_possible_precision_at_k": max_p_at_k,
        "recall_at_k": r_at_k,
        "hit_at_k": 1 if h_hits > 0 else 0,
        "status": "ok",
    }


def run_self_test() -> int:
    """Kiểm chứng tự động 7 ca lỗi ở 02-schema.md và các bài tính chuẩn ở 06-danh-gia.md."""
    print("=== [1/3] Kiểm tra cả 4 tệp bản ghi mẫu 0.1 & 0.2 (vi & en) ===")
    schema = json.loads(LEGACY_SCHEMA.read_text(encoding="utf-8"))
    scenes = json.loads(DEFAULT_SCENES.read_text(encoding="utf-8"))
    scenes_en = json.loads(DEFAULT_SCENES_EN.read_text(encoding="utf-8"))
    scenes_v02 = json.loads(DEFAULT_SCENES_V02.read_text(encoding="utf-8"))
    scenes_v02_en = json.loads(DEFAULT_SCENES_V02_EN.read_text(encoding="utf-8"))
    for label_lang, dataset_records in (
        ("0.1-vi", scenes),
        ("0.1-en", scenes_en),
        ("0.2-vi", scenes_v02),
        ("0.2-en", scenes_v02_en),
    ):
        errors, warnings = validate_scene_records(dataset_records, schema)
        if errors:
            print(f"THẤT BẠI: Bản ghi mẫu ({label_lang}) có lỗi:", errors)
            return 1
        print(f"OK ({label_lang}): {len(dataset_records)} bản ghi mẫu hợp lệ (số cảnh báo: {len(warnings)}).")

    print("\n=== [2/3] Kiểm chứng 7 ca 'thử làm sai' trong 02-schema.md Mục 5 ===")
    negative_cases: list[tuple[str, Any]] = []

    # Ca 1: Lộ query_id + ego_observed=unknown nhưng có event_ids
    c1 = copy.deepcopy(scenes)
    c1[0]["query_id"] = "Q1"
    c1[0]["ego_observed"]["event_ids"] = ["A-1"]
    negative_cases.append(("Ca 1 (lộ query_id & sai ego_observed)", c1))

    # Ca 2: Đảo đầu cuối sự kiện & đặt representative_frame_id sai mốc
    c2 = copy.deepcopy(scenes)
    c2[0]["events"][1]["start_us"] = 3000000
    c2[0]["events"][1]["end_us"] = 1000000
    c2[0]["representative_frame_id"] = "FRAME_AT_END_NOT_EXIST"
    negative_cases.append(("Ca 2 (đảo biên thời gian & sai khung đại diện)", c2))

    # Ca 3: Mã chủ thể lạ & nhãn ngoài từ điển v0.1
    c3 = copy.deepcopy(scenes)
    c3[0]["events"][0]["subject_id"] = "P999"
    c3[0]["events"][0]["label"] = "E99"
    negative_cases.append(("Ca 3 (mã thực thể lạ & nhãn ngoài E01–E10)", c3))

    # Ca 4: Trộn văn bản khuyến nghị Ego vào phần caption tìm kiếm
    c4 = copy.deepcopy(scenes)
    c4[0]["caption"] = c4[0]["caption"] + " " + c4[0]["ego_recommendation"]["text"]
    negative_cases.append(("Ca 4 (trộn khuyến nghị Ego vào caption quan sát)", c4))

    # Ca 5: Sự kiện chồng lấn khoảng mất quan sát (gaps)
    c5 = copy.deepcopy(scenes)
    c5[0]["gaps"] = [{"subject_id": "P01", "start_us": 1500000, "end_us": 2500000, "reason": "Xe tải che khuất"}]
    negative_cases.append(("Ca 5 (gán sự kiện đè lên khoảng mất dấu gaps)", c5))

    # Ca 6: Sai mã ngôn ngữ hoặc lệch nội dung song ngữ captions_i18n
    c6 = copy.deepcopy(scenes)
    c6[0]["language"] = "fr"
    c6[1]["captions_i18n"]["vi"] = "Nội dung bị sửa lệch khỏi caption chính."
    negative_cases.append(("Ca 6 (mã ngôn ngữ ngoài vi/en & lệch captions_i18n)", c6))

    # Ca 7: Bản 0.2 có extensions.claims lệch khỏi caption hoặc trỏ tới evidence lạ
    c7 = copy.deepcopy(scenes_v02_en)
    c7[0]["extensions"]["claims"][0]["text"] = "Tampered sentence that breaks caption equality."
    c7[0]["extensions"]["claims"][1]["evidence_ids"] = ["missing_ev"]
    negative_cases.append(("Ca 7 (bản 0.2 lệch claims vs caption & sai chứng cứ claim)", c7))

    for name, mutated in negative_cases:
        errs, _ = validate_scene_records(mutated, schema)
        if not errs:
            print(f"THẤT BẠI: Không bắt được lỗi ở {name}!")
            return 1
        print(f"OK - Đã chặn {name}: phát hiện {len(errs)} lỗi.")

    print("\n=== [3/3] Kiểm chứng công thức tính điểm DL20 trong 06-danh-gia.md & T4-01.md#cv33 ===")
    s2t_swap = score_scene_to_text_claims(
        claim_verdicts=["correct", "correct", "wrong", "unknown"],
        gt_events_total=2,
        matched_gt_events=2,
        mandatory_relations_total=1,
        mandatory_relations_correct=0,
        mentioned_pairs_checked=1,
    )
    assert abs(s2t_swap["claim_accuracy_verifiable"] - (2 / 3)) < 1e-9
    assert abs(s2t_swap["claim_accuracy_total"] - (2 / 4)) < 1e-9
    assert abs(s2t_swap["unknown_ratio"] - (1 / 4)) < 1e-9
    assert abs(s2t_swap["event_completeness"] - 1.0) < 1e-9
    assert abs(s2t_swap["temporal_consistency"] - 0.0) < 1e-9

    # Ca bỏ sót E01 (chỉ mô tả E02): Đầy đủ = 1/2, DL20 temporal_consistency = 0/1, mentioned_only = None (N/A)
    s2t_omit = score_scene_to_text_claims(
        claim_verdicts=["correct"],
        gt_events_total=2,
        matched_gt_events=1,
        mandatory_relations_total=1,
        mandatory_relations_correct=0,
        mentioned_pairs_checked=0,
    )
    assert abs(s2t_omit["event_completeness"] - 0.5) < 1e-9
    assert abs(s2t_omit["temporal_consistency"] - 0.0) < 1e-9
    assert s2t_omit["temporal_order_accuracy_mentioned_only"] is None
    print(
        "OK - Scene-to-Text (DL20): Ca đảo+phanh = (2/3, 2/2, 0/1); Ca thiếu E01 = (1/1, 1/2, DL20=0/1, phụ=N/A)."
    )

    iou_val = temporal_iou(2_000_000, 6_000_000, 3_000_000, 7_000_000)
    assert abs(iou_val - 0.6) < 1e-9
    print(f"OK - tIoU([2, 6), [3, 7)) = {iou_val:.4f} (3/5).")

    # Bài tính ghép 1-1 chống đếm trùng: 4 sự kiện đúng (E_X, E_Y, E_Z, E_W), top 3 trả [seg_X1, seg_X2 (trùng E_X), seg_Y]
    sample_judgments = [
        {"segment_id": "seg_X1", "scene_id": "S1", "relevance": "relevant", "gt_event_uid": "E_X"},
        {"segment_id": "seg_X2", "scene_id": "S1", "relevance": "relevant", "gt_event_uid": "E_X"},
        {"segment_id": "seg_Y", "scene_id": "S2", "relevance": "relevant", "gt_event_uid": "E_Y"},
        {"segment_id": "seg_Z", "scene_id": "S3", "relevance": "relevant", "gt_event_uid": "E_Z"},
        {"segment_id": "seg_W", "scene_id": "S4", "relevance": "relevant", "gt_event_uid": "E_W"},
    ]
    sample_preds = [{"segment_id": "seg_X1"}, {"segment_id": "seg_X2"}, {"segment_id": "seg_Y"}]
    t2s = score_single_query_ranking(sample_preds, sample_judgments, k=3, exhaustive_pool_judged=True)
    assert t2s["H"] == 2 and abs(t2s["precision_at_k"] - (2 / 3)) < 1e-9 and abs(t2s["recall_at_k"] - (2 / 4)) < 1e-9
    print("OK - Text-to-Scene chống đếm trùng [X, X, Y] trên R=4: H=2, Precision@3 = 2/3, Recall@3 = 2/4.")

    print("\nTẤT CẢ PHÉP KIỂM CHỨNG ĐỀU ĐẠT.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate-scenes", help="Kiểm tra toàn vẹn logic mảng bản ghi cảnh JSON")
    p_val.add_argument("scenes", type=Path, nargs="?", default=DEFAULT_SCENES, help="Đường dẫn tệp mảng cảnh JSON")
    p_val.add_argument("--schema", type=Path, help="Tự chọn 0.4 hoặc schema cũ nếu không truyền đường dẫn")

    sub.add_parser("self-test", help="Chạy bộ tự kiểm chứng 7 ca lỗi schema và công thức chấm điểm")

    args = parser.parse_args()
    if args.command == "self-test":
        return run_self_test()

    if args.command == "validate-scenes":
        scenes = json.loads(args.scenes.read_text(encoding="utf-8-sig"))
        schema = json.loads(args.schema.read_text(encoding="utf-8-sig")) if args.schema else None
        errors, warnings = validate_scene_records(scenes, schema)
        for w in warnings:
            print(f"[WARN] {w}")
        for e in errors:
            print(f"[ERROR] {e}")
        if errors:
            print(f"\nKết quả: KHÔNG ĐẠT ({len(errors)} lỗi, {len(warnings)} cảnh báo).")
            return 1
        print(f"\nKết quả: HỢP LỆ ({len(scenes)} bản ghi, {len(warnings)} cảnh báo).")
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())

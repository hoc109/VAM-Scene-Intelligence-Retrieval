"""Reproducible D3 regression report, restricted to the fixed synthetic development pool."""
from collections import Counter
from importlib import import_module
import json
from pathlib import Path
from statistics import mean

from .development import collect
from .ingest import TEAM, read, require

# Reuse the lead's DL20 scoring implementation without changing its standalone CLI.
metrics = import_module(f"{TEAM.name}.T4-04.check_integrity_and_metrics")
REFERENCE = Path(__file__).with_name("dev_reference.json")


def summarize_reviews(sheet, filled):
    def unchanged(left, right):
        # Compare the serialized contract. A tuple becomes a list in the saved sheet,
        # while a boolean must remain distinct from an integer.
        return json.dumps(left, sort_keys=True, allow_nan=False) == json.dumps(right, sort_keys=True, allow_nan=False)

    if filled is None:
        return {"completed": 0, "total": len(sheet["items"]), "reviewer": None, "ratings": {}}
    require(isinstance(filled, dict) and isinstance(filled.get("reviewer"), str)
            and filled["reviewer"].strip(), "Reviewer is required")
    require(isinstance(filled.get("items"), list)
            and len(sheet["items"]) == len(filled["items"]), "Incomplete sheet")
    completed, counts = 0, {}
    for expected, item in zip(sheet["items"], filled["items"]):
        require(isinstance(item, dict) and isinstance(item.get("note"), str)
                and isinstance(item.get("ratings"), dict)
                and item["ratings"].keys() == expected["ratings"].keys(), "Invalid review format")
        for field, rating in item["ratings"].items():
            require(rating in (None, "pass", "fail", "unknown", "na"), "Invalid rating")
            counts.setdefault(field, Counter())[rating or "pending"] += 1
        completed += all(value is not None for value in item["ratings"].values())
        require(unchanged(dict(item, ratings=expected["ratings"], note=""), expected),
                "Output changed since review")
    require(unchanged(dict(filled, items=[], reviewer=""), dict(sheet, items=[])),
            "Review configuration changed")
    return dict(completed=completed, total=len(sheet["items"]), reviewer=filled["reviewer"], ratings=counts)


def consistent_orders(before):
    """Exclude every asserted edge in a cycle, even if its forward direction is correct."""
    edges = set()
    for pair in before:
        require(isinstance(pair, (list, tuple)) and len(pair) == 2
                and all(isinstance(x, str) and x for x in pair), "Invalid before pair")
        edges.add(tuple(pair))
    successors = {}
    for a, b in edges:
        successors.setdefault(a, set()).add(b)

    def reaches(start, end):
        pending, visited = [start], set()
        while pending:
            node = pending.pop()
            if node == end:
                return True
            if node not in visited:
                visited.add(node)
                pending.extend(successors.get(node, ()))
        return False

    return {(a, b) for a, b in edges if not reaches(b, a)}


def grade_descriptions(descriptions):
    references = read(REFERENCE)["scenes"]
    by_scene, all_verdicts, totals = {}, [], Counter()

    def report(verdicts, counts):
        return dict(metrics.score_scene_to_text_claims(verdicts, **counts), denominators=dict(counts))

    for output in descriptions:
        scene = output["scene_id"]
        require(scene in references and scene not in by_scene, "Unexpected scene")
        ref = references[scene]
        verified, verdicts, seen = set(), [], set()
        for fact in output["claims"]:
            event = fact["event_id"]
            signature = (fact["label"], fact["actor_id"], fact.get("target_id"), *fact["time_us"])
            if (event, signature) in seen:
                continue
            seen.add((event, signature))
            if ref["facts"].get(event) == list(signature):
                verified.add(event)
                verdicts.append("correct")
            else:
                verdicts.append("wrong")
        orders = consistent_orders(output["before"])
        correct = sum(tuple(pair) in orders and set(pair) <= verified for pair in ref["before"])
        counts = dict(gt_events_total=len(ref["required"]),
                      matched_gt_events=len(verified.intersection(ref["required"])),
                      mandatory_relations_total=len(ref["before"]), mandatory_relations_correct=correct,
                      mentioned_pairs_checked=sum(set(p) <= verified for p in ref["before"]))
        by_scene[scene] = report(verdicts, counts)
        totals.update(counts)
        all_verdicts.extend(verdicts)
    require(by_scene.keys() == references.keys(), "Missing description")
    return by_scene, report(all_verdicts, totals)


def grade_query(code, output, reference, k):
    results = output["results"]
    if code in reference["controls"]:
        return dict(precision_at_k=None, recall_at_k=None, reason=output["reason_code"],
                    control_passed=not results and output["reason_code"] == reference["controls"][code])
    # Each dev scope has exactly one camera and one segment per scene. A matching scene
    # alone is insufficient. Also require the actor and the ordered tuple of event IDs.
    expected = reference["queries"][code]
    units = [[r["scene_id"], r["actor_id"], r["event_ids"]] for r in results[:k]]
    hits = sum(unit in units for unit in expected)
    return dict(hits=hits, relevant=len(expected), returned=len(units), reason=output["reason_code"],
                precision_at_k=hits / k, recall_at_k=hits / len(expected), fill=len(units) / k)


def evaluate(k, hide_speed=False, review=None, raw=False):
    sheet = collect(k, hide_speed)
    reference = read(REFERENCE)
    queries, descriptions = {}, []
    for item in sheet["items"]:
        if "query" in item:
            queries[item["id"]] = grade_query(item["id"], item["output"], reference, k)
        else:
            descriptions.append(item["output"])
    require(queries.keys() == reference["queries"].keys() | reference["controls"].keys(),
            "Dev query set drift")
    ranked = [r for r in queries.values() if r["recall_at_k"] is not None]
    scenes, description = grade_descriptions(descriptions)
    result = dict(scope=sheet["scope"], reference=reference["version"], k=k, hide_speed=hide_speed,
                  description_basis="structured_claims_exact_match", scenes=scenes, description=description,
                  queries=queries, manual_review=summarize_reviews(sheet, review),
                  retrieval=dict(scored=len(ranked), controls=len(queries) - len(ranked),
                                 precision_at_k=mean(r["precision_at_k"] for r in ranked),
                                 recall_at_k=mean(r["recall_at_k"] for r in ranked)))
    if raw:
        result["run"] = sheet
    return result

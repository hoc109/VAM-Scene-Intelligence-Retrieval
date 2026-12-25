"""D1 classification and conditional, unreviewed suggestions for the demonstration."""
from .events import observable, ordered_pairs, supported
from .ingest import interval


def rare_cohort(tag):
    if not tag or tag["eligible"] <= 0:
        return None
    return (tag["code"] == "occluded_entry"
            and 0 < tag["positive"] / tag["eligible"] < tag["threshold"])


def classify(row):
    obs = row["observation"]
    actors = {o["agent_id"]: o["label"] for o in obs["objects"] if supported(o)}
    actors["ego"] = "ego"
    groups = []
    tag = row["rare_tag"]
    if (rare_cohort(tag)
            and any(a["label"] == "emerge_from_occlusion" and b["label"] == "crossing_on_crosswalk"
                    and actors[a["actor_id"]] == "pedestrian" for a, b in ordered_pairs(obs))):
        groups.append("rare")
    if row["challenge_reasons"]:
        groups.append("challenging")
    interactions = {(e["label"], e["actor_id"], e["target_id"], interval(e))
                    for e in obs["agent_interaction"] if observable(e)
                    and e["actor_id"] in actors and e["target_id"] in actors}
    if len(interactions) >= 2:
        groups.append("interaction-heavy")
    # Normal requires an explicit review. An empty annotation is not a negative label.
    if (not groups and not tag and row["scenario_groups"] == ["normal"]
            and any(observable(e) and e["actor_id"] in actors for e in obs["event_intervals"])):
        groups.append("normal")
    return groups


def recommendation(row, lang):
    obs = row["observation"]
    actors = {o["agent_id"]: o["label"] for o in obs["objects"] if supported(o)}
    crossings = [e for e in obs["event_intervals"] if e["label"] == "crossing_on_crosswalk"
                 and actors.get(e["actor_id"]) == "pedestrian" and observable(e)]
    clearance = {e["event_id"] for e in obs["event_intervals"] if observable(e)
                 and ((e["label"] == "emerge_from_occlusion" and actors.get(e["actor_id"]) == "pedestrian")
                      or (e["label"] == "cut_in" and actors.get(e["actor_id"]) in ("car", "motorcycle")))}
    sources = {"consider_yielding": {e["event_id"] for e in crossings}, "review_clearance": clearance}
    existing = row["recommended_ego_action"]
    if existing and set(existing["reason_event_ids"]) <= sources[existing["action"]]:
        return existing
    if crossings:
        event = crossings[0]
        actor = event["actor_id"]
        condition = (f"If {actor} remains on the intended path" if lang == "en"
                     else f"Nếu {actor} còn trên đường đi dự kiến")
        return dict(action="consider_yielding", condition=condition,
                    reason_event_ids=[event["event_id"]], review_status="pending")
    return None

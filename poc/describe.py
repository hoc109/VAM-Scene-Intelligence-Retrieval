"""PoC 1. Build text exclusively from verified observations."""
from .events import motion, observable, ordered_pairs, supported
from .scenarios import classify, recommendation
from .ingest import FACTS, interval
from .storage import replay

PHRASES = {
    "standing_by_crosswalk": ("đứng cạnh vạch", "stands by the crosswalk"),
    "crossing_on_crosswalk": ("đi qua đường trên vạch", "crosses on the crosswalk"),
    "emerge_from_occlusion": ("lộ ra sau khi bị che", "emerges from occlusion"),
    "cut_in": ("nhập làn", "cuts in"),
    "stop": ("dừng lại", "stops"),
    "cuts_in_front_of": ("nhập làn trước", "cuts in front of"),
    "stops_near_pedestrian": ("dừng gần", "stops near"),
    "rain": ("trời mưa", "rain"),
    "dense_traffic": ("giao thông đông", "dense traffic"),
    "crosswalk": ("có vạch qua đường", "a crosswalk is visible"),
    "red_light": ("đèn đỏ cho", "red light for"),
    "decelerating": ("giảm tốc", "decelerates"),
    "steady_speed": ("giữ tốc độ", "maintains speed"),
    "pedestrian": ("người đi bộ", "pedestrian"),
    "car": ("ô tô", "car"),
    "motorcycle": ("xe máy", "motorcycle"),
    "truck": ("xe tải", "truck"),
    "bus": ("xe buýt", "bus"),
    "bicycle": ("xe đạp", "bicycle"),
    "rider": ("người đi xe", "rider"),
    "object": ("vật thể", "object"),
    "train": ("tàu hỏa", "train"),
    "other_person": ("người", "person"),
    "other_vehicle": ("phương tiện", "vehicle"),
    "trailer": ("rơ moóc", "trailer"),
    "reached_opposite_curb": ("đã đến lề đối diện", "reached the opposite curb"),
    "turns_green": ("đèn chuyển xanh cho", "the light turns green for"),
    "resume_motion": ("tiếp tục di chuyển", "resumes moving"),
    "fall_from_vehicle": ("rơi khỏi", "falls from"),
    "avoid_object": ("đi vòng qua", "goes around"),
}


def claims(row, channel, lang):
    obs = row["observation"]
    text = {key: pair[lang == "en"] for key, pair in PHRASES.items()}
    actors = {obj["agent_id"]: text.get(obj["label"], obj["label"]) + " " + obj["agent_id"]
              for obj in obs["objects"] if supported(obj)}
    actors["ego"] = "Ego"
    facts = [item for group in FACTS for item in obs[group] if observable(item)]
    for item in sorted(facts, key=lambda f: f["start_us"] or 0):
        roles = [item["actor_id"], item["target_id"]]
        if any(k and k not in actors for k in roles):
            continue
        # Ego motion must come from the aligned channel below, never a free-standing tag.
        if roles[0] == "ego" and item["label"] in {"decelerating", "stop", "resume_motion"}:
            continue
        phrase = " ".join(filter(None, [actors.get(roles[0]), text[item["label"]], actors.get(roles[1])]))
        yield {"event_id": item["event_id"], "text": phrase[:1].upper() + phrase[1:] + ".",
               "source": item["provenance"], "actor_id": roles[0], "label": item["label"],
               "target_id": roles[1], "time_us": interval(item)}
    behavior = motion(row, channel)
    if behavior:
        yield {"event_id": obs["ego"]["event_id"], "text": "Ego " + text[behavior] + ".",
               "source": obs["ego"]["provenance"], "actor_id": "ego", "label": behavior,
               "time_us": interval(obs["ego"])}


def render(facts):
    # An interaction may specify the target of an already recorded action.
    specific = {"cuts_in_front_of": "cut_in", "stops_near_pedestrian": "stop"}
    implied = {(f["actor_id"], specific[f["label"]], f["time_us"])
               for f in facts if f["label"] in specific}
    ordered = sorted(facts, key=lambda f: f["time_us"][0] or 0)
    return " ".join(f["text"] for f in ordered if (f["actor_id"], f["label"], f["time_us"]) not in implied)


def describe(row, channel, lang="vi"):
    facts = list(claims(row, channel, lang))
    behavior = motion(row, channel)
    text = render(facts)
    basis = "verified_claims"
    if not text:
        # Audit summaries are display-only. They never become claims, evidence or ranking input.
        summary = row["observation"]["observation_text"].strip()
        if (not row["is_synthetic"] and row.get("description_origin") == "rule"
                and row.get("language") == lang and summary):
            text, basis = summary, "source_rule_summary"
        else:
            basis = "insufficient_evidence"
            text = ("Insufficient evidence to describe an event." if lang == "en"
                    else "Chưa đủ bằng chứng để mô tả sự kiện.")
    return {**replay([row], row["scene_id"]), "language": lang, "claims": facts,
            "description_basis": basis, "observation_text": text, "ego_status": "supported" if behavior else "unknown",
            "before": [[a["event_id"], b["event_id"]] for a, b in ordered_pairs(row["observation"])],
            "scenario_groups": classify(row), "ego_behavior": behavior,
            "recommended_ego_action": recommendation(row, lang)}

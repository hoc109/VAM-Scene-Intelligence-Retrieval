"""Three-state verification over the small, explicitly supported query families."""
from itertools import product

from .events import covered, motion, supported
from .ingest import interval

YES, NO, MAYBE = "supported", "contradicted", "unknown"
STAND, CROSS = "standing_by_crosswalk", "crossing_on_crosswalk"
ORDER = {"D05": (STAND, CROSS), "D06": (CROSS, STAND), "D08": ("emerge_from_occlusion", CROSS)}


def evidence(status, reason, *items):
    refs = [{"event_id": f.get("event_id", f.get("agent_id")), "source": f["provenance"],
             "time_us": [f.get("start_us"), f.get("end_us")]} for f in items if f]
    return {"status": status, "reason": reason, "evidence": refs}


def binding(actor, claims, *events):
    states = {c["status"] for c in claims}
    verdict = NO if NO in states else MAYBE if MAYBE in states else YES
    return {"actor_id": actor, "claims": claims, "verdict": verdict,
            "event_ids": [e["event_id"] for e in events if e],
            "event_us": [events[0]["start_us"], events[-1]["end_us"]] if events and all(events) else None}


def observable(event):
    if not event or not supported(event):
        return False
    start, end = interval(event)
    # Censored bounds stay unknown. Test coverage over the known observed portion.
    spans = event["observed_intervals"]
    if not spans:
        return False
    return covered(event, spans[0]["start_us"] if start is None else start,
                   spans[-1]["end_us"] if end is None else end)


def required(event, label):
    if not event:
        return evidence(MAYBE, "missing:" + label)
    state = NO if event["evidence_status"] == NO else YES if observable(event) else MAYBE
    return evidence(state, label, event)


def full_duration(event, row):
    return (observable(event) and "start_bounds_us" not in event and "end_bounds_us" not in event
            and event["start_us"] in (None, row["start_us"])
            and event["end_us"] in (None, row["end_us"]) and covered(event, *interval(row)))


def bindings(row, channel, plan):
    obs = row["observation"]
    if plan == "D11":
        state = YES if "occlusion" in row["challenge_reasons"] else NO
        yield binding(None, [evidence(state, "challenge_reasons:occlusion")])
        return
    if plan == "D04":
        for f in [e for e in obs["traffic_conditions"] if e["label"] == "rain"] or [None]:
            yield binding(None, [required(f, "rain")], f)
        return

    kind = {"D02": "car", "D03": "motorcycle", "D07": "motorcycle", "D13": "motorcycle"}.get(
        plan, "pedestrian")
    actors = [o for o in obs["objects"] if o["label"] == kind and supported(o)]
    if not actors:
        yield binding(None, [evidence(MAYBE, "missing:" + kind)])
    for obj in actors:
        actor = obj["agent_id"]
        items = [e for e in obs["event_intervals"] if e["actor_id"] == actor]
        facts = [evidence(YES, kind, obj)]

        def matches(label):
            return [e for e in items if e["label"] == label] or [None]

        if plan in ("D02", "D03"):
            yield binding(actor, facts)
        elif plan in ("D01", "D07", "D13"):
            group, label = {"D01": ("traffic_control", "crosswalk"),
                            "D07": ("agent_interaction", "cuts_in_front_of"),
                            "D13": ("traffic_control", "red_light")}[plan]
            options = [f for f in obs[group] if f["label"] == label
                       and (plan != "D07" or (f["actor_id"] == actor and f["target_id"] == "ego"))
                       and (plan != "D13" or f["target_id"] == actor)]
            for f in options or [None]:
                yield binding(actor, facts + [required(f, label)], f)
        elif plan in ORDER:
            first, second = ORDER[plan]
            for x, y in product(matches(first), matches(second)):
                checks = facts + [required(x, first), required(y, second)]
                if x and y and observable(x) and observable(y):
                    end, start = x["end_us"], y["start_us"]
                    state = MAYBE if None in (end, start) else YES if end <= start else NO
                    checks.append(evidence(state, "before", x, y))
                if plan == "D08":
                    tag = row["rare_tag"]
                    rare = (tag and tag["code"] == "occluded_entry" and "rare" in row["scenario_groups"]
                            and tag["eligible"] > 0 and 0 < tag["positive"] / tag["eligible"] < tag["threshold"])
                    checks.append(evidence(YES if rare else NO, "rare:occluded_entry"))
                yield binding(actor, checks, x, y)
        elif plan == "Q4":
            crossing = next((e for e in matches(CROSS) if observable(e)), None)
            for stand in matches(STAND):
                checks = facts + [required(stand, STAND)]
                if crossing:
                    checks.append(evidence(NO, "stepped_onto_road", crossing))
                elif stand:
                    full = full_duration(stand, row)
                    checks.append(evidence(YES if full else MAYBE, "whole_window", stand))
                yield binding(actor, checks, stand)
        else:
            for cross in matches(CROSS):
                checks = facts + [required(cross, CROSS)]
                if not cross:
                    for f in matches(STAND):
                        if full_duration(f, row):
                            checks.append(evidence(NO, "standing_throughout", f))
                if plan in ("D09", "D10"):
                    ego, measured = obs["ego"], motion(row, channel)
                    when = cross and cross["start_us"]
                    if measured and when is not None and ego["start_us"] <= when < ego["end_us"]:
                        checks.append(evidence(YES if measured == "decelerating" else NO, measured, ego))
                    else:
                        checks.append(evidence(MAYBE, "missing_aligned_speed_or_onset", ego))
                yield binding(actor, checks, cross)

"""Isolated dev-0.4 interventions. Never add these scripted cases to an evaluation split."""
from copy import deepcopy

from .describe import describe
from .ingest import load, validate
from .search import DEV, search
from .storage import split_manifest


def variants(normal, ego):
    def clone(source, name):
        row = deepcopy(source)
        row.update(scene_id=name, segment_id=name + "-01", scenario_groups=[], recommended_ego_action=None)
        row["observation"]["observation_text"] = ""
        return row

    reverse = clone(normal, "reverse")
    a, b = reverse["observation"]["event_intervals"]
    a["label"], b["label"] = b["label"], a["label"]

    rain = clone(normal, "rain")
    condition = deepcopy(rain["observation"]["traffic_control"][0])
    condition.update(event_id="rain1", label="rain")
    condition["provenance"]["ref"] = "rain1"
    rain["observation"]["traffic_conditions"] = [condition]
    wet = clone(normal, "wet-road")
    # A wet surface on its own has no verified rain observation in D1.

    def light(target, name):
        result = clone(ego, name)
        obs = result["observation"]
        obs["ego"] = deepcopy(normal["observation"]["ego"])
        control = obs["traffic_control"][0]
        control.update(label="red_light", target_id=target, event_id="light1")
        control["provenance"]["ref"] = "light1"
        return result

    return [reverse, rain, wet, light("m1", "red-moto"), light("ego", "red-ego")]


def collect(k, hide_speed):
    rows, signal = load("chapter9")
    if hide_speed:
        signal = None
    extra = variants(rows[0], rows[2])
    validate(rows + extra, {"front"})
    scopes = {"D04": extra[1:3], "D05": [rows[0], extra[0]], "D06": [rows[0], extra[0]],
              "D09": rows[:2], "D13": extra[3:]}
    items = []
    for row in rows:
        items.append(dict(id=row["scene_id"], output=describe(row, signal),
                          ratings=dict(accuracy=None, completeness=None), note=""))
    for code, query in DEV.items():
        output = search(scopes.get(code, rows), signal, query, k)
        items.append(dict(id=code, query=query, output=output, ratings=dict(relevance=None), note=""))
    return dict(scope="synthetic_dev_only", version="dev-0.4", language="vi", k=k, hide_speed=hide_speed,
                manifest=split_manifest({"dev": rows + extra}), reviewer="", items=items)

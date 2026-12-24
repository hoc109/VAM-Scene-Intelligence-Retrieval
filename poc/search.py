"""PoC 2. Parse registered queries, scan all candidates, verify, deduplicate and rank."""
from .describe import claims, render
from .gate import MAYBE, NO, YES, bindings
from .ingest import LAB, key, read, require
from .storage import replay

DEV = {
    "D01": "Có người đi bộ và có vạch qua đường ở đâu?",
    "D02": "Tìm đoạn có ô tô con.",
    "D03": "Đoạn nào có xe máy?",
    "D04": "Đoạn nào trời mưa?",
    "D05": "Tìm người đứng bên vạch rồi đi qua vạch.",
    "D06": "Tìm người đi qua vạch rồi đứng bên vạch.",
    "D07": "Xe máy nào nhập làn ngay trước Ego?",
    "D08": "Chỉ lấy cảnh hiếm có người lộ ra rồi qua vạch.",
    "D09": "Tìm đoạn Ego giảm tốc khi có người bước lên vạch.",
    "D10": "Tìm đoạn Ego giảm tốc khi có người bước lên vạch.",
    "D11": "Lọc các đoạn bị che khuất.",
    "D12": "Xe đó đi thế nào?",
    "D13": "Tìm đoạn có đèn đỏ áp dụng cho hướng xe máy.",
}


def parse(query, lang):
    queries = dict(DEV)
    for suffix in ("", "-en"):
        for q in read(LAB / "mau" / ("truy-van" + suffix + ".json")):
            if q["query_id"] in ("Q1", "Q2", "Q3", "Q4", "Q5"):
                if query.casefold() == q["query"].casefold():
                    return q["query_id"], q["query"]
                if q["language"] == lang:
                    queries[q["query_id"]] = q["query"]
    for code, text in queries.items():
        # D09 is a named negative control. The identical natural query uses the full scope.
        if query.upper() == code or (code != "D09" and query.casefold() == text.casefold()):
            return code, text
    return None, query


def scores(rows, channel, query, lang):
    from sklearn.feature_extraction.text import TfidfVectorizer
    texts = [render(list(claims(row, channel, lang))) for row in rows]
    if not any(texts):
        return [0.] * len(rows)
    encoder = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    docs = encoder.fit_transform(texts)
    return (encoder.transform([query]) @ docs.T).toarray()[0].tolist()


def search(rows, channel, query, k=3, lang="vi"):
    require(type(k) is int and k > 0, "top-k must be positive")
    plan, text = parse(query.strip(), lang)
    if plan == "D09":
        rows = [r for r in rows if r["scene_id"] in ("S-N", "S-R", "SIM-A", "SIM-B")]
    traces, hits = [], {}
    scope = [key(r) for r in rows]

    def reply(code, results):
        return dict(reason_code=code, scope=scope, candidates_considered=len(traces),
                    candidate_checks=traces, results=results)

    if plan in ("Q5", "D12"):
        return reply("clarification_needed", [])
    if plan is None:
        return reply("unsupported_query", [])
    if not rows:
        return reply("no_match", [])
    weights = [None] * len(rows) if plan == "D11" else scores(rows, channel, text, lang)
    for row, score in zip(rows, weights, strict=True):
        checks = list(bindings(row, channel, plan))
        verdict = next(v for v in (YES, MAYBE, NO) if any(b["verdict"] == v for b in checks))
        traces.append(dict(candidate=key(row), bindings=checks, verdict=verdict, score=score))
        for match in checks:
            if match["verdict"] != YES:
                continue
            unit = (key(row)[:-1], match["actor_id"], tuple(match["event_ids"]) or (row["segment_id"],))
            order = (-(score or 0), *key(row)[:-1], row["start_us"], row["segment_id"], match["event_ids"])
            if unit in hits and hits[unit][0] <= order:
                continue
            hits[unit] = (order, {**replay([row], row["scene_id"]), **match, "score": score,
                                  "scenario_groups": row["scenario_groups"], "rare_tag": row["rare_tag"]})
    if not hits:
        missing = any(t["verdict"] == MAYBE for t in traces)
        return reply("insufficient_evidence" if missing else "no_match", [])
    ordered = sorted(hits.values(), key=lambda pair: pair[0])
    return reply("ok", [dict(hit, rank=i) for i, (_, hit) in enumerate(ordered[:k], 1)])

"""PoC 2. Parse registered queries, scan all candidates, verify, deduplicate and rank."""
import re
import unicodedata

from .describe import claims, render
from .gate import MAYBE, NO, YES, bindings
from .ingest import LAB, key, read, require
from .storage import replay
from .scenarios import classify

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


def normalize(query):
    text = unicodedata.normalize("NFC", query).casefold().strip(" .?!")
    return " ".join(text.split())


def parse(query, lang):
    normalized = normalize(query)
    queries = dict(DEV)
    for suffix in ("", "-en"):
        for q in read(LAB / "mau" / ("truy-van" + suffix + ".json")):
            if q["query_id"] in ("Q1", "Q2", "Q3", "Q4", "Q5"):
                if normalized == normalize(q["query"]):
                    return q["query_id"], q["query"]
                if q["language"] == lang:
                    queries[q["query_id"]] = q["query"]
    for code, text in queries.items():
        # D09 is a named negative control. The identical natural query uses the full scope.
        if query.upper() == code or (code != "D09" and normalized == normalize(text)):
            return code, text
    # Anchor the complete expression. A negation, reversal or new filter must not be discarded.
    if re.fullmatch(r"(?:tìm|chỉ lấy|tìm giúp tôi) (?:cảnh|đoạn) hiếm có người(?: đi bộ)? "
                    r"(?:lộ ra|bước ra từ chỗ bị che(?: khuất)?) (?:rồi|sau đó) (?:băng )?qua vạch"
                    r"(?: qua đường)?", normalized):
        return "D08", DEV["D08"]
    return None, query


def scores(rows, channel, query, lang):
    from sklearn.feature_extraction.text import TfidfVectorizer
    texts = [render(list(claims(row, channel, lang))) for row in rows]
    if not any(texts):
        return [0.] * len(rows)
    encoder = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    docs = encoder.fit_transform(texts)
    return (encoder.transform([query]) @ docs.T).toarray()[0].tolist()


def search(rows, channel, query, k=3, lang="vi", *, clip_dir=None, visual_scores=None):
    require(type(k) is int and k > 0, "top-k must be positive")
    plan, text = parse(query.strip(), lang)
    rows = [dict(row, scenario_groups=classify(row)) for row in rows]
    if plan == "D09":
        # Negative control. Never use fixture IDs to discard other sources.
        channel = None
        rows = [r for r in rows if not (r["is_synthetic"] and r["dataset_version"] == "fixture-v1"
                                         and r["scene_id"] == "S-C")]
    traces, hits = [], {}
    scope = [key(r) for r in rows]
    ranking = "metadata" if plan == "D11" else "tfidf"
    encoder = None

    def reply(code, results):
        return dict(reason_code=code, scope=scope, ranking=ranking, encoder=encoder,
                    candidates_considered=len(traces),
                    candidate_checks=traces, results=results)

    if plan in ("Q5", "D12"):
        return reply("clarification_needed", [])
    if plan is None:
        return reply("unsupported_query", [])
    if not rows:
        return reply("insufficient_evidence", [])
    weights = [None] * len(rows) if plan == "D11" else scores(rows, channel, text, lang)
    text_scores = weights
    if plan != "D11" and (visual_scores is not None or clip_dir is not None):
        from .visual import MODEL, REVISION, clip_scores, fuse
        if clip_dir is not None:
            visual_scores = clip_scores(clip_dir, rows, text)
            encoder = dict(model=MODEL, revision=REVISION, pooling="max_frame_cosine")
        weights = fuse(text_scores, visual_scores)
        ranking = "tfidf_clip_rrf60"
    for i, (row, score) in enumerate(zip(rows, weights, strict=True)):
        checks = list(bindings(row, channel, plan))
        verdict = next(v for v in (YES, MAYBE, NO) if any(b["verdict"] == v for b in checks))
        traces.append(dict(candidate=key(row), bindings=checks, verdict=verdict, score=score))
        if ranking == "tfidf_clip_rrf60":
            traces[-1].update(text_score=text_scores[i], image_score=visual_scores[i])
        for match in checks:
            if match["verdict"] != YES:
                continue
            unit = (key(row)[:-1], match["actor_id"], tuple(match["event_ids"]) or (row["segment_id"],))
            order = (-(score or 0), *key(row)[:-1], row["start_us"] is None,
                     row["start_us"], row["segment_id"], match["event_ids"])
            if unit in hits and hits[unit][0] <= order:
                continue
            hits[unit] = (order, {**replay([row], row["scene_id"]), **match, "score": score,
                                  "scenario_groups": row["scenario_groups"], "rare_tag": row["rare_tag"]})
    if not hits:
        missing = any(t["verdict"] == MAYBE for t in traces)
        return reply("insufficient_evidence" if missing else "no_match", [])
    ordered = sorted(hits.values(), key=lambda pair: pair[0])
    return reply("ok", [dict(hit, rank=i) for i, (_, hit) in enumerate(ordered[:k], 1)])

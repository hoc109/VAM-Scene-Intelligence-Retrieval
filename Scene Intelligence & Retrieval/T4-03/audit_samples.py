"""Phase 1. Kiểm 15 mẫu cục bộ, không gửi dữ liệu qua mạng."""
import csv
import hashlib
import html
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import cv2

from scene04 import TEAM, LAB, dump, load, new_scene, read, require, validate

DATA = TEAM.parent / "data"
OUT = DATA / "phase1"
NAMES = {"car": "ô tô", "motorcycle": "xe máy", "truck": "xe tải", "bus": "xe buýt",
         "pedestrian": "người đi bộ", "bicycle": "xe đạp", "rider": "người điều khiển xe hai bánh",
         "other_vehicle": "phương tiện khác", "other_person": "người khác"}
CAMERAS = {"FRONT", "FRONT_LEFT", "FRONT_RIGHT", "SIDE_LEFT", "SIDE_RIGHT",
           "REAR_LEFT", "REAR", "REAR_RIGHT"}


def checksum(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()


def local(base, key):
    path = (base / key).resolve()
    require(path.is_relative_to(base.resolve()) and path.is_file(), "Đường dẫn không hợp lệ")
    return path


def relative(path):
    return path.relative_to(DATA).as_posix()


def verify(base):
    lines = read(base / "SHA256SUMS.txt").splitlines()
    for line in lines:
        want, rel = line.split("  ", 1)
        require(checksum(local(base, rel)) == want, f"Sai SHA-256 ở {rel}")
    return len(lines)


def check_image(path):
    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    require(img is not None and img.size > 0, f"Không đọc được {path.name}")
    return img.shape[:2]


def video_check(path, rate, count):
    cap = cv2.VideoCapture(str(path))
    try:
        require(cap.isOpened() and math.isclose(cap.get(cv2.CAP_PROP_FPS), rate), "Sai tần số")
        t = []
        while True:
            ok, image = cap.read()
            if not ok:
                break
            require(image.size > 0, "Khung rỗng")
            ms = cap.get(cv2.CAP_PROP_POS_MSEC)
            require(abs(ms - len(t) * 1000 / rate) < 1, "PTS lệch quá 1 ms")
            t.append(ms)
        require(len(t) == count, "Sai số lượng khung video")
    finally:
        cap.release()


def ranges(indices):
    result = []
    for n in indices:
        if result and result[-1][1] == n:
            result[-1][1] += 1
        else:
            result.append([n, n+1])
    return result


def bdd():
    base = DATA / "BDD100K"
    for num, file in enumerate(sorted(base.glob("*/labels.json")), 1):
        folder = file.parent
        src, labels = load(folder / "source.json"), load(file)
        code = f"B{num:02d}"
        hz, first = src["reference_rate_hz"], labels[0]["frameIndex"]
        require(hz == 5 and len(labels) == src["n_frames"] == 30, "Gói MOT khác cấu hình")
        ids, classes, occ = defaultdict(list), {}, Counter()
        frames, paths = [], []
        for j, sample in enumerate(labels):
            i = sample["frameIndex"]
            require(i == first+j and sample["videoName"] == src["video_id"] == folder.name, "Sai khóa MOT")
            image = local(folder / "frames", sample["name"])
            height, width = check_image(image)
            paths.append(relative(image))
            frames.append(dict(frame_idx=i, frame_id=image.name, timestamp_us=i*200000))
            for obj in sample["labels"]:
                tid, label = obj["id"], obj["category"].replace(" ", "_")
                require(classes.setdefault(tid, label) == label, "Đổi lớp trên cùng ID")
                require(not ids[tid] or ids[tid][-1] < i, "ID lặp trong một khung")
                box = obj["box2d"]
                require(0 <= box["x1"] < box["x2"] <= width and 0 <= box["y1"] < box["y2"] <= height,
                        "Hộp ngoài ảnh")
                ids[tid].append(i)
                occ[tid] += int(obj["attributes"]["occluded"])
        focus = src["focus"]
        require(all(any(x["category"] == focus for x in f["labels"]) for f in labels), "Không khớp nhãn")
        counts = Counter(classes.values())
        caption = "Trong 6 giây, nhãn theo dõi ghi nhận " + ", ".join(
            f"{n} mã {NAMES[k]}" for k, n in sorted(counts.items())) + "."
        clip = folder / "preview.mp4"
        video_check(clip, hz, len(labels))
        row = new_scene("bdd100k", src["revision"], folder.name, "front", code, frames,
                        caption, (first+len(labels))*200000)
        for tid, indices in ids.items():
            row["observation"]["objects"].append(dict(
                agent_id=tid, label=classes[tid], evidence_status="supported",
                provenance=dict(source_type="source_annotation", ref="labels.json#"+tid,
                                frame_indices=indices)))
        detail = dict(counts=dict(counts), boxes=sum(map(len, ids.values())), focus=focus,
                      tracks={tid: dict(spans=ranges(val), occluded=occ[tid]) for tid, val in ids.items()},
                      paths=paths, rate_hz=hz, origin_frame=first, frame_index_end=first+len(labels)-1)
        evidence = f"Khung {first}–{first+29}, {len(ids)} ID, {detail['boxes']} hộp, {sum(occ.values())} hộp bị che."
        yield code, [row], dict(media=relative(clip), source=relative(file), detail=detail,
                                 caption=caption, evidence=evidence, cues=sorted(counts))


def covla():
    base = DATA / "CoVLA"
    meta = load(base / "index.json")
    for num, item in enumerate(meta["samples"], 1):
        code, vid = f"C{num:02d}", item["video_id"]
        video = local(base / "videos", vid+".mp4")
        path = local(base, item["caption"]["path"])
        require(path.stem == vid and checksum(video) == item["original_sha256"] and
                checksum(path) == item["caption"]["sha256"], "Ghép sai video và caption")
        lines = read(path).splitlines()
        require(len(lines) == item["caption"]["n_lines"] == 600, "Thiếu caption")
        video_check(video, 20, len(lines))
        frames, terms, flags = [], defaultdict(list), defaultdict(list)
        for i, line in enumerate(lines):
            record = json.loads(line)
            require(list(record) == [str(i)], "Sai khóa JSONL")
            ann = record[str(i)]
            require(all(ann[k].strip() for k in ("rich_caption", "plain_caption")), "Caption rỗng")
            frames.append(dict(frame_idx=i, frame_id=f"{vid}:{i}", timestamp_us=i*50000))
            for field in ("weather", "road", "is_highway", "has_pedestrian", "is_tunnel"):
                flags[f"{field}={ann[field]}"].append(i)
            # Từ khóa trong plain_caption chỉ để tìm chỗ mở, kể cả câu phủ định.
            for token in ("red", "green", "stop", "decelerating", "pedestrian", "rain"):
                if re.search(r"\b"+token+r"\b", ann["plain_caption"], re.I):
                    terms[token].append(i)
        spans = {k: ranges(v) for k, v in {**terms, **flags}.items()}
        weather = ", ".join(f"{len(v)} khung {k.split('=')[1]}" for k, v in flags.items()
                            if k.startswith("weather="))
        caption = f"Chú thích nguồn trong 30 giây ghi {weather}."
        caption = caption.replace("cloudy", "nhiều mây").replace("sunny", "có nắng")
        row = new_scene("covla", meta["revision"], vid, "front", code, frames, caption, 30000000)
        evidence = "Số khung có từ độc lập trong mô tả ngắn, kể cả phủ định. " + ", ".join(
            f"{k} {len(v)}" for k, v in sorted(terms.items()))
        if not terms:
            evidence = "Không có từ nào trùng bộ lọc sáu từ trong mô tả ngắn."
        detail = dict(rate_hz=20, ranges=spans, original=relative(video), pair_count=len(lines))
        preview = local(base / "preview", vid+".mp4")
        yield code, [row], dict(media=relative(preview), source=relative(path), detail=detail,
                                 caption=caption, evidence=evidence, cues=sorted(spans))


def waymo():
    base = DATA / "Waymo-E2E"
    for file in sorted(base.glob("*/scene.json")):
        scene, folder = load(file), file.parent
        code, seq = scene["code"], scene["sequence_id"]
        require(code == folder.name and checksum(folder / "scene.tfrecord") == scene["sha256"],
                "Sai TFRecord")
        rows, records, anchor = [], [], None
        for f in scene["frames"]:
            idx = f["frame_suffix"]
            require(f["frame_id"] == f"{seq}-{idx:03d}" and f["timestamp_micros"] == 0,
                    "Phải rà lại mã hoặc đồng hồ Waymo")
            require(set(f["images"]) == CAMERAS, "Thiếu góc máy")
            for field, length in (("ego_past_4hz", 16), ("ego_future_4hz", 20)):
                require(all(len(v) == length and all(map(math.isfinite,v))
                            for v in f[field].values()), "Quỹ đạo thiếu điểm")
            images = {}
            for camera, key in sorted(f["images"].items()):
                path = local(folder, key)
                require(path.stem == camera and path.parent.name == f"{idx:03d}", "Sai camera")
                check_image(path)
                images[camera] = relative(path)
                frames = [dict(frame_idx=idx, frame_id=f["frame_id"], timestamp_us=None)]
                caption = "Ảnh đơn, chưa xác nhận hành vi trong khung này."
                rows.append(new_scene("waymo_e2e", "camera-v1.0.0-val", seq, camera.lower(),
                                      f"{code}-{idx:03d}", frames, caption))
            if f["is_anchor"]:
                require(anchor is None and scene["anchor"] == idx, "Sai mốc xem")
                anchor = images["FRONT"]
            records.append(dict(suffix=idx, source_record=f["source_record_index"], images=images,
                                raw_time=f["timestamp_micros"], vx=f["ego_past_4hz"]["vel_x"][-1]))
        require(anchor and scene["frame_suffixes"] == [x["suffix"] for x in records], "Thiếu mốc xem")
        detail = dict(anchor=scene["anchor"], records=records, cluster=scene["scenario_cluster"])
        caption = f"Nhãn của cả chuỗi là “{scene['title_vi']}”. Cần kiểm tra sự kiện tại từng góc nhìn."
        evidence = f"{len(records)} mốc rời × 8 camera. Mọi timestamp bằng 0. Mốc xem {scene['anchor']}."
        yield code, rows, dict(media=anchor, source=relative(file), detail=detail, caption=caption,
                               evidence=evidence, cues=[scene["scenario_cluster"]])


# Ưu tiên xem, không phải đáp án. Q1/2/3 cùng ý định.
NEED = {
    "Q1": "Cùng người di chuyển trên vạch, thấy mốc bước xuống.",
    "Q4": "Cùng người đứng cạnh vạch suốt đoạn, không mất dấu.",
    "Q5": "Hỏi lại người dùng muốn đứng cạnh hay đang bước qua.",
    "Q6": "Xe máy, hai làn, quan hệ trước Ego và diễn biến chuyển làn.",
    "Q7": "Mưa và mật độ xe cùng khoảng, loại đường chỉ ướt.",
    "Q8": "Xe phía trước chuyển sang dừng và đúng đèn đỏ điều khiển hướng đó.",
    "Q9": "Đồng hồ chung, mốc bước lên vạch và mốc Ego giảm tốc muộn hơn.",
    "Q10": "Chứng cứ Ego dừng, đúng pha đèn chuyển xanh rồi xe đi tiếp.",
    "Q11": "Cùng vật rơi từ xe tải và xe máy tránh đúng vật đó sau khi rơi.",
    "Q12": "Theo một người đến vỉa hè đối diện trước khi đoạn kết thúc.",
}
HINTS = {
    "Q1": {"pedestrian", "Pedestrian", "has_pedestrian=True"},
    "Q6": {"motorcycle", "Cut_ins"},
    "Q7": {"rain", "weather=rainy"},
    "Q8": {"red"}, "Q10": {"green"}, "Q11": {"truck", "Foreign Object Debris"},
}


def screen(queries, manifest):
    for q in queries:
        qid = q["query_id"]
        topic = "Q1" if qid in {"Q2", "Q3"} else qid
        hints = "Q1" if topic in {"Q4", "Q9", "Q12"} else topic
        for code, item in manifest.items():
            cues = sorted(HINTS.get(hints, set()).intersection(item["cues"]))
            if topic == "Q5":
                state = "clarification_required"
            elif topic in {"Q9", "Q10"}:
                state = "missing_aligned_signal"
            elif item["dataset_id"] == "waymo_e2e" and topic != "Q7":
                state = "discontinuous"
            else:
                state = "review_first" if cues else "review_needed"
            yield [qid, q["query"], code, state, ", ".join(cues), NEED[topic], item["media"]]


def replay(manifest, code, idx=None, camera="FRONT"):
    if code not in manifest:
        return None, "unknown_id"
    item = manifest[code]
    d = item["detail"]
    if item["dataset_id"] == "waymo_e2e":
        key = d["anchor"] if idx is None else idx
        rel = next((r["images"].get(camera) for r in d["records"] if r["suffix"] == key), None)
        time = None
    else:
        offset = d.get("origin_frame", 0)
        key = offset if idx is None else idx
        j = key - offset
        if camera != "FRONT" or not 0 <= j < len(d.get("paths", [])) + d.get("pair_count", 0):
            return None, "unknown_frame"
        rel = d["paths"][j] if "paths" in d else d["original"]
        time = j * 1000000 // d["rate_hz"]
    if not rel:
        return None, "unknown_frame"
    try:
        local(DATA, rel)
    except ValueError:
        return None, "missing_asset"
    return dict(code=code, camera=camera, key=key, file=rel, playback_us=time), "ok"


def lookup(manifest, cue):
    return [code for code, entry in manifest.items() if cue in entry["cues"]]


def check_replay(manifest):
    probes = {"pedestrian": ["B01", "B03", "B04", "B05"], "motorcycle": ["B01"],
              "red": ["C02", "C03"], "green": ["C01", "C03", "C05"],
              "Cut_ins": ["W02"], "Foreign Object Debris": ["W04"], "missing-tag": []}
    for cue, expected in probes.items():
        require(lookup(manifest, cue) == expected, "Kết quả lọc lệch bản kê " + cue)
    require(replay(manifest, "???")[1] == "unknown_id", "Không chặn mã lạ")
    require(replay(manifest, "W02", -1)[1] == "unknown_frame", "Mốc giả")
    missing = {"B01": dict(manifest["B01"], detail=dict(paths=["__missing__.jpg"], rate_hz=5))}
    require(replay(missing, "B01")[1] == "missing_asset", "Không chặn ảnh mất")
    require(replay(manifest, "B01", 88)[0]["playback_us"] == 200000, "Sai gốc thời gian BDD")
    require(replay(manifest, "C03", 93)[0]["playback_us"] == 4650000, "Sai mốc CoVLA")
    require(replay(manifest, "W02", 110, "FRONT_RIGHT")[0]["playback_us"] is None, "Ép thời gian")
    count = 0
    for code, item in manifest.items():
        detail = item["detail"]
        if "records" in detail:
            pairs = [(f["suffix"], cam) for f in detail["records"] for cam in CAMERAS]
        else:
            pairs = [(i+detail.get("origin_frame", 0), "FRONT")
                     for i in range(detail.get("pair_count", len(detail.get("paths", []))))]
        for idx, camera in pairs:
            result, status = replay(manifest, code, idx, camera)
            require(status == "ok" and result["key"] == idx, "Không truy về nguồn")
            count += 1
    return count


def save_csv(name, columns, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as stream:
        w = csv.writer(stream)
        w.writerow(columns)
        w.writerows(rows)


def page(manifest):
    esc = html.escape
    parts = ['''<!doctype html><html lang="vi"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nhóm 4 · Kiểm chứng 15 mẫu</title>
<style>body{margin:2rem auto;padding:0 1rem;max-width:1060px;color:#16314b;background:#f3f7fa;
font:16px/1.55 system-ui}a{color:#075e8c}article{background:white;border-radius:10px;padding:1rem 1.4rem;
margin:1rem 0;border-left:5px solid #118176}small{color:#445768}summary{cursor:pointer}h2{margin:0}
nav{display:flex;flex-wrap:wrap;gap:1rem}td,th{padding:.35rem;border-bottom:1px solid #eee}
video,img{max-width:100%}</style><h1>Phase 1 · 15 cảnh thử</h1>
<p>Chỉ dùng cục bộ. Mô tả tạo từ nhãn nguồn và quy tắc. Không dùng làm đáp án chấm mù.
Mốc B và C tính theo video xem nhanh. Mã W là hậu tố gốc, không biểu thị giây.</p>
<nav><a href="../index.html">Ba bộ nguồn</a><a href="screening.csv">180 cặp cần rà</a>
<a href="manifest.json">Bản kê và khoảng bằng chứng</a><a href="scenes-0.4.json">Bản ghi 0.4</a>
<a href="review.csv">Phiếu trống</a></nav><hr><nav>''']
    parts.extend(f'<a href="#{code}">{code}</a>' for code in manifest)
    parts.append("</nav>")
    for code, item in manifest.items():
        d = item["detail"]
        parts.append(f'<article id="{code}"><h2>{code} · {esc(item["dataset_id"])}</h2>'
                     f'<p>{esc(item["caption"])}</p><p>{esc(item["evidence"])}</p>'
                     f'<a href="../{esc(item["media"])}">Mở mẫu</a> · '
                     f'<a href="../{esc(item["source"])}">Bằng chứng gốc</a>')
        if "records" in d:
            for rec in d["records"]:
                parts.append(f'<details><summary>Mốc {rec["suffix"]} · vₓ cuối lịch sử {rec["vx"]:.2f} m/s</summary>')
                for cam, rel in rec["images"].items():
                    parts.append(f'<a href="../{esc(rel)}">{esc(cam)}</a> &nbsp; ')
                parts.append("</details>")
        else:
            parts.append(f'<details><summary>Video và mốc đối chiếu</summary>'
                         f'<video width="800" controls muted preload="none" src="../{esc(item["media"])}"></video><p>')
            if "paths" in d:
                for j, path in enumerate(d["paths"]):
                    parts.append(f'<a href="../{esc(path)}">{j/5:.1f}s</a> ')
            for k, bands in d.get("ranges", {}).items():
                intervals = ", ".join(f"[{a/20:.2f}, {b/20:.2f})" for a, b in bands)
                parts.append(f'<br>{esc(k)} · {intervals} giây')
            parts.append("</p></details>")
        parts.append("</article>")
    parts.append("<p>Thông báo nguồn Waymo</p><pre style='white-space:pre-wrap'>" +
                 esc(read(DATA / "Waymo-E2E/NOTICE.txt")) + "</pre></html>")
    (OUT / "index.html").write_text("".join(parts), encoding="utf-8")


def main():
    require(DATA.is_dir() and DATA.resolve() == DATA and not OUT.is_symlink()
            and OUT.resolve() == OUT, "Kiểm tra lại đường dẫn dữ liệu riêng")
    checked = {name: verify(DATA / name) for name in ("BDD100K", "CoVLA", "Waymo-E2E")}
    manifest, rows = {}, []
    for adapter in (bdd, covla, waymo):
        for code, scenes, info in adapter():
            require(code not in manifest, "Trùng bản kê")
            first = scenes[0]
            info.update({k: first[k] for k in ("dataset_id", "dataset_version", "scene_id")})
            info["start_row"] = len(rows)
            info["row_count"] = len(scenes)
            manifest[code] = info
            rows.extend(scenes)
    require(len(manifest) == 15 and len(rows) == 258, "Đã thay lô 15 mẫu")
    validate(rows)
    count = check_replay(manifest)
    queries = load(LAB / "mau/truy-van.json")
    matrix = list(screen(queries, manifest))
    require(len(matrix) == 180, "Sai kích thước lô đối chiếu")
    summary = dict(checksums=checked, samples=len(manifest), scene_records=len(rows),
                   replay_keys=count, filters=7, pairs=dict(Counter(x[3] for x in matrix)))
    require(not any((OUT / name).is_symlink() for name in
                    ("manifest.json", "scenes-0.4.json", "summary.json", "screening.csv", "index.html")),
            "Đầu ra không được trỏ ra ngoài kho riêng")
    OUT.mkdir(exist_ok=True)
    dump(OUT / "scenes-0.4.json", rows)
    dump(OUT / "manifest.json", manifest)
    dump(OUT / "summary.json", summary)
    save_csv("screening.csv", ["Q", "Truy vấn", "Mẫu", "Trạng thái dữ liệu", "Gợi ý rà",
                               "Điều cần chứng minh", "Tham chiếu từ data"], matrix)
    # Không ghi đè nếu người chấm đã điền.
    if not (OUT / "review.csv").exists():
        save_csv("review.csv", ["Q", "Truy vấn", "Mẫu", "Người chấm", "Phán xét", "Mốc và camera",
                                "Căn cứ", "Hạn chế"], (x[:3]+[""]*5 for x in matrix))
    page(manifest)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

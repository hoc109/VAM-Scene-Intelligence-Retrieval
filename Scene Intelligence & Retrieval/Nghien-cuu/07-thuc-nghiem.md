# Kiểm chứng từng thành phần trên dữ liệu giả lập

[Ba câu hỏi nghiên cứu](../Team4_Research_and_Technical_Design.md#rq) · [Thiết kế so sánh](../Team4_Research_and_Technical_Design.md#ablation) · [Các khung Ngày 1](../samples/day01/README.md) · [Cài CLIP cục bộ](../../poc/README.md)

**Phạm vi** · 24/12/2026, CPU, dữ liệu phát triển. Hai chuỗi ảnh tự dựng và các biến thể Chương 9 dùng để tìm phản ví dụ. Chưa dùng BDD100K, CoVLA hay Waymo E2E. Số liệu dưới đây nằm ngoài 36 lượt eval và REG-01.

## 1. Ảnh tìm ra ứng viên nào, kiểm chứng sửa lỗi nào?

Mỗi chuỗi gồm bốn PNG cách nhau một giây. A có người đi xuống vạch. B có người đứng cạnh vạch suốt đoạn. CLIP chỉ nhận pixel và câu hỏi tiếng Anh. Khóa kỹ thuật dùng để mở ảnh. Điểm là cosine lớn nhất trên bốn khung. Nhánh chữ TF-IDF dùng mô tả từ nhãn đã rà. Giữ cố định điểm gộp RRF với c = 60 và chọn K = 1 cho ca chẩn đoán này.

| Câu và đáp án theo kịch bản | CLIP A / B | Đầu bảng trước kiểm | Đầu bảng sau kiểm | Nguyên nhân |
|---|---|---|---|---|
| Q1 · Đang qua vạch, A | 0,3242 / 0,3161 | A | A | A có sự kiện qua vạch |
| Q4 · Đứng chờ suốt đoạn, B | 0,3098 / 0,3065 | A | B | A bước xuống đường. B đủ độ phủ suốt đoạn |

Cả TF-IDF và CLIP đều xếp A trước B ở hai câu. Trước kiểm, cả hai phương pháp và RRF chỉ đúng 1/2. Thêm ảnh chưa tạo ra khác biệt về hạng trên cặp này. Khi dùng nhãn thời gian đã có để kiểm, RRF đúng 2/2. Đây là hiệu quả có hỗ trợ của nhãn. Hai ví dụ không đo khả năng tự phát hiện thời điểm qua đường.

## 2. Đảo thứ tự và thiếu tín hiệu

| Câu và chuỗi | Bỏ riêng điều kiện `before` | Đủ điều kiện |
|---|---|---|
| D05 · đứng rồi qua, S-N | Nhận | Nhận |
| D05 · đứng rồi qua, reverse | Nhận | Bác bỏ |
| D06 · qua rồi đứng, S-N | Nhận | Bác bỏ |
| D06 · qua rồi đứng, reverse | Nhận | Nhận |

Đơn vị là cặp câu–chuỗi trước khi lấy K. Cùng tác nhân, từ vựng và cửa sổ. Hai ca âm giảm từ 2/2 xuống 0/2 lần nhận sai. Hai ca dương cùng giữ 2/2. Bản đảo được dựng từ S-N, nên chỉ có một cảnh gốc ở phép thử này.

**Thử nhận xét Ego đã lưu.** Cố định mệnh đề “Ego giảm tốc” lấy từ bản nháp S-C đủ tốc độ. Vế tắt giữ nguyên mệnh đề cũ. Vế bật tính lại từ kênh hiện có. Chỉ so sự hiện diện của mệnh đề đó.

| Tín hiệu | Giữ bản cũ | Đối chiếu lại | Cách hiểu |
|---|---|---|---|
| 8, 8, 8, 6, 4 m/s | Giảm tốc | Giảm tốc | Giữ đúng 1/1 |
| Ẩn toàn bộ tốc độ | Giảm tốc | Chưa rõ | Loại 1/1 khẳng định thiếu nguồn |
| 8, 8, 8, 8, 8 m/s | Giảm tốc | Giữ tốc độ | Loại 1/1 khẳng định trái nguồn |

Ở hai hàng cuối, vế tắt cố tình dùng kết quả đã cũ. Phép thử này xác minh quy tắc tính lại hành vi trong `describe`. Nó chưa đo tần suất VLM tự sinh nhận xét sai hoặc khả năng rà toàn bộ caption.

<details>
<summary>Chạy lại hai phép thử ở mục 1–2</summary>

Từ gốc repo, dùng Python 3.10, cài `poc/requirements-clip.txt` và tải bốn tệp vào `$clip` theo [hướng dẫn CLIP](../../poc/README.md). Các nhánh bỏ kiểm chỉ đọc dấu vết trong bộ nhớ.

```powershell
$env:CLIP_DIR = $clip
@'
from pathlib import Path
import os
from poc.ingest import load, read, TEAM
from poc.search import parse, search
from poc.visual import clip_scores
from poc.describe import describe
from poc.development import collect

folder = Path(os.environ["CLIP_DIR"])
shots = read(TEAM / "samples/day01/segments.json")
keys = [dict(dataset_id="synthetic", **{k: r[k] for k in
         ("dataset_version","scene_id","sensor_id","segment_id")}) for r in shots]
for code in ("Q1", "Q4"):
    text = parse(code, "en")[1]
    sims = clip_scores(folder, keys, text)
    rows, _ = load("day01", "en")
    report = search(rows, None, text, 1, "en", visual_scores=sims)
    pool = sorted(report["candidate_checks"], key=lambda r: (-r["score"], r["candidate"]))
    off = pool[0]["candidate"][-1]
    on = next((r["candidate"][-1] for r in pool if r["verdict"] == "supported"), None)
    assert on == report["results"][0]["segment_id"]
    print(code, [round(v, 4) for v in sims], off, on)

for item in collect(1, False)["items"]:
    if item["id"] not in ("D05", "D06"):
        continue
    for candidate in item["output"]["candidate_checks"]:
        claims = candidate["bindings"][0]["claims"]
        assert any(c["reason"] == "before" for c in claims)
        off = all(c["status"] == "supported" for c in claims if c["reason"] != "before")
        print(item["id"], candidate["candidate"][2], off, candidate["verdict"])

rows, signal = load("chapter9")
scene = rows[2]
flat = dict(signal, samples=[dict(s, speed_mps=8) for s in signal["samples"]])
def has_claim(output):
    return any(c["actor_id"] == "ego" and c["label"] == "decelerating" for c in output["claims"])
draft = describe(scene, signal)
for name, raw in [("full", signal), ("hidden", None), ("flat", flat)]:
    current = describe(scene, raw)
    print(name, has_claim(draft), has_claim(current), current["ego_behavior"])
'@ | python -B -X utf8 -
```

</details>

## 3. Thử VLM trực tiếp từ ảnh

**Thiết lập** · [SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/d039ab0d4b9311b617e8ffec1d06c8464364aeb3), CPU, float32, hai luồng Torch, Transformers 4.57.3, PyTorch 2.14.1+cpu, Pillow 12.1.1, Python 3.10. Cùng bốn lần lấy ảnh, thứ tự như bảng. Tensor ảnh có kích thước `[1,4,3,512,512]`. Tắt chia ảnh, giải mã tham lam tối đa 48 token. Không truyền ID cảnh, đường dẫn, caption, nhãn tác nhân hoặc dữ liệu xe vào prompt.

**Lượt đầu.** Dùng cùng yêu cầu tiếng Anh cho cả ba đầu vào.

> Describe what changes across these four frames in chronological order. Use one short sentence.

| Ảnh đầu vào | Đầu ra quan sát được | Điều cần lưu ý |
|---|---|---|
| A thuận · 0, 1, 2, 3 | `A.` | Không có nhận xét về sự kiện. Không được tính đúng chỉ vì không có câu sai. |
| B thuận · 0, 1, 2, 3 | Mô tả đường, vạch qua đường, độ rộng hai làn và vạch đứt. | Không nêu người đứng chờ suốt đoạn. Cụm “a pedestrian crossing” có thể chỉ vạch qua đường. Không tự chuyển thành hành động đi bộ. |
| A đảo · 3, 2, 1, 0 | Nhắc một người qua đường rồi mô tả chức năng của các làn. | Chưa nêu thứ tự diễn biến. Không đủ căn cứ xác định làn riêng cho người đi bộ. |

Bản đảo chỉ kiểm độ nhạy với thứ tự ảnh. Đây không phải một cảnh gốc độc lập. Các mô tả ở bảng do người thực hiện tóm tắt từ lần chạy, chưa phải phiếu chấm đôi. Chưa chuyển lời mô hình thành sự kiện D1.

**Lượt chẩn đoán.** Sau khi xem lượt đầu, đổi đúng một yếu tố là yêu cầu người dùng. Câu này đã chỉ đích danh người, nên phải báo tách riêng. Đây là thử trên dev, có điều chỉnh prompt theo lỗi đã thấy.

> What does the person do from the first frame to the last? Describe the movement in one sentence. If it is unclear, say unknown.

| Chuỗi | Đầu ra nguyên văn | Kiểm tra sơ bộ với kịch bản |
|---|---|---|
| A thuận | `Cross the crosswalk.` | Có nhắc hành động qua vạch. Câu mang dạng chỉ dẫn, thiếu tác nhân và khoảng thời gian. |
| B thuận | `Move right.` | Không có căn cứ xác nhận người đi sang phải. Ảnh cho thấy người vẫn ở mép đường. |
| A đảo | `The person crosses the road.` | Chưa phân biệt được hướng hoặc thứ tự của hành động. |

**Hệ quả cho PoC.** Lưu hai câu dạng chỉ dẫn như bản nháp cần rà. Không chuyển chúng thành hành vi quan sát hoặc hành động Ego. Nếu loại hết các câu thiếu căn cứ ở một cảnh, vẫn chấm các sự kiện bị bỏ sót theo DL20. Chưa có bộ tự tách và kiểm mệnh đề VLM được đo độc lập. Phép thử S-C ở mục 2 chỉ kiểm mệnh đề tốc độ có cấu trúc.

Thời gian mỗi chuỗi ở lượt đầu lần lượt là 14,94, 17,62 và 17,24 giây. Ở lượt chẩn đoán là 15,06, 14,14 và 14,31 giây. Đo từ lúc xử lý ảnh đã mở đến giải mã câu, sau khi nạp mô hình. Mỗi cấu hình chỉ chạy một lần trên mỗi chuỗi. Đây là số quan sát cục bộ, chưa có trung vị ba lần lặp cùng đầu vào hay chi phí toàn luồng theo §12.3.

<details>
<summary>Chạy lại hai prompt cục bộ, dùng từng prompt cho cả ba chuỗi</summary>

Dùng môi trường Python riêng có Torch và TorchVision tương thích trên CPU. Máy thử dùng TorchVision 0.29.1+cpu. Trong PowerShell ở gốc repo, cài Transformers và Pillow như trên. Đặt `$env:SMOL_DIR` tới thư mục trọng số ngoài repo. Bước tải dưới đây chỉ cần làm một lần và dùng thư mục mới để tránh ghi đè. Không gửi ảnh tới dịch vụ ngoài.

```powershell
python -m pip install transformers==4.57.3 Pillow==12.1.1
$env:SMOL_DIR = Join-Path $env:TEMP ("t4-vlm-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $env:SMOL_DIR | Out-Null
$base = 'https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/resolve/d039ab0d4b9311b617e8ffec1d06c8464364aeb3'
$files = 'model.safetensors','added_tokens.json','chat_template.json','config.json','generation_config.json','merges.txt','preprocessor_config.json','processor_config.json','special_tokens_map.json','tokenizer.json','tokenizer_config.json','vocab.json'
foreach ($name in $files) {
    curl.exe -fsSL --retry 2 "$base/$name" -o (Join-Path $env:SMOL_DIR $name)
    if ($LASTEXITCODE -ne 0) { throw $name }
}
```

Chạy đoạn sau hai lần, lần thứ hai chỉ thay biến `prompt` bằng câu ở lượt chẩn đoán. In từng đầu ra và số giây xử lý sau khi nạp mô hình. Đây là phép thử mô tả tách khỏi CLI chính.

```powershell
$env:HF_HUB_OFFLINE = '1'
$env:USE_TF = '0'
$env:USE_FLAX = '0'
@'
import hashlib, os, time
from pathlib import Path
import torch
from PIL import Image
from transformers import AutoProcessor, AutoModelForImageTextToText

torch.set_num_threads(2)
folder = Path(os.environ["SMOL_DIR"])
with (folder / "model.safetensors").open("rb") as f:
    h = hashlib.sha256()
    for chunk in iter(lambda: f.read(1048576), b""):
        h.update(chunk)
assert h.hexdigest() == "74dea5904032e5ae99a2e0eef5179e6ac0f1dedc3ab0c7c2a5d4d387c843203e"
processor = AutoProcessor.from_pretrained(folder, local_files_only=True, use_fast=False)
model = AutoModelForImageTextToText.from_pretrained(
    folder, local_files_only=True, dtype=torch.float32, attn_implementation="eager").eval()
prompt = "Describe what changes across these four frames in chronological order. Use one short sentence."
messages = [{"role":"user", "content":[{"type":"image"} for _ in range(4)] +
             [{"type":"text","text":prompt}]}]
text = processor.apply_chat_template(messages, add_generation_prompt=True)
root = Path("Scene Intelligence & Retrieval/samples/day01/frames")
for name, order in [("001", [0,1,2,3]), ("002", [0,1,2,3]), ("001", [3,2,1,0])]:
    images = [Image.open(root / f"{name}_{i:02d}.png").convert("RGB") for i in order]
    start = time.perf_counter()
    x = processor(text=text, images=images, return_tensors="pt",
                  do_image_splitting=False, size={"longest_edge":512})
    with torch.inference_mode():
        output = model.generate(**x, max_new_tokens=48, do_sample=False, num_beams=1)
    ids = output[0, x["input_ids"].shape[-1]:]
    print(name, order, tuple(x["pixel_values"].shape),
          processor.decode(ids, skip_special_tokens=True), round(time.perf_counter() - start, 2), flush=True)
'@ | python -B -X utf8 -
```

</details>

## 4. Biên bản cần lưu cho lượt độc lập

T4-03 khóa phiên bản, phạm vi quyền, khóa cảnh gốc, camera và mốc ảnh. T4-02 lưu toàn bộ ứng viên cùng hạng và phiên bản encoder. T4-01 lưu prompt, bản nháp và mệnh đề trước/sau kiểm chứng. T4-04 ghép đáp án sau khi khóa kết quả. Mỗi cấu hình có một bản ghi riêng.

| Lượt / RQ | Cảnh gốc · họ câu · ngôn ngữ | Mức hỗ trợ · thay đổi duy nhất | Điểm tắt / bật, tử và mẫu | Sửa đúng / làm hỏng | Chưa xác minh · thời gian · RAM đỉnh |
|---|---|---|---|---|---|
| Chờ chạy | — | — | — | — | — |

Ghi rõ các ca chưa chấm, cặp bị loại và lý do. Chưa có nhãn độc lập thì không đưa số vào bảng nghiệm thu. Với câu sai do nhận diện hình ảnh, phân biệt không thấy sự kiện trong bản nháp với thấy đúng nhưng bị kiểm chứng loại nhầm. Giữ cả ví dụ thất bại để người khác có thể kiểm tra lại.

# Team 4 · Chạy hai PoC và đánh giá trên CPU

[Kiến trúc 6 + 1](../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch12) · [Quy tắc chấm](../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch11) · [Theo dõi ba nguồn](../Scene%20Intelligence%20%26%20Retrieval/T4-03.md#cv07)

**Phân biệt với kế hoạch Phase 2.** [ADR 0007](../docs/adr/0007-phase2-indexing.md) mô tả các phần cần triển khai ở [ngày 11–20](../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#kien-truc). CLI hiện chưa đồng bộ Drive, gọi Qwen, đọc cache C1/C2 hoặc mở Streamlit. Không cần API key để chạy các lệnh dưới đây. D05/D06 và D09/D10 hiện là ca dev. [Thử bật/tắt riêng từng điều kiện RQ2](../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#doi-chung-rq2) và [nhập nhãn CVAT](../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#gan-nhan) là công việc Phase 2.

Chạy từ thư mục gốc repo với Python 3.10 trong môi trường ảo. Các lệnh mặc định chạy cục bộ sau khi cài thư viện.

```powershell
python -m pip install -r poc/requirements.txt
python -B -X utf8 -m poc registry
python -B -X utf8 -m poc validate
python -B -X utf8 -m poc splits
python -B -X utf8 -m poc describe --scene S-C
python -B -X utf8 -m poc search --query "Tìm cảnh hiếm có người lộ ra rồi qua vạch."
python -B -X utf8 -m poc search --query D10 --hide-speed
python -B -X utf8 -m poc replay --fixture day01 --scene t4_sim_001
python -B -X utf8 -m poc evaluate --top-k 3
python -B -X utf8 -m unittest discover -s tests
```

## 01–02 · Nguồn và D1

| Đầu vào | Phạm vi | Chứng cứ có thể mở |
| --- | --- | --- |
| `--fixture chapter9` mặc định | S-N, S-R, S-C dài 4 giây | Mốc JSON, kênh tốc độ giả lập ở S-C |
| `--fixture worksheet` | SIM-A và SIM-B dài 3 giây, vi/en | Chuyển worksheet 0.2 sang D1 0.4, giữ biên mở |
| `--fixture day01` | t4_sim_001 và t4_sim_002 dài 4 giây | Tám PNG, nhãn thủ công theo kịch bản, mỗi ảnh ứng với một giây |
| `--bundle <file.json>` | Một nguồn và một phiên bản D1 đã chuẩn hóa | Mốc trong JSON và tối đa một kênh tốc độ đã căn chỉnh |

`registry` đọc nhãn từ [schema 0.4](../Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/scene.schema.json). T4-03, bộ chấm và CLI dùng chung [bộ kiểm dữ liệu](../Scene%20Intelligence%20%26%20Retrieval/T4-03/scene04.py). CLI đọc các tệp JSON trong `Nghien-cuu/mau/`. Bài kiểm thử đối chiếu chúng với năm khối JSON trong Chương 9. Phiếu 0.2 đi qua `scene-legacy.schema.json` trước khi chuyển sang 0.4. Danh sách chỉ bao phủ các nhãn D1 0.4 hiện hỗ trợ. `manifest` trả bản ghi nguồn. `splits` chỉ trả khóa, biên, phiên bản, cờ giả lập và nhóm đã tính. Hàm `split_manifest({"dev": dev_rows, "eval": eval_rows})` kiểm chéo trên toàn bộ các tập được truyền cùng lúc, gom theo nguồn và ID cảnh gốc bất kể camera, cửa sổ hay phiên bản. Giữ cùng ID gốc khi cắt đoạn. Trước khi chấm phải kiểm cả các bản đổi ID và họ truy vấn.

**Gói cục bộ.** Tệp JSON UTF-8 có đúng năm trường. `rows` là mảng bản ghi D1 0.4, `cameras` là danh sách camera được khai báo, `split` nhận `dev`, `regression` hoặc `eval`, `channel` nhận null hoặc tín hiệu như §9.3. Đặt `approved_for_local_use` bằng true sau khi nhóm xác nhận quyền. Cờ này là khai báo của người chuẩn bị. Tệp có dữ liệu hạn chế nằm ngoài Git.

```powershell
python -B -X utf8 -m poc validate --bundle $path
python -B -X utf8 -m poc search --bundle $path --query D08
```

Nếu một cảnh có nhiều góc máy hoặc cửa sổ, chỉ rõ `--scene <scene_id> --sensor <sensor_id> --segment <segment_id>` cho `replay` và `describe`. Khi còn nhiều bản ghi phù hợp, CLI báo lỗi để tránh mở nhầm khung.

### Đọc lô Phase 1 trên máy có quyền

[Hồ sơ T4-03](../Scene%20Intelligence%20%26%20Retrieval/T4-03.md#cv39) ghi kết quả Lead đối chiếu 15 mẫu và cách tạo **danh sách** bản ghi D1. Dùng `--approved-local-scenes` để xác nhận đang đọc trên máy được phép theo [ADR 0006](../docs/adr/0006-phase2.md) và chọn danh sách đó. Tùy chọn này chỉ dùng cho phát triển, không truyền kênh Ego. Gói có camera, split và kênh riêng vẫn dùng `--bundle`. Giữ các tệp và kết quả chứa mã nguồn trong `data/` trên máy.

```powershell
$local = 'data/phase1/scenes-0.4.json'
python -B -X utf8 -m poc validate --approved-local-scenes $local
python -B -X utf8 -m poc search --approved-local-scenes $local --query D03 --top-k 1
python -B -X utf8 -m poc search --approved-local-scenes $local --query D10
```

Dùng các khóa `--scene`, `--sensor` và `--segment` từ kết quả để gọi `describe` hoặc `replay` với cùng tệp. 10 đoạn có trục thời gian. 248 ảnh đơn của Waymo có `media_status=snapshot`, `playback_us=null` và thời gian khung `null`. Tra ảnh thật bằng công cụ T4-03. Với lô này D03 có ứng viên nhờ nhãn xe máy. D10 thiếu tín hiệu đồng bộ nên trả `insufficient_evidence`.

Nếu thiếu sự kiện có căn cứ, `describe` có thể hiển thị tóm tắt bằng quy tắc cùng ngôn ngữ của bản ghi thật. Trường `description_basis=source_rule_summary` đánh dấu nguồn này. Danh sách `claims` vẫn rỗng. Không dùng tóm tắt này để tính điểm, tìm kiếm hay suy ra hành động. Khi không có tóm tắt phù hợp, `description_basis=insufficient_evidence`.

Dữ liệu giả lập bị loại khỏi split `eval`. Chỉ S-C phiên bản fixture-v1 dùng quy tắc năm mẫu tốc độ của §9.3. Với các nguồn thật, bộ kiểm chứng giữ hành vi Ego ở mức chưa rõ trong khi chờ hiệu chuẩn.

## 03–05 · Hai PoC và đối chứng

- `describe` chỉ đưa quan sát có chứng cứ vào câu. `before` liệt kê cặp cùng tác nhân có biên so sánh được. `recommended_ego_action` tách riêng. Quy tắc minh họa gợi ý có điều kiện khi thấy người qua vạch, dẫn ID sự kiện và chờ người duyệt. Hành vi Ego cần nguồn tốc độ phù hợp. Đây là đầu ra nghiên cứu ngoại tuyến.
- `rare` cần cohort, tỷ lệ dưới ngưỡng và cùng người lộ ra trước khi qua vạch. `challenging` cần lý do. `interaction-heavy` cần hai quan hệ có chứng cứ phân biệt theo loại, cặp có hướng hoặc khoảng. `normal` cần nhãn đã rà và quan sát phù hợp. Thiếu cơ sở giữ danh sách rỗng.
- `search` nhận Q1–Q5, D01–D13, câu đã đăng ký và vài cách viết lại D08. Kiểm cả câu để giữ phủ định và thứ tự. Câu ngoài phạm vi trả `unsupported_query`. Câu mơ hồ D12 trả `clarification_needed`. D10 trả S-C, ẩn tốc độ trả `insufficient_evidence`. D11 lọc metadata theo khóa ổn định.
- Tìm kiếm mặc định quét TF-IDF trên các câu quan sát. Kiểm chứng từng điều kiện và gộp trùng trước khi lấy K. Cấu hình này không cần dịch vụ vector hay GPU.

### Thử CLIP trên tám ảnh Ngày 1

Chỉ chạy bước này nếu muốn so sánh xếp hạng ảnh và chữ. Lệnh tải bốn tệp của [CLIP ONNX đã khóa phiên bản](https://huggingface.co/Xenova/clip-vit-base-patch32/tree/6b7c523703ae26e39be4b03774966f8571c7f523) vào thư mục tạm mới. CLI kiểm SHA-256 trước khi nạp.

```powershell
python -m pip install -r poc/requirements-clip.txt
$clip = Join-Path $env:TEMP ("team4-clip-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $clip | Out-Null
$base = "https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/6b7c523703ae26e39be4b03774966f8571c7f523"
foreach ($name in "preprocessor_config.json","tokenizer.json","onnx/text_model_quantized.onnx","onnx/vision_model_quantized.onnx") {
    curl.exe -fsSL --retry 2 "$base/$name" -o (Join-Path $clip (Split-Path $name -Leaf))
    if ($LASTEXITCODE -ne 0) { throw "CLIP download failed" }
}
python -B -X utf8 -m poc search --fixture day01 --lang en --query Q1 --clip-dir $clip
python -B -X utf8 -m poc search --fixture day01 --lang en --query Q4 --clip-dir $clip
```

**Kết quả thử CPU.** Dùng cosine ảnh–câu lớn nhất trong bốn khung, gộp thứ hạng với TF-IDF bằng RRF, c = 60. Các đoạn hòa điểm nhận cùng hạng. Trường `candidate_checks` giữ điểm từng nhánh và lý do.

| Câu tiếng Anh | Cosine ảnh A / B | TF-IDF A / B | Sau kiểm chứng |
| --- | --- | --- | --- |
| Q1 · Đang qua vạch | 0,3242 / 0,3161 | 0,6928 / 0,6398 | A |
| Q4 · Đứng chờ suốt đoạn | 0,3098 / 0,3065 | 0,6617 / 0,5542 | B |

Ở Q4 cả hai nhánh ưu tiên A. Nhãn theo thời gian cho thấy người ở A đã bước xuống đường, nên bộ kiểm chứng loại A. Hai đoạn này chỉ kiểm đường chạy. Chưa có kết luận về lợi ích của CLIP trên video thật.

## 06 · Báo cáo D3 và chấm tay

```powershell
$report = Join-Path $env:TEMP ("team4-results-" + [guid]::NewGuid() + ".json")
python -B -X utf8 -m poc evaluate --top-k 3 --raw --out $report
python -B -X utf8 -m poc evaluate --top-k 3 --hide-speed
$sheet = Join-Path $env:TEMP ("team4-review-" + [guid]::NewGuid() + ".json")
python -B -X utf8 -m poc review --out $sheet
Write-Output $sheet, $report
```

Trong [ngày 19 của Phase 2](../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#ngay-19), T4-01 rà một checklist giả lập gồm 3 mô tả và 13 truy vấn. Người rà ghi `reviewer`, điền `ratings` của từng mục bằng `pass`, `fail`, `unknown` hoặc `na` và ghi nguồn, mốc, lý do trong `note`. Giữ null khi chưa chấm. Chấm tính đúng và đủ của mô tả, tính phù hợp của truy xuất. Ghi nhận xét về khuyến nghị riêng trong ghi chú. Sau khi lưu UTF-8, chạy `python -B -X utf8 -m poc evaluate --review $sheet`. Trình chấm kiểm cấu hình và đầu ra trùng với phiếu trước khi thống kê.

Hồi quy mở rộng Q6–Q12, REG-01 và D01–D13 vi/en là [đầu việc riêng](../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#hoi-quy) cần triển khai. Giữ nguyên mẫu số CLI hiện hành. Khi chấm trên cảnh thật, dùng [phiếu riêng theo cặp](../Scene%20Intelligence%20%26%20Retrieval/T4-04/phieu-cham/phieu-dev-D1-0.4.md) và [quy tắc đánh giá](../Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/06-danh-gia.md).

**Báo cáo phát triển** · `synthetic_dev_only`, tiếng Việt, K = 3. Ba cảnh Chương 9 và năm biến thể kịch bản kiểm D04, D05/D06, D13. Chỉ lấy [đáp án](dev_reference.json) sau khi chạy hai PoC. Các tác nhân, nhãn, vai và mốc phải khớp chính xác trên tập nhỏ cố định.

| Chỉ số | Kết quả | Phạm vi |
| --- | --- | --- |
| Recall@3 | 1,000 | Trung bình 11 câu có đáp án |
| Precision@3 | 0,394 | D01 có 3/3, mười câu có 1/3. Vị trí trống vẫn tính vào K |
| Accuracy trên mệnh đề cấu trúc | 13/13 | Gồm hành động cơ sở và quan hệ cụ thể, gộp mệnh đề trùng |
| Event completeness | 9/9 | Các hành động và quan hệ bắt buộc trên ba cảnh |
| Temporal consistency | 2/2 | Hai quan hệ trước–sau cùng người. S-C không có cặp bắt buộc, ghi null |
| Đối chứng | 2/2 | D09 thiếu tốc độ, D12 cần hỏi lại. Ngoài trung bình top K |
| Chấm tay | 0/16 | 3 mô tả và 13 lượt tìm kiếm trước khi nhận phiếu |

Ẩn tốc độ làm D10 mất đáp án. Khi đó Recall@3 trung bình còn 10/11. Tùy chọn `--raw` lưu cả phạm vi, câu, bằng chứng và cấu hình trong JSON xuất ra. Các tỷ lệ trên kiểm logic với nhãn đã biết. Nhóm chọn K=3, thêm K=1 và tIoU ≥ 0,5 khi rõ biên cho lượt đánh giá sau. CLI hiện chấm khớp cấu trúc. Chất lượng văn bản, tập độc lập 36 lượt, số đo theo nguồn thật và kiểm mù cần đánh giá riêng. [Thử vi↔en](../Scene%20Intelligence%20%26%20Retrieval/T4-02.md#kiem-tra-cheo) chạy riêng ngoài CLI.

Một quan hệ bắt buộc chỉ được tính đúng khi cả hai sự kiện khớp, có đúng chiều trước–sau và không có đường ngược tạo chu trình. Cặp lặp đúng cùng chiều chỉ tính một lần. Ví dụ, cùng ghi `n1 → n2` và `n2 → n1` ở S-N cho điểm thời gian 0/1. Quy tắc này độc lập với độ đầy đủ sự kiện.

## 07 · Mở rộng

`python -B -X utf8 -m poc handoff` minh họa khóa phục vụ kiểm thử. Danh sách huấn luyện trống. Chỉ cân nhắc xuất benchmark hoặc tuyển dữ liệu huấn luyện sau khi rà quyền, chất lượng và rò rỉ giữa các tập.

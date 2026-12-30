# Không gian làm việc của Trưởng nhóm · T4-04

[Phiên bản hiện hành 0.4](../Nghien-cuu/scene.schema.json) · [Kết quả kiểm tra](../Phase-1.md). Các nhận xét bên dưới về 0.1 và 0.2 áp dụng cho bộ phiếu cũ. Bộ chấm hiện tự chọn hợp đồng theo phiên bản đầu vào.

[Hồ sơ tổng hợp CV04–CV40](ho-so-T4-04.md) · [Phiếu số 2 · CV16](phieu-CV16.md) · [Biên bản BG14 & CV32](phieu-cham/bien-ban-BG14-CV32.md) · [Lịch 10 ngày của Lead](../T4-04.md) · [Lịch chung Nhóm 4](../task.md) · [Taxonomy](../Nghien-cuu/01-taxonomy.md) · [Tiêu chí đánh giá](../Nghien-cuu/06-danh-gia.md)

Thư mục này lưu trọn bộ hồ sơ điều phối Tuần 1–2 của Trưởng nhóm **T4-04**, bộ phiếu chấm độc lập tách khỏi chỉ mục tìm kiếm, công cụ tự động kiểm tra toàn vẹn dữ liệu (`0.1` & `0.2`, song ngữ `vi` & `en`) và danh sách câu hỏi gửi Mentor.

---

## 1. Danh mục tài liệu & công cụ của Lead trong thư mục này

| Tệp | Mục đích & Mốc sử dụng | Quy tắc chống lộ đáp án |
| --- | --- | --- |
| [ho-so-T4-04.md](ho-so-T4-04.md) | Hồ sơ tổng hợp toàn bộ 10 đầu việc `CV04` → `CV40` của Trưởng nhóm (đối xứng với [T4-01.md](../T4-01.md) và [T4-02.md](../T4-02.md)), sẵn sàng cho `BG39`–`BG40`. | Không chứa trong thư mục chỉ mục tìm kiếm. |
| [phieu-CV16.md](phieu-CV16.md) | Phiếu chấm số 2 của `T4-04` (`CV16`) đối chiếu với [phiếu số 1 của T4-01](../T4-01/phieu-CV13.md) trên cả bản `0.1` và `0.2` (`vi` & `en`). | Giữ riêng trong `T4-04/`; ghi rõ giới hạn kịch bản đã biết. |
| [phieu-cham/bien-ban-BG14-CV32.md](phieu-cham/bien-ban-BG14-CV32.md) | Biên bản đối chiếu `BG14` và bảng truy nguyên lỗi vòng thử Tuần 2 (`CV32`, phân tích lỗi `MiniLM` xếp sai `Q4`). | Lưu vết quyết định nâng cấp `0.1 → 0.2` và phân công sửa lỗi Tuần 3. |
| [Phiếu 0.1](phieu-cham/phieu-cham-trong-v0.1.md) · [Phiếu dev D1 0.4](phieu-cham/phieu-dev-D1-0.4.md) | Dùng 0.1 để tái hiện A/B. Dùng D1 0.4 cho hai cảnh mới ở Tuần 3. | Bản gốc mỗi người nằm ngoài Git, tách khỏi chỉ mục. |
| [phieu-cham/bang-doi-chieu-bat-dong-v0.1.md](phieu-cham/bang-doi-chieu-bat-dong-v0.1.md) | Mẫu biên bản trống dùng cho các đợt chấm đôi tiếp theo ở Tuần 3–6. | Chỉ mở sau khi hai người chấm đã khóa bản gốc. |
| [phieu-cham/qrels.schema.json](phieu-cham/qrels.schema.json) | JSON Schema Draft 2020-12 cho bộ đáp án tham chiếu (`qrels v0.1`), hỗ trợ ghép 1–1 qua `gt_event_uid`, độ bất định mốc thời gian và tách tập `dev` / `eval_holdout`. | Giữ riêng trong `T4-04/phieu-cham/`; cấm nạp vào chỉ mục tìm kiếm. |
| [check_integrity_and_metrics.py](check_integrity_and_metrics.py) | Script kiểm tra toàn vẹn logic cho cả `schema_version` `0.1` & `0.2` (`vi` & `en`) và kiểm chứng tự động công thức chấm theo `DL20`. | Dùng Python 3.10 và `jsonschema` 4.26.0. |

### Lệnh chạy nhanh cho Lead

Từ thư mục gốc của repository:

```powershell
# 1. Tự kiểm chứng các ca lỗi giả định (02-schema.md), đồng bộ song ngữ vi/en và bài tính mẫu (06-danh-gia.md)
uv run --isolated --python 3.10 --with jsonschema==4.26.0 python -B -X utf8 "Scene Intelligence & Retrieval/T4-04/check_integrity_and_metrics.py" self-test

# 2. Kiểm tra toàn vẹn tệp bản ghi cảnh 0.1 hoặc 0.2 (tiếng Việt vi hoặc tiếng Anh en)
uv run --isolated --python 3.10 --with jsonschema==4.26.0 python -B -X utf8 "Scene Intelligence & Retrieval/T4-04/check_integrity_and_metrics.py" validate-scenes "Scene Intelligence & Retrieval/Nghien-cuu/mau/canh-0.2.json"
uv run --isolated --python 3.10 --with jsonschema==4.26.0 python -B -X utf8 "Scene Intelligence & Retrieval/T4-04/check_integrity_and_metrics.py" validate-scenes "Scene Intelligence & Retrieval/Nghien-cuu/mau/canh-0.2-en.json"
```

---

## 2. Báo cáo rà soát 8 điểm vênh logic giữa các tài liệu hiện có & Hướng xử lý

Dưới đây là kết quả rà soát kỹ thuật xuyên suốt `01-taxonomy.md` → `06-danh-gia.md`, `scene-legacy.schema.json`, `canh.json`, `truy-van.json` và `samples/day01/` để bạn chủ động điều phối `T4-01`, `T4-02`, `T4-03` trong Tuần 1:

| # | Điểm vênh / Lỗ hổng phát hiện | Tệp liên quan | Cách đã xử lý hoặc cần giao thành viên |
| --- | --- | --- | --- |
| **1** | **Chưa khóa từ điển khóa mã (`slug`) cho thuộc tính**: Văn bản nháp dùng tiếng Việt tự do (*"đường đô thị, mưa, đông"*), còn `canh.json` dùng tiếng Anh (`traffic_density`, `weather`, `crosswalk`). Nếu để tự do, bộ lọc của `T4-03` sẽ không khớp mô tả của `T4-01`. | `01-taxonomy.md`, `canh.json` | **Đã cập nhật Mục 2.1 trong `01-taxonomy.md`**: khóa bộ `Controlled Vocabulary v0.1` (`snake_case`) cho `entities.kind`, `context`, `controls` và `events.relations.role`. |
| **2** | **Bẫy ràng buộc `status = "absent"` trong `scene-legacy.schema.json`**: Khi gán `status = "absent"` (*quan sát đủ và thấy không có*), schema bắt buộc `value` là chuỗi khác `null` và có `evidence_ids`. Nếu gán `value: null` sẽ bị lỗi validate. | `scene-legacy.schema.json`, `01-taxonomy.md` | **Đã quy ước rõ trong `01-taxonomy.md`**: khi dùng `absent`, trường `value` phải ghi tên điều kiện đã kiểm tra và bác bỏ (ví dụ `name="precipitation", value="rain", status="absent"`), đồng thời tách `road_surface="wet"` khỏi `weather="rain"` cho `Q7`. |
| **3** | **Mâu thuẫn giữa trạng thái "đang dừng sẵn" và sự kiện "chuyển sang dừng" (`E05`) ở `Q8` & `Q10`**: `03-nhan-su-kien.md` cho phép `E08` (*đi tiếp*) nối sau `E05` *hoặc* xe đã đứng yên từ đầu đoạn; nhưng `04-truy-van.md` lại bắt buộc `Q10` phải có đủ `E05 → E06 → E08`. Các clip ngắn 5–10s thường bắt đầu khi xe đã dừng sẵn chờ đèn đỏ (`left_censored`). | `03-nhan-su-kien.md`, `04-truy-van.md` | [Q8 và Q10](../Nghien-cuu/04-truy-van.md) đều cần chuyển từ chạy sang dừng E05. Riêng [E08](../Nghien-cuu/03-nhan-su-kien.md) có thể có căn cứ khi xe đã dừng từ trước. Thiếu E05 thì chưa chứng minh được toàn bộ Q10. |
| **4** | **Thiếu nhãn đối chứng cho hành vi giữ làn / đi đều của xe và Ego**: `Q6` có ca dễ nhầm là *"xe đi trước từ đầu và giữ làn"* hoặc *"chính Ego chuyển làn"*, nhưng `E01`–`E10` chưa có mã cho giữ làn hoặc Ego đổi làn. | `03-nhan-su-kien.md` | Theo [quy tắc E04](../Nghien-cuu/03-nhan-su-kien.md), xe giữ làn từ đầu hoặc chính Ego đổi làn là đối chứng của Q6. Giữ nguyên bộ nhãn, không suy ra sự kiện nhập làn khi thiếu bằng chứng. |
| **5** | **Sai số độ phân giải thời gian khi so thứ tự hai sự kiện khác tần số (`Q9`)**: Video 1–5 Hz chỉ xác định bước chân trong khoảng mở $(t_{\text{prev}}, t_{\text{first}}]$, trong khi CAN bus (`vEgo`) có tần số 20–100 Hz. So trực tiếp hai số nguyên `start_us` có thể kết luận sai thứ tự khi hai khoảng bất định chồng lấn. | `03-nhan-su-kien.md`, `06-danh-gia.md` | **Đã bổ sung quy tắc khoảng bất định vào `06-danh-gia.md` & trường `onset_uncertainty_us` trong `qrels.schema.json`**: chồng lấn biên bất định bắt buộc chấm `chưa rõ`. |
| **6** | **Tồn tại 2 bộ mẫu giả lập `A/B` khác thời lượng và câu chữ**: Bộ `demo-day1` (`canh.json`, `truy-van.json`) dài **3 giây** dùng `Q1`–`Q12` không kèm ảnh PNG; bộ `t4-day01-synthetic-v1` (`samples/day01/segments.json`, `T4-02/Day01/queries.json`) dài **4 giây** có 8 khung PNG dùng `Q01`–`Q05`. | `samples/day01/`, `Nghien-cuu/mau/` | **Lead kiểm soát ở `BG08` & `BG11` (Ngày 3)**: bắt buộc `T4-03` khóa chính xác 1 mã `dataset_version` trên đầu [phiếu chấm mù](phieu-cham/phieu-cham-trong-v0.1.md) trước khi giao `BG12`. |
| **7** | **JSON Schema chưa chặn được lỗi khóa ngoại, biên thời gian và trộn khuyến nghị vào `caption`**: JSON Schema chỉ kiểm kiểu từng trường đơn lẻ, không bắt được `start_us >= end_us`, `subject_id` không tồn tại, sự kiện đè lên `gaps` hoặc chép nhầm `ego_recommendation` vào `caption`. | `scene-legacy.schema.json`, `02-schema.md` | **Đã giải quyết bằng [check_integrity_and_metrics.py](check_integrity_and_metrics.py)**: tự động bắt đủ 10 nhóm lỗi logic và vượt qua toàn bộ 5 ca kiểm thử âm tính của `02-schema.md`. |
| **8** | **Thiếu cơ chế ngưỡng trả rỗng ($\tau$), trần `Precision@K` khi $R < K$ và quy tắc tách nhận xét đơn**: Tìm kiếm vector luôn trả điểm khác 0 nên không thể tự trả rỗng nếu thiếu ngưỡng $\tau$; `Precision@K` bị chặn bởi $\min(R, K)/K$ trên tập nhỏ/cảnh hiếm; tách câu ghép tự do làm lệch mẫu số giữa hai người chấm. | `06-danh-gia.md` | **Đã bổ sung đầy đủ cả 3 quy ước vào `06-danh-gia.md`** và cài đặt sẵn trong hàm chấm điểm của `check_integrity_and_metrics.py`. |

---

## 3. Sáu câu hỏi ban đầu và quyết định của Lead

Xem [hồ sơ chuyển giai đoạn](../Phase-1.md#chuyen-giai-doan) để phân biệt phương án làm việc, quyết định đã xác nhận và điều kiện còn thiếu. Dung lượng tải mô hình khác bộ nhớ chạy thực tế.

Lead đã chốt [ADR 0006](../../docs/adr/0006-phase2.md) và [ADR 0007](../../docs/adr/0007-phase2-indexing.md). Nhóm chủ động lấy tập con, dùng Drive theo nguồn và Qwen khi lập chỉ mục với trần 0 đồng. Học kiểm vùng Singapore và Free Quota Only tại BG44. Kiểm riêng [người rà nhãn](../Phase-2.md#gan-nhan) và tách [đối chứng RQ2](../Phase-2.md#doi-chung-rq2) khỏi 4N. Không cần hỏi lại mentor về ba lựa chọn này. Các câu hỏi gốc bên dưới dùng để đối chiếu khi trình BG39. Chỉ đề nghị mentor xem xét phần cần hỗ trợ thêm hoặc thay đổi phạm vi.

### Nhóm A · Dữ liệu nội bộ E2E Data Foundation & Chính sách bảo mật (Ưu tiên hỏi ngay Ngày 1–2)
1. **Nguồn cấp phát & gói tập con của `BDD100K`, `CoVLA`, `Waymo E2E`**:
   - Đội *E2E Data Foundation* đã có sẵn kho lưu trữ (mirror) nội bộ cho 3 bộ dữ liệu này chưa hay nhóm chủ động tải các gói công khai? Riêng với **BDD100K**, nhóm có được dùng gói **video gốc / tracking MOT 2020 (5 Hz)** để đảm bảo thông tin chuyển động theo thời gian không?
2. **Chính sách bảo mật khi chạy mô hình (Local vs Internal Server / API)**:
   - Nếu có nhu cầu vượt phạm vi xử lý cục bộ, nguồn nào được phép dùng trên hạ tầng nội bộ nào? Giữ dữ liệu gốc trên máy được phép cho đến khi có xác nhận mới.

### Nhóm B · Hạ tầng GPU cho `Qwen4` & Kiến trúc song ngữ Anh – Việt (`en` / `vi`)
3. **Tài nguyên GPU để chốt mô hình triển khai Phase 2 (Weeks 3–4)**:
   - Nhóm đã khảo sát CLIP, SigLIP 2, Qwen4 và các mô hình video. Mentor có yêu cầu chạy một biến thể cụ thể trong Tuần 3–4 không? Nếu có, xin xác nhận máy, GPU, VRAM, dung lượng trống, thời lượng và phạm vi dữ liệu được phép. Máy đã đo ở [V05a](../Team4_Research_and_Technical_Design.md#v05a) chạy được đối chứng CPU.
4. **Phạm vi đánh giá song ngữ `en` & `vi` (Đơn ngữ vs Xuyên ngôn ngữ)**:
   - Nhóm đã thiết kế schema và bộ truy vấn hỗ trợ cả **Tiếng Anh (`en`) và Tiếng Việt (`vi`)**. Ngoài hai chiều đơn ngữ (`en → en`, `vi → vi`), Mentor có muốn đưa cả chiều **truy vấn xuyên ngôn ngữ (`vi ↔ en` — ví dụ kỹ sư gõ tiếng Việt tìm trực tiếp trên kho mô tả tiếng Anh)** vào báo cáo đánh giá Phase 3 không?

### Nhóm C · Chuẩn đầu ra `Recommended Ego Actions`, Cảnh hiếm ưu tiên & Cỡ tập đánh giá
5. **Mức độ chi tiết và cách chấm `Recommended Ego Actions`**:
   - Work Plan Phase 2 & 3 yêu cầu đầu ra *CoVLA-style scene description* có cả **`recommended Ego actions`**. Mentor kỳ vọng phần này dừng ở **khuyến nghị hành vi điều khiển mức cao bằng ngôn ngữ tự nhiên** (ví dụ: *giảm tốc nhường đường / dừng chờ đèn đỏ / giữ làn quan sát thận trọng*, tách khỏi chỉ mục tìm kiếm sự kiện đã xảy ra) hay cần ánh xạ vào một bảng mã hành động chuẩn của đội E2E?
6. **Danh sách *Critical Rare Scenarios* ưu tiên của đội E2E & Quy mô tập kiểm chứng**:
   - Đội *E2E Data Foundation* có danh mục **tình huống hiếm / khó (*critical rare & interaction-heavy scenarios*)** cụ thể nào đang cần ưu tiên khai phá trên 3 bộ dữ liệu không?
   - Ở Phase 2 (kiểm tra thủ công) và Phase 3 (đo `Recall@K`, `Precision@K`, `accuracy`, `event completeness`, `temporal consistency`), Mentor kỳ vọng quy mô tập đánh giá khoảng bao nhiêu cảnh gốc và bao nhiêu câu truy vấn cho mỗi bộ dữ liệu?

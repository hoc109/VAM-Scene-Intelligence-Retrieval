# T4-04 · Hồ sơ tổng hợp Phân loại, Đánh giá, Rủi ro & Điều phối · Tuần 1–2

[Đối chiếu Phase 1](../Phase-1.md) · [Hồ sơ T4-03](../T4-03.md) · [Hồi quy bộ chấm](../T4-03/test_phase1.py). [Đánh giá RC5](../../poc/README.md) dùng các kịch bản phát triển. Việc chốt ngày, xác nhận chấm riêng và xác nhận nhận bàn giao được ghi riêng.

[Lịch điều hành của Lead](../T4-04.md) · [Kế hoạch nhóm](../task.md) · [Hồ sơ T4-01](../T4-01.md) · [Hồ sơ T4-02](../T4-02.md) · [Thiết kế kỹ thuật](../Team4_Research_and_Technical_Design.md) · [Công cụ & Câu hỏi Mentor](README.md)

**Trạng thái ngày 24/12/2026.** Tài liệu này tổng hợp đầy đủ 10 đầu ra `CV04` → `CV40` của Trưởng nhóm **T4-04**, nối liền mạch với sản phẩm đã nộp của `T4-01`, `T4-02`, bộ nghiên cứu song ngữ `vi`/`en` trong `Nghien-cuu/` và bản thiết kế kỹ thuật 14 chương. Các mốc `BG36`–`BG40` giữ trạng thái mở cho tới khi trình bày và nhận xác nhận từ Mentor.

**Quyết định ngày 28/12/2026.** Lead chốt CV04 bằng văn bản, xác nhận CV13/CV16, duyệt nội bộ CV37–40 và cho phép chuyển Phase 2. Xem [biên bản](../Phase-1.md#chuyen-giai-doan) và [ADR 0006](../../docs/adr/0006-phase2.md) cho phạm vi áp dụng.

| Ngày | Mã việc | Đầu ra của `T4-04` | Minh chứng mở nhanh | Trạng thái nội bộ |
| --- | --- | --- | --- | --- |
| 1 | [CV04](#cv04) | Phiếu phạm vi 2 chức năng song ngữ & câu hỏi mở | [Mục CV04](#cv04) · [6 câu hỏi Mentor](README.md) | Đã hoàn thiện |
| 2 | [CV08](#cv08) | Từ điển phân loại & Controlled Vocabulary `v0.1/v0.2` | [01-taxonomy.md](../Nghien-cuu/01-taxonomy.md) | Đã hoàn thiện & duyệt `0.2` |
| 3 | [CV12](#cv12) | Bộ phiếu chấm mù tách khỏi chỉ mục & schema `qrels` | [phieu-cham-trong-v0.1.md](phieu-cham/phieu-cham-trong-v0.1.md) · [qrels.schema.json](phieu-cham/qrels.schema.json) | Đã khóa mẫu |
| 4 | [CV16](#cv16) | Phiếu chấm số 2 & Biên bản đối chiếu `BG14` | [phieu-CV16.md](phieu-CV16.md) · [bien-ban-BG14-CV32.md](phieu-cham/bien-ban-BG14-CV32.md) | Đã đối chiếu kịch bản |
| 5 | [CV20](#cv20) | Kiểm tra độ phủ 12 câu × 10 nhãn × 3 nguồn | [Bảng độ phủ CV20](#cv20) | Đã chỉ rõ khoảng trống |
| 6 | [CV24](#cv24) | Quy tắc chia tập `dev` / `REG-01` / `eval` chống lộ đáp án | [Mục CV24](#cv24) · [04-truy-van.md](../Nghien-cuu/04-truy-van.md) | Đã khóa quy tắc |
| 7 | [CV28](#cv28) | Quy tắc chấm 2 chức năng (`DL20`, ghép 1–1, `tIoU`) | [06-danh-gia.md](../Nghien-cuu/06-danh-gia.md) · [check_integrity_and_metrics.py](check_integrity_and_metrics.py) | Đã kiểm chứng tự động |
| 8 | [CV32](#cv32) | Chấm vòng thử Tuần 2 & Truy nguyên lỗi `MiniLM` trên `Q4` | [bien-ban-BG14-CV32.md](phieu-cham/bien-ban-BG14-CV32.md) | Đã phân người xử lý |
| 9 | [CV36](#cv36) | Phiếu nghiệm thu `BG40` & Sổ rủi ro cập nhật `BG39` | [Mục CV36](#cv36) | Đã gán hạn xem lại |
| 10 | [CV40](#cv40) | Đề cương báo cáo Mentor & Lịch khởi động Tuần 3 | [Mục CV40](#cv40) | Đã duyệt nội bộ, chờ trình mentor |

---

<a id="cv04"></a>

## CV04 · Phạm vi PoC độc lập của Nhóm 4 (Song ngữ `vi` & `en`)

1. **Người dùng mục tiêu**: Kỹ sư phát triển & kiểm thử xe tự hành thuộc chương trình *E2E Data Foundation & Scenario Intelligence* cần (a) sinh nhãn mô tả cảnh có cấu trúc kiểu CoVLA và (b) truy hồi nhanh các tình huống thông thường, hiếm, khó và nhiều tương tác bằng câu hỏi tự nhiên (**Tiếng Việt hoặc Tiếng Anh**).
2. **Hai chức năng trình diễn độc lập trên cùng một hợp đồng dữ liệu**:
   - **PoC Scene-to-Text**: Xuất mô tả quan sát tự nhiên (`vi`/`en`), thực thể, bối cảnh, điều khiển giao thông, sự kiện có biên thời gian `[start_us, end_us)` + mốc chứng cứ, tách biệt rạch ròi **`ego_observed`** với **`ego_recommendation`** (*recommended Ego actions* theo Work Plan Phase 2–3).
   - **PoC Text-to-Scene**: Nhận câu truy vấn `vi` hoặc `en`, lọc và xếp hạng đoạn video kèm cửa sổ phát lại, khung đại diện, biên sự kiện và lý do chứng minh (hỗ trợ trả rỗng có mã lý do `no_match` / `insufficient_evidence` và hỏi làm rõ `clarification_needed`).
3. **Ba phán xét chuẩn & Hai lỗi dễ nhầm đã khóa**:
   - Chỉ gán **`Phù hợp`** khi đủ mọi điều kiện bắt buộc; **`Không phù hợp`** khi có bằng chứng bác bỏ ít nhất một điều kiện bắt buộc; **`Chưa rõ`** khi chưa bị bác bỏ nhưng thiếu bằng chứng (như mất dấu `D` hoặc thiếu kênh vận tốc Ego ở `Q9` × `A`).
   - *Lỗi dương tính giả*: Suy diễn người đang qua đường chỉ từ 1 khung đứng sát mép vạch, hoặc suy diễn xe Ego đã giảm tốc từ câu đề xuất *"nên giảm tốc"*.
   - *Lỗi âm tính giả*: Gán người đứng yên khi họ bị xe khác che khuất đúng khoảnh khắc bước xuống (`gaps`).

---

<a id="cv08"></a>

## CV08 · Taxonomy & Từ điển mã chuẩn hóa

Chi tiết đầy đủ tại [01-taxonomy.md](../Nghien-cuu/01-taxonomy.md). Ba quyết định cốt lõi do `T4-04` khóa cùng nhóm:
- Dùng bộ mã `snake_case` trung lập ngôn ngữ (`Controlled Vocabulary v0.1/v0.2`) cho `entities.kind`, `context`, `controls`, `extensions.vehicle_interaction` và `events.relations.role`, giúp đồng bộ hoàn toàn bản ghi `vi` và `en`.
- Chuẩn hóa 4 trạng thái `observed`, `absent` (ghi rõ điều kiện đã bác bỏ vào `value` kèm `evidence_ids`), `unknown` và `not_applicable`; tách `road_surface = "wet"` khỏi `weather = "rain"`.
- Tách 4 nhóm kịch bản theo đúng Work Plan (*Normal / Thông thường*, *Rare / Hiếm*, *Challenging / Khó*, *Interaction-heavy / Nhiều tương tác*), trong đó độ hiếm bắt buộc ghi kèm mẫu số `positive / eligible` trên tập tham chiếu xác định.

---

<a id="cv12"></a>

## CV12 · Thiết kế phiếu chấm độc lập tách khỏi chỉ mục

- Giữ [phiếu 0.1 cho A/B](phieu-cham/phieu-cham-trong-v0.1.md) để tái hiện. Dùng [phiếu trống D1 0.4](phieu-cham/phieu-dev-D1-0.4.md) cho hai cảnh dev mới. Git chỉ lưu mẫu trống và [schema qrels](phieu-cham/qrels.schema.json) cho lượt này. Lưu phiếu riêng, đáp án và bảng nối khóa ở `data/` trên máy có quyền.
- Cổng kiểm tra tự động [check_integrity_and_metrics.py](check_integrity_and_metrics.py) chặn ngay ở bước nạp nếu bản ghi cảnh chứa các trường rò rỉ đáp án (`query_id`, `relevance`, `ground_truth`, `qrels`) hoặc chép lẫn văn bản `ego_recommendation` vào trường `caption` dùng để lập chỉ mục.

---

<a id="cv16"></a>

## CV16 · Phiếu chấm số 2 & Đối chiếu `BG14`

- Xem chi tiết tại [phieu-CV16.md](phieu-CV16.md) và [bien-ban-BG14-CV32.md](phieu-cham/bien-ban-BG14-CV32.md).
- Cả hai người chấm (`T4-01` và `T4-04`) khớp `4/4` trên bốn cặp `Q1/Q4 × A/B` và thống nhất nâng cấp từ `0.1` lên `0.2` (gắn `evidence_ids` tới từng câu trong `extensions.claims[]`, bổ sung `extensions.vehicle_interaction = unknown` và nêu rõ biên kết thúc khi `P01` còn trên vạch).

---

<a id="cv20"></a>

## CV20 · Kiểm tra độ bao phủ & Thứ tự ưu tiên tìm mẫu thật đầu Tuần 3

Đối chiếu 12 câu nghiên cứu (`Q1`–`Q12` song ngữ `vi`/`en`), 10 nhãn (`E01`–`E10`) và trạng thái mẫu hiện có trong repo:

| Nhóm chủ đề (Work Plan) | Câu truy vấn đại diện | Nhãn / Trường cần kiểm | Mẫu giả lập hiện có (`demo-day1` / Thiết kế §9.3) | Khoảng trống dữ liệu thật cần bổ sung ở Tuần 3 | Nguồn & Người săn mẫu |
| --- | --- | --- | --- | --- | --- |
| Người đi bộ & Vạch | `Q1`–`Q5`, `Q12` | `E01`, `E02`, `E03`, `gaps` | Có `SIM-A` (`E01→E02`), `SIM-B` (`E01`), D chỉ là kịch bản mất dấu trên giấy; `Q12` đang `R = 0` | Cần chuỗi video thật có `track_id` cho cả 3 ca: đang qua, đứng chờ suốt đoạn và đã bước lên vỉa hè đối diện (`E03`). | **BDD100K (MOT 5 Hz)** · `T4-03` & `T4-01` |
| Tương tác phương tiện | `Q6`, `Q11` | `E04`, `E09`, `E10` | S-C có xe máy nhập làn. Q11 có phép thử riêng với cùng vật hoặc khác vật trong [test_phase1.py](../T4-03/test_phase1.py) | Cần cặp dương/âm cho xe máy cắt mặt Ego vs xe đi trước giữ làn (`Q6`); săn mẫu vật rơi + xe lách tránh (`Q11` – ứng viên hiếm). | **Waymo E2E** · `T4-03` & `T4-01` |
| Điều kiện giao thông | `Q7` | `weather`, `road_surface`, `traffic_density` | Chưa có mẫu trong `SIM-A/B` (`unknown`) | Cần cặp mưa + đông xe vs đường ướt sau mưa nhưng không mưa / xe đỗ tĩnh sát lề. | **BDD100K** · `T4-03` & `T4-02` |
| Điều khiển giao thông | `Q8`, `Q10` | `signal_state`, `applies_to`, `E05`, `E06`, `E08` | Mới có quy tắc tốc độ lý tưởng trên giấy | Cần đoạn có đèn đỏ/đổi xanh đúng làn áp dụng kèm đối chứng đèn đỏ của hướng giao cắt. | **CoVLA & BDD100K** · `T4-03` & `T4-01` |
| Hành vi Ego đồng bộ | `Q9`, `Q10` | `vEgo`, `E07`, `E05`, `E08`, `ego_observed` | Có khối telemetry giả lập `sim-speed-01` (`S-C`) | Cần clip thực ghép đồng hồ ảnh với `vEgo` (CoVLA) hoặc `past_states` (Waymo E2E), có cả cặp giảm tốc *trước* và *sau* mốc sự kiện. | **CoVLA & Waymo E2E** · `T4-03` & `T4-02` |

> **CV20 cập nhật.** Đã kiểm 15 mẫu, sàng lọc [180 cặp](../Nghien-cuu/04-truy-van.md#sang-loc) và chọn 27 cặp ưu tiên rà. Chưa có cảnh thật được chấm mù. Không suy tần suất hiếm từ lô chọn trước.

---

<a id="cv24"></a>

## CV24 · Quy tắc chia tập Phát triển (`dev`), Hồi quy (`REG`) và Đánh giá độc lập (`eval`)

1. **Khóa tập phát triển & hồi quy**:
   - Giữ worksheet A/B 3 giây, ca D trên giấy, tám ảnh Day 1 của hai đoạn 4 giây và fixture Chương 9 ở phía phát triển. Tách các câu nghiên cứu, 13 lượt dev và REG-01 khỏi điểm đánh giá tổng quát.
2. **Ba nguyên tắc chống lộ đáp án khi mở dữ liệu thật ở Tuần 3–6**:
   - *Theo cảnh gốc* · [split_manifest](../../poc/storage.py) dùng `(dataset_id, scene_id)` trên tất cả các tập được truyền cùng lúc. Giữ mọi phiên bản, cửa sổ và camera của cùng cảnh ở cùng phía. Rà thêm các trường hợp đổi ID. Vẫn giữ phiên bản trong khóa bằng chứng D1 theo [ADR 0002](../../docs/adr/0002-d1.md).
   - *Theo họ ý định & song ngữ*: Mọi câu diễn đạt lại, đảo vế đối chứng và **cả hai bản ngôn ngữ Tiếng Việt (`vi`) – Tiếng Anh (`en`) của cùng một họ truy vấn** phải đi cùng một tập.
   - *Khóa cấu hình trước khi chấm*: `T4-02` và `T4-03` đóng băng mã băm đầu vào, cấu hình xếp hạng và cổng chứng cứ (`protocol.json`) trước khi `T4-04` đối chiếu với tệp `qrels`.

**Ánh xạ tên tập.** D1 `dev` ứng với qrels `dev`, ví dụ đã biết đáp án dùng `dev_illustration`, D1 `eval` ứng với `eval_holdout`. Qrels 0.1 chưa có tên riêng cho `regression`. Báo REG-01 riêng phía phát triển theo [ADR 0004](../../docs/adr/0004-evaluation.md).

---

<a id="cv28"></a>

## CV28 · Chốt công thức chấm hai chức năng

Đã chuẩn hóa tại [06-danh-gia.md](../Nghien-cuu/06-danh-gia.md), đồng bộ với Chương 11 của [Team4_Research_and_Technical_Design.md](../Team4_Research_and_Technical_Design.md#metrics) và cài đặt tự động trong [check_integrity_and_metrics.py](check_integrity_and_metrics.py):
- **Scene-to-Text**: (1) *Accuracy* trên nhận xét nguyên tử kiểm chứng được `Đúng / (Đúng + Sai)` (báo kèm tỷ lệ `Chưa rõ` và khẳng định thiếu nguồn); (2) *Event Completeness*; (3) *Temporal Consistency* theo `DL20` (giữ mọi quan hệ thời gian bắt buộc trong mẫu số); (4) rà riêng `ego_recommendation` không cộng vào hành vi quan sát.
- **Text-to-Scene**: Ghép 1–1 theo thứ tự hạng qua mã sự kiện duy nhất `gt_event_uid` (chống đếm trùng nhiều cửa sổ của cùng một sự kiện); báo `Precision@K` (kèm trần $\min(R, K)/K$), `Recall@K`, `Hit@K`, tỷ lệ từ chối/trả rỗng đúng trên các ca `no_match` / `insufficient_evidence`, và `tIoU` trên biên hành động dự đoán khi đánh giá định vị thời gian.

---

<a id="cv32"></a>

## CV32 · Kiểm tra vòng thử nhỏ Tuần 2 & Truy nguyên lỗi

- Đã xác nhận tự động bằng `check_integrity_and_metrics.py` và `T4-02/test_week2.py`: 4 bộ bản ghi mẫu (`0.1` và `0.2`, cả `vi` lẫn `en`) đều hợp lệ 100%, không rò rỉ đáp án, không trộn `ego_recommendation` vào `caption`.
- Đã lập bảng truy nguyên 3 lỗi trọng tâm (`ERR-W2-01` đến `ERR-W2-03`) trong [bien-ban-BG14-CV32.md](phieu-cham/bien-ban-BG14-CV32.md), chỉ rõ lỗi `MiniLM` xếp `A > B` ở `Q4` thuộc tầng **`E-XepHang`** (vector ngữ nghĩa thiếu kiểm chứng độ phủ thời lượng `E01`), giao `T4-02` & `T4-03` giải quyết bằng cổng `evidence gate` (`P1-01`, `P1-02`) ở Tuần 3.

---

<a id="cv36"></a>

## CV36 · Sổ rủi ro hợp nhất (`BG39`) & Điều kiện đặt ngưỡng nghiệm thu (`BG40`)

| Mã rủi ro | Vấn đề & Tác động tới PoC | Phương án xử lý & Dự phòng | Người phụ trách | Mốc kiểm lại |
| --- | --- | --- | --- | --- |
| `RISK-01` (`AUD-V01`) | Khả năng dùng tại máy, lưu Drive và gửi khung phụ thuộc nguồn và đích. | Áp dụng [ADR 0007](../../docs/adr/0007-phase2-indexing.md). Kiểm từng đích, chỉ đưa số tổng hợp và giả lập lên Git. | T4-03 và T4-04 | BG41, BG44 và trước khi đổi đích |
| `RISK-02` (`AUD-V02` / `V05a`) | Chưa xác minh quota Qwen4-35B-A3B hoặc có nguy cơ phát sinh phí. [Giới hạn máy](../T4-02.md#cv18) áp dụng cho bản local. | Từ BG44 kiểm Singapore, đúng model, số dư và hạn. Chặn gọi khi chưa xác nhận Free Quota Only. Tách mã lượt Gemini Free Tier hoặc VLM local. Dự trù lần chạy mới BG79. | T4-04 và T4-01 | BG44, BG50, BG60 và trước mỗi lô |
| `RISK-03` (`P1-01`) | Mù thứ tự thời gian & lượng từ *"suốt đoạn"* khi chỉ dùng `TF-IDF` unigram hoặc `MiniLM` mean-pooling (đã tái hiện ở `Q4`). | Bắt buộc đi qua cổng kiểm tra biên sự kiện, khoảng bất định và `gaps` theo từng chủ thể trước khi trả kết quả cuối. | `T4-02` & `T4-03` | Giữa Tuần 3 |
| `RISK-04` (`P1-02`) | Trả nhầm kết quả cho câu hỏi hành vi Ego khi nguồn thiếu CAN bus / vận tốc, hoặc trộn lời khuyên Ego vào quan sát. | Khóa cứng `ego_observed` tách khỏi `ego_recommendation`; trả `[]` kèm `insufficient_evidence` khi thiếu kênh vận tốc đã đồng bộ. | `T4-01` & `T4-03` | Giữa Tuần 3 |
| `RISK-05` (`P1-03` / `AUD-V04`) | Nhầm camera, đếm trùng sự kiện hoặc lộ đáp án giữa các tập. | Kiểm khóa khung `(dataset_id, dataset_version, scene_id, sensor_id, frame_idx)` bằng bộ đọc D1. Tách cảnh gốc và họ ý định theo [CV24](#cv24), chấm riêng trên cảnh mới. | `T4-03` & `T4-04` | Cuối Tuần 3 |

**Lịch đặt ngưỡng nghiệm thu số học (`AUD-V05`)**: Không đặt ngưỡng từ 2 mẫu giả lập. Sau 2 ngày đầu Tuần 3 khi chạy xong đường cơ sở (`TF-IDF` + cổng chứng cứ) trên lô mẫu thật đầu tiên của tập `dev`, `T4-04` tổng hợp điểm baseline để thống nhất ngưỡng mục tiêu Phase 3 với Mentor trước khi mở tập `eval_holdout`.

---

<a id="cv40"></a>

## CV40 · Phân công trình bày Ngày 10 (`BG36`–`BG40`) & Kế hoạch khởi động Tuần 3

### 1. Kịch bản báo cáo Mentor 5 phần (`BG36`–`BG40`)
- **`BG36` (`T4-01`)**: Lý thuyết hiểu cảnh, tracking, VLM vs VLA, bộ nhãn `E01`–`E10` và mẫu mô tả `0.2` tách bạch quan sát với `recommended Ego actions`.
- **`BG37` (`T4-02` trình bày, `T4-03` cung cấp ma trận nguồn)**: Khảo sát `BDD100K`, `CoVLA`, `Waymo E2E`; so sánh `CLIP`, `SigLIP 2`, `Qwen4-35B-A3B`, `TF-IDF` vs `MiniLM` ONNX và giới hạn phần cứng đã đo. Giải thích Qwen chỉ tạo C1, nhóm tìm kiếm cục bộ và kiểm D3.
- **`BG38` (`T4-03`)**: Kiến trúc CLI hai luồng (`ingest → events → describe → index → search + evidence gate → local replay`), xử lý đa camera, trả rỗng và gộp trùng.
- **`BG39` (`T4-04 · Lead`)**: Sổ rủi ro `RISK-01`..`RISK-05` (`P1-01`..`P1-03`), phương án dự phòng CPU/GPU và **6 câu hỏi gốc và phần cần trao đổi thêm với mentor** ([T4-04/README.md](README.md)).
- **`BG40` (`T4-04 · Lead`)**: Taxonomy song ngữ `vi`/`en`, quy tắc chia tập chống rò rỉ, 5 chỉ số đánh giá chính thức (`Recall@K`, `Precision@K`, `Accuracy`, `Event Completeness`, `Temporal Consistency` `DL20`) và minh họa truy nguyên lỗi `Q4` của `MiniLM`.

### 2. Phân công 2 ngày đầu Tuần 3 (theo ADR 0006, ADR 0007 và Phase-2.md)

| Thành viên | Nhiệm vụ ưu tiên đầu Tuần 3 | Đầu ra kiểm tra tại buổi sync nội bộ đầu tiên |
| --- | --- | --- |
| **T4-03** | Tuyển 20–25 đoạn ngày 11–13, thử SQLite giả lập sau khóa phiếu. Kiểm quyền, chọn hai cảnh dev mới (`dev-1`, `dev-2`) và chạy lại `ingest` với khóa đủ nguồn, phiên bản, cảnh, camera, đoạn. Đối chiếu đồng hồ, mở lại khung đại diện và lập quan sát/chấm riêng cho cả hai cảnh trước 14:00 ngày 12. | Hai bản ghi hợp lệ cho `dev-1`, `dev-2` (và bản kê ba nguồn), hai bảng quan sát riêng, hai phiếu gốc của Bình trước 14:00 ngày 12. Dùng fixture công khai khi chưa đủ quyền. |
| **T4-01** | Ghi quan sát dev-1, chấm trước 14:00 ngày 12. Thử G053 và CVAT trên giả lập. Nếu cần, rà riêng đầu vào dev-2. | Quan sát và phiếu dev-1, mô tả S-C tách khuyến nghị Ego, mã kiểm R2 và bản xuất CVAT mẫu. |
| **T4-02** | Khóa cấu hình CPU, lập timeline cho `dev-2`, giao gói mô tả niêm phong và mã băm tệp hạng kín lúc 11:30 ngày 12 (ẩn thứ hạng với cả ba người chấm), rồi chấm riêng `dev-2` trước 14:00. Rà đầu vào dev-1 nếu cần. Dựng khung Streamlit giả lập sau khi nộp phiếu. | Ghi tập, phiên bản, ngôn ngữ, K, giờ lưu tệp hạng kín, phiếu gốc của Chiến cho `dev-2` và căn cứ cho từng kết quả. Báo riêng phần trên dữ liệu thật chưa đo được. |
| **T4-04 · Lead** | **Không trực tiếp gán nhãn.** Kiểm vùng Singapore và quota 0 đồng ngày 11. Kiểm tách người rà, cảnh, họ câu và giờ khóa của bốn phiếu gốc (Chi và Bình cho `dev-1`, Bình và Chiến cho `dev-2`) trước 14:00 ngày 12. Trong khung 14:00–16:00, khi đủ bốn phiếu, đối chiếu, phân xử và khóa `qrels` dev trước khi mở hạng và tính điểm. Đo công chấm và đề xuất ngưỡng sau baseline. | Giao [BG48](../Phase-2.md#ngay-12) cho Bình lúc 16:00. Biên bản đối chiếu bốn phiếu gốc có dấu thời gian, số cặp đồng thuận và bất đồng, thời gian thực tế, `qrels` đã kiểm (gồm tiền đối chiếu khóa D1, camera và vai) hoặc lý do hoãn. Ghi quyết định về ngưỡng trước khi mở eval. |

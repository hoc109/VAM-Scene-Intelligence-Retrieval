# Biên bản đối chiếu BG14 & Phân tích lỗi vòng thử Tuần 2 (CV16 · CV32 · BG27)

**Chủ trì:** `T4-04 · Lead` · **Thành viên tham gia đối chiếu:** `T4-01` ([phieu-CV13.md](../../T4-01/phieu-CV13.md)), `T4-02` ([T4-02.md](../../T4-02.md#cv30)).

---

## 1. Kết quả đối chiếu hai phiếu chấm trên kịch bản phát triển (`BG14` / `CV16`)

| Hạng mục đối chiếu | Kết quả `T4-01` vs `T4-04` | Phân tích của Lead & Quyết định cập nhật quy tắc |
| --- | --- | --- |
| **4 cặp `Q1/Q4 × A/B`** | Trùng kết luận **`4/4`** (`0` cặp chưa rõ trên `{A, B}`; cùng chấm `Chưa rõ` trên ca giả định `D`) | Do `A/B` là kịch bản minh họa đã biết từ Ngày 1, kết quả `4/4` chỉ xác nhận hai người áp dụng nhất quán định nghĩa `E01`/`E02`, **không báo cáo làm độ đồng thuận mù**. Giữ mục `AUD-V04` mở cho lượt chấm mù đầu Tuần 3. |
| **Độ mịn tách nhận xét đơn ở `A (0.1)`** | `T4-01` tách `5` nhận xét (`5/5`); `T4-04` tách `4` nhận xét (`4/4`) do câu ghép *"bước lên vạch và tiếp tục đi qua đường"* | **Mã `R1-QuyTacNhan`**: Cả hai đã thống nhất sang bản `0.2` ([canh-0.2.json](../../Nghien-cuu/mau/canh-0.2.json) & [canh-0.2-en.json](../../Nghien-cuu/mau/canh-0.2-en.json)) tách từng câu gắn `evidence_ids` trong `extensions.claims[]` và áp dụng quy tắc 4 nhóm nhận xét nguyên tử ở [06-danh-gia.md](../../Nghien-cuu/06-danh-gia.md) → khớp tuyệt đối `6/6` ở `A 0.2` và `3/3` ở `B 0.2`. |
| **Ranh giới *"đang qua đường"* (`E02`) vs *"đã sang tới lề bên kia"* (`E03`)** | Thống nhất tách riêng `E02` và `E03` | Ghi rõ trong `caption` `0.2` trạng thái biên cuối (*"vẫn còn trên vạch / still on the crosswalk"*), giúp `Q1`–`Q3` khớp `A` còn `Q12` bác bỏ được `A`. |
| **Công thức `Nhất quán thời gian`** | Chốt theo `DL20` | Giữ **tổng quan hệ thời gian bắt buộc trong tham chiếu** ở mẫu số (bỏ sót 1 sự kiện làm mất quan hệ bắt buộc bị tính `0/1`; chỉ số phụ `temporal_order_accuracy_mentioned_only` chỉ dùng để chẩn đoán). |

---

## 2. Phân tích & Truy nguyên lỗi vòng thử Tuần 2 (`CV32` / `BG25`–`BG27`)

Đối chiếu bảng xếp hạng cố định `dev-vi-ab-02` ([T4-02/ranks.json](../../T4-02/ranks.json)) với đáp án đã khóa trên `canh-0.2.json`:

| Phương pháp | `Q1` (*đang qua đường*) | `Q4` (*đứng cạnh vạch suốt đoạn, chưa bước xuống*) | `Precision@1` / `Recall@1` (TB 2 câu) | `Precision@2` (trần tối đa `0.50`) / `Recall@2` |
| --- | --- | --- | --- | --- |
| **TF-IDF (`lexical`)** | Hạng 1: `A (0.6221)` > `B (0.2745)` (**Đúng**) | Hạng 1: `B (0.7084)` > `A (0.3353)` (**Đúng**) | `1.00` / `1.00` | `0.50` / `1.00` |
| **MiniLM (`paraphrase-multilingual-MiniLM-L12-v2`)** | Hạng 1: `A (0.7169)` > `B (0.4770)` (**Đúng**) | Hạng 1: **`A (0.7225)` > `B (0.6217)` (SAI)** | `0.50` / `0.50` | `0.50` / `1.00` |

### Bảng truy nguyên lỗi & Phân công xử lý cho Tuần 3

| Mã lỗi | Ca tái hiện | Hiện tượng | Tầng lỗi | Nguyên nhân gốc rễ đã xác minh | Hướng khắc phục ở PoC Tuần 3 & Người nhận |
| --- | --- | --- | --- | --- | --- |
| `ERR-W2-01` | `Q4` × `MiniLM` trên `canh-0.2.json` ([ranks.json](../../T4-02/ranks.json)) | `MiniLM` xếp `A (0.7225)` cao hơn `B (0.6217)` dù `A` chỉ đứng `1 s` rồi bước xuống đường. | **`E-XepHang`** *(không phải lỗi `E-MoTa` vì `caption` A/B đã viết đúng 100% diễn biến)* | Vector câu trung bình (`mean pooling`) bị hút bởi độ trùng ngữ nghĩa chủ đề (*"người đứng cạnh vạch ở mép vỉa hè"*, *"bước xuống đường"*), nhưng **mù điều kiện độ phủ thời lượng (*"suốt đoạn"*) và toán tử phủ định (*"chưa"*)**. | **T4-02 & T4-03**: Giữ `TF-IDF` làm mốc đối chứng bắt buộc; kết hợp bước xếp hạng ứng viên với **cổng hậu kiểm chứng cứ (`evidence gate` – `P1-01`)** kiểm tra `duration(E01)` phủ kín cửa sổ, `gaps == []` và không tồn tại `E02` cho cùng chủ thể. |
| `ERR-W2-02` | Ca thử từ khóa phủ định ở [T4-02 · CV14](../../T4-02.md#cv14) | Câu mô tả *"Người đi bộ không qua đường trên vạch, chỉ đứng cạnh vạch"* đạt điểm TF-IDF `0.8081` với `Q1`, cao hơn câu mô tả đúng dùng từ đồng nghĩa (`0.0000`). | **`E-XepHang`** | `TF-IDF` unigram khớp mặt chữ không phân biệt được từ phủ định *"không"* và trượt khi mô tả dùng từ đồng nghĩa khác hẳn câu hỏi. | **T4-02**: Dùng gộp hạng (`RRF`) giữa từ khóa + ngữ nghĩa để tăng độ phủ ứng viên, sau đó lọc bằng nhãn sự kiện có cấu trúc (`E02` vs `E01`). |
| `ERR-W2-03` | Truy vấn thiếu tín hiệu `Q9` trên `{A, B}` (`P1-02`) | Cả `TF-IDF` lẫn `MiniLM` đều trả danh sách xếp hạng điểm dương cho `A` và `B` nếu hỏi về *"Ego giảm tốc"*, dù `ego_observed.status = "unknown"`. | **`E-XepHang` / Thiếu cổng `Abstention`** | Độ tương đồng văn bản chỉ khớp phần vế sau (*"người bước lên vạch"*), không tự từ chối khi thiếu kênh vận tốc Ego. | **T4-03 & T4-02**: Cài đặt cổng `P1-02` trả `results = []` kèm `reason_code = "insufficient_evidence"` khi câu yêu cầu hành vi Ego nhưng `ego_observed.status == "unknown"`. |

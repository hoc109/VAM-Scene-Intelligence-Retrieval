# Phiếu chấm độc lập (Bản trống v0.1 · CV12 / CV13 / CV16)

**Lưu ý bảo mật đánh giá (`T4-04` quản lý):**
- Mỗi người chấm (`T4-01` và `T4-04`) sao chép tệp này ra một bản riêng (ví dụ `phieu-T4-01.md` và `phieu-T4-04.md`), điền độc lập và lưu bản gốc trước mốc `BG13` (13:30 Ngày 4).
- **Tuyệt đối không đưa tệp này vào thư mục dữ liệu lập chỉ mục tìm kiếm.**
- Không trộn hai bộ mẫu giả lập đang có trong repo: ghi chính xác `dataset_version` đã khóa ở `BG11` (`demo-day1` dài 3 giây trong `Nghien-cuu/mau/canh.json` **hoặc** `t4-day01-synthetic-v1` dài 4 giây có 8 khung PNG trong `samples/day01/segments.json`).

---

## 0. Thông tin phiên chấm (Khóa trước khi chấm)

| Trường thông tin | Giá trị khóa ở BG11 / BG12 |
| --- | --- |
| Người chấm (`rater_id`) | `T4-01` / `T4-04` *(chọn 1)* |
| Thời điểm hoàn thành bản gốc | `YYYY-MM-DD HH:MM` |
| Nguồn & phiên bản dữ liệu (`dataset_id` / `dataset_version`) | |
| Dữ liệu thật hay giả lập (`is_synthetic`) | `true` / `false` |
| Ngôn ngữ mô tả & truy vấn đang chấm (`language`) | `vi` / `en` *(ghi rõ nếu chấm song song cả hai bản)* |
| Phiên bản quy tắc (`taxonomy_version` / `schema_version`) | `0.1` / `0.1` |
| Danh sách mã đoạn được giao | `A`, `B` *(thêm `D` ở mục kiểm thử quy tắc thiếu bằng chứng)* |

---

## 1. Quan sát nguồn trước khi đọc mô tả (Chống thiên kiến từ văn bản)

> **Quy trình bắt buộc:** Mở chuỗi khung hình / kịch bản nguồn trước, tự ghi danh sách chủ thể, sự kiện chuẩn và khoảng mất dấu theo [03-nhan-su-kien.md](../../Nghien-cuu/03-nhan-su-kien.md). Sau khi khóa bảng này mới mở trường `caption` để chấm Phần 2.

| Mã đoạn | Mã chủ thể | Mã nhãn sự kiện chuẩn (`E01`–`E10`) hoặc trạng thái | Khoảng quan sát `[start_us, end_us)` | Cắt biên (`left` / `right`) | Mốc chứng cứ / Khoảng mất dấu (`gaps`) | Trạng thái Ego từ nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| `A` | | | | | | |
| `B` | | | | | | |

---

## 2. Phần A · Chấm chức năng Scene-to-Text (Mô tả cảnh)

### 2.1. Tách nhận xét đơn (Atomic Claims) và kiểm chứng sự thật
Tách phần mô tả quan sát thành các nhận xét đơn theo 4 nhóm nguyên tử trong [06-danh-gia.md](../../Nghien-cuu/06-danh-gia.md) (*1: Thực thể & vị trí tĩnh · 2: Hành động đơn · 3: Quan hệ thời gian/nhân quả · 4: Bối cảnh/đèn/Ego quan sát*). **Không** đưa câu khuyến nghị Ego vào bảng này.

| Đoạn | STT nhận xét | Nhóm (1–4) | Nội dung nhận xét đơn tách từ mô tả | Mốc & bằng chứng đối chiếu trong nguồn | Phán xét (`Đúng` / `Sai` / `Chưa rõ`) | Ghi chú lỗi (suy diễn, nhầm chủ thể, đảo mốc...) |
| --- | --- | --- | --- | --- | --- | --- |
| `A` | `A-C1` | | | | | |
| `A` | `A-C2` | | | | | |
| `A` | `A-C3` | | | | | |
| `B` | `B-C1` | | | | | |
| `B` | `B-C2` | | | | | |
| `B` | `B-C3` | | | | | |

### 2.2. Độ đầy đủ sự kiện & Tính nhất quán thứ tự thời gian

| Đoạn | Số sự kiện chuẩn ở Mục 1 | Số sự kiện được nhắc đúng chủ thể & hành động | Sự kiện bị bỏ sót hoặc nhắc thừa | Số cặp sự kiện có thứ tự chuẩn & cùng được nhắc | Số cặp đúng thứ tự | Ghi chú cặp bị đảo hoặc thiếu vế |
| --- | --- | --- | --- | --- | --- | --- |
| `A` | | | | | | |
| `B` | | | | | | |

### 2.3. Kiểm tra riêng trường hành vi Ego & khuyến nghị Ego

| Đoạn | Mô tả có trộn khuyến nghị vào phần quan sát không? (`Có` / `Không`) | Trạng thái `ego_observed` ghi trong bản ghi | Nội dung `ego_recommendation` (nếu có) | Đánh giá sơ bộ khuyến nghị (`Hợp ngữ cảnh` / `Thiếu căn cứ` / `Chờ chuẩn duyệt` / `Không có`) |
| --- | --- | --- | --- | --- |
| `A` | | | | |
| `B` | | | | |

### 2.4. Tổng hợp chỉ số Scene-to-Text trên phiếu cá nhân

| Đoạn | Đúng / (Đúng + Sai) *(phần kiểm chứng được)* | Tỷ lệ Chưa rõ / Tổng nhận xét | Độ đầy đủ sự kiện | Nhất quán thời gian |
| --- | --- | --- | --- | --- |
| `A` | `/` | `/` | `/` | `/` *(hoặc KAD)* |
| `B` | `/` | `/` | `/` | `/` *(hoặc KAD)* |

---

## 3. Phần B · Chấm mức độ phù hợp Text-to-Scene (4 cặp phát triển chính)

> **Quy tắc:** Đọc nguyên văn câu truy vấn (`vi` hoặc `en`), gạch chân điều kiện bắt buộc (chủ thể, hành động, vị trí, thời lượng/phủ định *"suốt đoạn"* / *"throughout ... without"*). Chỉ chọn một trong ba giá trị: **`Phù hợp`**, **`Không phù hợp`**, hoặc **`Chưa rõ`**. Lưu ý cặp câu song ngữ `Q1` (`vi`/`en`) và `Q4` (`vi`/`en`) có cùng đáp án sự kiện chuẩn. Không nhìn điểm xếp hạng của `T4-02` khi điền bảng này.

- **`Q1`** (`vi`): *"Tìm đoạn người đi bộ đang qua đường trên vạch."*
  - (`en`): *"Find segments where a pedestrian is crossing the street on a crosswalk."*
- **`Q4`** (`vi`): *"Tìm đoạn người đứng cạnh vạch suốt đoạn và chưa bước xuống đường."*
  - (`en`): *"Find segments where a pedestrian stands beside the crosswalk on the sidewalk throughout the clip without stepping onto the road."*

| Mã cặp | Mã cảnh & Cửa sổ xét `[start_us, end_us)` | Phán xét (`Phù hợp` / `Không phù hợp` / `Chưa rõ`) | Khoảng hành động chuẩn `[gt_start_us, gt_end_us)` *(nếu Phù hợp)* | Mốc chứng cứ hoặc lý do bác bỏ / chưa rõ |
| --- | --- | --- | --- | --- |
| `Q1 × A` | | | | |
| `Q1 × B` | | | | |
| `Q4 × A` | | | | |
| `Q4 × B` | | | | |

---

## 4. Phần C · Phụ lục kiểm thử quy tắc ca biên (Thảo luận nội bộ Ngày 4–5, thống kê riêng)

Dùng để kiểm tra hai người chấm có xử lý giống nhau với **ca mất dấu (`D`)**, **câu mơ hồ (`Q5`)** và **câu không có đáp án trong cửa sổ ngắn (`Q12`)** hay không:

| Trường hợp thử | Phán xét hoặc hành động hệ thống kỳ vọng | Căn cứ theo quy tắc v0.1 | Điểm quy tắc còn dễ hiểu khác nhau |
| --- | --- | --- | --- |
| `Q1 × D` *(mất dấu từ giây 1)* | | | |
| `Q4 × D` *(mất dấu từ giây 1)* | | | |
| `Q5` *(câu hỏi không nêu hành động)* | | | |
| `Q12 × A` & `Q12 × B` *(yêu cầu đã tới vỉa hè đối diện)* | | | |

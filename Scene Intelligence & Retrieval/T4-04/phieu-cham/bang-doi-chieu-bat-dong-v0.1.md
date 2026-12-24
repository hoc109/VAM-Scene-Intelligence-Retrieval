# Biên bản đối chiếu chấm độc lập & Phân tích lỗi (v0.1 · BG14 / CV16 / CV32)

**Người chủ trì:** `T4-04 · Lead` · **Người đối chiếu cùng:** `T4-01` (và `T4-02`, `T4-03` ở Ngày 8 `CV32`).

> **Điều kiện mở biên bản:** Chỉ điền tệp này **sau khi** cả hai bản chấm gốc của `T4-01` (`CV13`) và `T4-04` (`CV16`) đã được lưu độc lập với dấu thời gian trước `BG13`. Không sửa ngược lại hai phiếu gốc sau khi đã mở đối chiếu.

---

## 1. Thống kê độ đồng thuận thô trên tập phát triển (Ngày 4 · BG14)

- **Phiên bản dữ liệu & quy tắc:** `dataset_version = ...` · `taxonomy_version = 0.1`
- **Liên kết phiếu gốc 1 (`T4-01`):** `...`
- **Liên kết phiếu gốc 2 (`T4-04`):** `...`

### 1.1. Đồng thuận ở Phần B (4 cặp truy vấn – đoạn `Q1/Q4 × A/B`)

| Chỉ tiêu thống kê | Số lượng / Mẫu số | Ghi chú giới hạn |
| --- | --- | --- |
| Số cặp hai người **trùng kết luận** (cùng `Phù hợp`, cùng `Không phù hợp` hoặc cùng `Chưa rõ`) | `/ 4` | A/B là kịch bản đã thảo luận ở Ngày 1 nên đồng thuận cao chỉ xác nhận quy trình, chưa đại diện dữ liệu thật. |
| Trong đó: số cặp **cùng chọn `Chưa rõ`** (thống kê riêng) | `/ 4` | |
| Số cặp **bất đồng** cần phân xử | `/ 4` | |
| Độ lệch biên thời gian `gt_start_us` / `gt_end_us` ở các cặp cùng `Phù hợp` | `... µs` | Kiểm tra cách đặt biên lúc bắt đầu bước chân. |

### 1.2. Đồng thuận ở Phần A (Tách nhận xét đơn & chấm mô tả Scene-to-Text)

| Đoạn | Tổng nhận xét đơn (`T4-01` vs `T4-04`) | Số nhận xét trùng phán xét | Lệch do cách tách câu ghép hay do đánh giá bằng chứng? | Quyết định thống nhất mẫu số |
| --- | --- | --- | --- | --- |
| `A` | `...` vs `...` | | | |
| `B` | `...` vs `...` | | | |

---

## 2. Bảng ghi nhận & phân xử bất đồng (`CV16`)

**Mã nguyên nhân bất đồng:**
- `R1-QuyTacNhan`: Định nghĩa nhãn sự kiện hoặc điều kiện bắt đầu/kết thúc chưa chặt.
- `R2-BienThoiGian`: Khác nhau cách chọn mốc đầu/cuối hoặc xử lý sai số giữa hai khung hình.
- `R3-ChuTheTheoDoi`: Nhầm danh tính chủ thể hoặc gán nhầm hướng đèn giao thông (`applies_to`).
- `R4-ThieuBangChung`: Một người suy diễn qua khoảng bị che/ngoài đoạn, người kia giữ `Chưa rõ`.
- `R5-HieuTruyVan`: Hiểu khác phạm vi từ khóa trong câu hỏi (ví dụ *"dừng"*, *"suốt đoạn"*, *"gần"*).

| Hạng mục / Cặp | Phán xét gốc `T4-01` | Phán xét gốc `T4-04` | Mã nguyên nhân (`R1`–`R5`) | Kết luận phân xử cuối cùng & Căn cứ | Tài liệu cần sửa sang `v0.2` & Người thực hiện |
| --- | --- | --- | --- | --- | --- |
| | | | | | |
| | | | | | |

---

## 3. Bảng truy nguyên lỗi toàn luồng PoC (Ngày 8–9 · `CV32` / `BG27` / `BG28`)

Dùng khi ghép kết quả chạy của `T4-01` (mô tả), `T4-02` (xếp hạng) và `T4-03` (mở đoạn) với đáp án đã khóa:

**Tầng phát sinh lỗi:**
- `E-Nguon`: Sai tần số lấy mẫu, lệch đồng hồ camera – CAN, thiếu khung hình hoặc sai đường dẫn.
- `E-MoTa`: Mô tả bỏ sót sự kiện, suy diễn hành vi Ego khi thiếu tín hiệu, đảo thứ tự hoặc trộn khuyến nghị vào văn bản tìm kiếm.
- `E-XepHang`: Trùng từ khóa nhưng sai hành động (như `"qua"` trong TF-IDF), gộp trung bình vector làm mất thứ tự thời gian, thiếu ngưỡng trả rỗng $\tau$.
- `E-MoDoan`: Trả lặp hai kết quả cùng một sự kiện, mở sai cửa sổ phát lại, sai `representative_frame_id` hoặc lỗi khi gặp mã lạ.
- `E-QuyTac`: Đáp án tham chiếu hoặc điều kiện câu hỏi chưa chặt, cần sửa phiếu chấm và chấm lại.

| Mã lỗi | Ca tái hiện (Câu / Đoạn / Phương pháp) | Hiện tượng quan sát được | Tầng lỗi (`E-...`) | Cách kiểm tra cô lập (giữ nguyên yếu tố nào, thay yếu tố nào) | Người xử lý | Hạn kiểm tra lại (`BG28`–`BG31`) | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ERR-01` | | | | | | | |
| `ERR-02` | | | | | | | |
| `ERR-03` | | | | | | | |

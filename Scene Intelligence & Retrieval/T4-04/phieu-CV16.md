# Phiếu số 2 · CV16 · T4-04 · Rà soát độc lập của Lead (Bản 0.1 & đối chiếu 0.2)

[Phiếu số 1 của T4-01](../T4-01/phieu-CV13.md) · [Biên bản đối chiếu BG14 & CV32](phieu-cham/bien-ban-BG14-CV32.md) · [Phiếu chấm mù trống cho Tuần 3](phieu-cham/phieu-cham-trong-v0.1.md)

**Ghi chú minh bạch đánh giá (24/12/2026 · T4-04):**
- Kịch bản ba giây `SIM-A` / `SIM-B` đã có kỳ vọng công khai từ Ngày 1 ([Phieu-bai-toan.md](../Ngay-01/Phieu-bai-toan.md#bang-chung)), nên phiếu này đóng vai trò **kiểm thử quy tắc chấm, cách tách nhận xét đơn và ranh giới nhãn** từ phía Trưởng nhóm `T4-04`, **không công bố làm chỉ số đồng thuận mù độc lập (`AUD-V04`)**.
- Phép chấm mù thực sự giữa hai người sẽ dùng [phieu-cham-trong-v0.1.md](phieu-cham/phieu-cham-trong-v0.1.md) trên các đoạn video thật chưa công khai đáp án vào đầu Tuần 3.
- Phiếu này nằm trong `T4-04/`, tách hoàn toàn khỏi chỉ mục và đầu vào của `run_demo.py` / `run_week2.py`.

---

## 1. Danh sách sự kiện chuẩn lập từ nguồn trước khi đọc `caption`

Nguồn: `t4-worksheet / demo-day1`, camera `CAM_FRONT_DEMO`, cửa sổ `[0, 3 000 000)` µs. Áp dụng chung cho cả bản mô tả tiếng Việt (`vi`) và tiếng Anh (`en`).

| Cảnh | Chủ thể | Sự kiện & Biên chuẩn | Cắt biên (`left` / `right`) | Quan hệ thứ tự bắt buộc (`DL20`) | Tín hiệu & Tương tác xe |
| --- | --- | --- | --- | --- | --- |
| `SIM-A` (`A`) | `P01`, `Z01` | `A-1`: `E01` `[0, 1 000 000)`<br>`A-2`: `E02` `[1 000 000, 3 000 000)` | `A-1`: cắt trái<br>`A-2`: cắt phải (còn trên vạch) | 1 quan hệ bắt buộc: `A-1` trước `A-2` (`end(A-1) = start(A-2) = 1s`) | Tương tác xe: `unknown`<br>Hành vi Ego: `unknown` |
| `SIM-B` (`B`) | `P02`, `Z01` | `B-1`: `E01` `[0, 3 000 000)` | Cắt cả hai biên (chưa biết trước 0 s và sau 3 s) | `0` cặp quan hệ sự kiện (`N/A`) | Tương tác xe: `unknown`<br>Hành vi Ego: `unknown` |
| `SIM-D` *(ca biên)* | `P03`, `Z01` | Thấy ở mép lúc `0 s`; `gaps` `[1 000 000, 3 000 000)` do xe che | Mất quan sát sau `0 s` | Không đủ căn cứ xác lập sự kiện kéo dài | Không suy diễn đứng yên hay qua đường trong vùng `gaps` |

---

## 2. Phần A · Chấm Scene-to-Text theo quy tắc tách nhận xét đơn 4 nhóm

### 2.1. Chấm bản gốc `0.1` ([canh.json](../Nghien-cuu/mau/canh.json) / [canh-en.json](../Nghien-cuu/mau/canh-en.json))

| Đoạn | Mã nhận xét | Nhóm nguyên tử | Mệnh đề kiểm chứng (`vi` / `en`) | Căn cứ nguồn | Phán xét của `T4-04` |
| --- | --- | --- | --- | --- | --- |
| `A` | `A01-1` | 1 · Vị trí/trạng thái đầu | `P01` đứng ở mép vỉa hè / *stands at the curb edge* | `t0`, sự kiện `A-1` | **Đúng** |
| `A` | `A01-2` | 2 · Hành động đơn | `P01` bước lên vạch và tiếp tục đi qua đường / *steps onto the crosswalk and continues walking across* | `t0 → t1 → t2`, sự kiện `A-2` | **Đúng** *(theo nghĩa đang đi `E02`, chưa hàm ý `E03`)* |
| `A` | `A01-3` | 3 · Quan hệ thời gian | Đứng ở mép *rồi* mới bước lên vạch / *stands ... then steps* | `A-1 [0,1s)` trước `A-2 [1,3s)` | **Đúng** |
| `A` | `A01-4` | 2 · Trạng thái biên cuối | Đoạn kết thúc khi `P01` vẫn còn trên vạch / *ends while still on the crosswalk* | `t2`, `right_censored = true` | **Đúng** |
| `B` | `B01-1` | 1 · Vị trí/trạng thái | `P02` đứng cạnh vạch trên vỉa hè / *stands beside the crosswalk on the sidewalk* | `t0` | **Đúng** |
| `B` | `B01-2` | 3 · Độ phủ thời lượng | Duy trì vị trí đó *suốt đoạn* / *throughout the entire segment* | `t0–t2` liên tục, `gaps = []` | **Đúng** |
| `B` | `B01-3` | 2 · Phủ định có phạm vi | *Chưa bước xuống đường* trong đoạn / *has not stepped onto the roadway* | `B-1` phủ `[0,3s)`, bác bỏ `E02` trong cửa sổ | **Đúng** |

- **Điểm `T4-04` chấm bản `0.1`**:
  - `A (0.1)`: Độ đúng kiểm chứng = `4/4` (`T4-01` tách bước lên vạch và đi tiếp thành 2 dòng nên ra `5/5` — cùng tỷ lệ `1.00`, khác độ mịn tách động từ nối; đã chuẩn hóa ở bản `0.2` dưới đây). Đầy đủ sự kiện = `2/2`. Nhất quán thời gian (`DL20`) = `1/1`.
  - `B (0.1)`: Độ đúng kiểm chứng = `3/3` (khớp tuyệt đối `3/3` với `T4-01`). Đầy đủ sự kiện = `1/1`. Nhất quán thời gian = `N/A`.
  - Khuyến nghị Ego ở `A`: Đã tách riêng khỏi `caption` (`status = needs_review`), dẫn đúng `t1, t2`, không trộn thành hành vi xe đã phanh.

### 2.2. Xác nhận bản nâng cấp `0.2` ([canh-0.2.json](../Nghien-cuu/mau/canh-0.2.json) / [canh-0.2-en.json](../Nghien-cuu/mau/canh-0.2-en.json))

- Ở bản `0.2`, `caption` được tách sẵn thành `4` câu có `evidence_ids` ở `A` (tương ứng `6` nhận xét nguyên tử khi tách riêng mốc *"ở giây thứ nhất"* và quan hệ *"sau đó"* như [T4-01 · CV29](../T4-01.md#cv29)) và `2` câu ở `B` (`3` nhận xét nguyên tử).
- **Kết luận rà của `T4-04`**: Xác nhận `6/6` nhận xét đúng ở `A 0.2` và `3/3` nhận xét đúng ở `B 0.2` trên cả bản tiếng Việt lẫn tiếng Anh; `extensions.vehicle_interaction` để `unknown` là chính xác vì kịch bản không cung cấp quan sát về xe khác.

---

## 3. Phần B · Chấm 4 cặp phát triển Text-to-Scene & Các ca kiểm thử quy tắc

| Cặp truy vấn × Đoạn | Phán xét của `T4-04` | Biên hành động chuẩn `[gt_start_us, gt_end_us)` | Đối chiếu với [Phiếu số 1 của T4-01](../T4-01/phieu-CV13.md) | Căn cứ quyết định |
| --- | --- | --- | --- | --- |
| `Q1 × A` (`vi` & `en`) | **Phù hợp** | `[1 000 000, 3 000 000)` (`A#E02#1`) | Trùng khớp (`1/1`) | `P01` bước lên sọc ở `1 s` và tiếp tục đi qua vạch tại `2 s`. |
| `Q1 × B` (`vi` & `en`) | **Không phù hợp** | `null` | Trùng khớp (`1/1`) | Quan sát đủ `[0, 3 s)`, `P02` đứng yên trên vỉa hè, bác bỏ `E02`. |
| `Q4 × A` (`vi` & `en`) | **Không phù hợp** | `null` | Trùng khớp (`1/1`) | `P01` chỉ đứng ở `[0, 1 s)` rồi bước xuống đường, vi phạm *"suốt đoạn / throughout"*. |
| `Q4 × B` (`vi` & `en`) | **Phù hợp** | `[0, 3 000 000)` (`B#E01#1`) | Trùng khớp (`1/1`) | `P02` đứng cạnh vạch phủ kín `[0, 3 s)`, `gaps = []`, chưa bước xuống đường. |

**Kiểm tra thêm 4 ca biên (Phụ lục Phần C):**
- `Q1 × D` và `Q4 × D`: Cùng chấm **`Chưa rõ` (`unknown`)** vì `gaps = [1s, 3s)` làm mất bằng chứng ở đúng khoảng quyết định.
- `Q5` (`vi` & `en`): Chuyển trạng thái **`Cần làm rõ` (`clarification_needed`)**, loại khỏi mẫu số `Precision@K` / `Recall@K`.
- `Q12 × A` và `Q12 × B`: Cùng **`Không phù hợp`** (`R = 0` trên tập `{A, B}` đã chấm đủ vì `A` kết thúc khi `P01` vẫn còn trên vạch, thiếu `E03`) → dùng để kiểm thử tỷ lệ **Trả rỗng đúng**.

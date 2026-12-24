# Phiếu số 1 · CV13 · T4-01 · giữ riêng bản 0.1

**Bản chấm thử có hỗ trợ AI, 24/12/2026.** Kỳ vọng đã công khai trên phiếu ngày 1. Không dùng bản này để tính đồng thuận độc lập. Chưa có xác nhận lưu trước 13:30, phiếu thứ hai hoặc cuộc đối chiếu BG14. Phiếu dành cho người rà, nằm ngoài dữ liệu tìm kiếm.

## 1. Căn cứ trước khi xét câu chữ

Lấy [kịch bản liên tục](../Ngay-01/Phieu-bai-toan.md#bang-chung) và [hai bản ghi 0.1](../Nghien-cuu/mau/canh.json) ở `5f10bc0`. Cùng nguồn `t4-worksheet/demo-day1`, camera giả lập `CAM_FRONT_DEMO`, cửa sổ [0,3) giây. Mã t0/t1/t2 cục bộ trong từng cảnh.

| Cảnh | Tại 0 s | Tại 1 s | Tại 2 s và cuối đoạn | Danh sách cần thấy |
| --- | --- | --- | --- | --- |
| SIM-A | P01 ở mép cạnh Z01 | P01 đặt chân lên sọc | P01 tiến sâu hơn, vẫn trên vạch khi hết đoạn | A-1 E01 [0,1), A-2 E02 [1,3), A-1 trước A-2. Biên phải của E02 bị cắt. |
| SIM-B | P02 đứng ở mép cạnh Z01 | P02 giữ vị trí | P02 vẫn ở mép đến hết theo kịch bản | B-1 E01 [0,3). Cả hai biên bị cắt. |

## 2. Đối chiếu từng nhận xét của caption 0.1

| Cảnh | Nhận xét tách ra | Phán xét và bằng chứng |
| --- | --- | --- |
| A | Người đi bộ đứng ở mép vỉa hè | Đúng, P01 tại t0 và trạng thái trước t1 theo A-1. |
| A | Cùng người bước lên vạch | Đúng, t0 → t1. |
| A | Tiếp tục qua đường | Đúng theo nghĩa đang đi, t1 → t2. Đọc thành đã tới lề đối diện sẽ sai. |
| A | Đứng rồi mới đi | Đúng, A-1 kết thúc tại mốc A-2 bắt đầu. |
| A | Cuối đoạn vẫn trên vạch | Đúng, chi tiết t2 và phần kết kịch bản. |
| B | Đứng cạnh vạch trên vỉa hè | Đúng, P02 tại t0. |
| B | Duy trì suốt đoạn | Đúng, t0–t2 và giả thiết liên tục của B. |
| B | Chưa bước xuống đường trong cửa sổ | Đúng, cùng căn cứ B-1. Chưa biết sau 3 s. |

Cả hai mô tả bao phủ các sự kiện bắt buộc. Không thấy mệnh đề sai, đảo hay không kiểm được trong hai caption. Hành vi Ego của cả hai **chưa rõ**, không có mốc xe. Đề xuất ở A dẫn t1/t2, chờ duyệt. B không có đề xuất. Không chấm đề xuất như một sự kiện.

## 3. Bốn cặp cần so với phiếu riêng của T4-04

| Cặp | Phán xét | Lý do theo đúng chủ thể |
| --- | --- | --- |
| Q1 × A | Phù hợp | P01 trên sọc ở 1 s và tiến tiếp ở 2 s. |
| Q1 × B | Không phù hợp | P02 đứng tại mép suốt [0,3). |
| Q4 × A | Không phù hợp | P01 rời mép lúc 1 s. Khoảng đứng đầu đoạn không phủ hết cửa sổ. |
| Q4 × B | Phù hợp | P02 đứng [0,3), không có khoảng mất dấu theo nguồn. |

**Điểm dễ bất đồng cần hỏi tại BG14.** “Đi qua đường” có thể bị đọc thành đã hoàn tất. Đề nghị giữ E02, chỉ thêm E03 nếu thấy cùng người đặt chân lên lề đối diện. Đây là tình huống để đối chiếu, chưa có bất đồng thực tế được ghi nhận. Khi hai người đã lưu bản riêng, ghi số trùng trên 4, số cùng chưa rõ, cặp lệch, căn cứ và người quyết định ở [phiếu nhóm](../T4-04.md#phieu). Giữ nguyên bản này khi sửa mô tả.

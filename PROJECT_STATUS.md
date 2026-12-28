# PROJECT_STATUS · Nhóm 4 · Scene Intelligence & Retrieval

**Rà ngày 28/12/2026** trên `main`, mốc Git `3fb61b0`. Thiết kế `v1.0-rc5 + Phase 1`, D1 `0.4`. [Thay đổi](CHANGELOG.md) · [ADR](docs/adr/README.md) · [Lệnh chạy](poc/README.md) · [Câu hỏi mở](Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#cau-hoi)

**Điểm tiếp tục** — Đang rà kết quả Phase 1. Ưu tiên đối chiếu báo cáo với hồ sơ mới của T4-01 và T4-02, sau đó xử lý lỗi E19 khi được giao sửa code. Git bỏ qua `/data/` và `/output/` ở gốc repo.

## Mục tiêu và tiến độ

Nhóm 4 làm độc lập trong sáu tuần. Từ dữ liệu lái xe, tạo mô tả kiểu CoVLA có bằng chứng và tìm lại cảnh bằng ngôn ngữ tự nhiên, kể cả ca hiếm, khó hoặc nhiều tương tác. Tiếng Việt mặc định, có hỗ trợ tiếng Anh theo từng chức năng.

- **Tuần 1–2** đã có [sáu đầu ra nghiên cứu](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md) cùng [nguồn tham khảo](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/Tai-lieu-tham-khao.md). Theo [bảng CV](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#cv), 33/40 việc có sản phẩm hoàn thành (82,5%). CV04 chờ xác nhận họp, CV13/CV16 chưa xác minh chấm độc lập, CV37–40 chờ trình bày. [40 BG](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#bg) chưa có xác nhận hoàn thành trong hồ sơ. Đây là mốc rà hồ sơ, chưa kiểm tra lại Google Sheets.
- **Tuần 3–4** hướng đến hai PoC trên dữ liệu được phép. Hai PoC đã chạy trên CPU với dữ liệu giả lập. **Tuần 5–6** dự kiến tích hợp, đo và trình diễn. Chưa có điểm chất lượng mô hình trên video thật hoặc xác nhận nghiệm thu.

## Kiến trúc và trạng thái module

[Kiến trúc 6 + 1](Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch12) dùng D1 chung để lần ngược từ cả hai đầu ra D2 về đúng bằng chứng. D3 chấm riêng sau khi chạy. CLI bắt đầu ở [poc/__main__.py](poc/__main__.py).

| Tầng | Đã có | Giới hạn hiện tại |
|---|---|---|
| 01 · Nguồn · T4-03 | [Kiểm 15 mẫu](Scene%20Intelligence%20%26%20Retrieval/T4-03.md#cv07), mỗi bộ 5 mẫu BDD100K MOT, CoVLA, Waymo E2E. | Quyền cá nhân. Chưa có cặp camera và vận tốc Ego căn thời gian cho Q9. |
| 02 · D1 · T4-03 | [Bộ đọc](Scene%20Intelligence%20%26%20Retrieval/T4-03/scene04.py), [adapter](poc/ingest.py), 258 bản ghi gồm 10 đoạn và 248 ảnh đơn. | Ảnh Waymo của lô này thiếu đồng hồ, giữ `snapshot`. |
| 03 · Scene-to-Text · T4-01 | [Mô tả theo mẫu](poc/describe.py), phân loại và tách khuyến nghị Ego. | Dựa vào quan sát có sẵn. [Giả thuyết H1](Scene%20Intelligence%20%26%20Retrieval/T4-01.md#cv09) về chuỗi khung so với ảnh đầu chưa được kiểm trên cảnh thật. |
| 04 · Lưu trữ · T4-03 | [Metadata, split, replay](poc/storage.py), xuất Parquet tùy chọn. | Chưa đo nhu cầu chỉ mục vector thường trực. |
| 05 · Text-to-Scene · T4-02 | [TF-IDF, kiểm chứng và gộp trùng](poc/search.py). CLI nhận Q1–Q5, D01–D13 và một số cách viết lại. | Chưa hỗ trợ câu tự do tổng quát. Q11 chỉ có phép thử ý định riêng trong T4-03. |
| 06 · D3 · T4-04 | [Chấm tự động](poc/evaluation.py), phiếu review và [bộ chấm dùng chung của Lead](Scene%20Intelligence%20%26%20Retrieval/T4-04/check_integrity_and_metrics.py). | CLI chấm `synthetic_dev_only`. Tập eval 36 lượt còn ở mức thiết kế. |
| 07 · Mở rộng | `handoff` minh họa bản kê kiểm thử. | Danh sách huấn luyện rỗng. Ngoài phạm vi sáu tuần. |

**Môi trường** · Python 3.10, JSON Schema Draft 2020-12, [jsonschema 4.26.0, NumPy 2.2.6, scikit-learn 1.7.2](poc/requirements.txt), unittest. DuckDB 1.4.3 tùy chọn. [CLIP ONNX](poc/requirements-clip.txt) dùng onnxruntime 1.21.1, tokenizers 0.21.1 và Pillow 12.1.1. Lần kiểm video trước dùng Python 3.14 và OpenCV 5.0.0.

## Kiểm thử và vấn đề mở

- **Đã chạy lại 28/12** trên Python 3.10.22, có DuckDB. [Các lệnh](AGENTS.md#kiem-tra) đạt 74/74 (50 trong `tests/`, 9 T4-02, 15 T4-03), self-test T4-04 đạt, 3 cảnh Chương 9 hợp lệ. CLI trả S-R cho D08, S-C cho D10 và yêu cầu làm rõ D12.
- **Chỉ trên giả lập** · 11 câu có đáp án và 2 đối chứng. Recall@3 = 1,000, Precision@3 ≈ 0,394. Khi ẩn tốc độ, Recall@3 giảm còn 10/11. Mệnh đề cấu trúc 13/13, sự kiện 9/9, thứ tự 2/2. Phiếu mặc định 0/16 khi chưa nạp đánh giá tay.
- **Dữ liệu thật** · Lần này chỉ đọc lại D1 cục bộ, 258 bản ghi hợp lệ. D03 có ứng viên, D05/D09/D10/Q4 thiếu bằng chứng. [Lần sàng lọc trước](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/04-truy-van.md#sang-loc) có 27/180 cặp gợi ý, chưa có đáp án độc lập. Không chạy lại giải mã video hay tải trọng số.
- **Lỗi E19 đã tái hiện, chưa sửa** · [simultaneous()](Scene%20Intelligence%20%26%20Retrieval/T4-03/evidence.py) chỉ xét giao giữa hai khoảng theo dõi, bỏ qua biên hành động. Trong [ca thử E19](Scene%20Intelligence%20%26%20Retrieval/T4-03/test_phase1.py), giữ hai người qua vạch ở `[0, 2)` và `[2, 4)` giây, chỉ kéo khoảng quan sát người đầu đến giây 3. Bản ghi hợp lệ nhưng `probe("E19", ...)` trả S-N thay vì rỗng. Lỗi nằm ở phép thử riêng, ngoài 13 câu D3.
- **Thử nghiệm chưa đạt** · [MiniLM](Scene%20Intelligence%20%26%20Retrieval/T4-02.md#cv30) xếp sai Q4 trên caption Việt 3 giây. [CLIP và TF-IDF](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/07-thuc-nghiem.md) ưu tiên sai A trên ảnh vẽ và mô tả Anh 4 giây trước kiểm chứng. SmolVLM thêm chuyển động ở B. Giữ đối chứng CPU và kiểm bằng chứng trước Top K.

## Việc dở và thứ tự tiếp theo

1. **T4-04 · Đỗ Quốc Học** rà lại nguồn tham khảo, đóng góp Git của T4-01, cách đếm ở CV29 và [kết quả chạy lại CV38, phiếu BG34 và slide BG37](Scene%20Intelligence%20%26%20Retrieval/T4-02.md#cv38). Một PDF báo cáo và bốn phiếu ôn tập cục bộ trong `output/pdf/` dựa trên `2026f58`. Báo cáo nộp mentor chỉ gồm Individual Results và Team Results của Phase 1. Chưa xác nhận đã nộp.
2. **T4-03 · Cao Quý Bình và T4-04** bổ sung hồi quy E19 khi triển khai. Chỉ nhận khi cả hai người được quan sát đang qua vạch trong một khoảng chung có độ dài dương. Giữ ca dương, loại ca chỉ chạm biên. Chạy lại các bộ test.
3. **T4-01 · Trần Khánh Chi và T4-04** rà CV13/CV16. Dùng hai phiếu riêng trên mẫu chưa biết đáp án và có quyền cho từng người trước khi báo đồng thuận. **T4-02 · Dương Minh Chiến** lưu kết quả trước khi xem đáp án. T4-03 rà ánh xạ 15 mẫu do Lead kiểm.
4. **Lead cùng mentor** xác nhận quyền dùng chung, máy/GPU, biến thể Qwen4, quy tắc duyệt Ego, quần thể hiếm và tiêu chí nghiệm thu. Chốt K, tIoU, ngưỡng và tách tập trước khi mở eval. Xem [V17–V20](Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#v17).

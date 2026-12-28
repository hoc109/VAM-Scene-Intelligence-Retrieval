# PROJECT_STATUS · Nhóm 4 · Scene Intelligence & Retrieval

**28/12/2026 · Lead duyệt chuyển sang Phase 2.** Nhánh `main`, mốc Git trước lượt sửa `6d358b3`. Thiết kế `v1.0-rc5`, D1 `0.4`. [Biên bản và phân công](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#chuyen-giai-doan) · [Changelog](CHANGELOG.md) · [ADR](docs/adr/README.md) · [CLI](poc/README.md)

## Phạm vi đã chốt

- [40/40 CV nội bộ](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#cv) và [35/40 BG](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#bg). T4-04 chốt CV04 bằng văn bản, xác nhận CV13/CV16 lưu riêng trước khi so, duyệt nội bộ CV37–40. Chưa trình mentor. BG36–40 chờ trình, xác nhận nhận hồ sơ và ghi phản hồi. Chưa cập nhật bảng bên ngoài.
- [ADR 0006](docs/adr/0006-phase2.md) ghi quyết định của Lead cho cả bốn thành viên dùng BDD100K, CoVLA và Waymo E2E để nghiên cứu và xây PoC cục bộ trên máy được phép. Giữ kín dữ liệu gốc. Không đưa dữ liệu, phiếu riêng hoặc bản xuất vào Git.
- Hai PoC độc lập với nhóm khác, dùng chung D1. Scene-to-Text tạo câu từ quan sát đã có và tách khuyến nghị Ego để người rà. Text-to-Scene quét TF-IDF, kiểm chứng và gộp trước Top K. CLI nhận Q1–Q5, D01–D13 và một số câu viết lại. Chưa hỗ trợ câu tự do tổng quát hay tự nhận biết đầy đủ từ video. Tầng 07 ngoài phạm vi sáu tuần.

## Kiểm chứng ngày 28/12

- Python 3.10.22, DuckDB 1.4.3, [các lệnh kiểm](AGENTS.md#kiem-tra) đạt 79/79 (50 chung, 11 T4-02, 18 T4-03), không bỏ qua. Tự kiểm T4-04 đạt, 3 cảnh Chương 9 hợp lệ. Đã sửa [E19 và REG-01](Scene%20Intelligence%20%26%20Retrieval/T4-03/evidence.py) trong phép thử riêng về thời gian.
- D3 `synthetic_dev_only`, vi, 11 câu và 2 đối chứng. Precision@3 ≈ 0,394 và Recall@3 = 1, ẩn tốc độ còn 10/11. Mệnh đề 13/13, sự kiện 9/9, thứ tự 2/2. Phiếu CLI mặc định 0/16 khác hai phiếu A/B đã biết đáp án.
- [Chạy lại CV38](Scene%20Intelligence%20%26%20Retrieval/T4-02.md#kiem-tra-cheo) khớp tám điểm TF-IDF/MiniLM và kết quả CLIP. MiniLM sai Q4 tiếng Việt. CLIP và TF-IDF trên ảnh và mô tả Day 1 tiếng Anh ưu tiên sai A trước kiểm chứng. SmolVLM từng thêm chuyển động ở B. Thử vi↔en riêng trên hai câu giả lập, chưa đổi baseline.
- Đọc lại D1 cục bộ do Lead kiểm và Bình rà ánh xạ. 258 khóa đoạn khác nhau, gồm 10 đoạn và 248 ảnh đơn, 3.398 mốc hoặc ảnh. D03 có ứng viên, D05/D09/D10/Q4 thiếu căn cứ. Chưa có vận tốc đồng bộ cho Q9, chưa giải mã lại video và chưa có điểm chất lượng trên cảnh thật.

## Điểm tiếp tục

**[Kế hoạch tuần 3–4](docs/superpowers/plans/2026-12-28-team4-tuan-3-4.md)** phân công CV41–CV80 theo ngày và người nhận. Các mục vẫn chờ thực hiện. Khi chốt ngày 20, đối chiếu kết quả hai PoC trên cùng cặp cảnh thật, hai phiếu riêng và bằng chứng tái chạy theo từng nguồn.

1. **Trình mentor.** Dùng [năm phần trình bày](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/05-bao-cao.md#tong-hop) và [BG37 ngày 28/12](Scene%20Intelligence%20%26%20Retrieval/T4-02/BG37-2026-12-28.pptx). Đã rà 6 slide và lời trình bày trong PowerPoint. Thư mục `output/pdf/2026-12-28/` có báo cáo 7 trang, bốn phiếu ôn tập nội bộ và bản in lời trình bày trong `BG37/`. Chưa gửi hồ sơ. Khi trình BG36–40, ghi ngày mentor xác nhận nhận từng phần, phản hồi và người xử lý trước khi đóng.
2. **Ngày 11–12.** T4-03 chọn hai cảnh dev mới có quyền, kiểm camera, đồng hồ và mở lại bằng chứng. T4-01 và T4-04 chấm riêng bằng [phiếu D1 0.4](Scene%20Intelligence%20%26%20Retrieval/T4-04/phieu-cham/phieu-dev-D1-0.4.md). T4-02 lưu hạng trước khi mở đáp án. Đủ khi có hai phiếu gốc, thời gian, bất đồng, baseline và giới hạn. H1 còn chờ cảnh thật.
3. **Trước khi mở eval.** Chốt quần thể, cỡ mẫu và ngưỡng hiếm trước khi gán nhãn. Rà tách cảnh và họ câu, chốt ngưỡng chất lượng sau baseline dev. K chính 3, thêm K=1, tIoU ≥ 0,5 trên biên rõ, DL20. Dự kiến 12+1 cảnh và 36 lượt vi/en. Báo REG-01 và thử xuyên ngôn ngữ riêng.

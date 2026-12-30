# ADR 0004 · Tách đánh giá phát triển khỏi đánh giá độc lập

**Đang áp dụng nội bộ** · 24–25/12/2026 · DL16, DL19–20, DL24, DL29. [Chương 11](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch11) · [Quy tắc chấm](../../Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/06-danh-gia.md). Ngưỡng nghiệm thu chờ mentor.

**Cập nhật 28/12/2026.** [ADR 0006](0006-phase2.md) chốt cấu hình làm việc của Lead. Tách lượt xuyên ngôn ngữ khỏi 36 lượt dự kiến. Ngưỡng chất lượng còn phụ thuộc baseline dev.

**Cập nhật 30/12/2026.** [ADR 0007](0007-phase2-indexing.md) bổ sung cách tách lần sinh mới và đọc cache, báo chi phí D3 và ẩn dự đoán khi chấm. Giữ tập và mẫu số của 0006. [Người rà nhãn đầu vào](0007-phase2-indexing.md#gan-nhan) đứng ngoài cặp chấm cùng đoạn. [Đối chứng RQ2](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#doi-chung-rq2) về thứ tự và Ego báo riêng, ngoài 4N lượt Q1/Q4.

## Bối cảnh

Hai caption A/B và đáp án đã công khai. Điểm cao trên những ví dụ này chỉ kiểm tra cách áp dụng quy tắc. Nếu đưa bản dịch, camera khác hoặc cửa sổ từ cùng cảnh sang tập đánh giá độc lập, kết quả có thể bị ảnh hưởng bởi những gì nhóm đã dùng để phát triển.

## Quyết định và lý do

1. Tách `dev`, `regression`, `eval`. [split_manifest](../../poc/storage.py) kiểm giao nhau theo `(dataset_id, scene_id)` khi nhận các tập cùng lúc. Giữ ID gốc. Rà riêng trường hợp đổi ID, câu cùng họ và bản dịch. Không đưa giả lập vào eval. [Bộ nghiên cứu](../../Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/04-truy-van.md) Q1–Q12, bộ dev D01–D13, REG-01 và [bộ eval dự kiến](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch10) có mục đích riêng. Mã E của lượt eval khác mã E của nhãn sự kiện.
2. [CLI](../../poc/development.py) thu đầu ra trước khi [D3](../../poc/evaluation.py) đọc `dev_reference.json`. D3 kiểm khớp nhận xét có cấu trúc trên phạm vi cố định. Đối chứng D09, D12 nằm ngoài trung bình xếp hạng. Phiếu review CLI 16 mục khác với chấm độc lập trên dữ liệu thật.
3. T4-01 và T4-04 thử quy trình trên A/B ở Phase 1. Từ Phase 2, [ADR 0006](0006-phase2.md) phân hai người trong T4-01, T4-02 và T4-03 chấm độc lập từng cảnh. T4-04 kiểm phiếu, phân xử và quản lý `qrels`/`D3`. Khóa phiên bản và quan sát trước khi xem đầu ra. Lưu hạng kín trước khi chấm mức phù hợp, khóa đủ phiếu trước khi mở hạng hoặc giải mã. Giữ bản gốc, bất đồng, lý do và kết luận phân xử. [qrels](../../Scene%20Intelligence%20%26%20Retrieval/T4-04/phieu-cham/qrels.schema.json) tách khỏi dữ liệu tìm kiếm. Tên split của qrels có quy ước riêng, cần ánh xạ rõ khi tích hợp. CV13/CV16 trên kịch bản đã biết không chứng minh đồng thuận mù.
4. [Bộ chấm T4-04](../../Scene%20Intelligence%20%26%20Retrieval/T4-04/check_integrity_and_metrics.py) hoãn điểm khi có `unknown`, thiếu phán xét hoặc kết quả chưa được xét. Q9 thiếu tốc độ khác Q12 đã loại được toàn bộ A/B. Chỉ xác nhận trả rỗng đúng khi đã xét đủ và không có đáp án phù hợp.

## Hệ quả và kiểm tra

- Precision@K chia số lần đúng khác nhau cho K kể cả khi thiếu vị trí. Recall@K chia cho số đáp án đúng khác nhau khi xác định được và lớn hơn 0. Không cộng trùng một sự kiện. Mẫu số 0 ghi `null` hoặc N/A.
- Claim Accuracy trên phần có thể xác minh cần báo kèm số chưa rõ. Event Completeness tính theo sự kiện bắt buộc. Temporal Consistency theo DL20 giữ cả quan hệ bỏ sót trong mẫu số. Cặp đảo chiều, tạo chu trình hoặc thiếu sự kiện không được điểm đúng thứ tự.
- Khi đổi bộ câu, cách chia hoặc mẫu số, cập nhật phiên bản và đối chiếu lại [test tích hợp](../../tests/test_phase1_integration.py). Giữ riêng các kết quả từ nguồn đã gán nhãn và kết quả mô hình tự suy luận.

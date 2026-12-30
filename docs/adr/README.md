# Quyết định kiến trúc · Nhóm 4

Các Architecture Decision Record (ADR) 0001–0005 được hệ thống hóa ngày 28/12/2026 từ [Decision Log DL01–DL29](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#quyet-dinh), code và kiểm thử tại `376b527`. [ADR 0006](0006-phase2.md) ghi quyết định chuyển giai đoạn. [ADR 0007](0007-phase2-indexing.md) cập nhật phương án triển khai từ 30/12. “Đang áp dụng” phản ánh lựa chọn nội bộ. Phê duyệt của mentor, quyền dùng và thí nghiệm chưa chạy nằm trong [câu hỏi mở](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#cau-hoi).

| ADR | Cần đọc khi | Căn cứ chính |
|---|---|---|
| [0001 · Phạm vi và kiến trúc](0001-scope.md) | Thay tầng, mô hình, hạ tầng hoặc giao diện | DL13, DL17, DL22–25 |
| [0002 · D1 và trục thời gian](0002-d1.md) | Thêm adapter, camera, nhãn, telemetry hoặc đổi schema | DL02, DL04, DL14, DL18, DL23, DL29 |
| [0003 · Bằng chứng và xếp hạng](0003-evidence.md) | Đổi mô tả, phân loại, truy vấn, encoder, gộp trùng | DL03, DL05, DL10–13, DL24 |
| [0004 · Tách tập và đánh giá](0004-evaluation.md) | Đổi split, phiếu chấm, qrels, metric, báo cáo | DL16, DL19–20, DL24, DL29 |
| [0005 · Dữ liệu cục bộ](0005-local-data.md) | Nạp dữ liệu thật, trao đổi, xuất hoặc tái sử dụng | DL17, DL23, DL29, V03, V19 |
| [0006 · Phạm vi PoC và đánh giá Phase 2](0006-phase2.md) | Quyền dùng của bốn thành viên, ngôn ngữ, K, tIoU, cảnh ưu tiên và chấm đôi | Lead chốt 28/12, thay một phần 0005, bổ sung 0004 |
| [0007 · Lập chỉ mục và tìm kiếm Phase 2](0007-phase2-indexing.md) | Google Drive, Qwen4, trần 0 đồng, cache C1/C2, parser, review và D3 | DL31–32 của Lead ngày 30/12. Thay một phần 0005–0006, bổ sung 0001, 0003 và 0004 |

## Duy trì

- Khi thay đổi một quyết định, dùng số kế tiếp, tên tệp ngắn và liên kết hai chiều với ADR bị thay thế. Giữ nguyên bối cảnh lịch sử. Sửa lỗi diễn đạt hoặc thêm căn cứ cho cùng quyết định ngay trong ADR hiện có.
- Ghi ngày, trạng thái (đề xuất, đang áp dụng, đã thay thế), bối cảnh, lựa chọn và phương án khác, lý do, hệ quả, kiểm tra cần giữ và điều kiện xem xét lại. Trỏ đến mã, test, DL hoặc bằng chứng liên quan.
- Cập nhật mục lục này, [trạng thái](../../PROJECT_STATUS.md), [changelog](../../CHANGELOG.md) và phần thiết kế chịu ảnh hưởng. Để hướng dẫn thao tác trong [tài liệu CLI](../../poc/README.md). Đề xuất thử nghiệm DL25–28 không tự động thay thế đường chạy đã kiểm.

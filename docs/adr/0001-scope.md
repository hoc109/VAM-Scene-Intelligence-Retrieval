# ADR 0001 · Hai PoC độc lập với các nhóm khác, dùng chung D1

**Đang áp dụng** · Phạm vi chốt ngày 24/12/2026. [DL17](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#dl17) thay DL06. DL22–24 mô tả cách triển khai.

**Cập nhật 30/12/2026.** [ADR 0007](0007-phase2-indexing.md) cụ thể hóa kiến trúc đích. Qwen sinh mô tả lúc lập chỉ mục. Tìm kiếm, phát lại và đường CPU độc lập với dịch vụ mô hình.

## Bối cảnh

Trong sáu tuần, Nhóm 4 phải giải thích được một cảnh và tìm ngược từ câu hỏi về đúng đoạn. Mentor xác định từng nhóm tự triển khai. Hạ tầng GPU chung chưa được xác nhận. Nếu mỗi PoC tự định nghĩa camera và thời gian thì hai kết quả có thể chỉ về hai lần xảy ra khác nhau.

## Quyết định và lý do

Giữ một CLI Python cục bộ, JSON làm giao diện trao đổi. Dùng [sáu tầng chính và một tầng mở rộng](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch12).

| Tầng | Trách nhiệm | Điểm vào hiện có |
|---|---|---|
| 01–02 | Đọc nguồn, chuẩn hóa, kiểm khóa, taxonomy và D1 | [ingest](../../poc/ingest.py), [scene04](../../Scene%20Intelligence%20%26%20Retrieval/T4-03/scene04.py) |
| 03 | PoC 1 tạo mô tả Scene-to-Text từ quan sát, gắn mốc và tách đề xuất | [describe](../../poc/describe.py), [events](../../poc/events.py), [scenarios](../../poc/scenarios.py) |
| 04 | Lưu metadata, chia tập và mở lại bằng chứng | [storage](../../poc/storage.py) |
| 05 | PoC 2 tìm cảnh Text-to-Scene và kiểm chứng từng ứng viên | [search](../../poc/search.py), [gate](../../poc/gate.py) |
| 06 | Chấm riêng hai kết quả D2 và xuất báo cáo D3 | [development](../../poc/development.py), [evaluation](../../poc/evaluation.py) |
| 07 | Minh họa bàn giao cho mục đích sau dự án | [handoff](../../poc/__main__.py) chỉ đưa khóa kiểm thử, danh sách huấn luyện rỗng |

Đường mặc định dùng CPU để tái hiện trên máy cá nhân từ fixture công khai. Không buộc các nhóm khác cung cấp bản đồ, UI hoặc dịch vụ dữ liệu. Chưa chọn phương án yêu cầu GPU, mô hình video hoặc vector database cho mọi lần chạy vì chưa có phép đo cho thấy lợi ích trên cùng tập và cùng ngân sách.

## Hệ quả và kiểm tra

- Thêm nguồn sau adapter D1. Có thể thử một encoder, mô hình hoặc backend khác khi vẫn trả đúng khóa, mốc, nguồn và lý do. Giữ so sánh CPU trên cùng đầu vào trước khi thay mặc định.
- Sơ đồ mô tả kiến trúc đích. Phần chạy hiện nay dùng sự kiện đã có. Các khối detector, tracker và VLM trong [sơ đồ](../team4-architecture.svg) không mặc nhiên là năng lực đã đo.
- Giữ [kiểm thử kiến trúc](../../tests/test_architecture.py) và [pipeline](../../tests/test_pipeline.py). Xem lại quyết định khi thay ranh giới D1/D2/D3, phạm vi sáu tuần hoặc yêu cầu dịch vụ bắt buộc.

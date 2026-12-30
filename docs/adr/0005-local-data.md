# ADR 0005 · Tách dữ liệu nghiên cứu cá nhân khỏi repo

**Đang áp dụng** · 25/12/2026 · DL17, DL23, DL29. [Phạm vi từng nguồn](../../Scene%20Intelligence%20%26%20Retrieval/T4-03.md#cv03) · [V03](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#v03) · [V19](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#v19)

**Cập nhật 28/12/2026.** [ADR 0006](0006-phase2.md) thay phạm vi cá nhân bằng phạm vi bốn thành viên làm PoC trên máy được phép. Tiếp tục giữ quy tắc bảo mật, kiểm nguồn và lưu cục bộ dưới đây.

**Cập nhật 30/12/2026.** [ADR 0007](0007-phase2-indexing.md) thay giới hạn nơi xử lý ở phần dưới cho tập con dùng trong Phase 2. Xét riêng Drive và từng dịch vụ theo nguồn. Vẫn giữ kín phiếu, hạn chế bản gốc, không huấn luyện hoặc phân phối lại.

## Bối cảnh ngày 25/12/2026

Người dùng đã xác nhận quyền dùng cá nhân để nghiên cứu học thuật phi thương mại và giữ kín dữ liệu gốc. Việc đăng ký hoặc đọc được một gói trên máy cá nhân chưa xác nhận quyền của cả nhóm, doanh nghiệp, dịch vụ ngoài hoặc quyền dùng để huấn luyện.

## Lựa chọn và lý do

- Giữ dữ liệu BDD100K, CoVLA, Waymo E2E và sản phẩm chi tiết tại `data/` cục bộ. [Quy tắc Git](../../.gitignore) bỏ qua `/data/` và `/output/` ở gốc repo, bao gồm báo cáo và phiếu ôn tập nội bộ. Dùng fixture giả lập và kết quả tổng hợp phù hợp cho repo để có thể chạy lại trên bản sao không có dữ liệu thật.
- [Bộ nạp](../../poc/ingest.py) tách danh sách D1 cá nhân qua `--approved-local-scenes` (chỉ dev, không kèm kênh Ego) khỏi `--bundle` (một nguồn và phiên bản, danh sách camera, split, kênh, khai báo quyền). `approved_for_local_use` là khai báo. Xác minh quyền thực tế trước khi dùng. Không tự bật cờ để vượt điều kiện truy cập.
- Không đưa dữ liệu thô, đường dẫn cá nhân, bản kê chi tiết, ID mẫu hạn chế, phiếu chấm riêng hoặc liên kết có quyền chỉnh sửa vào commit. Tránh sao chép dữ liệu thật sang thư mục không được bỏ qua. Dùng ví dụ giả lập nếu không có quyền phù hợp.

## Hệ quả và kiểm tra

1. Kiểm tra `git check-ignore -v -- data/phase1/review.csv output/pdf/report.pdf` và `git ls-files -- data/ output/`. Lệnh đầu cần khớp cả hai đường dẫn, lệnh sau cần trả về danh sách rỗng. Trước khi commit, rà cả `git diff --cached --name-only` và tệp chưa theo dõi. `.gitignore` không bảo vệ tệp đã được Git theo dõi.
2. [audit_samples.py](../../Scene%20Intelligence%20%26%20Retrieval/T4-03/audit_samples.py) tái tạo nhiều tệp dẫn xuất. Để kiểm tra chỉ đọc, dùng `validate` trên danh sách đã có. Bảo toàn `review.csv` và bản đánh giá gốc. Xem [cách nạp trên máy có quyền](../../poc/README.md).
3. Không đồng bộ tự động PDF nội bộ, bảng theo dõi hoặc dữ liệu hạn chế. Trước khi đổi phạm vi, xác nhận quyền theo từng nguồn, người nhận và mục đích. Mọi danh sách dùng huấn luyện tiếp tục để trống khi chưa có căn cứ.

# AGENTS.md · Nhóm 4 · Scene Intelligence & Retrieval

Áp dụng cho toàn repo. Dùng tiếng Việt khi trao đổi và viết tài liệu cho nhóm, giữ thuật ngữ chuyên ngành tiếng Anh và tên định danh trong code. Người dùng là T4-04, Team Lead. Ưu tiên khả năng kiểm chứng và mở rộng.

## A. Khi bắt đầu phiên chat mới

1. Đọc [PROJECT_STATUS.md](PROJECT_STATUS.md) để biết mục tiêu, việc dở, lỗi mở và ưu tiên. Đọc mục mới nhất trong [CHANGELOG.md](CHANGELOG.md), kể cả phần chưa phát hành.
2. Đọc [mục lục ADR](docs/adr/README.md), các ADR và tài liệu liên quan đến nhiệm vụ. Xem [README](README.md) cho phạm vi, [hướng dẫn CLI](poc/README.md) cho cách chạy và [hồ sơ Phase 1](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md) cho CV/BG.
3. Từ gốc repo, kiểm tra nhánh, thay đổi cục bộ và lịch sử bằng các lệnh sau.

```powershell
git status --short --branch --untracked-files=all
git log -5 --oneline --decorate
git diff --stat
git diff --cached --stat
```

4. Đối chiếu mốc trong status với HEAD. Nếu có commit mới, xem `git log --oneline <mốc>..HEAD` (thay `<mốc>` bằng mã commit thực tế) và diff tương ứng. Đọc source, schema, fixture và test của phần sắp làm. Kiểm tra cả thay đổi chưa commit. Xác định công việc đang làm dở, phần của người khác và điều kiện nghiệm thu **trước khi code**.
5. Không tự ý thay đổi kiến trúc đã thống nhất. Nếu yêu cầu mới đụng tới quyết định đang áp dụng, nêu tác động, phương án và điểm cần chốt. Khi người dùng đã chốt hướng mới, cập nhật ADR và liên kết quyết định cũ.

## Quy ước triển khai

- Python 3.10 cho CLI và kiểm thử chính. Theo phong cách tệp hiện có, thụt 4 dấu cách, hàm và biến `snake_case`, lớp `PascalCase`, hằng `UPPER_CASE`. Tách logic thuần khỏi I/O, dùng `pathlib.Path`, import tương đối trong `poc/`. Giữ thư viện tùy chọn ngoài đường chạy mặc định.
- Chạy từ thư mục gốc, đặt đường dẫn có dấu cách hoặc `&` trong dấu nháy. Dùng `python -B -X utf8`, JSON UTF-8, giữ dấu tiếng Việt, cấm NaN và Infinity. CLI xuất JSON ra stdout, lỗi ra stderr. Không ghi đè phiếu, báo cáo hay bản xuất đã có.
- Giữ kết quả tái hiện được. Ghi nguồn, phiên bản, ngôn ngữ, fixture, cấu hình và K khi so sánh. Dùng `unittest`, đặt tên `test_*.py`. Khi sửa lỗi, thêm ca tái hiện và đối chứng. Dùng dữ liệu giả lập, thư mục tạm và kiểm cả trường hợp thiếu bằng chứng.
- Đường dẫn `Scene Intelligence & Retrieval/` chứa cả tài liệu **và mã được import**. Kiểm tra `poc/ingest.py`, `poc/evaluation.py` và các liên kết trước khi đổi tên hoặc di chuyển.

## Kiến trúc và yêu cầu bắt buộc

- Nhóm 4 độc lập. Hai PoC dùng chung D1, xuất mô tả và kết quả truy xuất ở D2, đánh giá ở D3. Giữ đường chạy CPU cục bộ. Tầng 07 là hướng mở rộng. Thêm nguồn qua adapter, thay mô hình hoặc chỉ mục phải giữ khả năng truy về chứng cứ. Xem [ADR 0001](docs/adr/0001-scope.md).
- [D1 0.4](docs/adr/0002-d1.md) dùng khóa đủ nguồn, phiên bản, cảnh, camera, đoạn. Thời gian tính bằng µs nguyên, khoảng nửa mở. Ảnh đơn không có đồng hồ dùng `snapshot` và `null`. Dùng chung `T4-03/scene04.py`. Khi sửa hợp đồng phải đồng bộ schema, bộ đọc, mẫu, năm khối JSON Chương 9 và test. Giữ dữ liệu 0.1/0.2 để tái hiện.
- [Bằng chứng](docs/adr/0003-evidence.md) phải đúng chủ thể, đối tượng và thời điểm. Tách quan sát, đề xuất Ego, dự đoán và đáp án. Kiểm điều kiện bắt buộc, gộp trùng trước Top K. Tôn trọng `unknown`, khoảng mất dấu và biên chưa rõ.
- [Đánh giá](docs/adr/0004-evaluation.md) tách dev, regression, eval theo cảnh gốc và họ truy vấn. Tách điểm giả lập, sàng lọc dữ liệu thật và chấm độc lập. Không dùng đáp án, khuyến nghị hoặc tóm tắt chỉ để hiển thị làm đầu vào xếp hạng.
- [ADR 0005](docs/adr/0005-local-data.md) ghi phạm vi nghiên cứu học thuật cá nhân phi thương mại ban đầu. Theo [ADR 0006](docs/adr/0006-phase2.md), Lead đã xác nhận bốn thành viên Nhóm 4 được dùng BDD100K, CoVLA và Waymo E2E để nghiên cứu và xây PoC cục bộ trên máy được phép. [ADR 0007](docs/adr/0007-phase2-indexing.md) bổ sung phương án Phase 2 cho tập con trên Drive nhóm và API sinh C1 khi lập chỉ mục. Kiểm riêng phạm vi từng nguồn và đích, trần 0 đồng và điều kiện tại [BG44](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#ngay-11). Nếu chưa rõ, giữ phần đó trên máy đã được phép. Không tự mở rộng sang dịch vụ ngoài, huấn luyện, thương mại hay phân phối lại. Giữ `/data/` và `/output/` ngoài Git. Không chia sẻ dữ liệu gốc, phiếu riêng hoặc mã định danh mẫu hạn chế. Không lưu API key, mật khẩu, token, cookie hay liên kết cấp quyền trong repo, tài liệu hoặc log.
- Khi [gán nhãn bán tự động](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#gan-nhan), giữ riêng nhãn nguồn, pre-label, bản sửa và phiếu độc lập. Người rà đầu vào không chấm cùng đoạn. Chỉ D3 đọc qrels sau khi khóa. Tách [đối chứng RQ2](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#doi-chung-rq2) khỏi Q1/Q4 và điểm eval. Quyết định thiết kế không tự cho phép agent gửi dữ liệu hoặc gọi dịch vụ.

<a id="kiem-tra"></a>

## Kiểm tra trước khi bàn giao

Các lệnh dưới đây dùng PowerShell với Python 3.10 đã cài [phụ thuộc chính](poc/requirements.txt) và DuckDB 1.4.3 để chạy cả ca Parquet. Có thể dùng môi trường cô lập theo [hồ sơ chạy lại](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#rc5). Đọc kết quả từng lệnh, kể cả ca bị bỏ qua.

```powershell
$team = 'Scene Intelligence & Retrieval'
python -B -X utf8 -m unittest discover -s tests
python -B -X utf8 -m unittest discover -s "$team/T4-02"
python -B -X utf8 "$team/T4-03/test_phase1.py"
python -B -X utf8 "$team/T4-04/check_integrity_and_metrics.py" self-test
python -B -X utf8 -m poc evaluate --top-k 3
```

Chọn các kiểm tra phù hợp với phạm vi. Với sửa đổi dùng chung, chạy đủ các nhóm trên. Với tài liệu, xác minh đường dẫn, anchor, số liệu, phiên bản và lệnh được nêu. Nếu không chạy được test, ghi rõ lệnh, lý do, phạm vi chưa kiểm và cách chạy lại. Không ghi “đạt” cho phần chưa chạy.

## B. Sau mỗi nhiệm vụ triển khai

1. Cập nhật [PROJECT_STATUS.md](PROJECT_STATUS.md) theo trạng thái thực tế. Ghi việc đã làm, kết quả kiểm thử, vấn đề chưa giải quyết, công việc dở và **bước tiếp theo** kèm điều kiện hoàn tất.
2. Cập nhật [CHANGELOG.md](CHANGELOG.md) khi có thay đổi và cập nhật tài liệu liên quan. Nếu thay đổi kiến trúc, cập nhật ADR, giải thích lý do, hệ quả và quyết định bị thay thế. Giữ lịch sử.
3. Kiểm lại `git status`, `git diff --check`, diff đã stage và tệp mới. Không làm mất thay đổi của người khác. Chỉ stage đúng tệp cần thiết khi được yêu cầu commit. Không tự commit, push, merge, gửi báo cáo hoặc cập nhật bảng theo dõi bên ngoài.
4. Báo người dùng phạm vi thực hiện, kiểm tra đã chạy, giới hạn, phần còn thiếu và bước tiếp theo. Khi dừng giữa chừng, ghi rõ tệp liên quan, việc còn dở và cách kiểm tra tiếp. Không đánh dấu xong.

## C. Definition of Done

- [ ] Code complete
- [ ] Tests pass
- [ ] Documentation updated
- [ ] PROJECT_STATUS.md updated
- [ ] CHANGELOG.md updated
- [ ] Relevant ADR updated if architecture changed

Không được báo hoàn thành khi còn tiêu chí áp dụng chưa đạt. Nêu lý do nếu một tiêu chí không áp dụng hoặc không chạy được test. Tác vụ chỉ có tài liệu không được kéo theo chỉnh sửa mã nguồn.

## D. Quản lý ngữ cảnh

- Luôn đối chiếu tài liệu với source code thực tế. Code và test cho biết hành vi hiện có. ADR cho biết quyết định đã chọn. Khi hai bên lệch nhau, ghi nhận sai khác cùng cách kiểm tra.
- Không tự suy diễn thông tin thiếu, quyền sử dụng, người thực hiện, kết quả, xác nhận bàn giao hoặc phê duyệt của mentor. Tách kế hoạch, thử nghiệm, kết quả đã tái hiện và phần chờ xác minh.
- Không xóa quy tắc quan trọng đã tồn tại. Không chép toàn bộ lịch sử chat, tài liệu hay bí mật vào hồ sơ bàn giao.
- Giữ `PROJECT_STATUS.md` ngắn gọn và mới nhất. Thay nội dung cũ khi tiến độ thay đổi. Chuyển lịch sử sang changelog, lý do kiến trúc sang ADR, chi tiết thử nghiệm sang hồ sơ nghiên cứu. Liên kết đến nguồn gốc để tránh trùng lặp và lỗi thời.

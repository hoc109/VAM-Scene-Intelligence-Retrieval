# Scene Intelligence & Retrieval

Nhóm 4 phát triển hai PoC dùng chung một kiến trúc để mô tả cảnh giao thông và tìm lại đoạn video bằng câu hỏi tự nhiên. Mục tiêu là hỗ trợ cả **tiếng Việt (`vi`) và tiếng Anh (`en`)** cho mô tả cảnh và câu truy vấn trên **BDD100K, CoVLA và Waymo E2E**.

[**Kế hoạch Phase 2 · Tuần 3–4**](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md) · [Ngày 11](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#ngay-11) · [Phân công chấm](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#phan-cap) · [Ba phép kiểm](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#tich-hop) · [Thử từ ảnh](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#tuan-4) · [Điều kiện chuyển tuần 5](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#chuyen-tuan-5)

[**Hồ sơ Phase 1 và 40 CV / 40 BG**](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md) · [Nghiên cứu 15 mẫu](Scene%20Intelligence%20%26%20Retrieval/T4-03.md) · [Schema 0.4](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/scene.schema.json)

**Ngày 28/12/2026, Lead đã duyệt chuyển Phase 2.** Hoàn tất 40/40 CV nội bộ và 35/40 BG. BG36–40 chờ trình mentor. [Biên bản và việc đầu tuần 3](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#chuyen-giai-doan) · [Quyết định ngày 28/12](docs/adr/0006-phase2.md) · [Thử nghiệm vi↔en riêng](Scene%20Intelligence%20%26%20Retrieval/T4-02.md#kiem-tra-cheo)

**Kiến trúc Phase 2 chốt ngày 30/12.** [ADR 0007](docs/adr/0007-phase2-indexing.md) tách khâu lập chỉ mục khỏi truy vấn. Qwen4-35B-A3B API sinh C1 khi cần và chỉ trong hạn mức miễn phí. Nhóm kiểm chứng thành C2, lưu riêng hai bản trong SQLite và lưu vector bằng NumPy. Parser vi/en, tìm và phát lại chạy cục bộ. [Bốn cải tiến và các mốc kiểm](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#kien-truc) là kế hoạch phát triển. Các lệnh CPU bên dưới vẫn dùng bản PoC hiện có.

**Việc đầu tuần 3.** [Tuyển 20–25 đoạn ứng viên](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#chon-lo), kiểm hạn mức Singapore và thử công cụ từ ngày 11–13. [Gán nhãn bán tự động](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#gan-nhan) tận dụng nhãn nguồn. Người ngoài cặp chấm rà gợi ý trên phần thiếu. [Hai phép thử RQ2](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#doi-chung-rq2) kiểm riêng thứ tự và tín hiệu Ego.

Đã kiểm 15 mẫu trên máy có quyền và đối chiếu 3.398 khóa ảnh hoặc mốc phát lại. Dữ liệu gốc cùng các tệp phân tích chi tiết chỉ nằm trong `data/` do Git bỏ qua. Trên máy có mẫu, mở `data/phase1/index.html`. Trên bản sao công khai, dùng ba cảnh giả lập và lệnh ở cuối hồ sơ Phase 1.

- **PoC 1 · Scene-to-Text** tạo mô tả kiểu CoVLA có đối tượng, tương tác, diễn biến và bằng chứng theo thời gian. Nhóm ghi riêng hành vi quan sát được của xe Ego và hành động đề xuất.
- **PoC 2 · Text-to-Scene** xếp hạng các đoạn phù hợp với truy vấn, kèm khoảng thời gian, khung đại diện và lý do chọn. Nhóm quan tâm cả tình huống hiếm, khó và có nhiều tương tác.

[**Nghiên cứu 10 ngày**](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/README.md) · [Giờ giao nhận](Scene%20Intelligence%20%26%20Retrieval/task.md#lich) · [Hướng dẫn ngày 1](Scene%20Intelligence%20%26%20Retrieval/Ngay-01/Huong-dan.md) · [Hồ sơ bàn giao](Scene%20Intelligence%20%26%20Retrieval/task.md#ban-giao)

## Kiến trúc và cách chạy

[**Sơ đồ 6 tầng chính + 1 tầng mở rộng**](Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch12) · [**Chạy CPU, thử CLIP, chấm tay và báo cáo D3**](poc/README.md) · [**T4-03 · Dữ liệu và lưu trữ**](Scene%20Intelligence%20%26%20Retrieval/T4-03.md#cv39)

Tầng 01–02 chuẩn hóa nguồn, taxonomy và schema D1. Tầng 03–05 kiểm thứ tự, phân nhóm cảnh, tạo hai PoC và lưu bằng chứng. Tầng 06 đánh giá cả hai đầu ra. Tầng 07 dành cho việc tuyển dữ liệu huấn luyện và xây benchmark sau dự án.

Từ gốc repo, dùng Python 3.10 và các gói trong [requirements.txt](poc/requirements.txt). Lệnh đầu tạo mô tả từ các sự kiện có sẵn. Lệnh thứ hai tìm cảnh hiếm rồi kiểm chứng trước khi lấy K. Dữ liệu minh họa là kịch bản giả lập. Chưa có phép đo chất lượng mô hình trên ba nguồn thật.

```powershell
python -m pip install -r poc/requirements.txt
python -B -X utf8 -m poc describe --scene S-C
python -B -X utf8 -m poc search --query "Chỉ lấy cảnh hiếm có người lộ ra rồi qua vạch." --top-k 3
python -B -X utf8 -m poc replay --scene S-R
python -B -X utf8 -m poc evaluate --top-k 3
python -B -X utf8 -m unittest discover -s tests
```

Kết quả mong đợi là mô tả S-C có phần đề xuất riêng, một kết quả S-R với hai sự kiện r1 và r2, khung xem lại f02 ở giây 2. Dùng `--fixture worksheet --lang en` để đọc A/B tiếng Anh. DuckDB, FAISS, Qdrant và GPU đều tùy chọn.

`evaluate` báo 11 lượt có đáp án và hai ca đối chứng. `review` xuất phiếu cho 3 mô tả và 13 lượt tìm kiếm. Điểm kiểm thử trên mẫu giả lập được tách khỏi kết quả chấm độc lập. Nhánh CLIP tùy chọn chạy trên tám ảnh `--fixture day01`.

![Nhóm 4 · Kiến trúc Phase 2 từ D1 qua hai PoC tới đánh giá D3](docs/team4-architecture.svg)

## Trọng tâm hai tuần đầu

Tuần 1, nhóm [đối chiếu từng bộ dữ liệu với các truy vấn](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/README.md#ba-nguon), thống nhất cách mô tả cảnh và chấm thử độc lập. Tuần 2, nhóm so sánh phương pháp, kiểm tra tiêu chí và chuẩn bị phương án triển khai. Sáu tài liệu dưới đây đi kèm hồ sơ kiểm chứng và các quyết định còn mở.

| Câu hỏi nghiên cứu | Tài liệu để làm việc |
| --- | --- |
| Cảnh thuộc những nhóm nào và có sự kiện gì? | [Taxonomy](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/01-taxonomy.md) · [Bộ nhãn sự kiện](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/03-nhan-su-kien.md) |
| Lưu dữ liệu thế nào để tìm lại đúng đoạn? | [Schema và mẫu JSON](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/02-schema.md) · [Loại truy vấn](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/04-truy-van.md) |
| Dùng phương pháp nào và kiểm tra chất lượng ra sao? | [Báo cáo nghiên cứu](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/05-bao-cao.md) · [Tiêu chí đánh giá](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/06-danh-gia.md) |

## Chạy thử với hai cảnh giả lập

> **Q01** · Tìm người đi bộ đang qua đường trên vạch.

Hai đoạn có cùng khung đầu tiên. Đến giây thứ hai, người trong A đã bước lên vạch, còn người trong B vẫn đứng trên vỉa hè.

| A · Đang qua đường | B · Đứng cạnh vạch |
| --- | --- |
| ![Người đi bộ đã bước lên vạch ở A](Scene%20Intelligence%20%26%20Retrieval/samples/day01/frames/001_02.png) | ![Người đi bộ vẫn ở mép vỉa hè trong B](Scene%20Intelligence%20%26%20Retrieval/samples/day01/frames/002_02.png) |

Demo ngày 1 kiểm tra đường dẫn và thời gian của tám khung hình, sau đó dùng **TF-IDF trên hai mô tả viết tay** để xếp hạng kết quả cho năm truy vấn. Ảnh giúp người đọc kiểm chứng diễn biến. Khả năng tự nhận biết hành động từ video sẽ được đánh giá ở giai đoạn sau.

Từ thư mục gốc, chạy lệnh sau nếu đã cài `uv`.

```powershell
uv run --isolated --python 3.12 --with scikit-learn==1.7.2 python "Scene Intelligence & Retrieval/T4-02/Day01/run_demo.py"
```

Nếu dùng Python và pip, xem [cách chạy cùng tám khung mẫu](Scene%20Intelligence%20%26%20Retrieval/samples/day01/README.md).

**Cách đọc kết quả.** Ở lượt đầu, Q01 xếp B (0,5446) trên A (0,5199). Khi đổi “Qua các khung” thành “Trong các khung” trong mô tả B, A (0,5387) vượt B (0,4395). Chỉ một từ trùng với câu hỏi đã làm đổi thứ hạng dù hành động trong ảnh giữ nguyên. Xem [năm truy vấn](Scene%20Intelligence%20%26%20Retrieval/T4-02/Day01/queries.json) và [bảng điểm hai lượt](Scene%20Intelligence%20%26%20Retrieval/T4-02/Day01/research_notes.md).

Để thử thêm tình huống như xe chuyển làn hoặc dừng trước đèn đỏ, [truyền mô tả và câu hỏi riêng](Scene%20Intelligence%20%26%20Retrieval/T4-02/Day01/README.md#thu-them) bằng `--captions` và `--queries`. Lệnh mặc định vẫn tái hiện thí nghiệm A/B.

## Hướng mở rộng PoC

Nhóm thống nhất cách nhận diện đoạn video và cách kiểm chứng kết quả. Mỗi lần thử, nhóm có thể thay nguồn dữ liệu, mô hình hoặc công cụ tìm kiếm dựa trên chất lượng, tốc độ và tài nguyên thực tế.

| Khi cần thay đổi | Cách giữ lại phần đã làm |
| --- | --- |
| Thêm nguồn video | Chuyển dữ liệu của nguồn mới về bản ghi chung có mã nguồn, phiên bản, mã cảnh, mã đoạn và khoảng thời gian. Giữ thông tin riêng của từng nguồn ở các trường bổ sung. |
| Thêm loại tình huống | Bổ sung định nghĩa nhãn, ví dụ đúng, phản ví dụ và câu hỏi vào bộ thử có phiên bản. Giữ các mẫu cũ để kiểm tra lại. |
| Đổi mô hình mô tả, cách xếp hạng hoặc chỉ mục | Giữ cách truy về đoạn gốc và mốc bằng chứng. So sánh từng thay đổi trên cùng bộ thử, ghi phiên bản và cấu hình. Khi đổi mô hình embedding, mã hóa lại dữ liệu và truy vấn bằng bộ mã hóa tương thích. |

TF-IDF là mốc so sánh ban đầu. Đã so sánh với MiniLM trên hai mô tả giả lập. Trên [lô 15 mẫu](poc/README.md), nhóm đã kiểm dữ liệu, thử lọc theo nhãn có sẵn và tra lại từng mốc. Chưa có điểm đánh giá mô hình trên dữ liệu thật.

## Phân công

| Thành viên | Phụ trách | Tài liệu bắt đầu |
| --- | --- | --- |
| T4-01 | Hiểu cảnh, theo dõi đối tượng và mô tả sự kiện | [Phác thảo A/B](Scene%20Intelligence%20%26%20Retrieval/T4-01/Day01/README.md) |
| T4-02 | Truy vấn, biểu diễn đa phương thức và xếp hạng | [Phân tích truy vấn](Scene%20Intelligence%20%26%20Retrieval/T4-02/Day01/README.md) |
| T4-03 | Dữ liệu, chỉ mục, bộ lọc và cách mở lại đoạn | [Hồ sơ 15 mẫu](Scene%20Intelligence%20%26%20Retrieval/T4-03.md) |
| T4-04 · Lead | Phân loại, đáp án tham chiếu, đánh giá và điều phối | [Lịch trưởng nhóm](Scene%20Intelligence%20%26%20Retrieval/T4-04.md#lich-lam-viec) |

Nhóm cập nhật tiến độ trên Google Sheets nội bộ theo mã công việc **CV** và mốc bàn giao **BG**. Các bản Excel ngoại tuyến lưu cục bộ trong `output/xlsx/`, ngoài Git.

## Lộ trình sáu tuần

| Giai đoạn | Đầu ra dự kiến |
| --- | --- |
| Tuần 1–2 | Khảo sát BDD100K, CoVLA và Waymo E2E. Xây bộ nhãn, định dạng mô tả, bộ truy vấn và tiêu chí đánh giá. |
| [Tuần 3–4](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md) | Triển khai hai chức năng lần lượt trên BDD100K, CoVLA và Waymo E2E theo quyền truy cập từng nguồn. Đối chiếu mô tả và kết quả tìm kiếm với bằng chứng trong video. |
| Tuần 5–6 | Trình diễn tìm cảnh hiếm và mô tả kiểu CoVLA. Báo cáo Precision@K, Recall@K, độ chính xác, độ đầy đủ sự kiện và tính nhất quán theo thời gian. |

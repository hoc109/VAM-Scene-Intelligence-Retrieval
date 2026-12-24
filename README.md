# Scene Intelligence & Retrieval

Nhóm 4 phát triển một PoC giúp kỹ sư mô tả cảnh giao thông và tìm lại đúng đoạn video bằng câu hỏi tự nhiên.

- **Scene-to-Text** tạo mô tả kiểu CoVLA có đối tượng, tương tác, diễn biến và bằng chứng theo thời gian. Nhóm ghi riêng hành vi quan sát được của xe Ego và hành động đề xuất.
- **Text-to-Scene** xếp hạng các đoạn phù hợp với truy vấn, kèm khoảng thời gian, khung đại diện và lý do chọn. Nhóm quan tâm cả tình huống hiếm, khó và có nhiều tương tác.

[**Kế hoạch 10 ngày**](Scene%20Intelligence%20%26%20Retrieval/task.md#lich) · [Hướng dẫn ngày 1](Scene%20Intelligence%20%26%20Retrieval/Ngay-01/Huong-dan.md) · [Hồ sơ bàn giao](Scene%20Intelligence%20%26%20Retrieval/task.md#ban-giao) · [Mẫu Excel ngoại tuyến](Nhom%204%20-%20Tien%20do%2010%20ngay%20dau.xlsx)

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

TF-IDF là mốc so sánh ban đầu. Nhóm sẽ [chọn phương pháp](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-6) sau khi khảo sát và [kiểm tra thiết kế](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-7) trước khi triển khai.

## Phân công

| Thành viên | Phụ trách | Tài liệu bắt đầu |
| --- | --- | --- |
| T4-01 | Hiểu cảnh, theo dõi đối tượng và mô tả sự kiện | [Phác thảo A/B](Scene%20Intelligence%20%26%20Retrieval/T4-01/Day01/README.md) |
| T4-02 | Truy vấn, biểu diễn đa phương thức và xếp hạng | [Phân tích truy vấn](Scene%20Intelligence%20%26%20Retrieval/T4-02/Day01/README.md) |
| T4-03 | Dữ liệu, chỉ mục, bộ lọc và cách mở lại đoạn | [Bản kê mẫu](Scene%20Intelligence%20%26%20Retrieval/samples/day01/segments.json) |
| T4-04 · Lead | Phân loại, đáp án tham chiếu, đánh giá và điều phối | [Lịch trưởng nhóm](Scene%20Intelligence%20%26%20Retrieval/T4-04.md#lich-lam-viec) |

Nhóm cập nhật tiến độ trên Google Sheets nội bộ theo mã công việc **CV** và mốc bàn giao **BG**. Mẫu Excel trong repo dùng độc lập khi làm việc ngoại tuyến.

## Lộ trình sáu tuần

| Giai đoạn | Đầu ra dự kiến |
| --- | --- |
| Tuần 1–2 | Khảo sát BDD100K, CoVLA và Waymo E2E. Xây bộ nhãn, định dạng mô tả, bộ truy vấn và tiêu chí đánh giá. |
| Tuần 3–4 | Triển khai cả hai chức năng trên nguồn được phép dùng. Đối chiếu mô tả và kết quả tìm kiếm với bằng chứng trong video. |
| Tuần 5–6 | Trình diễn tìm cảnh hiếm và mô tả kiểu CoVLA. Báo cáo Precision@K, Recall@K, độ chính xác, độ đầy đủ sự kiện và tính nhất quán theo thời gian. |

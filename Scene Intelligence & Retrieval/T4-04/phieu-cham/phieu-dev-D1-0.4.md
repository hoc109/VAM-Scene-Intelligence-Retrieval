# Phiếu chấm thử độc lập trên hai cảnh dev · D1 0.4

Mỗi người chấm dùng một bản riêng trong `data/` trên máy có quyền. Chỉ dùng cùng hai cảnh mà **cả hai** được phép xem và chưa biết đáp án. Không chuyển dữ liệu gốc giữa các máy. Không ghi khóa mẫu, đường dẫn hoặc phiếu đã điền vào Git. Nếu chưa đủ quyền, có thể tập thao tác trên giả lập và phải ghi rõ giới hạn đó.

## 1. Khóa đầu vào

| Trường | Giá trị |
|---|---|
| Mã lượt, người chấm, giờ bắt đầu và múi giờ | |
| Nguồn, phiên bản, phạm vi quyền của người chấm | |
| Phiên bản D1, taxonomy, bộ truy vấn, ngôn ngữ | |
| Phiên bản danh sách cảnh, họ truy vấn và cấu hình được giao | |
| Thời điểm khóa phần quan sát, thời điểm lưu phiếu gốc | |

Giữ cùng cảnh gốc, các góc máy và các cửa sổ ở cùng phía khi chia tập. Ghi đủ năm thành phần khóa cho mỗi đoạn. Thêm dòng nếu có nhiều đoạn. Không mở caption, xếp hạng, gợi ý sàng lọc, đáp án hoặc phiếu của người khác khi lập bảng quan sát.

| dataset_id | dataset_version | scene_id | sensor_id | segment_id | Khoảng phát [đầu, cuối) µs hoặc snapshot |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

## 2. Lập và lưu riêng bảng quan sát trước khi đọc đầu ra

| Khóa đoạn | Người/vật, đích, mã lần xảy ra | Hành động và mốc µs, biên chưa rõ | Khoảng nhìn thấy và mất dấu | Khung, nguồn tín hiệu và độ lệch nếu biết | Quan hệ bắt buộc |
|---|---|---|---|---|---|
| | | | | | |

Giữ biên thiếu là `null`. Ảnh đơn thiếu đồng hồ không chứng minh chuyển động. Ghi rõ điều gì bác bỏ kết luận và điều gì chỉ thiếu căn cứ. Lưu bản quan sát trước khi mở mô tả.

## 3. Chấm từng đầu ra

Tách nhận xét được nói rõ, gộp trùng, đối chiếu theo đúng chủ thể và mốc. Chấm đủ sự kiện và quan hệ theo danh sách bắt buộc kể cả khi mô tả bỏ sót. Ghi khuyến nghị Ego và tình trạng duyệt riêng.

| Khóa đoạn | Bản mô tả, ngôn ngữ | Nhận xét hoặc sự kiện bắt buộc | Đúng, sai, thiếu, chưa rõ | Chứng cứ và lý do |
|---|---|---|---|---|
| | | | | |

Đọc câu hỏi sau khi khóa quan sát. Xét cả ứng viên phù hợp lẫn đối chứng trước khi xem thứ hạng. Ghi riêng câu cần làm rõ. Chỉ kết luận không có đáp án khi đã xét hết và loại được mọi ứng viên.

| Mã câu, họ, ngôn ngữ | Khóa đoạn | Mã lần xảy ra, biên hành động µs | Phù hợp, không phù hợp, chưa rõ | Điều kiện quyết định, chứng cứ | Đã xét hết phạm vi? |
|---|---|---|---|---|---|
| | | | | | |

## 4. Sau khi cả hai người đã lưu phiếu

1. T4-01 và T4-04 giữ nguyên hai bản gốc. Ghi số phút lập quan sát và chấm từng phần. Đối chiếu cùng phiên bản, ngày giờ, số cặp đã xét, số chưa rõ, bất đồng, lý do, người phân xử và kết luận trong một bản mới.
2. T4-04 đối chiếu [quy tắc chấm](../../Nghien-cuu/06-danh-gia.md) rồi kiểm [schema qrels 0.1](qrels.schema.json). Lượt này dùng `dev`. Không nhập các cảnh này vào `eval_holdout`. Giữ bảng nối khóa D1 riêng nếu mã đoạn trùng giữa các camera hoặc nguồn.
3. Nếu một kết luận chưa biểu diễn được trong qrels, giữ phiếu gốc và ghi nguyên nhân hoãn. Không gán biên giả cho ảnh đơn hay biến thiếu bằng chứng thành đáp án rỗng. T4-02 lưu kết quả tìm kiếm trước khi mở đáp án. Tách điểm của lượt thử khỏi điểm nghiệm thu.

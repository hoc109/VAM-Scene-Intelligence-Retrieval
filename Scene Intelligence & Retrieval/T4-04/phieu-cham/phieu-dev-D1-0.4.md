# Phiếu chấm độc lập trên dev · D1 0.4

Mỗi người lưu một phiếu cho từng cảnh được giao trong `data/` trên máy có quyền. Cả hai người trong cặp phải được phép xem cảnh đó và chưa biết đáp án. Giữ kín dữ liệu gốc. Không đưa khóa mẫu, đường dẫn hoặc phiếu đã điền vào Git. Nếu thiếu quyền, ghi rõ giới hạn và chỉ tập trên giả lập.

Theo [lịch chấm Phase 2](../../Phase-2.md#phan-cap), ngày 12 Chi và Bình chấm dev-1, Bình và Chiến chấm dev-2. Lưu đủ bốn bản trước 14:00. Từ 14:00 đến 16:00, Học đối chiếu bốn phiếu, phân xử và khóa qrels trước khi mở hạng và tính điểm. Học giao [BG48](../../Phase-2.md#ngay-12) cho Bình lúc 16:00. Nếu thiếu phiếu, giữ kín hạng và ghi lý do hoãn. Với [kho ngày 16–17](../../Phase-2.md#kho-truy-xuat), dùng phần quan sát và truy xuất cho mọi cặp ý định–đoạn, kể cả ngoài Top K. Khi chấm mù RQ3, Chi và Chiến mỗi người lưu một phiếu cho cả hai bản ẩn mã trên cùng clip, theo thứ tự riêng. Bình giữ khóa. Tách checklist giả lập 16 mục khỏi các phiếu này.

**Kiểm tính độc lập.** Học đối chiếu [người rà đầu vào ngoài cặp](../../Phase-2.md#gan-nhan) trên từng đoạn. Nếu đã rà pre-label, sửa sự kiện hoặc thấy gợi ý của đoạn được giao chấm, dừng lượt độc lập và báo Học. Chỉ ghi mã biên bản kiểm tra. Không đưa nội dung nhãn hay phiên bản tiết lộ nhánh vào phiếu mù.

## 1. Khóa đầu vào

| Trường | Giá trị |
|---|---|
| Mã lượt, người chấm, giờ bắt đầu và múi giờ | |
| Mã kiểm tách người rà, có lộ nhãn trước khi chấm hay không | |
| Nguồn, phiên bản, phạm vi quyền của người chấm | |
| Phiên bản D1, taxonomy, bộ truy vấn, ngôn ngữ | |
| Phiên bản danh sách cảnh, họ truy vấn và cấu hình được giao | |
| Thời điểm khóa phần quan sát, thời điểm lưu phiếu gốc | |
| Đợt, mã cảnh trung tính, mã và thứ tự bản ẩn danh nếu chấm RQ3 | |
| Giờ lưu hạng kín, mã băm nếu chấm truy xuất, giờ khóa phiếu | |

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

Khi cùng chấm truy xuất và mô tả, khóa phần phù hợp trên nguồn sạch sau khi hạng đã được lưu kín, rồi mới xem mô tả để chấm. Các ca [đối chứng RQ2](../../Phase-2.md#doi-chung-rq2) có mã lượt riêng, không cộng vào 4N.

### 3.1. Phán xét truy xuất trên nguồn sạch

Đọc câu hỏi sau khi khóa quan sát. Xét cả ứng viên phù hợp lẫn đối chứng trước khi xem thứ hạng. Ghi riêng câu cần làm rõ. Chỉ kết luận không có đáp án khi đã xét hết và loại được mọi ứng viên.

| Mã câu, họ, ngôn ngữ | Khóa đoạn | Mã lần xảy ra, biên hành động µs | Phù hợp, không phù hợp, chưa rõ | Điều kiện quyết định, chứng cứ | Đã xét hết phạm vi? |
|---|---|---|---|---|---|
| | | | | | |

**Giờ khóa phần truy xuất và mã xác nhận** ____________________

### 3.2. Đối chiếu mô tả sau khi khóa phần truy xuất

Với clip mù RQ3 ngoài kho truy xuất, bỏ qua 3.1 và dùng hai mã ẩn sau khi khóa quan sát. Hai phiếu mù chỉ dành cho RQ3. Không điền tên nhánh vào phiếu. Phép thử H1 so ảnh đầu với chuỗi khung được ghi ở bảng [BG50](../../Phase-2.md#ngay-13) hoặc lượt bổ sung riêng.

Tách nhận xét được nói rõ, gộp trùng, đối chiếu theo đúng chủ thể và mốc. Chấm đủ sự kiện và quan hệ theo danh sách bắt buộc kể cả khi mô tả bỏ sót. Ghi khuyến nghị Ego và tình trạng duyệt riêng.

| Khóa đoạn | Bản mô tả, ngôn ngữ | Nhận xét hoặc sự kiện bắt buộc | Đúng, sai, thiếu, chưa rõ | Chứng cứ và lý do |
|---|---|---|---|---|
| | | | | |

## 4. Sau khi hai người chấm đã lưu phiếu

1. Mỗi người giữ nguyên bản gốc, ghi phút lập quan sát và chấm từng phần. Khi xét truy xuất, chương trình lưu hạng kín trước khi chấm. Người chấm chỉ nhận mã băm và giờ lưu. Học kiểm đủ hai bản mỗi cảnh, cùng phiên bản, số cặp đã xét và số chưa rõ trước khi cho mở hạng. Học ghi bất đồng, lý do và kết luận phân xử vào bản mới, không tự gán nhãn.
2. T4-04 đối chiếu [quy tắc chấm](../../Nghien-cuu/06-danh-gia.md) rồi kiểm [schema qrels 0.1](qrels.schema.json). Lượt này dùng `dev`. Không nhập các cảnh này vào `eval_holdout`. Lưu riêng bảng ghép từng hạng với đủ năm trường khóa D1, vai và lần xảy ra, kể cả khi mã đoạn duy nhất. Bình rà bảng ghép. Kiểm [bốn ca giả lập](../../Phase-2.md#ghep-d3) trước khi báo điểm D3.
3. Nếu một kết luận chưa biểu diễn được trong qrels, giữ phiếu gốc và ghi nguyên nhân hoãn. Không gán biên giả cho ảnh đơn hay biến thiếu bằng chứng thành đáp án rỗng. Báo riêng số cặp thiếu phán xét. Tách điểm của lượt thử khỏi điểm nghiệm thu.
4. Với RQ3, chấm từng bản theo mã trung tính. Lưu cả bản trống hoặc phần chưa rõ. Chi và Chiến khóa cả hai phiếu trước 13:30 ngày 18. Chỉ khi đủ hai bản Bình mới giao khóa cho Học lúc 14:30. Nếu lộ nhánh, ghi nhận lượt hỏng và xử lý theo [quy trình ngày 18](../../Phase-2.md#ngay-18).

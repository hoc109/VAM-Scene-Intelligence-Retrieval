# CV02 · Tìm đúng hành động của người đi bộ

**Nhóm 4 · T4-02 · Ngày 1**

Khi người dùng hỏi “Tìm người đi bộ đang qua đường trên vạch”, họ cần mở đúng đoạn người đó đang di chuyển. Một ảnh có người và vạch chỉ giúp tìm ứng viên.

| Tài liệu | Dùng để làm gì |
| --- | --- |
| [Mẫu A/B giả lập và cách chạy](../../samples/day01/README.md) | Xem 8 khung, tra thời gian và chạy lại hai lượt TF-IDF trên mô tả của nhóm. |
| [Ghi chú nghiên cứu](research_notes.md) | Giải thích cách tính điểm và thử đổi một từ trong mô tả để thấy thứ hạng thay đổi. |
| [Phân tích truy vấn](query_analysis.md) | Tách ý câu gốc, so sánh năm cách hỏi và xác định bằng chứng cần xem. |
| [Năm câu dạng JSON](queries.json) | Dùng trường `query` làm đầu vào tìm kiếm và giữ `query_id` để đối chiếu kết quả. |
| [Phác thảo A/B của T4-01](../../T4-01/Day01/README.md) | Chọn hai đoạn có bối cảnh gần giống nhau để kiểm tra khả năng phân biệt hành động. |

## Kết quả ngày 1

Q01, Q02 và Q03 cùng yêu cầu một người đang đi qua phần đường có vạch. Q04 chuyển sang người đứng chờ bên vạch. Q05 chỉ yêu cầu người ở gần vạch, nên chưa thể loại một đoạn chỉ vì người đó đang đứng yên.

Trong lượt đầu, [chương trình thử](run_demo.py) dùng hai mô tả trong [bộ mẫu](../../samples/day01/segments.json). Q01 và Q02 xếp đoạn đứng chờ lên đầu, còn Q03 xếp đoạn đang qua đường lên đầu. Cả ba câu cùng ý nhưng cho thứ hạng khác nhau. Khi thay “Qua các khung” bằng “Trong các khung” ở B, cả ba câu đều xếp A lên đầu. Điểm chỉ dựa trên văn bản. Chưa thử khả năng nhận diện hành động từ ảnh.

## Bàn giao trong nhóm

- **T4-02** bàn giao năm câu cho T4-04 ở BG02. Đến [ngày 3](../../task.md#ngay-3), T4-02 mở rộng bộ truy vấn lên 12 câu thuộc bốn nhóm, có cả trường hợp dự kiến không có kết quả.
- **T4-04** chốt Q1 và Q4 theo [phiếu bài toán](../../Ngay-01/Phieu-bai-toan.md#truy-van). Khi đối chiếu với Q01 và Q04 trong demo, ghi rõ khác biệt về khoảng quan sát. Giữ cảnh và câu đánh giá độc lập tách khỏi phần đã dùng để điều chỉnh cách tìm.

Nhóm chưa kiểm chứng A/B trên ảnh thật. Các trường phân tích trong JSON mô tả yêu cầu của người tìm kiếm. Tệp không chứa đáp án cho bất kỳ đoạn nào.

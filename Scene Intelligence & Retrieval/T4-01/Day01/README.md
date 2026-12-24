# CV01 · Hai đoạn cần tìm cho Nhóm 4

**T4-01 → T4-04 · BG01 · 10:00 ngày 1**

Dùng [hai chuỗi minh họa của Nhóm 4](../../samples/day01/README.md). Cả hai bắt đầu bằng cùng một ảnh. Từ khung thứ hai, người ở A đi vào vùng vạch, còn người ở B vẫn ở mép vỉa hè. Những quan sát này chỉ áp dụng cho ảnh giả lập.

Góc nhìn giả lập cố định chưa cho biết hành vi xe Ego. Ghi hành vi là “chưa rõ” và tách riêng mọi khuyến nghị. Khi có nguồn thật, đối chiếu mã đoạn, kênh và thời điểm với bản kê của T4-03.

## Tiêu chí chọn mẫu cho T4-03

> Nhờ bạn tìm hai đoạn có người đi bộ và vạch qua đường, ưu tiên góc nhìn và điều kiện quan sát tương tự nhau. Ở A, cùng một người bước vào vùng vạch rồi tiến sang phía bên kia. Ở B, người đó đứng bên đầu vạch suốt khoảng quan sát. Mỗi đoạn cần chuỗi ảnh có thời gian, thấy rõ vị trí người so với mép đường và vạch. Nhờ bạn gửi đường dẫn mẫu mà nhóm được phép đọc, ghi rõ kênh thiếu, khoảng bị che và phần giả lập nếu có.

## Dấu hiệu cần kiểm tra khi nhận mẫu

| Mẫu | Có thể thấy trên một ảnh | Cần kiểm tra trên chuỗi ảnh cùng camera |
| --- | --- | --- |
| **A · Đang qua đường** | Có người, thấy vùng vạch và vị trí chân người so với mép đường trong khung đó. | Theo cùng một người từ mép đường vào vùng vạch. Ở các khung sau, người đó tiến xa dần khỏi mép xuất phát theo hướng sang bên kia. Có thể xác định đang qua đường trước khi thấy người đó tới đích. |
| **B · Đứng chờ** | Có người ở sát đầu vạch, phía vỉa hè. Một ảnh chưa cho biết người này vừa đến, sắp bước hay đang đứng yên. | Suốt khoảng nhìn rõ, người đó ở bên mép đường, chưa đi vào vùng vạch. “Đứng chờ” mô tả tư thế và vị trí quan sát được. Chưa có căn cứ để nói họ đang chờ đèn hay chờ xe. |

**Ba tình huống dễ nhầm**

- Xe gắn camera tiến lên khiến người dịch chuyển trên ảnh. Đối chiếu người với mép đường và vạch ở từng khung trước khi kết luận.
- Xe khác che người đúng lúc bước xuống. Ghi **chưa đủ bằng chứng** cho khoảng bị che, kể cả khi người đứng yên ở khung cuối nhìn thấy.
- Một người đứng chờ rồi bước xuống. Tách khoảng chờ và khoảng qua đường nếu theo dõi được cùng người. Giữ mốc chuyển tiếp chưa rõ nếu mất quan sát.

## Thông tin để tra lại nguồn

- Với từng đoạn, cần đường dẫn, `dataset_version`, `scene_id`, `sensor_id` và các cặp `frame_id`, `timestamp_us`. Ghi khoảng `[start_us, end_us)` khi xác định được biên.
- Với cả A và B, [demo](../../T4-02/Day01/run_demo.py) kiểm tra ít nhất ba mốc thời gian tăng dần. Cần kiểm tra thêm khoảng giữa các khung để tránh bỏ sót hành động ngắn.
- Nếu chỉ có dữ liệu minh họa, đặt `is_synthetic = true`. Khi nhận dữ liệu, ghi điều quan sát được kèm mã khung riêng với phác thảo này. T4-01 và T4-04 sẽ chấm độc lập sau khi có mẫu. Không dùng phác thảo làm đáp án hoặc mô tả lập chỉ mục.

[Phân công ngày 1](../../task.md#ngay-1) · [Năm truy vấn của T4-02](../../T4-02/Day01/query_analysis.md)

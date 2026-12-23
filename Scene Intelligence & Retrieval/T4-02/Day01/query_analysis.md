# CV02 · Phân tích năm câu truy vấn

## 1. Người dùng cần tìm đoạn nào?

> Tìm người đi bộ đang qua đường trên vạch.

Giả sử một người đứng ở mép đường rồi mới bước xuống. Nếu mở video lúc người đó còn đứng yên, người xem sẽ thấy đúng người và đúng vạch nhưng chưa thấy hành động cần tìm. Đoạn cần trả phải cho thấy người đó đang tiến qua đường trong vùng vạch.

| Thành phần | Căn cứ trong câu | Điều kiện cần giữ |
| --- | --- | --- |
| Ý định | “Tìm” | Trả về đoạn video để người dùng kiểm tra, kèm khung đại diện và thời gian. |
| Đối tượng | “người đi bộ” | Theo dõi cùng một người qua các khung dùng làm bằng chứng. |
| Hành động | “qua đường” | Có sự dịch chuyển từ phía xuất phát về phía bên kia đường. Đi dọc vỉa hè chưa thỏa điều kiện này. |
| Vị trí | “trên vạch” | Người đang di chuyển trong vùng qua đường dành cho người đi bộ. Có vạch ở xa trong ảnh chưa đủ. |
| Thời gian | “đang” | Hành động diễn ra trong đoạn được trả về. Không bắt buộc thấy người đó tới đích. |
| Ngữ cảnh | Suy ra từ “qua đường trên vạch” | Giao thông đường bộ. Câu không đặt điều kiện về đèn, giao lộ, thời tiết, thời điểm trong ngày hay hành vi của xe. |

## 2. Năm cách hỏi

| Mã | Câu truy vấn | Quan hệ với Q01 |
| --- | --- | --- |
| Q01 | Tìm người đi bộ đang qua đường trên vạch. | Câu gốc |
| Q02 | Tìm người đang băng qua đường tại vạch dành cho người đi bộ. | Cùng ý, thay “qua đường” bằng “băng qua đường”. |
| Q03 | Đoạn nào có người đang đi sang phía bên kia đường theo lối kẻ sọc dành cho người đi bộ? | Cùng ý, diễn đạt bằng hướng di chuyển và hình dạng vạch. |
| Q04 | Tìm người đi bộ đang đứng chờ bên vạch qua đường. | Đối lập về hành động, vị trí cũng đổi từ trên vạch sang bên vạch. |
| Q05 | Tìm người đi bộ ở gần vạch qua đường. | Mơ hồ về hành động và phạm vi “gần”. |

## 3. Cách kiểm tra ý nghĩa

**Q01, Q02 và Q03.** Thử thay câu hỏi khi giữ nguyên một đoạn. Nếu có bằng chứng cùng một người đang tiến sang phía bên kia trong vùng vạch, cả ba cách diễn đạt cùng mô tả sự kiện đó. Khi chạy tìm kiếm, ghi lại trường hợp thay cách nói làm thay đổi đoạn đứng đầu.

**Q01 và Q04.** Trong Q01, “qua đường” là hành động của người. Trong Q04, cụm này bổ nghĩa cho “vạch”. Động từ chính của Q04 là “đứng chờ”. Nếu cùng một video chứa cả hai hành động, cần xác định hai khoảng thời gian riêng. Do vị trí cũng thay đổi, chỉ phân biệt được hai câu này chưa đủ để khẳng định mô hình hiểu chuyển động.

**Q05.** Đặt `action` và `temporal_state` bằng `null` vì người dùng bỏ ngỏ hai điều kiện này. Không tự thu hẹp thành “đứng chờ” hay “đang qua đường”. Nếu cần chấm theo khoảng cách, nhóm phải thống nhất thế nào là “gần” trước khi chấm.

| Tình huống | Xử lý |
| --- | --- |
| Người dùng không nói rõ hành động, như Q05 | Giữ phạm vi truy vấn rộng. |
| Người dùng hỏi rõ hành động, nhưng ảnh bị che khi người bước xuống | Ghi “chưa đủ bằng chứng” cho cặp câu và đoạn. |
| Một người đứng bên vạch, người khác đang băng qua đường | Gắn vị trí và hành động với từng người. Tránh ghép vị trí của người thứ nhất với chuyển động của người thứ hai. |

## 4. Dùng bộ câu hỏi trong lần thử tiếp theo

Trong [queries.json](queries.json), `object`, `action`, `location`, `context` và `temporal_state` lưu cách phân tích thủ công. Khi so sánh các cách tìm từ câu tự nhiên, chỉ mã hóa nội dung `query`. Không ghép thêm các trường phân tích hay đáp án của T4-04 vào câu.

Các mã trong tệp này cố định theo bộ năm câu ngày 1. Nếu dùng ký hiệu Q1 và Q2 cho hai câu phát triển như [mẫu phiếu của T4-04](../../T4-04.md#ngay-3), cần ghi rõ ánh xạ. Ví dụ, khi chọn cặp qua đường và đứng chờ thì Q1 ứng với **Q01**, Q2 ứng với **Q04**. Q02 vẫn là câu đồng nghĩa với Q01.

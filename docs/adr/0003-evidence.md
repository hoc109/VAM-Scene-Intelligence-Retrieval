# ADR 0003 · Xác minh hành động trước khi trả Top K

**Đang áp dụng** · 24–25/12/2026 · DL03, DL05, DL10–13, DL24. [Quy tắc truy vấn](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#gate) · [Đối chứng thực nghiệm](../../Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/07-thuc-nghiem.md)

**Cập nhật 30/12/2026.** [ADR 0007](0007-phase2-indexing.md) bổ sung parser vi/en, lọc C1 thành C2 và hai chỉ mục riêng. C1 chỉ dùng đối chứng ngoại tuyến. Các quy tắc trước Top K vẫn áp dụng. [Nhãn bán tự động](0007-phase2-indexing.md#gan-nhan) cần nguồn và mốc riêng. Hộp hoặc track chưa đủ chứng minh hành động.

## Bối cảnh và phương án

Từ khóa giống nhau có thể mô tả thứ tự ngược nhau. Một khung có người đứng cạnh vạch cũng không chứng minh họ đứng đó suốt đoạn. Cắt Top K theo điểm rồi mới lọc có thể bỏ mất kết quả đúng ở hạng tiếp theo. Ở Q4 trên bộ ảnh Day 1, cả CLIP và TF-IDF ưu tiên A trước khi kiểm bằng chứng thời gian. B mới đáp ứng yêu cầu.

## Quyết định và lý do

- [PoC 1](../../poc/describe.py) sinh câu từ các nhận xét đã kiểm, lưu chủ thể, mốc và nguồn. Tách `recommended_ego_action` khỏi quan sát. Khi thiếu nhận xét, `source_rule_summary` chỉ dùng hiển thị. Lời khuyên, dự đoán, phiếu chấm và đáp án không được đưa vào chỉ mục.
- [PoC 2](../../poc/search.py) dùng câu đã đăng ký, giữ phủ định, thứ tự và phạm vi. Quét hết kho nhỏ. TF-IDF chấm phần mô tả từ quan sát. D11 lọc metadata. [CLIP](../../poc/visual.py) tùy chọn trên Day 1 gộp hạng với TF-IDF bằng RRF, c = 60. MiniLM thuộc [phép thử riêng](../../Scene%20Intelligence%20%26%20Retrieval/T4-02.md#cv26).
- [Kiểm điều kiện](../../poc/gate.py) theo ba trạng thái `supported`, `contradicted`, `unknown`. Với một cách ghép, chỉ cần một điều kiện bắt buộc bị bác bỏ là loại. Nếu chưa bị bác bỏ nhưng thiếu nguồn, giữ chưa rõ. Chỉ trả cách ghép có đủ căn cứ. Gộp trùng trong luồng theo chủ thể và chuỗi ID sự kiện trước khi lấy K. Giữ riêng góc máy chưa chứng minh cùng lần xảy ra.
- Phân biệt `unsupported_query` (ngoài phạm vi), `clarification_needed` (mơ hồ), `insufficient_evidence` (thiếu căn cứ) và `no_match` (đã loại hết trong phạm vi). Trong CLI, chỉ mã D09 thu hẹp phạm vi đối chứng. Câu tự nhiên cùng nội dung D10 xét phạm vi đầy đủ.

## Hệ quả và kiểm tra

Kết quả phụ thuộc độ phủ nhãn. Quy tắc tốc độ trong [events.motion](../../poc/events.py) chỉ được kiểm cho S-C giả lập và kênh tương ứng. Trước khi dùng cho nguồn khác phải chứng minh cách căn thời gian và chất lượng tín hiệu. Phân loại hiếm cần quần thể tham chiếu. Không lấy tần suất trong mẫu chọn trước làm tỷ lệ ngoài thực tế.

Giữ các ca đảo thứ tự D05/D06, khoảng mất dấu Q4, D10 khi ẩn tốc độ và D13 đèn sai hướng. Chỉ thay phương pháp mặc định sau đối chiếu cùng tập, cùng K, lỗi từ chối và chi phí. Khi đổi encoder, mã hóa lại cả kho và câu hỏi trong không gian tương thích.

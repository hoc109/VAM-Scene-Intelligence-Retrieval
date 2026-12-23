# Nhóm 4 · Scene Intelligence & Retrieval

**Kế hoạch 10 ngày làm việc đầu tiên · 4 thành viên · Nghiên cứu và khảo sát kỹ thuật**

**Câu hỏi cần giải quyết**  
Khi tìm “người đi bộ đang qua đường trên vạch”, làm sao ưu tiên đúng đoạn có hành động này và tránh trả về các đoạn chỉ có người đứng chờ bên vạch?

**Phạm vi đề xuất cho PoC tuần 3–4**  
Từ câu truy vấn, trả về danh sách đoạn có thứ hạng, thời gian, khung đại diện và bằng chứng. So sánh tìm bằng từ khóa trên mô tả với một hướng tìm theo ngữ nghĩa, dùng cùng tập cảnh và cùng câu truy vấn.

**Tuần 1** · [Ngày 1](#ngay-1) · [Ngày 2](#ngay-2) · [Ngày 3](#ngay-3) · [Ngày 4](#ngay-4) · [Ngày 5](#ngay-5)  
**Tuần 2** · [Ngày 6](#ngay-6) · [Ngày 7](#ngay-7) · [Ngày 8](#ngay-8) · [Ngày 9](#ngay-9) · [Ngày 10](#ngay-10) · [Hồ sơ bàn giao](#ban-giao)

## Phân công

Mỗi người giữ một mã trong cả hai tuần. Tìm mã của mình trong file để xem lần lượt 10 nhiệm vụ và đầu ra.

| Mã | Phụ trách | Trách nhiệm xuyên suốt |
| --- | --- | --- |
| T4-01 | Mô tả cảnh và mô hình thị giác – ngôn ngữ | Xác định thông tin quan sát được, soạn mô tả có căn cứ và đánh dấu chi tiết chưa rõ. |
| T4-02 | Biểu diễn ảnh, đoạn phim và câu truy vấn | So sánh cách mã hóa văn bản và hình ảnh, lấy mẫu theo thời gian và tính độ tương đồng. |
| T4-03 | Lập chỉ mục và truy xuất | Thiết kế cách xếp hạng, lọc, loại kết quả trùng và mở đúng đoạn trong công cụ Nhóm 3. |
| T4-04 | Phân loại và đánh giá | Xây bộ nhãn, quản lý đáp án độc lập, định nghĩa tình huống hiếm, khó và đánh giá kết quả. |

**Đầu mối liên nhóm** — T4-01 đối chiếu nhãn sự kiện với T2-07. T4-03 nhận bản kê từ T5-03 và kiểm tra cùng T3-04 xem kết quả có mở đúng đoạn trong công cụ hay không.

## Cách làm việc và bàn giao

- Mỗi người ghi kết quả vào mục của mình trong nhật ký nhóm và đính kèm minh chứng. Người chốt ngày kiểm tra đầu ra, ghi việc còn vướng, người xử lý và ngày kiểm tra lại rồi đánh dấu ô cuối ngày.
- Mốc tuần 2 của chương trình gồm tổng hợp nghiên cứu, lựa chọn dữ liệu và công cụ, phương án kỹ thuật, rủi ro và tiêu chí nghiệm thu. Các thử nghiệm nhỏ, chỉ tiêu, phân công và tình huống dưới đây là đề xuất để chuẩn bị cho PoC.
- Dùng A có người đang qua đường và B có người đứng chờ làm hai ví dụ đối chiếu. Thêm C chỉ có vạch và D bị che khuất nếu có. Một ảnh tĩnh có thể xác nhận đối tượng, còn kết luận về chuyển động cần chuỗi quan sát.
- T4-01 gửi quy tắc sự kiện cho T2-07 ngày 2 và 5. T4-03 gửi T3-04 ví dụ mở đoạn ngày 3, hai phản hồi theo v0.2 đầu giờ chiều ngày 7 và giữ phiếu mở đoạn ngày 8.
- Theo [quy ước phối hợp](../README.md#phoi-hop), gửi yêu cầu sáng ngày 3. N5 giao v0.1 cuối ngày 4, chốt khóa cuối ngày 6 và giao v0.2 trước trưa ngày 7. Bốn đầu mối gửi phản hồi đầu giờ chiều ngày 5 và 8. Sáng ngày 9 dành cho thử lại nếu cần.
- Nếu chưa có mô hình hoặc dữ liệu được phép dùng, lập mô tả tay, xếp hạng bằng từ khóa và tập tính chỉ số trên ví dụ. Ghi rõ đây là thử quy trình. Không dùng điểm trên ví dụ tự dựng để kết luận chất lượng mô hình.

## Tuần 1 · Khảo sát bài toán và dữ liệu

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Xác định người tìm kiếm và đơn vị kết quả

Tài liệu ngày 1 · [Mẫu A/B giả lập và cách chạy](samples/day01/README.md) · [CV01 – Phác thảo A/B cho T5-03](T4-01/Day01/README.md) · [CV02 – Nghiên cứu và phân tích năm truy vấn](T4-02/Day01/README.md)

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Phác thảo A, B để T5-03 chọn mẫu. Nêu tín hiệu cần thấy trên một ảnh và trên cả chuỗi. | Hai mô tả dự kiến gửi trong buổi sáng, phân biệt giả định với bằng chứng đã có. Chưa dùng các mô tả này làm đáp án. |
| **T4-02** | Tách ý của câu truy vấn thành đối tượng, hành động, vị trí và ngữ cảnh. Xem hai câu diễn đạt khác nhau có cùng ý hay không. | Năm câu mẫu gồm cách diễn đạt tương đương, một câu đối lập và một câu mơ hồ. |
| **T4-03** | So sánh trả một ảnh, một đoạn ngắn và cả cảnh. Hỏi Nhóm 3 người dùng muốn mở tới thời điểm nào. | Bản phác một kết quả gồm mã cảnh, khoảng thời gian, khung đại diện và lý do phù hợp. |
| **T4-04** | Sáng nay gửi T5-02 nhu cầu về nhãn và thời gian. Nêu điều kiện xác định đúng, sai và chưa đủ bằng chứng với A/B. | Phiếu mô tả bài toán, tiêu chí phân biệt A và B, dữ liệu còn thiếu và hai lỗi có thể gây nhầm. |

- [ ] **Chốt ngày 1 · T4-04** — Chốt một câu hỏi tìm kiếm chính, đoạn thời gian cần trả và một cặp ví dụ rất giống nhau nhưng khác hành động. Gửi nhu cầu dữ liệu cho Nhóm 5.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Xây bộ nhãn và khảo sát cách tìm

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Buổi sáng gửi T2-07 dấu hiệu bắt đầu, kết thúc, đứng chờ và mất quan sát. So sánh mô tả thủ công với mô hình thị giác – ngôn ngữ. | Mẫu mô tả có bằng chứng và thời gian, một phản ví dụ. Ghi lại mốc chưa thống nhất sau khi T2-07 thử. |
| **T4-02** | So sánh tìm từ khóa, biểu diễn ảnh và văn bản chung, tìm trên mô tả nhiều khung. Xem ngôn ngữ truy vấn được hỗ trợ. | Bảng ba cách, có nguồn, dữ liệu cần, chi phí và một ca dễ thất bại cho mỗi cách. |
| **T4-03** | Khảo sát tìm lần lượt trên tập nhỏ và lập chỉ mục vector. Xác định chỗ cần lọc theo thời gian hoặc mã cảnh. | Hai sơ đồ truy vấn và danh sách trường dùng để lọc, xếp hạng, mở kết quả. |
| **T4-04** | Tổ chức nhãn bối cảnh, đối tượng, hành động và mức quan sát. Dẫn đến quy tắc sự kiện của T4-01. | Từ điển nhãn nháp phân biệt tần suất thấp trong tập, lỗi của phương pháp và tình huống chưa đủ thông tin. |

- [ ] **Chốt ngày 2 · T4-01** — Thống nhất với Nhóm 2 cách nhận biết bắt đầu qua đường, đứng chờ và mất quan sát. Có định nghĩa nhãn cùng ví dụ dễ nhầm.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Lập bộ truy vấn và đặc tả kết quả

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Mở rộng năm câu do T4-02 soạn ngày 1. Bổ sung truy vấn bối cảnh, hành động và tình huống không có kết quả. | Bộ ít nhất 8 câu thuộc 4 nhóm, kèm điều kiện đúng. Chuyển T4-04 danh sách để chọn hai câu thử, giữ riêng câu đánh giá. |
| **T4-02** | Đề xuất hai cách lấy khung trong đoạn. Ước lượng số ảnh cần đọc và nguy cơ bỏ lỡ hành động ngắn. | Minh họa trên cùng dòng thời gian, ghi thời điểm lấy mẫu, chi phí và tình huống bị bỏ sót. |
| **T4-03** | Sáng nay tra khóa theo ví dụ N5. Gửi T3-04 một kết quả minh họa và đề nghị T5-01 xác nhận các trường nguồn. | Ví dụ có dataset_version, scene_id, frame_id, sensor_id, start_us, end_us, điểm và bằng chứng. Khung đích thuộc khoảng từ start_us đến trước end_us. |
| **T4-04** | Chọn trước hai câu phát triển, ghép với A/B theo mã N5 gửi cuối ngày. Chuẩn bị hai phiếu độc lập để chấm ngày 4. | Bốn cặp câu và đoạn chưa điền đáp án. Đánh dấu hai câu dùng thử ngày 8, tách câu và cảnh dành cho đánh giá nếu có. |

- [ ] **Chốt ngày 3 · T4-03** — Thống nhất trường trả về với Nhóm 3, chuyển trường nguồn cần có cho Nhóm 5. Có bộ câu hỏi nháp và cách xác định đáp án trước khi chạy thử.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Thử gán nhãn và kiểm tra cách xếp hạng

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Chấm độc lập bốn cặp phát triển của T4-04 trên A/B đã chốt ngày 3. Không xem phiếu còn lại trước khi chấm xong. | Phiếu thứ nhất có mốc bằng chứng hoặc nhãn chưa rõ. Nêu rõ trường hợp chỉ thử trên ví dụ giả lập. |
| **T4-02** | Thử cách tính điểm từ khóa trên mô tả quan sát được, tách khỏi đáp án. Nếu có công cụ, thử mã hóa một câu và một ảnh. | Ví dụ tính điểm, trạng thái môi trường và giới hạn. Giữ kết quả thử này riêng với phép so sánh trên v0.2 ngày 8. |
| **T4-03** | Thiết kế cách gom các khung liền nhau của một hành động. Kiểm tra trường hợp nhiều ảnh gần giống chiếm hết vị trí đầu. | Danh sách trước, sau khi gộp, quy tắc giữ khung đại diện và ví dụ hai sự kiện riêng trong một cảnh. |
| **T4-04** | Gán độc lập cùng các cặp với T4-01 trước khi đối chiếu. Tách bất đồng do thiếu bằng chứng khỏi lỗi định nghĩa. | Phiếu thứ hai, số cặp đồng thuận, danh sách bất đồng, quyết định cuối và điều chỉnh bộ nhãn. |

- [ ] **Chốt ngày 4 · T4-04** — Hai người đã chấm độc lập một số cặp. Ghi rõ bất đồng và sửa quy tắc trước khi cố định bộ thử.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Đối chiếu v0.1 và tổng kết tuần 1

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Rà quy tắc sự kiện ngày 2 theo bất đồng ngày 4 và bằng chứng A/B của v0.1. Đầu giờ chiều gửi T2-07 bản đã sửa. | Định nghĩa có phiên bản và mốc kiểm chứng hoặc trạng thái chưa rõ. Ghi riêng điều chưa xác minh vào báo cáo tuần 1. |
| **T4-02** | Đối chiếu kênh, số khung và tần suất lấy mẫu của v0.1 với hai hướng mã hóa. | Bảng nguồn có đủ hay thiếu thông tin cho từng hướng và dự toán số lần mã hóa mỗi đoạn. |
| **T4-03** | Thử khóa khung và khoảng thời gian trên v0.1. Đầu giờ chiều gửi T5-03 kết quả đọc, kể cả nếu chỉ có ví dụ. | Phiếu ghi khóa, phiên bản, đường dẫn, thời gian và điểm bị chặn. Tách lỗi liên kết khỏi sai nghĩa truy vấn. |
| **T4-04** | Đếm ví dụ theo nhãn và kiểm tra bộ câu hỏi có đủ đoạn phù hợp, không phù hợp và chưa rõ. | Bảng phân bố có mẫu số và danh sách ca cần bổ sung. Ghi riêng nhãn chưa thể xác định độ hiếm. |

- [ ] **Chốt ngày 5 · T4-01** — Gửi Nhóm 5 phản hồi về dữ liệu đoạn, Nhóm 2 quy tắc sự kiện đã sửa. Tổng hợp bằng chứng về phương pháp và các trường hợp dễ sai.

## Tuần 2 · Chọn giải pháp và chuẩn bị thử nghiệm

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn phương pháp đối chứng và hướng tìm ngữ nghĩa

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Chọn nguồn mô tả và cách kiểm tra chi tiết sai. Với T2-07, xác nhận mốc gốc của biến thể dựa trên quy tắc ngày 5. | Quyết định về mô tả, phương án thủ công và mốc sự kiện kèm mã người nếu có, hoặc ghi chưa đủ bằng chứng. |
| **T4-02** | Đánh giá hai ứng viên mã hóa, chẳng hạn CLIP và một phương án đa ngôn ngữ, với ngôn ngữ truy vấn thực tế. | Biên bản lựa chọn kèm yêu cầu phần cứng, khả năng truy cập, cách lấy mẫu và hướng dự phòng bằng từ khóa. |
| **T4-03** | Chọn cách tìm theo quy mô. Dùng quy tắc gộp ngày 4 để chốt với T3-04 cách chọn khung, xử lý hòa điểm, trả ít hơn K và trả rỗng. | Ví dụ có một kết quả phù hợp và trường hợp rỗng. Ghi khóa dự kiến T5-03 gửi để hoàn thiện phản hồi ngày 7. |
| **T4-04** | Cố định hai truy vấn phát triển và bốn cặp đã chấm ngày 4. Tách truy vấn, cảnh và đáp án để đánh giá độc lập nếu đủ dữ liệu. | Danh mục cặp có thể chấm, cặp chưa rõ và câu chưa gán đáp án. Nếu chỉ có A/B, chỉ kiểm tra quy trình và lên lịch bổ sung cảnh tuần 3. |

- [ ] **Chốt ngày 6 · T4-02** — Chốt tập phát triển, tập đánh giá, cách tìm đối chứng và một hướng ngữ nghĩa. Tách cảnh gốc giữa hai tập nếu đủ dữ liệu, ghi giới hạn nếu chưa đủ.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Thiết kế luồng lập chỉ mục và mở đoạn

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Soạn mô tả dùng tìm kiếm cho A/B từ quan sát độc lập với phiếu đáp án. Kiểm tra nguồn sau khi nhận v0.2, chuyển T4-02 cuối ngày. | Hai mô tả có mốc thời gian hoặc cờ giả lập. Tách thông tin chưa rõ. Ghi mã nguồn để đối chiếu với chỉ mục ngày 8. |
| **T4-02** | Thiết kế cách mã hóa câu, ảnh hoặc mô tả, tổng hợp điểm theo đoạn và so với cách tìm từ khóa. | Sơ đồ hai nhánh dùng cùng tập đầu vào, một ví dụ số về điểm từng khung và điểm của đoạn. |
| **T4-03** | Từ ví dụ ngày 3 và khóa ngày 6, soạn phản hồi mẫu. Sau khi nhận v0.2 kiểm tra khóa rồi gửi T3-04 đầu giờ chiều cùng phiếu mở đoạn. | Một phản hồi có khung, kênh, khoảng đích, phiên bản và bằng chứng. Một phản hồi rỗng. Phiếu ghi hành vi kỳ vọng cho từng ca. |
| **T4-04** | Định nghĩa đơn vị chấm theo đoạn và cách ghép đoạn trả về với đáp án. Tránh tính hai lần cho cùng sự kiện. | Ví dụ hai đoạn dự đoán trùng một đáp án, quy tắc so khoảng thời gian và xử lý ca còn tranh cãi. |

- [ ] **Chốt ngày 7 · T4-03** — T3-04 có hai phản hồi cố định và phiếu mở đoạn, T4-02 có mô tả thử. Nếu v0.2 trễ, ghi phiên bản nháp và kiểm tra lại khóa trước khi thử.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Thử một vòng truy vấn trên v0.2

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Kiểm tra chéo mô tả ngày 7 với khung nguồn. Đánh dấu thông tin thiếu căn cứ hoặc giả lập. Giữ nguyên phiên bản đang dùng để xếp hạng. | Bảng bằng chứng theo thời điểm và đề xuất sửa cho lần sau. Nếu thiếu quan sát, ghi rõ giới hạn của phép thử. |
| **T4-02** | Chạy hai truy vấn phát triển đã chốt ngày 6 với mô tả ngày 7. So từ khóa và hướng đã chọn trên cùng ứng viên nếu đủ điều kiện. | Bảng điểm đưa T4-04 chấm, kèm phiên bản dữ liệu và cách tìm. Không thay phản hồi cố định T3-04 đang dùng. |
| **T4-03** | Nhận quan sát của T3-04 trước trưa trên phiếu mở đoạn ngày 7. So với khung đích, tách lỗi mở đoạn khỏi xếp hạng. Đầu giờ chiều báo T5-03. | Một phiếu cho kết quả có khung, rỗng và sai mã, kèm thời gian mở, liên kết và nơi cần sửa. Ghi riêng ca chờ. |
| **T4-04** | Sau khi nhận thứ hạng của T4-02, đối chiếu bốn cặp phát triển đã chấm. Nếu chưa chạy được, chỉ minh họa cách tính bằng tay. | Bảng đúng, sai và chưa đủ bằng chứng. Nêu một ca nhầm nếu có hoặc giới hạn của tập nhỏ. Không tính ca chưa rõ là sai. |

- [ ] **Chốt ngày 8 · T4-03** — Có trạng thái mở đoạn độc lập với kết quả xếp hạng, phản hồi gửi N5 và danh sách ca cần thử lại. Ghi rõ giới hạn của các ví dụ giả lập.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Chốt điều kiện đánh giá và rủi ro

Sáng ngày 9, T4-03 cùng T3-04 kiểm tra lại ca mở đoạn bị lỗi nếu có bản sửa. Cập nhật phiếu ngày 8 và báo T5-02 tình trạng liên kết. Nếu chưa thể thử lại, ghi người xử lý và mốc tiếp theo. Buổi chiều chốt tiêu chí cho PoC.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Đối chiếu với T2-07 về mốc gốc và đối tượng được chỉnh. Định nghĩa lỗi mô tả sai hành động, suy diễn hoặc thiếu bằng chứng. | Phiếu chấm sự kiện và mô tả, căn cứ theo khung nguồn, cách gắn nhãn chưa rõ và người xử lý. |
| **T4-02** | Đề xuất phép thử câu đồng nghĩa, phủ định và cặp chỉ khác hành động. Xác định cách so sánh với phương pháp đối chứng. | Ba cặp truy vấn, kỳ vọng về thứ hạng, cách ghi lỗi theo ngôn ngữ và tiêu chí chuyển hướng. |
| **T4-03** | Chốt với T3-04 kỳ vọng cho khung sai và danh sách rỗng. Tách thời gian tìm khỏi thời gian lập chỉ mục và mở ảnh. | Quy trình đo có kích thước tập, thiết bị, số lần thử. Đánh giá riêng việc mở đúng đoạn với thứ hạng của đoạn. |
| **T4-04** | Chọn K theo số đoạn có sẵn. Đặt cách tính Precision@K, Recall@K và kiểm tra nhãn sự kiện. Tổng hợp rủi ro. | Ví dụ có 2 đoạn đúng trong 3 kết quả đầu và 4 đoạn đúng trong toàn tập, Precision@3 = 2/3, Recall@3 = 2/4. Chấm riêng câu không có đáp án. Kèm sổ rủi ro và người phụ trách. |

- [ ] **Chốt ngày 9 · T4-04** — Mỗi phép đo có tập áp dụng, cách xử lý ca không có đáp án và điều kiện so sánh. Chọn ngưỡng thử nghiệm hoặc cách đặt ngưỡng từ kết quả tuần 3.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Review bằng truy vấn mẫu và bàn giao bộ đánh giá

Dùng lại bằng chứng đã có, xác nhận phiên bản cho tuần 3 và ghi quyết định sau review. Nếu chưa họp, ghi người theo dõi và ngày xem lại các mục chờ mentor.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T4-01** | Chuyển T2-07 quy tắc sự kiện đã chốt. Đối chiếu với cặp gốc và biến thể của N2. Trình bày trường hợp dễ nhầm. | Tổng hợp nghiên cứu và quy tắc sự kiện, gồm mốc gốc, mốc chỉnh, giới hạn và việc còn chờ xác minh. |
| **T4-02** | Bàn giao danh sách công cụ, dữ liệu và cách tái lập phép so sánh. Kiểm tra lại việc tách đáp án khỏi đầu vào. | Cấu hình cơ sở, danh sách mã cảnh, câu hỏi và chỉ dẫn chạy thử hai phương pháp trên cùng tập. |
| **T4-03** | Xác nhận mẫu trả về với T3-04 và phiên bản nguồn với T5-03. Trình bày cách truy từ kết quả tới khung và thời gian. | Sơ đồ cuối cùng, phản hồi hợp lệ và rỗng, liên kết phiếu mở đoạn và các trường cần giữ cho tuần 3. |
| **T4-04** | Kiểm tra độc lập cách tính một truy vấn, rà rủi ro và chia việc cho thử nghiệm tuần 3–4. | Mục lục minh chứng, phiếu nghiệm thu, quyết định còn mở và lịch đo có người chịu trách nhiệm. |

- [ ] **Chốt ngày 10 · T4-04** — Một người khác có thể lần từ câu hỏi về đoạn bằng chứng và chấm lại kết quả. Hồ sơ có năm mục, phiên bản cố định và phân công tuần 3.

<a id="ban-giao" name="ban-giao"></a>

## Hồ sơ bàn giao cuối ngày 10

| Nội dung | Người tổng hợp | Minh chứng cần có khi review |
| --- | --- | --- |
| Tổng hợp nghiên cứu | T4-01 | Tổng hợp cách mô tả, tìm theo từ khóa và ngữ nghĩa, nhận biết hành động, phân loại trường hợp hiếm và khó (ngày 2–5). |
| Dữ liệu và công cụ | T4-02 | Danh sách đoạn, truy vấn, cách chia tập, công cụ chính, cách tìm đối chứng và điều kiện đổi hướng (ngày 6). |
| Kiến trúc hoặc cách tiếp cận | T4-03 | Sơ đồ tạo chỉ mục và truy vấn, quy tắc xếp hạng, ví dụ kết quả có thời gian và cách mở trong công cụ Nhóm 3 (ngày 7–8). |
| Rủi ro và phương án dự phòng | T4-04 | Rủi ro bịa chi tiết, thiếu ngữ cảnh thời gian, dữ liệu lệch, nhầm ca hiếm với ca khó và trùng cảnh giữa hai tập (ngày 9). |
| Tiêu chí nghiệm thu PoC | T4-04 | Đáp án độc lập, cách tính chỉ số xếp hạng, phép kiểm tra từng nhãn, truy vấn không có đáp án và cách đo thời gian (ngày 8–9). |

**Việc đầu tiên của tuần 3**  
T4-01 tạo mô tả trên tập phát triển, T4-02 trích biểu diễn ảnh và truy vấn, T4-03 lập chỉ mục và trả kết quả, T4-04 hoàn thiện đáp án cho các câu còn thiếu trước khi so sánh trên tập độc lập. Nếu chưa có tập này, chỉ báo cáo kết quả thử quy trình.

**Kế hoạch liên quan** · [Nhóm 1](../HDMap%20Generation/task.md) · [Nhóm 2](../3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md) · [Nhóm 3](../VAM%20Tool%20Development/task.md) · [Nhóm 5](../Data%20Engineering%20%26%20Quality/task.md)

# 04 · Loại truy vấn và cách thiết kế bộ thử

<a id="sang-loc"></a>

## Sàng lọc 12 truy vấn tiếng Việt trên 15 mẫu

Đã tạo 180 dòng trong screening.csv ở kho riêng. Điểm ưu tiên dựa vào metadata và từ trùng trong caption nguồn. Không dùng bảng này làm đáp án tham chiếu. review.csv là mẫu phiếu riêng chưa có phán xét.

| Phân loại khi sàng lọc | Cặp | Cách xử lý |
|---|---:|---|
| Có tín hiệu gợi ý | 27 | Rà trước. Kiểm tra chủ thể, hướng, thời điểm, kể cả câu phủ định. |
| Cần xem trực tiếp | 68 | Thiếu từ khóa không chứng minh một hành động vắng mặt. |
| Chuỗi rời | 40 | Cần khung liên tục trước khi xác nhận diễn biến. |
| Thiếu tín hiệu Ego đồng bộ | 30 | Q9, Q10 trên 15 mẫu. Kiểm phản chứng khác trước khi quyết định chưa rõ. |
| Cần làm rõ | 15 | Q5 hỏi lại mục đích tìm. |

**Ưu tiên đọc.** Q1–Q4 và Q12 bắt đầu từ B01, B03–B05, W01. Q6 kiểm B01 và W02. Q7 cần đối chứng đường ướt với mưa và mật độ cùng thời điểm. Q8 mở C02 và C03. Với Q9 và Q10, bổ sung tín hiệu đồng bộ. Q11 kiểm W04 cùng các mẫu có xe tải, cần chứng minh vật rơi và thao tác tránh là cùng một sự kiện liên kết. Q2/Q3 chỉ là biến thể Q1. Số cặp sàng lọc không phải số ý định độc lập.

Phép lọc metadata trong [T4-03](../T4-03.md#cv31) khác với bài xếp hạng Q1/Q4 trên A/B và các phép thử có cấu trúc D, E, REG. Tách riêng ba loại kết quả khi báo cáo.

[Điều phối](README.md) · [12 câu `vi`](mau/truy-van.json) · [12 câu `en`](mau/truy-van-en.json) · [Bộ nhãn](03-nhan-su-kien.md) · [Chấm kết quả](06-danh-gia.md)

**T4-02** soạn câu, **T4-04** duyệt ý định và giữ đáp án riêng. T4-01 kiểm tra bằng chứng, T4-03 kiểm tra khả năng lấy đoạn. Dùng cho CV02, CV10, CV20, CV24 và CV34.

## 1. Tách chủ đề khỏi cách hỏi

Chủ đề là **nội dung cần tìm** như tương tác, điều kiện giao thông, tín hiệu điều khiển hoặc hành vi Ego. Loại truy vấn là **cách ràng buộc kết quả** như đổi cách diễn đạt, yêu cầu một hành động kéo dài, phủ định, kết hợp nhiều điều kiện hoặc quy định thứ tự. Một câu có thể mang nhiều thuộc tính.

Làm lần lượt cho từng câu. Giữ nguyên câu người dùng, đánh dấu chủ thể và đối tượng liên quan, gạch chân điều kiện bắt buộc, viết quan hệ thời gian, đặt một câu dễ nhầm rồi nêu dữ liệu để phân xử. Tách điều kiện người dùng thực sự yêu cầu khỏi giả định của người phân tích.

> **Q9.** “Ego bắt đầu giảm tốc sau khi người đi bộ bước lên vạch.” Cần cùng đồng hồ cho tín hiệu xe và mốc bước lên vạch. So sánh **hai thời điểm bắt đầu**. Nếu xe đã chậm dần trước lúc người bước, hai sự kiện vẫn có thể trùng nhau nhưng câu không khớp. Nếu sai số hai mốc chồng lấn, kết luận chưa rõ. Câu hỏi không yêu cầu chứng minh nguyên nhân.

## 2. Bảng thiết kế 12 truy vấn

Câu chữ đầy đủ nằm trong cặp tệp song ngữ [truy-van.json (`vi`)](mau/truy-van.json) và [truy-van-en.json (`en`)](mau/truy-van-en.json). Hai bản dùng chung `query_id` và `family`, ánh xạ 1–1 về mặt ý nghĩa nên chia sẻ cùng bộ đáp án sự kiện chuẩn. Q1–Q5 theo [phiếu ngày 1](../Ngay-01/Phieu-bai-toan.md#truy-van), khác bộ Q01–Q05 của demo bốn giây. Các mã E dùng để thiết kế phiếu kiểm tra, người chấm giữ riêng khỏi dữ liệu đưa vào tìm kiếm.

| Mã · kiểu hỏi | Ý cần tìm | Điều kiện cần kiểm tra | Đối chứng dễ nhầm hoặc giới hạn |
| --- | --- | --- | --- |
| Q1 · hành động | Người đang qua đường trên vạch | E02 với chuyển động trên vạch của cùng người. | Mới đứng cạnh vạch hoặc đi dọc vỉa hè. |
| Q2 · cùng ý | Băng qua đường theo vạch kẻ | Giữ điều kiện Q1. | Thay động từ không làm đổi tập phù hợp. |
| Q3 · cùng ý | Đi sang đường trên vạch | Giữ điều kiện Q1, chưa yêu cầu tới đích. | Đánh đồng “đang đi” với “đã tới”. |
| Q4 · kéo dài và phủ định | Đứng cạnh vạch suốt đoạn, chưa bước xuống | E01 phủ hết cửa sổ của cùng người. Phải quan sát đủ để bác bỏ việc bước xuống. | Đứng một lúc rồi qua, hoặc biến mất giữa đoạn. Hai trường hợp này cần kết luận khác nhau. |
| Q5 · mơ hồ | Có người ở chỗ vạch | Hỏi lại người dùng muốn tìm sự hiện diện, đứng cạnh hay đang qua. | Chưa đưa vào phép tính đúng sai đến khi chốt nghĩa. |
| Q6 · tương tác | Xe máy chuyển vào làn phía trước Ego | E04 với đúng loại xe, đúng làn và quan hệ trước–sau theo không gian. | Xe đi trước từ đầu hoặc Ego chuyển làn. |
| Q7 · kết hợp thuộc tính | Giao thông đông khi trời mưa | Mưa và mật độ cao cùng khoảng, theo cùng vùng quan sát. | Đường ướt sau mưa hoặc đông ở phần khác của video. |
| Q8 · điều khiển giao thông | Xe phía trước dừng trước đèn đỏ | E05 của xe phía trước, đèn đỏ áp dụng đúng hướng khi xe dừng, vị trí phù hợp. | Xe đã đứng từ đầu, chỉ thấy đèn phanh hoặc đèn đỏ thuộc hướng khác. |
| Q9 · quan hệ lúc bắt đầu | Ego giảm tốc sau khi người bước lên vạch | Đầu E02 trước đầu E07 của Ego. Cần nhìn được bước đầu tiên. | Chỉ có lời đề xuất giảm tốc hoặc Ego giảm tốc từ trước. |
| Q10 · chuỗi sự kiện | Ego dừng rồi đi tiếp sau đèn xanh | Xác nhận E05 của Ego, E06 đúng hướng rồi E08 của Ego theo thứ tự. | Đèn đã xanh từ đầu hoặc xe khởi hành trước khi đèn đổi. |
| Q11 · nhiều tương tác, ứng viên hiếm | Vật rơi từ xe tải rồi xe máy đi vòng qua | E09 rồi E10, gắn cùng mã vật. Đánh dấu ưu tiên tìm mẫu. | Vật có sẵn trên đường hoặc xe đi vòng qua vật khác. |
| Q12 · hoàn thành | Người tới lề đối diện trong đoạn | E02 rồi E03 của cùng người. Dự kiến không có kết quả trên cặp A/B ba giây, cần xác nhận cả hai. | Video dừng giữa lúc qua vạch. Câu vẫn có thể có đáp án trên tập khác. |

**Độ phủ để rà ngày 5.** Đối chiếu với [phân công theo ba bộ dữ liệu](README.md#ba-nguon). Q1–Q5 và Q12 tập trung vào người và vạch. Q6 và Q11 kiểm tra tương tác giữa nhiều đối tượng. Q7 mới có một câu về điều kiện giao thông. Q8 và Q10 có đèn. Q9 và Q10 có Ego. Nhóm nên ưu tiên thêm ca đối chứng về mật độ, biển báo, tầm nhìn và hành vi Ego khi có dữ liệu. Đếm cảnh gốc song song với số câu, không cộng các cột chồng lấp để suy ra số cảnh.

## 3. Chọn câu để phát triển và đánh giá

- **Ngày 3.** Dùng `query_id` để đối chiếu, `family` cho họ ý định và `type` cho kiểu hỏi chính. Ghi `language` là `"vi"` hoặc `"en"`. Chỉ dùng văn bản trong `query` để tìm. Kiểm tra sắc thái từ ngữ ở cả hai ngôn ngữ làm đổi điều kiện khớp như *“đang / đã / suốt đoạn / chưa / sau khi”* (`vi`) và *“crossing / has reached / throughout ... without / after”* (`en`).
- **Ngày 4.** Chấm bốn cặp Q1 và Q4 với A/B. D là ca mất thông tin để thảo luận. Với Q5, kiểm tra khả năng hỏi lại. Với Q12, chỉ đánh dấu tập rỗng sau khi đã xét toàn bộ tập ứng viên xác định.
- **Ngày 6.** Q1–Q3 cùng họ, và bản dịch song ngữ (`vi`/`en`) của cùng một câu cũng thuộc cùng họ ý định đó. **Giữ bản tiếng Việt và bản tiếng Anh của cùng một họ truy vấn trong cùng một tập (`dev` hoặc `eval_holdout`)**. Tách cả cảnh gốc, các đoạn cùng video và các họ đã dùng để chỉnh phương pháp ra khỏi phần đánh giá độc lập. Các câu đã xem khi thiết kế quy tắc chỉ dùng làm ví dụ phát triển nếu có nguy cơ lộ đáp án.
- **Ngày 8–9.** Trên bản chốt chỉ chạy Q1, Q4 cho phép thử chính. Muốn thử câu khác thì lưu lượt riêng. Với Q6–Q11, nếu đã bác bỏ một điều kiện bắt buộc thì kết luận không phù hợp. Khi điều kiện còn lại thiếu bằng chứng và chưa bác bỏ được điều kiện nào, giữ chưa rõ.

## 4. Thẻ để thêm một kiểu truy vấn

| Mã, họ ý định | Chủ đề, kiểu hỏi và câu nguyên văn (`vi` / `en`) | Điều kiện bắt buộc, quan hệ thời gian | Cặp dễ nhầm, dữ liệu còn thiếu | Tập áp dụng, phiên bản và người duyệt |
| --- | --- | --- | --- | --- |
| V01 · crossing | `vi`: “Lúc nào có người băng ngang đường trên phần vạch dành cho người đi bộ?”<br>`en`: “When is someone walking across the street on the pedestrian crosswalk?” | Cùng E02 như Q1. | A khớp, B chỉ đứng. | A/B (`dev`), vi/en-12-r2, **T4-04 đã duyệt giữ ở `dev`** |
| V02 · curb | `vi`: “Tìm người đứng bên vạch trọn đoạn, không bước xuống lần nào.”<br>`en`: “Find a person standing by the crosswalk for the entire clip without stepping down once.” | Cùng E01 phủ toàn đoạn, không có khoảng che. | B khớp, A chỉ đứng lúc đầu, D chưa rõ. | A/B/D (`dev` / `REG-01`), vi/en-12-r2, **T4-04 đã duyệt giữ ở `dev`** |
| V03 · reached_curb | `vi`: “Ai đã đặt chân lên lề bên kia sau khi qua vạch?”<br>`en`: “Who has stepped onto the opposite curb after crossing the zebra stripes?” | E02 rồi E03 cùng người. | A vẫn trên vạch. Đối chứng dương giả định bổ sung mốc lên lề. | Q12 rỗng trên A/B (`dev`), vi/en-12-r2, **T4-04 đã duyệt quy tắc rỗng** |
| V04 · fallen_load | `vi`: “Tìm xe máy vòng qua đúng kiện hàng vừa rơi từ xe tải xuống làn.”<br>`en`: “Find a motorcycle swerving around the exact package that just fell from a truck onto the lane.” | E09 rồi E10, cùng vật. | Đối chứng dưới đây. | Kịch bản giả định (`dev`), vi/en-12-r2, **T4-04 đã duyệt, chờ mẫu Waymo E2E** |

<a id="doi-chung"></a>

### CV34 · Kiểm soát biến thể và đáp án rỗng

[Đối chiếu đầy đủ 12 câu](../T4-02.md#cv10) và [cách tính khi trùng](../T4-02.md#cv34). Bốn thẻ trên bổ sung cho phát triển, chưa chạy trong lượt chính. Không tăng số câu gốc hay số họ độc lập.

- **Q11/V04, ca ứng viên hiếm** · Trong cả hai kịch bản, kiện O1 rời xe tải tại 1 s và chạm làn tại 2 s. Xe máy đi vòng từ 3 đến 4 s. Nếu vật được vòng qua là O1 thì khớp. Nếu là O2 đã có trên đường thì loại. Nếu mất dấu khi hai vật chồng hình thì chưa rõ. Chỉ thay liên kết vật, giữ thời gian. Chưa có số liệu suy ra độ hiếm ngoài thực tế.
- **Q9, ca thiếu bằng chứng** · A thiếu tốc độ nên chưa rõ. B không có bước lên vạch nên loại. Kiểm thêm cặp dương và đảo tại [CV10](../T4-02.md#cv10) để tránh hệ thống luôn trả rỗng.
- **Q12, rỗng đã xét trên kịch bản** · Cả A và B không có mốc tới lề bên kia trước khi hết đoạn. Đối chứng dương giả định cho P01 qua và đặt chân lên lề lúc 2,5 s trong một cảnh mới. Không sửa A hay nhập cảnh mới vào lượt đã khóa.

**Để duyệt BG10 và BG30**, một người đọc được câu, một người khác nêu được điều kiện khớp và phản ví dụ mà không nhìn đáp án. Mỗi câu phải truy về nhãn sự kiện hoặc thuộc tính có quy tắc. Nếu thiếu nguồn, ghi *chờ mẫu*. Nếu có nhiều cách hiểu, ghi *cần làm rõ*. Nếu đã chấm đủ và không có ca khớp, ghi *rỗng trên tập đã xét*.

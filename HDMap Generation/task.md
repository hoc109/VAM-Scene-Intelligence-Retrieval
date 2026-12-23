# Nhóm 1 · HDMap Generation

**Kế hoạch 10 ngày làm việc đầu tiên · 5 thành viên · Nghiên cứu và khảo sát kỹ thuật**

**Câu hỏi cần giải quyết**  
Trên một đoạn đường ngắn, nhóm có thể ghép các lượt quét về cùng hệ tọa độ và tự động xác định vị trí một thành phần bản đồ bằng dữ liệu nào?

**Phạm vi đề xuất cho PoC tuần 3–4**  
Ghép một đoạn có nhiều lượt quét, vẽ quỹ đạo xe và xuất một lớp bản đồ. Ưu tiên vùng vạch qua đường dạng đa giác nếu có quan sát và nhãn phù hợp. Nếu thiếu, xét đường phân làn dạng đường gấp khúc. Ghi rõ phần nào lấy sẵn, phần nào nhóm tự ước lượng.

**Tuần 1** · [Ngày 1](#ngay-1) · [Ngày 2](#ngay-2) · [Ngày 3](#ngay-3) · [Ngày 4](#ngay-4) · [Ngày 5](#ngay-5)  
**Tuần 2** · [Ngày 6](#ngay-6) · [Ngày 7](#ngay-7) · [Ngày 8](#ngay-8) · [Ngày 9](#ngay-9) · [Ngày 10](#ngay-10) · [Hồ sơ bàn giao](#ban-giao)

## Phân công

Mỗi người giữ một mã trong cả hai tuần. Tìm mã của mình trong file để xem lần lượt 10 nhiệm vụ và đầu ra.

| Mã | Phụ trách | Trách nhiệm xuyên suốt |
| --- | --- | --- |
| T1-01 | SLAM và định vị | Xác định quỹ đạo xe, so sánh dùng tư thế xe có sẵn với tự ước lượng bằng SLAM. |
| T1-02 | Hiệu chuẩn và hệ tọa độ | Quản lý chiều biến đổi, đơn vị đo, thời gian và kiểm chứng bằng phép chiếu. |
| T1-03 | Xử lý đám mây điểm | Đọc LiDAR, lọc điểm, ghép nhiều lượt quét và đánh giá sai lệch. |
| T1-04 | Trích xuất đối tượng bản đồ | Chọn lớp mục tiêu, nguồn tham chiếu và cách tạo hình học từ quan sát. |
| T1-05 | Định dạng và đánh giá HDMap | Thiết kế đầu ra bản đồ, đối chiếu với Nhóm 3 và 5, điều phối đánh giá. |

**Đầu mối liên nhóm** — T1-02 giữ quy ước tọa độ, phối hợp với T2-02 và T3-02 kiểm tra ví dụ ngày 2. T5-01 giữ tham chiếu đến ví dụ. T1-05 nhận bản kê từ T5-03 và gửi mẫu bản đồ cho T3-02. Ngày 8 hai bên so vị trí cùng một điểm.

## Cách làm việc và bàn giao

- Mỗi người ghi kết quả vào mục của mình trong nhật ký nhóm và đính kèm minh chứng. Người chốt ngày kiểm tra đầu ra, ghi việc còn vướng, người xử lý và ngày kiểm tra lại rồi đánh dấu ô cuối ngày.
- Mốc tuần 2 của chương trình gồm tổng hợp nghiên cứu, lựa chọn dữ liệu và công cụ, phương án kỹ thuật, rủi ro và tiêu chí nghiệm thu. Các thử nghiệm nhỏ, chỉ tiêu, phân công và tình huống dưới đây là đề xuất để chuẩn bị cho PoC.
- Dùng đoạn A có người qua vạch và đoạn B có người đứng chờ nếu có. Vạch là đối tượng tĩnh của bản đồ, hành động của người là nhãn sự kiện riêng của Nhóm 4.
- T1-05 gửi T3-02 mẫu hình học minh họa sáng ngày 4 và một mẫu đúng, một mẫu lỗi theo v0.2 chiều ngày 7. T1-05 giữ phiếu đối chiếu bản đồ.
- Theo [quy ước phối hợp](../README.md#phoi-hop), gửi yêu cầu sáng ngày 3. N5 giao v0.1 cuối ngày 4, chốt khóa cuối ngày 6 và giao v0.2 trước trưa ngày 7. Bốn đầu mối gửi phản hồi đầu giờ chiều ngày 5 và 8. Sáng ngày 9 dành cho thử lại nếu cần.
- Khi thiếu dữ liệu thật, dùng ba tư thế giả lập và một số điểm có tọa độ biết trước để thử phép biến đổi. Nếu thiếu nhãn chuẩn, chỉ báo cáo khả năng kiểm tra hình học và giới hạn của phép thử.

## Tuần 1 · Khảo sát bài toán và dữ liệu

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Khoanh vùng bài toán bản đồ

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Xác định khi nào cần tự ước lượng quỹ đạo xe và khi nào có thể dùng tư thế xe do nguồn cung cấp. | Hai nhánh xử lý với đầu vào bắt buộc, giả định và kết quả quỹ đạo của từng nhánh. |
| **T1-02** | Vẽ các hệ trục của camera, LiDAR, xe và bản đồ trên cùng hình. | Sơ đồ có hướng trục, gốc tọa độ, đơn vị và danh sách ma trận cần tìm. |
| **T1-03** | Kiểm kê các trường của một lượt quét, cách lưu điểm và yêu cầu bộ nhớ. | Phiếu dữ liệu LiDAR ghi kiểu tệp, tọa độ, cường độ phản xạ nếu có, tần số và dung lượng mẫu. |
| **T1-04** | Phân biệt vùng vạch qua đường, đường phân làn và người đang chuyển động. Xác định lớp nào có thể quan sát. | Một hình minh họa có chú thích và bảng đối chiếu lớp, kiểu hình học, cảm biến, nhãn cần có. |
| **T1-05** | Buổi sáng gửi T5-01 nhu cầu về LiDAR, tư thế, hiệu chuẩn và trao đổi với T3-02 về cách xem bản đồ. | Danh sách nguồn ứng viên và ví dụ đối tượng có mã, lớp, hệ trục và mã cảnh, kèm trường còn thiếu. |

- [ ] **Chốt ngày 1 · T1-05** — Chọn tạm một lớp bản đồ. Ghi đường dẫn mẫu sơ bộ do T5-03 cung cấp hoặc dùng điểm giả lập để chuẩn bị ngày 2.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Làm rõ thời gian và phép biến đổi

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Đọc cách nguồn dữ liệu biểu diễn vị trí và hướng xe. Xem tư thế xe gắn với từng lượt quét hay từng khung tham chiếu. | Dòng thời gian của ba lượt quét có tư thế xe tương ứng, quy ước phép quay và các mốc thiếu dữ liệu. |
| **T1-02** | Từ mẫu sơ bộ, sáng nay gửi T2-02, T3-02 và T5-01 quy ước T_đích_nguồn, trục và đơn vị mét. Nếu thiếu hiệu chuẩn, dùng số minh họa. | Một điểm trước camera, ma trận trong và ngoài camera, tư thế xe, phép đổi LiDAR → xe → thế giới và kết quả đổi ngược. |
| **T1-03** | Tìm cách đọc tọa độ và cường độ của một lượt quét. Kiểm tra chiều trục trên hình nhìn từ trên xuống. | Hình hoặc bảng tọa độ đánh dấu trước, trái, trên và một dấu hiệu nhận biết bị đảo trục. |
| **T1-04** | Tìm tài liệu mô tả nhãn bản đồ và phân biệt hình học tham chiếu với dữ liệu dùng để suy ra hình học. | Bảng hai lớp ứng viên, gồm nguồn quan sát, định nghĩa nhãn và dữ liệu dành riêng cho đánh giá. |
| **T1-05** | So sánh mô tả hình học của hai cách lưu bản đồ, chẳng hạn Lanelet2 và một định dạng vector cục bộ. | Ví dụ cùng đối tượng trong hai cách biểu diễn, ghi rõ hệ tham chiếu và thông tin có thể bị mất. |

- [ ] **Chốt ngày 2 · T1-02** — T1-02 ghi nhận kết quả chiếu của T2-02 và chiều trục T3-02 dùng. Gửi cho T5-01 một tham chiếu chung đến ví dụ đã kiểm tra.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · So sánh phương pháp và yêu cầu dữ liệu

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Đọc mô tả của một giải pháp SLAM dùng LiDAR và một giải pháp kết hợp IMU. So với phương án dùng tư thế xe sẵn có. | Ma trận ba phương án, có nguồn tham khảo, yêu cầu cảm biến, tần số, phần cứng và khả năng chạy thử. |
| **T1-02** | Dùng ví dụ về thời gian của T5-02 để khảo sát cách lấy tư thế tại thời điểm quét khi xe đang chạy. | Ba ca lấy được tư thế, cần nội suy và không đủ dữ liệu. Nêu ảnh hưởng của độ lệch đến điểm sau khi ghép. |
| **T1-03** | So sánh ghép bằng tư thế xe với tinh chỉnh bằng đăng ký đám mây điểm. Xem ảnh hưởng của lọc nhiễu và giảm mật độ. | Bảng đầu vào, bước lọc, tham số cần khảo sát, trường hợp có thể mất vạch và dấu hiệu ghép sai. |
| **T1-04** | So sánh trích xuất bằng quy tắc hình học hoặc cường độ với dùng mô hình học máy có sẵn. | Hai sơ đồ từ tín hiệu đến đường hoặc đa giác, kèm yêu cầu nhãn, trọng số và điểm dễ nhầm. |
| **T1-05** | Thử tra lượt quét theo ví dụ ngày 2. Sáng nay gửi T5-01 các trường cần cho bản đồ, dựa trên nhu cầu ngày 1 và 2. | Bảng trường bắt buộc và tùy chọn, gồm tư thế, thời điểm quét, hiệu chuẩn, hệ trục và nguồn đánh giá. Ghi mã mẫu N5 xác nhận cuối ngày. |

- [ ] **Chốt ngày 3 · T1-05** — Gửi Nhóm 5 danh sách trường bắt buộc và tùy chọn. Đánh dấu phương pháp chưa có đủ đầu vào.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Kiểm tra một đoạn ngắn trước khi ghép

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Kiểm tra sự liên tục của ba tư thế xe. Tính quãng dịch chuyển và thay đổi hướng giữa các thời điểm. | Bảng thời điểm, vị trí, góc và cờ thiếu dữ liệu hoặc nhảy bất thường. |
| **T1-02** | Dùng ví dụ ngày 2 và tư thế ở A để chọn mốc tĩnh có thể kiểm tra độc lập. Nếu thiếu, dùng mốc giả lập biết trước. | Tọa độ mốc, hệ trục, nguồn, đơn vị và giá trị dự kiến ở ba thời điểm cho T1-03. Ghi rõ mốc dùng minh họa. |
| **T1-03** | Đọc ba lượt quét hoặc tạo ba tập điểm nhỏ. Đánh dấu vùng quan tâm và thử một cách lọc đơn giản. | Hình trước và sau lọc cùng số điểm giữ lại, chỉ rõ mốc tĩnh có bị loại hay không. |
| **T1-04** | Đánh dấu thủ công một vùng mục tiêu và một vùng dễ nhầm để khảo sát tính khả thi. | Hai ví dụ có chú thích về tín hiệu hữu ích, che khuất, thiếu điểm và nguồn xác nhận. |
| **T1-05** | Trước trưa chuyển T3-02 một đối tượng minh họa từ ví dụ ngày 2 và mã cảnh ngày 3, không cần chờ v0.1. | Mã, lớp, đỉnh, hệ trục, đơn vị, điểm mốc và cờ minh họa. Ghi phản hồi về tỷ lệ để chỉnh mẫu ngày 7. |

- [ ] **Chốt ngày 4 · T1-03** — Có ba lượt quét hoặc ba mẫu mô phỏng, một mốc tĩnh và một phép kiểm chứng độc lập. Ghi rõ dữ liệu thật và giả lập.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Tổng kết nghiên cứu và đọc gói v0.1

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Tra lần lượt ba mốc A trong v0.1 tới lượt quét và tư thế tương ứng. Nếu thiếu kênh, chỉ rõ bước bị chặn. | Bảng ba dòng thể hiện thời điểm, mã tư thế và dữ liệu đủ hoặc thiếu cho từng nhánh định vị. |
| **T1-02** | Đối chiếu thông tin hiệu chuẩn v0.1 với ví dụ ngày 2. Kiểm tra thứ tự thành phần quaternion nếu có. | Phiếu kiểm chiều biến đổi, đơn vị, kiểu quay và một trường hợp sai có thể tái hiện. |
| **T1-03** | Tìm tệp LiDAR theo đường dẫn và thử đọc vài điểm. Nếu chỉ có bản kê, xác nhận được đến bước nào. | Nhật ký đọc tệp ghi phiên bản, mã cảnh, mã khung, số điểm hoặc bước bị chặn. |
| **T1-04** | Kiểm tra đoạn mẫu có đủ dấu hiệu để trích xuất và có tham chiếu độc lập hay chưa. | Đề xuất một lớp chính, một lớp dự phòng và điều kiện giữ hoặc đổi lớp. |
| **T1-05** | Đầu giờ chiều gửi T5-03 phiếu đọc v0.1 từ kết quả của cả nhóm. Sau đó hoàn thiện tổng hợp nghiên cứu. | Một phiếu có mã mẫu, lỗi nguồn và ảnh hưởng. Báo cáo tuần 1 dẫn lại phiếu và ví dụ hình học ngày 4. |

- [ ] **Chốt ngày 5 · T1-01** — Có báo cáo tuần 1 với nguồn và kết luận cho từng hướng. Gửi Nhóm 5 phản hồi v0.1, kể cả trường còn thiếu và ảnh hưởng của nó.

## Tuần 2 · Chọn giải pháp và chuẩn bị thử nghiệm

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn dữ liệu và phương pháp cho PoC

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Chấm các nhánh định vị theo độ sẵn có của dữ liệu, thời gian cài đặt và khả năng đánh giá quỹ đạo. | Lựa chọn nguồn tư thế xe, kèm điều kiện cần đổi sang phương án khác. |
| **T1-02** | Giữ mốc thời gian T5-01 công bố. Chọn cách tra hoặc nội suy tư thế tại thời điểm LiDAR và khi nào loại mẫu. | Quy tắc áp dụng riêng cho ghép điểm, có ví dụ sát biên và cách xác lập giới hạn lệch thời gian. |
| **T1-03** | Đánh giá hai bộ công cụ đọc và ghép điểm, ví dụ Open3D và PCL, trên cùng định dạng đầu vào. | Bảng hỗ trợ định dạng, tài nguyên, khả năng cài đặt và đề xuất thư viện cho ba lượt quét đầu. |
| **T1-04** | Chọn lớp và phương pháp trích xuất theo tín hiệu thực có. Chỉ rõ cách tạo hình học khi đã có điểm ứng viên. | Mô tả thuật toán cơ sở, tham số cần thử, nguồn tham chiếu và phương án khi vạch bị che. |
| **T1-05** | Đầu giờ chiều xác nhận với T3-02 kiểu hình học, gốc, trục và đơn vị. Đối chiếu danh sách khóa T5-03 gửi cuối ngày. | Biên bản chọn định dạng và phương án dự phòng. Nếu chuyển sang đường phân làn, giữ mốc kiểm tra và cập nhật kiểu hình học cho N3. |

- [ ] **Chốt ngày 6 · T1-05** — Chốt đoạn dữ liệu, nguồn tư thế xe, cách ghép, lớp bản đồ, định dạng và phương án thay thế. Mỗi lựa chọn có bằng chứng từ tuần 1.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Thiết kế luồng xử lý và mẫu bản đồ

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Đặc tả đầu vào và đầu ra của bộ cung cấp tư thế xe, gồm cách xử lý đoạn quỹ đạo bị đứt. | Ví dụ chuỗi thời điểm, tư thế, trạng thái hợp lệ và mã nguyên nhân nếu thiếu. |
| **T1-02** | Vẽ luồng từ thời gian cảm biến qua phép biến đổi đến hệ bản đồ. Xác định điểm kiểm tra tại từng bước. | Sơ đồ có tên ma trận, chiều nhân, đơn vị và kết quả trung gian ở một điểm đã biết. |
| **T1-03** | Thiết kế thứ tự đọc, lọc, biến đổi, ghép và cắt vùng quan tâm. Nêu rõ bước nào có thể loại nhầm vạch. | Sơ đồ xử lý điểm, cấu hình ban đầu và số liệu cần ghi trước, sau từng bước. |
| **T1-04** | Viết giả mã chuyển điểm hoặc ảnh ứng viên thành đường hay đa giác. Xác định cách loại kết quả không đủ bằng chứng. | Giả mã có ví dụ nhận và loại, lớp đầu ra, đỉnh và nguồn quan sát. |
| **T1-05** | Sáng nay lập mẫu theo khóa ngày 6, dùng lại hình học ngày 4 và quy ước ngày 6. Sau khi nhận v0.2, xác nhận khóa rồi gửi T3-02 đầu giờ chiều. | Một mẫu đúng và một mẫu sai có chủ ý. Mở một phiếu bản đồ ghi mã mẫu, hệ trục, tỷ lệ, điểm mong đợi và phản ứng với hình học lỗi. |

- [ ] **Chốt ngày 7 · T1-02** — T3-02 đã nhận mẫu và phiếu hoặc ghi còn chờ. Nếu thiếu v0.2, gửi bản nháp đánh dấu phiên bản và xác nhận lại khi có khóa chính thức.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Thử ghép ba lượt quét và đối chiếu v0.2

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Đầu buổi lấy ba tư thế theo thời điểm quét của A trên v0.2. Gửi T1-03 chuỗi đã kiểm tra, sau đó vẽ quỹ đạo. | Ba mã khung và tư thế, hệ trục và đồ thị. Nếu thiếu dữ liệu, ghi mốc thiếu và dùng riêng chuỗi minh họa ngày 4. |
| **T1-02** | Thử phép đổi xuôi và ngược. Đối chiếu mốc tĩnh độc lập để tìm lỗi mà phép đổi ngược không phát hiện. | Bảng sai lệch của mốc kiểm chứng và một ca cố ý đảo chiều ma trận. |
| **T1-03** | Đưa ba tập điểm về cùng hệ bằng phép biến đổi đã thống nhất. So sánh trước và sau ghép ở một vùng tĩnh. | Hai hình nhìn từ trên xuống hoặc bảng tọa độ, kèm độ lệch của mốc tĩnh theo mét. |
| **T1-04** | Thử một bước phát hiện trên vùng đã chuẩn bị ngày 4. Nếu kịp, so với kết quả ghép thử của T1-03. | Ảnh hoặc bảng ứng viên tách riêng dữ liệu tay, tự động và giả lập. Ghi rõ nguồn nếu chưa có kết quả ghép. |
| **T1-05** | Nhận quan sát T3-02 trước trưa, đối chiếu hai ca trên phiếu ngày 7. Đầu giờ chiều gửi T5-03 kết quả đọc và liên kết phiếu. | Một phiếu có vị trí kỳ vọng, quan sát ở cùng tỷ lệ, xử lý mẫu sai và nguyên nhân sơ bộ. Lỗi hiển thị chuyển N3, lỗi hình học giữ tại N1. |

- [ ] **Chốt ngày 8 · T1-03** — Gom kết quả ghép thử và dẫn đến phiếu T1-05. Ghi việc cần thử lại sáng ngày 9, nhất là sai lệch chưa xác định do nguồn, phép biến đổi hay hiển thị.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Xây tiêu chí nghiệm thu và phương án giảm rủi ro

Sáng ngày 9, T1-05 đối chiếu T3-02 và T5-02. Nếu có bản sửa, chạy lại ca sai trên đúng mốc cũ và cập nhật phiếu bản đồ. Nếu chưa thể thử lại, ghi người xử lý và mốc tiếp theo. Buổi chiều chốt tiêu chí cho PoC.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Tách đánh giá quỹ đạo tự ước lượng khỏi kiểm tra tính liên tục khi dùng tư thế có sẵn. | Hai phép kiểm có nguồn đối chiếu. Nếu có quỹ đạo chuẩn, nêu cách căn chỉnh và tính sai số vị trí. |
| **T1-02** | Thiết kế ca đảo trục, sai đơn vị và lệch thời gian, xác định sai số cho phép dựa trên dữ liệu tham chiếu. | Bảng ba lỗi chủ ý, dấu hiệu phải phát hiện, ngưỡng có cơ sở hoặc bước cần làm để xác định ngưỡng. |
| **T1-03** | Đề xuất kiểm tra ít nhất ba lượt quét, số lượt bị loại và độ lệch tại mốc tĩnh sau ghép. | Phiếu so sánh trước, sau theo mét và cách xử lý khi vùng tĩnh quá ít hoặc có vật thể động. |
| **T1-04** | Chọn cách đối chiếu hình học với nhãn độc lập. Dùng độ chồng lấp cho vùng hoặc khoảng cách cho đường. | Ví dụ tính tay trên một cặp hình học, quy tắc ghép cặp và cách báo trường hợp không có nhãn. |
| **T1-05** | Chốt điều kiện đọc lại với T3-02. Đối chiếu mã, lớp, trục, đơn vị và tọa độ. Lập danh mục rủi ro từ kết quả ngày 8–9. | Phiếu ghi riêng sai số hình học theo mét và sai số hiển thị theo pixel. Mỗi rủi ro có người phụ trách và cách xử lý. |

- [ ] **Chốt ngày 9 · T1-04** — Mỗi phép đánh giá có đầu vào, cách tính, đơn vị, điều kiện đạt và người chịu trách nhiệm. Không suy ra độ chính xác thực địa từ điểm mô phỏng.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Review thiết kế HDMap và giao việc tuần 3

Dùng lại bằng chứng đã có, xác nhận phiên bản cho tuần 3 và ghi quyết định sau review. Nếu chưa họp, ghi người theo dõi và ngày xem lại các mục chờ mentor.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T1-01** | Tóm tắt lựa chọn định vị và chuẩn bị danh sách đoạn dữ liệu đầu tiên cho tuần 3. | Trang so sánh có nguồn, đoạn được chọn, cách lấy tư thế và nhánh dự phòng. |
| **T1-02** | Gửi T2-02 ví dụ số và giới hạn sử dụng phép chiếu. Liên kết đúng phiên bản đã kiểm tra. | Phụ lục hệ trục, thời gian, chiều ma trận và điểm cho phép tính lại. Ghi kết quả thực hay minh họa. |
| **T1-03** | Đóng gói hướng dẫn đọc lại ba lượt quét và hình hoặc bảng kiểm chứng. | Danh sách đầu vào, công cụ, thứ tự thao tác và kết quả quan sát kèm giới hạn. |
| **T1-04** | Trình bày mục tiêu trích xuất, tập đánh giá và điều kiện chấp nhận một đối tượng dự đoán. | Phiếu đánh giá lớp đã chọn và nhiệm vụ triển khai thuật toán cơ sở đầu tuần 3. |
| **T1-05** | Gửi T3-02 mẫu và phiếu bản đồ cuối. Xác nhận với T5-03 phiên bản sẽ dùng. Ghi phản hồi mentor và việc chờ quyết định. | Hồ sơ có liên kết minh chứng, người triển khai ghép, trích xuất, đọc lại và mốc thử tuần 3–4. |

- [ ] **Chốt ngày 10 · T1-05** — Hồ sơ có năm mục, minh họa một đường đi của dữ liệu và phân biệt rõ kết quả ghép, kết quả gán tay, kết quả trích xuất tự động.

<a id="ban-giao" name="ban-giao"></a>

## Hồ sơ bàn giao cuối ngày 10

| Nội dung | Người tổng hợp | Minh chứng cần có khi review |
| --- | --- | --- |
| Tổng hợp nghiên cứu | T1-01 | So sánh dùng tư thế xe có sẵn với SLAM, kèm nghiên cứu về hiệu chuẩn, ghép điểm và trích xuất một lớp (ngày 2–5). |
| Dữ liệu và công cụ | T1-03 | Nguồn, đoạn được chọn, thư viện đọc và xử lý điểm, định dạng đầu ra, chi phí tính toán và phương án thay thế (ngày 6). |
| Kiến trúc hoặc cách tiếp cận | T1-02 | Sơ đồ đồng bộ, biến đổi, ghép, trích xuất và xuất bản đồ cùng ví dụ một bản ghi (ngày 7–8). |
| Rủi ro và phương án dự phòng | T1-05 | Nguy cơ lệch thời gian, đảo trục, trôi quỹ đạo, nhiễu vật thể động và thiếu nhãn chuẩn, mỗi mục có cách phát hiện và xử lý (ngày 9). |
| Tiêu chí nghiệm thu PoC | T1-04 | Kế hoạch đánh giá quỹ đạo, độ khớp giữa lượt quét, độ đúng hình học và khả năng đọc lại kết quả (ngày 9). |

**Việc đầu tiên của tuần 3**  
T1-01 cung cấp chuỗi tư thế xe, T1-02 và T1-03 triển khai phép ghép ba lượt quét và so lại với ví dụ ngày 8, T1-04 dựng phương pháp trích xuất cơ sở, T1-05 đọc lại bản đồ mẫu cùng Nhóm 3.

**Kế hoạch liên quan** · [Nhóm 2](../3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md) · [Nhóm 3](../VAM%20Tool%20Development/task.md) · [Nhóm 4](../Scene%20Intelligence%20%26%20Retrieval/task.md) · [Nhóm 5](../Data%20Engineering%20%26%20Quality/task.md)

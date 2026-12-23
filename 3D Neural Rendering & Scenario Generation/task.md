# Nhóm 2 · 3D Neural Rendering & Scenario Generation

**Kế hoạch 10 ngày làm việc đầu tiên · 8 thành viên · Nghiên cứu và khảo sát kỹ thuật**

**Câu hỏi cần giải quyết**  
Với dữ liệu camera và tài nguyên thực tế, có thể tái dựng một đoạn đường, kiểm tra một góc nhìn giữ lại và mô tả cách thay đổi chuyển động của một người đi bộ đến mức nào?

**Phạm vi đề xuất cho PoC tuần 3–4**  
Ưu tiên một đoạn ngắn và một phương pháp tái dựng chính. Kiểm tra nền trước, sau đó theo dõi một người và đề xuất thay đổi thời điểm bước xuống đường. Nếu chưa thể kết xuất cảnh động, minh họa quỹ đạo trước và sau trên sơ đồ nhìn từ trên xuống, ghi rõ phần ảnh còn thiếu.

**Tuần 1** · [Ngày 1](#ngay-1) · [Ngày 2](#ngay-2) · [Ngày 3](#ngay-3) · [Ngày 4](#ngay-4) · [Ngày 5](#ngay-5)  
**Tuần 2** · [Ngày 6](#ngay-6) · [Ngày 7](#ngay-7) · [Ngày 8](#ngay-8) · [Ngày 9](#ngay-9) · [Ngày 10](#ngay-10) · [Hồ sơ bàn giao](#ban-giao)

## Phân công

Mỗi người giữ một mã trong cả hai tuần. Tìm mã của mình trong file để xem lần lượt 10 nhiệm vụ và đầu ra.

| Mã | Phụ trách | Trách nhiệm xuyên suốt |
| --- | --- | --- |
| T2-01 | Dữ liệu và tiền xử lý | Xác định đoạn phim, tách tập dựng cảnh và tập kiểm tra, phối hợp Nhóm 5. |
| T2-02 | Camera và tái dựng hình học | Kiểm tra tham số camera, tư thế, hệ trục và cách lấy vị trí camera nếu nguồn thiếu. |
| T2-03 | Tái dựng bằng NeRF | Khảo sát một hướng dùng trường bức xạ, yêu cầu cài đặt và cách thử tối thiểu. |
| T2-04 | Tái dựng bằng 3D Gaussian Splatting | Khảo sát một hướng dùng các phần tử Gaussian 3D, tài nguyên và kết xuất. |
| T2-05 | Tách nền và vật thể động | Xác định vùng cần loại khỏi nền, kiểm tra mặt nạ và các trường hợp che khuất. |
| T2-06 | Mô hình đối tượng chuyển động | Liên kết cùng một đối tượng theo thời gian và biểu diễn hình học trong hệ chung. |
| T2-07 | Quỹ đạo và kịch bản | Đặc tả một biến thể chuyển động, điều kiện hợp lệ và khả năng phát lại. |
| T2-08 | Tích hợp và đánh giá | Quản lý phép so sánh công bằng, tài nguyên, rủi ro, kế hoạch kiểm tra và review. |

**Đầu mối liên nhóm** — T2-01 nhận bản kê từ T5-03. T2-02 kiểm tra trục camera với T1-02. T2-07 và T4-01 thống nhất dấu hiệu bắt đầu qua đường trước khi thay đổi thời điểm chuyển động.

## Cách làm việc và bàn giao

- Mỗi người ghi kết quả vào mục của mình trong nhật ký nhóm và đính kèm minh chứng. Người chốt ngày kiểm tra đầu ra, ghi việc còn vướng, người xử lý và ngày kiểm tra lại rồi đánh dấu ô cuối ngày.
- Mốc tuần 2 của chương trình gồm tổng hợp nghiên cứu, lựa chọn dữ liệu và công cụ, phương án kỹ thuật, rủi ro và tiêu chí nghiệm thu. Các thử nghiệm nhỏ, chỉ tiêu, phân công và tình huống dưới đây là đề xuất để chuẩn bị cho PoC.
- Ưu tiên đoạn A có người qua vạch. Đoạn B có người chờ là tình huống đối chiếu và có thể thuộc cảnh khác. Đánh giá chất lượng ảnh trên góc nhìn thật được giữ lại của chính đoạn A.
- T2-02 dùng ví dụ của T1-02, T2-07 dùng định nghĩa của T4-01. T2-01 phân biệt mẫu kiểm tra ba thời điểm với tập ảnh để dựng và đánh giá cảnh.
- Theo [quy ước phối hợp](../README.md#phoi-hop), gửi yêu cầu sáng ngày 3. N5 giao v0.1 cuối ngày 4, chốt khóa cuối ngày 6 và giao v0.2 trước trưa ngày 7. Bốn đầu mối gửi phản hồi đầu giờ chiều ngày 5 và 8. Sáng ngày 9 dành cho thử lại nếu cần.
- Nếu thiếu GPU, trọng số hay dữ liệu đa góc nhìn, vẫn kiểm tra được cấu trúc đầu vào, phép chiếu và quỹ đạo giả lập. Tách số liệu đo tại chỗ khỏi thông số do tác giả công bố. Hai hướng NeRF và 3DGS là ứng viên để so sánh.

## Tuần 1 · Khảo sát bài toán và dữ liệu

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Xác định sản phẩm tối thiểu và tài nguyên

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Gửi T5-01 yêu cầu về ảnh, góc nhìn, thời gian, tư thế xe và nhãn người trong buổi sáng. | Phiếu nhu cầu tách trường để dựng nền và trường để sửa chuyển động. Ghi nguồn sơ bộ của T5-03 cuối ngày. |
| **T2-02** | Phác họa cách lấy vị trí camera từ tư thế xe và hiệu chuẩn, hoặc ước lượng từ ảnh khi thiếu. | Sơ đồ hai nguồn tư thế, đầu vào tối thiểu và rủi ro tỷ lệ không xác định. |
| **T2-03** | Đọc tài liệu nền tảng về NeRF. Xác định vai trò của tia nhìn, tư thế camera và ảnh quan sát. | Tóm tắt có nguồn và sơ đồ từ một điểm ảnh đến màu dự đoán. |
| **T2-04** | Khảo sát quy trình dựng cảnh bằng Gaussian 3D và thông tin cần để khởi tạo. | Sơ đồ từ ảnh và điểm ban đầu đến ảnh kết xuất, nêu bước phải dùng tài nguyên tính toán lớn. |
| **T2-05** | Phân biệt nền tĩnh, vật thể có thể chuyển động và vật thể đang di chuyển trong đoạn mẫu. | Một khung chú thích hoặc hình phác thảo có ba nhóm vùng và trường hợp chưa chắc chắn. |
| **T2-06** | Xác định phải biết gì để theo cùng một người qua nhiều khung hình. | Danh sách mã đối tượng, thời điểm, vị trí, kích thước, hệ trục, độ tin cậy và trạng thái che khuất. |
| **T2-07** | Viết câu chuyện gốc và biến thể người đi bộ bắt đầu qua đường muộn hơn. | Hai kịch bản cùng bối cảnh, chỉ rõ đại lượng thay đổi và những thành phần phải giữ nguyên. |
| **T2-08** | Kiểm kê GPU, VRAM, bộ nhớ máy, dung lượng, thời gian dùng máy và quyền cài đặt. | Bảng tài nguyên thực tế hoặc trạng thái chờ, danh sách ưu tiên và người gỡ từng vướng mắc. |

- [ ] **Chốt ngày 1 · T2-08** — Ghi rõ ba mức minh chứng gồm cảnh tĩnh, quỹ đạo động và ảnh đã chỉnh. Chốt mức ưu tiên cho tuần 3–4 và các quyền truy cập cần có.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Nghiên cứu camera, đầu vào và điều kiện chạy

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Từ danh mục của T5-03, đối chiếu nguồn chính và dự phòng theo số góc nhìn, độ phủ thời gian, tư thế và nhãn. | Bảng mức đáp ứng cho dựng nền, chỉnh chuyển động và đánh giá ảnh. Dẫn lại trạng thái quyền đọc do N5 quản lý. |
| **T2-02** | Buổi chiều dùng điểm và thông số T1-02 gửi, đổi sang quy ước camera của hai công cụ ứng viên. | Tọa độ pixel, hướng nhìn và chiều ma trận trả T1-02. Ghi rõ số liệu minh họa hay nguồn thật. |
| **T2-03** | Chọn một triển khai NeRF để đọc hướng dẫn và cấu hình ví dụ. Xác định phần phụ thuộc phần cứng. | Phiếu nguồn, phiên bản tham khảo, yêu cầu môi trường, dữ liệu mẫu và cách chạy thử ngắn. |
| **T2-04** | Chọn một triển khai 3DGS để kiểm tra yêu cầu trình biên dịch, bộ nhớ và dữ liệu khởi tạo. | Phiếu tương ứng với NeRF, ghi thành phần có thể chặn cài đặt và cách kiểm tra trước khi chạy. |
| **T2-05** | So sánh mặt nạ từ nhãn sẵn có, vùng hộp bao và mô hình phân đoạn. | Bảng độ chi tiết, công sức, nguy cơ che mất nền và ví dụ cho một khung. |
| **T2-06** | Phân biệt hộp bao 2D, vị trí 3D và quỹ đạo theo thời gian. Xác định loại thông tin thật sự có. | Bảng một người ở ba thời điểm với trường đã biết, chưa biết và nguồn ước lượng. |
| **T2-07** | Dùng định nghĩa của T4-01 để đánh dấu mốc xuất phát, đi qua vạch và kết thúc trên ví dụ. | Dòng thời gian phản hồi cho T4-01, chỉ ra mốc nào có thể dịch và đoạn bị che khuất phải để ngỏ. |
| **T2-08** | Ấn định cách so sánh trên cùng một cảnh, kích thước ảnh và ngân sách chạy thử. | Mẫu ghi phiên bản, thiết bị, số ảnh, thời gian, bộ nhớ và trạng thái chạy được hay bị chặn. |

- [ ] **Chốt ngày 2 · T2-02** — Có ví dụ về một camera, một người qua nhiều khung và bảng điều kiện chạy của hai họ phương pháp. Phân biệt thông số ước tính và đã đo.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Xác định dữ liệu cần chia sẻ và cách so sánh

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Sáng nay dùng ví dụ ngày 2 để tra ảnh, gửi T5-01 trường cần cho nền và chuyển động. Cuối ngày đối chiếu với mẫu A của N5. | Bảng ba thời điểm có khóa ảnh, kênh, tư thế và hiệu chuẩn. Ghi riêng nguồn nhãn, mã người hoặc mặt nạ cần bổ sung tại N2. |
| **T2-02** | Xác định có đủ tư thế và góc nhìn để tái dựng hay cần ước lượng bổ sung từ các điểm ảnh tương ứng. | Cây quyết định dùng tư thế cho sẵn, ước lượng từ ảnh hoặc đổi đoạn dữ liệu. |
| **T2-03** | Tìm một công trình ứng dụng trường bức xạ vào cảnh đường phố. Đọc cách xử lý nền và chuyển động. | Phiếu nghiên cứu có nguồn, giả định đầu vào, phần tái sử dụng và một giới hạn liên quan đoạn A. |
| **T2-04** | Tìm một công trình Gaussian cho cảnh đường phố có đối tượng động. Tách phần dựng nền và mô hình vật thể. | Phiếu nghiên cứu cùng tiêu chí, nêu rõ thông tin quỹ đạo hoặc nhãn phải bổ sung. |
| **T2-05** | Xác định quy ước mặt nạ cho từng ảnh, kích thước, giá trị giữ hoặc loại và trường hợp không có nhãn. | Một mặt nạ minh họa kèm ảnh gốc hoặc sơ đồ và quy ước đọc giá trị. |
| **T2-06** | Đặc tả liên kết mã người với vị trí khi đổi camera hoặc mất quan sát. Tạo ba mốc đầy đủ trên cùng hệ trục, sau đó bỏ một mốc trên bản sao. | Chuỗi minh họa đủ ba vị trí và biến thể khuyết, cờ quan sát và quy tắc giữ hoặc ngắt đoạn. Dùng chuỗi đủ để thử chỉnh thời điểm. |
| **T2-07** | Mô tả phép dịch mốc bắt đầu, ràng buộc giữ người đứng chờ trước khi di chuyển và cách kết thúc đoạn. | Bảng thời điểm trước, sau và cách xử lý nếu chuyển động mới vượt thời lượng cảnh. |
| **T2-08** | Đặt quy tắc tách tập ảnh dùng dựng cảnh với ảnh dùng đánh giá. Chọn phép so sánh khi không có ảnh chuẩn sau chỉnh sửa. | Hai phiếu đo riêng cho hình ảnh gốc và tính hợp lý của kịch bản mới. |

- [ ] **Chốt ngày 3 · T2-01** — Chuyển cho Nhóm 5 yêu cầu trường theo thứ tự ưu tiên, trong đó tách dữ liệu cần cho dựng nền khỏi dữ liệu cần để chỉnh chuyển động.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Thử khả năng đọc dữ liệu và khởi tạo công cụ

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Kiểm tra ba thời điểm của A. Nếu có đủ góc nhìn, tách ảnh dựng cảnh và ảnh giữ lại từ cùng đoạn. Tránh dùng trùng ảnh. | Danh sách ba khung để kiểm tra kết nối. Ghi riêng hai tập ảnh có mã và nguồn, hoặc cờ thiếu dữ liệu đánh giá nếu chỉ có ví dụ nhỏ. |
| **T2-02** | Tính thử vị trí camera cho hai thời điểm và kiểm tra sau khi giảm kích thước ảnh. | Hai tư thế camera, thông số tiêu cự và tâm ảnh sau khi đổi kích thước, cùng một điểm chiếu kiểm chứng. |
| **T2-03** | Thử đọc cấu hình, nạp một ảnh hoặc khởi tạo ví dụ NeRF trong môi trường được phép. | Nhật ký lệnh, phiên bản, kết quả đến bước cuối chạy được và dấu hiệu cần đổi cấu hình. |
| **T2-04** | Thử đọc cấu hình, nạp dữ liệu khởi tạo hoặc mở ví dụ 3DGS với cùng giới hạn tài nguyên. | Nhật ký tương ứng, đánh dấu thư viện, trình biên dịch hoặc bộ nhớ còn thiếu. |
| **T2-05** | Tạo ba mặt nạ thô cho cùng ba khung thử của A. Kiểm tra kích thước và cách xử lý khung bị che. | Ba ảnh phủ mặt nạ hoặc ba lưới minh họa, có mã khung, kích thước và quy ước giữ hoặc loại. Lưu cho ngày 8. |
| **T2-06** | Theo cùng một người ở ba mốc A. Dùng tọa độ ảnh nếu thiếu chiều sâu. Gửi T2-07 chuỗi thử trước trưa hoặc dùng chuỗi minh họa ngày 3. | Bảng ba vị trí với mã người, đơn vị, hệ trục và cờ quan sát hay giả lập. Ghi nơi cần thêm nhãn. |
| **T2-07** | Dịch thời điểm xuất phát trên một chuỗi tọa độ mẫu và phác quỹ đạo hai trạng thái. | Bảng vị trí trước và sau, có thời điểm đứng chờ và khoảng thay đổi duy nhất. |
| **T2-08** | So sánh hai biên bản thử công cụ trên cùng điều kiện. Ghi rõ các trường hợp mới kiểm tra cấu hình. | Bảng tình trạng từng bước, bằng chứng, chi phí quan sát được và giới hạn của kết luận. |

- [ ] **Chốt ngày 4 · T2-08** — Tổng hợp kết quả kiểm tra môi trường của hai ứng viên. Mỗi lỗi có bước tái hiện, người phụ trách và cách tiếp tục khi thiếu GPU.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Tổng hợp nghiên cứu và đối chiếu v0.1

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Tra ảnh của v0.1, đối chiếu với mã khung ngày 4. Đầu giờ chiều gửi T5-03 trạng thái đọc, thời điểm và trường còn thiếu. | Phiếu nêu riêng lỗi nguồn, nhãn cần bổ sung tại N2 và phần thử chưa chạy vì thiếu tài nguyên. |
| **T2-02** | Đọc hiệu chuẩn từ v0.1 và so sánh chiều trục với ví dụ ngày 2. Đánh dấu thông tin biến dạng ống kính nếu cần. | Bảng trường camera khớp, cần đổi hoặc chưa có, kèm cách kiểm tra bằng điểm chiếu. |
| **T2-03** | Tóm tắt bằng chứng về chất lượng, chi phí và khả năng sử dụng NeRF cho đoạn đã chọn. | Một trang tổng hợp phân biệt số liệu của tác giả, kết quả chạy thử và điều còn chưa biết. |
| **T2-04** | Tóm tắt bằng chứng tương ứng cho 3DGS và điều kiện cần để chạy được cảnh động. | Một trang cùng cách trình bày và danh sách điểm chưa thể so sánh trực tiếp. |
| **T2-05** | Kiểm tra ba mặt nạ nháp ngày 4 có khớp khóa ảnh, kích thước và kênh của v0.1 hay không. Ghi nơi cần tạo bổ sung. | Bảng liên kết nguồn ảnh → mặt nạ của N2, số khung cần chỉnh thủ công và nguyên nhân. |
| **T2-06** | Nối chuỗi vị trí ngày 4 với ảnh và tư thế của v0.1. Nếu nguồn thiếu mã theo dõi, đánh dấu mã tạm của N2. | Bảng mã người → khung → tư thế, nguồn mã và vị trí cần kiểm tra. Tách lỗi liên kết khỏi thiếu nhãn tùy chọn. |
| **T2-07** | Sau khi nhận quy tắc của T4-01 đầu giờ chiều, đối chiếu thời điểm xuất phát của người trong A với ví dụ ngày 4. | Một tình huống gốc, một biến thể và một ca chưa rõ. Ghi mốc được phép dịch để xác nhận ngày 6. |
| **T2-08** | Gộp tài liệu và nhật ký chạy thử theo cùng tiêu chí. Ghi điều kiện loại sớm phương án không khả thi. | Tóm tắt tuần 1 có nguồn, bảng so sánh và danh sách câu hỏi cần quyết định ngày 6. |

- [ ] **Chốt ngày 5 · T2-08** — Gửi Nhóm 5 các thiếu hụt làm gián đoạn đọc cảnh. Có bảng so sánh nêu được vì sao một phương pháp cần thêm tư thế, nhãn hoặc tài nguyên.

## Tuần 2 · Chọn giải pháp và chuẩn bị thử nghiệm

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn một hướng dựng cảnh chính

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Xác nhận ba mốc A với T5-03. Chọn tập ảnh đủ góc nhìn cho dựng cảnh và khóa danh sách ảnh giữ riêng trong cùng đoạn. | Danh sách khóa mẫu chung và danh sách ảnh riêng. Nếu đổi đoạn, ghi lại nguồn, chia lại ảnh và đánh dấu phần chưa thể đánh giá. |
| **T2-02** | Chuẩn bị ánh xạ tư thế cho hai phương án. Sau khi T2-08 chọn hướng chính, giữ lại quy ước áp dụng cho công cụ đó. | Bảng phép đổi trục, đơn vị và ví dụ số. Ghi điểm cần tính lại nếu thay nguồn hoặc thay cách đổi kích thước ảnh. |
| **T2-03** | Đề xuất cấu hình NeRF tối thiểu có thể thử trong khoảng thời gian cấp máy. Nêu tín hiệu nên dừng. | Cấu hình tham khảo có độ phân giải, số ảnh, ngân sách chạy và căn cứ lựa chọn. |
| **T2-04** | Đề xuất cấu hình 3DGS tương ứng, gồm tập điểm ban đầu và cách giảm nhu cầu bộ nhớ. | Cấu hình tham khảo và thứ tự thu nhỏ đầu vào khi vượt ngân sách. |
| **T2-05** | Chọn nguồn mặt nạ và cách lưu cho từng khung. Dự trù cách làm nếu không có mô hình phân đoạn. | Quy tắc xử lý ảnh có người, không có người, che khuất và thiếu mặt nạ. |
| **T2-06** | Chọn cách biểu diễn một người dựa trên độ sâu, nhãn và số lần quan sát được. | Ví dụ có mã, hệ trục, thời gian, hướng nếu có và giới hạn khi chỉ có quan sát 2D. |
| **T2-07** | Đầu giờ chiều xác nhận với T4-01 sự kiện và thời điểm gốc đã ghi ngày 5. Chọn độ trễ và điều kiện từ chối biến thể. | Mốc gốc, mã người, độ trễ, đơn vị và biên thời gian. Với tình huống chưa rõ chỉ dùng quỹ đạo giả lập. |
| **T2-08** | Sau khi nhận hai cấu hình và nhật ký ngày 4, chọn phương pháp chính và dự phòng. Chốt vai trò tuần 2 cho cả hai người. | Biên bản có căn cứ lựa chọn. T2-03 phụ trách nạp dữ liệu và dựng thử, T2-04 đo tài nguyên và kiểm tra kết xuất trên cùng lần chạy. |

- [ ] **Chốt ngày 6 · T2-08** — Chốt nguồn dữ liệu, công cụ, quy mô thử và giới hạn phần cứng. Nếu cả hai hướng bị chặn, ghi rõ phép kiểm tra thay thế và mốc xem lại.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Ghép thiết kế dựng nền và chỉnh chuyển động

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Lập cấu hình chuyển đổi từ danh sách khóa ngày 6. Sau khi nhận v0.2, đối chiếu ba mốc, tư thế, kênh và phiên bản nguồn rồi chuyển cho nhóm. | Danh sách ba ảnh thử và liên kết tới mặt nạ, mã người, hiệu chuẩn và ảnh giữ riêng. Báo ngay cho T2-02, T2-05, T2-06 nếu đổi mẫu. |
| **T2-02** | Vẽ luồng từ camera đến ảnh kết xuất. So khóa, kích thước và tư thế v0.2 với ví dụ ngày 4. Nếu đổi nguồn, tính lại điểm chuẩn trước khi thử. | Sơ đồ và cặp giá trị pixel dự kiến tại hai thời điểm có cùng nguồn, trục và kích thước với phép thử ngày 8. |
| **T2-03** | Mô tả quy trình khởi tạo và dựng nền của hướng được chọn, ghi các tham số cần lưu để chạy lại. | Danh sách bước, phiên bản, cấu hình và đầu ra trung gian cần giữ. |
| **T2-04** | Đặc tả cách nạp kết quả dựng cảnh và kết xuất một góc nhìn định trước. Rà lại cấu hình T2-03. | Ví dụ yêu cầu kết xuất gồm tư thế, kích thước, đầu ra mong đợi và cách ghi lỗi tài nguyên. |
| **T2-05** | Khớp ba mặt nạ ngày 4 với ba khung T2-01 xác nhận. Nếu mẫu thay đổi, tạo lại mặt nạ thô hoặc đánh dấu thiếu. | Ba cặp khóa ảnh và mặt nạ có trạng thái sẵn sàng hoặc còn thiếu, cùng vị trí áp dụng trong sơ đồ xử lý. |
| **T2-06** | Khớp mã người và chuỗi ngày 4 với ba thời điểm mới. Xác định trạng thái có thể trả tại từng mốc và chuyển T2-07. | Một chuỗi cùng mã có hệ trục, thời gian, cờ quan sát. Nếu đổi nguồn, dùng chuỗi cập nhật hoặc tách ví dụ giả lập. |
| **T2-07** | Dùng mốc đã thống nhất với T4-01 và chuỗi T2-06 để mô tả cách tạo biến thể. Không suy ra chuyển động 3D từ hộp ảnh đơn lẻ. | Hai bản ghi riêng cho kịch bản gốc và bản chỉnh, có mã nguồn, người, phiên bản, độ trễ và cờ giả lập nếu cần. |
| **T2-08** | Đặt các điểm lưu bằng chứng về dữ liệu, chi phí, hình ảnh và chuyển động trong sơ đồ. | Danh sách phép đo kèm người thu thập, lúc đo và tệp kết quả dự kiến. |

- [ ] **Chốt ngày 7 · T2-02** — Lần theo một ảnh và một người qua sơ đồ. Từng bước có định dạng đầu vào, đầu ra, người phụ trách và cách xử lý khi thiếu dữ liệu.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Thử một chuỗi ngắn với v0.2

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Đầu buổi thử nạp danh sách đã chuẩn bị ngày 7, kiểm tra ba ảnh và tập giữ riêng. Đầu giờ chiều gửi T5-03 tình trạng đọc v0.2. | Phiếu về khóa, tệp và tư thế. Báo riêng trường hợp dữ liệu chưa đủ, ảnh trùng hoặc công cụ chưa chạy được. |
| **T2-02** | Chiếu điểm qua hai thời điểm và đối chiếu với giá trị đã kiểm tra lại ngày 7. Chỉ so trên cùng camera, tư thế và kích thước ảnh. | Bảng pixel dự kiến và tính được, độ lệch, mã nguồn và nguyên nhân có thể gây đảo trục. |
| **T2-03** | Thử nạp đoạn ngắn vào công cụ chính. Nếu bị chặn, xác minh cấu hình và lưu lỗi đầu tiên. | Nhật ký lệnh, số ảnh đọc được, phiên bản và bước cần gỡ trước khi huấn luyện. |
| **T2-04** | Đo thời gian và bộ nhớ ngay trong lần chạy của T2-03. Chỉ thử kết xuất nếu đã có mô hình tương thích và còn thời gian. | Phiếu đo có cấu hình, bước đã chạy và phần chưa đo. Nếu dùng mô hình minh họa, tách kết quả khỏi phép thử dữ liệu A. |
| **T2-05** | Dùng ba cặp ảnh và mặt nạ ngày 7. Kiểm tra khớp biên và kích thước sau xử lý. Nếu thiếu mặt nạ, thử riêng trên lưới minh họa. | Kết quả từng cặp theo mã khung, điểm bỏ sót hoặc trạng thái chờ, cùng đề xuất điều chỉnh. |
| **T2-06** | Kiểm tra mã người, thời gian và hệ trục của ba vị trí. Cố ý bỏ một quan sát để xem cách xử lý. | Bảng chuỗi nguyên vẹn và chuỗi khuyết kèm trạng thái trả về mong đợi, thực tế hoặc kiểm tra tay. |
| **T2-07** | Áp dụng độ trễ lên chuỗi mẫu, tính lại dịch chuyển theo thời gian và kiểm tra biên đoạn. | Đồ thị hoặc bảng trước và sau, một biến thể hợp lệ và một biến thể bị loại có lý do. |
| **T2-08** | Gộp bằng chứng, xác định phần kiểm chứng được và phần cần phần cứng hoặc dữ liệu bổ sung. | Ma trận từng bước với trạng thái đã chạy, kiểm tra tay hoặc bị chặn và liên kết minh chứng. |

- [ ] **Chốt ngày 8 · T2-08** — T2-01 đã gửi tình trạng đọc. T2-08 ghi bằng chứng tới bước cuối làm được, tách ảnh thật, mô phỏng, kết xuất và bước thiếu tài nguyên. Hẹn thử lại nếu có cách gỡ.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Đặt tiêu chí cho ảnh, tài nguyên và chuyển động

Sáng ngày 9, T2-01 đối chiếu với T5-02 và thử lại bước đọc bị chặn nếu có bản sửa. Ghi rõ bước chưa thể thử do GPU, dữ liệu hoặc công cụ. Nếu chưa thể thử lại, ghi người xử lý và mốc tiếp theo. Buổi chiều chốt tiêu chí cho PoC.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Thiết kế phép kiểm tra tách ảnh tham chiếu khỏi ảnh dùng dựng cảnh và kiểm tra kích thước ảnh. | Ca đạt khi hai tập không trùng mã ảnh và mọi ảnh đánh giá có cặp ảnh, tư thế tương ứng. |
| **T2-02** | Tạo ca sai chiều trục và sai tiêu cự. Xác định cách đặt ngưỡng lệch pixel dựa vào độ phân giải và sai số nhãn. | Bộ điểm kiểm chứng, công thức tính lệch và tín hiệu dừng khi sai quy ước camera. |
| **T2-03** | Chọn chỉ số chất lượng ảnh, ví dụ PSNR hoặc SSIM, trên góc gốc giữ riêng. Làm rõ vùng ảnh và dải giá trị. | Phiếu cách ghép cặp, vùng tính điểm, cách tổng hợp theo ảnh và mốc so sánh dự kiến. |
| **T2-04** | Đặt phép đo thời gian nạp, thời gian kết xuất một khung và bộ nhớ đỉnh trên cùng cấu hình. | Bảng đơn vị, thiết bị, số lần đo, giới hạn máy và cách giảm tải nếu vượt mức. |
| **T2-05** | Xây dựng quy tắc xem vùng viền đối tượng, bóng mờ và phần nền lộ ra sau chỉnh sửa. | Phiếu chấm có ví dụ chấp nhận, cần xem lại, bị lỗi và cách kiểm tra chéo. |
| **T2-06** | Thiết kế các ca mất dấu, trùng mã và nhảy vị trí. Xác định khi nào phải bỏ đoạn hoặc gắn cờ. | Bộ ba ca lỗi, hành vi mong đợi và người kiểm tra quỹ đạo. |
| **T2-07** | Đối chiếu mốc và người được chỉnh với T4-01. Xác định điều kiện đạt cho độ trễ, tính liên tục và giới hạn thời gian. | Sổ rủi ro và ca kiểm tra chỉ người được chọn thay đổi. Giữ các đối tượng còn lại, xác định cách quay về bản gốc. |
| **T2-08** | Phân tách ba mức nghiệm thu cho dựng nền, chỉnh quỹ đạo và ảnh sau chỉnh sửa. Ghi rõ cách đánh giá khi không có ảnh thật đối chiếu. | Ma trận đạt, chưa đạt hoặc chưa đủ bằng chứng, có người chấm từng mức và ngưỡng cần mentor xác nhận. |

- [ ] **Chốt ngày 9 · T2-08** — Mỗi tiêu chí ghi rõ dữ liệu, cách tính, đơn vị và điều kiện đạt. Mọi số liệu chưa đo có kế hoạch xác lập ở tuần 3.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Review khả năng tái dựng và kịch bản

Dùng lại bằng chứng đã có, xác nhận phiên bản cho tuần 3 và ghi quyết định sau review. Nếu chưa họp, ghi người theo dõi và ngày xem lại các mục chờ mentor.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T2-01** | Xác nhận với T5-03 phiên bản mẫu chung. Liệt kê riêng tập dựng và tập ảnh giữ lại, đánh dấu tình trạng quyền truy cập. | Phụ lục nguồn và công cụ có cách tìm đúng đoạn, giới hạn mẫu chung và việc cần làm trước khi chạy. |
| **T2-02** | Nhận ví dụ cuối từ T1-02, đối chiếu với trục của công cụ đã chọn. Minh họa một điểm 3D trên ảnh gốc và ảnh đích. | Sơ đồ và ví dụ số có chiều sâu hoặc tọa độ 3D đã biết để kiểm tra phép chiếu. |
| **T2-03** | Tóm tắt cách chạy hướng chính từ môi trường trống, ghi phụ thuộc nào đã thử và điểm còn vướng. | Hướng dẫn khởi tạo có lệnh dự kiến, đầu ra cần quan sát và bước đầu tiên của tuần 3. |
| **T2-04** | Kiểm tra chéo hướng dẫn trên cấu hình hiện có và lập kế hoạch đo chi phí khi có máy. | Biên bản tái kiểm tra, cấu hình nhẹ hơn và bảng đo còn trống cho các bước chưa chạy. |
| **T2-05** | Đưa một ví dụ mặt nạ tốt và một trường hợp khó vào hồ sơ. | Trang minh họa ảnh hưởng của mặt nạ và công việc xử lý nền ưu tiên. |
| **T2-06** | Trình bày một chuỗi chuyển động có mã nhất quán, chỉ ra giới hạn của dữ liệu vị trí đang có. | Ví dụ đầu vào cho bộ chỉnh quỹ đạo, cờ thiếu quan sát và tiêu chí chuyển sang dữ liệu thay thế. |
| **T2-07** | Gửi T4-01 cặp kịch bản và đối chiếu thời điểm với quy tắc sự kiện đã kiểm tra. Đính kèm liên kết ca kiểm tra. | Bảng gốc và biến thể, mã người, độ trễ, phiên bản, cách phát lại và rủi ro còn lại. |
| **T2-08** | Tổng hợp so sánh nghiên cứu, kế hoạch đo và phân công cho tuần 3–4. Ghi lại kết luận review. | Mục lục minh chứng, quyết định cần xác nhận, việc ưu tiên theo năng lực máy và người thực hiện. |

- [ ] **Chốt ngày 10 · T2-08** — Trình bày năm mục hồ sơ, một minh họa chuyển động và quyết định phạm vi. Ghi lại nguồn lực cần bổ sung, người phụ trách và thứ tự triển khai tuần 3.

<a id="ban-giao" name="ban-giao"></a>

## Hồ sơ bàn giao cuối ngày 10

| Nội dung | Người tổng hợp | Minh chứng cần có khi review |
| --- | --- | --- |
| Tổng hợp nghiên cứu | T2-08 | Tóm tắt nguồn nghiên cứu, khác biệt giữa hai cách dựng cảnh, cách xử lý nền tĩnh, người chuyển động và giới hạn của từng hướng (ngày 1–5). |
| Dữ liệu và công cụ | T2-01 | Đoạn cảnh, danh sách góc nhìn giữ lại, cấu hình máy, công cụ chính, phương án dự phòng và điều kiện đổi hướng (ngày 4–6). |
| Kiến trúc hoặc cách tiếp cận | T2-02 | Sơ đồ từ ảnh, tư thế, mặt nạ, quỹ đạo đến kết xuất và một cặp kịch bản gốc, chỉnh sửa (ngày 7–8). |
| Rủi ro và phương án dự phòng | T2-07 | Rủi ro thiếu bộ nhớ, sai quy ước camera, bóng mờ, mất dấu người và chuyển động đứt quãng kèm phương án thu hẹp (ngày 9). |
| Tiêu chí nghiệm thu PoC | T2-08 | Bộ phép thử tách riêng chất lượng ảnh thật giữ lại, chi phí chạy và tính hợp lệ của kịch bản đã chỉnh (ngày 9). |

**Việc đầu tiên của tuần 3**  
T2-01 và T2-02 chuẩn bị đoạn đầu vào. T2-03 vận hành công cụ đã chọn và T2-04 đo tài nguyên trên cùng lần chạy. T2-05 đến T2-07 dựng ca chuyển động tối thiểu. T2-08 lưu cấu hình và kết quả.

**Kế hoạch liên quan** · [Nhóm 1](../HDMap%20Generation/task.md) · [Nhóm 3](../VAM%20Tool%20Development/task.md) · [Nhóm 4](../Scene%20Intelligence%20%26%20Retrieval/task.md) · [Nhóm 5](../Data%20Engineering%20%26%20Quality/task.md)

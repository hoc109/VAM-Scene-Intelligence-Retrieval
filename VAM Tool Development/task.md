# Nhóm 3 · VAM Tool Development

**Kế hoạch 10 ngày làm việc đầu tiên · 6 thành viên · Nghiên cứu và khảo sát kỹ thuật**

**Câu hỏi cần giải quyết**  
Người gán nhãn có thể mở đúng khung từ một kết quả tìm kiếm, xem dữ liệu đi kèm, tạo nhãn và mở lại đúng phiên bản để người khác duyệt bằng cách nào?

**Phạm vi đề xuất cho PoC tuần 3–4**  
Ưu tiên luồng chọn cảnh → mở ảnh → vẽ một hộp người đi bộ → lưu → mở lại → duyệt. Kiểm tra riêng khả năng hiển thị điểm 3D, lớp bản đồ và tình huống hai người cùng sửa. Chỉ mở rộng sang biên tập hộp 3D sau khi luồng chính khả thi.

**Tuần 1** · [Ngày 1](#ngay-1) · [Ngày 2](#ngay-2) · [Ngày 3](#ngay-3) · [Ngày 4](#ngay-4) · [Ngày 5](#ngay-5)  
**Tuần 2** · [Ngày 6](#ngay-6) · [Ngày 7](#ngay-7) · [Ngày 8](#ngay-8) · [Ngày 9](#ngay-9) · [Ngày 10](#ngay-10) · [Hồ sơ bàn giao](#ban-giao)

## Phân công

Mỗi người giữ một mã trong cả hai tuần. Tìm mã của mình trong file để xem lần lượt 10 nhiệm vụ và đầu ra.

| Mã | Phụ trách | Trách nhiệm xuyên suốt |
| --- | --- | --- |
| T3-01 | Giao diện và trải nghiệm người dùng | Làm rõ luồng của người gán nhãn và người duyệt, phác thảo màn hình, điều hướng và trạng thái lỗi. |
| T3-02 | Hiển thị 2D và 3D | Đồng bộ ảnh, đám mây điểm và bản đồ. Kiểm tra đúng khung, trục, tỷ lệ và hiệu năng. |
| T3-03 | Trình gán nhãn | Định nghĩa nhãn, công cụ chỉnh sửa, quy tắc kiểm tra và cách bảo toàn tọa độ khi lưu. |
| T3-04 | Dịch vụ và API | Đặc tả yêu cầu, phản hồi, truy vấn cảnh, đọc và ghi nhãn, xử lý lỗi và mở kết quả tìm kiếm. |
| T3-05 | Lưu trữ và nhiều người dùng | Thiết kế mô hình dữ liệu, phân quyền, phiên bản nhãn và ngăn ghi đè khi hai người cùng sửa. |
| T3-06 | Tích hợp và kiểm thử | So sánh phương án phát triển, mô tả môi trường chạy, kiểm thử theo luồng và điều phối review. |

**Đầu mối liên nhóm** — T3-02 đối chiếu điểm mốc với T1-05. T3-04 và T4-03 kiểm tra khung đích của truy vấn. T3-06 tổng hợp phản hồi về bản kê cho T5-03.

## Cách làm việc và bàn giao

- Mỗi người ghi kết quả vào mục của mình trong nhật ký nhóm và đính kèm minh chứng. Người chốt ngày kiểm tra đầu ra, ghi việc còn vướng, người xử lý và ngày kiểm tra lại rồi đánh dấu ô cuối ngày.
- Mốc tuần 2 của chương trình gồm tổng hợp nghiên cứu, lựa chọn dữ liệu và công cụ, phương án kỹ thuật, rủi ro và tiêu chí nghiệm thu. Các thử nghiệm nhỏ, chỉ tiêu, phân công và tình huống dưới đây là đề xuất để chuẩn bị cho PoC.
- Dùng một ảnh có người gần vạch và một đoạn ngắn có mã khung, thời điểm và kích thước ảnh. Lưu hộp 2D trên ảnh gốc. Nhãn sự kiện của Nhóm 4 gắn với khoảng thời gian.
- T3-02 nhận hình học từ T1-05 ngày 4 và 7. T3-04 nhận cấu trúc kết quả từ T4-03 ngày 3 và mẫu v0.2 ngày 7. Ghi quan sát vào phiếu của từng bên.
- Theo [quy ước phối hợp](../README.md#phoi-hop), gửi yêu cầu sáng ngày 3. N5 giao v0.1 cuối ngày 4, chốt khóa cuối ngày 6 và giao v0.2 trước trưa ngày 7. Bốn đầu mối gửi phản hồi đầu giờ chiều ngày 5 và 8. Sáng ngày 9 dành cho thử lại nếu cần.
- Nếu chưa có backend, dùng phản hồi API mẫu và bản phác thảo. Khi thiếu LiDAR, thử một đám mây điểm giả lập có mốc biết trước. Phân biệt thử giao diện, kiểm tra trên giấy và thử có lưu trữ thật.

## Tuần 1 · Khảo sát bài toán và dữ liệu

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Chốt người dùng và thao tác cốt lõi

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Mô tả từ lúc chọn một cảnh đến lúc người duyệt nhận nhãn. Hỏi Nhóm 4 về đường mở cảnh từ truy vấn. | Hai sơ đồ thao tác có mục tiêu, điểm bắt đầu, kết thúc và trạng thái nhãn của từng vai trò. |
| **T3-02** | Hỏi Nhóm 1 và 5 về dữ liệu ảnh, LiDAR, lớp bản đồ và hệ tọa độ có thể hiển thị. | Bảng mỗi lớp hiển thị, nguồn, mã liên kết, đơn vị và dữ liệu còn thiếu. |
| **T3-03** | Chọn một tác vụ gán nhãn đơn giản với hộp người đi bộ. Phân biệt nhãn trên một ảnh với nhãn kéo dài nhiều khung. | Ví dụ hộp trên ảnh và danh sách thao tác tạo, chọn, di chuyển, sửa, xóa và hoàn tác. |
| **T3-04** | Từ luồng thao tác, liệt kê những lần cần lấy danh sách, tải ảnh, đọc nhãn, lưu hoặc gửi duyệt. | Bảng thao tác giao diện → yêu cầu dịch vụ → dữ liệu phản hồi tối thiểu. |
| **T3-05** | Xác định người gán nhãn, người duyệt và quản trị viên được xem, sửa, phân công và duyệt việc nào. | Ma trận vai trò và quyền kèm hai ví dụ thao tác bị từ chối. |
| **T3-06** | Sáng nay gửi T5-02 nhu cầu ảnh, nhãn và lỗi dữ liệu của công cụ. Buổi chiều kiểm kê môi trường giao diện, máy chủ và kho tệp. | Các chức năng ưu tiên, giới hạn môi trường và ba ví dụ lỗi gồm thiếu ảnh, lệch khung và trùng mã. |

- [ ] **Chốt ngày 1 · T3-01** — Có một luồng chính cho người gán nhãn, một luồng duyệt và danh sách việc chưa ưu tiên. Gửi nhu cầu mẫu cùng các lỗi đáng chú ý cho Nhóm 5.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Khảo sát công cụ hiện có

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Khảo sát cách hai công cụ, chẳng hạn CVAT và FiftyOne, cho người dùng chọn tập dữ liệu, lọc và chuyển khung. | Bảng thao tác, bước thừa, điểm dễ nhầm và hai ý tưởng cho giao diện nhóm. |
| **T3-02** | Dùng ví dụ của T1-02 kiểm tra hướng hiển thị rồi phản hồi trong buổi chiều. Khảo sát cách tải từng lớp. | Bố cục ảnh, điểm và trục thời gian. Xác nhận chiều trục của điểm thử với T1-02, ghi thông tin còn thiếu. |
| **T3-03** | So sánh thao tác vẽ, thay đổi kích thước, gán lớp và xuất hộp trên hai công cụ. | Ví dụ nhãn xuất ra và danh sách thuộc tính cần bảo toàn khi mở lại. |
| **T3-04** | Khảo sát cách lấy siêu dữ liệu riêng với tải tệp lớn. Xem hai cách phân trang hoặc tải theo đoạn. | Sơ đồ hai phương án, ví dụ phản hồi gọn cho một cảnh và cách báo tệp không tồn tại. |
| **T3-05** | Nghiên cứu lưu lịch sử thay đổi và hai phương án ngăn ghi đè, khóa chỉnh sửa hoặc so phiên bản khi lưu. | Bảng ưu nhược điểm và sơ đồ hai người cùng mở một nhãn. |
| **T3-06** | Tổng hợp phần có thể tái sử dụng và phần phải tự phát triển. Đánh dấu yêu cầu cài đặt chưa đáp ứng. | Bảng so sánh có nguồn và đề xuất thử ngắn để kiểm chứng khả năng tích hợp. |

- [ ] **Chốt ngày 2 · T3-06** — So sánh ít nhất hai công cụ trên cùng kịch bản. Mỗi nhận định có nguồn tài liệu hoặc ảnh thử, ghi rõ chức năng chưa kiểm tra.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Chốt trường trao đổi và trạng thái nhãn

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Phác màn hình danh sách, không gian gán nhãn và phần duyệt. Thể hiện mã cảnh và thời gian ở mọi màn hình liên quan. | Ba bản phác có đường chuyển, trạng thái đang tải, chưa có nhãn và báo lỗi. |
| **T3-02** | Dùng thời điểm của N5 và hệ trục của N1 để mô tả cách hiển thị ảnh, điểm và bản đồ khi lệch thời gian. | Bảng điều kiện hiển thị, báo thiếu hoặc ẩn từng lớp. Dùng trạng thái ghép của nguồn, không tự đổi mốc thời gian. |
| **T3-03** | Đề xuất hộp theo tọa độ góc trên trái và dưới phải bằng pixel ảnh gốc. Quy định gốc, biên và cách làm tròn. | Một bản ghi nhãn hợp lệ có mã, ảnh, lớp, hộp, phiên bản và hai ví dụ sai. |
| **T3-04** | Sáng nay dùng ví dụ của T4-03 để tra khung. Gửi T5-01 các trường ảnh cần thêm và phản hồi T4-03 về cách mở kết quả. | Ca mở đúng kênh, khung và khoảng thời gian. Giữ mẫu của N4 để thử ngày 5. Bản sửa và người sửa do N3 quản lý. |
| **T3-05** | Thiết kế sơ đồ thực thể người dùng, công việc, cảnh, khung, nhãn và lần sửa. Tách phiên bản bộ dữ liệu khỏi lần sửa nhãn. | Bản ERD nháp có khóa, quan hệ và ví dụ hai bản sửa của một hộp. |
| **T3-06** | Định nghĩa chuỗi trạng thái từ nháp đến gửi duyệt, trả sửa và chấp nhận. | Sơ đồ trạng thái có vai trò được chuyển bước và ca thử một thao tác sai quyền. |

- [ ] **Chốt ngày 3 · T3-04** — Gửi Nhóm 5 danh sách trường, thống nhất với Nhóm 4 cách mở đoạn từ kết quả tìm kiếm và dẫn lại quy ước tọa độ đã nhận ngày 2.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Thiết kế luồng giao diện và dịch vụ

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Dựng bản phác có thể lần theo luồng chọn cảnh, chuyển khung, sửa nhãn, lưu và xem lại. | Chuỗi màn hình có nút, phím tắt chính, cảnh báo chưa lưu và đường quay lại khung cũ. |
| **T3-02** | Nhận mẫu từ T1-05 trước trưa. Chiều nay thử đổi từ tọa độ bản đồ sang mặt phẳng nhìn từ trên xuống và trả kết quả cho T1-05. | Tọa độ hiển thị của mốc tại hai mức thu phóng, có gốc, tỷ lệ, chiều trục và nhận xét. T3-03 xử lý riêng hộp ảnh. |
| **T3-03** | Vẽ hộp trên ảnh thu nhỏ rồi quy ngược về ảnh gốc. Thử kéo hộp ra ngoài biên và tạo hộp rỗng. | Bảng tọa độ trước, sau cùng quy tắc chặn, cắt hoặc yêu cầu vẽ lại cho từng ca. |
| **T3-04** | Viết mẫu API lấy cảnh, khung, danh sách nhãn và lưu một bản sửa. Thống nhất các trường phản hồi khi lỗi. | Bốn cặp yêu cầu và phản hồi, gồm trường hợp thành công, không tìm thấy và dữ liệu không hợp lệ. |
| **T3-05** | Mô tả người A sửa nhãn trước khi người B gửi bản cũ. Chọn cách thông báo và bảo toàn bản nháp của B. | Sơ đồ trình tự gồm phiên bản cũ, mới, kết quả từ chối bản lỗi thời và cách nạp lại. |
| **T3-06** | Dựa vào ví dụ hộp và mô hình dữ liệu ngày 3, tạo dữ liệu thử cục bộ về người sửa, phiên bản nhãn và lỗi khi lưu. | Hai ca lưu thành công và gián đoạn, kèm lịch sử nhãn giả lập để thử ngày 5. Giữ tách biệt với v0.1 của N5. |

- [ ] **Chốt ngày 4 · T3-01** — Đi qua một vòng trên bản phác thảo. Mỗi thao tác có thay đổi trên giao diện, lời gọi tương ứng và hành vi khi thất bại.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Đối chiếu bản phác với v0.1 và tổng kết nghiên cứu

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Dùng v0.1 và bản nháp ngày 4, T3-01 đóng vai người gán nhãn và chuyển bản đã lưu cho T3-05 đóng vai người duyệt. | Ghi nhận bước thiếu thông tin, nút chưa rõ nghĩa và bản phác đã chỉnh. Tách lỗi giao diện khỏi lỗi nguồn. |
| **T3-02** | Tìm một ảnh cùng lượt quét từ bản kê. Kiểm tra mã khung, thời điểm và khả năng mở tệp. | Phiếu đọc theo từng kênh có mã, thời gian, kích thước, trạng thái và điểm bị chặn. |
| **T3-03** | Thử gắn một hộp vào ảnh v0.1 hoặc ảnh minh họa và đối chiếu với định dạng đã đề xuất. | Bản ghi mẫu liên kết đúng ảnh và lớp, kèm trường chưa có nguồn cấp. |
| **T3-04** | Ánh xạ ví dụ ngày 3 của T4-03 sang khóa ảnh v0.1. Bỏ khung đại diện ở một bản sao để thử cách xử lý lỗi trên giấy. | Một ca hợp lệ, một ca thiếu khung và phản hồi mong đợi. Nếu không tra được ảnh, báo lỗi và giữ nguyên khung hiện tại. |
| **T3-05** | Đóng vai người duyệt sau T3-01. Truy từ lần sửa nhãn giả lập ngày 4 về ảnh v0.1 và đối chiếu vai trò, quyền xem. | Chuỗi truy ngược lần sửa → nhãn → ảnh, kèm kết quả kiểm tra quyền. Tách lỗi phiên bản của N3 khỏi lỗi khóa của N5. |
| **T3-06** | Đầu giờ chiều chuyển T5-03 kết quả kiểm tra v0.1. Tách lỗi dữ liệu khỏi vấn đề giao diện. Tổng hợp nghiên cứu sau khi gửi. | Một phiếu lỗi nguồn và báo cáo tuần 1 dẫn đến phiếu này, kèm danh sách chức năng ưu tiên. |

- [ ] **Chốt ngày 5 · T3-06** — Gửi lỗi đọc và trường thiếu cho Nhóm 5. Tóm tắt những chức năng đã có bằng chứng, cần thử thêm và có thể để sau.

## Tuần 2 · Chọn giải pháp và chuẩn bị thử nghiệm

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn công nghệ và giới hạn phạm vi

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | So sánh mở rộng một giao diện có sẵn với tự tạo màn hình web. Ước lượng công sức cho luồng chính. | Đề xuất cách làm giao diện, danh sách thành phần tái dùng và giới hạn của bản đầu. |
| **T3-02** | So sánh thư viện hiển thị điểm 3D và lớp bản đồ. Đầu giờ chiều xác nhận kiểu hình học, gốc, trục, đơn vị và điểm thử với T1-05. | Lựa chọn thư viện, cách giảm tải và xác nhận mẫu N1 có thể đọc. T3-03 phụ trách riêng công cụ chỉnh hộp 2D. |
| **T3-03** | So sánh dùng bộ công cụ vẽ có sẵn với tự xử lý hình chữ nhật trên canvas. | Bảng so sánh khả năng biến đổi tọa độ, hoàn tác, lưu và chỉnh kích thước. Chọn cách thử trước. |
| **T3-04** | So sánh hai cách cung cấp API. Dùng ví dụ ngày 3 và 5 để thống nhất với T4-03 cách nhận ít kết quả, kết quả rỗng và khóa sai. | Biên bản chọn công cụ, ba hành vi tương ứng và cách thử bằng phản hồi mẫu của N4. |
| **T3-05** | Dựa trên so sánh ngày 2 và tình huống ngày 4, chốt cách lưu các phiên bản nhãn và kiểm tra xung đột. | Sơ đồ nơi lưu dữ liệu, điều kiện cập nhật và cách giữ bản nháp khi phiên bản không còn mới nhất. |
| **T3-06** | Gom lựa chọn và kiểm tra khả năng cài đặt qua danh sách phụ thuộc. Cuối ngày chuyển khóa dự kiến của T5-03 cho T3-02 và T3-04. | Cấu hình tối thiểu, hạn chế, phương án mô phỏng và danh sách khóa. Dành thử cài đặt đầy đủ cho tuần 3. |

- [ ] **Chốt ngày 6 · T3-06** — Có quyết định dùng lại hoặc tự làm từng thành phần. Mỗi lựa chọn gắn với dữ liệu thử, năng lực nhóm, thời gian, rủi ro và cách thay thế.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Hoàn thiện kiến trúc và đặc tả kết nối

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Chốt bố cục, hành vi đổi khung khi còn nhãn chưa lưu và thông báo bản sửa bị lỗi thời. | Bản phác theo từng trạng thái, kèm chú thích cách người dùng tránh mất thay đổi. |
| **T3-02** | Thiết kế thứ tự tải ảnh, điểm và bản đồ. Chiều nay nhận cặp mẫu và phiếu của T1-05, kiểm tra khóa v0.2 và báo T3-06. | Sơ đồ loại phản hồi cũ và trạng thái sẵn sàng cho phép thử bản đồ. Ghi riêng mã đối tượng, trục và điểm cần so. |
| **T3-03** | Hoàn thiện quy tắc hộp nhãn sau khi phóng, kéo, hoàn tác và lưu. Thống nhất định dạng với T3-04. | Đặc tả thao tác và cặp bản ghi nhãn trước, sau chỉnh sửa trên cùng ảnh gốc. |
| **T3-04** | Hoàn thiện kiến trúc và đặc tả API dựa trên ví dụ ngày 4. Nhận hai phản hồi của T4-03, kiểm tra khóa và báo T3-06. | Đặc tả mở đoạn, sửa và duyệt nhãn. Ghi kỳ vọng khi có khung hợp lệ hoặc danh sách rỗng trên phiếu của T4-03. |
| **T3-05** | Hoàn thiện ERD, kiểm soát quyền theo công việc và quy tắc cập nhật có điều kiện theo phiên bản. | Bảng thực thể, ràng buộc và trình tự hai yêu cầu ghi đồng thời chỉ bản hợp lệ được giữ. |
| **T3-06** | Nhận v0.2 từ T5-03 trước trưa và chia sẻ cho nhóm. Cuối ngày đối chiếu khóa của các mẫu T3-02, T3-04 nhận được. | Danh sách ba đầu vào, phiên bản, trạng thái và thứ tự thử. Nếu một mẫu đến trễ, ghi phép thử thay thế và điều còn chờ. |

- [ ] **Chốt ngày 7 · T3-04** — Có sơ đồ từ màn hình đến kho dữ liệu và vòng trở lại. Ghi nhận mẫu bản đồ của Nhóm 1, mẫu tìm kiếm của Nhóm 4 và v0.2 từ Nhóm 5 để thử ngày 8.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Thử luồng tối thiểu trên bản v0.2

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Thử giao diện với hai phản hồi cố định của N4. Quan sát đổi khung khi còn bản nháp và cách báo danh sách trống. | Ảnh hoặc bản phác về nhãn chưa lưu và trạng thái rỗng. T3-04 phụ trách đối chiếu mã đích với N4. |
| **T3-02** | Thử hai mẫu N1 giao ngày 7. Kiểm tra vị trí và phản ứng với hình học lỗi. Trước trưa ghi kết quả vào phiếu của T1-05. | Quan sát có mã mẫu, trục, tỷ lệ, vị trí và ảnh hoặc bảng tính. Ghi rõ nếu chỉ thử tay. Gửi T3-06 liên kết phiếu. |
| **T3-03** | Vẽ một hộp, đổi tỷ lệ hiển thị, xuất bản ghi và đọc lại bằng mẫu. So với tọa độ ban đầu. | Bảng bốn tọa độ trước và sau, sai khác theo pixel và kết luận theo quy tắc làm tròn. |
| **T3-04** | Dùng hai phản hồi cố định của T4-03, thêm một bản sao cố ý sai mã. Trước trưa điền vào phiếu của T4-03, không chờ kết quả xếp hạng. | Khung và thời điểm thực mở, trạng thái rỗng và lỗi sai mã. Gửi T3-06 liên kết phiếu. Không tự mở khung khác khi thiếu khóa. |
| **T3-05** | Dùng hai phiên mô phỏng cùng đọc một nhãn. Cho A lưu trước và B lưu sau với phiên bản cũ. | Bảng trạng thái từng bước, bản đang giữ, hành vi từ chối hoặc lỗi cần sửa nếu xảy ra ghi đè. |
| **T3-06** | Đầu giờ chiều gửi T5-03 trạng thái đọc và liên kết hai phiếu N1, N4. Sau đó tổng hợp thử lưu, mở lại và xử lý xung đột. | Một bảng kết quả có liên kết phiếu gốc, phân biệt phần có mã chạy, mô phỏng và phần chưa thể thử. Mỗi lỗi có người phụ trách. |

- [ ] **Chốt ngày 8 · T3-06** — T1-05 và T4-03 nhận quan sát hoặc lý do chờ trước trưa. T5-03 nhận phản hồi về v0.2. Phép thử thiếu một mẫu không cản các phép thử độc lập.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Thiết kế bộ kiểm thử và xử lý rủi ro

Sáng ngày 9, T3-02 và T3-04 chỉ thử lại ca bị lỗi khi đã có bản sửa. Ghi lên phiếu của T1-05 và T4-03. T3-06 xác nhận trạng thái với T5-02. Nếu chưa thể thử lại, ghi người xử lý và mốc tiếp theo. Buổi chiều chốt tiêu chí cho PoC.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Viết ca chuyển khung khi chưa lưu, mất kết nối lúc gửi nhãn và tải lại sau khi lưu thành công. | Ba ca yêu cầu cảnh báo đúng lúc, giữ nháp khi thất bại và hiển thị đúng trạng thái đã lưu. |
| **T3-02** | Thống nhất tiêu chí hiển thị với T1-05. Đặt cách đo từ khi mở cảnh đến khi thấy ảnh đầu và điều kiện cần giảm số điểm. | Cách đo thời gian, sai số điểm mốc theo pixel với cùng tỷ lệ và ca phát hiện lớp sai khung. |
| **T3-03** | Định nghĩa điều kiện bảo toàn lớp và tọa độ hộp sau hai lần thay đổi mức phóng và một lần mở lại. | Bộ hộp sát biên, hộp hợp lệ và hộp rỗng cùng sai số làm tròn cho phép có giải thích. |
| **T3-04** | Cùng T4-03 đối chiếu ca sai mã, thiếu khung và phản hồi rỗng. Chốt riêng lỗi phiên bản cũ, mất kết nối và thiếu quyền. | Bảng thao tác, phản hồi, hướng khôi phục và điều kiện không làm mất hoặc ghi đè nhãn đã lưu. |
| **T3-05** | Tổng hợp rủi ro về hiệu năng, phân quyền và đồng thời. Quy định cách kiểm tra lịch sử sau hai lần ghi. | Sổ rủi ro có chủ trì và ca đạt khi yêu cầu không hợp lệ không ghi đè hay thay đổi lịch sử. |
| **T3-06** | Cập nhật kết quả với T5-03 và xếp thứ tự chạy bộ kiểm tra. Nêu ca cần đạt trước khi mở rộng sang chỉnh sửa 3D. | Ma trận yêu cầu → ca thử → chủ trì → điều kiện đạt, dẫn đến minh chứng và lịch đo trên thiết bị thực. |

- [ ] **Chốt ngày 9 · T3-06** — Có tiêu chí đạt cho luồng chính, quyền truy cập, xung đột, hiển thị và lỗi mạng. Mỗi ca nêu dữ liệu, bước, kết quả kỳ vọng và mức độ ưu tiên.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Review sản phẩm và bàn giao thiết kế

Dùng lại bằng chứng đã có, xác nhận phiên bản cho tuần 3 và ghi quyết định sau review. Nếu chưa họp, ghi người theo dõi và ngày xem lại các mục chờ mentor.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T3-01** | Trình bày hành trình của người gán nhãn và người duyệt. Ghi phản hồi về thao tác thừa hoặc chưa rõ. | Bản phác cuối, phạm vi ưu tiên và danh sách điểm cần kiểm chứng với người dùng. |
| **T3-02** | Tổng hợp dữ liệu mẫu, công nghệ và minh chứng hiển thị. Xác nhận với T1-05 phiên bản hình học và liên kết phiếu chung. | Phụ lục dữ liệu, chỉ dẫn mở khung và mốc kiểm tra. Nêu giới hạn nếu mới thử trên bản phác. |
| **T3-03** | Bàn giao quy tắc chỉnh sửa và nhãn mẫu cho người phát triển giao diện và dịch vụ. | Ví dụ hộp đầy đủ, bộ ca biên và nhiệm vụ triển khai công cụ vẽ đầu tiên. |
| **T3-04** | Xác nhận với T4-03 phản hồi mẫu, cách mở đoạn và hành vi khi sai khóa. Rà lại sơ đồ với API lưu và đọc nhãn. | Đặc tả tích hợp có mã ca, thứ tự yêu cầu, kết quả và tham chiếu phiếu mở đoạn của N4. |
| **T3-05** | Rà lại quyền và phiên bản với tình huống hai người sửa. Ghi các quyết định còn chờ xác nhận. | ERD, bảng quyền, ví dụ xung đột và kế hoạch dựng kho nhãn tối thiểu. |
| **T3-06** | Gửi T5-03 trạng thái đọc và phiên bản đề xuất. Kiểm tra năm mục trước buổi review. Sau đó ghi các quyết định và lịch tuần 3–4. | Mục lục minh chứng có hai phiếu tham chiếu, công việc được phân công, đầu vào và mốc thử chung. |

- [ ] **Chốt ngày 10 · T3-06** — Một người khác có thể đi qua luồng chính, tìm đúng mô tả API và biết ca nào chưa có mã chạy. Ghi lại quyết định và việc đầu tuần 3.

<a id="ban-giao" name="ban-giao"></a>

## Hồ sơ bàn giao cuối ngày 10

| Nội dung | Người tổng hợp | Minh chứng cần có khi review |
| --- | --- | --- |
| Tổng hợp nghiên cứu | T3-06 | Bảng tác vụ người dùng, so sánh hai công cụ, khoảng trống tính năng và phạm vi ưu tiên (ngày 1–5). |
| Dữ liệu và công cụ | T3-02 | Mẫu đầu vào, lựa chọn thành phần hiển thị, frontend, backend, lưu trữ và lý do tự làm hoặc tái sử dụng (ngày 6). |
| Kiến trúc hoặc cách tiếp cận | T3-04 | Bản phác màn hình, sơ đồ thành phần, mô hình dữ liệu, đặc tả API và trình tự lưu nhãn có kiểm tra phiên bản (ngày 7–8). |
| Rủi ro và phương án dự phòng | T3-05 | Biện pháp xử lý sai khung, lệch tọa độ, tệp lớn, lỗi lưu, thiếu quyền và xung đột cập nhật (ngày 9). |
| Tiêu chí nghiệm thu PoC | T3-06 | Kịch bản chọn cảnh, gán nhãn, đọc lại, duyệt, kiểm tra phân quyền và hai phiên sửa đồng thời (ngày 8–9). |

**Việc đầu tiên của tuần 3**  
T3-01 đến T3-03 nối màn hình với lớp ảnh và hộp 2D. T3-04 và T3-05 triển khai đường đọc, ghi nhãn có kiểm tra phiên bản. T3-06 kiểm tra lại luồng tối thiểu từ mở cảnh đến tải lại.

**Kế hoạch liên quan** · [Nhóm 1](../HDMap%20Generation/task.md) · [Nhóm 2](../3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md) · [Nhóm 4](../Scene%20Intelligence%20%26%20Retrieval/task.md) · [Nhóm 5](../Data%20Engineering%20%26%20Quality/task.md)

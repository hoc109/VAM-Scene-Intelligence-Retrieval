# Nhóm 5 · Data Engineering & Quality

**Kế hoạch 10 ngày làm việc đầu tiên · 3 thành viên · Nghiên cứu và khảo sát kỹ thuật**

**Câu hỏi cần giải quyết**  
Làm thế nào để bốn nhóm còn lại mở cùng một cảnh, tìm đúng thời điểm và biết dữ liệu đã được xử lý theo phiên bản nào?

**Phạm vi đề xuất cho PoC tuần 3–4**  
Đọc một nguồn, chuẩn hóa phần siêu dữ liệu của một đoạn ngắn, kiểm tra dữ liệu và xuất báo cáo chỉ rõ lỗi nằm ở đâu. Giữ tệp cảm biến gốc và dùng đường dẫn tương đối. Dành việc tự động hóa trên toàn kho cho giai đoạn sau.

**Tuần 1** · [Ngày 1](#ngay-1) · [Ngày 2](#ngay-2) · [Ngày 3](#ngay-3) · [Ngày 4](#ngay-4) · [Ngày 5](#ngay-5)  
**Tuần 2** · [Ngày 6](#ngay-6) · [Ngày 7](#ngay-7) · [Ngày 8](#ngay-8) · [Ngày 9](#ngay-9) · [Ngày 10](#ngay-10) · [Hồ sơ bàn giao](#ban-giao)

## Phân công

Mỗi người giữ một mã trong cả hai tuần. Tìm mã của mình trong file để xem lần lượt 10 nhiệm vụ và đầu ra.

| Mã | Phụ trách | Trách nhiệm xuyên suốt |
| --- | --- | --- |
| T5-01 | Định dạng và siêu dữ liệu | Quản lý từ điển trường, ánh xạ dữ liệu nguồn và quy ước không gian, thời gian. |
| T5-02 | Tiền xử lý và kiểm định | Thiết kế các bước chuẩn hóa, bộ mẫu có lỗi và quy tắc phân loại lỗi. |
| T5-03 | Phiên bản và tích hợp | Điều phối yêu cầu từ bốn nhóm, quản lý nguồn gốc, phiên bản và hướng dẫn sử dụng. |

**Đầu mối liên nhóm** — T5-01 làm việc với T1-02 về hệ trục. T5-03 chuyển bản kê và nhận phản hồi từ T1-05, T2-01, T3-06 và T4-03. T5-02 tái hiện lỗi trước khi đề xuất sửa.

## Cách làm việc và bàn giao

- Mỗi người ghi kết quả vào mục của mình trong nhật ký nhóm và đính kèm minh chứng. Người chốt ngày kiểm tra đầu ra, ghi việc còn vướng, người xử lý và ngày kiểm tra lại rồi đánh dấu ô cuối ngày.
- Mốc tuần 2 của chương trình gồm tổng hợp nghiên cứu, lựa chọn dữ liệu và công cụ, phương án kỹ thuật, rủi ro và tiêu chí nghiệm thu. Các thử nghiệm nhỏ, chỉ tiêu, phân công và tình huống dưới đây là đề xuất để chuẩn bị cho PoC.
- Ưu tiên nguồn được cấp quyền. Chọn đoạn A có người đi qua vạch và đoạn B có người đứng chờ bên vạch. Ghi kênh cảm biến, khoảng thời gian và bằng chứng cho từng mô tả. Nếu chỉ có một đoạn, ghi rõ phần nào chưa đối chứng.
- T5-03 điều phối bản kê và phản hồi, T5-01 duy trì từ điển, T5-02 kiểm tra chất lượng. N5 xử lý lỗi bản kê và cách đọc nguồn, giữ nguyên tệp gốc. Chuyển lỗi chuyên môn về đúng nhóm.
- Theo [quy ước phối hợp](../README.md#phoi-hop), N5 nhận yêu cầu sáng ngày 3. N5 giao v0.1 cuối ngày 4, chốt khóa cuối ngày 6 và giao v0.2 trước trưa ngày 7. Bốn đầu mối gửi phản hồi đầu giờ chiều ngày 5 và 8. Sáng ngày 9 dành cho thử lại nếu cần.
- Nếu thiếu dữ liệu thật, tạo hai bộ bản ghi minh họa có cờ `is_synthetic` và đường dẫn mẫu. Chỉ kiểm tra cấu trúc, liên kết và cách báo lỗi trên chúng. Ghi rõ những phép đo còn chờ dữ liệu thật.

## Tuần 1 · Khảo sát bài toán và dữ liệu

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Xác định người dùng và dữ liệu tối thiểu

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Nhận nhu cầu từ T1-05 và T2-01 trong buổi sáng. Chuyển T5-03 các kênh cần kiểm tra trước khi chọn nguồn. | Sơ đồ nối cảnh, khung, cảm biến, tư thế xe và hiệu chuẩn. Ghi riêng kênh còn thiếu. |
| **T5-02** | Nhận ví dụ lỗi từ T3-06 và T4-04 trong buổi sáng. Báo T5-03 yêu cầu về ảnh, nhãn và thời gian. | Ít nhất bốn tình huống lỗi, tác động với người dùng và cách phát hiện. Phân biệt lỗi quan sát được với giả định. |
| **T5-03** | Nhận nhu cầu qua T5-01, T5-02 và phác thảo A/B từ T4-01. Kiểm tra quyền đọc, gửi nguồn sơ bộ cho N1–N4 cuối ngày. | Bảng bốn nhóm kèm nguồn dự kiến, quyền mở và đường dẫn. Nếu chưa có dữ liệu, cung cấp ba mốc thời gian, điểm và tư thế xe minh họa cho ngày 2. |

- [ ] **Chốt ngày 1 · T5-03** — Từng nhóm đã có nguồn sơ bộ hoặc ví dụ giả lập để khảo sát. Ghi khoảng trống và người theo dõi. Mẫu chính thức cho đợt thử đầu được xác nhận ngày 3.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Thống nhất cách gọi một khung hình

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | So sánh cấu trúc nguồn chính với nguồn dự phòng. Ánh xạ tên trường và dẫn đến ví dụ hình học do T1-02 cung cấp. | Từ điển nháp gồm dataset_version, scene_id, frame_id, sensor_id, timestamp_us và calibration_id. Ghi mốc thời gian của cảnh và đơn vị đo. |
| **T5-02** | Kiểm tra cách ghi thời gian thực của từng cảm biến và cách liên kết với khung tham chiếu. | Hai dòng ví dụ có độ lệch thời gian tính bằng µs. Ghi cách xử lý khi không tìm được mẫu gần. |
| **T5-03** | Phân biệt khóa khung, bản ghi cảm biến, phiên bản nguồn, cấu trúc và gói bàn giao. Soạn ví dụ tìm tệp bằng khóa. | Một ví dụ ảnh và LiDAR cùng khung tham chiếu, có thời gian riêng, đường dẫn tương đối và trạng thái nguồn. Nhờ các nhóm kiểm tra sáng ngày 3. |

- [ ] **Chốt ngày 2 · T5-01** — Gửi bốn nhóm quy ước sơ bộ và ví dụ ghép một ảnh với một lượt quét. Đánh dấu những điểm cần xác nhận vào ngày 3.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Ánh xạ trường và chuẩn bị ca kiểm tra

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Buổi sáng đối chiếu yêu cầu từ T1-05, T2-01, T3-04, T4-03 với nguồn. Tách dữ liệu gốc khỏi sản phẩm từng nhóm tạo thêm. | Một bảng nguồn → trường chuẩn → kiểu → đơn vị → bắt buộc hay tùy chọn. Ghi chủ sở hữu phần mở rộng và cách xử lý trường bị thiếu. |
| **T5-02** | Thiết kế một ca chuẩn và năm ca chỉ thay đổi một điều kiện. Dùng mã ca cố định để thử lại trên v0.1 và v0.2. | Sáu ca có kết quả dự kiến, gồm ca chuẩn, thiếu tệp, trùng khóa, sai thứ tự thời gian, thiếu hiệu chuẩn và tham chiếu mồ côi. Để các ca lỗi riêng. |
| **T5-03** | Chốt và gửi N1–N4 mã mẫu A/B, nguồn cùng đường dẫn chiều nay. Nếu nguồn không đủ, dùng ví dụ có cờ is_synthetic cho phần thiếu. | A có ba mốc với ảnh, LiDAR, tư thế và hiệu chuẩn. B có chuỗi ảnh đối chiếu. Chỉ rõ kênh thực sự mở được, phần chờ và nguồn bổ sung riêng của N2. |

- [ ] **Chốt ngày 3 · T5-03** — N1–N4 đã nhận mã và nơi lấy mẫu cho ngày 4. Có bảng khoảng trống, người xử lý và danh sách ca kiểm tra độc lập với gói dùng chung.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Phát hành bản mẫu v0.1

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Điền bản kê v0.1 cho A ở ba thời điểm và chuỗi ảnh B theo mã đã gửi. Giữ riêng thời gian từng kênh, nguồn và cờ giả lập. | Bản kê có khóa khung, đường dẫn, phiên bản, thời điểm, tư thế, hiệu chuẩn, trường còn thiếu và cách truy về nguồn. |
| **T5-02** | Đối chiếu ba mốc A và chuỗi B với từ điển. Kiểm tra liên kết và tách riêng các biến thể lỗi, tránh đưa chúng vào gói chung. | Phiếu v0.1 có kiểm tra khóa, tệp, đơn vị và tham chiếu. Mẫu giả lập chỉ xác minh cấu trúc nếu không có tệp thật. |
| **T5-03** | Gom từ điển, bản kê, hướng dẫn mở một cảnh và các giới hạn vào gói v0.1. Thử đọc theo hướng dẫn từ một thư mục khác. | Gói v0.1 có danh sách thành phần, đường dẫn tương đối và một mẫu phản hồi chung cho bốn nhóm. |

- [ ] **Chốt ngày 4 · T5-03** — Chuyển cùng bản v0.1 và mẫu phản hồi cho Nhóm 1–4 để dùng ngày 5. Mỗi nhóm biết cách tìm khung hình và nơi báo thiếu trường.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Kiểm tra khả năng dùng chung và tổng kết tuần 1

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Đối chiếu hai cách lưu thông tin cảm biến, một bản ghi lồng nhau hoặc nhiều bảng liên kết. Xem trường nào bị mất khi chuyển đổi. | Bảng so sánh có ví dụ đọc theo cảnh và theo kênh, kèm danh sách trường phải bảo toàn. |
| **T5-02** | Buổi sáng thử ca chuẩn và hai ca lỗi ngày 3 trên bản sao v0.1. Buổi chiều cùng T5-03 tái hiện lỗi nguồn ưu tiên từ phản hồi. | Kết quả ba ca có minh chứng, mã lỗi gốc và nhận định sơ bộ. Ghi riêng phần chưa kiểm tra được nếu thiếu tệp. |
| **T5-03** | Đầu giờ chiều nhận phản hồi của T1-05, T2-01, T3-06 và T4-03. Gom cùng lỗi theo phiên bản, mẫu và nguyên nhân đã xác minh. | Bảng bốn trạng thái, mỗi lỗi có chủ trì và nhóm bị ảnh hưởng. Phân biệt việc sửa bản kê v0.2 với việc sửa bộ đọc hoặc ứng dụng. |

- [ ] **Chốt ngày 5 · T5-03** — Có bản tổng hợp nghiên cứu và ma trận phản hồi của cả bốn nhóm. Ghi riêng các phản hồi còn thiếu và thời hạn theo dõi.

## Tuần 2 · Chọn giải pháp và chuẩn bị thử nghiệm

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn định dạng, công cụ kiểm tra và cách quản lý phiên bản

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Chọn định dạng lưu bản kê từ khảo sát ngày 5. Buổi chiều tạo bản nháp v0.2 từ v0.1, ưu tiên lỗi chặn. Gửi T5-03 danh sách khóa. | Bản nháp của A/B, bảng trường cũ → mới, lý do lựa chọn và phần hoãn. Nếu giữ nguồn cũ, bảo toàn mã và thời gian. |
| **T5-02** | So sánh hai công cụ kiểm tra trên một ca sai kiểu, tách kiểm tra chéo tệp. Chuẩn bị danh sách kiểm tra tối thiểu để phát hành sáng ngày 7. | Đề xuất công cụ, quy tắc phải viết riêng và các bước kiểm tra khóa, ba mốc A, chuỗi B và liên kết nguồn. |
| **T5-03** | Chọn cách quản lý phiên bản và quay lui. Đối chiếu ba mốc A với T2-01, gửi danh sách khóa v0.2 cuối ngày cho T1-05, T2-01, T3-06 và T4-03. | Phiên bản nguồn, mã cảnh, kênh, thời điểm, đường dẫn, thay đổi và cách quay lại v0.1. Giữ nguyên khóa nếu vẫn dùng cùng mẫu. |

- [ ] **Chốt ngày 6 · T5-03** — Bốn đầu mối có khóa dự kiến, nguồn và thay đổi cần chú ý. Ghi rõ phần thiếu và phương án dự phòng để N1, N4 có thể chuẩn bị mẫu song song với N5.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Thiết kế luồng và phát hành v0.2

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Đầu buổi sáng rà bản nháp v0.2 đã soạn hôm qua, sửa liên kết còn thiếu và chuyển T5-02 kiểm tra. Buổi chiều hoàn thiện sơ đồ xử lý. | Bản kê và từ điển cập nhật với khóa, thời điểm, tư thế, hiệu chuẩn, trạng thái tệp. Sơ đồ tách dữ liệu gốc và phần dẫn xuất. |
| **T5-02** | Trước khi phát hành, kiểm tra lại khóa, ba mốc A, chuỗi B và đường dẫn. Buổi chiều cập nhật sáu ca kiểm tra riêng theo v0.2. | Phiếu kiểm gói và danh sách một ca chuẩn, năm ca lỗi tách biệt. Mỗi lỗi có vị trí, kỳ vọng và mức độ. |
| **T5-03** | Trước trưa gửi v0.2 cho T1-05, T2-01, T3-06, T4-03. Đối chiếu khóa ngày 6, báo ngay thay đổi và nêu rõ phần còn thiếu. | Bản kê, từ điển, bảng khóa và trường cũ → mới, hướng dẫn, phiếu kiểm. Giữ v0.1. Nếu trễ, thông báo thời điểm gửi lại và phạm vi bị ảnh hưởng. |

- [ ] **Chốt ngày 7 · T5-03** — Xác nhận bốn bên nhận được v0.2 trước trưa hoặc có thông báo chậm. Đến cuối ngày ghi phản hồi về khóa để các nhóm thử đúng phiên bản ngày 8.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Kiểm tra luồng trên một mẫu nhỏ

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Kiểm tra hai kênh trong v0.2 theo cả hai chiều. Buổi chiều sửa lỗi bản kê đã xác nhận nếu làm được, giữ nguyên bản đã thử. | Bảng sai lệch thời gian và đơn vị, liên kết kết quả. Nếu cần chỉnh, gửi T5-03 bản sửa có mã riêng và danh sách thay đổi. |
| **T5-02** | Buổi sáng thử một mẫu chuẩn và năm lỗi đã chuyển sang cấu trúc v0.2. Buổi chiều tái hiện lỗi nguồn chặn các nhóm, ưu tiên lỗi chung. | Sáu kết quả hoặc lý do chưa thể thử. Mỗi lỗi nguồn có ví dụ tái hiện. Không xác nhận kiểm tra tệp thật chỉ từ bản kê giả lập. |
| **T5-03** | Chuẩn bị bảng bốn trạng thái. Đầu giờ chiều nhận phản hồi, gộp lỗi cùng nguyên nhân và chỉ định người xử lý. Cuối ngày gửi lịch thử lại cho bốn đầu mối. | Một mục cho mỗi lỗi, có phiên bản, nhóm bị ảnh hưởng và người thử lại. Nếu đã có bản sửa được kiểm tra, gửi mã mới và giữ nguyên v0.2. |

- [ ] **Chốt ngày 8 · T5-02** — T5-03 đã chuyển trạng thái bốn nhóm và ca cần thử lại. T5-02 ghi kết quả sáu ca hoặc giới hạn. Lỗi chưa sửa vẫn để mở, có người xử lý và mốc kiểm tra lại.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Chốt rủi ro và tiêu chí nghiệm thu

Sáng ngày 9, T5-02 đối chiếu các ca bị chặn với T1-05, T2-01, T3-06 và T4-03. Nếu đã sửa, gửi đúng mã phiên bản để bên nhận thử lại trên mẫu cũ. Nếu chưa thể thử lại, ghi người xử lý và mốc tiếp theo. Buổi chiều chốt tiêu chí cho PoC.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Đặt điều kiện bảo toàn dữ liệu cho khóa, thời gian, hình học và trường tùy chọn khi chuyển đổi. | Ca kiểm tra hai chiều, yêu cầu không mất khóa hay đổi thời điểm ngoài sai số làm tròn đã công bố. |
| **T5-02** | Đề xuất điều kiện đạt cho bộ mẫu cố định và cách xử lý khi lỗi nặng xuất hiện. | Phiếu đạt nếu mẫu chuẩn qua kiểm tra, 5 lỗi chủ ý được bắt đúng loại và không xuất bản bản ghi có lỗi chặn. |
| **T5-03** | Cùng T3-06 rà sai phiên bản và quy trình quay lui. Thu kết quả xác minh của T5-02. Cuối ngày gửi bảng trạng thái và phiên bản cho bốn đầu mối. | Danh sách phiên bản đã thử, rủi ro còn mở, người chịu trách nhiệm, tác vụ bị ảnh hưởng, thời điểm kiểm tra tiếp và cách quay lui. |

- [ ] **Chốt ngày 9 · T5-02** — Mỗi phép thử có dữ liệu đầu vào, bước kiểm tra, kết quả mong đợi và người đánh giá. Các ngưỡng thời gian chưa có cơ sở được ghi chờ xác nhận.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Bàn giao hợp đồng dữ liệu và kế hoạch PoC

Dùng lại bằng chứng đã có, xác nhận phiên bản cho tuần 3 và ghi quyết định sau review. Nếu chưa họp, ghi người theo dõi và ngày xem lại các mục chờ mentor.

| Người phụ trách | Việc thực hiện | Đầu ra để kiểm tra |
| --- | --- | --- |
| **T5-01** | Đưa một bản ghi mẫu đi qua từng bước trong sơ đồ, giải thích nguồn, đơn vị và trường mở rộng của từng nhóm. | Bản đặc tả có ví dụ hoàn chỉnh, bảng ánh xạ nguồn và danh sách điểm chưa thống nhất. |
| **T5-02** | Trình bày một ca đúng và một ca sai, phân biệt kết quả đã quan sát với tiêu chí sẽ kiểm tra ở tuần 3–4. | Bộ ca kiểm thử có hướng dẫn chạy lại, giới hạn hiện tại và việc cần tự động hóa đầu tiên. |
| **T5-03** | Trên bảng đã gửi ngày 9, thu xác nhận của T1-05, T2-01, T3-06 và T4-03 về bản sẽ dùng và phần còn chờ. Ghi kế hoạch sau review. | Bảng tương thích của bốn nhóm, mã bản sửa nếu có, liên kết minh chứng và kế hoạch tuần 3–4 kèm người phụ trách. |

- [ ] **Chốt ngày 10 · T5-03** — Đối chiếu năm mục trong hồ sơ dưới đây. Ghi quyết định của buổi review, câu hỏi còn mở và danh sách đầu việc tuần 3 có người nhận.

<a id="ban-giao" name="ban-giao"></a>

## Hồ sơ bàn giao cuối ngày 10

| Nội dung | Người tổng hợp | Minh chứng cần có khi review |
| --- | --- | --- |
| Tổng hợp nghiên cứu | T5-01 | Bảng đối chiếu hai nguồn hoặc hai cách tổ chức dữ liệu và nhu cầu của cả bốn nhóm (ngày 1–5). |
| Dữ liệu và công cụ | T5-03 | Quyết định chọn một nguồn, định dạng, bộ kiểm tra và cách quản lý phiên bản kèm lý do (ngày 6). |
| Kiến trúc hoặc cách tiếp cận | T5-01 | Sơ đồ đọc → chuẩn hóa → kiểm tra → công bố, từ điển trường, hai bản mẫu và nhật ký thay đổi (ngày 4–8). |
| Rủi ro và phương án dự phòng | T5-03 | Danh sách lỗi chặn sử dụng, lỗi chỉ cảnh báo, cách quay về bản trước và người xử lý (ngày 9). |
| Tiêu chí nghiệm thu PoC | T5-02 | Bảng mẫu hợp lệ, mẫu lỗi, kết quả mong đợi, cách chạy lại và tiêu chí tương thích của từng nhóm (ngày 8–9). |

**Việc đầu tiên của tuần 3**  
T5-01 viết bộ đọc cho nguồn đã chọn, T5-02 chạy trước các ca thiếu tệp và trùng khóa, T5-03 đóng gói kết quả đầu tiên của bộ đọc để các nhóm đối chiếu cùng phiên bản.

**Kế hoạch liên quan** · [Nhóm 1](../HDMap%20Generation/task.md) · [Nhóm 2](../3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md) · [Nhóm 3](../VAM%20Tool%20Development/task.md) · [Nhóm 4](../Scene%20Intelligence%20%26%20Retrieval/task.md)

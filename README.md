# VAM · Kế hoạch 10 ngày làm việc đầu tiên

**5 nhóm · 26 thành viên · Tuần 1–2 của kỳ thực tập 6 tuần**

> **Cập nhật từ mentor** · Mỗi nhóm thực hiện một PoC độc lập. Các mốc giao nhận giữa các nhóm trong phương án cũ bên dưới đã hết hiệu lực.
>
> **Nhóm 4** tự chuẩn bị dữ liệu, mô tả cảnh kiểu CoVLA và tìm cảnh bằng ngôn ngữ tự nhiên. Tra [lịch 10 ngày hiện hành](Scene%20Intelligence%20%26%20Retrieval/task.md#lich), [kế hoạch T4-04](Scene%20Intelligence%20%26%20Retrieval/T4-04.md#lich-lam-viec) và [hướng dẫn ngày 1](Scene%20Intelligence%20%26%20Retrieval/Ngay-01/Huong-dan.md). Các mốc BG01–BG35 diễn ra trong nhóm, BG36–BG40 dành cho báo cáo mentor.

## Phương án phối hợp cũ · Lưu để đối chiếu

Đến cuối ngày 10, mỗi nhóm cần giải thích được cách tiếp cận đã chọn, dữ liệu cần dùng, kết quả đã kiểm chứng và cách nghiệm thu bản thử nghiệm (PoC) trong tuần 3–4. Cả năm nhóm cùng thử dữ liệu vào ngày 5 và ngày 8 để phát hiện sớm sai khác về thời gian, tọa độ và cách mở cảnh.

| Tuần | Lịch theo ngày |
| --- | --- |
| **1 · Khảo sát** | [1 · Phạm vi](#ngay-1) · [2 · Quy ước](#ngay-2) · [3 · Trường dữ liệu](#ngay-3) · [4 · Giao v0.1](#ngay-4) · [5 · Phản hồi](#ngay-5) |
| **2 · Thiết kế** | [6 · Chọn giải pháp](#ngay-6) · [7 · Giao v0.2](#ngay-7) · [8 · Kiểm tra chung](#ngay-8) · [9 · Thử lại và tiêu chí](#ngay-9) · [10 · Bàn giao](#ngay-10) |

## Nhóm phụ trách và cách phối hợp

| Nhóm và kế hoạch chi tiết | Số người | Đầu mối trao đổi dữ liệu | Mục tiêu kỹ thuật |
| --- | ---: | --- | --- |
| **N1** · [HDMap Generation](HDMap%20Generation/task.md) | 5 | T1-05 | Ghép các lượt quét LiDAR và tạo một lớp bản đồ. |
| **N2** · [3D Neural Rendering & Scenario Generation](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md) | 8 | T2-01 | Tái dựng cảnh, theo dõi một người và chỉnh thời điểm di chuyển. |
| **N3** · [VAM Tool Development](VAM%20Tool%20Development/task.md) | 6 | T3-06 | Mở cảnh, hiển thị lớp dữ liệu, gán nhãn, lưu và duyệt. |
| **N4** · [Scene Intelligence & Retrieval](Scene%20Intelligence%20%26%20Retrieval/task.md) | 4 | T4-03 | Tìm đúng đoạn theo mô tả và trả về bằng chứng theo thời gian. |
| **N5** · [Data Engineering & Quality](Data%20Engineering%20%26%20Quality/task.md) | 3 | T5-03 | Chuẩn hóa bản kê, kiểm tra lỗi và quản lý phiên bản dùng chung. |

```mermaid
flowchart LR
    N5["N5 · Dữ liệu và chất lượng"] <--> N1["N1 · Bản đồ HD"]
    N5 <--> N4["N4 · Tìm kiếm cảnh"]
    N5 <--> N2["N2 · Dựng cảnh 3D"]
    N5 <--> N3["N3 · Công cụ VAM"]
    N1 -->|"Hệ trục camera"| N2
    N1 -->|"Hình học và điểm mốc"| N3
    N4 -->|"Mốc bắt đầu qua đường"| N2
    N4 -->|"Đoạn và khung cần mở"| N3
```

- **N5 và N1–N4** dùng chung một bản kê. N5 gửi đường dẫn mẫu sơ bộ cuối ngày 1, chốt mẫu cuối ngày 3, giao **v0.1 cuối ngày 4** và nhận phản hồi ngày 5. N5 xác nhận trước các khóa cuối ngày 6, gửi **v0.2 trước trưa ngày 7** để N1 và N4 có buổi chiều chuẩn bị mẫu cho N3.
- **N2** cần quy ước camera của N1 và dấu hiệu nhận biết sự kiện của N4. N2 có thể thử phép chiếu và quỹ đạo trước khi có bản đồ hoàn chỉnh.
- **N3** nhận hình học từ N1 và kết quả truy vấn từ N4. Hai phép thử hiển thị bản đồ và mở đúng đoạn có thể tiến hành độc lập trên cùng bản kê của N5.

Trong **tình huống đối chiếu đề xuất**, đoạn A có người đang qua đường trên vạch, còn đoạn B có người đứng chờ bên vạch. N1 mô tả vị trí vạch, N4 xác định hành động theo thời gian, N2 đề xuất thay đổi thời điểm người đi bộ bắt đầu di chuyển trong A, N3 mở đoạn và hiển thị nhãn, N5 giữ liên kết về dữ liệu gốc. Nếu thiếu dữ liệu thật, đặt `is_synthetic = true` cho mẫu minh họa và chỉ kết luận về phần đã kiểm tra được.

## Đọc lịch và xác nhận bàn giao

Mã ở cột **Người chốt** dẫn đến đúng ngày trong `task.md` của nhóm. Chẳng hạn, T1-02 là thành viên 02 của N1. Người chốt kiểm tra kết quả của nhóm. Cột **Bên trao đổi** chỉ ai gửi cho ai (→) hoặc hai bên cùng xác nhận (↔). Mốc trong buổi là đề xuất điều phối theo ngày làm việc, có thể dịch chuyển nếu vẫn giữ thứ tự giao trước, kiểm tra sau.

<a id="phoi-hop" name="phoi-hop"></a>

### Quy ước về mẫu và trách nhiệm

Để **kiểm tra kết nối**, N5 chuẩn bị bản kê của đoạn A ở ít nhất ba thời điểm liên tiếp, mỗi thời điểm có tham chiếu ảnh, lượt quét LiDAR, tư thế xe và hiệu chuẩn tương ứng. Đoạn B cần chuỗi ảnh có thời gian để đối chiếu người đứng chờ. Ghi rõ kênh thiếu. Nếu không có cảnh đủ cảm biến, dùng một bộ mẫu giả lập có mã riêng thống nhất giữa các nhóm để kiểm tra cấu trúc và ghi riêng kết quả của từng nguồn thật. Chỉ so sánh tọa độ hoặc thời gian của cùng nguồn và phiên bản.

| Phần dùng chung | Người duy trì | Phần do nhóm sử dụng chịu trách nhiệm |
| --- | --- | --- |
| Bản kê và đường dẫn | T5-01 quản lý từ điển trường, T5-03 phát hành gói. Phân biệt phiên bản gói v0.1, v0.2 với `dataset_version` của nguồn, `schema_version` của cấu trúc và lần sửa nhãn của N3. | N1–N4 gửi nhu cầu và tham chiếu đến bản kê. Các nhóm chỉ tạo phần mở rộng cần cho tác vụ riêng. |
| Khung và thời gian | N5 định danh khung bằng `dataset_version`, `scene_id`, `frame_id`. Lưu `sensor_id` và `timestamp_us` riêng từng kênh theo cùng mốc thời gian trong cảnh. | N1 chọn tư thế theo thời điểm quét. N2 xử lý camera. N3 và N4 dùng cùng khung đại diện, kênh ảnh và khoảng từ `start_us` đến trước `end_us`. |
| Không gian | T1-02 giữ ví dụ số và quy ước `T_đích_nguồn`. T5-01 dẫn đến ví dụ này trong từ điển. | T2-02 kiểm tra phép chiếu lên ảnh. T3-02 kiểm tra vị trí trên bản đồ. T3-03 kiểm tra hộp nhãn theo pixel ảnh gốc. |
| Sự kiện và tìm kiếm | T4-01 giữ quy tắc sự kiện. T4-03 duy trì mẫu kết quả và quy tắc gộp trùng. T4-02 tính điểm xếp hạng. | T2-07 tạo biến thể quỹ đạo theo quy tắc của T4-01. T3-04 xử lý mở đoạn và báo lỗi. N3 quản lý người sửa và lịch sử nhãn. N5 chỉ cung cấp khóa và dữ liệu nguồn. |

Để giữ **một kết quả cho mỗi phép thử**, N3 ghi quan sát trên phiếu của bên cung cấp mẫu. T1-05 giữ phiếu bản đồ, T4-03 giữ phiếu mở đoạn. T5-03 theo dõi phản hồi qua bốn đầu mối ở bảng trên. Nếu nhiều nhóm thấy cùng lỗi, gộp vào một mục và gắn các minh chứng liên quan.

Mỗi phiếu ghi mã mẫu, phiên bản, kết quả mong đợi, quan sát, cách thử, liên kết minh chứng và trạng thái **đạt / chưa đạt / chờ đầu vào**. Ngày 5 và 8, bốn đầu mối gửi trạng thái cho T5-03 đầu giờ chiều, kể cả khi đang chờ. T5-02 kiểm tra lỗi dữ liệu, nhóm sở hữu bước bị lỗi chịu trách nhiệm sửa. Ghi người xử lý và thời điểm thử lại. Có thể chốt sổ bàn giao khi đã ghi đủ trạng thái. Chỉ xác nhận phép thử đạt khi có bằng chứng.

## Tuần 1 · Khảo sát và kiểm tra dữ liệu đầu vào

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Xác định nhu cầu của từng nhóm

Buổi sáng N1–N4 gửi nhu cầu, chưa cần chọn được dữ liệu thật. Buổi chiều T5-03 kiểm tra quyền đọc và gửi một đường dẫn mẫu, hoặc bộ số liệu minh họa nếu chưa có nguồn.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-05](HDMap%20Generation/task.md#ngay-1) | Lớp bản đồ dự kiến, nguồn ứng viên và nhu cầu về LiDAR, tư thế xe, hiệu chuẩn. | T1-05 → T5-01, T3-02 | N5 xác định nguồn và khóa liên kết. N3 xác nhận lớp cần hiển thị và hệ trục mong muốn. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-1) | Danh mục ảnh, góc nhìn, nhãn người và giới hạn GPU cho ba mức thử gồm nền, quỹ đạo, ảnh chỉnh sửa. | T2-01 → T5-01 | N5 kiểm kê kênh và quyền truy cập. N2 đánh dấu mức thử còn thiếu tài nguyên. |
| [T3-01](VAM%20Tool%20Development/task.md#ngay-1) | Luồng gán nhãn và duyệt, nhu cầu mở ảnh, các lỗi thiếu ảnh, lệch khung, trùng mã. | T3-06 → T5-02 | N5 lập ca kiểm tra dữ liệu. T3-01 và T4-03 xác định người dùng cần mở đến thời điểm nào. |
| [T4-04](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-1) | Câu hỏi tìm kiếm, phác thảo A/B và dấu hiệu cần quan sát để phân biệt hai hành động. | T4-04 → T5-02, T4-01 → T5-03 | N5 dùng phác thảo để tìm đoạn phù hợp hoặc tạo ví dụ nếu chưa tiếp cận được ảnh. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-1) | Bảng nhu cầu bốn nhóm, trạng thái truy cập và nơi lấy mẫu sơ bộ cho ngày 2. | T5-03 → N1–N4 | Từng nhóm biết nguồn hoặc ví dụ được phép dùng trước khi có bản kê chính thức. |

- [ ] **Chốt ngày 1** — Bốn nhóm biết nơi lấy mẫu sơ bộ hoặc dữ liệu minh họa. Ghi quyền truy cập, phần còn thiếu và người theo dõi.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Thống nhất thời gian, hệ trục và dấu hiệu nhận biết sự kiện

Buổi sáng, N1 chuyển ví dụ hình học cho N2, N3 và N5. Buổi chiều các nhóm kiểm tra ví dụ trong khi N5 hoàn thiện từ điển. Các nhóm dùng từ điển vào sáng ngày 3.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-02](HDMap%20Generation/task.md#ngay-2) | Một điểm ở trước camera, sơ đồ cảm biến → xe → thế giới, thông số camera và ma trận tính bằng tay. | T1-02 → T2-02, T3-02, T5-01 | N2 tính vị trí trên ảnh, N3 kiểm tra trục, N5 ghi tham chiếu vào từ điển. |
| [T2-02](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-2) | Phép chiếu một điểm lên ảnh, ba trạng thái của một người và bảng điều kiện chạy hai hướng dựng cảnh. | T2-02 ↔ T1-02 | Đối chiếu hướng nhìn và chiều ma trận. T2-07 dùng quy tắc sự kiện của N4 để vẽ dòng thời gian. |
| [T3-06](VAM%20Tool%20Development/task.md#ngay-2) | So sánh hai công cụ, phác thảo khung nhìn 2D, 3D và trục thời gian. | T3-02 ↔ T1-02 | Xác nhận điểm mốc, gốc và hướng trục. Ghi các trường còn thiếu vào yêu cầu ngày 3. |
| [T4-01](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-2) | Định nghĩa đang qua đường, đứng chờ và mất quan sát, kèm phản ví dụ. | T4-01 ↔ T2-07 | Hai nhóm đánh dấu cùng mốc bắt đầu và kết thúc nếu quan sát đủ, hoặc ghi chưa rõ. |
| [T5-01](Data%20Engineering%20%26%20Quality/task.md#ngay-2) | Từ điển dữ liệu sơ bộ có `scene_id`, `frame_id`, `sensor_id`, `timestamp_us`, `calibration_id` và thời gian riêng của mỗi kênh. | T5-01 → N1–N4 | Cuối ngày phân phối ví dụ ghép ảnh với lượt quét. Mỗi nhóm kiểm tra khóa trong yêu cầu sáng ngày 3. |

- [ ] **Chốt ngày 2** — Mọi nhóm có cùng ví dụ về khóa và thời gian. N2, N3 có điểm mốc để kiểm tra. N2 và N4 có quy tắc xử lý ca bị che khuất.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Chốt trường dữ liệu và cách mở đoạn

Buổi sáng bốn nhóm thử tra khóa từ ví dụ ngày 2 và gửi T5-01 phần dữ liệu nguồn mình cần. T4-03 giao T3-04 một kết quả minh họa. Buổi chiều N5 xác nhận ánh xạ và chốt đoạn A/B hoặc phương án thay thế.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-05](HDMap%20Generation/task.md#ngay-3) | Bảng trường cho quỹ đạo, lượt quét, hệ trục, hiệu chuẩn và nhãn bản đồ tham chiếu. | T1-05 → T5-01 | Đánh dấu trường có sẵn, trường phải tính và phương pháp bị ảnh hưởng nếu thiếu. |
| [T2-01](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-3) | Ba bản ghi ảnh mẫu, tách đầu vào dựng nền khỏi vị trí, mã người và nhãn dùng để chỉnh chuyển động. | T2-01 → T5-01 | Ưu tiên trường cần để đọc ảnh và tư thế trước khi bổ sung thông tin cho vật thể động. |
| [T3-04](VAM%20Tool%20Development/task.md#ngay-3) | Kênh ảnh, kích thước gốc và khóa để liên kết nhãn. N3 tự thiết kế hộp, phiên bản nhãn và người sửa. | T3-04 → T5-01 | N5 xác nhận khóa ảnh. N3 thử mở đúng khung bằng ví dụ T4-03 gửi. |
| [T4-03](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-3) | Truy vấn nháp, mẫu kết quả có khóa khung, kênh ảnh, khoảng thời gian, điểm và bằng chứng. | T4-03 → T3-04, T5-01 | N3 dùng ví dụ ngày 3 để thử lỗi thiếu khung ngày 5. N5 xác nhận các trường nguồn. N4 tự tính điểm và chọn khung. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-3) | Bảng ánh xạ, nơi lấy mẫu A/B, dự kiến một ca chuẩn và năm ca lỗi riêng. | T5-01, T5-02 → T5-03 → N1–N4 | Chốt mã mẫu, kênh thật, phần giả lập và nguồn bổ sung nếu thiếu. N4 xác nhận hai câu thử trên A/B. |

- [ ] **Chốt ngày 3** — Các nhóm tra được mã hoặc biết dữ liệu nào còn thiếu. N3 có mẫu kết quả từ N4. N1, N2 có ba mốc ở A và N4 có A/B hoặc hai ví dụ minh họa.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Chuyển mẫu hình học và phát hành v0.1

Các nhóm dùng mẫu đã chọn cuối ngày 3. N1 gửi hình học minh họa trước trưa. Trong khi các nhóm thử riêng, N5 hoàn thiện v0.1 để giao cuối ngày.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-03](HDMap%20Generation/task.md#ngay-4) | Ba lượt quét hoặc mẫu mô phỏng, một mốc tĩnh và một đối tượng bản đồ có mã, lớp, đỉnh, hệ trục và đơn vị. | T1-05 → T3-02 | N3 dùng điểm mốc tính tỷ lệ và vị trí trên khung nhìn từ trên xuống. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-4) | Tách ảnh kiểm tra nếu đủ dữ liệu, rà môi trường hai công cụ, chuẩn bị ba mặt nạ và chuỗi vị trí. | Nội bộ N2 | Ghi bước chạy được và lỗi đầu tiên. Ba ảnh chung chỉ dùng kiểm tra đầu vào, chưa đủ để kết luận chất lượng tái dựng. |
| [T3-01](VAM%20Tool%20Development/task.md#ngay-4) | Bản phác giao diện, cặp yêu cầu và phản hồi API, ví dụ đổi tỷ lệ và trường hợp hai người cùng sửa. | T3-02 ↔ T1-05 | Kiểm tra lại gốc, chiều trục và tỷ lệ trên ví dụ của N1 trước khi chốt cách hiển thị. |
| [T4-04](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-4) | Hai phiếu chấm độc lập cho ít nhất bốn cặp truy vấn và đoạn, kèm quy tắc gộp kết quả trùng. | Nội bộ N4 | Ghi bất đồng và sửa định nghĩa trước khi gửi lại quy tắc sự kiện cho N2 ngày 5. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-4) | **Gói v0.1** có bản kê A/B, từ điển, liên kết tệp hoặc mẫu minh họa, cách mở, giới hạn và phiếu kiểm. | T5-03 → T1-05, T2-01, T3-06, T4-03 | Đầu mối nhận cùng phiên bản và mẫu cần mở. N5 giữ riêng các biến thể lỗi. |

- [ ] **Chốt ngày 4** — N3 nhận ví dụ hình học. N5 ghi nơi lấy v0.1, mã mẫu và tình trạng nhận của từng nhóm. Tách mẫu thật và mẫu giả lập.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Đọc v0.1 và tổng kết nghiên cứu

Buổi sáng thử v0.1. Đầu giờ chiều bốn đầu mối chuyển kết quả hoặc lý do chưa thử cho T5-03. Buổi chiều N5 phân loại lỗi trong khi các nhóm hoàn thiện báo cáo tuần 1.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-01](HDMap%20Generation/task.md#ngay-5) | Kết quả nối lượt quét với tư thế, hiệu chuẩn và lớp tham chiếu. Nêu khả năng dùng tư thế có sẵn hoặc SLAM. | T1-05 → T5-03 | N5 xác định thiếu dữ liệu gốc, sai đơn vị hay thiếu liên kết tới tư thế xe. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-5) | Khả năng đọc ảnh và camera. Đối chiếu mã ảnh với nguồn mặt nạ và quỹ đạo riêng của N2. | T2-01 → T5-03 | Chỉ báo lỗi dữ liệu nguồn cho N5. T2-07 nhận quy tắc của T4-01 trước khi chọn biến thể. |
| [T3-06](VAM%20Tool%20Development/task.md#ngay-5) | N3 dùng lịch sử giả lập để gán và duyệt trên bản phác. Kiểm tra thiếu khung bằng ví dụ N4 giao ngày 3. | T3-06 → T5-03 | T3-01 gán, T3-05 duyệt. T3-04 giữ lỗi mở đoạn. T3-06 báo N5 lỗi tra ảnh. |
| [T4-01](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-5) | Phiếu đọc đoạn và mốc bằng chứng. Quy tắc sự kiện đã sửa cho ca đứng chờ, qua đường hoặc chưa rõ. | T4-03 → T5-03 và T4-01 → T2-07 | N5 sửa liên kết hoặc thời điểm. N2 dùng định nghĩa đã thống nhất để chọn biến thể ngày 6. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-5) | Một mục cho mỗi lỗi, liên kết tới bốn phiếu, mức ưu tiên và thay đổi dự kiến cho v0.2. | T5-03 ↔ T5-02 | T5-02 xác minh lỗi nguồn. T5-03 chuyển lỗi bộ đọc hoặc ứng dụng về nhóm phát hiện và ghi hạn phản hồi. |

- [ ] **Chốt ngày 5** — Có năm bản tổng hợp nghiên cứu và trạng thái từng nhóm đối với v0.1. Mỗi lỗi chặn có ví dụ, tác động và người theo dõi.

## Tuần 2 · Thiết kế, kiểm tra liên nhóm và bàn giao

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn phương án kỹ thuật và kiểm tra tính tương thích

Buổi sáng chọn phương án từ báo cáo ngày 5. Đầu giờ chiều các cặp đối chiếu phần dùng chung. Cuối ngày T5-03 gửi mã cảnh, khung và kênh sẽ dùng với v0.2 để các nhóm chuẩn bị song song.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-05](HDMap%20Generation/task.md#ngay-6) | Đoạn dữ liệu, cách lấy tư thế, thư viện xử lý điểm, lớp bản đồ và định dạng xuất. | T1-05 ↔ T3-02 | N3 kiểm tra khả năng đọc loại hình học và hệ trục trước khi N1 chuẩn bị mẫu ngày 7. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-6) | Cấu hình, ảnh kiểm tra tách riêng, ba thời điểm thử và độ trễ của biến thể. | T2-01 ↔ T5-03, T2-07 ↔ T4-01 | Chốt nguồn thử riêng nếu A thiếu góc nhìn. Không trộn ảnh hoặc tọa độ giữa hai nguồn. |
| [T3-06](VAM%20Tool%20Development/task.md#ngay-6) | Thư viện hiển thị điểm và bản đồ, công cụ vẽ hộp, API và cách lưu nhãn. | T3-02 ↔ T1-05, T3-04 ↔ T4-03 | Xác nhận kiểu hình học, thông tin cần để mở đoạn và quy tắc khi không có kết quả. |
| [T4-02](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-6) | Hai truy vấn phát triển và bốn cặp đã chấm, cách xếp hạng và bộ đánh giá riêng nếu có. | T4-03 ↔ T3-04, T4-01 ↔ T2-07 | N3 nhận quy tắc khi ít kết quả hoặc rỗng. N2 xác nhận mốc sự kiện. Không coi A/B dùng thử là tập đánh giá độc lập. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-6) | Chọn định dạng, cách kiểm tra và phiên bản. Soạn bản nháp v0.2, gửi danh sách khóa dự kiến. | T5-03 → T1-05, T2-01, T3-06, T4-03 | N1 và N4 có khóa để chuẩn bị mẫu, N2 xác nhận dữ liệu đầu vào, N3 chuẩn bị danh sách kiểm tra. |

- [ ] **Chốt ngày 6** — Mỗi nhóm có lựa chọn chính và dự phòng. Bốn đầu mối có danh sách khóa dự kiến. Ghi riêng mọi yêu cầu chưa thể đáp ứng và mốc xem lại.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Chuyển bộ mẫu cho lần kiểm tra chung

Sáng ngày 7, N1 và N4 chuẩn bị theo các khóa đã nhận. **T5-03 gửi v0.2 trước trưa**. Đầu giờ chiều, N1 và N4 đối chiếu khóa với gói vừa nhận rồi gửi mẫu cho N3. Cuối ngày N3 xác nhận riêng từng đầu vào. N2 chuẩn bị phép thử độc lập.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-02](HDMap%20Generation/task.md#ngay-7) | Mẫu bản đồ đúng, một mẫu lỗi và phiếu có điểm, hệ trục, tỷ lệ và vị trí hiển thị mong đợi. | T1-05 → T3-02 | Kiểm tra khóa v0.2 trước khi ghép lớp. N3 sẽ điền vị trí thực tế vào cùng phiếu ngày 8. |
| [T2-02](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-7) | Cấu hình bộ đọc, ba ảnh và mặt nạ tương ứng, cặp kịch bản gốc và biến thể. | Nội bộ N2 | Tra ba mốc trong v0.2. Nếu nguồn thay đổi, tính lại kết quả dự kiến, tránh so điểm thuộc hai cảnh khác nhau. |
| [T3-04](VAM%20Tool%20Development/task.md#ngay-7) | Kiến trúc, API và ba trạng thái nhận mẫu. T3-02 nhận bản đồ, T3-04 nhận phản hồi, T3-06 nhận bản kê. | T3-02, T3-04 → T3-06 | Kiểm tra phiên bản, mã cảnh, kênh và thời điểm. Ghi riêng phần phải chờ, phần vẫn có thể thử. |
| [T4-03](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-7) | Một kết quả mẫu có khung và khoảng thời gian đích, một danh sách rỗng và phiếu mở đoạn. | T4-03 → T3-04 | Dùng làm dữ liệu cố định để thử điều hướng ngày 8, độc lập với thứ hạng mô hình. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-7) | **Trước trưa** gửi v0.2, bảng thay đổi, mã chính thức và phiếu kiểm. Giữ v0.1 để đối chiếu. | T5-03 → T1-05, T2-01, T3-06, T4-03 | Bên nhận so khóa với ngày 6. Nếu thay đổi, dùng bảng ánh xạ để cập nhật mẫu hoặc báo chờ. |

- [ ] **Chốt ngày 7** — N3 ghi đủ ba trạng thái nhận. Khi v0.2 đến muộn, N1 và N4 gửi mẫu nháp ghi rõ phiên bản đã dùng, rồi kiểm tra lại khóa trước khi thử liên nhóm.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Thử trên v0.2 và trả kết quả về nguồn

Buổi sáng N3 dùng mẫu cố định ngày 7 để thử bản đồ và mở đoạn. N4 thử xếp hạng song song. Trước trưa N3 điền quan sát vào hai phiếu gốc. Đầu giờ chiều các đầu mối chuyển T5-03 tình trạng đọc v0.2. Buổi chiều phân loại lỗi và hẹn thử lại.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-03](HDMap%20Generation/task.md#ngay-8) | Kết quả ghép ba lượt quét, sai lệch mốc tĩnh và kết luận trên phiếu bản đồ của N1. | T3-02 → T1-05 → T5-03 | T1-05 đối chiếu cùng gốc và tỷ lệ. Tách sai số ghép điểm với sai lệch hiển thị, chỉ chuyển lỗi nguồn cho N5. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-8) | Kết quả nạp ba thời điểm, phép chiếu, mặt nạ và quỹ đạo trước, sau chỉnh sửa. | T2-01 → T5-03 | Báo trạng thái truy cập. Phân biệt dữ liệu thiếu với thiếu GPU hoặc thiếu nhãn do N2 tạo. Chưa cần huấn luyện xong. |
| [T3-06](VAM%20Tool%20Development/task.md#ngay-8) | Kiểm tra hình học đúng và lỗi. Thử kết quả có khung, rỗng, sai khóa. Thử đọc lại hộp và hai phiên cùng sửa. | T3-02 → T1-05, T3-04 → T4-03, T3-06 → T5-03 | N3 ghi trên phiếu N1, N4 rồi dẫn lại trong báo cáo. Tách bước đã chạy, mô phỏng và còn chờ. |
| [T4-03](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-8) | Một phiếu mở đoạn và một bảng xếp hạng hai truy vấn phát triển trên cùng bộ ứng viên. | T3-04 → T4-03 → T5-03 | Đối chiếu khung N3 mở với phản hồi cố định. T4-04 chấm thứ hạng độc lập, chỉ dùng các cặp đã xác nhận. |
| [T5-02](Data%20Engineering%20%26%20Quality/task.md#ngay-8) | Trạng thái bốn nhóm, kết quả sáu ca kiểm tra và danh sách lỗi cần thử lại. | T5-03 ↔ T5-02, T5-03 → đầu mối N1–N4 | Gom lỗi trùng, xác định nơi sửa, người thử lại và mẫu đối chiếu. Nếu cần sửa gói, tạo bản sửa có mã riêng. |

- [ ] **Chốt ngày 8** — Hai phiếu có kết quả hoặc lý do chờ, bốn nhóm có trạng thái. Mỗi lỗi được giao một người xử lý. Giữ lịch sáng ngày 9 cho lỗi chặn đã có cách sửa.

**Nếu thiếu một phần đầu vào**, N3 thử mở đoạn khi đã có mẫu tìm kiếm, hoặc kiểm tra điểm mốc riêng khi đã có hình học. Nếu v0.2 đến muộn, các nhóm có thể thử trước bằng v0.1 và ghi đúng phiên bản. Giữ các phép kiểm v0.2 ở trạng thái chờ đến khi thử lại. N2 thiếu GPU vẫn có thể kiểm tra cấu trúc, phép chiếu và quỹ đạo.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Thử lại lỗi chặn và chốt tiêu chí nghiệm thu PoC

Buổi sáng, bên có bản sửa báo mã và phần thay đổi. Bên nhận thử lại đúng ca lỗi trên cùng mẫu, bổ sung kết quả vào phiếu gốc. Nếu chưa có bản sửa, giữ trạng thái mở và hẹn lại. Buổi chiều chốt tiêu chí bằng các quan sát hiện có.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Bên nhận kiểm tra hoặc dùng vào việc gì |
| --- | --- | --- | --- |
| [T1-04](HDMap%20Generation/task.md#ngay-9) | Kết quả thử lại điểm mốc nếu cần. Tiêu chí cho quỹ đạo, độ khớp điểm và hình học. | T1-05 ↔ T3-02 | Tách độ lệch trên bản đồ theo mét khỏi sai số hiển thị theo pixel. N1 xác nhận lỗi biến đổi, N3 xác nhận lỗi hiển thị. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-9) | Kết quả đọc lại dữ liệu bị chặn nếu có. Tiêu chí về ảnh, chi phí và chuyển động. | T2-01 ↔ T5-02, T2-07 ↔ T4-01 | Xác nhận mốc sự kiện, người được chỉnh và biên đoạn. Chỉ chấm ảnh khi có cặp đối chiếu hợp lệ. |
| [T3-06](VAM%20Tool%20Development/task.md#ngay-9) | Ca mở đúng đoạn, giữ tọa độ hộp, kiểm tra quyền và tránh ghi đè. | T3-04 ↔ T4-03, T3-06 ↔ T5-03 | Bổ sung kết quả thử lại vào phiếu ngày 8. Chốt cách báo mã sai, thiếu khung, mất kết nối và phiên bản cũ. |
| [T4-04](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-9) | Cách chấm kết quả rỗng, nhãn sự kiện, thứ hạng và độ trễ. | T4-03 ↔ T3-04, T4-01 ↔ T2-07 | Đối chiếu khung thực mở tách khỏi thứ hạng. Nêu câu chưa đủ đáp án và thời điểm bổ sung. |
| [T5-02](Data%20Engineering%20%26%20Quality/task.md#ngay-9) | Phiên bản đã thử, kết quả xác nhận sau sửa, điều kiện chặn hoặc cảnh báo và cách quay lui. | T5-02 ↔ đầu mối N1–N4, T5-03 → N1–N4 | Khóa danh sách minh chứng cho ngày 10. Mỗi lỗi chưa giải quyết có một chủ trì, tác vụ bị ảnh hưởng và lịch kiểm tra tiếp. |

- [ ] **Chốt ngày 9** — Phân biệt ca đã kiểm tra lại, ca đang chờ và tiêu chí cho tuần 3–4. Ghi dữ liệu, cách đo, điều kiện đạt, người đánh giá và cách xác lập các ngưỡng chưa đủ cơ sở.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Bàn giao hồ sơ và xác định việc đầu tiên của tuần 3

Trước buổi review, mỗi nhóm liên kết minh chứng đã chốt ngày 9 với năm nội dung gồm nghiên cứu, lựa chọn dữ liệu và công cụ, kiến trúc hoặc phương pháp, rủi ro và phương án dự phòng, tiêu chí nghiệm thu PoC. Sau buổi review, ghi các thay đổi và giao người xử lý. Nếu chưa họp, chia sẻ hồ sơ và ghi riêng quyết định chờ mentor.

| Người chốt | Đầu ra của nhóm | Bên trao đổi | Cách dùng ở tuần 3 |
| --- | --- | --- | --- |
| [T1-05](HDMap%20Generation/task.md#ngay-10) | Mẫu hình học, ví dụ đổi trục và phiếu bản đồ đã cập nhật. Tách kết quả gán tay, tự động và minh họa. | T1-05 → T3-02, T1-02 → T2-02 | N3 giữ mẫu và phiếu. N2 giữ điểm tham chiếu. N1 triển khai phép ghép và so lại với ví dụ ngày 8. |
| [T2-08](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ngay-10) | Cấu hình, danh sách ảnh tách riêng, kịch bản gốc và biến thể kèm giới hạn thực nghiệm. | T2-07 → T4-01 | N4 kiểm tra mốc dịch và mã người. N2 chuẩn bị nạp cảnh hoặc xử lý điều kiện còn thiếu. |
| [T3-06](VAM%20Tool%20Development/task.md#ngay-10) | Bản phác, API, mô hình dữ liệu và liên kết đến hai phiếu chung cùng kết quả đọc v0.2. | T3-02 → T1-05, T3-04 → T4-03, T3-06 → T5-03 | N3 xác nhận hành vi giao diện và cách tái hiện lỗi. Các bên dùng lại phiếu đã cập nhật. |
| [T4-04](Scene%20Intelligence%20%26%20Retrieval/task.md#ngay-10) | Bộ truy vấn và cách chấm, mẫu kết quả và quy tắc sự kiện. Giữ đáp án riêng khỏi dữ liệu tạo chỉ mục. | T4-03 → T3-04, T4-01 → T2-07 | N3 dùng mẫu mở đoạn. N2 dùng quy tắc đã chốt. N4 bổ sung tập đánh giá nếu A/B chỉ đủ thử quy trình. |
| [T5-03](Data%20Engineering%20%26%20Quality/task.md#ngay-10) | Đặc tả, v0.1, v0.2, mã bản sửa nếu có và bảng tương thích sau đối chiếu. | T5-03 → T1-05, T2-01, T3-06, T4-03 | Mỗi nhóm xác nhận phiên bản sẽ dùng, lỗi chặn và việc có thể bắt đầu. N5 ưu tiên bộ đọc và kiểm tra khóa. |

- [ ] **Chốt ngày 10** — Mỗi nhóm có một đầu việc khởi động tuần 3 kèm người, phiên bản và nguồn nhận. Kết quả chưa kiểm chứng hoặc chờ mentor có người theo dõi và ngày rà lại.

**Hồ sơ và người phụ trách từng mục** · [Nhóm 1](HDMap%20Generation/task.md#ban-giao) · [Nhóm 2](3D%20Neural%20Rendering%20%26%20Scenario%20Generation/task.md#ban-giao) · [Nhóm 3](VAM%20Tool%20Development/task.md#ban-giao) · [Nhóm 4](Scene%20Intelligence%20%26%20Retrieval/task.md#ban-giao) · [Nhóm 5](Data%20Engineering%20%26%20Quality/task.md#ban-giao)

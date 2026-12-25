# Nhóm 4 · Scene Intelligence & Retrieval

[Đối chiếu từng CV và BG với sản phẩm Phase 1](Phase-1.md). Phần dưới đây giữ lịch và điều kiện bàn giao ban đầu.

**10 ngày đầu · 4 thành viên · Giai đoạn nghiên cứu và khảo sát kỹ thuật**

Google Sheets nội bộ **Nhóm 4 – Tiến độ 10 ngày đầu** · [Hồ sơ T4-01](T4-01.md) · [Hồ sơ T4-02](T4-02.md) · [Hồ sơ T4-03](T4-03.md) · [Hồ sơ T4-04](T4-04/ho-so-T4-04.md) · [Lịch cá nhân của trưởng nhóm](T4-04.md) · [Bắt đầu ngày 1](Ngay-01/Huong-dan.md) · [Hồ sơ ngày 10](#ban-giao)

**Bắt đầu từ [kế hoạch nghiên cứu và sáu đầu ra](Nghien-cuu/README.md).** Mỗi người chọn ngày, mở [nguồn đọc theo vai trò](Nghien-cuu/05-bao-cao.md#ly-thuyet), bổ sung minh chứng vào tài liệu tương ứng rồi đối chiếu giờ bàn giao tại đây. Hai trang dùng chung mã CV và BG.

## Một kiến trúc độc lập, hai PoC trình diễn riêng

[Thiết kế 6 + 1](Team4_Research_and_Technical_Design.md#ch12) · [Lệnh kiểm tra trên CPU và báo cáo D3](../poc/README.md)

| Tầng | Phụ trách | Bằng chứng cần bàn giao |
| --- | --- | --- |
| 01–02 · Nguồn và chuẩn hóa | T4-03, T4-01 rà | Quyền, khóa, đồng hồ, ánh xạ D1, mốc truy ngược |
| 03 · Hiểu cảnh ngoại tuyến | T4-01, T4-02 thử encoder | Thứ tự sự kiện, bốn nhóm cảnh, mô tả PoC 1 và đề xuất riêng |
| 04 · Lưu trữ | T4-03 | Bản kê phiên bản và tập tách theo cảnh gốc, metadata, chứng cứ và khóa vector khi bật encoder |
| 05 · Truy xuất | T4-02, T4-01 kiểm diễn biến | PoC 2 trả đoạn, trạng thái từng điều kiện, điểm và lý do |
| 06 · Đánh giá | T4-04 điều phối, T4-01 chấm độc lập, T4-02 lưu hạng, T4-03 khóa nguồn | D3 gồm bộ câu, phiếu riêng, kết quả thô, năm chỉ số, đối chứng và giới hạn |
| 07 · Mở rộng sau dự án | T4-03, T4-04 | Mẫu bản kê, kiểm quyền và điều kiện tuyển dữ liệu. Huấn luyện và benchmark bên ngoài nằm ngoài phạm vi sáu tuần |

Nhóm 4 tự chọn và đọc dữ liệu, mô tả cảnh, xây chỉ mục, tìm kiếm, xem lại kết quả và đánh giá. Mọi đầu vào, định dạng và mốc kiểm tra do bốn thành viên quản lý. Chỉ phần báo cáo cuối đợt hướng tới mentor.

| Chức năng | Đầu vào và kết quả người dùng cần | Câu hỏi khi kiểm tra |
| --- | --- | --- |
| **PoC 1 · Scene-to-Text** · Mô tả cảnh kiểu CoVLA | Từ video hoặc chuỗi ảnh, tạo mô tả tự nhiên và bản ghi có cấu trúc về bối cảnh, đối tượng, tương tác, diễn biến, hành vi xe Ego và khuyến nghị. | Mỗi nhận xét dựa vào đâu? Có bỏ sót sự kiện hay đảo thứ tự không? Có lẫn hành động quan sát được với khuyến nghị không? |
| **PoC 2 · Text-to-Scene** · Tìm cảnh bằng ngôn ngữ tự nhiên | Từ câu hỏi, trả về các đoạn phù hợp theo thứ hạng, có mã nguồn, khoảng thời gian, khung đại diện và lý do. Đưa cả tình huống hiếm, khó và nhiều tương tác vào bộ thử. | Có đúng hành động, đúng đối tượng và đúng lúc không? Có trả lặp một sự kiện hay bỏ sót cảnh phù hợp không? |

**Mốc ngày 10** là bộ hồ sơ giúp nhóm bắt tay triển khai. Tuần 3–4 mới tập trung xây PoC chạy được và kiểm tra thủ công. Tuần 5–6 trình diễn tìm cảnh hiếm và mô tả kiểu CoVLA, đo hiệu quả trên tập đủ căn cứ. Trong 10 ngày đầu, một phép thử nhỏ giúp kiểm tra cách làm. Ghi rõ phần mới thiết kế, thử bằng tay hoặc đã chạy trên mô hình.

## Phân công trong 10 ngày đầu

| Mã | Phạm vi | Tài liệu người này quản lý |
| --- | --- | --- |
| **T4-01** | Hiểu cảnh, phát hiện, theo dõi, diễn biến theo thời gian, chú thích ảnh, mô hình thị giác – ngôn ngữ (VLM) và thị giác – ngôn ngữ – hành động (VLA). | Quy tắc sự kiện, định dạng mô tả kiểu CoVLA, ví dụ có bằng chứng và phiếu kiểm tra mô tả. |
| **T4-02** | Câu truy vấn, biểu diễn đa phương thức (embedding), lấy mẫu khung, độ tương đồng và xếp hạng. | So sánh CLIP, SigLIP2, các ứng viên video, tìm theo từ khóa và ngữ nghĩa. Xác nhận phiên bản Qwen4 và điều kiện dùng trước khi thử. |
| **T4-03** | Khảo sát nguồn, chuẩn hóa dữ liệu trong nhóm, thiết kế chỉ mục và cơ sở dữ liệu vector, lọc, gộp, mở đoạn. | Bản kê mẫu, ma trận ba bộ dữ liệu, sơ đồ xử lý, mẫu kết quả và cách tái hiện. |
| **T4-04 · Lead** | Phân loại cảnh, kiểm soát phạm vi, độ phủ truy vấn, đáp án tham chiếu, đánh giá hai chức năng và điều phối. | Từ điển nhãn, phiếu chấm tách khỏi chỉ mục, sổ rủi ro, điều kiện nghiệm thu và lịch tuần 3. |

## Cách làm việc

1. Mỗi ngày có bốn mã **CV**. Mỗi người ghi một đầu ra có thể kiểm tra vào cột **Minh chứng** của trang **Công việc**. Khi khảo sát công nghệ, lưu nguồn gốc, phiên bản, yêu cầu tài nguyên, giả định và lý do chọn hoặc loại.
2. Mã **BG** là lượt người nhận kiểm tra sản phẩm. Giờ dưới đây là đề xuất trong ngày. Chọn **Chờ xác nhận** khi đã chuyển tài liệu. Chỉ chọn **Hoàn thành** sau khi bên nhận xác nhận. Với dòng ghi **Nhóm 4**, người chốt ghi kết quả họp và điểm chưa thống nhất.
3. Trưởng nhóm theo dõi hằng ngày. Người chốt luân phiên kiểm tra điều kiện ở từng ngày rồi ghi kết luận, minh chứng, người xử lý và hẹn lại ở **Chốt ngày**. Giữ nguyên trạng thái thật của các mục còn mở.
4. Dùng **BDD100K, CoVLA và Waymo E2E** theo [phân công từng nguồn](Nghien-cuu/README.md#ba-nguon). Hỗ trợ cả **tiếng Việt (`vi`) và tiếng Anh (`en`)** cho truy vấn, mô tả cảnh và lý do chọn đoạn (gắn trường `language` rõ ràng cho từng bản ghi; cho phép dùng trực tiếp caption tiếng Anh gốc như trong CoVLA song song với mô tả tiếng Việt). Với từng trường, đánh dấu đã kiểm tra trên mẫu, mới thấy trong tài liệu hoặc chưa xác minh. Nếu chưa có quyền đọc, dùng dữ liệu giả lập có `is_synthetic = true` và ghi riêng trở ngại.
5. Phân biệt **dữ liệu nguồn**, **mô tả dùng để tìm**, **đáp án được kiểm tra** và **kết quả dự đoán**. Giữ riêng phiếu chấm, cột đúng/sai và mã truy vấn khỏi chỉ mục. Tách nội dung Ego quan sát được khỏi đề xuất hành động. Chỉ dùng phần quan sát để tìm sự kiện đã xảy ra.

Các giờ giao nhận, 12 câu thử, ký hiệu A/B/D, phiên bản 0.1–0.2 và cách chia vai là đề xuất của nhóm. Phiên bản 0.1–0.2 áp dụng cho tài liệu do nhóm tự soạn. Nhóm còn cần xác nhận gói dữ liệu và quyền truy cập từng nguồn, mẫu mô tả kiểu CoVLA, tài nguyên, mức chi tiết của khuyến nghị Ego và ngưỡng đạt.

<a id="lich" name="lich"></a>

## Lịch 10 ngày

| Ngày | Trọng tâm | Người chốt | Công việc | Bàn giao | Câu hỏi nghiên cứu |
| --- | --- | --- | --- | --- | --- |
| [01](#ngay-1) | Hai chức năng của PoC | T4-04 | CV01–CV04 | BG01–BG04 | [Bằng chứng cần có](Nghien-cuu/README.md#ngay-1) |
| [02](#ngay-2) | Bộ nhãn và dữ liệu | T4-01 | CV05–CV08 | BG05–BG07 | [Điều kiện gán nhãn](Nghien-cuu/README.md#ngay-2) |
| [03](#ngay-3) | Mẫu mô tả và truy vấn | T4-03 | CV09–CV12 | BG08–BG12 | [Trường cần lưu](Nghien-cuu/README.md#ngay-3) |
| [04](#ngay-4) | Chấm thử độc lập | T4-04 | CV13–CV16 | BG13–BG14 | [Bất đồng](Nghien-cuu/README.md#ngay-4) |
| [05](#ngay-5) | Rà soát tuần 1 | T4-01 | CV17–CV20 | BG15–BG17 | [Độ phủ](Nghien-cuu/README.md#ngay-5) |
| [06](#ngay-6) | Chọn hướng kỹ thuật | T4-02 | CV21–CV24 | BG18–BG20 | [Cách so sánh](Nghien-cuu/README.md#ngay-6) |
| [07](#ngay-7) | Thiết kế và cách chấm | T4-03 | CV25–CV28 | BG21–BG23 | [Cách kiểm chứng](Nghien-cuu/README.md#ngay-7) |
| [08](#ngay-8) | Thử cả hai chức năng | T4-03 | CV29–CV32 | BG24–BG27 | [Nguồn gây lỗi](Nghien-cuu/README.md#ngay-8) |
| [09](#ngay-9) | Tiêu chí và rủi ro | T4-04 | CV33–CV36 | BG28–BG32 | [Tái hiện](Nghien-cuu/README.md#ngay-9) |
| [10](#ngay-10) | Hồ sơ và kế hoạch tuần 3 | T4-04 | CV37–CV40 | BG33–BG40 | [Duyệt hồ sơ](Nghien-cuu/README.md#ngay-10) |

## Tuần 1 · Hiểu cảnh và xác định cách thu thập bằng chứng

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Chốt đầu vào và đầu ra của hai PoC trong Team 4

**Tình huống mở đầu.** A có người bước từ mép đường lên vạch. B có người đứng cạnh vạch suốt đoạn. D mất dấu người sau giây đầu. Cùng giải thích điều quan sát được rồi thử đổi yêu cầu từ “đang qua đường” (Q1) sang “đứng cạnh vạch suốt đoạn” (Q4). Dùng [phiếu mẫu hai chiều](Ngay-01/Phieu-bai-toan.md).

**Tài liệu thực hành** · [Mẫu A/B giả lập và cách chạy](samples/day01/README.md) · [CV01 – Phác thảo A/B](T4-01/Day01/README.md) · [CV02 – Phân tích năm truy vấn](T4-02/Day01/README.md)

Phiếu trên dùng ví dụ ba giây. Demo TF-IDF dùng bộ mẫu riêng có bốn khung trong bốn giây và câu hỏi Q01–Q05. Khi ghi kết quả, giữ nguyên phiên bản, mốc thời gian và câu chữ của từng bộ.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV01 | **T4-01** | Mô tả hai đoạn A/B. Tách vật thể, diễn biến, hành vi xe Ego quan sát được và hành động đề xuất. | Hai mô tả có mốc thời gian, dẫn chứng và mục chưa rõ. Không suy ra xe đã phanh từ một ảnh. |
| CV02 | **T4-02** | Tách ý định tìm kiếm thành đối tượng, hành động, vị trí và thời gian. Đổi cách diễn đạt để thử. | Năm câu Q1–Q5 gồm câu gốc, hai câu đồng nghĩa, một câu đổi hành động và một câu mơ hồ. |
| CV03 | **T4-03** | Liệt kê BDD100K, CoVLA, Waymo E2E. Kiểm tra quyền đọc hiện có và phác cách mở kết quả trong nhóm. | Ba dòng nguồn và tình trạng truy cập. Một mẫu kết quả có mã đoạn, thời gian, ảnh đại diện và lý do. |
| CV04 | **T4-04** | Chủ trì họp mở đầu. Chốt hai chức năng, người dùng, dữ liệu cần có và cách xét đúng, sai, chưa rõ. | Phiếu phạm vi, một ví dụ mỗi chiều, hai lỗi dễ nhầm và câu hỏi cần mentor quyết định. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG01 | 10:00 | T4-01 → T4-04 | Đọc được diễn biến A/B và chỉ ra điều chưa biết về Ego. Tách nhận xét thực tế khỏi đề xuất. |
| BG02 | 11:00 | T4-02 → T4-04 | Đối chiếu Q1–Q5. Xác định câu nào đảo thứ tự A/B và câu nào phải làm rõ. |
| BG03 | 14:00 | T4-03 → T4-04 | Kiểm tra đủ ba nguồn, tình trạng quyền truy cập và một kết quả truy ngược được về đoạn mẫu. |
| BG04 | 16:00 | T4-04 → Nhóm 4 | Mỗi người nhắc lại hai đầu ra của PoC và công việc ngày 2. Ghi người theo dõi từng câu hỏi mở. |

- [ ] **Chốt ngày 1 · T4-04** — Cả bốn người mô tả được A/B và giải thích cách tìm lại đoạn. Đã ghi quyền truy cập của ba nguồn và các giả định cần xác nhận. [Phần của lead](T4-04.md#ngay-1)

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Định nghĩa sự kiện và đối chiếu ba bộ dữ liệu

**Bắt đầu từ bằng chứng.** Từ vị trí người trong ảnh, thử theo dõi cùng người qua chuỗi. Với xe Ego, ghi rõ nguồn nào cho biết xe đang chuyển động. Nếu chưa đủ căn cứ kết luận tốc độ hoặc trạng thái phanh, giữ giá trị chưa rõ.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV05 | **T4-01** | Phân biệt phát hiện, theo dõi đối tượng và mô hình hóa thời gian. Xét người đứng chờ, bước đi rồi bị che. | Quy tắc xác định cùng một người, đầu và cuối sự kiện, lúc mất quan sát. Có một phản ví dụ. |
| CV06 | **T4-02** | Đối chiếu CLIP và SigLIP2 cho ảnh và câu. Khảo sát cách lấy mẫu nhiều khung để nhận biết hành động. | Bảng có nguồn, ngôn ngữ, đầu vào, chi phí dự kiến và ví dụ bỏ lỡ hành động ngắn. |
| CV07 | **T4-03** | Đối chiếu ba nguồn về video, ảnh, thời gian, nhãn, tín hiệu Ego, cách lấy mẫu và quyền sử dụng. | Ma trận ba nguồn kèm liên kết, phiên bản và trường có, thiếu hoặc chưa xác minh. Đề xuất mẫu thử. |
| CV08 | **T4-04** | Xây bộ phân loại cảnh, nhãn sự kiện và mức quan sát. Tách ca hiếm, ca khó và ca nhiều tương tác. | Từ điển nhãn bản 0.1 có dấu hiệu, phản ví dụ và cách ghi chưa rõ cho từng nhóm thuộc tính. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG05 | 10:30 | T4-01 → T4-04 | Thử áp quy tắc cho A, B và D bị che. Giữ được mốc chuyển hành động và trạng thái mất dấu. |
| BG06 | 14:00 | T4-03 → T4-04 | Đối chiếu từng nhóm nhãn với ba nguồn. Phân biệt trường có sẵn, cần suy ra và chưa kiểm tra được. |
| BG07 | 16:00 | T4-04 → T4-01 | Dùng từ điển 0.1 gán thử một sự kiện và một ca chưa rõ. Ghi chỗ dễ hiểu khác nhau để sửa ngày 3. |

- [ ] **Chốt ngày 2 · T4-01** — Có quy tắc sự kiện, từ điển nhãn và ma trận ba nguồn. Chỉ ra được tín hiệu cần cho tương tác, điều kiện giao thông, tín hiệu điều khiển và hành vi Ego. [Phần của lead](T4-04.md#ngay-2)

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Thiết kế mô tả kiểu CoVLA và bộ truy vấn

**Chuẩn bị trước khi chấm.** Dùng bản kê sơ bộ ngày 2 để dựng hai mẫu A/B đầu buổi. T4-03 kiểm tra lại mã cùng T4-04 vào buổi chiều. Nếu đổi mẫu, cập nhật cả hai phiếu và mô tả trước khi chuyển BG12. Hai phiếu có cùng nội dung cần chấm, để trống các kết luận.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV09 | **T4-01** | Khảo sát mô tả kiểu CoVLA. So sánh chú thích ảnh với mô tả video, phân biệt VLM và VLA. Soạn mẫu. | Mẫu 0.1 và hai mô tả A/B có văn bản, trường cấu trúc, mốc bằng chứng, hành vi Ego và khuyến nghị riêng. |
| CV10 | **T4-02** | Mở rộng Q1–Q5 thành 12 câu. Bao quát tương tác, điều kiện giao thông, đèn hoặc biển báo và hành vi Ego. | Bộ Q1–Q12 có loại, điều kiện khớp, câu dễ nhầm và câu dự kiến không có đáp án trong tập thử. |
| CV11 | **T4-03** | Chọn A/B từ nguồn được phép hoặc lập hai mẫu giả lập. Gắn khóa, đơn vị thời gian và kiểm tra cách mở lại. | Bản kê A/B có mã cảnh gốc, nguồn, phiên bản, kênh, khoảng xem, mốc sự kiện và cờ giả lập. |
| CV12 | **T4-04** | Chọn Q1, Q4 làm câu phát triển. Chuẩn bị chấm mô tả và bốn cặp truy vấn với A/B trên cùng phiên bản. | Hai phiếu trống giống nhau có mục bằng chứng, mốc thời gian và chưa rõ. Để riêng câu chưa dùng. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG08 | 09:30 | T4-03 → T4-01 | Kiểm tra A/B, danh sách trường nguồn và đơn vị thời gian trước khi soạn mẫu mô tả. |
| BG09 | 11:30 | T4-01 → T4-04 | Rà một mẫu mô tả 0.1. Có thể lần từng nhận xét về bằng chứng và nhận ra trường khuyến nghị riêng. |
| BG10 | 13:30 | T4-02 → T4-04 | Kiểm đủ 12 mã câu và bốn nhóm nội dung. Tách câu mơ hồ khỏi câu dự kiến không có kết quả. |
| BG11 | 14:30 | T4-03 → T4-04 | Mở lại A/B từ bản kê hoặc xem đúng dòng thời gian giả lập. Xác nhận phiên bản và nguồn. |
| BG12 | 16:00 | T4-04 → T4-01 | Kiểm tra hai người có cùng nguồn, hai mẫu mô tả cần xét và bốn cặp trống. Chưa chia sẻ đáp án. |

- [ ] **Chốt ngày 3 · T4-03** — Truy được mô tả về A/B, có 12 câu thuộc bốn nhóm và hai phiếu chấm độc lập. Đáp án nằm ngoài dữ liệu tìm kiếm. [Phần của lead](T4-04.md#ngay-3)

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Thử chấm mô tả và kết quả tìm kiếm bằng tay

**Chấm thử để sửa quy tắc.** T4-01 và T4-04 ghi riêng kết luận cho từng chi tiết mô tả và từng cặp truy vấn – đoạn. A/B là ví dụ đã thảo luận nên mức đồng thuận chỉ giúp phát hiện cách hiểu khác nhau. Khi làm đánh giá chính thức, bố trí thêm người kiểm tra trên cảnh chưa dùng để chỉnh phương pháp.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV13 | **T4-01** | Chấm riêng hai mô tả và bốn cặp Q1, Q4 với A/B. Ghi bằng chứng theo thời điểm trước khi đối chiếu. | Phiếu thứ nhất ghi chi tiết đúng, sai, thiếu, đảo thứ tự hoặc chưa rõ, kèm nguồn của từng kết luận. |
| CV14 | **T4-02** | So sánh tìm từ khóa, tìm theo mô tả và tìm ảnh bằng câu. Thử lấy mẫu đều và lấy mẫu quanh sự kiện. | Bảng ba cách tìm, hai cách lấy khung và một lỗi do câu giống từ nhưng khác hành động. |
| CV15 | **T4-03** | So sánh quét trực tiếp với cơ sở dữ liệu vector. Thiết kế bộ lọc, gộp kết quả trùng và trả danh sách rỗng. | Hai sơ đồ tìm kiếm và ví dụ một sự kiện bị trả hai lần. Ghi tiêu chí chọn theo quy mô. |
| CV16 | **T4-04** | Chấm độc lập cùng bộ với T4-01. Lưu riêng hai phiếu trước khi so sánh. Tách lỗi mô tả khỏi lỗi khớp truy vấn. | Phiếu thứ hai, số cặp trùng kết luận trên bốn cặp, bảng bất đồng và quyết định có căn cứ. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG13 | 13:30 | T4-01 → T4-04 | Chỉ mở phiếu của nhau sau khi cả hai đã lưu bản riêng. Mỗi kết luận có mốc hoặc lý do chưa rõ. |
| BG14 | 16:00 | T4-04 → T4-01 | Đối chiếu hai phiếu. Xác nhận từng chỉnh sửa cần đưa vào bộ nhãn và mẫu mô tả ngày 5. |

- [ ] **Chốt ngày 4 · T4-04** — Có hai phiếu gốc, số cặp đồng thuận, lỗi theo từng chức năng và quy tắc cần sửa. Tách kết quả minh họa khỏi kiểm chứng trên video thật. [Phần của lead](T4-04.md#ngay-4)

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Kiểm tra độ bao phủ và chọn tình huống cần bổ sung

**Mở rộng ngoài ví dụ người qua đường.** Cân nhắc xe cắt ngang trước Ego, xe dừng trước đèn đỏ, giao thông đông dưới mưa và một tương tác bị che. Ghi rõ đây là tình huống cần tìm thêm. Chỉ gọi một tình huống là hiếm khi có tập đối chiếu cùng căn cứ tần suất hoặc danh sách ưu tiên đã xác nhận.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV17 | **T4-01** | Sửa định nghĩa sự kiện và mẫu mô tả sau chấm thử. Tổng hợp bằng chứng nghiên cứu tuần 1. | Mẫu 0.2 gồm hai mô tả có căn cứ, nhật ký sửa và danh sách vấn đề cần giải quyết trong tuần 2. |
| CV18 | **T4-02** | Khảo sát mô hình thị giác – ngôn ngữ cho video và xác minh tên Qwen4 trên slide. Đối chiếu CLIP, SigLIP2. | Bảng nguồn, nhiệm vụ, giới hạn về thời gian, phần cứng và ngôn ngữ. Ghi rõ tên mô hình còn chờ xác nhận. |
| CV19 | **T4-03** | Thử ánh xạ ba nguồn vào cùng một bản kê. Xác định cách truy về cảnh gốc và trường dùng để lọc. | Bảng quy đổi ba nguồn và một ví dụ đọc lại được hoặc ghi rõ trở ngại. Liệt kê trường còn thiếu. |
| CV20 | **T4-04** | Đếm cảnh theo nhãn và rà độ phủ của 12 câu. Chọn tình huống thường, hiếm dự kiến, khó và nhiều tương tác. | Bảng có mẫu số, ca chưa rõ, khoảng trống và thứ tự bổ sung. Chưa kết luận độ hiếm từ A/B. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG15 | 13:00 | T4-03 → T4-01 | Kiểm xem mẫu mô tả 0.2 có yêu cầu trường nào chưa tìm được trong ba nguồn. Ghi cách thay thế. |
| BG16 | 14:00 | T4-02 → T4-01 | Xác nhận mỗi ứng viên dùng để sinh mô tả hay tìm kiếm, kèm nguồn và giới hạn đã biết. |
| BG17 | 15:00 | T4-04 → T4-01 | Kiểm bảng độ phủ và danh sách ca cần thêm. Ghi người tìm mẫu, nguồn dự kiến và thời hạn. |

- [ ] **Chốt ngày 5 · T4-01** — Có tổng kết tuần 1, mẫu mô tả 0.2, bộ nhãn đã sửa, bảng nghiên cứu và danh sách cảnh còn thiếu. Mọi giả định có người theo dõi. [Phần của lead](T4-04.md#ngay-5)

## Tuần 2 · Chọn phương pháp, kiểm tra và chuẩn bị triển khai

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Chọn cách tạo mô tả, tìm kiếm và chia dữ liệu

**Quyết định cần lưu.** Với mỗi chức năng, ghi ứng viên, lý do chọn, yêu cầu phần cứng, phương án có thể thử khi thiếu nguồn và điều kiện đổi hướng. Khi tách tập, giữ các đoạn cùng cảnh gốc và các câu diễn đạt lại cùng mục đích bên nhau.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV21 | **T4-01** | So sánh mô tả từ nhiều ảnh với mô hình hiểu video. Xác định khi nào cần theo dõi đối tượng hoặc tín hiệu Ego. | Phương án chính, dự phòng và biểu mẫu đầu vào, đầu ra. Nêu cách xử lý bằng chứng thiếu hoặc mâu thuẫn. |
| CV22 | **T4-02** | Chọn cách tìm từ khóa để đối chiếu và một hướng tìm theo ngữ nghĩa. Tổng hợp phương án cho ba nguồn. | Biên bản chọn phương pháp, tập mẫu, ngôn ngữ, cách lấy khung, yêu cầu máy và điều kiện đổi hướng. |
| CV23 | **T4-03** | Chọn cách lập chỉ mục, lọc và xem lại đoạn. Lập lộ trình dùng BDD100K, CoVLA, Waymo E2E theo quyền truy cập. | Sơ đồ xử lý độc lập, thứ tự thử ba nguồn, khóa tra cứu và phương án khi thiếu tài nguyên. |
| CV24 | **T4-04** | Cố định Q1, Q4 và A/B cho phát triển. Tách cảnh gốc và họ truy vấn dùng để đánh giá. Chọn K thử nghiệm. | Bản chia tập có phiên bản, đáp án riêng, số cặp chấm được và quy tắc cho câu mơ hồ, rỗng hoặc thiếu nhãn. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG18 | 10:30 | T4-01 → T4-02 | Kiểm loại mô tả nào có thể mã hóa để tìm. Loại trường khuyến nghị và đáp án khỏi phần mô tả quan sát. |
| BG19 | 13:30 | T4-03 → T4-02 | Kiểm khả năng dùng cùng tập ứng viên cho hai cách tìm và ghi rõ vai trò dự kiến của từng nguồn. |
| BG20 | 15:00 | T4-04 → T4-02 | Chốt danh sách thử, K và phạm vi so sánh. Chỉ chuyển mã đoạn và câu truy vấn, giữ riêng đáp án. |

- [ ] **Chốt ngày 6 · T4-02** — Chọn có căn cứ cách mô tả, cách tìm đối chứng và cách tìm ngữ nghĩa. Có kế hoạch cho ba nguồn, quy tắc chia tập và phương án khi thiếu tài nguyên. [Phần của lead](T4-04.md#ngay-6)

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Nối hai chức năng bằng định dạng chung và chốt cách chấm

**Kiểm tra đường đi của dữ liệu.** Bạn đọc nhập câu hỏi, nhận mã đoạn và có thể lần về bằng chứng. Tách khoảng xem lại khỏi khoảng sự kiện. Trước khi thử xếp hạng, ghi rõ cách đếm kết quả trùng và khi nào cho phép trả rỗng.

**Kiểm tra khả năng mở rộng.** Trên sơ đồ CV27, thử thay nguồn video hoặc cách xếp hạng. Chỉ ra bước nào cần sửa và cách giữ nguyên mã đoạn, mốc bằng chứng và phiếu chấm. Nếu cần đổi nghĩa của một trường, ghi phiên bản mới và cách đọc lại dữ liệu cũ.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV25 | **T4-01** | Viết hai mô tả đầu vào tìm kiếm theo mẫu 0.2 từ bằng chứng A/B. Tách nguồn thật, mô tả tay và kết quả mô hình. | Hai bản ghi có văn bản, dòng thời gian, đối tượng, tương tác và Ego. Không chứa mã câu hay đáp án. |
| CV26 | **T4-02** | Thiết kế phép thử từ khóa và ngữ nghĩa trên cùng đầu vào. Chuẩn bị cách ghi điểm theo khung và theo đoạn. | Mẫu bảng điểm theo phương pháp, mã đoạn và thứ hạng. Có cách xử lý hòa điểm và cách ghi cấu hình. |
| CV27 | **T4-03** | Thiết kế luồng từ nguồn tới mô tả, chỉ mục, truy vấn và phát lại. Kiểm hai bản ghi theo mẫu 0.2. | Sơ đồ PoC, ví dụ trả đoạn và trả rỗng. Mở đúng khoảng xem, nhận diện sai khóa và gộp khung trùng. |
| CV28 | **T4-04** | Soạn tiêu chí chấm hai chức năng. Chọn đơn vị sự kiện, cách ghép khoảng và cách xử lý khi thiếu bằng chứng. | Phiếu chấm mô tả và tìm kiếm bản 0.1. Có ví dụ mô tả thiếu sự kiện, đảo thứ tự và kết quả trùng. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG21 | 11:00 | T4-01 → T4-03 | Đọc lại hai bản ghi. Kiểm mã đoạn, khoảng sự kiện, trường Ego, cờ giả lập và phần được lập chỉ mục. |
| BG22 | 14:00 | T4-04 → T4-03 | Thử ghép hai kết quả với một sự kiện. Đồng ý cách tính một lần đúng và tách khoảng xem khỏi khoảng chấm. |
| BG23 | 16:00 | T4-03 → T4-02 | Mở đúng bản ghi A/B và trường văn bản dùng tìm kiếm. Cố định phiên bản đầu vào cho cả hai phương pháp. |

- [ ] **Chốt ngày 7 · T4-03** — Theo được đường đi từ video đến mô tả rồi từ câu hỏi về đoạn. Mẫu rỗng, khóa sai, trùng sự kiện và phiếu chấm đều có cách xử lý. [Phần của lead](T4-04.md#ngay-7)

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Thử một vòng nhỏ và truy nguyên lỗi

**Một vòng thử có giới hạn.** Nếu chưa có mô hình, thử trên mô tả thủ công bằng từ khóa và diễn giải cách chấm trên giấy. Nếu chưa có video, kiểm tra liên kết logic trên bản ghi giả lập. Không báo số đo chất lượng mô hình từ ví dụ dựng tay.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV29 | **T4-01** | Kiểm thủ công hai mô tả ngày 7 với nguồn. Nếu có mô hình, lưu riêng đầu ra thô, cấu hình và phiên bản. | Bảng đối chiếu từng nhận xét với bằng chứng, sự kiện bị sót, lỗi thứ tự và thông tin Ego cần xác minh. |
| CV30 | **T4-02** | Thử Q1, Q4 trên bản ghi cố định. Chạy từ khóa và ngữ nghĩa nếu đủ điều kiện, ghi rõ phương pháp chưa chạy. | Bảng điểm và thứ hạng theo phương pháp, cấu hình và giới hạn. Không tạo điểm mô hình giả. |
| CV31 | **T4-03** | Kiểm tra mã, khoảng thời gian và cách xem lại. Thử một kết quả hợp lệ, một danh sách rỗng và một mã sai. | Nhật ký ba ca, liên kết tới nguồn hoặc ví dụ minh họa. Tách lỗi xem lại khỏi lỗi xếp hạng. |
| CV32 | **T4-04** | Chấm hai mô tả và bốn cặp phát triển. So sánh với bằng chứng đã khóa và ghi giới hạn từng phép đo. | Hai bảng chấm, danh sách lỗi, người xử lý và lịch thử lại. Phân biệt số đo thật với bài tính minh họa. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG24 | 10:30 | T4-01 → T4-04 | Đối chiếu từng nhận xét với mốc nguồn. Ghi riêng khuyến nghị, lỗi suy diễn và sự kiện bị bỏ sót. |
| BG25 | 13:00 | T4-02 → T4-04 | Kiểm cùng câu, cùng tập ứng viên và cấu hình trước khi mở đáp án. Phương pháp chưa chạy phải ghi rõ. |
| BG26 | 14:00 | T4-03 → T4-04 | Đối chiếu ba ca mở kết quả. Ghi lỗi sai mã, sai khung hay sai nội dung truy vấn vào đúng mục. |
| BG27 | 16:00 | T4-04 → T4-03 | Rà hai bảng chấm và phân người xử lý từng lỗi trước sáng ngày 9. Nêu rõ giới hạn của mẫu nhỏ. |

- [ ] **Chốt ngày 8 · T4-03** — Có bằng chứng kiểm tra mô tả và thứ hạng, hoặc ví dụ tính tay ghi rõ giới hạn. Mỗi lỗi đã có người xử lý và lịch xem lại. [Phần của lead](T4-04.md#ngay-8)

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Thử lại, thống nhất tiêu chí nghiệm thu và rủi ro

**Tái hiện trước khi kết luận.** Giữ nguyên mẫu và thay từng yếu tố để tìm lỗi nằm ở nguồn, mô tả, truy xuất, mở đoạn hay đáp án. Ghi rõ phép đo nào chưa có mẫu số đủ tin cậy. Xem [quy tắc chấm và rủi ro](T4-04.md#nghiem-thu).

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV33 | **T4-01** | Xem lại lỗi mô tả và hoàn thiện hướng dẫn kiểm tra thủ công. Chấm riêng độ đúng, đủ sự kiện và trình tự. | Phiếu có ví dụ, nguồn, mẫu số và cách ghi chưa rõ. Khuyến nghị Ego có mục đánh giá riêng. |
| CV34 | **T4-02** | Rà lỗi truy vấn. Xây phép thử câu đồng nghĩa, phủ định, dễ nhầm và tình huống hiếm có đối chứng. | Bộ truy vấn có phiên bản, nhóm ý định, phạm vi chấm và ví dụ tính Precision@K, Recall@K với mẫu số rõ ràng. |
| CV35 | **T4-03** | Thử lại lỗi xem đoạn và gộp trùng. Kiểm tra khi thiếu ảnh, thiếu mốc thời gian hoặc không có kết quả. | Sơ đồ đã sửa và nhật ký thử lại có cấu hình, bước tái hiện, trạng thái, nguyên nhân và cách dự phòng. |
| CV36 | **T4-04** | Tổng hợp cách chấm hai chức năng, mức đạt đề xuất và rủi ro. Hẹn thời điểm đặt ngưỡng nếu còn thiếu dữ liệu. | Phiếu nghiệm thu có phép đo, tập áp dụng, người đo và giới hạn. Sổ rủi ro có người xử lý và hạn. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG28 | 10:00 | T4-03 → T4-04 | Tái hiện được một ca thử lại hoặc chỉ rõ đầu vào đang thiếu. Tách lỗi dữ liệu, thời gian và xếp hạng. |
| BG29 | 11:00 | T4-01 → T4-04 | Chấm lại một mô tả theo ba tiêu chí. Kiểm tra cách ghi trường thiếu căn cứ và khuyến nghị Ego. |
| BG30 | 13:30 | T4-02 → T4-04 | Tính lại Precision@K và Recall@K trên ví dụ, làm rõ mẫu số, câu rỗng và trường hợp thiếu nhãn. |
| BG31 | 15:00 | T4-04 → T4-01 | Áp dụng thử phiếu nghiệm thu cho một mô tả và một truy vấn. Ghi điểm cần làm rõ trước khi chốt. |
| BG32 | 16:00 | T4-04 → Nhóm 4 | Xác nhận người trình bày năm phần hồ sơ, người phụ trách từng rủi ro và các vấn đề cần mentor duyệt. |

- [ ] **Chốt ngày 9 · T4-04** — Có thể tính lại chỉ số tìm kiếm và kiểm tra ba tiêu chí mô tả. Mỗi ngưỡng còn mở và rủi ro có người phụ trách cùng hạn xem lại. [Phần của lead](T4-04.md#ngay-9)

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Trình bày phương án và chuẩn bị triển khai tuần 3

**Diễn tập trước khi báo cáo.** Chọn một ví dụ xuyên suốt, nhờ người khác tái hiện. Giờ họp thực tế theo lịch mentor. Nếu chưa trình bày hoặc chưa có xác nhận, ghi đúng trạng thái của BG36–BG40 và tiếp tục các việc nội bộ đã thống nhất.

| Mã | Người phụ trách | Việc cần làm | Đầu ra cần kiểm tra |
| --- | --- | --- | --- |
| CV37 | **T4-01** | Trình bày nghiên cứu về hiểu cảnh và mô tả kiểu CoVLA. Minh họa một lỗi suy diễn hành vi Ego. | Tổng hợp nghiên cứu, nhãn sự kiện, định dạng mô tả đã rà soát và ví dụ có mốc bằng chứng. |
| CV38 | **T4-02** | Trình bày kế hoạch khai thác ba nguồn và lựa chọn công cụ tạo mô tả, mã hóa, tìm kiếm. | Ma trận ba nguồn, bảng so sánh có dẫn chứng, cấu hình đề xuất và hướng dự phòng khả thi. |
| CV39 | **T4-03** | Minh họa từ nguồn tới mô tả và từ câu hỏi tới kết quả. Nêu rõ phần đã chạy và phần mới thiết kế. | Kiến trúc PoC, mẫu dữ liệu vào ra, hướng dẫn tái hiện và danh sách việc kỹ thuật tuần 3. |
| CV40 | **T4-04** | Điều hành buổi rà soát. Trình bày phân loại, bộ truy vấn, tiêu chí và rủi ro. Chốt ưu tiên tuần 3. | Mục lục năm phần, hai phần do trưởng nhóm trình bày, biên bản quyết định và lịch tuần 3 cho bốn người. |

| Mốc | Thời điểm | Bên giao → Bên nhận | Người nhận kiểm tra |
| --- | --- | --- | --- |
| BG33 | Đầu buổi | T4-01 → T4-04 | Kiểm phiên bản bộ nhãn, hai mô tả và nguồn nghiên cứu. Tách khuyến nghị khỏi quan sát. |
| BG34 | Đầu buổi | T4-02 → T4-04 | Đối chiếu ba nguồn, mô hình, phần cứng và phần chưa được xác minh với phương án triển khai. |
| BG35 | Trước họp | T4-03 → T4-04 | Một người khác lần lại được ví dụ hai chiều bằng hướng dẫn, xác định bước đã chạy và bước mới thiết kế. |
| BG36 | Khi báo cáo | T4-01 → Mentor | Tổng hợp nghiên cứu hiểu cảnh, nhãn sự kiện và mẫu mô tả kiểu CoVLA. Xác nhận đã nhận hồ sơ. |
| BG37 | Khi báo cáo | T4-02 → Mentor | Kế hoạch dùng ba bộ dữ liệu, lựa chọn công cụ, lý do và giới hạn tài nguyên. Xác nhận đã nhận hồ sơ. |
| BG38 | Khi báo cáo | T4-03 → Mentor | Kiến trúc 6 + 1 với hai PoC, ví dụ đầu vào, đầu ra, đánh giá D3 và lộ trình triển khai. Xác nhận đã nhận hồ sơ. |
| BG39 | Khi báo cáo | T4-04 → Mentor | Sổ rủi ro, phương án dự phòng, quyết định cần hỗ trợ và phân công tuần 3. Xác nhận đã nhận hồ sơ. |
| BG40 | Khi báo cáo | T4-04 → Mentor | Bộ phân loại, bộ truy vấn, tiêu chí mô tả và tìm kiếm kèm ví dụ chấm. Xác nhận đã nhận hồ sơ. |

- [ ] **Chốt ngày 10 · T4-04** — Năm phần có phiên bản, bằng chứng và trạng thái nhận. Ghi quyết định còn mở, phân công tuần 3 và lịch kiểm tra. Chưa có xác nhận thì giữ mốc mở. [Phần của lead](T4-04.md#ngay-10)

<a id="ban-giao" name="ban-giao"></a>

## Hồ sơ trình mentor cuối ngày 10

[Sáu tài liệu nghiên cứu](Nghien-cuu/README.md) được trình bày theo [năm mốc BG36–BG40](Nghien-cuu/05-bao-cao.md#tong-hop). Dùng [bài rà 15 phút](Nghien-cuu/README.md#duyet) để kiểm tra nội bộ trước buổi họp.

| Mốc | Người trình bày | Cần mở được trong buổi rà soát |
| --- | --- | --- |
| BG36 · Nghiên cứu | T4-01 | Tài liệu tham khảo, so sánh ảnh và video, VLM/VLA, quy tắc theo dõi sự kiện và ví dụ mô tả kiểu CoVLA có bằng chứng. |
| BG37 · Dữ liệu và công cụ | T4-02 trình bày, T4-03 chuẩn bị ma trận dữ liệu | Ma trận BDD100K, CoVLA, Waymo E2E, quyền và trạng thái dùng thử, so sánh ứng viên, cấu hình và thứ tự triển khai. |
| BG38 · Kiến trúc | T4-03 | Sơ đồ lấy mẫu → hiểu cảnh → mô tả và metadata → lập chỉ mục → truy vấn → mở lại đoạn. Có ví dụ hợp lệ, rỗng và sai khóa. |
| BG39 · Rủi ro | T4-04 | Danh sách trở ngại, tác động, người xử lý, thời hạn, phương án dự phòng và các câu cần mentor quyết định. |
| BG40 · Nghiệm thu | T4-04 | Bộ phân loại cảnh, nhãn sự kiện, bộ truy vấn, quy trình chấm tay, cách tính Precision@K, Recall@K, độ đúng, độ đầy đủ và tính nhất quán theo thời gian. |

**Khởi động tuần 3** · T4-03 mở tập mẫu và kiểm tra nguồn. T4-01 sinh mô tả theo định dạng đã duyệt. T4-02 tạo chỉ mục thử cùng T4-03, so sánh hai cách tìm trên cùng tập. T4-04 tổ chức kiểm tra thủ công, giữ riêng đáp án và báo kết quả theo từng nguồn và loại tình huống.

[Trở lại lịch](#lich) · [Cách điều hành của T4-04](T4-04.md#lich-lam-viec)

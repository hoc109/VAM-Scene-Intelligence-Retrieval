# Kế hoạch nghiên cứu 10 ngày · Scene Intelligence & Retrieval

[Hồ sơ kiểm chứng Phase 1](../Phase-1.md) · [Kết quả đọc ba nguồn](../T4-03.md) · [Schema chuẩn 0.4](scene.schema.json) · [Tài liệu tham khảo theo chủ đề](Tai-lieu-tham-khao.md). Các mốc dưới đây là kế hoạch. Trạng thái từng việc nằm trong bảng đối chiếu.

[Phân công và giờ bàn giao](../task.md#lich) · [Lịch của lead](../T4-04.md#lich-lam-viec) · [Tuần 1](#ngay-1) · [Tuần 2](#ngay-6) · [Duyệt hồ sơ](#duyet)

**Đích ngày 10.** Một thành viên nhận một đoạn chưa từng xem, biết phải mô tả gì, dựa vào đâu để gán nhãn, lưu thế nào, câu nào sẽ tìm thấy đoạn đó và ai có thể kiểm chứng kết quả. Nhóm cũng phải giải thích được vì sao chọn hướng thử ở tuần 3, phần nào chưa đủ dữ liệu để kết luận.

**Câu hỏi xuyên suốt** · “Có người ở vạch”, “người đang qua đường” và “Ego giảm tốc sau khi người bước lên vạch” cần ba mức bằng chứng khác nhau. Dùng ví dụ đầu để kiểm tra nhận biết, ví dụ thứ hai để kiểm tra diễn biến, ví dụ cuối để kiểm tra đồng bộ hình ảnh với chuyển động của xe. Cuối tuần 1, thử áp dụng quy tắc cho tình huống khác, chẳng hạn xe máy chuyển làn.

**Đến ngày cần làm** · [1 · Phạm vi](#ngay-1) · [2 · Phân loại](#ngay-2) · [3 · Cấu trúc](#ngay-3) · [4 · Chấm thử](#ngay-4) · [5 · Độ phủ](#ngay-5) · [6 · Chọn cách thử](#ngay-6) · [7 · Quy tắc](#ngay-7) · [8 · Truy lỗi](#ngay-8) · [9 · Kiểm lại](#ngay-9) · [10 · Báo cáo](#ngay-10)

## Kiến trúc áp dụng

[Ba câu hỏi nghiên cứu](../Team4_Research_and_Technical_Design.md#rq) · [Thử CLIP, SmolVLM và bật/tắt kiểm chứng](07-thuc-nghiem.md) · [Giới hạn kết luận](../Team4_Research_and_Technical_Design.md#ablation)

[Sơ đồ chuẩn](../Team4_Research_and_Technical_Design.md#ch12) nối ba nguồn → chuẩn hóa D1 → hiểu cảnh ngoại tuyến → lưu trữ → truy xuất → [đánh giá D3](../../poc/README.md). Tầng 07 dành cho sử dụng kết quả sau dự án. PoC 1 **Scene-to-Text** tạo mô tả có nguồn. PoC 2 **Text-to-Scene** tìm và kiểm chứng từng ứng viên trước khi lấy K. [Bản chuyển D1](02-schema.md#d1) giải thích trường nào có thể chuyển từ bài tập 0.2. [CLI](../T4-03.md#cv39) chạy trên mẫu giả lập và giữ đánh giá tách khỏi chỉ mục.

## Minh chứng của các thành viên

| Hồ sơ 10 ngày | Mở nhanh khi rà | Sau [duyệt nội bộ ngày 28/12](../Phase-1.md#chuyen-giai-doan) |
| --- | --- | --- |
| [T4-01 · CV01–CV37 theo vai trò](../T4-01.md) | [Phiếu thử 0.1](../T4-01/phieu-CV13.md) · [Hai bản ghi 0.2 (`vi`)](mau/canh-0.2.json) · [Chấm lại](../T4-01.md#cv33) | Chấm mù trên cảnh thật chưa công khai đáp án và xác nhận BG36 |
| [T4-02 · CV02–CV38 theo vai trò](../T4-02.md) | [12 câu](../T4-02.md#cv10) · [Ma trận nguồn](../T4-02.md#cv22) · [Hạng TF-IDF và MiniLM](../T4-02.md#cv30) · [Tái hiện](../T4-02.md#chay) | Trình [BG37 theo lịch Phase 2](../T4-02/BG37-Phase-2.pptx). Qwen4 ở mức khảo sát. |
| [T4-03 · CV03–CV39](../T4-03.md) | [15 mẫu](../T4-03.md#cv07) · [Ánh xạ](../T4-03.md#cv19) · [Phát lại](../T4-03.md#cv31) · [Chạy PoC](../T4-03.md#cv39) | BG35 đã rà. Trình BG38 về hai PoC, S-C và D10. |
| [T4-04 · CV04–CV40 theo vai trò](../T4-04/ho-so-T4-04.md) | [Phiếu số 2 · CV16](../T4-04/phieu-CV16.md) · [Biên bản BG14 & CV32](../T4-04/phieu-cham/bien-ban-BG14-CV32.md) · [Phiếu dev D1 0.4](../T4-04/phieu-cham/phieu-dev-D1-0.4.md) · [Script kiểm tra](../T4-04/check_integrity_and_metrics.py) | Trình BG39 và BG40. Ghi xác nhận và phản hồi của mentor cho từng phần. |

Các hồ sơ trên dùng chung kịch bản giả lập ba giây (hỗ trợ đối xứng cả `vi` và `en`). Đã kiểm cấu trúc và khả năng truy ngược trên 15 mẫu thật. Chưa chấm chất lượng mô hình trên lô này. Phiếu thử và lịch BG không thay cho xác nhận của người nhận.

## Sáu đầu ra cần duyệt

Các tệp bên dưới là **bản khởi đầu để nghiên cứu và chỉnh sửa**. Việc có tệp chưa đồng nghĩa thành viên đã hoàn thành công việc. Mở đúng tài liệu để bổ sung bằng chứng và quyết định. Giữ mã CV/BG và giờ trong [lịch nhóm](../task.md).

| Đầu ra | Người soạn → người rà | Tiến độ đề xuất | Điều kiện để trưởng nhóm duyệt |
| --- | --- | --- | --- |
| [01 · Taxonomy](01-taxonomy.md) | T4-04 → T4-01, T4-03 | Ngày 2 lập trục, ngày 5 rà độ phủ, ngày 9 chốt | Bốn chủ đề của mentor có định nghĩa và đối chứng. Phân biệt thường, hiếm, khó, nhiều tương tác và mức quan sát. |
| [02 · Schema](02-schema.md) | T4-01 và T4-03 → T4-02, T4-04 | Ngày 3 có mẫu, ngày 5 sửa, ngày 7 kiểm tra | Có từ điển trường, hai bản ghi, cách truy về nguồn và cách tách quan sát khỏi khuyến nghị, đáp án. |
| [03 · Nhãn sự kiện](03-nhan-su-kien.md) | T4-01 → T4-04 | Ngày 2 có quy tắc, ngày 4 thử, ngày 5 sửa | Mỗi mã có chủ thể, ranh giới, căn cứ, phản ví dụ, trường hợp mất dấu và trạng thái đã thử hay còn thiếu mẫu. |
| [04 · Loại truy vấn](04-truy-van.md) | T4-02 → T4-04 | Ngày 1 có 5 câu, ngày 3 có 12 câu, ngày 9 rà lại | Từng câu có điều kiện khớp và ca dễ nhầm. Có diễn đạt lại, phủ định, thời gian, câu mơ hồ và câu dự kiến rỗng. |
| [05 · Báo cáo nghiên cứu](05-bao-cao.md) | Từng người viết phần của mình → T4-04 biên tập | Cập nhật hằng ngày, ngày 5 tổng kết, ngày 6 chọn hướng, ngày 10 trình | Có nguồn gốc, giới hạn, bảng mô hình, bảng ba nguồn, phương án chính, dự phòng, kiến trúc, rủi ro và việc tuần 3. |
| [06 · Tiêu chí đánh giá](06-danh-gia.md) | T4-04 → ba thành viên tính và thử lại | Ngày 3 lập phiếu, ngày 4 chấm, ngày 7 chốt cách tính, ngày 8–9 kiểm lại | Chấm riêng mô tả và tìm kiếm, có mẫu số, ca loại, ví dụ thời gian, kết quả trùng, cách xử lý thiếu dữ liệu và lịch xác định ngưỡng. |

**Phạm vi.** Hai tuần đầu dành cho đọc, phân tích, thiết kế và kiểm chứng nhỏ. PoC chạy trên nguồn được phép dùng thuộc tuần 3–4, trình diễn và đánh giá rộng hơn thuộc tuần 5–6. Mười nhãn, 12 truy vấn và các bản ghi giả lập là đề xuất ban đầu có thể mở rộng. Chưa cần huấn luyện mô hình, triển khai cơ sở dữ liệu hay gán nhãn hàng loạt.

<a id="ba-nguon" name="ba-nguon"></a>

## Ba bộ dữ liệu và nhiệm vụ cho từng bộ

**Phạm vi đã chốt.** Nhóm sử dụng cả BDD100K, CoVLA và Waymo E2E. Hệ thống hỗ trợ cả **tiếng Việt (`vi`) và tiếng Anh (`en`)** cho mô tả cảnh, câu truy vấn, phần nhận xét và lý do trả kết quả (gắn trường `language` rõ ràng cho từng bản ghi). Giữ mã trường gốc để truy về dữ liệu. Các câu dưới đây là mục tiêu tìm mẫu, chưa phải kết luận các tình huống đó đã có trong tập nhóm được cấp.

| Bộ dữ liệu | Câu hỏi nghiên cứu ưu tiên | Mẫu đối chiếu cần tìm | Minh chứng cần có trong báo cáo ngày 10 |
| --- | --- | --- | --- |
| **BDD100K** | Q1, Q4, Q12 phân biệt đang qua đường, đứng cạnh vạch và đã sang tới nơi. Q7 kiểm tra mưa và mật độ xe. | Hai chuỗi có cùng bối cảnh nhưng khác hành động. Với Q7, tìm thêm cảnh đường ướt nhưng chưa rõ có mưa. | Chỉ rõ gói ảnh hay chuỗi theo dõi, cách giữ đúng mã người, mốc thời gian và giới hạn của một ảnh đơn. |
| **CoVLA** | Q8–Q10 kiểm tra quan hệ giữa tín hiệu đèn, chuyển động của xe phía trước và hành vi Ego. | Cặp có diễn biến khác nhau về thứ tự. Ví dụ Ego giảm tốc trước hoặc sau lúc người bước lên vạch. | Bảng ghép khung với tín hiệu Ego, đối chiếu caption tiếng Anh gốc (`en`) với mô tả tiếng Việt/tiếng Anh có bằng chứng và phần khuyến nghị riêng. Đánh dấu trường chưa đủ căn cứ. |
| **Waymo E2E** | Q6 kiểm tra chuyển làn vào trước Ego. Q11 kiểm tra khả năng nối hai tương tác qua cùng vật thể. | Xe từ làn khác đi vào trước Ego so với xe đã đi trước từ đầu. Tìm thêm ca khó nhiều góc nhìn nếu có. | Mã cảnh, các camera và mốc đối chiếu, cách tránh đếm trùng một sự kiện. Báo riêng nếu chưa tìm được cảnh cho Q11. |

**Cách phối hợp cho cả ba bộ.** Ngày 2, T4-03 điền [phiếu kiểm nguồn](05-bao-cao.md#du-lieu). Ngày 5, T4-01 rà nhãn và cách biểu diễn, T4-02 ghép câu truy vấn (`vi` / `en`) với trường cần có, T4-04 thống kê độ phủ theo từng bộ. Ngày 8, dùng cặp A/B đã chốt cho phép thử chung. Ghi các thử nghiệm với mẫu thực thành lượt riêng nếu đã sẵn sàng. Ngày 10, BG37 trình đủ ba dòng nguồn và BG40 báo phạm vi chấm của từng bộ.

Nếu chưa mở được dữ liệu, giữ nguyên dòng của nguồn đó, ghi căn cứ tài liệu, phần thiếu, người xử lý và ngày kiểm tra lại. Mẫu giả lập dùng để thử quy trình và được thống kê riêng.

## Cách triển khai mỗi ngày

- **Đầu ngày, 10 phút.** T4-04 đọc câu hỏi nghiên cứu trong lịch bên dưới. Mỗi người nói rõ hôm nay sẽ kiểm tra điều gì, cần ai giao đầu vào, nộp tệp nào. Giao trước phần có mốc sớm.
- **Khối đọc, khoảng 60–90 phút.** Dùng [danh sách theo vai trò](05-bao-cao.md#ly-thuyet). Mỗi người chọn một vấn đề, đọc nguồn gốc, ghi phát hiện bằng lời mình và dẫn đúng mục. Khi có bàn giao trước 11 giờ, chuẩn bị phần đọc từ chiều trước hoặc hoàn thiện sau mốc.
- **Khối áp dụng, khoảng 90–120 phút.** Lấy một ví dụ đúng, một phản ví dụ và một ca chưa rõ. Thử bỏ một tín hiệu, đổi chủ thể hoặc đảo trình tự. Ghi điều gì làm kết luận thay đổi.
- **Rà chéo và chốt.** Người nhận làm lại một bước trước khi xác nhận. Ghi kết luận, liên kết minh chứng, phần còn thiếu, người xử lý và hạn xem lại ngay vào CV/BG hiện có. Dành 15 phút cuối ngày cập nhật [bảng quyết định](05-bao-cao.md#tong-hop).

**Quy ước nguồn.** Mỗi phát hiện ghi rõ *theo tài liệu*, *đã kiểm tra mẫu*, *đã chạy* hoặc *đề xuất*. Bắt đầu bằng [kịch bản A/B/D dài 3 giây](../Ngay-01/Phieu-bai-toan.md#bang-chung) nếu chưa có quyền đọc mẫu thật. D minh họa mất dấu. [Demo A/B bốn giây](../samples/day01/README.md) có bộ câu Q01–Q05 riêng. Giữ hai phiên bản tách biệt. Dùng [12 truy vấn tiếng Việt](mau/truy-van.json) và [12 truy vấn tiếng Anh song song](mau/truy-van-en.json) (cùng [mẫu cảnh 0.1 `vi`](mau/canh.json) / [`en`](mau/canh-en.json) và [mẫu cảnh 0.2 `vi`](mau/canh-0.2.json) / [`en`](mau/canh-0.2-en.json)) để thiết kế phép thử. Q2 và Q3 là hai cách diễn đạt lại của Q1. Q5 cần làm rõ ý người hỏi.

## Tuần 1 · Từ quan sát đến bộ định nghĩa có thể kiểm tra

<a id="ngay-1" name="ngay-1"></a>

### Ngày 1 · Một người cần tìm gì và một đoạn phải chứng minh điều gì?

[Giờ BG01–BG04](../task.md#ngay-1) · [Kịch bản giao việc](../Ngay-01/Huong-dan.md) · [Năm khái niệm nền](../Ngay-01/Bai-giang-5-khai-niem.md)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV01 | Che phần sau giây 0 của A và B, viết điều thấy được rồi mở tiếp. Giao hai mô tả có mốc và một nhận xét chưa thể xác minh về Ego. |
| T4-02 · CV02 | Phân tích đối tượng, hành động, vị trí và thời lượng. Giao Q1–Q5, giải thích cặp nào cùng ý, cặp nào đổi đáp án và câu nào cần hỏi lại. |
| T4-03 · CV03 | Mở trang tài liệu của từng nguồn, ghi trạng thái quyền truy cập riêng. Phác một kết quả có mã cảnh, đoạn, kênh, khoảng phát, khung xem và lý do. |
| **T4-04 · CV04** | Viết phiếu phạm vi hai chức năng. Xác định ba phán xét và hai lỗi dễ nhầm. Mở báo cáo chung, giao từng mục cho tác giả và ghi câu hỏi cho mentor. |

**T4-04 chốt.** Sau khi nhận hai mô tả và bộ câu, yêu cầu một người đổi Q1 thành Q4, người khác dùng D phản biện. Chốt vấn đề cần đọc ngày 2. [Phiếu minh họa](../Ngay-01/Phieu-bai-toan.md) cho biết mức chi tiết cần đạt.

<a id="ngay-2" name="ngay-2"></a>

### Ngày 2 · Từ nhận biết một vật đến kết luận một hành động cần thêm tín hiệu gì?

[Giờ BG05–BG07](../task.md#ngay-2) · [Taxonomy](01-taxonomy.md) · [Nhãn](03-nhan-su-kien.md) · [Ma trận dữ liệu](05-bao-cao.md#du-lieu)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV05 | Đọc về phát hiện và theo dõi. Vẽ chuỗi P01, P02, P03. Giao quy tắc E01/E02, lúc mất dấu và ví dụ nhầm chuyển động máy quay. |
| T4-02 · CV06 | So sánh CLIP và SigLIP 2 theo đầu vào, khả năng xử lý tiếng Anh (`en`) và tiếng Việt (`vi`), cách biểu diễn, tài nguyên và khả năng phân biệt diễn biến. Vẽ một sự kiện lọt giữa hai lần lấy khung. |
| T4-03 · CV07 | Tách gói ảnh với chuỗi theo dõi của BDD100K, tra tín hiệu xe trong CoVLA và Waymo E2E. Với từng nguồn ghi trường sẵn có, trường phải suy ra và chưa xác minh. |
| **T4-04 · CV08** | Nhận BG05 rồi tạo trục phân loại. Sau BG06, gắn mỗi trục với căn cứ và phản ví dụ. Giao từ điển 0.1 cho T4-01 thử trên A và D. |

**T4-01 chốt.** Dùng từ điển để giải thích vì sao có thể xác nhận người xuất hiện nhưng chưa thể kết luận họ qua đường. T4-03 chuẩn bị trước mã và mốc A/B cho BG08 sáng hôm sau.

<a id="ngay-3" name="ngay-3"></a>

### Ngày 3 · Lưu gì để tìm lại cảnh và kiểm chứng từng nhận xét?

[Giờ BG08–BG12](../task.md#ngay-3) · [Schema](02-schema.md) · [Truy vấn](04-truy-van.md) · [Phiếu chấm](../T4-04.md#phieu)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV09 | So sánh chú thích một ảnh, mô tả video, VLM và VLA. Đọc cách CoVLA kết hợp tín hiệu và văn bản. Sau BG08, điền bản ghi A/B, chỉ ra trường quan sát và khuyến nghị. |
| T4-02 · CV10 | Mở rộng Q1–Q5 thành 12 câu. Mỗi câu có họ ý định, điều kiện tối thiểu và phản ví dụ. Thử Q9 khi Ego giảm tốc từ trước. |
| T4-03 · CV11 | Giao mã mẫu sơ bộ lúc 09:30. Kiểm đơn vị, khóa, khung đại diện, cờ giả lập và giới hạn mở lại. Xác nhận phiên bản cuối ở BG11. |
| **T4-04 · CV12** | Rà schema và độ phủ câu hỏi. Từ đúng bản BG11 tạo hai phiếu trống giống nhau cho hai mô tả và bốn cặp Q1/Q4 × A/B. Chuyển một bản riêng cho T4-01. |

**T4-03 chốt.** Hai người chấm mở cùng phiên bản, chưa trao đổi kết luận. Nếu mẫu đổi sau BG08, cập nhật lại cả mô tả và phiếu trước BG12.

<a id="ngay-4" name="ngay-4"></a>

### Ngày 4 · Hai người có hiểu cùng một nhãn theo cùng cách không?

[Giờ BG13–BG14](../task.md#ngay-4) · [Cách chấm](06-danh-gia.md) · [Bảng công cụ](05-bao-cao.md#mo-hinh)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV13 | Xem kịch bản trước, lập danh sách hành động theo thời gian, chấm riêng từng nhận xét và bốn cặp. Lưu phiếu gốc trước 13:30. |
| T4-02 · CV14 | Đối chiếu tìm từ khóa, tìm theo nghĩa mô tả và tìm ảnh bằng câu. So lấy khung đều với lấy quanh chuyển động. Nêu ví dụ đảo thứ tự làm đổi nghĩa. |
| T4-03 · CV15 | Vẽ hai luồng tìm vector chính xác và gần đúng. Kiểm trường hợp bộ lọc làm thiếu kết quả, một sự kiện trả hai lần và danh sách rỗng. |
| **T4-04 · CV16** | Chấm phiếu thứ hai trước BG13. Đối chiếu sau khi cả hai bản được lưu. Phân loại lỗi về đối tượng, hành động, thời gian, tín hiệu và cách hiểu câu. |

**T4-04 chốt.** Ghi tổng số kết luận trùng, cùng chưa rõ, bất đồng và quy tắc cần sửa. Chọn một ca để một đồng đội khác thử lại ngày 5. Kể cả khi đồng ý hết vẫn cần ghi giới hạn của A/B đã biết trước.

<a id="ngay-5" name="ngay-5"></a>

### Ngày 5 · Bộ định nghĩa dùng được ngoài ví dụ người đi bộ đến đâu?

[Giờ BG15–BG17](../task.md#ngay-5) · [Bảng độ phủ](04-truy-van.md) · [Báo cáo tuần 1](05-bao-cao.md)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV17 | Sửa nhãn và schema thành bản làm việc 0.2 sau đối chiếu. Thử mô tả xe máy đổi làn bằng cùng trường dữ liệu. Ghi cái gì phải thêm và lý do. |
| T4-02 · CV18 | Đọc VideoLLaMA 2 và tài liệu Qwen4. Đối chiếu với nhóm mã hóa CLIP, SigLIP 2 theo từng chức năng. Ghi phiên bản, phần cứng và bằng chứng về khả năng hiểu hoặc sinh tiếng Việt và tiếng Anh (`vi`/`en`). |
| T4-03 · CV19 | Ánh xạ một trường của từng nguồn vào schema, đánh dấu mất thông tin và chỗ cần quy đổi. Tái hiện đường đi từ mã tới một đoạn hoặc chỉ ra nơi đang thiếu quyền. |
| **T4-04 · CV20** | Lập bảng cảnh gốc × nhãn và câu × bằng chứng. Đếm các ca chấm được, chưa rõ và còn trống. Ưu tiên bổ sung cặp có và không có tương tác, đèn, mật độ và chuyển động Ego. |

**T4-01 chốt tuần 1.** Sau BG17, rà sáu tệp. Cần có từ điển và hai mẫu đã sửa, nhãn có biên, bộ câu, hai phiếu gốc, bảng nghiên cứu và danh sách thiếu. Một câu chưa có cảnh là một yêu cầu tìm mẫu, chưa thể coi là truy vấn rỗng.

## Tuần 2 · Chọn phương pháp, thử quy tắc và bảo vệ quyết định

<a id="ngay-6" name="ngay-6"></a>

### Ngày 6 · Nên thử phương pháp nào trước và căn cứ nào khiến nhóm đổi hướng?

[Giờ BG18–BG20](../task.md#ngay-6) · [Thiết kế so sánh](05-bao-cao.md#so-sanh) · [Chia tập](04-truy-van.md)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV21 | So nhiều ảnh có thời gian với mô hình video. Đề xuất hướng chính và cách làm khi thiếu GPU hoặc tín hiệu Ego. Giao nội dung quan sát được phép dùng để tìm. |
| T4-02 · CV22 | Chọn mốc từ khóa và một hướng tìm theo nghĩa. Ghi bộ câu song ngữ (`vi`/`en`), nguồn, chi phí, phần giữ nguyên và yếu tố thay đổi. Tách thử nghiệm ảnh–chữ khỏi so sánh trên cùng văn bản và tách đơn ngữ khỏi xuyên ngữ. |
| T4-03 · CV23 | Chọn thứ tự thử BDD100K, CoVLA, Waymo E2E theo quyền và độ phù hợp. Vẽ cách nạp, lọc, xếp hạng và mở bằng chứng. Nêu lúc nào cần cơ sở dữ liệu vector. |
| **T4-04 · CV24** | Chốt Q1/Q4, phiên bản A/B, K = 1 và 2 cho thử nhỏ. Giữ riêng đáp án. Kiểm cảnh và câu cùng họ. Nếu chưa có nguồn khác, ghi rõ chưa có tập đánh giá độc lập. |

**T4-02 chốt.** Sau BG18–BG20, phải mô tả được cách thử công bằng, phần đã có và điều kiện phải đổi hướng. Không ép chọn mô hình khi quyền hoặc máy chưa rõ. Khi đó chốt thiết kế và cách kiểm thủ công.

<a id="ngay-7" name="ngay-7"></a>

### Ngày 7 · Khi nhận một kết quả, làm thế nào biết nó đúng?

[Giờ BG21–BG23](../task.md#ngay-7) · [Kiểm tra schema](02-schema.md) · [Quy ước tính điểm](06-danh-gia.md)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV25 | Bàn giao hai bản ghi, mô tả quan sát và bằng chứng. Giữ bản gốc riêng. Kiểm không lẫn đề xuất Ego hoặc đáp án vào câu dùng tìm. |
| T4-02 · CV26 | Lập bảng mã lượt, phương pháp, cấu hình, mã đoạn, điểm, hạng, xử lý hòa và trả rỗng. Đăng ký cách so sánh trước khi mở bảng điểm. |
| T4-03 · CV27 | Kiểm khóa, biên, khung, gộp kết quả và lỗi mã. Thử thay nguồn hoặc cách tìm trên sơ đồ. Giao bản trích cố định ở BG23. |
| **T4-04 · CV28** | Ghi công thức, đơn vị, điều kiện áp dụng, cách ghép một–một, số chưa rõ và phép thử đảo thứ tự. Cùng T4-03 phân biệt mốc hành động với khoảng xem lại. |

**T4-03 chốt.** Một người khác chỉ được nơi lưu từng bằng chứng, thử hai khung trùng một sự kiện và giải thích khi nào không nên tính Recall@K. Thống nhất phiên bản để thử ngày 8.

<a id="ngay-8" name="ngay-8"></a>

### Ngày 8 · Lỗi thuộc mô tả, xếp hạng hay mở sai đoạn?

[Giờ BG24–BG27](../task.md#ngay-8) · [Bài kiểm tra và ví dụ tái hiện](06-danh-gia.md)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV29 | Chia hai mô tả thành nhận xét đơn, kiểm đúng, sai, chưa rõ, sự kiện bị sót và thứ tự. Tách kết quả tay khỏi kết quả mô hình nếu có. |
| T4-02 · CV30 | Chạy hoặc mô phỏng cách lập bảng cho Q1/Q4 trên cùng đầu vào đã chốt. Giữ bảng hạng trước khi xem đáp án. Đánh dấu rõ phương pháp chưa chạy. |
| T4-03 · CV31 | Thử mã hợp lệ, danh sách rỗng và mã lạ. Đối chiếu thời gian và mã cảnh. Chỉ rõ bước nào đọc tệp thật, bước nào mới dùng kịch bản. |
| **T4-04 · CV32** | Đối chiếu hai phiếu và bảng hạng với nguồn. Thử một lỗi chủ động trên bản sao, chẳng hạn thêm câu “Ego đã phanh” không có bằng chứng. Ghi lỗi, chủ sở hữu và lịch thử lại. |

**T4-03 chốt.** Có hai bảng chấm, nhật ký ba ca và điểm cần sửa. Nếu thiếu mô hình, dùng mô tả tay để thử quy tắc. Không báo ước lượng độ chính xác ngoài mẫu.

<a id="ngay-9" name="ngay-9"></a>

### Ngày 9 · Người khác có tái hiện được kết luận và giới hạn không?

[Giờ BG28–BG32](../task.md#ngay-9) · [Tiêu chí](06-danh-gia.md) · [Sổ rủi ro](../T4-04.md#rui-ro)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV33 | Sửa hướng dẫn chấm mô tả. Dùng một câu đúng hành động nhưng sai trình tự để thử lại ba chỉ số. Ghi cách xử lý khuyến nghị Ego. |
| T4-02 · CV34 | Rà lại 12 câu, bổ sung đối chứng cho phủ định, diễn đạt lại và tình huống hiếm. Tính lại ví dụ có kết quả trùng với hai giá trị K. |
| T4-03 · CV35 | Tái hiện một lỗi, ghi cấu hình, phiên bản và kết quả sau sửa. Rà mất ảnh, sai mốc, mã lạ, rỗng và tác động khi thay nguồn. |
| **T4-04 · CV36** | Chốt tiêu chí đủ căn cứ, ghi chỉ số chưa thể tính hoặc chưa có ngưỡng. Nhờ T4-01 kiểm lại, hợp nhất rủi ro, người xử lý và mục còn cần mentor xác nhận. |

**T4-04 chốt.** Chọn một câu và một đoạn bất kỳ, yêu cầu từng người giải thích độc lập phần mình. Ghi thiếu sót trước khi khóa bản trình bày. Xác nhận người phụ trách BG36–BG40.

<a id="ngay-10" name="ngay-10"></a>

### Ngày 10 · Trình bày sáu sản phẩm trong năm mốc bàn giao

[Giờ BG33–BG40](../task.md#ngay-10) · [Khung báo cáo](05-bao-cao.md#tong-hop) · [Khởi động tuần 3](../T4-04.md#ngay-10)

| Người · việc | Nghiên cứu và minh chứng cuối ngày |
| --- | --- |
| T4-01 · CV37 | BG33 rồi BG36. Trình bày từ bằng chứng tới nhãn và mô tả. Mở hai bản đã rà và giải thích một sửa đổi sau bất đồng. |
| T4-02 · CV38 | BG34 rồi BG37. Trình bày kết luận về ba nguồn và công cụ theo từng chức năng. Nêu phương án khi thiếu tài nguyên. |
| T4-03 · CV39 | BG35 rồi BG38. Nhờ người khác đi từ câu hỏi đến đúng bằng chứng và quay lại bản ghi. Đánh dấu phần đã thử, phần mới thiết kế. |
| **T4-04 · CV40** | Chủ trì BG39 và BG40. Trình bày rủi ro, taxonomy, truy vấn, cách chấm và giới hạn. Ghi quyết định của mentor, người nhận việc và lịch thử tuần 3. |

**T4-04 chốt.** Chỉ đánh dấu mốc đã nhận khi có xác nhận. Nếu buổi báo cáo lùi, vẫn rà nội bộ và giữ riêng phần còn đợi phản hồi.

<a id="duyet" name="duyet"></a>

## Cách lead duyệt hồ sơ trong 15 phút

**Phút 1–5 · Thử một câu có nhiều điều kiện.** Dùng Q9. T4-02 nêu điều kiện “sau khi”. T4-01 xác định E02 và E07. T4-03 chỉ nơi lấy mốc người bước và tốc độ xe. Với A, có người bước nhưng thiếu tín hiệu Ego nên kết luận *chưa rõ*. Với B, người đứng cạnh vạch suốt đoạn nên đã bác bỏ được một điều kiện bắt buộc. B *không phù hợp* dù cũng thiếu dữ liệu Ego. T4-04 yêu cầu người chấm giải thích khác biệt này.

**Phút 6–10 · Thử phản ví dụ.** Giả sử trong một kịch bản khác, người bước lúc 2 giây và Ego bắt đầu giảm tốc lúc 3 giây. Nếu mốc đủ tin cậy, thứ tự thỏa Q9. Đổi mốc bắt đầu giảm tốc thành 1 giây, giữ nguyên các đối tượng, câu không còn khớp. Yêu cầu chỉ ra điều gì cần thay trong bản ghi, câu nào chịu ảnh hưởng và cách chấm. Đây là ví dụ lý thuyết.

**Phút 11–15 · Quyết định.** Đánh dấu từng đầu ra *đủ để thử*, *cần sửa* hoặc *chờ dữ liệu*. Ghi lý do, người xử lý và thời điểm kiểm lại. Các trạng thái này mô tả mức sẵn sàng của tài liệu, giữ nguyên quy trình CV/BG hiện có.

| Điểm cần xác nhận nếu mentor chưa chốt | Người theo dõi | Mốc | Cách làm tiếp trong lúc chờ |
| --- | --- | --- | --- |
| Tập con và quyền truy cập từng bộ, nơi lưu mẫu, quyền đưa lên dịch vụ ngoài | T4-03 | Ngày 2 và 6 | Khảo sát cả ba bằng tài liệu. Dùng ví dụ giả lập trong repo. |
| Mẫu mô tả kiểu CoVLA, mức chi tiết và người duyệt khuyến nghị Ego | T4-01 và T4-04 | Ngày 3 | Tách quan sát và đề xuất, ghi rõ phần chờ duyệt. |
| Phiên bản Qwen4, tài nguyên tính toán và cách gọi mô hình | T4-02 | Ngày 5 | Dùng mô tả viết tay và bộ câu hỏi song ngữ (`vi`/`en`). Ghi riêng mô hình chưa kiểm chứng. |
| Tình huống hiếm ưu tiên, đơn vị kết quả, cỡ tập chấm, K và ngưỡng | T4-04 | Ngày 5 và 9 | Báo tần suất kèm mẫu số, thử quy trình trước. Đề xuất ngưỡng sau khi có mốc đối chứng tuần 3. |

[Trở lại sáu đầu ra](README.md) · [Mở lịch công việc](../task.md#lich)

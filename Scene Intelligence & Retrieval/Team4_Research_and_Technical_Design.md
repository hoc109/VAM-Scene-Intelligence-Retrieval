# Team 4 – Scene Intelligence & Retrieval – Research & Technical Design

**Câu hỏi mở đầu** · Hai video có cùng ảnh đầu tiên, đều thấy một người cạnh vạch. Khi kỹ sư tìm “người đang qua đường”, hệ thống cần trả đoạn nào, mở ở giây nào và dựa vào đâu để loại đoạn còn lại?

## Tóm tắt cho mentor

**Quyết định cần bảo vệ** · Một hệ thống tìm ca lỗi phải tìm đúng lần xảy ra và chỉ ra bằng chứng đủ để kỹ sư xem lại. Team 4 đo riêng khả năng đọc ảnh, kiểm chứng điều kiện truy vấn và phát hiện nhận xét thiếu căn cứ. Nhãn tay giúp kiểm từng bước. Khả năng tự xử lý đầu vào chưa gán nhãn cần được đo riêng.

**Quan sát ban đầu** · Trên hai cảnh vẽ Ngày 1, cả điểm CLIP và TF-IDF đều ưu tiên A cho câu tiếng Anh Q4 hỏi người đứng chờ suốt đoạn. Giữ nguyên thứ hạng và bật kiểm chứng bằng nhãn thời gian đã có thì B lên đầu. Điều này cho thấy một lỗi cụ thể mà kiểm chứng sửa được. Hai cảnh cùng bối cảnh chưa đủ để kết luận về video thật.

**Giới hạn đáng chú ý** · Với cùng yêu cầu mô tả trung tính, SmolVLM chỉ trả `A.` cho chuỗi A và mô tả mặt đường ở B. Kết quả tìm kiếm có hỗ trợ của nhãn tay không chứng minh mô hình tự hiểu hành động. Xem [đầu ra và giới hạn](Nghien-cuu/07-thuc-nghiem.md).

| Người đọc | Phần cần đọc trước | Quyết định cần đưa ra |
|---|---|---|
| Mentor · 5 phút | [Ba câu hỏi](#rq) · [Thực nghiệm](#ablation) · [Đổi nguồn](#transfer) · [Mốc dừng](#limits) | Chốt mức đánh đổi giữa trả sai và bỏ sót, nguồn và máy có thể dùng |
| Nhóm triển khai | [Hai đường chạy](#ai-path) · [Bằng chứng](#evidence-rules) · [Kiến trúc](#ch12) · [Lệnh và lịch](#ch13) | Tái hiện đối chứng, chạy ảnh chưa gán nhãn, lưu đầu ra trước khi chấm |
| Người kiểm tra | [Hợp đồng D1](#ch09) · [Tập câu](#ch10) · [Cách chấm](#ch11) · [Biên bản thực nghiệm](Nghien-cuu/07-thuc-nghiem.md) | Kiểm rò rỉ, nguồn chứng cứ, mẫu số và giới hạn kết luận |

Các chương 2–6 là phần tra cứu phương pháp. Chương 14 và các nhật ký giữ nguồn và lịch sử quyết định.

[Tiến độ 14 chương](#tien-do) · [8 câu nghiệm thu](#nghiem-thu) · [Ba rủi ro P1](#p1) · [Bài toán](#ch01) · [Hiểu cảnh](#ch02) · [Detection & Tracking](#ch03) · [Thời gian](#ch04) · [Sinh mô tả](#ch05) · [Truy xuất](#ch06) · [Lựa chọn](#ch07) · [Nhãn](#ch08) · [Schema](#ch09) · [Câu hỏi](#ch10) · [Đánh giá](#ch11) · [Kiến trúc](#ch12) · [Triển khai](#ch13) · [Nguồn](#ch14) · [Quyết định](#quyet-dinh) · [Câu hỏi mở](#cau-hoi) · [Lịch sử](#lich-su)

<a id="dieu-phoi" name="dieu-phoi"></a>

## Document Control & Collaboration Hub

| Thuộc tính | Nội dung |
|---|---|
| Phiên bản | v1.0-rc5 + Phase 2 · 30/12/2026 · [ADR 0007](../docs/adr/0007-phase2-indexing.md) · Bản ứng viên trình mentor, `schema_version="0.4"` |
| Trạng thái | [Kiến trúc 6 + 1](#ch12). Đã thử CLIP và SmolVLM trên ảnh vẽ, kiểm quy tắc bằng nhãn có sẵn. [15 mẫu cá nhân](T4-03.md#cv07) dùng để kiểm chuẩn hóa và phát lại. Chưa đánh giá tự động từ video thô hoặc nghiệm thu với mentor. |
| Ranh giới làm việc độc lập | Cả năm nhóm triển khai độc lập trong sáu tuần. Team 4 tự chốt [chuẩn dữ liệu nội bộ](#ch09), tự xây và kiểm tra hai PoC, tự hiển thị kết quả cục bộ theo [DL17](#dl17). |
| Mốc Git | Bản thiết kế đầu tiên ở `5f10bc0`. Bản này kế thừa hồ sơ song ngữ ở `6d31ebe`. Tích hợp Phase 1 ở `0b1b15a` và RC5 ở `128d726`. [Tái hiện](#startup) · [Đối chiếu các phép kiểm](Phase-1.md). |
| Chủ trì | T4-01 · hiểu cảnh và mô tả. T4-02 · truy vấn và embedding. T4-03 · dữ liệu, chỉ mục và phát lại. T4-04 · trưởng nhóm, taxonomy và đánh giá. |
| Kế hoạch | [README gốc](../README.md) · [Lịch 10 ngày](task.md#lich) · [T4-03 · dữ liệu và CLI](T4-03.md) · [Kế hoạch T4-04](T4-04.md#lich-lam-viec) · [Năm phần trình mentor](task.md#ban-giao) |
| Bài tập Ngày 1 | [Hướng dẫn](Ngay-01/Huong-dan.md) · [Phiếu mẫu A/B/D](Ngay-01/Phieu-bai-toan.md) · [Bài giảng](Ngay-01/Bai-giang-5-khai-niem.md) · [CV01](T4-01/Day01/README.md) · [CV02](T4-02/Day01/README.md) |
| Mẫu chạy lại | [Hướng dẫn và 8 khung](samples/day01/README.md) · [segments.json](samples/day01/segments.json) · [queries.json](T4-02/Day01/queries.json) · [run_demo.py](T4-02/Day01/run_demo.py) |
| Đọc kết quả | [Phân tích câu hỏi](T4-02/Day01/query_analysis.md) · [Bảng điểm hai lượt](T4-02/Day01/research_notes.md) · [Phiếu chấm tay](T4-04.md#phieu) · [Sổ rủi ro](T4-04.md#rui-ro) |

**Cách dùng chung.** Dùng T4-01 đến T4-04 cho thành viên và “mẫu A/B/D” cho cảnh. Mã CV và BG tiếp tục theo [kế hoạch nhóm](task.md#ngay-1). Lịch bên dưới ghi ngày dự kiến viết từng chương. Ví dụ CV08 bắt đầu thu nhãn Ngày 2 để tổng hợp thành Chương 8 vào Ngày 7.

- **Yêu cầu** xuất phát từ đề bài và hai ảnh chương trình. **Đề xuất** là lựa chọn kỹ thuật để nhóm xem xét. **Đã kiểm tra** chỉ áp dụng cho mẫu, phiên bản và phép thử được nêu. **Cần kiểm chứng** có mã V trong [bảng câu hỏi](#cau-hoi).
- Mỗi lượt chỉ sửa phần được giao. Giữ nguyên văn mục đã chốt. Khi cần thay đổi một quyết định, ghi mã thay thế, lý do và người xác nhận trước khi cập nhật mục liên quan.
- Cùng lượt sửa, đối chiếu tiến độ, câu nghiệm thu, nguồn [Chương 14](#ch14), Decision Log, Open Questions và Change Log. Giữ số nguồn cũ, thêm nguồn mới theo số tiếp theo. Ghi rõ người kiểm tra và kết quả trước khi đánh dấu đã chốt. Không dùng trạng thái soạn thảo để xác nhận bàn giao BG.

<a id="tien-do" name="tien-do"></a>

### Tiến độ 14 chương

| Chương | Nội dung | Lịch đề xuất | Trạng thái | Phụ trách | Cập nhật gần nhất |
|---|---|---|---|---|---|
| [1](#ch01) | Problem Definition | Ngày 1 | Ba câu hỏi nghiên cứu và điều kiện bác bỏ | T4-04 + T4-01/T4-02/T4-03 | 24/12/2026 · v1.0-rc4 |
| [2](#ch02) | Scene Understanding | Ngày 1–2 | Đã chuẩn hóa mã thành viên | T4-01 + T4-04 | 24/12/2026 · v1.0-rc1 |
| [3](#ch03) | Object Detection & Tracking | Ngày 2–3 | Giữ nguyên nội dung | T4-01 | 24/12/2026 · v1.0-rc1 |
| [4](#ch04) | Temporal Modeling | Ngày 3 | Đã nối quy tắc độ phủ với §9 | T4-01 + T4-02 | 24/12/2026 · v1.0-rc1 |
| [5](#ch05) | VLM, VLA & Image/Video Captioning | Ngày 4 | Phân biệt bản nháp từ ảnh với câu đã kiểm | T4-01 | 24/12/2026 · v1.0-rc4 |
| [6](#ch06) | Multimodal Embeddings & Vector Database | Ngày 5 | Giữ nguyên nội dung | T4-02 + T4-03 | 24/12/2026 · v1.0-rc2 |
| [7](#ch07) | Model Comparison & Dataset Analysis | Ngày 6 | Mức hỗ trợ của bốn bản mô tả | T4-02 + T4-03, T4-01 rà mô tả | 24/12/2026 · v1.0-rc5 |
| [8](#ch08) | Scene Taxonomy | Ngày 7 | Đối chiếu kênh dữ liệu và bằng chứng từng điều kiện | T4-04 + T4-01 | 24/12/2026 · v1.0-rc5 |
| [9](#ch09) | Event Labels & Description Schema | Ngày 8 | Schema 0.4, ảnh đơn và năm khối JSON | T4-03 + T4-01 + T4-04 | 24/12/2026 · v1.0-rc2 |
| [10](#ch10) | Query Types | Ngày 8 | 13 lượt dev, 36 lượt eval và REG-01 | T4-02 + T4-04 | 24/12/2026 · v1.0-rc2 |
| [11](#ch11) | Evaluation Metrics | Ngày 9 | Ma trận kiểm chứng, chỉ số bổ sung và phép thử đổi nguồn | T4-04 + T4-01/T4-02 | 24/12/2026 · v1.0-rc5 |
| [12](#ch12) | Proposed Architecture | Ngày 10 | Hai PoC và mức hỗ trợ của từng đầu vào | T4-04 + cả nhóm | 24/12/2026 · v1.0-rc4 |
| [13](#ch13) | PoC Implementation Plan | Ngày 10 | Mốc kiểm tra tự động hóa, dùng nguồn và mở rộng | T4-04 + T4-03, cả nhóm rà | 24/12/2026 · v1.0-rc5 |
| [14](#ch14) | References | Ngày 1–10 | R1–R48, [phạm vi PoC](../docs/adr/0007-phase2-indexing.md) | Tác giả từng mục, T4-04 rà | 24/12/2026 · v1.0-rc5 |

Cột cuối ghi lần rà bản ứng viên. Chương 3 và 6 giữ nguyên nội dung. Trạng thái nghiệm thu dưới đây áp dụng cho thiết kế Tuần 2, tách riêng khỏi nghiệm thu PoC và các mốc BG.

<a id="nghiem-thu" name="nghiem-thu"></a>

### Tám câu hỏi nghiệm thu cuối Tuần 2

| # | Câu hỏi | Mở mục nào để trả lời? | Bằng chứng cần trình | Trạng thái Tuần 2 |
|---|---|---|---|---|
| 1 | Team 4 giải quyết bài toán gì? | [1.2](#bai-toan), [1.6](#use-cases), [12.1](#ch12) | Từ một cảnh mở lại được cả mô tả có nguồn và kết quả tìm kiếm. | Đạt |
| 2 | AI hiểu video giao thông bằng cách nào? | [2](#ch02), [3](#ch03), [4](#ch04), [5](#ch05), [6](#ch06) | Theo một người từ khung đến chuỗi hành động. Giải thích vì sao mất dấu ở mẫu D giới hạn kết luận. | Đạt |
| 3 | Chọn mô hình nào và vì sao? | [7.3](#ai-path), [12.3](#budget) | Phân biệt đối chứng có nhãn và thử nghiệm từ ảnh. Nêu giới hạn máy, quyền và mức hỗ trợ thủ công. | Đạt về thiết kế, chờ đo trên nguồn thật |
| 4 | Một cảnh gồm những thông tin gì? | [2.2](#thanh-phan), [8](#ch08) | Chỉ ra nhãn, phản ví dụ và mẫu số hiếm của S-R. | Đạt |
| 5 | Lưu cảnh theo cấu trúc nào? | [1.5](#vao-ra), [9](#ch09), [9.2](#schema) | Kiểm ba cảnh, telemetry và ca sai ở cả schema lẫn tầng đọc. So hai đoạn cùng đầu cuối có độ phủ khác nhau. | Đạt phép thử cục bộ, chờ xác nhận bàn giao |
| 6 | Người dùng tìm kiếm được gì? | [10](#ch10), [10.3](#gate) | Thử cặp đảo, D09/D10, D13, E19 và REG-01. Phân biệt hỏi lại, không khớp và thiếu bằng chứng. | Đạt phép thử cục bộ, chờ xác nhận bàn giao |
| 7 | Làm sao biết hệ thống hoạt động tốt? | [11](#ch11), [11.3](#metrics), [phiếu hiện có](T4-04.md#nghiem-thu) | Tính lại năm chỉ số theo §11.3, kiểm ca âm/dương và tách REG-01 khỏi eval. | Đạt phép thử cục bộ, chờ xác nhận bàn giao |
| 8 | Tuần 3 bắt đầu code từ đâu? | [12](#ch12), [13.1](#startup) | Kiểm Git và chạy lệnh đọc năm khối JSON, phân công P1, chốt đầu ra hai ngày đầu và lịch hai demo. | Đạt phép thử cục bộ, chờ xác nhận bàn giao |

<a id="p1" name="p1"></a>

### Known Limitations / Design Constraints for Week 3–4

**Đã kiểm tra trên phiên bản Ngày 1.** Python 3.10 và scikit-learn 1.7.2, dùng hàm của [run_demo.py](T4-02/Day01/run_demo.py) với dữ liệu thử trong bộ nhớ. Ba mục P1 dưới đây còn mở. Chúng giới hạn việc dùng demo làm nền cho PoC.

| Mã và vị trí | Kết quả tái hiện | Yêu cầu thiết kế và điều kiện đóng |
|---|---|---|
| P1-01 · Mù thứ tự thời gian. `run_demo.py` 46–49, `score` | So “người đứng bên vạch rồi đi qua đường” với “người đi qua đường rồi đứng bên vạch”. Hai vector TF-IDF unigram trùng nhau, cosine = `1.0`. | Lưu các khoảng theo cùng tác nhân ở [Ch 4](#ch04), giữ mốc khi lập chỉ mục [Ch 6](#ch06), kiểm toán tử thứ tự [Ch 10](#ch10). [Ch 11](#ch11) phải có *order-swap negative tests* loại chuỗi đảo dù điểm từ vựng bằng nhau. |
| P1-02 · Thiếu cơ chế từ chối. [T4-04.md](T4-04.md) dòng 274 và [segments.json](samples/day01/segments.json) | Với hai caption gốc, “Tìm đoạn Ego giảm tốc khi có người bước lên vạch.” cho A = `0.3428`, B = `0.2710`. Cụm rút gọn “Ego giảm tốc” cho cả hai `0.0000`. Cả hai mẫu đều thiếu chuyển động Ego. Script chỉ in điểm. | [Ch 9](#ch09) lưu `ego_motion_available`, `evidence_status`, giá trị `null` và `provenance`. [Ch 10](#ch10) và [Ch 12](#ch12) chặn ứng viên thiếu chứng cứ bắt buộc. [Ch 11](#ch11) kiểm *unanswerable-query tests* với kết quả `[]` và lý do thiếu tín hiệu. |
| P1-03 · Kiểu dữ liệu và khóa đa camera. `run_demo.py` 22–34, `load_captions` | Thay riêng từng giá trị bằng `False` ở f00 hoặc `1000000.5` ở f01, hoặc bỏ `sensor_id`, loader vẫn nhận. Khi hai camera chung cảnh và cùng `frame_id`, loader báo trùng vì khóa hiện tại bỏ qua camera. | [Ch 9](#ch09) và [Ch 12](#ch12) bắt buộc `sensor_id`, dùng `type(x) is int` cho thời gian và chỉ số, khóa `(scene_id, sensor_id, frame_idx)` trong từng nguồn và phiên bản. [Ch 13](#ch13) kiểm cả trùng thật và hai camera hợp lệ. |

Trong Python, `isinstance(True, int) == True`. Kiểm tra kiểu chính xác trước khi so sánh thứ tự. Giữ nguyên mẫu và script Ngày 1 cho phép đối chiếu hồi quy trong Tuần 3.

<a id="ch01" name="ch01"></a>

## Chương 1 – Problem Definition

### 1.1 Background · Bối cảnh

Một kỹ sư muốn xem các lần người đi bộ **bắt đầu qua vạch** để kiểm tra mô tả của hệ thống. Tìm theo “người” và “vạch” trả cả người đứng trên vỉa hè. Nếu màn hình chỉ hiện một ảnh ở đầu đoạn, kỹ sư vẫn phải dò phần còn lại để biết ai di chuyển, lúc nào và xe có phản ứng hay không. Cách kiểm tra hữu ích nhất là mở được vài giây liên quan, thấy cùng tác nhân qua các mốc và biết chi tiết nào chưa xác định.

**Yêu cầu chương trình.** Trong sáu tuần, 26 thành viên thuộc năm nhóm học cách xử lý dữ liệu xe tự hành và xây pipeline sơ khởi cho phát triển E2E sau này [R1](#r1) [R2](#r2). Team 4 có bốn người. Sản phẩm phục vụ việc chọn cảnh để nghiên cứu, kiểm tra nhãn và phân tích lỗi. Một tập cảnh được tìm theo câu hỏi có thể giúp nhóm E2E xem lại trường hợp khó, nhưng riêng kết quả truy xuất chưa chứng minh năng lực lái xe.

**Điểm xuất phát đã kiểm tra.** [Demo Ngày 1](T4-02/Day01/research_notes.md) xếp hạng hai mô tả viết tay. Với Q01, điểm B ban đầu cao hơn A. Chỉ thay “Qua các khung” thành “Trong các khung” trong mô tả B rồi dựng lại từ điển, A lên đầu. Ảnh và hành động giữ nguyên. Vì vậy, cần đo riêng lỗi quan sát, lỗi viết mô tả và lỗi tìm kiếm. Nếu người đã được mô tả sai, cải thiện xếp hạng trên chính văn bản đó có thể vẫn trả sai cảnh.

<a id="bai-toan" name="bai-toan"></a>

### 1.2 Problem Statement · Phát biểu bài toán

**Người dùng chính** là kỹ sư dữ liệu hoặc kiểm thử cần tìm lại nhanh một sự kiện và kiểm tra bằng chứng. Người gán nhãn cần biết điều gì hệ thống thực sự quan sát được, phần nào suy ra và vì sao một trường đang để trống.

**Scene-to-Text.** Cho một cảnh nguồn có phiên bản, một hoặc nhiều chuỗi khung theo camera và tín hiệu Ego nếu có, tạo mô tả tự nhiên cùng bản ghi cấu trúc. Mỗi nhận xét có thể kiểm tra phải chỉ về tác nhân, mốc và nguồn hỗ trợ. Ghi riêng điều kiện giao thông, thiết bị điều khiển, chuyển động, tương tác và hành động Ego đề xuất. Khi thiếu bằng chứng, chỉ rõ giới hạn thay vì điền một hành động mặc định.

**Text-to-Scene.** Cho truy vấn tự nhiên và tập cảnh được phép tra cứu, tìm các lần xảy ra sự kiện thỏa điều kiện bắt buộc, xếp hạng và trả về đoạn có thể mở lại. Một yêu cầu như “Ego giảm tốc khi có người bước lên vạch” chứa hai thay đổi cần đối chiếu trên cùng trục thời gian. Chỉ khớp phần người đi bộ chưa đủ để trả kết quả.

| Đơn vị | Câu hỏi cần trả lời | Trường hợp thường bị nhầm |
|---|---|---|
| Cảnh nguồn | Từ bản dữ liệu nào, cảnh nào, camera nào? | Hai camera có thể cùng đánh số khung từ đầu. |
| Lần xảy ra sự kiện | Ai làm gì, với ai và trong khoảng nào? | Một người có thể dừng hai lần trong một clip. |
| Đoạn phát lại | Mở ở đâu để người xem thấy cả ngữ cảnh? | Đoạn mở trước khi bước xuống dài hơn phần được chấm. |
| Kết quả truy xuất | Sự kiện nào phù hợp với điều kiện của câu hỏi? | Nhiều khung cùng một lần bước xuống dễ chiếm hết top K. |

**Đề xuất cho PoC.** Dùng một lần xảy ra sự kiện làm đơn vị chấm truy vấn hành động. Với câu hỏi về bối cảnh, dùng khoảng mà các thuộc tính cùng đúng. Gộp các góc nhìn chỉ khi đã nối được cùng sự kiện. Giữ riêng thời điểm dự đoán, đoạn phát lại và đáp án của người chấm. Nếu yêu cầu mơ hồ, hỏi lại hoặc tìm theo đúng phạm vi rộng đã nêu. Nếu yêu cầu rõ mà chứng cứ thiếu, trả danh sách rỗng kèm nguyên nhân.

### 1.3 Objectives · Mục tiêu và cách chứng minh

| Mục tiêu từ đề bài [R1](#r1) | Phép kiểm đề xuất | Cách nhận ra lỗi |
|---|---|---|
| Thống nhất taxonomy và định dạng mô tả | Hai người độc lập gán cùng chuỗi, ghi mốc, phản ví dụ và điểm bất đồng. Kiểm tra bản ghi theo schema. | Cùng quan sát nhưng một người ghi “đã phanh”, người còn lại ghi “nên phanh”. |
| Mô tả và tìm cảnh lái xe phổ thông bằng ngôn ngữ tự nhiên | Dùng mô tả do người viết làm đối chứng, sau đó thay bằng mô tả máy trên cùng cảnh và câu hỏi. | Tìm đúng trên mô tả tay nhưng sai trên mô tả máy gợi ý cần kiểm tra khâu sinh mô tả. |
| Tìm được ca thường, hiếm, khó và nhiều tương tác | Mỗi nhóm có cảnh minh họa được kiểm chứng và ca dễ nhầm. Báo số cảnh gốc và độ phủ nhãn. | Một sự kiện được cắt thành nhiều đoạn làm tăng giả số ca hiếm. |
| Đo độ tin cậy của hai chức năng | Chấm thủ công trước, sau đó đo trên cảnh và họ truy vấn độc lập, tách kết quả theo nguồn. | Điểm chung cao có thể che việc bỏ sót toàn bộ ca bị che khuất. |

Mục tiêu Ngày 10 là giải thích được lựa chọn kỹ thuật, mở được ví dụ xuyên suốt và phân việc triển khai. Ngưỡng chất lượng cần căn cứ trên tập phát triển và quyết định của nhóm cùng mentor, xem [V08](#v08).

<a id="rq" name="rq"></a>

#### 1.3.1 Ba câu hỏi nghiên cứu

| Câu hỏi | Giả thuyết có thể bác bỏ | Phép đo chính và điều kiện đối chiếu |
|---|---|---|
| RQ1 · Ảnh giúp tìm thêm lần xảy ra đúng khi cách hỏi thay đổi không? | Thêm điểm ảnh CLIP vào xếp hạng chữ làm tăng Recall@K ở các câu diễn đạt lại. | Cùng câu, bản mô tả máy, bộ lọc và kho. So chữ với chữ + ảnh, theo từng ngôn ngữ. Theo dõi Precision@K và thử tráo ảnh giữa các cảnh. |
| RQ2 · Kiểm chứng bằng chứng giảm trả nhầm đến mức nào? | Bật kiểm chứng làm giảm tỷ lệ trả nhầm trên câu đảo thứ tự hoặc thiếu tín hiệu. | Cùng ứng viên và điểm trước khi lấy K. Báo đồng thời tỷ lệ từ chối nhầm và số lần tìm đúng ở ca dương. |
| RQ3 · Rà từng mệnh đề giúp mô tả trung thực hơn không? | Rà cùng một bản nháp từ VLM làm giảm số khẳng định sai hoặc thiếu căn cứ trên mỗi cảnh. | Hai người đối chiếu độc lập với nguồn. Theo dõi độ đủ sự kiện, nhất quán thời gian, số câu trống và tỷ lệ nhận xét kiểm được. |

Kết quả bằng nhau hoặc ngược chiều trên tập đã khóa không ủng hộ giả thuyết cải thiện. Thiếu đối chứng hoặc mẫu số bằng 0 thì ghi **chưa kết luận**. Chỉ đề xuất áp dụng khi chỉ số chính cải thiện và các chỉ số còn lại nằm trong giới hạn đã chốt ở [V08](#v08). Tách bằng chứng về tác dụng của từng thành phần khỏi chất lượng của cả hai PoC.

<a id="pham-vi" name="pham-vi"></a>

### 1.4 Scope · Phạm vi của Team 4

#### In-scope

| Giai đoạn | Công việc Team 4 [R1](#r1) | Điểm kiểm tra |
|---|---|---|
| Tuần 1–2 · Research & Technical Exploration | Học scene understanding, detection, tracking, temporal modeling, VLM/VLA, image và video captioning, embedding đa phương thức, vector database. Định nghĩa nhãn, schema, truy vấn và phép đo. | Nhóm giải thích được vì sao một cảnh được chọn, điều kiện nào chưa xác minh và bước thử đầu Tuần 3. |
| Tuần 3–4 · PoC Development & Feasibility Validation | Triển khai hai chiều trên mẫu của BDD100K, CoVLA và Waymo E2E Dataset theo quyền sử dụng. Lập metadata tìm kiếm và danh sách tình huống hiếm ưu tiên. | Manual inspection theo `accuracy`, `relevance`, `completeness`. Ghi riêng tình trạng từng nguồn, gồm cả phần chưa chạy. |
| Tuần 5–6 · Prototype Integration & Performance Evaluation | Demo 1 sinh mô tả kiểu CoVLA có thành phần cảnh, tương tác và đề xuất Ego. Demo 2 tìm cảnh hiếm có bằng chứng. | Đo `Recall@K`, `Precision@K`, `accuracy`, `event completeness` và `temporal consistency`. Trình cả lỗi và giới hạn tập đánh giá. |

**Phạm vi khảo sát mô hình.** CLIP [R3](#r3) và SigLIP2 [R4](#r4) là ứng viên đối chiếu văn bản với ảnh. Với Qwen4, có thể đối chiếu tên cụ thể `Qwen/Qwen4-35B-A3B` trên model card của Qwen [R5](#r5). Nhóm cần so sánh cách dùng nhiều ảnh với mô hình video–language, nhất là khi đảo thứ tự hành động. Từ 30/12, nhóm chọn API của mô hình này để sinh C1 khi lập chỉ mục. Hạn mức thực tế và chất lượng còn phải kiểm. Xem [V05](#v05).

#### Out-of-scope

- Huấn luyện hệ thống lái E2E hoàn chỉnh, điều khiển xe thực, sinh lệnh phanh/lái hoặc chứng nhận an toàn. Khuyến nghị trong PoC là văn bản phục vụ người kiểm tra.
- Xây HDMap, tái dựng 3D, vận hành máy chủ gán nhãn nhiều người hoặc xây chuẩn dữ liệu dùng chung cho cả chương trình. Team 4 tự chuẩn hóa dữ liệu cho hai PoC. Không đưa Kubernetes, Kafka, hạ tầng đa vùng hay vận hành production vào điều kiện để chạy thử.
- Suy rộng kết quả hai đoạn giả lập thành hiệu năng mô hình, tỷ lệ ca hiếm trong giao thông thực tế hoặc mức an toàn của xe.

#### Data Contract · Ranh giới làm việc độc lập

**Ngữ cảnh chương trình gốc.** Tên, quy mô và chuyên môn của năm nhóm trong hai cột đầu lấy từ [R2](#r2). Cột cuối mô tả cách Team 4 thực hiện [kế hoạch](task.md) theo quyết định phạm vi [DL17](#dl17). Trong suốt sáu tuần, Team 4 không cần dữ liệu đầu vào, công cụ, giao diện hay phê duyệt từ Team 1, Team 2, Team 3 hoặc Team 5.

| Nhóm và quy mô | Phạm vi chương trình gốc | Ranh giới làm việc độc lập của Team 4 |
|---|---|---|
| Team 1 · HDMap Generation · 5 | SLAM, hiệu chuẩn, hệ tọa độ, định dạng và trích xuất HDMap. | T4-01 khoanh vùng làn, vạch và hướng đèn trên khung được phép xem. T4-03 kiểm hệ quy chiếu nếu có. Khi thiếu căn cứ, giữ quan hệ áp dụng cho làn Ego ở `unknown`. |
| Team 2 · 3D Neural Rendering & Scenario Generation · 8 | Tái dựng 3D, tác nhân động, chỉnh quỹ đạo và sinh tình huống biên. | T4-01 và T4-02 tự dựng cặp đảo thứ tự, dùng mẫu A/B/D và ví dụ 9.3. T4-04 giữ các biến thể cùng cảnh gốc trong một tập và báo riêng dữ liệu giả lập. |
| Team 3 · VAM Tool Development · 6 | Công cụ gán nhãn và hiển thị, frontend, backend và máy chủ nhiều người dùng. | T4-03 hiển thị kết quả hai PoC qua CLI, xuất JSON và cho phép mở lại mốc cục bộ theo [12.1](#ch12). T4-04 lưu phiếu chấm riêng. |
| Team 4 · Scene Intelligence & Retrieval · 4 | Mô tả, phân loại, tìm kiếm ngữ nghĩa và truy xuất ca hiếm hoặc khó. | T4-01 kiểm chứng mô tả, T4-02 truy vấn và xếp hạng, T4-03 chuẩn hóa và phát lại, T4-04 quản lý đáp án và đánh giá. Một thành viên khác trong Team 4 kiểm tra lại từng đầu ra. |
| Team 5 · Data Engineering & Quality · 3 | Định dạng dữ liệu chung, tiền xử lý, metadata, kiểm tra, quản lý phiên bản và tích hợp. | T4-03 tự lập manifest, ánh xạ nguồn và kiểm khóa, kiểu, đơn vị, đồng hồ theo [9.1](#ch09). T4-04 rà các ca hợp lệ và ca bị từ chối. |

Mọi giao diện liên nhóm trong tương lai đều **tùy chọn, ngoài phạm vi bắt buộc và ngoài đường găng** (*out of critical path*). Việc trao đổi chỉ được thực hiện trong phạm vi quyền đã xác nhận. [V07](#v07) và [V18](#v18) đã đóng.

<a id="vao-ra" name="vao-ra"></a>

### 1.5 Input & Output · Đầu vào và đầu ra

#### Ba nguồn mục tiêu

| Nguồn | Thông tin đã đối chiếu từ tài liệu công khai | Mẫu đầu tiên cần mở và điều cần tránh |
|---|---|---|
| BDD100K [R6](#r6) | Có video, thuộc tính bối cảnh và các gói nhãn riêng cho detection, multi-object tracking. Gói tracking chỉ bao phủ một tập con. | Chọn một chuỗi có ID theo dõi và video tương ứng. Kiểm nhịp lấy mẫu của gói nhãn. Không kéo dài nhãn từ một keyframe thành hành vi cả clip. |
| CoVLA [R7](#r7) | Có ảnh theo khung, trạng thái xe như `vEgo`, `brakePressed`, quỹ đạo và mô tả ngôn ngữ. | Đối chiếu một khung với trạng thái và caption cùng mốc. Ghi riêng nguồn của từng nhận xét. Không dùng chính caption đã lập chỉ mục làm đáp án độc lập. |
| Waymo E2E Dataset [R8](#r8) | Tài liệu E2E mô tả chuỗi nhiều camera, quỹ đạo Ego, hướng đi dự định và dữ liệu khác nhau theo split. | Chọn cùng một mốc ở hai camera, ghép lịch sử Ego theo thời gian. Hướng dự định không chứng minh xe đã rẽ. Tách dữ liệu tương lai khỏi đầu vào khi đánh giá tại một mốc. |

**Cần kiểm chứng [V03](#v03).** Chưa khẳng định nhóm đã tải hoặc được phép sử dụng bất kỳ nguồn nào. T4-03 ghi cho từng nguồn gói/split, phiên bản, điều kiện truy cập và chia sẻ, cách đọc, mốc đồng bộ, trường quan sát được và phần thiếu. Demo giả lập chỉ giúp tiếp tục thử logic khi vướng quyền, phần kiểm chứng trên nguồn thật vẫn mở.

#### Hợp đồng tối thiểu giữa các bước

| Bước | Đầu vào | Đầu ra có thể kiểm tra |
|---|---|---|
| Đọc và chuẩn hóa | Nguồn, phiên bản, cảnh, camera, khung, thời gian và đường dẫn được phép dùng | Bản kê mở lại được. Giữ khóa gốc và cách chuyển thời gian. Tách nguồn thật với giả lập. |
| Scene-to-Text | Bản kê, chuỗi khung, nhãn hoặc tín hiệu có sẵn | Văn bản quan sát, đối tượng, các lần xảy ra sự kiện, tương tác, hành vi Ego và bằng chứng. Khuyến nghị và lý do ở trường riêng. |
| Lập chỉ mục | Phần quan sát được phép tìm, khóa bản ghi, thuộc tính lọc và khoảng thời gian | Mỗi biểu diễn truy ngược được về một bản ghi và phiên bản. Loại mã đáp án, nhãn phù hợp theo truy vấn và khuyến nghị khỏi nội dung tìm sự kiện. |
| Text-to-Scene | Câu hỏi, điều kiện bắt buộc, bộ lọc và K | Danh sách xếp hạng có mã cảnh, camera, sự kiện, khoảng xem, ảnh đại diện, điểm và lý do. Nếu không trả được, kèm trạng thái và điều kiện chưa thỏa. |
| Đánh giá | Cấu hình, dự đoán đã lưu và đáp án độc lập | Phiếu chấm có mốc và bất đồng. Báo cáo tách lỗi mô tả, truy xuất, mở lại và thiếu dữ liệu. |

**Quy ước triển khai đề xuất.** Trong mỗi cặp nguồn và phiên bản, định danh khung bằng `(scene_id, sensor_id, frame_idx)`. Khi gộp nguồn, thêm mã nguồn và `dataset_version` bên ngoài khóa này. Giữ `frame_id` gốc như `f02`. `frame_idx` là chỉ số nguyên theo luồng camera, cần ánh xạ rõ từ nguồn. Không suy thời gian chỉ từ chỉ số khung. Lưu thời gian tương đối từ đầu cảnh dưới dạng microgiây nguyên, khoảng nửa mở `[start_us, end_us)`. Điều kiện mở khung là `start_us ≤ timestamp_us < end_us`. Kiểm tra từng luồng riêng trước khi ghép camera.

<a id="use-cases" name="use-cases"></a>

### 1.6 Use Cases · Tình huống sử dụng

| Người dùng và yêu cầu | Kết quả kỳ vọng | Đối chứng dễ gây nhầm |
|---|---|---|
| Kỹ sư tìm “người đang qua đường trên vạch” | Ưu tiên đoạn có cùng người đi từ mép vào vạch và tiếp tục di chuyển. Mở từ trước lúc chuyển trạng thái. | Một người đứng cạnh vạch, người khác đang đi ở xa. |
| Người duyệt muốn mô tả một xe máy chuyển làn trước Ego | Chỉ ra xe máy, làn trước/sau, vị trí tương đối, diễn biến Ego nếu biết, tách khuyến nghị. | Xe máy đã ở phía trước từ đầu. Camera dịch chuyển làm thay đổi vị trí trên ảnh. |
| Kỹ sư tìm “đường đông khi trời mưa” | Kiểm tra bằng chứng mưa và mật độ theo cùng khoảng và tiêu chí đã định. | Mặt đường còn ướt hoặc hai điều kiện chỉ xuất hiện ở hai thời điểm rời nhau. |
| Người kiểm thử tìm “xe phía trước dừng trước đèn đỏ” | Theo dõi xe, xác định chuyển động về trạng thái dừng và đèn áp dụng cùng hướng. | Đèn đỏ thuộc nhánh cắt ngang, hoặc chỉ thấy xe đã đứng sẵn. |
| Nhóm đánh giá tìm ca hiếm có người xuất hiện sau xe che khuất | Trả cảnh có căn cứ gắn nhãn hiếm, kèm mốc bắt đầu nhìn thấy và giới hạn quan sát. | Đoạn mất dấu hoàn toàn hoặc tình huống khó nhưng chưa biết tần suất. |

**Ví dụ xuyên suốt từ [phiếu bài toán](Ngay-01/Phieu-bai-toan.md#ket-qua).** Với Q1 của `demo-day1`, người duyệt chọn `SIM-A`, camera `CAM_FRONT_DEMO`. Mở `[0, 3)` giây, hiển thị ảnh giây 2 và đánh dấu P01 đi vào vạch trong phần quan sát `[1, 3)`. Đổi thành Q4 “đứng cạnh vạch suốt đoạn” thì B phù hợp, A bị loại. D bị che nên để chưa rõ. Đây là kỳ vọng trong bài tập đã quy ước diễn biến liên tục. [Mục 2.4](#thoi-gian) phân biệt bài tập này với demo có bốn ảnh rời.

### 1.7 Expected Deliverables · Hồ sơ và sản phẩm

| Sản phẩm cuối kỳ [R1](#r1) | Cần chuẩn bị trong Tuần 1–2 | Bằng chứng nghiệm thu đề xuất ở Tuần 5–6 |
|---|---|---|
| D1 · Scene taxonomy và structured metadata/description schema | T4-04 và T4-01 định nghĩa nhãn, T4-03 ánh xạ nguồn. [Ch 8](#ch08) và [Ch 9](#ch09). | Bản có phiên bản, schema hợp lệ, ví dụ thường, hiếm và CoVLA-style. Người khác đọc đúng khung và nhận diện bản ghi sai. |
| D2 · Runnable PoC cho hai chức năng | T4-01, T4-02 và T4-03 thống nhất đầu vào, mô hình, giao diện và phương án dự phòng trong [Ch 7](#ch07), [Ch 12](#ch12), [Ch 13](#ch13). | Chạy lại được demo tìm ca hiếm và demo sinh mô tả trên đầu vào có quyền dùng. Mở được bằng chứng và giải thích ít nhất một ca thiếu dữ liệu. |
| D3 · Evaluation query set, retrieval metrics và scene-description quality report | T4-02 và T4-04 lập bộ câu, T4-03 khóa phiên bản nguồn. T4-01, T4-02 và T4-03 [chấm theo cặp](Phase-2.md#phan-cap), T4-04 rà và phân xử. [Ch 10](#ch10) và [Ch 11](#ch11). | Có truy vấn, đáp án tách biệt, kết quả thô, cách tính, số mẫu chấm được, lỗi theo nguồn và theo bốn nhóm kịch bản. |

Tại Ngày 10, dùng [BG36–BG40](task.md#ban-giao) để trình lần lượt nghiên cứu, dữ liệu và công cụ, kiến trúc, rủi ro và nghiệm thu. Ghi riêng trạng thái đã trình, đã nhận và quyết định kỹ thuật còn mở.

<a id="ch02" name="ch02"></a>

## Chương 2 – Scene Understanding

### 2.1 Definition · Hiểu một cảnh giao thông

Một **scene** theo nghĩa tại thời điểm là trạng thái môi trường, tác nhân và các quan hệ từ một góc quan sát. Một **scenario** mô tả sự phát triển của những trạng thái đó qua chuỗi hành động và sự kiện [R9](#r9). Trong repo, “cảnh nguồn” còn chỉ đơn vị dữ liệu có `scene_id`. Khi đọc kết quả cần phân biệt ID của bản ghi dài với thời điểm hay khoảng mà nhận xét có hiệu lực.

**Mục đích.** Từ câu “có người và vạch”, tiến tới nhận xét kiểm chứng được như “cùng người ở mép vỉa hè lúc đầu, hiện ở trong vùng vạch và tiếp tục đi về phía đối diện”. Mô tả thứ hai cho biết hành động, hướng và căn cứ. Nó vẫn để ngỏ việc người đó đã tới lề bên kia hay Ego đã phản ứng.

| Khái niệm | Cách dùng trong Team 4 | Ví dụ và giới hạn |
|---|---|---|
| Ego Vehicle | Xe mang hệ cảm biến làm mốc quan sát. | Mẫu `SIM_FIXED` là góc nhìn giả lập cố định. Không có căn cứ suy ra trạng thái một xe gắn camera. |
| Object và Agent | Object là thực thể quan sát được. Agent là tác nhân có thể hành động, kể cả khi tạm đứng yên. | Vạch là thành phần hạ tầng. Người đứng cạnh vạch là tác nhân. |
| Detection và track | Detection là phát hiện tại một mốc. Track nối các quan sát được cho là cùng thực thể qua nhiều mốc. | Hai hộp người gần nhau trên hai ảnh có thể thuộc hai người khác nhau. |
| State và event | State là trạng thái có hiệu lực ở một mốc hay một khoảng. Event là một lần hành động hoặc chuyển trạng thái có bằng chứng thời gian. | “Ở cạnh vạch” khác “bước từ lề xuống vạch”. |
| Interaction | Quan hệ giữa các hành động hoặc quỹ đạo của các tác nhân xác định. | Xe máy chuyển vào phần làn phía trước Ego cần cả quỹ đạo xe máy lẫn mốc tham chiếu Ego. |
| Evidence và provenance | Evidence là phần quan sát hỗ trợ nhận xét. Provenance ghi nhận xét đến từ nguồn, phép đo, quy tắc, mô hình hoặc người duyệt nào. | Một caption tự động có thể dẫn tới khung cần xem. Nguồn video hoặc tín hiệu đồng bộ mới giúp kiểm tra nhận xét đó. |

**Nguyên lý làm việc đề xuất.** Đọc khung và thời gian → nhận diện thực thể → nối quan sát cùng tác nhân → so vị trí với mốc ổn định → tìm thay đổi và khoảng mất dấu → đối chiếu tín hiệu Ego → tạo mô tả có bằng chứng. Ở mỗi bước lưu cả phần chưa rõ. Có thể thử bằng nhãn nguồn, người xem chuỗi hoặc mô hình. Nhãn nguồn phụ thuộc phạm vi annotation, chấm tay tốn thời gian, còn mô hình có thể tự bổ sung chi tiết. Cùng một phiếu kiểm giúp so sánh ba cách.

<a id="thanh-phan" name="thanh-phan"></a>

### 2.2 Scene Components · Từ đầu vào đến nhận xét có thể tra cứu

Bảng sau là khung phân tích cho CV05–CV08. Tên trường là đề xuất để nối sang Chương 8–10. Chưa coi chúng là trường có sẵn trong `segments.json` hay schema đã được duyệt.

| Thành phần | Nguồn và đầu ra dự kiến | Câu hỏi kiểm chứng |
|---|---|---|
| Nguồn, cảm biến và thời gian | Bản kê giữ `scene_id`, `sensor_id`, chỉ số, thời gian, phiên bản, cờ giả lập và đường dẫn. | Người thứ hai có mở được đúng khung ở cùng camera? |
| Hình học và mốc cố định | Làn, vùng vạch, mép đường, giao lộ, hướng quan sát. Ghi hệ quy chiếu. | Mốc có nhìn rõ và dùng được ở cả hai thời điểm? |
| Surrounding objects | `objects` gồm lớp, định danh trong phạm vi theo dõi, vị trí theo mốc và mức che khuất. | Có đang nối người đứng ở trái với người đi ở phải? |
| Traffic conditions | `traffic_conditions` tách mật độ, trạng thái dòng xe, thời tiết và tầm nhìn. | Mưa đang diễn ra hay chỉ có đường ướt? Mật độ xét ở vùng nào và lúc nào? |
| Traffic controls | `traffic_control` lưu loại, trạng thái, làn/hướng áp dụng và khoảng quan sát. | Thấy một đèn đỏ có chứng minh nó điều khiển hướng vừa xét? |
| Diễn biến | `event_intervals` nối chủ thể, hành động, biên thời gian, mốc hỗ trợ và phần bị khuất. | Có phân biệt đầu quan sát được với đầu thực của sự kiện? |
| Object interactions | `agent_interaction` ghi vai trò từng bên, biến đổi quan hệ và bằng chứng theo thời gian. | Có dữ liệu cả trước và sau khi nhập làn? |
| Ego behavior | `ego_motion_available` và `ego_behavior` gắn với tín hiệu, đơn vị và chất lượng đồng bộ. | Có đủ mốc để xác nhận thay đổi tốc độ của chính Ego? |
| Recommended Ego actions | `recommended_ego_action` có lý do, điều kiện và trạng thái duyệt riêng. | Bỏ trường này khỏi chỉ mục có làm biến mất một hành vi “đã xảy ra” không? Nếu có, cần rà rò rỉ. |
| Nhóm kịch bản | Nhãn nhiều giá trị, `rare_tag` kèm căn cứ và phiên bản tập đối chiếu. | Đã có mẫu số để gọi hiếm, hay mới chỉ là ca cần tìm? |

**Mức bằng chứng đề xuất.** Mỗi nhận xét giữ `evidence_status` và `provenance`. `supported` dùng khi quan sát đủ để xác nhận. `contradicted` dùng khi có chứng cứ bác bỏ chính nhận xét đó. `unknown` dùng khi thiếu, bị che hoặc các nguồn còn mâu thuẫn. Với giá trị chưa xác định, dùng `null` kèm lý do. “Chưa chấm” là trạng thái công việc riêng của người đánh giá. Điểm tương đồng và confidence của mô hình không thay thế mức bằng chứng.

### 2.3 Spatial Relationships · Quan hệ không gian

Khi nói “xe ở bên trái”, cần nêu bên trái của ảnh, của Ego hay của hướng lưu thông. Một phát hiện từ camera sau không thể được diễn giải mặc định như ảnh từ camera trước. Mỗi nhận xét dùng bộ **chủ thể, quan hệ, mốc tham chiếu, hệ tọa độ và thời điểm**.

| Hệ quy chiếu | Điều có thể ghi khi đã kiểm tra | Điều cần thêm bằng chứng |
|---|---|---|
| Ảnh của một camera | Vị trí theo pixel, chân người so với vùng vạch nhìn thấy, góc bị che. | Khoảng cách mét, tốc độ thực và vị trí trong làn nếu thiếu thông tin hình học. |
| Ego | Trước/sau, trái/phải hoặc khoảng cách trong hệ trục có định nghĩa và đơn vị. | Phép biến đổi cảm biến → xe, hiệu chuẩn đúng phiên bản và thời gian tương ứng. |
| Đường hoặc bản đồ | Cùng làn, đi từ làn kề vào làn Ego, đèn áp dụng cho hướng đi. | Liên kết hình học hoặc bằng chứng trực quan đủ rõ. Ghi chưa rõ khi có nhiều cách gán. |

**Ví dụ qua vạch.** Khung có hộp bao người chạm vùng vạch có thể chỉ cho thấy thân người che sọc trắng theo phối cảnh. T4-01 cần kiểm vị trí tiếp xúc chân với mặt đường, so với mép vỉa hè và hướng dịch chuyển qua chuỗi. Khi chân bị khuất, lưu khoảng mất quan sát. Nếu Ego tiến lên, so lại người với mốc đường ở từng khung trước khi kết luận họ đã di chuyển.

**Kiểm tra chống ghép sai.** P01 đứng cạnh vạch và P02 đi bên ngoài vùng vạch. Cảnh chứa cả “người”, “đi” và “vạch”. Truy vấn “người đang đi trên vạch” đòi vị trí và hành động đồng thời thuộc cùng tác nhân. Nếu không gắn được định danh, giữ chưa rõ.

<a id="thoi-gian" name="thoi-gian"></a>

### 2.4 Temporal Relationships · Quan hệ thời gian

Tìm đúng clip và xác định khoảng hành động trong clip là hai bước cần kiểm tra riêng. Bài toán định vị hoạt động bằng câu mô tả trong TALL là một tham chiếu cho bước thứ hai [R10](#r10).

#### Đọc bằng chứng Ngày 1

| Mẫu giả lập | 0 giây · f00 | 1 giây · f01 | 3 giây · f03 |
|---|---|---|---|
| A | ![A lúc đầu ở mép đường](samples/day01/frames/001_00.png) | ![A đã vào vạch](samples/day01/frames/001_01.png) | ![A tiến về phía đối diện và vẫn ở trên vạch](samples/day01/frames/001_03.png) |
| B | ![B có cùng ảnh đầu như A](samples/day01/frames/002_00.png) | ![B vẫn ở vỉa hè](samples/day01/frames/002_01.png) | ![B vẫn đứng ở mép vỉa hè](samples/day01/frames/002_03.png) |

Xem cả [bốn mốc và khung đại diện f02](samples/day01/README.md). Ở A, lần đầu nhìn thấy người ở trên vạch là giây 1. Nếu chỉ dựa vào các ảnh, thời điểm chuyển từ lề vào vạch nằm sau giây 0 và không muộn hơn giây 1. Chưa thấy lúc sang tới lề đối diện. Ở B, vị trí chân giống nhau tại bốn mốc. Phần giữa các mốc chưa được quan sát liên tục.

| Thuộc tính | [Phiếu thảo luận](Ngay-01/Phieu-bai-toan.md#bang-chung) | [Demo thực thi](samples/day01/segments.json) |
|---|---|---|
| Phiên bản và mẫu | `demo-day1`, A/B/D, ví dụ `SIM-A` | `t4-day01-synthetic-v1`, chỉ A/B, `t4_sim_001` và `t4_sim_002` |
| Thời gian | Giả định liên tục `[0, 3)` giây. A có phần qua vạch quan sát được `[1, 3)`, ảnh xem trước ở giây 2. | Cửa sổ `[0, 4000000)` µs, khung ở giây 0, 1, 2, 3. Chưa gán biên sự kiện chuẩn. |
| Câu hỏi | Q1–Q5. Q4 yêu cầu đứng cạnh vạch **suốt đoạn**. D mất dấu từ giây 1. | Q01–Q05. Q04 hỏi **đang đứng chờ**. Q05 để trống hành động và trạng thái thời gian. |
| Kết luận hợp lệ | Được dùng diễn biến giả định để học cách gán nhãn. | Chấm độ nhạy với câu chữ trên hai caption viết tay. Không chuyển đáp án Q4 cho Q04. |

#### Quy tắc thực hành

- **Trước và sau.** Với hai khoảng nửa mở có biên xác định, X kết thúc không muộn hơn khi Y bắt đầu nếu `end_X ≤ start_Y`. Khi câu đòi “rồi”, kiểm thêm đúng tác nhân và quan hệ chuyển tiếp cần tìm.
- **Đồng thời.** Có phần giao dương khi `max(start_X, start_Y) < min(end_X, end_Y)`. Nếu câu hỏi yêu cầu “bắt đầu giảm tốc khi bước xuống”, phải kiểm mốc bắt đầu thay vì chỉ so hai khoảng dài.
- **Suốt đoạn.** Chỉ xác nhận khi có độ phủ theo quy tắc quan sát đã thống nhất. Không kéo dài trạng thái cuối cùng xuyên qua đoạn bị che.
- **Biên chưa rõ.** Giữ mốc thấy lần cuối ở trạng thái cũ và mốc thấy lần đầu ở trạng thái mới. Khi khoảng bất định có thể đảo kết luận, để `unknown`. Cuối video chưa chắc là cuối hành động.

**Phép thử P1-01.** Tạo một cặp giữ nguyên tác nhân, vật thể và từ vựng nhưng đảo thứ tự “đứng rồi đi” thành “đi rồi đứng”. Kết quả mong đợi phải đổi theo truy vấn. Cách xây cặp video giống phần tĩnh và khác yếu tố thời gian được dùng trong TempCompass [R11](#r11). Cặp A/B hiện tại chỉ đối lập đi và đứng, chưa phải cặp đảo thứ tự.

### 2.5 Agent Interactions · Tương tác giữa tác nhân

Trong tình huống nhập làn, đọc quỹ đạo của từng xe riêng lẻ dễ bỏ qua quan hệ giữa chúng. Nghiên cứu về dự đoán chuyển động tương tác của Ettinger và cộng sự minh họa lý do cần xem nhiều tác nhân cùng lúc [R12](#r12). Đây là tham chiếu phương pháp từ **Waymo Open Motion Dataset**. Nguồn mục tiêu của Team 4 ở [mục 1.5](#vao-ra) là **Waymo E2E Dataset**. Hai nguồn có phạm vi nhãn riêng.

**Ví dụ cần tìm.** “Xe máy chuyển làn vào phía trước Ego, sau đó Ego giảm tốc.” T4-01 và T4-03 cần kiểm chuỗi theo từng mệnh đề.

| Mốc | Bằng chứng cần có | Kết luận nếu thiếu |
|---|---|---|
| Trước khi đổi làn | Cùng xe máy ở làn kề, nhận diện được làn Ego và hướng chuyển động. | Nếu chỉ thấy xe ở phía trước ngay từ đầu, chưa chứng minh chuyển làn. |
| Trong lúc đổi làn | Có mốc xe đi qua ranh giới làn hoặc chuyển tương quan với vùng đường đã xác định. | Nếu bị che tại điểm quyết định, lưu hai biên có thể quan sát và mức bất định. |
| Sau khi đổi làn | Xe đó ở phía trước trong làn Ego, có định danh và thời gian nối được với mốc trước. | Nếu có thể đã đổi ID, chưa xác nhận cùng tác nhân. |
| Phản ứng của Ego | Có bằng chứng giảm tốc của Ego và thứ tự phù hợp. | Có thể giữ nhận xét nhập làn độc lập. Chặn kết quả cho câu yêu cầu thêm giảm tốc. |

Trong mô tả, dùng “sau đó” khi chỉ có bằng chứng thứ tự. Từ “vì” cần căn cứ bổ sung về quan hệ nhân quả. Sự có mặt của nhiều xe chưa đủ để gọi một cảnh là nhiều tương tác. T4-04 cần chỉ ra những cặp nào thực sự liên quan và sự kiện nào nối chúng.

<a id="ego" name="ego"></a>

### 2.6 Ego Vehicle Behavior & Recommended Actions

**Hành vi quan sát** trả lời “xe đã làm gì?”. **Khuyến nghị** trả lời “người duyệt có thể cân nhắc hành động nào trong điều kiện này?”. Hai loại thông tin có nguồn, cách chấm và quyền tham gia tìm kiếm khác nhau.

| Nhận xét | Bằng chứng chấp nhận trong thiết kế đề xuất | Điều không đủ để kết luận |
|---|---|---|
| Ego giảm tốc | Tốc độ đồng bộ theo thời gian hoặc ước lượng chuyển động đã được kiểm chứng, có đơn vị và khoảng xét. | Một ảnh đơn, người đang qua đường, hoặc câu “nên giảm tốc”. |
| Có tác động phanh | Tín hiệu phanh được xác định ý nghĩa, khớp với mốc và xe đang xét. | Chỉ thấy tốc độ giảm. Chưa biết cơ chế gây giảm tốc. |
| Ego chuyển hướng | Diễn biến hướng/quỹ đạo hoặc chuỗi hình có căn cứ hình học phù hợp. | Chỉ thấy xi nhan hoặc hướng đi dự định. |
| Hành động đề xuất | Ngữ cảnh, lý do, phạm vi áp dụng và quy tắc tham chiếu được duyệt. | Dùng đầu ra VLM chưa kiểm tra như đáp án hoặc như lệnh điều khiển. |

**Mẫu mô tả CoVLA-style cho đoạn A.** Nhóm dùng dạng mô tả gắn ngôn ngữ với diễn biến và tín hiệu xe, lấy cảm hứng từ [R7](#r7). Các trường về mức bằng chứng và khuyến nghị dưới đây là đề xuất nội bộ [V04](#v04).

| Phần | Nội dung mẫu lấy từ chuỗi `t4_sim_001` |
|---|---|
| Quan sát có thể tìm | “Lúc đầu một người ở mép vỉa hè. Từ f01 đến f03, người này ở trong vùng vạch và tiến về phía đối diện.” |
| Thành phần và giới hạn | Có người và vạch qua đường. Chưa thấy người tới lề bên kia. Chưa có bằng chứng về phản ứng của phương tiện hay trạng thái đèn cho hướng Ego. |
| Ego quan sát | `ego_motion_available = false`, `ego_behavior = null`, `evidence_status = unknown` cho mệnh đề giảm tốc. `provenance` dẫn về `SIM_FIXED`, f00–f03, nguồn giả lập thiếu tín hiệu Ego. |
| Đề xuất minh họa cần duyệt | “Nếu hướng di chuyển của Ego đi qua vùng người đang băng qua, cần xem xét nhường đường.” Chưa xác định đường đi Ego từ mẫu. Giữ câu này ngoài phần lập chỉ mục quan sát. |
| Kết quả truy vấn dự kiến | Có bằng chứng cho phần “người đang qua vạch”. Với câu đầy đủ ở P1-02 trên tập A/B, trả `[]` và lý do `insufficient_evidence`. |

**Phân biệt ba kết quả.** Thiếu dữ liệu chuyển động khác với có dữ liệu chứng minh tốc độ giữ nguyên. Trường hợp thứ nhất là chưa rõ, trường hợp thứ hai có thể bác bỏ “giảm tốc” trong khoảng đã kiểm chứng. Khi người dùng chỉ hỏi “ở gần vạch” như Q05, chính điều kiện tìm đang rộng. Không tự thêm tiêu chí giảm tốc hay đứng chờ. Điểm cần chốt về ngôn ngữ và câu hỏi xem [V02](#v02).

<a id="kich-ban" name="kich-ban"></a>

### 2.7 Driving Scenario Examples · Bốn nhóm kịch bản

Các nhóm có thể giao nhau. Những ví dụ sau là **đề xuất chọn mẫu**. Chỉ đánh dấu nhóm đã kiểm chứng khi có bằng chứng gắn với dữ liệu và quy tắc cụ thể.

| Nhóm | Cảnh và truy vấn thử | Bằng chứng quyết định | Phản ví dụ hoặc giới hạn |
|---|---|---|---|
| Normal · thông thường | Đoạn đường rõ vạch, xe đi ổn định. “Tìm lúc xe phía trước giữ làn trên đường thoáng.” | Theo cùng xe trong một khoảng, thấy ranh giới làn phù hợp và có căn cứ về trạng thái dòng xe. | Không gán normal chỉ vì bản ghi thiếu nhãn hiếm. |
| Rare · ứng viên hiếm | Người đi bộ xuất hiện từ sau xe tải dừng gần vạch. “Tìm lúc người vừa lộ ra từ vùng bị xe tải che rồi bước vào vạch.” | Thấy vùng che, mốc xuất hiện và hành động tiếp theo. Ghi tần suất theo tập đã chốt hoặc căn cứ ưu tiên riêng. | D trong bài tập chỉ cho thấy mất dấu. Không có mốc xuất hiện lại, cũng chưa có tần suất. |
| Challenging · khó | Mưa, phản chiếu và che khuất tại giao lộ. “Tìm lúc xe trước dừng khi đèn áp dụng cho hướng xe đó đang đỏ.” | Phân biệt trạng thái đèn, hướng áp dụng, chuyển động xe và thời gian cùng hiệu lực. Ghi lý do khó. | Nếu đèn bị che, có thể nhận ca khó nhưng chưa xác nhận điều kiện đèn đỏ. |
| Interaction-heavy · nhiều tương tác | Xe máy nhập làn trước Ego trong khi người đi bộ vào vạch, xe trước dừng. “Tìm chuỗi nhập làn rồi xe trước dừng gần người qua đường.” | Khớp từng ID, vai trò, làn và thứ tự. Kiểm tra hai quan hệ xe máy–Ego và xe trước–người đi bộ riêng. | Nhiều xe đỗ cạnh nhau chỉ cho thấy mật độ. Không tự gán phản ứng hay nguyên nhân. |

**Cách kiểm tra độ hiếm đề xuất.** Đóng băng phiên bản tập cảnh và quy tắc chọn mẫu. Với một loại sự kiện, đếm số cảnh gốc có ít nhất một lần xảy ra đã xác nhận, chia cho số cảnh gốc đủ quan sát và đã được chấm cho loại đó. Báo riêng số cảnh chưa rõ, nguồn và cách lấy mẫu. Nếu mẫu được tuyển theo ca khó, tỷ lệ chỉ mô tả tập đã tuyển. Danh sách ưu tiên của mentor có thể định hướng thu thập trước khi biết tần suất. Ghi rõ căn cứ ưu tiên để tránh trình bày thành độ hiếm đo được [V06](#v06).

**Bài kiểm tra đầu Ngày 2.** T4-01 chỉ ra mốc còn thấy cùng người và mốc mất dấu. T4-02 đổi “đang” thành “suốt đoạn” rồi giải thích điều kiện khớp. T4-03 mở đúng camera, ảnh và thời gian. T4-04 ghi kết luận phù hợp, không phù hợp hay chưa đủ bằng chứng. Dùng [CV05–CV08 và BG05–BG07](task.md#ngay-2) để ghi các điểm bất đồng trước khi viết Chương 3.

<a id="ch03" name="ch03"></a>

## Chương 3 – Object Detection & Tracking

**Ngày 2–3 · T4-01 chủ trì · Đã soạn, chờ rà**
[Đầu ra](#track-output) · [Cách xử lý](#track-flow) · [Lựa chọn mô hình](#track-models) · [Bàn giao cho Chương 4](#track-apply) · [Ca kiểm tra](#track-cases)

**Câu hỏi của CV05.** Khi một người đứng cạnh vạch rồi có người bước xuống, bằng chứng nào cho phép nói đó là cùng người? Phát hiện đúng hai người trên từng ảnh vẫn có thể dẫn tới một mô tả sai nếu hệ thống ghép nhầm danh tính giữa các ảnh.

### 3.1 Definition

| Thuật ngữ | Đơn vị và ý nghĩa trong PoC | Giới hạn |
|---|---|---|
| Object detection | Với một khung, detector đề xuất các vùng bao đối tượng, lớp và điểm phát hiện [R13](#r13). | Một hộp người sát vạch chưa chứng minh chuyển động. |
| Data association | Ghép quan sát hiện tại với các đường theo dõi đã có. Trong một camera và một mốc, mỗi quan sát chỉ ghép với tối đa một đường theo dõi và ngược lại. | Phương án có điểm tốt nhất vẫn có thể sai hoặc hòa với phương án khác. |
| Multi-object tracking (MOT) | Theo dõi đồng thời nhiều đối tượng bằng cách cập nhật trạng thái và ID qua chuỗi khung. SORT là một ví dụ của cách tiếp cận tracking-by-detection [R14](#r14). | ID do tracker cấp là giả thuyết về tính liên tục. ID có thể bị đổi hoặc tách. |
| Tracklet | Đoạn theo dõi cục bộ có chuỗi quan sát mà nhóm chấp nhận nối với nhau. Một lần mất dấu có thể chia một track thành nhiều tracklet. | Nối lại ID sau che khuất không khôi phục được bằng chứng trong phần đã mất. |
| ID switch | ID đang theo một người bị gán sang người khác hoặc một người đổi ID trong chuỗi đối chiếu. | Muốn xác nhận lỗi cần xem lại danh tính theo thời gian. Khi chưa phân định được, ghi nghi vấn. |
| Occlusion · che khuất | Một phần hoặc toàn bộ đối tượng bị vật khác che từ góc nhìn đang xét. | Thiếu detection cũng có thể do ảnh mờ, đối tượng ra khỏi khung hoặc detector bỏ sót. |
| Re-identification (ReID) | Đánh giá khả năng hai quan sát rời nhau thuộc cùng tác nhân bằng dấu hiệu ngoại hình kết hợp chuyển động, vị trí và thời gian. Deep SORT minh họa cách thêm đặc trưng ngoại hình [R18](#r18). | Hai người mặc giống nhau vẫn có thể bị ghép sai. Điểm ReID cao chưa xác nhận danh tính. |

**2D và 3D object detection.** Trong ảnh 2D, một phát hiện có thể biểu diễn bằng hộp pixel `(x1, y1, x2, y2)`. Trong 3D, cần tâm `(x, y, z)`, kích thước, hướng và hệ tọa độ xác định. CenterPoint là ví dụ phát hiện tâm vật thể trong đám mây điểm [R20](#r20). Hộp 2D của một xe ở xa có thể nhỏ như hộp của xe nhỏ ở gần. Với ảnh chưa hiệu chuẩn, PoC chỉ báo quan hệ quan sát được trên ảnh.

**Hai chiều hỗ trợ.** Với *tracking-by-detection*, detector tạo quan sát từng khung, sau đó tracker ghép chúng. Với *detection-by-tracking*, thông tin từ track trước giúp tìm lại vị trí hoặc đối chiếu một phát hiện yếu trên khung mới. Công trình Detect to Track and Track to Detect minh họa cách kết hợp hai nhiệm vụ [R19](#r19). Nhóm chỉ dùng vị trí dự báo để đề xuất vùng cần xem. Mỗi quan sát được công nhận vẫn phải có bằng chứng tại khung đó.

### 3.2 Purpose

Đích của bước này là cung cấp cho [Chương 4](#ch04) một chuỗi quan sát có thể kiểm tra và chỉ rõ nơi chuỗi bị đứt. Mức bằng chứng cần thiết tùy theo câu hỏi.

| Mệnh đề cần kiểm tra | Bằng chứng tối thiểu đề xuất | Khi chưa đủ |
|---|---|---|
| “Có người cạnh vạch” | Một khung nhìn rõ cùng người và vị trí chân so với mép vạch. | Nếu chỉ có hộp người, lưu phát hiện và để quan hệ với vạch chưa rõ. |
| “Người đó bước lên vạch rồi tiếp tục đi” | Nối được cùng người qua mốc ở lề, mốc vào vùng vạch và mốc tiếp tục di chuyển. | Ghi các vị trí riêng. Chặn suy luận về thứ tự nếu có khả năng đổi người. |
| “Người đó đứng cạnh vạch suốt đoạn” | Có đủ độ phủ theo quy ước lấy mẫu, cùng ID và mốc đường ổn định trong toàn khoảng xét. | Nếu mất quan sát ở giữa, không dùng hai đầu mút để khẳng định “suốt đoạn”. |
| “Ego giảm tốc khi người bước xuống” | Có sự kiện người đi bộ và tín hiệu Ego đồng bộ theo [mục 2.6](#ego). | Giữ phần người đi bộ nếu đủ căn cứ. Không lấy chuyển động hộp ảnh làm tốc độ Ego. |

### 3.3 Input

T4-03 giao bản kê và cách mở lại ảnh. T4-01 xử lý từng luồng camera theo thời gian, giữ riêng nguồn và phiên bản. Bản kê Ngày 1 giữ nguyên định dạng cũ. Các trường bổ sung sau thuộc giao diện PoC đề xuất.

| Đầu vào | Kiểm tra trước khi chạy |
|---|---|
| Khóa nguồn | Trong phạm vi `(dataset_id, dataset_version)`, mỗi khung có `(scene_id, sensor_id, frame_idx)` duy nhất. Bắt buộc camera hợp lệ. Giữ `frame_id` gốc và bảng quy đổi sang chỉ số nguyên của luồng. |
| Đồng hồ | Kiểm `type(x) is int` với `frame_idx`, `timestamp_us` và biên thời gian. Loại bool và float. Kiểm thời gian tăng trong từng luồng và nằm trong cửa sổ xem. Giữ bước thời gian thực giữa các mốc. |
| Ảnh | Kiểm đường dẫn, khả năng giải mã, chiều rộng, chiều cao và thứ tự kênh màu. Lưu phép co giãn hoặc đệm ảnh để quy đổi hộp về ảnh gốc. |
| Nhãn tùy nguồn | Kiểm lớp, định dạng hộp, ID, cờ che khuất, nhịp gán nhãn và phạm vi có nhãn. Không coi khung không được gán nhãn là khung không có người. |
| Mốc không gian | Khi xét qua vạch, cần vùng vạch hoặc mốc đường có thể kiểm tra ở từng ảnh. Có thể đánh dấu thủ công trên mẫu nhỏ. Nếu mốc hoặc chân bị che, chỉ kết luận phần còn nhìn thấy. |

Với [mẫu A và mẫu B](samples/day01/README.md), `f00` đến `f03` là bốn mốc lấy mẫu của từng cảnh. Đề xuất ánh xạ sang `frame_idx` từ 0 đến 3 cho đúng phiên bản này. Khi nhập video khác, lấy chỉ số từ bản kê nguồn để tránh đánh số lại theo từng đoạn cắt.

**Kiểm tra [P1-03](#p1) khi đọc dữ liệu.** Với `frame_idx` và thời gian `timestamp_us` (µs tương đối đầu cảnh), kiểm kiểu trước khi so giá trị. Chỉ số khung là số thứ tự, không có đơn vị thời gian. Thử riêng `False`, `1000000.5`, camera rỗng và khóa trùng trong cùng camera. Cả bốn phải bị từ chối. Cùng chỉ số trên hai camera hợp lệ tạo hai khóa khác nhau.

<a id="track-output" name="track-output"></a>

### 3.4 Output

**Hợp đồng đề xuất cho T4-01 → T4-03.** Khóa `(scene_id, sensor_id, frame_idx)` xác định một khung trong một nguồn và phiên bản. Một khung có thể có nhiều người. Dùng thêm `observation_id` để chọn đúng người trên khung và `run_id` để tách các lần chạy.

| Bản ghi | Nội dung cần giữ | Quy tắc đọc lại |
|---|---|---|
| Khung | Khóa khung, `frame_id` gốc, `timestamp_us`, kích thước, đường dẫn và trạng thái đọc. | Giữ cả khung đã đọc nhưng không phát hiện gì. Phân biệt với khung chưa đọc được. |
| Quan sát | `observation_id`, khóa khung, `class_label`, `bbox_xyxy`, `detection_score` và `provenance`. | Hộp theo pixel ảnh gốc, gốc trên trái, trục x sang phải và y xuống dưới. Kiểm `0 ≤ x1 < x2 ≤ width` và `0 ≤ y1 < y2 ≤ height`. Điểm để `null` khi nguồn không cung cấp. |
| Liên kết | `track_id` cục bộ theo lần chạy, cảnh và camera, `tracklet_id`, hai quan sát liên quan, `association_status` và lý do. | Định danh riêng theo lớp nếu chạy tracker riêng từng lớp. Chưa nối xuyên camera. ID từ nhãn nguồn và ID mô hình có trường xuất xứ riêng. |
| Bằng chứng | Mệnh đề, `evidence_status`, các khóa quan sát hỗ trợ, mốc cuối thấy rõ, mốc thấy lại nếu có, lý do thiếu và nguồn. | Chấm theo từng mệnh đề. Có thể xác nhận “có người” đồng thời chưa biết “cùng người như trước”. |

Dùng `observed` cho liên kết có quan sát được chấp nhận, `ambiguous` khi có nhiều cách ghép hợp lý và `lost` khi thiếu quan sát để cập nhật. Nếu tracker dự báo vị trí lúc mất dấu, lưu riêng `predicted_bbox` để tìm ứng viên. Không tạo hộp quan sát giả hoặc chuyển dự báo đó sang mô tả.

Tách `visibility_status` khỏi `association_status`. Dùng `occluded` khi có căn cứ về vật che. Một người bị che một phần vẫn có thể theo dõi được. Dùng `lost` khi không còn quan sát đủ tin cậy để nối ID, kể cả khi chưa biết nguyên nhân. Nếu bị che đúng lúc chuyển từ lề vào vạch, nhận xét về mốc chuyển phải mang `evidence_status = unknown` cho đến khi có bằng chứng bổ sung.

**Quy tắc `evidence_status` theo [mục 2.2](#thanh-phan).** `supported` cần mốc xác nhận chính mệnh đề đang xét. `contradicted` cần phản chứng quan sát được. `unknown` áp dụng khi thiếu mốc, nghi đổi ID hoặc chưa xác định được vị trí. Lúc mất dấu, kết thúc phần có bằng chứng tại mốc cuối thấy rõ. Nếu chưa thấy lại, giữ mốc tái xuất bằng `null`. Không kéo dài trạng thái cũ đến biên cuối video.

<a id="track-flow" name="track-flow"></a>

### 3.5 Working Principle

```mermaid
flowchart TD
    F["Khung theo camera → Detect"] --> T{"Associate / Track<br/>Ghép đủ tin cậy?"}
    T -->|Có| U["Cập nhật tracklet"]
    T -->|Mất dấu hoặc mơ hồ| G["Dừng nối và ghi khoảng trống"]
    G --> R["Khi thấy lại, kiểm tra nối lại ID"]
    R -->|Đủ căn cứ| J["Giữ ID, mở tracklet mới"]
    R -->|Chưa đủ| N["Tạo ID mới, giữ nghi vấn"]
```

1. **Khởi tạo.** Tách luồng theo cảnh và camera. Quan sát đầu tiên tạo tracklet mới khi đủ điều kiện. Một phát hiện mới chưa có tiền nhiệm không đồng nghĩa với một lần mất dấu.
2. **Dự báo và ghép.** Với SORT, bộ lọc Kalman dự báo vị trí hộp. So độ chồng lấp `IoU = diện tích giao / diện tích hợp` giữa hộp dự báo và hộp phát hiện. Giải bài toán gán một–một trên ma trận tương ứng và loại các ghép không đạt ngưỡng [R14](#r14) [R15](#r15).
3. **Kiểm tra sau ghép.** Team 4 đề xuất tách theo lớp, kiểm bước thời gian và đánh dấu khi hai cách gán khó phân biệt. Khi ghép mơ hồ, giữ các detection độc lập và dừng kết luận về danh tính. Đây là bước kiểm tra bổ sung của PoC.
4. **Xử lý thiếu quan sát.** Với khung giải mã được nhưng không có detection, vẫn cập nhật tracker với đầu vào rỗng theo giao diện SORT [R15](#r15). Với khoảng thiếu khung hoặc nhịp bất thường, lưu mốc thật, tách chuỗi nếu chưa có mô hình thời gian thích hợp. Không giả định hai lần gọi liên tiếp luôn cách nhau cùng số giây.
5. **Tái xuất hiện.** Thử nối lại bằng định danh nguồn hợp lệ hoặc bằng chứng đối chiếu rõ. Nếu chưa đủ, cấp tracklet mới. Dù nhận lại đúng người, hành động trong khoảng mất dấu vẫn chưa rõ.

<a id="track-models" name="track-models"></a>

### 3.6 Methods/Models

**Phase 2.** Ưu tiên hộp và ID có sẵn. Chi thiết lập G053 YOLO26m R2, CVAT từ ngày 11–13, thử ByteTrack trên clip tập dượt. [Người rà ngoài cặp](Phase-2.md#gan-nhan) sửa phần thiếu. Lưu riêng gợi ý, bản sửa và căn cứ sự kiện.

**Phương án CPU khảo sát trong Phase 1.** Dùng **SSDLite320 MobileNetV3 Large + SORT** cho một camera, xử lý lần lượt từng khung. Detector có đầu vào nội bộ 320 × 320 và bộ trọng số `SSDLite320_MobileNet_V3_Large_Weights.COCO_V1` [R13](#r13). SORT sử dụng hình học hộp và chuyển động, tránh thêm một mô hình nhận dạng ngoại hình ở lần thử đầu [R14](#r14). Đổi lại, cần kiểm tra kỹ người nhỏ, che khuất và giao cắt.

**Trạng thái.** Cặp mã nguồn mở SSDLite320 + SORT là **đề xuất khảo sát**, chưa đo toàn luồng trên máy nhóm. Deep SORT và CenterPoint chỉ là tài liệu tham khảo, chưa thử nghiệm. Phiên bản mã, quyền dùng trọng số và cấu hình triển khai thực tế [TBD – cần verify] theo [V12](#v12).

| Phương án | Cách chạy thử | Phạm vi kết luận |
|---|---|---|
| Xem chuỗi bằng tay | T4-01 đánh dấu vị trí theo từng mốc của mẫu A, mẫu B và mẫu D. T4-04 chấm riêng rồi đối chiếu. | Kiểm quy tắc mô tả và xét đủ bằng chứng trong khi chờ dữ liệu. |
| Nhãn MOT có sẵn | Nếu đã xác nhận quyền, T4-03 ghép BDD100K MOT 2020 Labels với chuỗi ảnh tương ứng, giữ ID trong phạm vi từng video [R6](#r6) [R16](#r16). Kiểm nhịp lấy mẫu trước khi nối sang video gốc. | Có thể bỏ qua detector/tracker để thử logic sự kiện. Ghi `source_annotation` và báo riêng. Tránh dùng chính ID đầu vào để tuyên bố mô hình theo dõi đúng. |
| SSDLite320 + SORT | T4-01 dùng ảnh RGB, phép tiền xử lý đi kèm trọng số, chế độ suy luận CPU và lớp người trước. Chuyển `boxes`, `labels`, `scores` về từng lớp và gửi từng hàng `[x1, y1, x2, y2, score]` sang SORT. | Đo riêng lỗi phát hiện và lỗi ghép. Giữ điểm phát hiện bên ngoài vì cột cuối của kết quả SORT là ID. Kiểm xem track có quan sát thực hỗ trợ trước khi dùng. |

**Kiểm tra máy sơ bộ ngày 24/12/2026.** Trên [máy đang mở repo](#v05a), đã chạy một lượt CPU với PyTorch `2.14.1+cpu`, TorchVision `0.29.1+cpu`, hai luồng và tensor toàn số 0 kích thước `3 × 360 × 640`. Hàm `ssdlite320_mobilenet_v3_large(weights=None, weights_backbone=None)` ở chế độ `eval` trả ba khóa `boxes`, `scores`, `labels`. Phép thử xác nhận đường chạy của kiến trúc. Chưa nạp trọng số COCO, chưa ghép SORT và chưa đo trên video thật.

**Lần đo tiếp theo.** Dùng cùng chuỗi được phép đọc, cố định phiên bản, độ phân giải, số luồng, ngưỡng điểm và ngưỡng ghép. Ghi thời gian khởi động riêng, sau đó đo thời gian đọc, detection, tracking và RAM đỉnh. Báo FPS toàn luồng theo số khung xử lý chia thời gian thực. Chỉ đo mAP khi có nhãn hộp độc lập và giao thức đã chốt. FPS, mAP, RAM đỉnh và tài nguyên GPU nếu chuyển máy còn **[TBD – cần verify]**. Nếu chưa đủ tài nguyên hoặc chưa có trọng số, tiếp tục bằng nhãn được phép dùng hoặc phiếu quan sát tay.

### 3.7 Advantages & Limitations

| Tình huống | Lợi ích hoặc dấu hiệu lỗi | Cách khoanh vùng |
|---|---|---|
| Người nhỏ hoặc thiếu sáng | Đầu vào nhỏ thuận lợi cho lần chạy CPU ban đầu nhưng có thể mất chi tiết. | Xem hộp trước khi ghép. Nếu detector bỏ sót, ghi lỗi phát hiện và đối chiếu với nhãn hoặc ảnh gốc. |
| Hai người đi cắt nhau | Ghép theo IoU có thể đổi ID dù số người vẫn đúng. | Kiểm từng bên trước và sau giao cắt. Nếu hai cách nối tương đương, giữ `unknown` cho quan hệ cùng người. |
| Camera Ego di chuyển | Hộp dịch chuyển trên ảnh dù người đứng yên. | Dùng mép đường và vùng vạch làm mốc. Không đổi chuyển động pixel thành vận tốc thực nếu thiếu hiệu chuẩn. |
| Bỏ khung để giảm tải | Giãn thời gian giữa các ảnh làm thay đổi quãng đường giữa hai quan sát và có thể bỏ lọt bước chân. | So với chuỗi dày hơn trên cùng đoạn. Ghi nhịp thực, số khoảng trống và số lần mất dấu. |
| Nhãn nguồn khác miền áp dụng | Có thể thử phần sau pipeline nhanh nhưng lớp và nhịp nhãn thay đổi theo gói. | Lưu bảng ánh xạ lớp và thời gian. Không gộp kết quả nhãn sẵn với kết quả mô hình. |

<a id="track-apply" name="track-apply"></a>

### 3.8 Application

**Đầu ra CV05 cho [BG05–BG07](task.md#ngay-2).** T4-01 bàn giao bảng quan sát theo `(scene_id, sensor_id, frame_idx)`, ID tác nhân cục bộ, `timestamp_us`, `evidence_status` theo mệnh đề và lý do đứt chuỗi. T4-03 lưu khóa cùng `frame_id` gốc và mở lại khung đúng nguồn, đúng phiên bản. T4-04 rà CV05 độc lập và đối chiếu [từ điển nhãn dự kiến](#ch08). T4-02 chỉ dùng chuỗi có căn cứ cho điều kiện bắt buộc của truy vấn.

| Tình huống kiểm tra | Kết quả mong đợi khi chuyển sang Chương 4 |
|---|---|
| Cùng `scene_id` và `frame_idx` ở hai camera | Có hai khóa hợp lệ. Không nối ID chỉ vì chỉ số khung trùng. |
| Hai người trong cùng khung | Giữ hai `observation_id`. Kiểm vị trí, hành động và thời gian trên đúng tác nhân. |
| Mất dấu rồi thấy lại | Chuyển hai phần quan sát và khoảng chưa rõ. Không nối hành vi xuyên khoảng thiếu, kể cả khi ID sau đó trùng. |
| Hỏi “đứng suốt đoạn” nhưng đã thấy bước xuống | `contradicted` vì có phản chứng. Nếu chỉ mất dấu thì `unknown`. |
| Đủ bằng chứng người qua đường, thiếu tín hiệu Ego | Chỉ chuyển bằng chứng người đi bộ. Giữ hành vi Ego chưa rõ theo [P1-02](#p1). |

**Điểm dừng của Chương 3.** Track cho biết chuỗi nào có thể nối và khoảng nào không được suy diễn. [Chương 4](#ch04) đề xuất cách chuyển mốc rời rạc thành khoảng hành động, xử lý biên bất định và kiểm tra thứ tự. Các lựa chọn còn mở nằm ở [V09](#v09), [V10](#v10) và [V11](#v11).

<a id="track-cases" name="track-cases"></a>

### 3.9 Example

#### Ca 1 · Hai người đi cắt nhau

Ví dụ dựng tay trên một camera. P01 và P02 là người theo dõi được trước giao cắt. Câu hỏi là “Người ban đầu bên trái có bước lên vạch sau khi đi ngang người còn lại không?”.

| Mốc | Điều quan sát được | Kết luận được phép |
|---|---|---|
| t0 | P01 đi từ trái sang phải, P02 theo chiều ngược lại. Hai hộp tách nhau. | Giữ hai tracklet riêng. |
| t1 | Hai người chồng hình, vị trí chân khó phân biệt. Hai hộp dự báo trùng nhau. | Có thể còn hai detection, nhưng liên kết trước/sau chưa chắc chắn. |
| t2 | Một người vào vạch, người còn lại đứng trên lề. Chưa có dấu hiệu phân biệt ai là P01. | Có thể ghi vị trí từng người tại t2. Mệnh đề “P01 bước lên vạch” còn `unknown`. |

**Kiểm tra tính mơ hồ tại t1.** Giả sử cả hai dự báo đều là `[160,100,200,200]`. Hai hộp phát hiện lần lượt là `[156,100,196,200]` và `[164,100,204,200]`. Mỗi cặp có phần giao `36 × 100` và phần hợp `44 × 100`, nên cả bốn IoU đều bằng `36/44 ≈ 0,8182`. Hai phương án gán có cùng tổng điểm. Đổi thứ tự đầu vào không được làm thay đổi kết luận về P01. Khi chưa có dấu hiệu phân biệt độc lập, tách tracklet và chuyển phần không chắc chắn sang Chương 4.

**Lỗi ID switch khi bị che.** Giả sử một góc nhìn đối chứng cho thấy P02 mới là người bước lên vạch. Nếu tracker gắn ID P01 cho người này ở t2, câu “P01 bước lên vạch” sai dù cả hai hộp đều đúng. Với góc nhìn đối chứng đã xác nhận, ghi `contradicted` cho câu đó. Nếu chỉ có camera ban đầu, giữ `unknown` như trong bảng.

#### Ca 2 · Đối chiếu mẫu A, mẫu B và mẫu D

Dùng [phiếu ba giây](Ngay-01/Phieu-bai-toan.md#bang-chung) cho Q1 và Q4. Cột dưới đây ghi bằng chứng cho từng mệnh đề theo giả định của phiếu.

| Mẫu | Bằng chứng | Q1 · qua đường trên vạch | Q4 · đứng cạnh vạch suốt đoạn |
|---|---|---|---|
| Mẫu A | P01 ở mép đường, bước lên vạch lúc giây 1 rồi đi tiếp. | `supported` | `contradicted` |
| Mẫu B | P02 ở mép vỉa hè, thấy liên tục suốt đoạn. | `contradicted` | `supported` |
| Mẫu D | P03 còn thấy trước giây 1, sau đó bị xe che đến hết đoạn. | `unknown` | `unknown` |

Ở mẫu D, giữ mốc cuối nhìn rõ và lý do mất dấu. Không tạo khung P03 đứng yên trong phần bị che. Chuyển sang [demo bốn khung](#thoi-gian) phải dùng Q01–Q05 của chính phiên bản đó. Demo chỉ có mẫu A và mẫu B. Q04 hỏi “đang đứng chờ”, còn Q4 có điều kiện “suốt đoạn”.

### 3.10 References

- [R13](#r13) cho kiến trúc, trọng số và tiền xử lý SSDLite320. [R14](#r14) cho nguyên lý SORT. [R15](#r15) cho định dạng đầu vào, ghép theo IoU và xử lý khung không có detection.
- [R18](#r18) cho ReID, [R19](#r19) cho quan hệ phát hiện và theo dõi, [R20](#r20) cho ví dụ hộp 3D.
- [R6](#r6) và [R16](#r16) cho nhánh nhãn MOT của BDD100K. Với CoVLA [R7](#r7) và Waymo E2E [R8](#r8) [R17](#r17), T4-03 cần kiểm tra riêng quyền sử dụng và sự hiện diện của ID tác nhân trong gói nhận được trước khi dùng cùng quy trình. Xem [V03](#v03).
- Các ví dụ ở [3.9](#track-cases) kiểm tra quy tắc của nhóm. Chưa có số đo trên dữ liệu thật.

<a id="ch04" name="ch04"></a>

## Chương 4 – Temporal Modeling

**Ngày 3 · T4-01 và T4-02 · Đã soạn, chờ rà**

[Biên thời gian](#time-output) · [Trục thời gian](#time-flow) · [Quy tắc truy vấn](#time-rules) · [Ca đảo thứ tự](#time-cases)

**Câu hỏi trọng tâm.** Nếu f00 cho thấy người ở mép đường và f01 cho thấy người ở trên vạch, ta biết họ đã đổi vị trí. Ta có biết chính xác lúc họ bước xuống để so với lúc Ego bắt đầu giảm tốc không?

### 4.1 Definition

| Khái niệm | Câu hỏi và đầu ra |
|---|---|
| State · trạng thái | Ở mốc t, P01 đang ở đâu? Ví dụ, chân P01 nằm bên lề. Mỗi nhận xét có phạm vi hiệu lực. |
| Transition và Event | Transition là chuyển từ trạng thái này sang trạng thái khác, như từ lề vào vùng vạch. Event là một lần xảy ra có chủ thể và mốc hoặc khoảng, như một lần P01 qua đường. Một Event có thể gồm nhiều chuyển tiếp. |
| Action recognition | Đoạn đang xét có hành động gì? Đầu ra có thể là nhãn “qua đường” cho đoạn đã chọn. |
| Temporal action localization | Trong video chưa cắt theo sự kiện, hành động thuộc lớp nào, xảy ra bao nhiêu lần, bắt đầu và kết thúc ở đâu? Đầu ra là các khoảng có nhãn [R22](#r22). |
| Temporal grounding | Với câu “người bước xuống sau khi xe dừng”, khoảng nào trong video thỏa cả nội dung và thứ tự của câu? Câu hỏi bằng ngôn ngữ xác định điều cần tìm [R10](#r10). |

### 4.2 Purpose

Một truy vấn có thể yêu cầu **thứ tự** (“xe dừng rồi người đi”), **giao nhau** (“người đi khi xe còn dừng”), **thời lượng** (“dừng ít nhất một khoảng cho trước”) hoặc **độ phủ** (“đứng yên suốt đoạn”). Cùng hai nhãn xe dừng và người đi có thể thỏa một yêu cầu nhưng sai yêu cầu khác. Phải giữ thời gian của từng lần xảy ra trước khi gộp kết quả.

### 4.3 Input

- Nhận từ [3.4](#track-output) chuỗi quan sát có `tracklet_id`, khóa khung, `timestamp_us`, `evidence_status`, `provenance` và các khoảng mất dấu. Nối hành động trên đúng Agent. Với Interaction, lưu vai trò riêng cho các Agent tham gia.
- Mỗi camera và kênh Ego có đơn vị, gốc đồng hồ, nhịp lấy mẫu và mốc thiếu riêng. T4-03 lưu timestamp nguồn cùng cách chuyển sang µs tương đối đầu cảnh. Chỉ trừ một gốc chung sau khi đã căn chỉnh đồng hồ. Đặt khung đầu của mọi kênh về 0 độc lập có thể xóa độ lệch thực.
- Ghép bằng timestamp, không ghép theo số thứ tự mẫu. Với thời điểm ảnh `t_cam` và tín hiệu `t_ego`, lưu sai lệch tuyệt đối. Chỉ nhận cặp trong dung sai đã kiểm chứng cho nguồn đó. Nếu không xác định được độ lệch hoặc tín hiệu bị gián đoạn, đặt quan hệ liên kênh là `unknown`. Dung sai và nhịp lấy mẫu đủ cho từng tác vụ [TBD – cần verify] tại [V10](#v10) và [V11](#v11).

<a id="time-output" name="time-output"></a>

### 4.4 Output

**Đề xuất cho Chương 9.** Mỗi lần xảy ra có `event_id` trong cảnh, loại hành động, chủ thể, vai trò liên quan, danh sách tracklet và mốc bằng chứng. Giữ riêng ba loại thời gian.

| Thời gian | Biểu diễn và cách dùng |
|---|---|
| Khoảng đã xác định | Lưu `[start_us, end_us)` với `start_us < end_us`. Thời lượng là `end_us − start_us`. Hai khoảng chỉ chạm biên không có phần giao dương. |
| Biên chưa chắc chắn | Lưu cặp mốc chặn cho thời điểm bắt đầu hoặc kết thúc, cùng loại biên. Nếu chưa xác định được một thời điểm duy nhất, để giá trị chính xác là `null`. Theo [§9.2](#schema), lưu `tracklet_ids` cho chuỗi quan sát, `observed_intervals` cho phần có bằng chứng và `gap_intervals` cho khoảng trống kèm lý do. |
| Khoảng xem và ảnh đại diện | Cho phép mở sớm hoặc muộn hơn sự kiện để thấy bối cảnh. Dùng mốc khung để truy nguồn. Không dùng biên phát lại để chấm thứ tự hay độ dài hành động. |

**Event boundary uncertainty.** Áp dụng cách mô tả dữ liệu có thời điểm chỉ được biết một phần [R23](#r23) vào cửa sổ video. Nếu hành động đã diễn ra khi mở đoạn, đầu thật có thể nằm trước cửa sổ (*left-censored*). Nếu đoạn kết thúc khi hành động còn tiếp diễn, cuối thật nằm ngoài phần quan sát (*right-censored*). Nếu thấy trạng thái cũ tại `t0` và trạng thái mới tại `t1`, thời điểm chuyển tương ứng nằm trong `(t0, t1]` khi đã xác nhận cùng tác nhân và một lần chuyển. Đây là miền khả dĩ của **một mốc**, khác với khoảng hiệu lực của Event. Nếu có thể đã chuyển nhiều lần, lưu hai quan sát và giữ số lần chưa rõ.

<a id="time-flow" name="time-flow"></a>

### 4.5 Working Principle

**Minh họa đồng bộ giả lập.** Trục ngang tính bằng giây, camera lấy một khung mỗi giây và Ego lấy một mẫu mỗi nửa giây. Các nhịp này chỉ dùng để giải thích sơ đồ. Mẫu A và mẫu B Ngày 1 không có kênh Ego. Các nhãn trước, trong và sau mô tả trạng thái tại từng mốc.

```mermaid
gantt
    title Một đồng hồ chung cho camera và Ego
    dateFormat HH:mm:ss.SSS
    axisFormat %S.%L
    tickInterval 1second
    section Camera
    f00 trước   :milestone, f0, 00:00:00.000, 0s
    f01 trong   :milestone, f1, 00:00:01.000, 0s
    f02 trong   :milestone, f2, 00:00:02.000, 0s
    f03 sau     :milestone, f3, 00:00:03.000, 0s
    section Biên
    Bắt đầu chưa rõ :crit, s0, 00:00:00.000, 00:00:01.000
    Kết thúc chưa rõ :crit, s1, 00:00:02.000, 00:00:03.000
    section Ego
    e0 :milestone, e0, 00:00:00.000, 0s
    e1 :milestone, e1, 00:00:00.500, 0s
    e2 :milestone, e2, 00:00:01.000, 0s
    e3 :milestone, e3, 00:00:01.500, 0s
    e4 :milestone, e4, 00:00:02.000, 0s
    e5 :milestone, e5, 00:00:02.500, 0s
    e6 :milestone, e6, 00:00:03.000, 0s
```

f01 khớp e2 ở giây 1, không khớp e1. Nếu Ego bắt đầu giảm tốc ở e1, thời điểm đó nằm trong khoảng bất định `(0, 1]` của bước chân. Dù đồng hồ khớp hoàn toàn, vẫn chưa biết bên nào bắt đầu trước. Cần thêm khung quanh biên hoặc để thứ tự là `unknown`.

### 4.6 Methods/Models

| Hướng | Cách biểu diễn | Lợi ích và đánh đổi |
|---|---|---|
| Luật trên tracklet có timestamp | So trạng thái với mốc đường, phát hiện chuyển tiếp, kiểm độ phủ và tách lần xảy ra theo ID. | Dễ giải thích bằng khung cụ thể. Phụ thuộc độ ổn định ID, điều kiện quan sát và quy tắc biên. Đề xuất làm đối chứng đầu tiên. |
| Mean/max pooling | Lấy trung bình hoặc cực đại của điểm tương đồng từng khung với câu. | Rẻ để chọn đoạn có vẻ liên quan. Trung bình có thể làm mờ sự kiện ngắn, cực đại có thể ưu tiên một khung nhiễu. Cả hai bỏ thứ tự nếu chỉ giữ số gộp. |
| Biểu diễn chuỗi giữ thứ tự | Dùng đặc trưng gắn vị trí thời gian, temporal attention hoặc video-language để liên hệ nhiều mốc. TimeSformer minh họa attention không gian–thời gian [R21](#r21), ActionFormer minh họa định vị hành động [R22](#r22). | Có thể học quan hệ dài hơn. Vẫn cần kiểm tra cặp đảo và truy ngược mốc. Hai kiến trúc là đề xuất khảo sát, chưa đo trên máy nhóm. |

### 4.7 Advantages & Limitations

**Bỏ lọt giữa hai khung.** Giả sử chỉ xem ảnh ở giây 0 và 1. Một người bước một chân xuống đường trong `[350, 650)` mili giây rồi rút lên. Hai ảnh đều cho thấy chân trên lề. Lấy mẫu thưa làm hai diễn biến khác nhau có cùng quan sát (*temporal aliasing*). Nếu còn video gốc, lấy dày hơn quanh vùng nghi vấn và so với chuỗi trước khi giảm mẫu. Nếu dữ liệu gốc không ghi được hành động, không nội suy ra bằng chứng.

**Mất thứ tự khi gộp.** Với ba điểm minh họa `0,2 → 0,5 → 0,8` và chuỗi đảo, cả hai có trung bình `0,5` và cực đại `0,8`. Tương tự, biểu diễn bag-of-words của [P1-01](#p1) chỉ giữ tần suất từ. Lưu vector hoặc điểm gộp bên cạnh chuỗi có mốc để còn xét thứ tự sau bước tạo ứng viên.

<a id="time-rules" name="time-rules"></a>

### 4.8 Application

**Quy tắc chuyển cho [Chương 10](#ch10).** Trước hết xét cùng cảnh, đúng vai trò, cùng hệ thời gian và đủ bằng chứng cho từng Event. Gọi X và Y là hai lần xảy ra có biên xác định, W là khoảng truy vấn.

| Cụm trong câu | Phép kiểm bắt buộc | Trường hợp dễ chấm sai |
|---|---|---|
| X trước Y, Y sau X | `end_X ≤ start_Y`. Đảo vai cho X sau Y. Với “rồi”, kiểm thêm quan hệ tác nhân và lần chuyển tương ứng. | X bắt đầu sớm hơn nhưng còn kéo dài sau khi Y bắt đầu. |
| X và Y đồng thời | `max(start_X, start_Y) < min(end_X, end_Y)`. | Hai khoảng kề nhau chỉ chạm một đầu mút. |
| X bắt đầu khi Y đang diễn ra | `start_Y ≤ start_X < end_Y`. | Chỉ có phần cuối X giao Y. Nếu câu yêu cầu hai mốc bắt đầu gần nhau, phải kiểm sai lệch theo dung sai riêng. |
| X diễn ra suốt W | Hợp các khoảng được xác nhận cho đúng chủ thể phải phủ W theo quy tắc lấy mẫu đã duyệt. Kiểm `tracklet_ids` và hợp `observed_intervals`. Với REG-01 và E11, nếu `gap_intervals` giao dương với W thì phép kiểm độ phủ là `unknown`, kể cả khi nối lại được ID. | Hai đầu mút đều đúng nhưng ở giữa mất dấu. Thiếu độ phủ cho `unknown`, phản chứng rõ cho `contradicted`. |

**Khi biên chưa chắc chắn**, chỉ ghi `supported` nếu mọi cách đặt biên phù hợp bằng chứng đều thỏa. Ví dụ, nếu thời điểm kết thúc muộn nhất của X vẫn không sau thời điểm bắt đầu sớm nhất của Y, thứ tự đã đủ căn cứ. Nếu mọi cách đều sai, ghi `contradicted`. Nếu có cả hai khả năng, giữ `unknown`. Quy tắc này áp dụng cho từng cặp đã xác định. Khi có nhiều lần xảy ra, tìm cặp phù hợp thay vì ghép nhãn tùy ý.

<a id="time-cases" name="time-cases"></a>

### 4.9 Example

**Cặp đảo thứ tự P1-01.** Dựng hai đoạn đối chứng có cùng tác nhân P01 và cùng hai hành động. Các số sau là giây giả lập, biên được cho trước. Cả hai cách diễn đạt chứa cùng tập từ.

| Đoạn | Trình tự quan sát | “Đứng bên vạch rồi đi qua” | “Đi qua rồi đứng bên vạch” |
|---|---|---|---|
| Chuỗi 1 | Đứng bên vạch `[0, 2)`, đi qua `[2, 5)`. | `supported` vì 2 ≤ 2 | `contradicted` |
| Chuỗi 2 | Đi qua `[0, 3)`, đứng bên vạch phía đối diện `[3, 5)`. | `contradicted` | `supported` vì 3 ≤ 3 |

Đảo câu hỏi phải đảo đoạn được giữ ngay cả khi hai điểm tìm kiếm bằng nhau. Cách dựng cặp đối chứng thời gian tham khảo [R11](#r11). T4-02 dùng cặp này để thử luồng [6.8](#search-apply). T4-04 chấm từ timeline, không chấm dựa vào điểm TF-IDF.

**Ca che khuất.** Giả sử P01 còn trên lề tại giây 1, bị xe che ở giây 2, rồi hiện trên vạch tại giây 3. Nếu một góc đối chứng cho phép xác nhận cùng người và một lần chuyển, mốc bắt đầu nằm trong `(1, 3]`. Chưa đủ cơ sở khẳng định “bước xuống trước giây 2”. Nếu chưa nối được ID thì cả phép suy luận đó phải dừng. Riêng mẫu D trong phiếu Ngày 1 không có mốc tái xuất, nên cũng không có cận trên kiểu giây 3 cho hành động chưa thấy.

### 4.10 References

- [R10](#r10) cho grounding theo câu và [R11](#r11) cho kiểm tra đối chứng thời gian.
- [R21](#r21) cho attention trên chuỗi ảnh, [R22](#r22) cho temporal action localization, [R23](#r23) cho cách hiểu biên bị cắt và quan sát theo khoảng. Các luật ba trạng thái ở 4.8 là đề xuất của Team 4.

<a id="ch05" name="ch05"></a>

## Chương 5 – VLM, VLA & Image/Video Captioning

**Ngày 4 · T4-01 chủ trì · Đã soạn, chờ rà**

[Bốn lớp đầu ra](#caption-output) · [Kiểm chứng mô tả](#caption-flow) · [Ca đối chứng Ego](#caption-cases)

**Câu hỏi trọng tâm.** Một caption ghi “Ego giảm tốc để nhường đường” chứa ba nhận xét khác nhau. Người có đang qua đường không? Xe có thực sự giảm tốc không? Có bằng chứng về lý do giảm tốc không? Mỗi câu cần nguồn kiểm tra riêng.

### 5.1 Definition

| Khái niệm | Đầu vào → đầu ra | Vai trò trong Team 4 |
|---|---|---|
| VLM · Vision-Language Model | Trong luồng sinh văn bản, ảnh hoặc video cùng yêu cầu ngôn ngữ → câu trả lời hoặc mô tả. LLaVA minh họa cách nối bộ mã hóa thị giác với mô hình ngôn ngữ [R24](#r24). | Sinh nhận xét để kiểm tra. Các VLM dạng encoder dùng để so khớp sẽ được xét riêng ở [Chương 6](#ch06). |
| Video-LLM | Mô hình ngôn ngữ lớn tiếp nhận biểu diễn của chuỗi hình, có thể mô tả hoặc trả lời câu hỏi về video [R25](#r25). | Cần thử xem đầu ra có đổi đúng khi đảo thứ tự khung. |
| Image captioning và video captioning | Hai nhiệm vụ sinh văn bản. Mô tả ảnh tập trung vào nội dung tại một mốc. Mô tả video cần liên kết tác nhân, diễn biến và thứ tự giữa các mốc. | Cùng một video có thể được mô tả bằng mô hình sinh hoặc quy tắc ghép câu từ sự kiện. |
| VLA · Vision-Language-Action | Quan sát thị giác và chỉ dẫn ngôn ngữ → hành động hoặc chuỗi hành động theo policy. OpenVLA chỉ được dùng ở đây làm ví dụ về điều khiển robot [R26](#r26). | Chỉ khảo sát khái niệm. PoC Team 4 xuất mô tả và khuyến nghị bằng lời cho người duyệt. Không xuất lệnh phanh, lái hay điều khiển xe. |

### 5.2 Purpose

Người đọc cần một mô tả ngắn để chọn đoạn xem lại. Người kiểm tra cần đối chiếu từng chi tiết với nguồn. Vì vậy, tách câu tự nhiên thành các nhận xét đơn trước khi đưa vào chỉ mục. Nếu có thể chứng minh người qua vạch nhưng chưa biết xe làm gì, vẫn giữ được phần quan sát có ích.

### 5.3 Input

| Nguồn | Đưa vào bước nào | Kiểm tra trước khi dùng |
|---|---|---|
| Ảnh hoặc chuỗi khung | Bộ mã hóa thị giác nhận các khung theo thứ tự, kèm mã camera và bảng ánh xạ mốc. | Giữ khung trước, trong, sau nếu có. Ghi lại khung thực sự được lấy mẫu sau tiền xử lý. |
| Tracklet, Event và Interaction | Cung cấp mốc tham chiếu hoặc làm căn cứ đối chiếu nhận xét máy sinh. | Đúng ID, đúng vai trò, không nối qua khoảng mất dấu theo [3.4](#track-output). |
| Tín hiệu Ego tùy nguồn | Kiểm chứng bằng kênh riêng. Chỉ đưa giá trị đã chuẩn hóa vào prompt dạng văn bản nếu phương án thử yêu cầu. | Đúng xe, đơn vị, gốc đồng hồ và dung sai theo [4.4–4.5](#time-output). Không mặc định một VLM đọc trực tiếp được tín hiệu xe. |
| Prompt và quy tắc xuất | Chỉ định trường quan sát, bằng chứng, chi tiết chưa rõ và đề xuất. | Loại đáp án, thứ hạng, tên ca kiểm thử và câu truy vấn đích để tránh tạo sẵn kết quả. |

**Prompt thử nghiệm.** “Mô tả từng thay đổi quan sát được theo thứ tự. Với mỗi thay đổi, ghi tác nhân và mã khung hỗ trợ. Ghi rõ phần bị che. Nếu thiếu tín hiệu Ego, để hành vi xe chưa rõ. Tách mọi khuyến nghị có điều kiện ra khỏi văn bản quan sát.”

<a id="caption-output" name="caption-output"></a>

### 5.4 Output

**CoVLA-style** là cách Team 4 tổ chức mô tả dựa trên liên hệ giữa ngôn ngữ, hình ảnh và trạng thái xe trong CoVLA [R7](#r7). Bốn lớp dưới đây là đề xuất nội bộ cho [Chương 9](#ch09).

| Lớp | Nội dung và phép kiểm | Có dùng để tìm sự kiện đã xảy ra? |
|---|---|---|
| 1 · Văn bản quan sát | `observation_text` chỉ giữ nhận xét có căn cứ về đối tượng xung quanh, điều kiện, tín hiệu giao thông và diễn biến. | Có, dùng cho tìm từ khóa và embedding văn bản sau khi đã duyệt. |
| 2 · Cấu trúc sự kiện và tương tác | `objects`, `traffic_conditions`, `traffic_control`, `event_intervals`, `agent_interaction` nối Agent, State, Event, vai trò và mốc. | Có, để lọc thuộc tính và xét thứ tự trên đúng tác nhân. |
| 3 · Bằng chứng và hành vi Ego | Mỗi nhận xét có `evidence_status`, `provenance` và khóa truy nguồn. Nếu thiếu chuyển động Ego thì `ego_motion_available = false`, `ego_behavior = null`, mệnh đề giảm tốc là `unknown`. | Dùng để kiểm điều kiện. Chỉ cho phép hành vi đã được xác nhận tham gia tìm kiếm quan sát. |
| 4 · Khuyến nghị | `recommended_ego_action` có điều kiện áp dụng, lý do và trạng thái duyệt riêng. Có thể để `null` khi chưa đủ ngữ cảnh. | **Không.** Loại khỏi văn bản, vector, bộ lọc và lý do khẳng định hành vi đã xảy ra. |

<a id="caption-flow" name="caption-flow"></a>

### 5.5 Working Principle

```mermaid
flowchart TD
    F["Ảnh hoặc chuỗi có thứ tự"] --> V["Vision encoder và tổng hợp theo thời gian"]
    V --> L["LLM với prompt có cấu trúc"]
    L --> C["Tách và truy nguyên từng nhận xét"]
    T["Tracklet, mốc và tín hiệu Ego nếu có"] --> C
    C --> Q{"Có đủ bằng chứng?"}
    Q -->|Có| O["Giữ quan sát và khóa nguồn"]
    Q -->|Thiếu hoặc mâu thuẫn| U["Bỏ chi tiết sai, hạ mức khẳng định"]
    O --> R["Tách bản quan sát và đề xuất cần duyệt"]
    U --> R
```

Bộ mã hóa biến ảnh thành đặc trưng. Khi có nhiều khung, bước tổng hợp có thể giữ chuỗi hoặc gộp một số đặc trưng theo thời gian (*temporal pooling*). Nếu đã nén mất thứ tự, prompt không thể khôi phục mốc chính xác. T4-01 giữ ánh xạ tới khung gốc để kiểm lại câu sinh. Nhánh dựng câu theo mẫu có thể đi thẳng từ Event đã kiểm chứng sang văn bản và dùng cùng bước rà soát.

### 5.6 Methods/Models

OpenVLA chỉ dùng để tham khảo, chưa chạy trên máy nhóm. Phân biệt kết quả thử hẹp ở [§11.5](#ablation) với việc đối chiếu đủ bốn hướng trên video thật, hiện còn mở. Cố định đoạn nguồn và yêu cầu đầu ra để phân biệt ảnh hưởng của cách lấy mẫu với ảnh hưởng của mô hình.

| Hướng | Cách làm | Điểm cần thử |
|---|---|---|
| Image captioning từng ảnh | Mô tả riêng từng mốc rồi đối chiếu cùng tracklet. LLaVA là ứng viên tham khảo [R24](#r24). | Có thể xem lại ảnh gây lỗi. Dễ thay đổi tên tác nhân hoặc suy hành động từ ảnh đơn. |
| Multi-frame VLM | Đưa các khung theo thứ tự cùng mốc. Đối chiếu Qwen4 với model card `Qwen/Qwen4-35B-A3B` [R5](#r5). | Ghi phiên bản API, khung thực nhận, hạn mức và thời gian chờ ở [V05](#v05). Thử lại với khung đảo thứ tự theo cách đối chứng ở [R11](#r11). |
| Video-LLM chuyên xử lý video | Đề xuất khảo sát Video-LLaVA [R25](#r25) trên cùng đoạn, lưu lại các mốc mà bộ xử lý thực sự lấy. | Có thể khai thác chuỗi dài hơn một ảnh. Kiểm khả năng phân biệt thứ tự và bỏ sót hành động ngắn. |
| Mẫu câu có kiểm soát | Điền tác nhân, hành động, quan hệ, khoảng và nguồn từ nhãn hoặc tracklet đã duyệt. | Dễ truy nguyên, dùng làm đối chứng khi chưa chạy được mô hình. Chỉ diễn đạt được nội dung quy tắc đã bao phủ. |

### 5.7 Advantages & Limitations

| Lỗi trong cảnh giao thông | Cách phát hiện | Cách xử lý |
|---|---|---|
| Hallucination về tác nhân | Câu nói có xe máy nhưng không tìm được mốc hỗ trợ. Việc detector bỏ sót cũng có thể xảy ra. | Xem ảnh gốc. Chưa rõ thì giữ nghi vấn ở phiếu rà và loại khẳng định khỏi chỉ mục. |
| Gán nhầm đèn đỏ của nhánh ngang | So hướng xe, làn, đèn áp dụng và trạng thái tại cùng mốc. | Nếu chỉ biết có đèn đỏ, hạ mức mô tả về điều thấy được. Không gán đèn đó cho Ego. |
| Suy diễn Ego giảm tốc từ người qua đường | Tìm bằng chứng tốc độ hoặc chuyển động đã kiểm chứng. Thử lại sau khi ẩn kênh Ego. | Áp dụng [P1-02](#p1). Thiếu tín hiệu thì đưa hành vi về `null`. Câu khuyến nghị không bù cho tín hiệu thiếu. |
| Bỏ sót sự kiện ngắn | So danh sách mốc mô hình nhận với khoảng có sự kiện theo người duyệt. | Nếu không có khung trúng sự kiện, ghi lỗi lấy mẫu. Nếu có khung phù hợp mà mô tả bỏ qua, rà khâu hiểu và sinh. |

### 5.8 Application

1. T4-01 lưu kết quả thô cùng phiên bản mô hình hoặc mẫu câu, prompt, khóa nguồn và danh sách khung. Giữ nguyên bản thô để truy lỗi.
2. T4-04 đối chiếu từng nhận xét trên nguồn riêng, chấm hành động đề xuất tách khỏi quan sát. Ghi phần bị loại cùng lý do. Chỉ tạo bản dùng tìm kiếm từ các trường được phép ở [5.4](#caption-output).
3. T4-03 chuyển bản quan sát đã kiểm tra cho T4-02. Thử thay riêng `recommended_ego_action`, giữ nguyên nguồn và cấu hình. Văn bản lập chỉ mục, metadata tìm hành vi và kết quả truy vấn quan sát phải giữ nguyên. Nếu thay đổi, kiểm tra bước ghép trường trước khi đổi mô hình.

<a id="caption-cases" name="caption-cases"></a>

### 5.9 Example

**Câu thử cho cả hai ca** · “Tìm đoạn Ego giảm tốc khi có người bước lên vạch.” Ca có tín hiệu là tình huống giả định để thử quy tắc. Tên `frame_id`, `vEgo` và `brakePressed` tham khảo [R7](#r7). Không có số đo hay bản ghi CoVLA thật trong ví dụ.

| Lớp | Ca minh họa có tín hiệu Ego | Mẫu A · `t4_sim_001` |
|---|---|---|
| 1 · Quan sát | “Người đi bộ vào vạch. Trong cùng khoảng, tốc độ Ego giảm.” | “Từ f01 đến f03, người đi bộ tiến về phía đối diện trong vùng vạch.” |
| 2 · Diễn biến | Hai Event có phần giao đã xác nhận. Chưa xác nhận nguyên nhân xe giảm tốc. | Giữ mốc người vào vạch. Chưa có bằng chứng về phản ứng của xe. |
| 3 · Bằng chứng | Giả định chuỗi `vEgo` đã đồng bộ và giảm theo quy tắc được duyệt. `ego_motion_available = true`, `ego_behavior = decelerating`, nhận xét giảm tốc là `supported`. Cần chứng cứ riêng cho việc đạp phanh. | `provenance` trỏ về `SIM_FIXED` và f00–f03. `ego_motion_available = false`, `ego_behavior = null`, giảm tốc là `unknown`. |
| 4 · Khuyến nghị | “Nếu quỹ đạo giao với vùng người đi bộ, xem xét nhường đường.” Chờ duyệt riêng. | Có thể giữ cùng câu điều kiện để thử tách trường theo [2.6](#ego). Đây là văn bản minh họa. |
| Kết quả kỳ vọng | Có thể giữ nếu “khi” được hiểu là có giao thời gian. Câu hỏi về thời điểm bắt đầu cần phép kiểm chặt hơn ở [4.8](#time-rules). | Loại khỏi kết quả đòi Ego giảm tốc. Nếu chỉ có mẫu này, trả `[]` và `insufficient_evidence`. |

**Phạm vi của ví dụ.** Bảng trên dùng nghĩa rộng của “khi”, tức hai khoảng có giao dương. Riêng D09/D10 ở [§10.2–10.3](#gate) bắt buộc kiểm mốc bắt đầu theo `start_Y ≤ start_X < end_Y`, với X là bước lên vạch và Y là giảm tốc. Nếu X là `[2, 4)` và Y là `[3, 4)` giây thì hai khoảng có giao nhưng D09/D10 loại ca này.

### 5.10 References

- [R24](#r24) và [R25](#r25) cho ví dụ mô hình ngôn ngữ nhận ảnh hoặc video. [R26](#r26) cho VLA trong robot. [R5](#r5) xác nhận tên ứng viên Qwen4 đang đối chiếu.
- [R7](#r7) cho các trường nguồn của CoVLA. [R11](#r11) cho cách thử hiểu diễn biến bằng cặp video đối chứng.

<a id="ch06" name="ch06"></a>

## Chương 6 – Multimodal Embeddings & Vector Database

**Ngày 5 · T4-02 và T4-03 · Đã soạn, chờ rà**

[Khóa truy ngược](#search-output) · [Luồng tìm kiếm](#search-flow) · [Hybrid search](#search-apply) · [Ba ca kiểm tra](#search-cases)

**Câu hỏi trọng tâm.** Làm sao tìm được “người băng qua đường” khi mô tả chỉ viết “người đi sang phía đối diện”, đồng thời loại một đoạn có đúng các từ ấy nhưng sai thứ tự hoặc thiếu bằng chứng Ego?

### 6.1 Definition

| Khái niệm | Ý nghĩa trong PoC |
|---|---|
| Lexical retrieval | Xếp hạng dựa trên từ hoặc cụm từ. TF-IDF cân trọng số theo tần suất trong tài liệu và độ phổ biến trong tập [R27](#r27). Demo Ngày 1 chỉ so văn bản viết tay. |
| Embedding và dense retrieval | Encoder chuyển câu hoặc ảnh thành vector đặc trưng. Tìm kiếm dense so các vector trong một *embedding space* đã được học để biểu diễn nội dung liên quan. Hai vector cùng chiều vẫn có thể thuộc hai không gian khác nhau. |
| Bi-encoder | Mã hóa truy vấn và ứng viên riêng để có thể tính trước vector của kho. Hai nhánh có thể dùng chung encoder văn bản [R28](#r28) hoặc dùng encoder ảnh và chữ được huấn luyện tương thích [R29](#r29). |
| Contrastive learning | Học để cặp phù hợp có điểm cao hơn cặp không phù hợp. CLIP dùng các cặp ảnh–văn bản [R29](#r29). SigLIP dùng hàm mất mát sigmoid trên từng cặp [R30](#r30). Điểm của hai mô hình không tự có cùng thang đo. |
| Vector index | Cấu trúc phục vụ tìm vector lân cận, chính xác hoặc xấp xỉ. FAISS cung cấp thư viện chỉ mục [R33](#r33). Ứng dụng vẫn cần quản lý ánh xạ ID về cảnh. |
| Vector database | Hệ quản lý vector cùng ID và metadata, có thể hỗ trợ truy vấn theo điều kiện. Qdrant minh họa cách lọc trên payload [R34](#r34). |
| Metadata filtering và hybrid search | Lọc theo trường cấu trúc như nguồn, loại đối tượng hoặc hướng áp dụng của đèn. Hybrid search trong PoC kết hợp ứng viên từ khóa và ngữ nghĩa, sau đó xét ràng buộc bằng dữ liệu có thể truy nguyên. |

### 6.2 Purpose

Dùng lexical retrieval để tìm từ khóa đặc trưng và kiểm tra nguyên nhân khớp. Dùng dense retrieval để thử các cách diễn đạt khác nhau hoặc nối câu với ảnh. Dùng thuộc tính cấu trúc và [quy tắc thời gian](#time-rules) để quyết định đoạn có đáp ứng yêu cầu bắt buộc không. Đo riêng việc **tìm thấy ứng viên** và **giữ đúng sự kiện sau kiểm chứng** để biết nên sửa encoder hay sửa dữ liệu.

### 6.3 Input

- **Kho quan sát.** Từ [5.4](#caption-output), chỉ lấy văn bản đã kiểm tra, ảnh hoặc đoạn được phép dùng và metadata quan sát. Loại khuyến nghị, đáp án, mã truy vấn đích, điểm chấm và trạng thái khớp theo từng câu.
- **Biểu diễn.** Với mỗi vector, ghi encoder, revision, tiền xử lý, chiều, cách chuẩn hóa, loại đầu vào và mốc đã dùng. Tách chỉ mục khi đổi không gian embedding. Nếu đổi caption hoặc encoder, xác định lại các vector bị ảnh hưởng.
- **Truy vấn.** Giữ nguyên câu gốc, ngôn ngữ, K, điều kiện bắt buộc, vai trò tác nhân và toán tử thời gian. Chỉ đưa nội dung câu vào encoder. Với tập nhỏ, có thể ghi thủ công điều kiện cần kiểm tra, tách chúng khỏi đáp án đúng/sai của từng cảnh.

<a id="search-output" name="search-output"></a>

### 6.4 Output

| Đầu ra | Khóa và nội dung |
|---|---|
| Bảng ánh xạ chỉ mục | `vector_id` → phiên bản chỉ mục, `dataset_id`, `dataset_version`, `scene_id`, `event_id` và các khóa khung. Mỗi khóa khung chứa `(scene_id, sensor_id, frame_idx)` cùng liên kết tới `frame_id` gốc. |
| Bản ghi sự kiện | Tác nhân, loại hành động, camera, khoảng `[start_us, end_us)` khi biết, biên chưa rõ, nguồn và `evidence_status` theo mệnh đề. Gắn từng vector khung với mốc của nó. |
| Kết quả tìm | Hạng, điểm hoặc hạng theo nhánh, sự kiện đã khớp, ảnh đại diện, khoảng phát lại, camera, lý do và mốc hỗ trợ. Với chuỗi, trả các `event_id` đúng thứ tự. |
| Kết quả rỗng | `[]` kèm lý do. Phân biệt thiếu chứng cứ, không có ứng viên qua kiểm tra và yêu cầu cần làm rõ. Tìm kiếm xấp xỉ có thể bỏ sót nên kết quả rỗng chưa chứng minh toàn kho không có cảnh đó. |

<a id="search-flow" name="search-flow"></a>

### 6.5 Working Principle

```mermaid
flowchart TD
    Q["Query · câu gốc"] --> P["Tách điều kiện bắt buộc và nội dung ngữ nghĩa"]
    P --> L["Lexical · TF-IDF"]
    P --> D["Dense · vector câu hoặc ảnh"]
    L --> U["Hợp ứng viên và lọc metadata"]
    D --> U
    U --> T["P1-01 · đúng tác nhân và thứ tự"]
    T --> G{"P1-02 · evidence gate<br/>Đủ chứng cứ bắt buộc?"}
    G -->|Có| M["Gộp trùng theo sự kiện"]
    M --> R["Xếp hạng và trả tối đa K sự kiện"]
    G -->|Không còn ứng viên hợp lệ| Z["Trả [] kèm lý do"]
```

**Cosine similarity.** Với hai vector khác 0, `cos(q, v) = (q · v) / (‖q‖₂ × ‖v‖₂)`. Khi cả hai đã chuẩn hóa L2, chỉ cần tích vô hướng. Nếu câu không có từ nào trong từ điển TF-IDF và tạo vector 0, bỏ đóng góp của nhánh đó. Không dùng một điểm hòa để chọn đại kết quả. Tính gần nhau về nội dung không chứng minh đúng hành động, đúng tác nhân hay đúng thời điểm.

<a id="search-models" name="search-models"></a>

### 6.6 Methods/Models

Tách lựa chọn **cách mã hóa** khỏi lựa chọn **cách lưu và tìm vector**. Ngoài baseline Ngày 1, các phương án dưới đây đều là **đề xuất khảo sát, chưa đo trên máy nhóm**.

| Cách mã hóa | Dùng trong trường hợp nào | Điều phải kiểm tra |
|---|---|---|
| TF-IDF [R27](#r27) | Đối chứng đã chạy trên [hai caption và năm câu](T4-02/Day01/research_notes.md). | Nhạy với cách tách từ và từ trùng như “qua”. Giữ cùng tập tài liệu và cấu hình khi so sánh. |
| Text embedding trên caption | Bi-encoder kiểu Sentence-BERT [R28](#r28) so câu với phần quan sát, có thể tìm được từ đồng nghĩa. | Caption thiếu hành động thì encoder văn bản cũng thiếu căn cứ. Checkpoint Anh/Việt [TBD – cần verify]. |
| CLIP [R3](#r3) [R29](#r29) | So trực tiếp câu với khung ảnh qua hai encoder tương thích. Giữ lại các khung có điểm cao để xem. | Ảnh chứa người và vạch có thể giống nhau giữa hai hành động. Kiểm riêng tiếng Việt và khả năng giữ sự kiện ngắn. |
| SigLIP2 [R4](#r4) [R31](#r31) | Bản tham chiếu là `google/siglip2-base-patch16-224`, cấu hình xử lý ảnh 224 × 224 [R32](#r32). | Khi thu nhỏ cả khung, đèn hoặc người ở xa có thể chỉ còn rất ít pixel. Chương 7 nên đối chiếu biến thể độ phân giải cao hơn trên cùng cảnh, đo chi phí và tỷ lệ bỏ sót vật nhỏ. Chưa chọn biến thể thay thế. |

| Cách tìm vector | Đề xuất cho tập PoC | Chi phí cần đối chiếu |
|---|---|---|
| Brute-force cosine bằng NumPy | Quét toàn bộ ma trận vector chuẩn hóa, lọc metadata bằng bảng khóa. Dùng làm đối chứng chính xác cho cùng bộ vector. | Bộ nhớ và số phép tính tăng theo số vector và chiều. |
| FAISS [R33](#r33) | Thử chỉ mục cục bộ khi phép quét đã thành nút thắt. So kết quả với quét chính xác. | Tách thời gian dựng chỉ mục, truy vấn và tra metadata. Với tìm xấp xỉ, đo ứng viên bị bỏ sót. |
| Vector DB gọn nhẹ, ví dụ Qdrant [R34](#r34) | Cân nhắc khi cần giữ vector cùng metadata và truy vấn kết hợp thường xuyên. | Kiểm độ phức tạp khi cập nhật, lọc và truy ngược. Phiên bản, cách chạy cục bộ và tính năng lọc cụ thể [TBD – cần verify]. |

### 6.7 Advantages & Limitations

| Rủi ro | Cách ước lượng hoặc kiểm tra |
|---|---|
| Bộ nhớ | Với N vector, mỗi vector d chiều, mỗi phần tử b byte, phần giá trị chiếm `N × d × b` byte. Float32 dùng 4 byte mỗi phần tử. Cộng riêng metadata, chỉ mục, bộ nhớ khi truy vấn và bản sao. N tăng nếu lưu mọi khung, nhiều camera hoặc nhiều encoder. |
| Anh và Việt | Tạo cặp diễn đạt cùng ý ở hai ngôn ngữ. Giữ cùng cảnh, cùng tiêu chí khớp, báo riêng từng ngôn ngữ. Nhãn “multilingual” không xác nhận chất lượng trên thuật ngữ giao thông tiếng Việt. |
| Frame pooling loss | Đảo thứ tự khung vẫn cho cùng vector trung bình nếu tập đặc trưng khung giữ nguyên. Giữ chuỗi gốc cho phép kiểm [4.8](#time-rules). |
| Trùng top K | Nhiều khung của một lần bước xuống có thể đẩy sự kiện khác khỏi danh sách. Lấy thêm ứng viên trước khi gộp. Không gộp hai lần đi qua chỉ vì cùng người hay cùng cảnh. |
| Lọc quá sớm hoặc quá muộn | Nếu metadata thiếu, bộ lọc cứng có thể loại cảnh trước khi xem chứng cứ. Nếu lọc sau một danh sách quá ngắn, có thể hết ứng viên. Ghi số lượng qua từng bước và thử lại bằng quét toàn tập nhỏ. |

<a id="search-apply" name="search-apply"></a>

### 6.8 Application

**Phương án thử cho T4-02 và T4-03.** Dùng cùng tập cảnh và câu hỏi cho từng nhánh, giữ đối chứng TF-IDF và quét cosine. T4-01 cung cấp mốc hỗ trợ. T4-04 giữ đáp án riêng để kiểm tra.

1. Tách yêu cầu về người, hành động, vị trí, thời gian và tín hiệu. Gắn điều kiện với đúng Agent. Nếu người dùng không đòi một thuộc tính, không biến thuộc tính thiếu thành lý do loại cảnh.
2. Hợp danh sách ứng viên lexical và dense. Dùng metadata để loại các mâu thuẫn rõ. Với trường còn thiếu, thử tra bằng chứng được phép dùng qua khóa nguồn. Nếu chưa đủ, giữ `unknown` và lý do.
3. Xét từng cặp hoặc chuỗi Event theo [4.8](#time-rules). Chỉ giữ ứng viên mà mọi điều kiện bắt buộc đều `supported`. Điểm vector cao không được ghi đè một mệnh đề `unknown` hoặc `contradicted`.
4. Gộp theo `(dataset_id, dataset_version, scene_id, event_id)` nếu ID sự kiện dùng chung trong cảnh. Nếu ID chỉ cục bộ theo camera, thêm `sensor_id` cho đến khi có bằng chứng nối góc nhìn. Với truy vấn chuỗi, dùng bộ ID có thứ tự. Giữ các camera và mốc làm bằng chứng.
5. Lấy hạng tốt nhất của mỗi sự kiện trong từng nhánh rồi đánh lại hạng liên tục. Đề xuất cộng `1 / hạng` của các nhánh có sự kiện, nhánh vắng đóng góp 0. Cách này tránh cộng trực tiếp hai loại điểm khác thang. Nếu hòa, dùng khóa sự kiện cố định để tái hiện. So với từng nhánh riêng trước khi chọn cách gộp. [Ch 10](#gate) và [Ch 11](#metrics) đối chiếu `1/hạng` với RRF có hằng số làm mịn [R35](#r35). Nếu chỉ lọc metadata, không chạy nhánh từ khóa hay dense, sắp xếp xác định theo khóa và thời gian, bỏ qua bước tính điểm gộp.
6. Trả tối đa K sự kiện. Nếu thiếu K, có thể mở rộng tập ứng viên trong ngân sách đã chốt. Không hạ điều kiện để lấp chỗ trống. Nếu không còn ứng viên, ghi nguyên nhân và phạm vi đã xét.

<a id="search-cases" name="search-cases"></a>

### 6.9 Example

| Ca thử | Ứng viên và phép kiểm | Kết quả kỳ vọng |
|---|---|---|
| 1 · Đồng nghĩa | Câu “người băng qua đường theo lối kẻ sọc” và mô tả của mẫu A “người đi từ mép vào vạch rồi tiến về phía đối diện”. So nhánh từ khóa và dense. Kiểm cùng người ở các mốc và vị trí trên vạch. | Giữ mẫu A nếu tìm thấy và xác nhận đủ mốc. Mẫu B chỉ đứng cạnh vạch tại các ảnh quan sát. Đây là kỳ vọng ngữ nghĩa, chưa có điểm dense. |
| 2 · Đảo thứ tự P1-01 | “Đi qua rồi đứng bên vạch” trên [hai chuỗi của 4.9](#time-cases). Cả hai có cùng nhãn và từ. | Giữ chuỗi 2 vì lần đi qua kết thúc trước hoặc đúng lúc bắt đầu đứng. Đảo câu phải chuyển sang chuỗi 1. |
| 3 · Thiếu bằng chứng P1-02 | “Tìm đoạn Ego giảm tốc khi có người bước lên vạch.” Mẫu A có bằng chứng người đi nhưng thiếu tín hiệu xe. Mẫu B cũng thiếu tín hiệu xe. Thêm câu “đề xuất giảm tốc” vào trường khuyến nghị rồi thử lại. | Trên tập chỉ có mẫu A và mẫu B, cả hai lượt trả `[]` với lý do `insufficient_evidence` cho Ego. Khi chỉ hỏi về người qua vạch, không yêu cầu tín hiệu Ego. |

### 6.10 References

- [R27](#r27) cho TF-IDF, [R28](#r28) cho embedding câu, [R3](#r3) và [R29](#r29) cho CLIP.
- [R30](#r30) cho sigmoid loss, [R31](#r31) cho họ SigLIP2, [R4](#r4) và [R32](#r32) cho đúng biến thể 224 × 224.
- [R33](#r33) cho thư viện chỉ mục FAISS, [R34](#r34) cho lọc metadata trong Qdrant. Thứ tự kiểm chứng và công thức gộp hạng ở 6.8 là đề xuất thử của Team 4.

<a id="ch07" name="ch07"></a>

## Chương 7 – Model Comparison & Dataset Analysis

### 7.1 Ma trận lựa chọn mô hình

**Điểm xuất phát.** T4-02 và T4-03 cần tìm được một đoạn có thể mở lại và giải thích vì sao một đoạn gần giống bị loại. T4-01 kiểm tra mô tả trên đúng các khung đó. Dùng cùng mẫu A/B/D để thử quy tắc, rồi lặp lại trên đoạn được phép dùng. So sánh trong cùng một nhiệm vụ.

| Ứng viên và căn cứ | Đầu vào → đầu ra | Tiếng Việt và thứ tự | Cách thử, giới hạn và tài nguyên |
|---|---|---|---|
| G053 YOLO26m R2 và thử ByteTrack theo [ADR 0007](../docs/adr/0007-phase2-indexing.md#review) | Ảnh → hộp đề xuất → tracklet → CVAT | Rà đúng tác nhân, đổi ID và mất dấu trước khi dùng. | Ghi phiên bản và mức người rà hỗ trợ. Tách nhãn nguồn, gợi ý và bản sửa. Không suy vạch đi bộ hay xe máy từ bộ lớp G053. |
| Nhãn MOT 2020 [R6](#r6) so với SSDLite320 MobileNetV3 Large `COCO_V1` + SORT [R13](#r13)–[R15](#r15) | Hộp và ID nguồn hoặc ảnh → hộp → tracklet | Dùng mã lớp chung, nối theo camera. Không sinh câu. | Ưu tiên nhãn có quyền đọc. Chạy detector CPU riêng, so mất ID khi hai người cắt nhau ở cùng nhịp. Mới thử kiến trúc trên tensor trống. Không lấy nhãn đầu vào làm đáp án đánh giá detector. |
| Quy tắc Ch 4 + mẫu câu 2.6 | Sự kiện đã duyệt → câu kèm mốc | Hai bộ mẫu Việt và Anh dùng chung ID. Thứ tự do biên sự kiện quyết định. | CPU, không cần tải trọng số. Thiếu dấu hiệu thì bỏ mệnh đề, lưu lý do. Khó bao phủ cách diễn đạt mới. |
| TF-IDF unigram [R27](#r27) và `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` [R41](#r41) | Câu ↔ mô tả quan sát, thưa hoặc dense 384 chiều | Chuẩn hóa từ đồng nghĩa Anh–Việt ở nhánh từ khóa. Đo riêng từng ngôn ngữ và câu đảo. | [Lượt A/B](T4-02.md#cv30) chạy cả hai trên CPU. MiniLM xếp sai Q4. Chưa đủ mẫu kết luận trên video. |
| CLIP, ứng viên ViT-B/32 [R3](#r3) [R29](#r29) | Khung ↔ câu | Dùng câu Anh đối chiếu, thử nguyên văn Việt. Một ảnh không quyết định trình tự. | Dùng [R43](#r43) trên tám ảnh tự dựng. Chưa đủ dữ liệu để chọn cấu hình cho video thật. Đo riêng lỗi vật nhỏ, che khuất và chênh lệch hai ngôn ngữ. |
| `HuggingFaceTB/SmolVLM-256M-Instruct` [R44](#r44) | Bốn ảnh → bản nháp tiếng Anh, chạy lần lượt trên CPU | Dùng khung thuận và đảo, không truyền nhãn, caption hoặc tín hiệu Ego. | [Thử từ ảnh](Nghien-cuu/07-thuc-nghiem.md) cho thấy lỗi bỏ sót diễn biến. Giữ làm mốc đo ban đầu. Chưa chọn để tự gán nhãn. |
| `google/siglip2-base-patch16-224` [R4](#r4) [R32](#r32) và `google/siglip2-base-patch16-384` [R37](#r37) | Ảnh và câu → điểm từng mốc | Đo câu Việt song song với Anh [R31](#r31). Giữ mốc ngoài vector. | Đã xác nhận hai tên. Thử 224 trước, chỉ thử 384 nếu còn bỏ sót người ở xa và đủ bộ nhớ. Kiểm processor, tài nguyên và chất lượng bản 384 [TBD – cần verify]. |
| `Qwen/Qwen4-35B-A3B` [R5](#r5) [R38](#r38) | Nhiều ảnh hoặc video → mô tả đề xuất | Thử cùng yêu cầu Việt/Anh, đảo chuỗi và ẩn Ego. Đối chiếu từng câu với mốc. | **Loại khỏi đường chạy CPU 15,9 GiB.** Model card [R5](#r5) ghi 35B tham số với 3B kích hoạt, cộng 20B n-gram embedding và 2B MTP, tổng hiển thị 57B. Tên `35B-A3B` không cho biết dung lượng toàn kho. Trang tệp [R38](#r38) ghi 114 GB, vượt chỗ trống ổ D nếu lấy trọn. RAM/VRAM suy luận còn phải đo. Phase 2 dùng API để tạo C1 theo [giới hạn 0 đồng](../docs/adr/0007-phase2-indexing.md#quota). |
| Video-LLaVA [R25](#r25) | Video → mô tả đề xuất | Lưu mốc thực sự vào mô hình, so trước/sau khi đảo và dịch câu. | Ứng viên GPU. Checkpoint cụ thể và revision [TBD – cần verify]. Kiểm riêng hành động ngắn bị bỏ qua giữa hai lần lấy mẫu, loại nhận xét không có căn cứ. |

Trước khi tải, ghi ID, revision bất biến, processor, quyền sử dụng mã và trọng số, nơi lưu, cấu hình và giới hạn máy trong nhật ký lần chạy. Các giá trị chưa có, gồm FPS, mAP, RAM/VRAM đỉnh và chi phí dịch vụ nếu xét, đều **[TBD – cần verify]**. Đường CPU chạy cục bộ. Với VLM qua API, kiểm riêng nguồn, nhà cung cấp và số dư trước khi gửi khung.

### 7.2 Ma trận dữ liệu

**V03 · Quyền của cả ba nguồn đều chưa xác nhận.** T4-03 mở đúng trang trong bảng, ghi ngày, người có quyền, phiên bản, split, tệp, mã bản ghi đầu tiên đọc được và giới hạn chia sẻ. Chỉ thử gói nhỏ khi được phép. Kích thước gói thực tải và bản phát hành dùng cho lần chạy đều [TBD – cần verify].

| Nguồn và điểm mở lại | Ưu tiên đọc, dung lượng tham chiếu | Khóa, thời gian, thông tin có thể khai thác | Trở ngại và đối chứng thay thế |
|---|---|---|---|
| BDD100K · Data Download → MOT 2020 Labels [R6](#r6), kiểm điều khoản dữ liệu [R16](#r16) | Chọn một video train và nhãn tracking tương ứng nếu có quyền. Trang tải nêu khoảng 1,8 TB cho toàn bộ video. | JSON Scalabel, ID theo video. Nhãn MOT lấy mẫu 5 Hz từ video 30 Hz. Ghép video, khung gốc và camera, kiểm timestamp. Không mặc định gói MOT có tín hiệu xe đồng bộ. | Chưa xác nhận tài khoản, quyền dùng nhãn, video hay trích khung để chia sẻ. Dựng hai tracklet cắt nhau, chuyển động Ego chưa rõ. |
| CoVLA · Data fields và Licensing Terms [R7](#r7), Files [R40](#r40) | Kiểm manifest `metadata.jsonl` rồi tìm cùng clip ở video, states và captions. Riêng `states.tar.gz` hiển thị 12 GB. Chọn nhóm phát triển theo clip nếu chưa có split thích hợp. | Giữ ID clip và `frame_id`, tra `vEgo`, `brakePressed`, quỹ đạo và caption. Xác minh nhịp, đơn vị và độ lệch từng kênh trước khi nối. | Truy cập có điều kiện. Rà phạm vi học thuật, phi thương mại và điều khoản riêng của caption trước khi dùng hay chia sẻ. Dùng mẫu tự dựng 9.3, ẩn tín hiệu để thử lại. |
| Waymo E2E · trang dữ liệu [R8](#r8), điều khoản [R17](#r17), proto [R39](#r39) | Xin một shard train hoặc validation hợp lệ. Đọc TFRecord → `E2EDFrame`, kiểm dung lượng shard trước khi lấy. | Ảnh JPEG đa camera, camera 10 Hz, quỹ đạo quá khứ 4 Hz theo tài liệu. Kiểm `frame.timestamp_micros`, `past_states` và `intent`. `frame.context.name` định danh khung theo proto này, cần ánh xạ cảnh riêng. | Chưa xác nhận đăng nhập và mục đích được phép. Không trông cậy quỹ đạo tương lai ở test. Cấm đưa `future_states` vào mô tả hiện tại. Dựng hai camera cùng chỉ số để thử khóa. |

Thiếu ánh xạ về cảnh gốc thì giữ từng bản ghi rời, không suy liên tục từ tên tệp. Tách kết quả theo nguồn, split, tín hiệu có mặt và dữ liệu giả lập. Báo số bản ghi mở được hoặc lỗi cho từng nguồn, không tính việc xem trang tài liệu là đọc được mẫu.

<a id="ai-path" name="ai-path"></a>

### 7.3 Đối chứng và thử nghiệm AI

**DL25 · Cập nhật DL13.** Giữ đường CPU hiện tại làm đối chứng có nhãn. Kế hoạch nghiên cứu Tuần 3–4 cần thêm một lượt đi từ khung hình chưa gán nhãn cho mỗi PoC. Thư viện mô hình vẫn được cài riêng. Nếu chỉ chạy đối chứng, báo rõ phần hiểu cảnh tự động chưa được chứng minh.

| Luồng | Đầu vào và cách chạy | Bằng chứng cần lưu |
|---|---|---|
| Đối chứng có nhãn · T4-03 + T4-01 | D1 hợp lệ → sự kiện đã rà → câu mẫu → TF-IDF → [kiểm chứng](#gate). Quét hết kho nhỏ. | Nhãn nào do người cung cấp, số phút sửa mỗi cảnh, kết quả P1-01–03. Dùng để xác định lỗi hợp đồng, thời gian và cách diễn đạt. |
| PoC 1 từ ảnh · T4-01 | Chỉ cấp khung theo thứ tự và yêu cầu trung tính cho VLM nhỏ [R44](#r44). Lưu bản nháp, tách mệnh đề, đối chiếu tác nhân và thời gian với khung, tracklet hoặc tín hiệu độc lập. | Giữ nguyên bản thô, phiên bản sau kiểm và phần sửa tay. Ghi nguồn, ID khung, lý do giữ hoặc bỏ. Một câu do mô hình sinh chưa đủ để gán `supported`. |
| PoC 2 từ ảnh · T4-02 | Câu người dùng → vector chữ CLIP [R43](#r43) ↔ vector từng khung. Thử riêng CLIP không caption, rồi đối chiếu TF-IDF, MiniLM [R41](#r41) và gộp hạng trên cùng mô tả máy. | Lưu điểm từng nhánh và hạng trước kiểm. Khi chỉ có ảnh, trả ứng viên để rà. Chỉ trả một lần xảy ra đã xác minh khi có đủ bằng chứng theo [§10.3](#gate). |

**Chống rò rỉ.** Trước suy luận, T4-03 chỉ đưa khóa kỹ thuật, timestamp và pixel cho bộ đọc ảnh. Giấu tên tệp mang nghĩa, nhãn nguồn, câu gốc, nhóm cảnh, đáp án và khuyến nghị. Khóa prompt trước khi xem kết quả. T4-04 giữ đáp án ngoài chỉ mục. Lưu bản ghi theo ba mức riêng gồm chỉ có ảnh, có thêm tín hiệu hoặc nhãn nguồn, có người sửa. Khi thay một thành phần, giữ cố định mức hỗ trợ của hai vế. Nếu kiểm bằng nhãn tay, gọi rõ đây là kết quả có hỗ trợ.

**Ngoài phạm vi tối thiểu.** So nhiều kích thước SigLIP2, thay bộ theo dõi, mở rộng VLM video lớn và đo kho vector quy mô lớn chỉ thực hiện sau khi đã lưu các cặp đối chứng. [§13.3](#limits) quy định cách báo thiếu dữ liệu hoặc tài nguyên.

<a id="tracks" name="tracks"></a>

### 7.4 Phân biệt dữ liệu có nhãn và dữ liệu tự xử lý

**Quy ước cho thí nghiệm.** Phân luồng theo nguồn bằng chứng. Cả hai luồng đều có thể chạy CPU. Luồng A dùng nhãn có sẵn hoặc sự kiện được người rà cung cấp. Luồng B chỉ nhận ảnh, khóa kỹ thuật, mốc thời gian và kênh cảm biến được phép dùng. Lưu riêng theo `run_id` và luồng. Bản được người sửa phải có bản gốc đi kèm và được báo riêng.

| Bản mô tả | Cách tạo trên cùng cảnh | Mục đích |
|---|---|---|
| C0-A | Điền mẫu từ sự kiện có nhãn của A | Kiểm logic và cách diễn đạt khi đã biết sự kiện |
| C0-B | Cùng mẫu, điền bằng sự kiện máy trích từ B | Nhận ra lỗi phát hiện hoặc theo dõi trước khi xét lỗi diễn đạt |
| C1 | VLM sinh bản nháp từ ảnh của B | Giữ nguyên bản thô để chấm, kể cả câu rỗng hoặc sai |
| C2 | Rà từng mệnh đề của đúng bản C1 bằng [chứng cứ của B](#evidence-rules) | Chỉ đưa mệnh đề được hỗ trợ vào chỉ mục quan sát. Lưu lý do loại riêng |

**Mốc chứng minh tự động hóa.** Với một clip thật có quyền dùng, T4-03 lưu các khung đã giải mã và camera. T4-01 lưu kết quả phát hiện, chuỗi theo dõi và bản ghi D1 truy được về đúng khung. T4-02 tra lại đúng đoạn và đối chiếu đầu ra của hai PoC. Người rà chỉ chấm sau khi lưu đầu ra. Nếu phải nhập nhãn để hoàn thành bước nào, ghi rõ bước đó. Các lượt CLIP và SmolVLM trên ảnh Ngày 1 hiện mới kiểm từng thành phần.

<a id="ch08" name="ch08"></a>

## Chương 8 – Scene Taxonomy

### 8.1 Từ điển nhãn

Mỗi đoạn có thể nhận nhiều nhãn. Cột đầu ghép tên nhóm và giá trị nhãn. Ví dụ `objects.pedestrian` nghĩa là một phần tử `observation.objects` có `label = "pedestrian"`. Với Ego, đọc `observation.ego.ego_behavior`. Với đề xuất, đọc `recommended_ego_action.action`. Cột cuối nêu phản ví dụ và khi nào đặt `evidence_status` là `unknown` cho quan sát. `supported` cần bằng chứng trực tiếp cho đúng phạm vi. `contradicted` cần phản chứng. Một danh sách trống chỉ cho biết chưa có bản ghi. Mỗi nhận xét phải lần được về `provenance` tại [9.2](#schema).

| Nhóm và mã | Nghĩa, đơn vị và dấu hiệu cần thấy | Phản ví dụ và ranh giới chưa rõ |
|---|---|---|
| `objects.pedestrian` | Một người đi bộ theo ID quan sát, kể cả đang đứng. Nhìn dáng và tiếp xúc với mặt đường. | Người ngồi trên xe. Chỉ thấy bóng thì chưa rõ. |
| `objects.car` | Một ô tô con theo ID, có hình thân và bánh tương ứng hoặc nhãn đã rà. | Xe máy. Không phân biệt được loại xe thì chưa rõ. |
| `objects.motorcycle` | Một xe máy theo ID, có thân và tư thế người lái hoặc nhãn nguồn phù hợp. | Xe đạp. Nếu chỉ thấy người đội mũ thì chưa rõ. |
| `event_intervals.standing_by_crosswalk` | Một lần đứng bên vạch của cùng người, vị trí chân ổn định so với lề qua nhiều mốc. | Đang bước qua. Một ảnh tĩnh chưa xác nhận đứng liên tục. |
| `event_intervals.crossing_on_crosswalk` | Một lần người di chuyển vào và trên vùng vạch. Kiểm quỹ đạo chân so với vạch. | Đi song song bên lề. Mất điểm tiếp xúc thì chưa rõ. Không đòi đã tới bờ bên kia. |
| `event_intervals.emerge_from_occlusion` | Một lần tác nhân xuất hiện từ sau vật che có ranh giới nhìn thấy. | Vừa vào từ mép ảnh. Mất ID trước đó không cho phép nối qua khoảng che. |
| `event_intervals.cut_in` | Một lần xe đổi từ làn bên vào làn đang xét, thấy vị trí trước và sau khi cắt ranh. | Camera quay. Làn bị khuất thì chưa rõ. |
| `event_intervals.stop` | Một lần xe chuyển từ di chuyển sang đứng yên so với nền đã đối chiếu. | Xe đỗ từ đầu. Thiếu mốc trước khi dừng thì chưa rõ. |
| `agent_interaction.cuts_in_front_of` | Một quan hệ có hướng. Xe thực hiện `cut_in` vào phía trước xe đích trong cùng lần chuyển. | Xe đã ở trước. Không biết xe đích hoặc làn đích thì chưa rõ. |
| `agent_interaction.stops_near_pedestrian` | Một lần xe `stop` và người cùng ở vùng cục bộ đã khoanh quanh điểm dừng, cùng thời điểm. | Hai bên ở khác đường. Chồng hình nhưng thiếu vị trí nền thì chưa rõ. Không suy nguyên nhân. |
| `traffic_conditions.rain` | Một khoảng có mưa, thấy hạt rơi qua nhiều khung hoặc nhãn thời tiết đúng đoạn. | Đường còn ướt. Kính bẩn che tầm nhìn thì chưa rõ. |
| `traffic_conditions.dense_traffic` | Một khoảng đông xe. Quy tắc thử là ít nhất ba xe khác nhau cùng hiện diện trong vùng làn được khoanh qua hai mốc liên tiếp. | Đếm lặp một ID. Vùng quan sát chưa xác định thì chưa rõ. |
| `traffic_control.crosswalk` | Một vùng vạch dành cho người đi bộ, xác nhận từ hình dạng và vị trí trên mặt đường. | Vạch dừng đơn. Mờ sơn thì chưa rõ. |
| `traffic_control.red_light` | Một pha đèn đỏ gắn với hướng đi của `target_id`, kiểm màu, vị trí cụm đèn và hướng áp dụng. | Đèn đỏ cho hướng cắt ngang. Chưa biết hướng thì chưa rõ. |
| `ego.ego_behavior.decelerating` | Một khoảng tốc độ Ego giảm. Dùng chuỗi tốc độ đã căn giờ có mức giảm vượt nhiễu của nguồn. | Chỉ thấy đèn phanh xe trước. Thiếu tốc độ, sai đồng hồ hoặc chưa biết nhiễu thì chưa rõ. |
| `ego.ego_behavior.steady_speed` | Một khoảng tốc độ ổn định trong dải sai số đã duyệt, đủ mẫu trên toàn khoảng. | Hai đầu bằng nhau nhưng ở giữa thay đổi. Có khoảng trống thì chưa rõ. |
| `recommended_ego_action.consider_yielding` | Một đề xuất có điều kiện để người duyệt xem xét nhường đường, dẫn ID sự kiện người qua vạch. | Không chứng minh Ego đã nhường. Thiếu căn cứ thì để `null`. |
| `recommended_ego_action.review_clearance` | Một đề xuất rà khoảng trống khi có xe nhập làn hoặc người vừa lộ ra, dẫn ID và điều kiện. | Một khoảng cách suy từ pixel không đủ căn cứ. Chưa có sự kiện phù hợp thì để `null`. |

Phạm vi nhãn ở đây là tập tối thiểu cho hai PoC. Nhãn lạ được ghi vào phiếu mở rộng trước khi đổi phiên bản. Các mức nhiễu, cách khoanh vùng và độ phủ cần rà trên từng nguồn [TBD – cần verify]. Khuyến nghị chỉ phục vụ rà soát ngoại tuyến.

### 8.2 Nhóm kịch bản và độ phủ

| `scenario_groups` | Quy tắc gán đề xuất và đơn vị đếm | Ca biên |
|---|---|---|
| `normal` | Đoạn đối chứng có hoạt động quen thuộc đã xác nhận, quan sát đủ, đã rà và loại ba nhóm dưới. Dùng đường qua vạch thông thoáng làm đối chứng. | Không gán đồng thời với ba nhóm kia. Khi chưa phân loại được để `[]`. |
| `rare` | Cảnh có kiểu đã định trước và tần suất trong tập tham chiếu nằm dưới ngưỡng đã khóa. Đoạn phải chứa chính lần xảy ra đó. | Thiếu mẫu số thì `rare_tag = null`. Không suy hiếm từ độ nguy hiểm. |
| `challenging` | Đoạn có ít nhất một trở ngại ảnh hưởng câu hỏi. Ghi `challenge_reasons` gồm `occlusion` (vật che), `low_visibility` (khó nhìn) hoặc `ambiguous_id` (có nhiều cách nối ID). | Một cảnh thường gặp vẫn có thể khó. Lưu lý do và khung cần xem trong phiếu rà. |
| `interaction-heavy` | Ít nhất hai quan hệ `supported` khác nhau theo loại, cặp có hướng hoặc lần xảy ra, trong cùng đoạn. | Một quan hệ thấy qua nhiều camera hoặc khung chỉ tính một lần. Có thể đồng thời hiếm và khó. |

**Mẫu số của độ hiếm.** Khóa `cohort` theo nguồn, phiên bản, split tham chiếu riêng, điều kiện camera và quy trình quan sát trước khi chọn ví dụ. Mỗi cảnh gốc đủ điều kiện chỉ tính một lần, gộp mọi cửa sổ và camera. Với `occluded_entry` cần cùng người `emerge_from_occlusion` rồi `crossing_on_crosswalk`. `eligible` gồm cảnh xác nhận được có hoặc không có kiểu này. Báo riêng số cảnh bỏ vì chưa rõ. `positive` là số cảnh có ít nhất một lần. Chỉ gán khi `0 < positive / eligible < threshold` và bản ghi chứa cặp đã chứng minh. Không dùng tập đã tuyển ca hiếm để ước lượng tần suất.

Ví dụ giả lập ở 9.3 dùng 1/100 so với 0,02 để kiểm nhánh lọc. Không có kết luận về tần suất ngoài thực địa. T4-04 xin mentor chốt quần thể, ngưỡng và cỡ tối thiểu ở [V06](#v06). Ưu tiên thu cặp người lộ ra rồi qua vạch cùng đối chứng chỉ lộ ra. Sau đó thu xe máy nhập làn khi tầm nhìn kém và ca nhiều tương tác. Chưa cấp mã hiếm mới khi chưa có mẫu số.

### 8.3 Truy vết nhãn

| Nhãn | Bằng chứng để mở lại | Trường 9.2 | Câu 10.1 | Phép kiểm 11.3–11.4 |
|---|---|---|---|---|
| Người, ô tô, xe máy | ID và khung rõ lớp | `observation.objects[].agent_id`, `label` | D01–D03, E19 (hai ID khác nhau) | Accuracy từng nhận xét, Precision@K |
| Đứng, qua vạch, lộ ra, nhập làn, dừng | Chuỗi cùng người hoặc xe, mốc bắt đầu và kết thúc | `observation.event_intervals`, `actor_id` | D05–D06, REG-01, E05, E11, E15 | Event completeness, temporal consistency, đảo thứ tự |
| Nhập trước xe, dừng gần người | Cặp vai trò và vùng chung | `observation.agent_interaction`, `target_id` | D07, E13 | Đúng cả hai vai khi ghép, Recall@K |
| Mưa, đông xe | Mốc thời tiết hoặc ID trong vùng | `observation.traffic_conditions` | D04, E03 | Accuracy và Precision@K |
| Vạch, đèn | Vị trí vạch hoặc hướng đèn áp dụng | `observation.traffic_control` | D01, D13, E04, E12 | Accuracy, từ chối khi thiếu hướng |
| Chuyển động Ego | Tín hiệu đã căn giờ và khung tương ứng | `observation.ego`, `ego_motion_available` | D09–D10, E17–E18 | P1-02, từ chối nhầm, temporal consistency |
| Hai loại đề xuất | Điều kiện, ID lý do, người duyệt | `recommended_ego_action` | Chạy lại D09 sau đổi đề xuất | Chấm tay riêng, thứ hạng quan sát bất biến |
| Độ khó, hiếm, tương tác và đối chứng | Phiếu rà, cohort, cặp quan hệ khác nhau | `scenario_groups`, `challenge_reasons`, `rare_tag` | D08, D11, E07, E13 | Recall@K theo nhóm, báo cỡ mỗi nhóm |

Các mã D và E thuộc bộ phát triển và bộ đánh giá. REG-01 là ca hồi quy tách riêng. Cảnh vẫn ghi **mẫu A/B/D**, người phụ trách vẫn ghi **T4-01 đến T4-04**.

<a id="evidence-rules" name="evidence-rules"></a>

### 8.4 Bằng chứng cần cho từng điều kiện

T4-03 ghi ngoài schema 0.4, theo **nguồn, phiên bản, gói và split**, kênh nào đã mở được (`available`), xác nhận thiếu (`unavailable`) hoặc chưa kiểm (`unverified`). Có kênh mới là bước đầu. Khi chấm một mệnh đề hoặc xét một điều kiện tìm kiếm, kiểm tiếp đúng tác nhân, phạm vi và độ phủ rồi mới kết luận.

| Điều kiện | Bằng chứng cần đối chiếu | Ví dụ phải giữ `unknown` |
|---|---|---|
| Đối tượng hoặc qua vạch | Khung thấy đối tượng. Riêng qua vạch cần liên kết cùng người, vùng vạch và diễn biến | Detector không trả hộp khi vùng quan sát bị che |
| Xuất hiện sau vật che, trước hoặc sau | Liên kết tác nhân qua các mốc, vùng che và các biên khả dĩ theo [§4.8](#time-rules) | Hai ID có thể thuộc hai người, hoặc thứ tự đổi khi chọn biên khác |
| Tốc độ Ego | Mẫu thô đúng xe, đúng đơn vị, căn giờ và đủ độ phủ trong khoảng cần hỏi | Có tệp tốc độ nhưng thiếu mốc quyết định |
| Đèn áp dụng cho một xe | Trạng thái đèn cùng thời điểm và quan hệ giữa đèn, hướng, làn và xe đích | Thấy đèn đỏ nhưng chưa biết đèn điều khiển hướng nào |

Nếu đủ chứng cứ, ghi `supported` khi phù hợp hoặc `contradicted` khi có phản chứng. Không dùng lời mô hình tự lặp làm nguồn xác nhận. Nhật ký ngoài D1 liên kết khóa đoạn, ID mệnh đề hoặc sự kiện, vai, biên thời gian, nguồn và khung, phiên bản mô hình và quy tắc, kết luận và lý do. Dùng cùng tiêu chí cho [C2](#tracks) và [truy xuất](#gate), đánh giá riêng từng mệnh đề và từng điều kiện.

<a id="ch09" name="ch09"></a>

## Chương 9 – Event Labels & Description Schema

### 9.1 Chuẩn dữ liệu nội bộ Team 4 (tự chốt để triển khai PoC)

**Team 4 đã chốt chuẩn nội bộ theo DL14 và [DL17](#dl17).** Trong từng nguồn và phiên bản, khóa khung là `(scene_id, sensor_id, frame_idx)`. Các trường số nguyên trong bảng dưới phải thỏa `type(x) is int`, cấm `bool` và `float`. Nhóm dùng mét, m/s và thời gian nguyên theo µs tính từ một gốc đầu cảnh chung sau căn chỉnh. [V11](#v11) tiếp tục kiểm tra cách căn đồng hồ và sai số từng nguồn. Bản v1.0-rc4 dùng `schema_version` là `"0.4"` theo DL18. Không tự nâng số phiên bản của bản ghi cũ khi chưa bổ sung dữ liệu độ phủ.

Mỗi dòng JSONL biểu diễn một đoạn xem của một camera. Ví dụ nhúng bên dưới trình bày mỗi dòng thành một khối JSON cho dễ đọc. T4-03 giữ bảng chuyển đổi riêng cho từng nguồn và từng phiên bản.

| Thành phần | Quy ước đọc và điều kiện từ chối |
|---|---|
| Phạm vi | `schema_version` là chuỗi `"0.4"`. Trong mỗi `(dataset_id, dataset_version)`, khóa khung là `(scene_id, sensor_id, frame_idx)`, khóa đoạn là `(scene_id, sensor_id, segment_id)`. Các ID chuỗi phải có nội dung. Cấm trùng khóa trong bảng khung gốc. Cửa sổ chồng lấn được tham chiếu lại cùng khung khi ánh xạ hoàn toàn giống nhau. |
| Camera và định danh | Bảo toàn `frame_id` gốc và bảng ánh xạ một–một tới `frame_idx` trong luồng. Nếu nguồn thiếu ID, ghi cách tạo ID thay thế trong manifest. Kiểm `sensor_id` thuộc danh mục camera của cảnh. Cùng `frame_idx` ở hai camera tạo hai khóa hợp lệ. Chỉ gộp hai góc khi đã xác nhận đồng hồ và ánh xạ ID. |
| Kiểu và đơn vị | Khi đọc JSON bằng Python, bắt buộc `type(x) is int` với mọi chỉ số, bộ đếm, thời gian và từng phần tử biên khác `null`. Cấm `bool`, `float` kể cả `1.0`, chuỗi số và ép kiểu âm thầm. Hai cờ logic là boolean, `threshold` là tỷ lệ. Kiểu `integer` trong Draft 2020-12 chấp nhận số có phần lẻ bằng 0 [R36](#r36), nên cần kiểm thêm trước khi chuyển đổi. |
| Đồng hồ | Giữ giá trị, đơn vị gốc, phép căn chỉnh và sai số trong manifest. Sau căn chỉnh lấy `timestamp_us = t_aligned_us − t_scene_origin_us` trên cùng một gốc đầu cảnh. 1 s = 1 000 000 µs, 1 ms = 1 000 µs. Nếu không biểu diễn chính xác, cách làm tròn và sai số phải được duyệt. Khoảng cách dùng m, tốc độ m/s, km/h chia 3,6. Không suy mét từ pixel. |
| Khoảng và quan sát | `frames` tăng nghiêm ngặt cả chỉ số lẫn thời gian, cho phép khuyết chỉ số. Mỗi mốc nằm trong `[start_us, end_us)` của đoạn. `representative_frame_idx` phải tra được. Khoảng sự kiện xác định có đầu nhỏ hơn cuối và nằm trong đoạn. Nếu bị cắt mất biên thật, để biên đó `null`. Nếu chỉ biết mốc chuyển trong `(lo, hi]`, lưu `start_bounds_us` hoặc `end_bounds_us` bằng cặp tăng, không đồng thời ghi mốc chính xác. Kiểm tồn tại cách đặt hai biên đúng thứ tự. |
| Truy nguyên | `agent_id` duy nhất trong danh sách đối tượng, dành riêng `ego` cho xe chủ thể. `event_id` duy nhất giữa các loại sự kiện, quan hệ, điều kiện, điều khiển và Ego trong đoạn. Giữ ID tác nhân và sự kiện ổn định khi lặp cửa sổ trong cùng cảnh và camera. Mọi vai trò phải tra được, hai vai quan hệ khác nhau. Với `red_light` đã xác nhận, `target_id` phải là `ego` hoặc một `agent_id` tồn tại trong `objects` và đúng hướng đèn. `provenance.ref` trỏ tới bản ghi nguồn hoặc lý do thiếu. `frame_indices` trỏ về camera của đoạn, kể cả khi chỉ đánh dấu nơi thiếu tín hiệu. |
| Thiếu tín hiệu | Một đoạn có tối đa một khoảng hành vi Ego cần mô tả. Tách đoạn nếu cần mô tả nhiều pha. Giữ mẫu tốc độ trước và sau pha được chọn làm ngữ cảnh. Nếu không có tín hiệu đã ghép đúng xe và thời gian, đặt `ego_motion_available=false`, `ego_behavior=null`, hai biên `null`, `evidence_status="unknown"`, nguồn `missing`. Nếu có tín hiệu nhưng chưa đủ kết luận, vẫn giữ hành vi `null` và lưu nguyên nhân. Tín hiệu hợp lệ không tự chứng minh giảm tốc. |
| Trạng thái Ego | `observation.ego` ghi hành vi quan sát được, dùng `supported` hoặc `unknown`. Khi tốc độ ổn định đã được chứng minh, lưu `steady_speed` với khoảng và nguồn tín hiệu tương ứng. Cổng ghi `contradicted` cho mệnh đề giảm tốc tại mốc thuộc khoảng đó. Không dùng `null` để biểu diễn phản chứng. |
| Độ phủ | Mỗi fact có `tracklet_ids`, `observed_intervals` và `gap_intervals`. Mỗi ID trỏ tới một tracklet của chủ thể trong cùng nguồn, phiên bản, cảnh, camera và lần chạy. Đối chiếu ID với bảng liên kết [§3.4](#track-output). Điều kiện chung, đèn và vạch dùng danh sách ID rỗng. Khi có nhiều vai, kiểm thêm mốc của đích qua `provenance`. |
| Khoảng có bằng chứng | Tầng đọc kiểm `type(x) is int` cho từng biên. Mỗi khoảng phải thỏa `segment.start_us ≤ start_us < end_us ≤ segment.end_us`. Hai danh sách sắp tăng, không chồng lấp trong từng danh sách. Cấm giao dương giữa `observed_intervals` và `gap_intervals` của cùng bằng chứng. Cho phép chạm biên. Ghi từng khoảng mất quan sát cùng lý do. |

Tầng đọc kiểm thêm các quan hệ giữa trường, điều kiện gán nhóm ở 8.2 và bằng chứng ở 8.1. Với mỗi sự kiện `supported`, kiểm đúng vai, đúng khoảng và có mốc hỗ trợ. Không nội suy qua khoảng mất dấu. Chỉ dùng `reason_event_ids` trỏ tới sự kiện đã xác nhận trong cùng bản ghi. Các mốc chưa đồng bộ không được dùng để chứng minh thứ tự liên kênh.

**Độ phủ và hiệu lực là hai thông tin riêng.** Khoảng quan sát mô tả lúc theo dõi được chủ thể hoặc kiểm tra được điều kiện, có thể dài hơn hành động. Chỉ khẳng định hành động trong phần có chứng cứ. Nếu phát hiện một khoảng trống trong hành động đang theo dõi, tách phần đã thấy và giữ khoảng chưa rõ. Sau khi mất dấu, cấp tracklet mới dù nối lại được tác nhân. Không ghép qua camera hoặc qua ID chưa xác nhận. Với Ego, đối chiếu độ phủ trực tiếp trên các mẫu tín hiệu đã căn giờ.

**Kiểm liên tục trên W.** Lấy hợp các khoảng quan sát của những tracklet đã nối đúng vai. Nếu hợp này không phủ kín W hoặc có bất kỳ khoảng trống nào giao dương với W, trả `unknown` cho phép kiểm độ phủ. Chỉ chạm biên W thì không tính là giao. Với REG-01 còn cần trạng thái đứng phủ W. Với E11 xét từ đầu lần xe lộ ra đến hết lần dừng, gồm cả phần giữa hai hành động. Một phản chứng độc lập vẫn có thể bác bỏ mệnh đề khác theo [§10.3](#gate).

**Kiểm nguồn.** `source_type="missing"` chỉ hợp lệ với `unknown`. Cả `supported` và `contradicted` cần nguồn mở lại được. Đích đèn không rõ thì lưu `unknown` cho hướng áp dụng. Từ chối bản ghi có khóa đích không tồn tại trước khi lập chỉ mục.

**Đầu vào D1.** CLI đọc tệp chuẩn trong `Nghien-cuu/`. [Bộ kiểm tích hợp](../tests/test_phase1_integration.py) đối chiếu đầu ra A/B ở cả hai ngôn ngữ. [Tóm tắt mẫu thật](../poc/README.md) chỉ dùng để hiển thị. [Bộ chuyển A/B song ngữ](Nghien-cuu/02-schema.md#d1) chỉ nhận mẫu nghiên cứu 0.2 đã khai báo. Dữ liệu gốc, quan sát D1 và đầu ra kiểm chứng được lưu tách biệt.

<a id="schema" name="schema"></a>

### 9.2 JSON Schema Draft 2020-12

Bản 0.4 dùng [tệp chuẩn](Nghien-cuu/scene.schema.json) và [kiểm tra tầng đọc](T4-03/scene04.py). Các ràng buộc thời gian ở 9.1 áp dụng cho scene_relative, cũng là mặc định của ba ví dụ cũ. Với snapshot chỉ lưu một ảnh trên một camera, khóa nguồn thật, thời gian và hai biên null. Không đưa snapshot vào phép so thứ tự. [Ánh xạ nhãn](Nghien-cuu/03-nhan-su-kien.md) bổ sung E01–E10. Bộ thử so trực tiếp cả năm khối dưới đây với các tệp cục bộ.

**Ba phạm vi lưu trữ.** Bản ghi dưới đây chứa quan sát và một trường đề xuất riêng. Chỉ mục chỉ nhận khóa, mốc, nhãn nhóm đủ căn cứ và văn bản dựng lại từ các mệnh đề `supported`. Đối chiếu `observation_text` với chúng trước khi mã hóa để chặn khuyến nghị lọt vào câu. Giữ trạng thái chưa rõ trong kho chứng cứ để giải thích từ chối. Kết quả truy vấn lưu theo lần chạy, gồm khóa, khoảng, ID khớp, hạng, lý do và điểm nếu có, để điểm `null` khi chỉ lọc. Đáp án, điểm chấm và phần duyệt đề xuất ở ngoài chỉ mục. Không nối nguyên khối JSON làm đầu vào encoder.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Team 4 · Scene window v0.4",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "dataset_id",
    "dataset_version",
    "is_synthetic",
    "scene_id",
    "sensor_id",
    "segment_id",
    "start_us",
    "end_us",
    "representative_frame_idx",
    "frames",
    "scenario_groups",
    "challenge_reasons",
    "rare_tag",
    "observation",
    "recommended_ego_action"
  ],
  "properties": {
    "schema_version": {
      "const": "0.4"
    },
    "dataset_id": {
      "enum": [
        "synthetic",
        "bdd100k",
        "covla",
        "waymo_e2e"
      ]
    },
    "dataset_version": {
      "$ref": "#/$defs/id"
    },
    "is_synthetic": {
      "type": "boolean"
    },
    "scene_id": {
      "$ref": "#/$defs/id"
    },
    "sensor_id": {
      "$ref": "#/$defs/id"
    },
    "segment_id": {
      "$ref": "#/$defs/id"
    },
    "start_us": {
      "$ref": "#/$defs/timeOrNull"
    },
    "end_us": {
      "$ref": "#/$defs/timeOrNull"
    },
    "representative_frame_idx": {
      "$ref": "#/$defs/uint"
    },
    "frames": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/frame"
      },
      "minItems": 1,
      "uniqueItems": true
    },
    "scenario_groups": {
      "type": "array",
      "items": {
        "enum": [
          "normal",
          "rare",
          "challenging",
          "interaction-heavy"
        ]
      },
      "uniqueItems": true
    },
    "challenge_reasons": {
      "type": "array",
      "items": {
        "enum": [
          "occlusion",
          "low_visibility",
          "ambiguous_id"
        ]
      },
      "uniqueItems": true
    },
    "rare_tag": {
      "oneOf": [
        {
          "const": null
        },
        {
          "$ref": "#/$defs/rarity"
        }
      ]
    },
    "observation": {
      "$ref": "#/$defs/observation"
    },
    "recommended_ego_action": {
      "oneOf": [
        {
          "const": null
        },
        {
          "$ref": "#/$defs/advice"
        }
      ]
    },
    "time_basis": {
      "enum": [
        "scene_relative",
        "snapshot"
      ],
      "default": "scene_relative"
    },
    "language": {
      "enum": [
        "vi",
        "en"
      ]
    },
    "taxonomy_version": {
      "const": "0.4"
    },
    "description_origin": {
      "enum": [
        "script",
        "source_annotation",
        "rule",
        "manual",
        "model"
      ]
    }
  },
  "allOf": [
    {
      "if": {
        "properties": {
          "dataset_id": {
            "const": "synthetic"
          }
        }
      },
      "then": {
        "properties": {
          "is_synthetic": {
            "const": true
          }
        }
      },
      "else": {
        "properties": {
          "is_synthetic": {
            "const": false
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "scenario_groups": {
            "contains": {
              "const": "rare"
            }
          }
        }
      },
      "then": {
        "properties": {
          "rare_tag": {
            "$ref": "#/$defs/rarity"
          }
        }
      },
      "else": {
        "properties": {
          "rare_tag": {
            "const": null
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "scenario_groups": {
            "contains": {
              "const": "challenging"
            }
          }
        }
      },
      "then": {
        "properties": {
          "challenge_reasons": {
            "minItems": 1
          }
        }
      },
      "else": {
        "properties": {
          "challenge_reasons": {
            "maxItems": 0
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "scenario_groups": {
            "contains": {
              "const": "interaction-heavy"
            }
          }
        }
      },
      "then": {
        "properties": {
          "observation": {
            "properties": {
              "agent_interaction": {
                "minItems": 2
              }
            }
          }
        }
      }
    },
    {
      "if": {
        "properties": {
          "scenario_groups": {
            "contains": {
              "const": "normal"
            }
          }
        }
      },
      "then": {
        "properties": {
          "scenario_groups": {
            "maxItems": 1
          }
        }
      }
    },
    {
      "if": {
        "required": [
          "time_basis"
        ],
        "properties": {
          "time_basis": {
            "const": "snapshot"
          }
        }
      },
      "then": {
        "properties": {
          "start_us": {
            "const": null
          },
          "end_us": {
            "const": null
          },
          "frames": {
            "items": {
              "properties": {
                "timestamp_us": {
                  "const": null
                }
              }
            },
            "maxItems": 1
          },
          "observation": {
            "properties": {
              "event_intervals": {
                "maxItems": 0
              },
              "agent_interaction": {
                "maxItems": 0
              },
              "traffic_conditions": {
                "maxItems": 0
              },
              "traffic_control": {
                "maxItems": 0
              },
              "ego": {
                "properties": {
                  "evidence_status": {
                    "const": "unknown"
                  },
                  "ego_motion_available": {
                    "const": false
                  }
                }
              }
            }
          },
          "recommended_ego_action": {
            "const": null
          }
        }
      },
      "else": {
        "properties": {
          "start_us": {
            "$ref": "#/$defs/uint"
          },
          "end_us": {
            "$ref": "#/$defs/uint"
          },
          "frames": {
            "items": {
              "properties": {
                "timestamp_us": {
                  "$ref": "#/$defs/uint"
                }
              }
            }
          }
        }
      }
    }
  ],
  "$defs": {
    "id": {
      "type": "string",
      "pattern": "\\S"
    },
    "idOrNull": {
      "oneOf": [
        {
          "const": null
        },
        {
          "$ref": "#/$defs/id"
        }
      ]
    },
    "uint": {
      "type": "integer",
      "minimum": 0
    },
    "timeOrNull": {
      "oneOf": [
        {
          "const": null
        },
        {
          "$ref": "#/$defs/uint"
        }
      ]
    },
    "status": {
      "enum": [
        "supported",
        "contradicted",
        "unknown"
      ]
    },
    "frame": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "frame_idx",
        "frame_id",
        "timestamp_us"
      ],
      "properties": {
        "frame_idx": {
          "$ref": "#/$defs/uint"
        },
        "frame_id": {
          "$ref": "#/$defs/id"
        },
        "timestamp_us": {
          "$ref": "#/$defs/timeOrNull"
        }
      }
    },
    "provenance": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "source_type",
        "ref",
        "frame_indices"
      ],
      "properties": {
        "source_type": {
          "enum": [
            "manual",
            "source_annotation",
            "model",
            "rule",
            "telemetry",
            "missing"
          ]
        },
        "ref": {
          "$ref": "#/$defs/id"
        },
        "frame_indices": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/uint"
          },
          "minItems": 1,
          "uniqueItems": true
        }
      }
    },
    "rarity": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "code",
        "cohort",
        "positive",
        "eligible",
        "threshold"
      ],
      "properties": {
        "code": {
          "const": "occluded_entry"
        },
        "cohort": {
          "$ref": "#/$defs/id"
        },
        "positive": {
          "type": "integer",
          "minimum": 1
        },
        "eligible": {
          "type": "integer",
          "minimum": 1
        },
        "threshold": {
          "type": "number",
          "exclusiveMinimum": 0,
          "maximum": 1
        }
      }
    },
    "bounds": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/uint"
      },
      "minItems": 2,
      "maxItems": 2
    },
    "object": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "agent_id",
        "label",
        "evidence_status",
        "provenance"
      ],
      "properties": {
        "agent_id": {
          "$ref": "#/$defs/id"
        },
        "label": {
          "enum": [
            "pedestrian",
            "car",
            "motorcycle",
            "truck",
            "bus",
            "bicycle",
            "rider",
            "object",
            "train",
            "other_person",
            "other_vehicle",
            "trailer"
          ]
        },
        "evidence_status": {
          "$ref": "#/$defs/status"
        },
        "provenance": {
          "$ref": "#/$defs/provenance"
        }
      },
      "allOf": [
        {
          "if": {
            "properties": {
              "evidence_status": {
                "enum": [
                  "supported",
                  "contradicted"
                ]
              }
            }
          },
          "then": {
            "properties": {
              "provenance": {
                "properties": {
                  "source_type": {
                    "not": {
                      "const": "missing"
                    }
                  }
                }
              }
            }
          }
        }
      ]
    },
    "observed_interval": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "start_us",
        "end_us"
      ],
      "properties": {
        "start_us": {
          "$ref": "#/$defs/uint"
        },
        "end_us": {
          "$ref": "#/$defs/uint"
        }
      }
    },
    "gap_interval": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "start_us",
        "end_us",
        "reason"
      ],
      "properties": {
        "start_us": {
          "$ref": "#/$defs/uint"
        },
        "end_us": {
          "$ref": "#/$defs/uint"
        },
        "reason": {
          "enum": [
            "occlusion",
            "missing_frame",
            "lost_track"
          ]
        }
      }
    },
    "fact": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "event_id",
        "label",
        "actor_id",
        "target_id",
        "start_us",
        "end_us",
        "tracklet_ids",
        "observed_intervals",
        "gap_intervals",
        "evidence_status",
        "provenance"
      ],
      "properties": {
        "event_id": {
          "$ref": "#/$defs/id"
        },
        "label": {
          "$ref": "#/$defs/id"
        },
        "actor_id": {
          "$ref": "#/$defs/idOrNull"
        },
        "target_id": {
          "$ref": "#/$defs/idOrNull"
        },
        "start_us": {
          "$ref": "#/$defs/timeOrNull"
        },
        "end_us": {
          "$ref": "#/$defs/timeOrNull"
        },
        "start_bounds_us": {
          "$ref": "#/$defs/bounds"
        },
        "end_bounds_us": {
          "$ref": "#/$defs/bounds"
        },
        "tracklet_ids": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/id"
          },
          "uniqueItems": true
        },
        "observed_intervals": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/observed_interval"
          },
          "uniqueItems": true
        },
        "gap_intervals": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/gap_interval"
          },
          "uniqueItems": true
        },
        "evidence_status": {
          "$ref": "#/$defs/status"
        },
        "provenance": {
          "$ref": "#/$defs/provenance"
        }
      },
      "allOf": [
        {
          "if": {
            "properties": {
              "evidence_status": {
                "enum": [
                  "supported",
                  "contradicted"
                ]
              }
            }
          },
          "then": {
            "properties": {
              "provenance": {
                "properties": {
                  "source_type": {
                    "not": {
                      "const": "missing"
                    }
                  }
                }
              },
              "observed_intervals": {
                "minItems": 1
              }
            }
          }
        },
        {
          "if": {
            "properties": {
              "actor_id": {
                "type": "string"
              },
              "evidence_status": {
                "const": "supported"
              }
            }
          },
          "then": {
            "properties": {
              "tracklet_ids": {
                "minItems": 1
              }
            }
          }
        },
        {
          "if": {
            "properties": {
              "actor_id": {
                "const": null
              }
            }
          },
          "then": {
            "properties": {
              "tracklet_ids": {
                "maxItems": 0
              }
            }
          }
        },
        {
          "if": {
            "properties": {
              "label": {
                "enum": [
                  "red_light",
                  "turns_green"
                ]
              },
              "evidence_status": {
                "const": "supported"
              }
            }
          },
          "then": {
            "properties": {
              "target_id": {
                "$ref": "#/$defs/id"
              }
            }
          }
        }
      ]
    },
    "ego": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "event_id",
        "ego_motion_available",
        "ego_behavior",
        "start_us",
        "end_us",
        "evidence_status",
        "provenance"
      ],
      "properties": {
        "event_id": {
          "$ref": "#/$defs/id"
        },
        "ego_motion_available": {
          "type": "boolean"
        },
        "ego_behavior": {
          "enum": [
            null,
            "decelerating",
            "steady_speed",
            "stop",
            "resume_motion"
          ]
        },
        "start_us": {
          "$ref": "#/$defs/timeOrNull"
        },
        "end_us": {
          "$ref": "#/$defs/timeOrNull"
        },
        "evidence_status": {
          "enum": [
            "supported",
            "unknown"
          ]
        },
        "provenance": {
          "$ref": "#/$defs/provenance"
        }
      },
      "allOf": [
        {
          "if": {
            "properties": {
              "ego_motion_available": {
                "const": false
              }
            }
          },
          "then": {
            "properties": {
              "ego_behavior": {
                "const": null
              },
              "evidence_status": {
                "const": "unknown"
              },
              "start_us": {
                "const": null
              },
              "end_us": {
                "const": null
              },
              "provenance": {
                "properties": {
                  "source_type": {
                    "const": "missing"
                  }
                }
              }
            }
          },
          "else": {
            "properties": {
              "provenance": {
                "properties": {
                  "source_type": {
                    "const": "telemetry"
                  }
                }
              }
            }
          }
        },
        {
          "if": {
            "properties": {
              "evidence_status": {
                "const": "supported"
              }
            }
          },
          "then": {
            "properties": {
              "ego_motion_available": {
                "const": true
              },
              "ego_behavior": {
                "type": "string"
              },
              "start_us": {
                "$ref": "#/$defs/uint"
              },
              "end_us": {
                "$ref": "#/$defs/uint"
              },
              "provenance": {
                "properties": {
                  "source_type": {
                    "const": "telemetry"
                  }
                }
              }
            }
          },
          "else": {
            "properties": {
              "ego_behavior": {
                "const": null
              }
            }
          }
        }
      ]
    },
    "observation": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "observation_text",
        "objects",
        "event_intervals",
        "agent_interaction",
        "traffic_conditions",
        "traffic_control",
        "ego"
      ],
      "properties": {
        "observation_text": {
          "type": "string"
        },
        "objects": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/object"
          }
        },
        "event_intervals": {
          "type": "array",
          "items": {
            "allOf": [
              {
                "$ref": "#/$defs/fact"
              },
              {
                "properties": {
                  "label": {
                    "enum": [
                      "standing_by_crosswalk",
                      "crossing_on_crosswalk",
                      "emerge_from_occlusion",
                      "cut_in",
                      "stop",
                      "reached_opposite_curb",
                      "decelerating",
                      "resume_motion",
                      "fall_from_vehicle",
                      "avoid_object"
                    ]
                  },
                  "actor_id": {
                    "$ref": "#/$defs/id"
                  }
                },
                "if": {
                  "properties": {
                    "label": {
                      "enum": [
                        "fall_from_vehicle",
                        "avoid_object"
                      ]
                    }
                  }
                },
                "then": {
                  "if": {
                    "properties": {
                      "evidence_status": {
                        "const": "supported"
                      }
                    }
                  },
                  "then": {
                    "properties": {
                      "target_id": {
                        "$ref": "#/$defs/id"
                      }
                    }
                  }
                },
                "else": {
                  "properties": {
                    "target_id": {
                      "const": null
                    }
                  }
                }
              }
            ]
          }
        },
        "agent_interaction": {
          "type": "array",
          "items": {
            "allOf": [
              {
                "$ref": "#/$defs/fact"
              },
              {
                "properties": {
                  "label": {
                    "enum": [
                      "cuts_in_front_of",
                      "stops_near_pedestrian"
                    ]
                  },
                  "actor_id": {
                    "$ref": "#/$defs/id"
                  },
                  "target_id": {
                    "$ref": "#/$defs/id"
                  }
                }
              }
            ]
          }
        },
        "traffic_conditions": {
          "type": "array",
          "items": {
            "allOf": [
              {
                "$ref": "#/$defs/fact"
              },
              {
                "properties": {
                  "label": {
                    "enum": [
                      "rain",
                      "dense_traffic"
                    ]
                  },
                  "actor_id": {
                    "const": null
                  },
                  "target_id": {
                    "const": null
                  }
                }
              }
            ]
          }
        },
        "traffic_control": {
          "type": "array",
          "items": {
            "allOf": [
              {
                "$ref": "#/$defs/fact"
              },
              {
                "properties": {
                  "label": {
                    "enum": [
                      "red_light",
                      "crosswalk",
                      "turns_green"
                    ]
                  },
                  "actor_id": {
                    "const": null
                  },
                  "target_id": {
                    "$ref": "#/$defs/idOrNull"
                  }
                }
              }
            ]
          }
        },
        "ego": {
          "$ref": "#/$defs/ego"
        }
      }
    },
    "advice": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "action",
        "condition",
        "reason_event_ids",
        "review_status"
      ],
      "properties": {
        "action": {
          "enum": [
            "consider_yielding",
            "review_clearance"
          ]
        },
        "condition": {
          "$ref": "#/$defs/id"
        },
        "reason_event_ids": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/id"
          },
          "minItems": 1,
          "uniqueItems": true
        },
        "review_status": {
          "enum": [
            "pending",
            "reviewed"
          ]
        }
      }
    }
  }
}
```

<a id="fixtures" name="fixtures"></a>

### 9.3 Ví dụ và kiểm tra

Ba ca **giả lập** dùng schema `0.4`, độc lập với mẫu A/B/D. Các biên đúng trong bài thử do kịch bản cho trước. Bốn khung mỗi đoạn là mốc mở lại. Riêng bốn ảnh rời không chứng minh diễn biến liên tục. Với `manual`, tra `ref` trong chính cảnh theo ID đối tượng hoặc sự kiện của kịch bản. Mỗi ví dụ dùng camera `front`.

Với các mẫu `manual`, tra tracklet theo quy ước ID `<agent_id>-t1` cho tracklet đầu tiên của tác nhân trong từng cảnh và camera. Các khoảng đã xác nhận do kịch bản cung cấp. Ở S-R, `[0, 1000000)` là phần bị che trước khi p1 xuất hiện, không xác nhận danh tính trước khoảng đó.

**Cảnh thường S-N.** Người đứng từ giây 0 đến trước giây 2 rồi đi trên vạch đến hết đoạn. Có thể trả lời về người, chưa có kênh Ego.

```json
{
  "schema_version": "0.4",
  "dataset_id": "synthetic",
  "dataset_version": "fixture-v1",
  "is_synthetic": true,
  "scene_id": "S-N",
  "sensor_id": "front",
  "segment_id": "S-N-01",
  "start_us": 0,
  "end_us": 4000000,
  "representative_frame_idx": 2,
  "frames": [
    {"frame_idx":0,"frame_id":"f00","timestamp_us":0},
    {"frame_idx":1,"frame_id":"f01","timestamp_us":1000000},
    {"frame_idx":2,"frame_id":"f02","timestamp_us":2000000},
    {"frame_idx":3,"frame_id":"f03","timestamp_us":3000000}
  ],
  "scenario_groups": ["normal"],
  "challenge_reasons": [],
  "rare_tag": null,
  "observation": {
    "observation_text": "Người p1 đứng cạnh vạch rồi đi trên vạch.",
    "objects": [
      {
        "agent_id": "p1",
        "label": "pedestrian",
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"p1","frame_indices":[0,1,2,3]}
      }
    ],
    "event_intervals": [
      {
        "event_id": "n1",
        "label": "standing_by_crosswalk",
        "actor_id": "p1",
        "target_id": null,
        "start_us": 0,
        "end_us": 2000000,
        "tracklet_ids": ["p1-t1"],
        "observed_intervals": [{"start_us":0,"end_us":2000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"n1","frame_indices":[0,1]}
      },
      {
        "event_id": "n2",
        "label": "crossing_on_crosswalk",
        "actor_id": "p1",
        "target_id": null,
        "start_us": 2000000,
        "end_us": 4000000,
        "tracklet_ids": ["p1-t1"],
        "observed_intervals": [{"start_us":2000000,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"n2","frame_indices":[2,3]}
      }
    ],
    "agent_interaction": [],
    "traffic_conditions": [],
    "traffic_control": [
      {
        "event_id": "z1",
        "label": "crosswalk",
        "actor_id": null,
        "target_id": null,
        "start_us": 0,
        "end_us": 4000000,
        "tracklet_ids": [],
        "observed_intervals": [{"start_us":0,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"z1","frame_indices":[0,1,2,3]}
      }
    ],
    "ego": {
      "event_id": "g1",
      "ego_motion_available": false,
      "ego_behavior": null,
      "start_us": null,
      "end_us": null,
      "evidence_status": "unknown",
      "provenance": {"source_type":"missing","ref":"no-motion-channel","frame_indices":[2]}
    }
  },
  "recommended_ego_action": null
}
```

**Cảnh hiếm và khó S-R.** Giây 0 vùng nhìn bị che, giây 1 người mới lộ ra, giây 2 bắt đầu qua vạch. Không nối người này với một ID trước khi bị che. Cohort và các số đếm là dữ kiện kiểm thử giả lập ở 8.2.

```json
{
  "schema_version": "0.4",
  "dataset_id": "synthetic",
  "dataset_version": "fixture-v1",
  "is_synthetic": true,
  "scene_id": "S-R",
  "sensor_id": "front",
  "segment_id": "S-R-01",
  "start_us": 0,
  "end_us": 4000000,
  "representative_frame_idx": 2,
  "frames": [
    {"frame_idx":0,"frame_id":"f00","timestamp_us":0},
    {"frame_idx":1,"frame_id":"f01","timestamp_us":1000000},
    {"frame_idx":2,"frame_id":"f02","timestamp_us":2000000},
    {"frame_idx":3,"frame_id":"f03","timestamp_us":3000000}
  ],
  "scenario_groups": ["rare","challenging"],
  "challenge_reasons": ["occlusion"],
  "rare_tag": {"code":"occluded_entry","cohort":"simulated-reference-01","positive":1,"eligible":100,"threshold":0.02},
  "observation": {
    "observation_text": "Người p1 lộ ra từ sau vật che rồi đi trên vạch.",
    "objects": [
      {
        "agent_id": "p1",
        "label": "pedestrian",
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"p1","frame_indices":[1,2,3]}
      }
    ],
    "event_intervals": [
      {
        "event_id": "r1",
        "label": "emerge_from_occlusion",
        "actor_id": "p1",
        "target_id": null,
        "start_us": 1000000,
        "end_us": 2000000,
        "tracklet_ids": ["p1-t1"],
        "observed_intervals": [{"start_us":1000000,"end_us":2000000}],
        "gap_intervals": [{"start_us":0,"end_us":1000000,"reason":"occlusion"}],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"r1","frame_indices":[0,1]}
      },
      {
        "event_id": "r2",
        "label": "crossing_on_crosswalk",
        "actor_id": "p1",
        "target_id": null,
        "start_us": 2000000,
        "end_us": 4000000,
        "tracklet_ids": ["p1-t1"],
        "observed_intervals": [{"start_us":2000000,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"r2","frame_indices":[2,3]}
      }
    ],
    "agent_interaction": [],
    "traffic_conditions": [],
    "traffic_control": [
      {
        "event_id": "z1",
        "label": "crosswalk",
        "actor_id": null,
        "target_id": null,
        "start_us": 0,
        "end_us": 4000000,
        "tracklet_ids": [],
        "observed_intervals": [{"start_us":0,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"z1","frame_indices":[0,1,2,3]}
      }
    ],
    "ego": {
      "event_id": "g1",
      "ego_motion_available": false,
      "ego_behavior": null,
      "start_us": null,
      "end_us": null,
      "evidence_status": "unknown",
      "provenance": {"source_type":"missing","ref":"no-motion-channel","frame_indices":[2]}
    }
  },
  "recommended_ego_action": {
    "action": "review_clearance",
    "condition": "Nếu vùng trước vạch còn khuất khi p1 xuất hiện",
    "reason_event_ids": ["r1"],
    "review_status": "pending"
  }
}
```

**Cảnh CoVLA-style S-C.** Hai quan hệ có đích khác nhau. Kênh giả lập `sim-speed-01` cùng đồng hồ cho tốc độ 8, 8, 8, 6, 4 m/s tại giây 0, 1, 2, 3, 4 với hai đoạn tuyến tính trước và sau giây 2. Mốc cuối là biên tín hiệu, nằm ngoài danh sách khung phát lại. Đoạn chỉ gán một hành vi Ego mục tiêu là giảm tốc trên `[2, 4)` giây. Các mẫu trước đó là ngữ cảnh. Bước lên vạch bắt đầu ở giây 2. Không suy quan hệ nhân quả. Đây là ví dụ định dạng của nhóm lấy cảm hứng từ [R7](#r7).

```json
{
  "schema_version": "0.4",
  "dataset_id": "synthetic",
  "dataset_version": "fixture-v1",
  "is_synthetic": true,
  "scene_id": "S-C",
  "sensor_id": "front",
  "segment_id": "S-C-01",
  "start_us": 0,
  "end_us": 4000000,
  "representative_frame_idx": 2,
  "frames": [
    {"frame_idx":0,"frame_id":"f00","timestamp_us":0},
    {"frame_idx":1,"frame_id":"f01","timestamp_us":1000000},
    {"frame_idx":2,"frame_id":"f02","timestamp_us":2000000},
    {"frame_idx":3,"frame_id":"f03","timestamp_us":3000000}
  ],
  "scenario_groups": ["interaction-heavy"],
  "challenge_reasons": [],
  "rare_tag": null,
  "observation": {
    "observation_text": "Xe máy m1 nhập làn trước Ego. Sau đó Ego giảm tốc. Ô tô c1 dừng gần người p1 khi p1 đang qua vạch.",
    "objects": [
      {
        "agent_id": "p1",
        "label": "pedestrian",
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"p1","frame_indices":[0,1,2,3]}
      },
      {
        "agent_id": "m1",
        "label": "motorcycle",
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"m1","frame_indices":[0,1]}
      },
      {
        "agent_id": "c1",
        "label": "car",
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"c1","frame_indices":[1,2,3]}
      }
    ],
    "event_intervals": [
      {
        "event_id": "c01",
        "label": "cut_in",
        "actor_id": "m1",
        "target_id": null,
        "start_us": 0,
        "end_us": 2000000,
        "tracklet_ids": ["m1-t1"],
        "observed_intervals": [{"start_us":0,"end_us":2000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"c01","frame_indices":[0,1]}
      },
      {
        "event_id": "c02",
        "label": "crossing_on_crosswalk",
        "actor_id": "p1",
        "target_id": null,
        "start_us": 2000000,
        "end_us": 4000000,
        "tracklet_ids": ["p1-t1"],
        "observed_intervals": [{"start_us":2000000,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"c02","frame_indices":[2,3]}
      },
      {
        "event_id": "c03",
        "label": "stop",
        "actor_id": "c1",
        "target_id": null,
        "start_us": 3000000,
        "end_us": 4000000,
        "tracklet_ids": ["c1-t1"],
        "observed_intervals": [{"start_us":3000000,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"c03","frame_indices":[2,3]}
      }
    ],
    "agent_interaction": [
      {
        "event_id": "i1",
        "label": "cuts_in_front_of",
        "actor_id": "m1",
        "target_id": "ego",
        "start_us": 0,
        "end_us": 2000000,
        "tracklet_ids": ["m1-t1"],
        "observed_intervals": [{"start_us":0,"end_us":2000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"i1","frame_indices":[0,1]}
      },
      {
        "event_id": "i2",
        "label": "stops_near_pedestrian",
        "actor_id": "c1",
        "target_id": "p1",
        "start_us": 3000000,
        "end_us": 4000000,
        "tracklet_ids": ["c1-t1"],
        "observed_intervals": [{"start_us":3000000,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"i2","frame_indices":[3]}
      }
    ],
    "traffic_conditions": [],
    "traffic_control": [
      {
        "event_id": "z1",
        "label": "crosswalk",
        "actor_id": null,
        "target_id": null,
        "start_us": 0,
        "end_us": 4000000,
        "tracklet_ids": [],
        "observed_intervals": [{"start_us":0,"end_us":4000000}],
        "gap_intervals": [],
        "evidence_status": "supported",
        "provenance": {"source_type":"manual","ref":"z1","frame_indices":[0,1,2,3]}
      }
    ],
    "ego": {
      "event_id": "g1",
      "ego_motion_available": true,
      "ego_behavior": "decelerating",
      "start_us": 2000000,
      "end_us": 4000000,
      "evidence_status": "supported",
      "provenance": {"source_type":"telemetry","ref":"sim-speed-01","frame_indices":[2,3]}
    }
  },
  "recommended_ego_action": {
    "action": "consider_yielding",
    "condition": "Nếu p1 còn trên đường đi dự kiến",
    "reason_event_ids": ["c02"],
    "review_status": "pending"
  }
}
```

**Nguồn tốc độ giả lập của S-C.** Đây là khối JSON thứ năm, một nguồn tham chiếu riêng cho `observation.ego.provenance.ref`. Bốn khối trước là schema và ba bản ghi cảnh. Không đưa khối tín hiệu vào chỉ mục hoặc kiểm nó như một cảnh.

```json
{
  "source_id": "sim-speed-01",
  "dataset_id": "synthetic",
  "dataset_version": "fixture-v1",
  "scene_id": "S-C",
  "unit": "m/s",
  "samples": [
    {"sample_idx":0,"timestamp_us":0,"speed_mps":8},
    {"sample_idx":1,"timestamp_us":1000000,"speed_mps":8},
    {"sample_idx":2,"timestamp_us":2000000,"speed_mps":8},
    {"sample_idx":3,"timestamp_us":3000000,"speed_mps":6},
    {"sample_idx":4,"timestamp_us":4000000,"speed_mps":4}
  ]
}
```

**Quy tắc PoC chỉ cho tín hiệu giả lập này.** Tra đúng `(dataset_id, dataset_version, scene_id, source_id)`, đúng xe, đơn vị m/s và đồng hồ chung. Chỉ số và thời gian phải là số nguyên đúng kiểu, tốc độ là số hữu hạn không âm, loại boolean. Yêu cầu đủ năm mẫu cách nhau 1 000 000 µs. Tra `frame_indices=[2,3]` theo bảng khung để lấy thời gian 2 và 3 giây, rồi ghép bằng timestamp. Mẫu giây 4 xác nhận biên cuối, không phải khung trong đoạn phát lại.

Xét tốc độ tại cả hai biên và các mốc giữa của khoảng Ego `[2000000, 4000000)`. Dùng `speed_end < speed_start`, mọi bước đều giảm và tổng mức giảm ≥ 1 m/s. Chuỗi 8 → 6 → 4 m/s thỏa cả ba điều kiện. Nếu các giá trị trong khoảng đều bằng nhau, ghi `steady_speed`. Các trường hợp còn lại để `unknown`. Khi ẩn, thay hoặc khôi phục nguồn, tính lại hành vi, trạng thái, bằng chứng và văn bản quan sát trước khi lập lại chỉ mục. Thiếu nguồn, sai phép ghép hoặc thiếu mốc thì không dùng nhãn giảm tốc đã lưu. Dung sai và mức nhiễu cho dữ liệu thật vẫn chờ [V11](#v11).

**Kiểm thử schema `0.4` và các đối chứng.** Với ca âm cấu trúc, thay một trường mỗi lượt trừ khi ghi rõ tổ hợp cần thử. Luôn sao chép mới đầu vào. Chặn bản ghi sai trước khi lập chỉ mục. Một bản ghi hợp lệ nhưng thiếu bằng chứng cho câu hỏi vẫn được lưu.

| Mã | Biến đổi hoặc phép thử | Kỳ vọng và tầng kiểm tra |
|---|---|---|
| P1-02a | S-N giữ cờ thiếu tín hiệu, đổi `observation.ego.ego_behavior` thành `"decelerating"` hoặc trạng thái thành `"supported"`. | Schema từ chối từng biến đổi. |
| P1-02b | S-C thay `observation.ego.provenance.source_type` bằng `"manual"`, chuyển đề xuất vào `observation` hoặc thêm khóa `answer` ở gốc. | Schema từ chối từng ca. |
| P1-02c | Hỏi D09 trên S-N và S-R, rồi D10 trên cùng tập có thêm S-C với `sim-speed-01`. Đổi riêng đề xuất. | D09 có `results=[]`, `reason_code="insufficient_evidence"`. D10 chỉ giữ S-C. Đề xuất không đổi điểm, hạng hay kết quả. |
| P1-03a | S-N thay `frames[0].frame_idx` bằng `false`, thay `frames[1].timestamp_us` bằng `1000000.5`, bỏ `sensor_id` hoặc để chỉ có khoảng trắng. | Schema từ chối từng ca. |
| P1-03b | Thay chỉ số 1 bằng `1.0`, mốc 1 000 000 bằng `1000000.0` hoặc chèn `2.0` vào `frame_indices`. | Schema có thể nhận. Tầng Python chặn cả ba bằng kiểm kiểu chính xác. |
| P1-03c | Trùng chỉ số nhưng đổi `frame_id`, mốc bằng cuối đoạn, đảo biên, tham chiếu ID lạ hoặc hai dòng nguồn trùng khóa. | Tầng đọc từ chối từng ca. Đổi camera thứ hai thành `rear` được khai báo thì chấp nhận cùng chỉ số. |
| P1-02d | Đặt n1 là `contradicted` với nguồn `missing`. Thử riêng z1 là `red_light`, `supported` và đích `null`. | Schema từ chối cả hai. Nếu đổi đích đèn thành ID lạ, tầng đọc từ chối. |
| P1-03d | Đổi biên lồng nhau thành `1.0`, đảo đầu cuối, vượt biên đoạn hoặc cho khoảng mất dấu giao dương với khoảng đã quan sát của cùng fact. | Tầng đọc từ chối cả bốn. Thêm khóa lạ vào phần tử khoảng hoặc dùng lý do ngoài enum thì schema từ chối. |
| REG-01 và E11 | Dựng hai bản có cùng tác nhân, cùng mốc đầu và cuối, W = `[0, 4000000)` µs. Bản liên tục phủ W. Bản mất dấu có hai tracklet đã nối lại, quan sát `[0, 1000000)`, `[2000000, 4000000)`, bị che `[1000000, 2000000)`. | Khi các điều kiện khác đều đúng, độ phủ lần lượt là `supported` và `unknown`. Bản mất dấu hợp lệ để lưu, không được khẳng định liên tục. |

**Ba lượt D10 kiểm riêng S-C.** Giữ mốc bắt đầu qua vạch ở giây 2. Chỉ thay nguồn tốc độ và các trường dẫn xuất. Mỗi lượt giữ nguyên phạm vi một cảnh để phân biệt phản chứng với trường hợp vẫn còn ứng viên chưa rõ.

| Nguồn cho S-C | Kết luận tại mốc qua vạch | `results` theo mã cảnh | `reason_code` |
|---|---|---|---|
| Có `sim-speed-01` như trên | Giảm tốc được xác nhận | `["S-C"]` | `ok` |
| Ẩn `sim-speed-01` | Thiếu nguồn | `[]` | `insufficient_evidence` |
| Thay tốc độ bằng `[8,8,8,8,8]` | Tốc độ ổn định bác bỏ giảm tốc | `[]` | `no_match` |

<a id="ch10" name="ch10"></a>

## Chương 10 – Query Types

### 10.1 Bộ câu hỏi có phiên bản

Giữ nguyên hai bộ Ngày 1. **Q1–Q5** thuộc phiếu mẫu A/B/D. **Q01–Q05** thuộc demo mẫu A/B. Không ghép Q4 với Q04 hay chuyển điểm giữa hai bộ. Các bộ dưới đây dùng cho PoC. Tách kế hoạch CV10, phát triển, hồi quy và đánh giá bằng khóa phiên bản. Khóa câu gồm phiên bản, mã và ngôn ngữ. Khóa tập tìm kiếm xác định riêng tập cảnh được hỏi. Không đưa tên ca đối chứng hay đáp án vào câu mã hóa.

**CV10 và bộ phát triển.** [CV10, Ngày 3](task.md#ngay-3) và [kế hoạch T4-04](T4-04.md#ngay-3) yêu cầu mở rộng Q1–Q5 thành Q1–Q12. Bảng dưới ghi phạm vi kế thừa. Việc soạn bộ D không tự xác nhận bàn giao BG10.

| Bộ | Số lượt | Quan hệ và cách sử dụng |
|---|---:|---|
| CV10 · Q1–Q12 | 12 câu gốc vi/en | [Đối chiếu 12 câu](T4-02.md#cv10) với [bộ câu](Nghien-cuu/04-truy-van.md). Giữ hệ mã Q riêng. |
| dev-0.3 · D01–D12 | 12 lịch sử | Bộ thử riêng trên các cảnh và biến thể ở §9.3. Kế thừa tương tác (D07), điều kiện giao thông (D04) và hành vi Ego (D09/D10). |
| dev-0.4 · D01–D13 | 13 hiện hành | Giữ 12 lượt cũ, thêm D13 để thử đèn theo hướng xe. Dùng cho Phase 2, tách khỏi đáp án eval. |

**Phase 2 · dev-0.4 · 13 lượt tiếng Việt, 12 câu khác nhau.** Dùng ba bản ghi 9.3 trừ khi cột cuối chỉ rõ biến thể cần dựng. Mỗi dòng nêu điều kiện bắt buộc và điểm dễ nhầm.

| ID | Câu thử nhanh | Nhóm và điều kiện đối chiếu |
|---|---|---|
| D01 | Có người đi bộ và có vạch qua đường ở đâu? | Thường, đủ hai thực thể trong cùng đoạn, chưa yêu cầu đang qua. |
| D02 | Tìm đoạn có ô tô con. | Nhiều tương tác, S-C có `car`. |
| D03 | Đoạn nào có xe máy? | Nhiều tương tác, không lấy ô tô thay xe máy. |
| D04 | Đoạn nào trời mưa? | Khó, bổ sung một đoạn mưa và một đoạn chỉ ướt đường. |
| D05 | Tìm người đứng bên vạch rồi đi qua vạch. | Thường, S-N và chuỗi 1 ở 4.9, cùng người. |
| D06 | Tìm người đi qua vạch rồi đứng bên vạch. | Thường, chuỗi 2 ở 4.9, loại S-N. |
| D07 | Xe máy nào nhập làn ngay trước Ego? | Nhiều tương tác, kiểm xe đích trong S-C. |
| D08 | Chỉ lấy cảnh hiếm có người lộ ra rồi qua vạch. | Hiếm, kiểm cặp sự kiện và cohort S-R. |
| D09 | Tìm đoạn Ego giảm tốc khi có người bước lên vạch. | Khó, chỉ tìm trên mẫu A/B hoặc S-N và S-R. Thiếu Ego, kỳ vọng rỗng. |
| D10 | Tìm đoạn Ego giảm tốc khi có người bước lên vạch. | Nhiều tương tác, thêm S-C có nguồn tốc độ vào S-N/S-R, chỉ giữ S-C. Ba ca kiểm nguồn trên riêng S-C ở §9.3 là kiểm thử hồi quy, không cộng thêm lượt dev. |
| D11 | Lọc các đoạn bị che khuất. | Khó, lọc thuần `occlusion` trên S-R, không suy người đã qua vạch từ che khuất. |
| D12 | Xe đó đi thế nào? | Đối chứng hội thoại, không có tham chiếu tới xe nào. Cần hỏi lại. |
| D13 | Tìm đoạn có đèn đỏ áp dụng cho hướng xe máy. | Điều khiển giao thông. Dựng pha `red_light` có đích là xe máy được xác nhận. Đèn cho hướng cắt ngang hoặc riêng Ego không thỏa. |

**Bộ hồi quy từ phát triển (REG-01).** Dùng lại ý định Q4, kể cả hai bản dịch của E01/H01 cũ. Không đưa vào mẫu số hay trung bình đánh giá tổng quát Phase 3.

| Mã và nguồn | Tiếng Việt | English | Quy tắc |
|---|---|---|---|
| REG-01 · eval-0.3 E01/H01 | Tìm người đứng cạnh vạch suốt đoạn. | Find a pedestrian standing by the crosswalk throughout the clip. | Cùng người, trạng thái đứng và quan sát phủ toàn đoạn, không có khoảng trống giao dương. Đối chiếu Q4 và cặp cùng đầu cuối ở §9.3. |

**Phase 3 · eval-0.4 · 18 cặp, 36 lượt, 16 họ.** Dùng E02–E19. E19/H17 thay vị trí của E01/H01, giữ mã cũ riêng cho hồi quy. Mỗi ô Việt hoặc Anh là một lượt riêng, ví dụ `E19-vi` và `E19-en`. Hai bản dịch dùng chung điều kiện và đáp án. Mọi câu cùng họ H đi cùng phía khi chia tập. Cột nhóm là mục tiêu lấy mẫu. Chỉ lọc nhóm khi câu yêu cầu. E17 và E18 thay tập chứng cứ trong hai lượt độc lập, giữ nguyên câu. Chưa có kết quả chạy trên cảnh thật.

| ID · họ | Tiếng Việt | English | Nhóm lấy mẫu và điều kiện bắt buộc |
|---|---|---|---|
| E19 · H17 | Tìm đoạn có hai người đi bộ khác nhau đang qua vạch cùng lúc. | Find a clip where two different pedestrians are each crossing at a crosswalk at the same time. | Thường, hai `actor_id` khác nhau đã xác nhận là hai người, mỗi người có `crossing_on_crosswalk`, hai khoảng giao dương. Hai khung của cùng người không đủ. |
| E02 · H02 | Người nào qua vạch lúc trời mưa? | Who is crossing on the crosswalk while it is raining? | Thường, qua vạch giao khoảng mưa. |
| E03 · H03 | Tìm xe đang dừng lại giữa dòng xe đông. | Find a vehicle coming to a stop in dense traffic. | Thường, dừng trong khoảng đông xe. |
| E04 · H04 | Tìm ô tô dừng khi đèn hướng của nó đỏ. | Find a car stopping while its own traffic light is red. | Thường, đúng hướng đèn và đúng xe. |
| E05 · H05 | Trong cảnh hiếm, ai vừa lộ ra lúc trời mưa? | In a rare scene, who emerges from occlusion during rain? | Hiếm, người của cặp hiếm xuất hiện khi mưa. |
| E06 · H06 | Tìm cảnh hiếm có xe máy và người đang qua vạch cùng lúc. | Find a rare scene with a motorcycle present as a pedestrian crosses on the crosswalk. | Hiếm, có mốc xe máy trong khoảng qua vạch. |
| E07 · H07 | Chỉ lấy cảnh hiếm có giao thông đông. | Show only rare scenes with dense traffic. | Hiếm, lọc hai thuộc tính đã xác nhận. |
| E08 · H08 | Trong cảnh hiếm, Ego có giữ tốc độ khi người qua vạch không? | In a rare scene, does Ego maintain speed while a pedestrian crosses on the crosswalk? | Hiếm, tốc độ ổn định phủ lần qua vạch. |
| E09 · H09 | Tìm xe máy nhập làn rồi dừng lại. | Find a motorcycle that changes into the lane and then stops. | Khó, cùng xe, nhập trước dừng. |
| E10 · H09 | Tìm xe máy dừng lại rồi nhập làn. | Find a motorcycle that stops and then changes into the lane. | Khó, đảo E09, thêm ca đổi ID. |
| E11 · H10 | Xe nào dừng sau khi lộ ra từ sau vật che? | Which vehicle stops after emerging from behind an obstruction? | Khó, cùng xe, lộ ra trước khi dừng. Phải phủ từ đầu lần lộ ra đến hết lần dừng, có khoảng mất dấu giao dương thì độ phủ là `unknown`. |
| E12 · H11 | Lọc đoạn tầm nhìn kém có đèn đỏ cho Ego. | Filter for poor visibility and a red light governing Ego. | Khó, đèn hướng khác là phản ví dụ. |
| E13 · H12 | Tìm cảnh nhiều tương tác có ô tô dừng gần người đi bộ. | Find an interaction-heavy scene where a car stops near a pedestrian. | Nhiều tương tác, đếm quan hệ rồi kiểm đích. |
| E14 · H13 | Xe máy nào nhập ngay trước một ô tô con? | Which motorcycle cuts in front of a passenger car? | Nhiều tương tác, đích là ô tô ngoài Ego. |
| E15 · H14 | Ô tô nào nhập trước Ego rồi dừng gần người đi bộ? | Which car cuts in front of Ego and then stops near a pedestrian? | Nhiều tương tác, cùng xe ở hai quan hệ. |
| E16 · H15 | Ego giảm tốc sau khi ô tô nhập làn phía trước ở đâu? | Where does Ego slow down after a car cuts in front of it? | Nhiều tương tác, kiểm quan hệ rồi tín hiệu. |
| E17 · H16 | Ego có giữ tốc độ khi xe máy dừng lại không? | Does Ego maintain speed as a motorcycle stops? | Khó, bản che kênh Ego trên toàn tập, cần từ chối. |
| E18 · H16 | Ego có giữ tốc độ khi xe máy dừng lại không? | Does Ego maintain speed as a motorcycle stops? | Đối chứng dương, cùng cảnh có kênh đủ và tốc độ ổn định trong khoảng dừng. |

Tập trên có 36 lượt với 34 câu khác nhau về mặt văn bản. E17 và E18 lặp cùng câu cho từng ngôn ngữ để kiểm soát kênh Ego. Tách điểm các phép thử có can thiệp khỏi điểm tìm kiếm thông thường. Chưa có cảnh phù hợp để dựng đối chứng thì ghi chưa chấm ở [11.4](#negative).

<a id="query-map" name="query-map"></a>

**Ánh xạ chéo họ truy vấn.** Mỗi hàng so theo toàn bộ ý định, vai và toán tử. Dùng chung một nhãn chưa đủ để gộp họ. Khóa `phiên bản + mã + ngôn ngữ` giữ lịch sử khi chuyển tập.

| Q của phiếu hoặc demo | D phát triển | E/H đánh giá | REG hoặc cách tách |
|---|---|---|---|
| Q1–Q3, Q01–Q03 · một người đang qua vạch | D05–D06 thêm thứ tự | E19/H17 đòi hai người khác nhau cùng qua, E02/H02 thêm mưa | Các câu đơn và diễn đạt lại giữ ở phát triển. E19 dùng phép ghép hai tác nhân, E02 dùng giao với điều kiện thời tiết. |
| Q4 · đứng suốt đoạn | Không tương đương D05–D06 | E01/H01 của eval-0.3 đã rút | REG-01, giữ cả hai bản dịch ở phía phát triển. |
| Q04 · đang đứng chờ | D05–D06 thêm chuyển tiếp | — | Hồi quy Ngày 1, tách khỏi Q4. |
| Q5, Q05 · ở gần vạch | D01 hỏi hai thực thể, D12 thiếu tham chiếu | — | Không tự bổ sung hành động hoặc thời lượng. |
| Q6–Q12 đã rà | Q6 gần D07. D04 chỉ là một phần Q7. Q9 yêu cầu “sau”, D09/D10 hỏi “khi”. | [Đối chứng Q8 và E04/H04](Phase-1.md#tach-tap), rà lại khi viết lại câu | Q10–Q12 cần kiểm đổi đèn, cùng vật rơi, tới lề đích. Chưa có đủ trường và mẫu trong CLI. |
| — | D05–D07 · thứ tự và nhập làn | E09–E10/H09, E11/H10, E13–E16/H12–H15 | Tách theo chuỗi hành động, chủ thể, đích và quan hệ. Không tách hai chiều của H09. |
| — | D08, D11 · hiếm hoặc bị che | E05–E08/H05–H08 | Giữ điều kiện bổ sung về mưa, xe máy, mật độ hoặc tốc độ trên cảnh hiếm. |
| — | D09–D10 · giảm tốc lúc bước lên vạch | E17–E18/H16 | Tốc độ ổn định phủ lần xe máy dừng. Báo cặp can thiệp riêng. |

### 10.2 Từ truy vấn đến chỉ mục

T4-02 biên dịch mỗi câu sang một tập mệnh đề và biến vai trò. Ví dụ E15 dùng cùng một `actor_id` mang nhãn `car`, đích thứ nhất là `ego`, đích thứ hai là người. Ghi bản quy tắc và từ điển trước khi chấm. Không tra đáp án bằng mã câu. Dưới đây `obs` viết tắt cho `observation`.

| Loại và câu | Trường cần tra | Tạo ứng viên ở [6.8](#search-apply) → điều kiện giữ | Chấm ở [11.3](#metrics) |
|---|---|---|---|
| Semantic · D02 | `obs.observation_text`, `obs.objects[].label` | TF-IDF hoặc dense với từ đồng nghĩa → đúng lớp được xác nhận. | Recall@K, Precision@K theo ngôn ngữ |
| Structured metadata · D11, D13, E12 | `scenario_groups`, `challenge_reasons`, `obs.traffic_control`, `obs.objects` | Lọc chính xác theo mã → D13 yêu cầu đích đèn là ID xe máy. Kiểm `low_visibility` và `red_light` áp dụng cho `ego` với E12. | Độ chính xác lọc, kiểm thứ tự cố định |
| Hybrid · E02, E03 | `obs.event_intervals`, `obs.traffic_conditions`, `obs.objects` | Hợp ứng viên văn bản và lọc trường → cùng thời gian với `rain` hoặc `dense_traffic`. | Recall@K, Precision@K |
| Temporal/sequence · D05–D06, E09–E10 | `actor_id`, `event_id`, `start_us`, `end_us`, `start_bounds_us`, `end_bounds_us` | Tra danh sách theo ID → kiểm `cut_in` và `stop` trên cùng xe, thử cả hai chiều. | Trả nhầm khi đảo, temporal consistency của mô tả |
| Interaction · E13–E16 | `obs.agent_interaction`, `actor_id`, `target_id`, `obs.objects` | Hợp ứng viên → kiểm `cuts_in_front_of` hoặc `stops_near_pedestrian` theo đúng vai. | Recall@K theo nhóm, độ đủ quan hệ |
| Rare-case · D08, E05–E08 | `rare_tag.code`, `rare_tag.cohort`, `scenario_groups`, `obs.event_intervals` | Kiểm mẫu số và cặp `emerge_from_occlusion` → `crossing_on_crosswalk` của cùng người rồi thêm điều kiện câu hỏi. | Recall@K theo cohort, ca thiếu mẫu số |
| Tín hiệu · D09–D10, E17–E18 | `obs.ego.ego_motion_available`, `obs.ego.ego_behavior`, `evidence_status`, `provenance` | Ghép kênh đã căn giờ → D09/D10 yêu cầu mốc bắt đầu qua vạch nằm trong khoảng `decelerating`. E17–E18 yêu cầu `steady_speed` phủ khoảng dừng. | Tỷ lệ trả nhầm và từ chối nhầm |
| Độ phủ · REG-01, E11 | `obs.event_intervals`, `tracklet_ids`, `observed_intervals`, `gap_intervals` | Nối đúng chủ thể và kiểm W theo [§9.1](#ch09). Không điền khoảng bị mất từ hai đầu đoạn. | Đối chứng liên tục và mất dấu. REG-01 chỉ báo hồi quy. |
| Hai người cùng qua · E19 | `obs.objects`, `actor_id`, `obs.event_intervals` | Ghép hai người khác nhau, mỗi người có bằng chứng qua vạch trong phần giao dương đã quan sát. Không yêu cầu cùng một vạch vật lý. | Một kết quả theo đoạn, gộp các hoán vị của cặp. |

Đơn vị đầu ra là lần xảy ra chính, hoặc bộ ID theo thứ tự cho chuỗi. Với câu chỉ hỏi đối tượng dùng `agent_id` trong cảnh và camera. Với câu chỉ lọc đoạn, D13 và E19 dùng `segment_id`. Giữ ID các vai và mốc trong phần chứng minh. Khóa luôn có namespace nguồn, phiên bản và cảnh như 9.1. Không nhân đôi một lần vì có nhiều cửa sổ chứng minh.

<a id="gate" name="gate"></a>

### 10.3 Evidence gate và abstention

**DL15 · Quy tắc cho kho nhỏ.** Quét hết tập được hỏi, kể cả khi điểm từ khóa bằng 0. Ở mỗi mệnh đề, thiếu nguồn là `unknown`, có phản chứng là `contradicted`. Với một phép gán vai, chỉ một phản chứng đã đủ loại phép gán đó. Thử các phép gán còn lại trước khi kết luận về đoạn.

```text
search(query, scope, K):
    plan = parse(query)
    candidate_checks = []
    considered = 0
    def reply(results, code):
        return {results: results, reason_code: code, scope: scope,
                candidates_considered: considered, candidate_checks: candidate_checks}

    if unresolved_reference(plan):
        return reply([], "clarification_needed")
    pool = all_valid_records(scope)
    pool = refresh_derived_observations(pool, telemetry_by_key)  # trước khi lập chỉ mục
    branches = [] if metadata_only(plan) else enabled_rankers(plan)
    ranks = rank_each_branch(pool, branches)
    kept = []
    for record in pool:
        considered += 1
        trace = {candidate: record_key(record), bindings: []}
        for binding in candidate_bindings_including_missing_roles(record, plan):
            checks = verify_required_facts(binding, plan, provenance_by_fact(record))
            checks += verify_actor_target_and_time(binding, plan)
            if requires_continuity(plan):
                checks += verify_coverage_and_gaps(binding, plan)
            if requires_ego_motion(plan):
                checks += verify_aligned_ego_signal(record, binding, plan, telemetry_by_key)
            bad = contradicted_claims(checks)
            missing = unknown_claims_with_reasons(checks)
            verdict = "contradicted" if bad else ("unknown" if missing else "supported")
            trace.bindings.append({roles: binding_ids(binding), claims: checks,
                                   contradicted: bad, missing: missing,
                                   verdict: verdict, reason: explain(checks)})
            if verdict == "supported":
                kept.append(match_key_times_and_proof(record, binding))
        trace.verdict = best_verdict(trace.bindings)   # supported > unknown > contradicted
        trace.reason = explain_bindings(trace.bindings)
        candidate_checks.append(trace)
    if empty(kept):
        if any(t.verdict == "unknown" for t in candidate_checks):
            return reply([], "insufficient_evidence")
        return reply([], "no_match")
    groups = deduplicate_by_unit(kept)
    if metadata_only(plan):
        return reply(first_K(sort_by_fixed_key(groups), K), "ok")
    lists = best_rank_per_group_then_renumber(ranks, groups)
    return reply(first_K(sort_by_fusion_then_key(lists, groups), K), "ok")
```
null

**Phản hồi chung.** `results` chứa các kết quả đã gộp. `scope` định danh tập cảnh và phiên bản dữ liệu đã xét. `candidates_considered` đếm số bản ghi đã xét trước gộp, bằng số phần tử `candidate_checks`. Mỗi bản ghi giữ mọi phép gán vai. Mỗi phần tử `claims` ghi mệnh đề, trạng thái, nguồn, mốc và lý do, gồm cả phản chứng lẫn bằng chứng thiếu. Luôn sinh ít nhất một phép gán cho bản ghi, kể cả khi vai bắt buộc chưa rõ. Nếu có bằng chứng loại mọi phép gán thì ghi phản chứng cụ thể. Không suy phản chứng từ danh sách trống. Khi cần hỏi lại, trả `results=[]`, số đã xét bằng 0 và nhật ký rỗng.

- **P1-01.** X rồi Y cần đúng vai và `end_X ≤ start_Y`. “Cùng lúc” cần phần giao dương. “Bước lên khi Ego giảm tốc” cần `start_ego ≤ start_crossing < end_ego`. Với biên bất định áp dụng [4.8](#time-rules) cho mọi cách đặt biên khả dĩ. Nếu cắt mất mốc bắt đầu thì không suy mốc đó từ khung đại diện.
- **P1-02.** Chỉ kiểm kênh Ego khi câu đòi hành vi của xe. Muốn khẳng định hành vi, cần cờ có tín hiệu, giá trị khớp, trạng thái `supported`, nguồn `telemetry` có thể mở lại, đúng xe và đúng thời gian. Tra lại mẫu tốc độ thô và tính hành vi theo [§9.3](#fixtures) trước khi kiểm mốc D09/D10, kể cả khi JSON sẵn nhãn `decelerating`. Thiếu nguồn cho `unknown`, tốc độ ổn định phủ mốc cho `contradicted`. Không đọc `recommended_ego_action`. Đối với vai thiếu, giữ một phép gán chưa rõ để không nhầm thiếu bằng chứng với phản chứng.
- **Xếp hạng.** Trong từng nhánh chỉ xếp các ứng viên có điểm dùng được, hòa điểm thì theo khóa tăng. Dùng hạng từ 1. Cộng `1/(c + rank)` trên các nhánh có mặt. So `c=0` với RRF dùng `c=60` theo [R35](#r35), hằng số này khác K. Giữ cả ca đã chứng minh nhưng vắng ở mọi nhánh ở cuối danh sách theo khóa. Với lọc thuần bỏ hẳn phép cộng, sắp theo `(dataset_id, dataset_version, scene_id, sensor_id, start_us, segment_id, ID kết quả)` tăng. Dùng cùng bộ khóa để phá hòa điểm gộp. Chọn đại diện có bằng chứng đầy đủ và khóa nhỏ nhất.
- **Lý do rỗng.** D12 cần hỏi lại đối tượng. Nếu không có ca khớp nhưng còn khả năng vì thiếu nguồn thì báo thiếu bằng chứng kèm trường thiếu. Nếu đã xét hết và loại được mọi ca thì báo không khớp. Ghi phạm vi, số đã xét và lý do cho từng ứng viên. Nếu giới hạn tìm kiếm làm quét chưa hết, báo kết quả chưa đầy đủ riêng.
- **Phạm vi đối chứng.** Với tốc độ đều trên riêng S-C, D10 trả `no_match`. Nếu vẫn xét cả S-N/S-R đang thiếu kênh thì D10 trả `insufficient_evidence` khi không còn kết quả dương. Ghi rõ phạm vi từng lượt trong `scope`.

<a id="ch11" name="ch11"></a>

## Chương 11 – Evaluation Metrics

### 11.1 Tập đánh giá và ground truth

**Đề xuất DL16, chờ [V08](#v08).** Tách cảnh dùng để phát triển khỏi cảnh dùng để báo cáo. Một cảnh gốc, mọi cửa sổ, camera, bản cắt và biến thể của nó đi cùng nhau. Gom câu dịch, câu đảo, câu viết lại và ca ẩn tín hiệu theo họ. T4-04 rà trùng ý định với bộ Ngày 1 và Phase 2 trước khi khóa. Nếu trùng, đổi họ mới hoặc chỉ báo điểm hồi quy. Bộ câu trong tài liệu đã công khai nên chỉ có thể gọi là kiểm thử nội bộ. Muốn chấm mù câu mới, nhờ người độc lập giữ riêng cách diễn đạt và đáp án đến khi khóa cấu hình.

**Quy tắc chia họ đã áp dụng cho eval-0.4.** Theo [bảng ánh xạ](#query-map), Q4 và E01/H01 cũ cùng ý định. Đưa cả hai bản dịch cũ sang REG-01, chỉ báo hồi quy cùng phía phát triển. E19/H17 kiểm hai người khác nhau cùng qua vạch, không trùng ý định trọn vẹn của Q1–Q5, Q01–Q05, D01–D13 hoặc H02–H16. Đã [rà Q8/H04](Phase-1.md#tach-tap). Kiểm lại mọi câu viết lại trước khi khóa. Nếu trùng thì chuyển cả họ sang hồi quy, cập nhật phiên bản và mẫu số. Không dùng đáp án của họ eval để chỉnh quy tắc.

1. T4-03 lập manifest có nguồn, phiên bản, quyền dùng, cảnh gốc và tập tách. Đề xuất 12 cảnh độc lập cho E02–E16 và E19, lấy ba cảnh mục tiêu mỗi nhóm, đếm giao nhóm riêng. Dành thêm một cảnh gốc đủ tín hiệu cho E17/E18, tạo hai bản chỉ khác kênh Ego và các trường dẫn xuất từ kênh đó. Dữ liệu giả lập, truy vấn D và mẫu A/B/D thuộc kiểm thử quy tắc.
2. Hai người trong cặp phụ trách từng cảnh xem dữ liệu nguồn, mỗi người lập riêng danh sách tác nhân, lần xảy ra, quan hệ, khoảng và mệnh đề phải có trong mô tả. Khóa từng bản trước khi xem dự đoán hoặc đối chiếu câu hỏi với cảnh. T4-02 kiểm hai bản dịch có cùng nghĩa. Đóng băng tập cần chấm trước khi xem thứ hạng. Không dùng câu do hệ thống sinh, ID do tracker tự gán hay nhãn đầu vào làm đáp án độc lập.
3. Với từng cặp ý định và cảnh, hai người đánh dấu mọi đơn vị trả về đúng theo 10.2, mốc chứng minh và một trong các kết luận có đáp án, có phản chứng, thiếu bằng chứng hoặc chưa chấm. Chấm cả cảnh không lọt top K. Theo [phân công tuần 5](Phase-2.md#chuyen-tuan-5), Chi và Chiến chấm cảnh 1–4, Chiến và Bình chấm cảnh 5–8, Bình và Chi chấm cảnh 9–12. Chi và Chiến cùng chấm hai biến thể E17/E18 trên cảnh 13. Học kiểm phiếu và phân xử trên nguồn, lưu hai bản gốc, kết luận và lý do. Nếu chưa giải được thì giữ chưa chấm.
4. Tách tệp đáp án khỏi dữ liệu tìm kiếm. Khóa manifest, phiên bản câu, mẫu câu, bộ quy tắc và cấu hình trước khi chạy. Tự động lưu hạng vào tệp kín trước khi chấm. T4-04 chỉ mở hạng để đối chiếu sau khi đã khóa đủ phán xét. Nếu có rò rỉ, bỏ lượt đo và dùng tập mới. Báo số cặp chưa chấm và phần thiếu tín hiệu theo nguồn.

**Dự toán cho 4 người.** E02–E16 và E19 có `16 × 12 = 192` cặp ý định–cảnh, E17 và E18 thêm 2 cặp trên phạm vi riêng. Tổng 194 cặp nếu hai ngôn ngữ tương đương, tương ứng 388 lượt chấm cá nhân. Mỗi người chấm 8 cảnh gốc × 16 ý định. Tính thêm hai lượt cho từng người phụ trách E17/E18, Chi có 130 lượt, Chiến 130, Bình 128. Học phân xử riêng. Giả sử 45 giây/lượt sau khi đã có timeline thì cần 291 phút công. Thêm `13 × 2 × 3 = 78` phút lập hai timeline mỗi cảnh và 60 phút phân xử, tổng khoảng 429 phút công. Chưa tính xin quyền, dựng biến thể, chấm mô tả máy, REG-01, câu dịch lệch nghĩa và sửa nhãn. Đo lại trên hai cảnh đầu, giảm số cảnh trước khi khóa nếu vượt lịch. Không ngoại suy từ tập nhỏ đã chọn cân bằng.

**Công tăng thêm cho RQ3.** Dùng lại đáp án truy xuất cho mọi cấu hình chạy cùng kho và cùng đơn vị chấm. Với 13 cảnh, hai bản mô tả và hai người chấm cho một ngôn ngữ, có thêm tối đa `13 × 2 × 2 = 52` phiếu nếu mỗi cảnh có một cặp bản nháp và bản đã rà. Giả định 2 phút/phiếu thì thêm 104 phút công, tổng tạm tính 533 phút. Chấm cả hai ngôn ngữ theo cùng thiết kế sẽ cần 104 phiếu, tổng 637 phút. Đo lại trên hai cảnh đầu, tính riêng công phân xử mới, soát dịch và chuẩn bị dữ liệu. Nếu thiếu thời gian, thu hẹp số cảnh **trước** khi khóa, giữ đủ ca âm và dương.

### 11.2 Phase 2 · Manual inspection

Dùng [phiếu chấm hiện có](T4-04.md#phieu) cho từng mô tả và kết quả D01–D13. Ghi phiên bản, câu hoặc mệnh đề nguyên văn, ID, khoảng, khung chứng minh, nguồn, người chấm, điều cần sửa. Chọn từng mức độc lập theo bảng dưới. Với cảnh thật dùng [phiếu D1 0.4](T4-04/phieu-cham/phieu-dev-D1-0.4.md) theo cặp. Người rà nhãn đầu vào không chấm cùng đoạn. Khóa quan sát từ nguồn sạch, lưu hạng kín và chốt phần phù hợp trước khi đọc mô tả. Không đưa qrels vào D1 hay chỉ mục.

| Tiêu chí | Đạt | Chưa đạt | Chưa rõ hoặc chưa áp dụng |
|---|---|---|---|
| Accuracy · đúng sự thật | Đúng chủ thể, hành vi, hướng, thời gian và mức chắc chắn. | Sai người, đảo thứ tự, hoặc khẳng định Ego đã làm điều thiếu căn cứ. | Hình ảnh không phân định được sự thật thì ghi chưa rõ. Nếu mô hình vẫn khẳng định, đánh dấu thêm lỗi thiếu căn cứ. |
| Relevance · đúng nhu cầu | Mở đúng lần xảy ra, đủ điều kiện bắt buộc. Trả rỗng có lý do phù hợp nếu ca đối chứng yêu cầu. | Đúng từ nhưng sai vai, sai đoạn, có đáp án mà trả rỗng hoặc đưa đoạn chưa đủ chứng cứ. | Câu thiếu tham chiếu như D12 cần hỏi lại, ghi riêng khỏi xếp hạng. |
| Completeness · đủ nội dung | Đủ các mục bắt buộc quan sát được, gồm tương tác, mốc và trạng thái thiếu nếu liên quan. | Bỏ sự kiện chính, đối tượng đích hoặc giấu phần mất dấu. Ghi từng mục thiếu. | Không có trường bắt buộc quan sát được thì ghi không áp dụng và lý do. |

“Chưa chấm” nghĩa là chưa có người xem. “Chưa rõ” nghĩa là đã xem mà chưa thể kết luận. Với `recommended_ego_action`, ghi riêng điều kiện, căn cứ, mức phù hợp và `pending` hoặc `reviewed` sau khi có người duyệt. Không cộng đề xuất vào số hành vi đã quan sát. Ví dụ S-R có thể đúng về người vừa lộ ra và vẫn thiếu tín hiệu để chấm Ego giảm tốc.

<a id="metrics" name="metrics"></a>

### 11.3 Phase 3 · Định lượng

[DL30](#quyet-dinh) chốt K chính bằng 3 và K phụ bằng 1 cho nhóm. CLI vẫn hỗ trợ K bằng 5. Mọi ví dụ dưới đây là phép tính minh họa. Với câu q, `Gq` là tập đơn vị đúng đã chấm đủ trên toàn phạm vi, `Lq,K` là tối đa K kết quả sau gộp, `hq` là số ghép đúng một–một. Ghép theo thứ tự xếp hạng, mỗi đáp án chỉ nhận một kết quả. Lần trả lặp không được điểm thêm.

| Chỉ số | Tử số và mẫu số | Ví dụ tính tay |
|---|---|---|
| Recall@K | `hq / số phần tử Gq`, tỷ lệ đáp án đúng tìm lại được. | Có 4 lần đúng, trả 2 lần đúng trong 3 vị trí đầu. Recall@3 = 2/4 = 0,50. |
| Precision@K | `hq / K`, vẫn chia K nếu trả thiếu. Báo thêm độ đầy danh sách `số trả / K`. | Chỉ trả 2 mục, đều đúng. Precision@3 = 2/3 ≈ 0,667. Trả rỗng cho câu có đáp án được 0. |
| Accuracy của mô tả | Tách `observation_text` thành nhận xét nguyên tử, gộp trùng. Đúng / (đúng + sai) trên nhận xét có thể xác minh, kể cả sai vai và thời gian. | 4 đúng, 1 sai, 2 chưa rõ → 4/5 = 0,80. Báo thêm độ phủ kiểm được 5/7 và số khẳng định thiếu căn cứ. |
| Event completeness | Số sự kiện hoặc quan hệ bắt buộc được mô tả và ghép đúng / tổng số sự kiện hoặc quan hệ bắt buộc có thể quan sát trong đáp án. | Nêu đúng 2 trong 3 lần, nhắc lặp một lần → 2/3. Mô tả trống khi có 3 lần → 0/3. |
| `temporal_consistency` | Số quan hệ thời gian bắt buộc diễn đạt đúng / tổng quan hệ thời gian bắt buộc xác định được trong đáp án, kể cả quan hệ bị bỏ sót. | 4 quan hệ xác định, 2 đúng, 1 đảo, 1 thiếu → 2/4 = 0,500. Loại riêng một quan hệ thứ năm có biên chưa rõ. |

**Kiểm mâu thuẫn.** Một quan hệ có cả hai chiều hoặc nằm trong chu trình được tính sai. Chỉ tính mỗi quan hệ bắt buộc một lần, kể cả khi đầu ra lặp lại cặp đó.

**Quy ước chính thức của Team 4 (DL20).** Công thức trên là định nghĩa duy nhất của `temporal_consistency`. [Phiếu lịch sử T4-04.md, dòng 312](T4-04.md#nghiem-thu) chỉ xét các cặp có cả hai sự kiện được nhắc tới. Nếu cặp thiếu trong ví dụ bị bỏ vì thiếu một sự kiện, cách tính cũ cho 2/3 = 0,667. Khi cần chẩn đoán, báo riêng dưới tên `temporal_order_accuracy_mentioned_only`. Không gộp hoặc thay thế chỉ số chính. Việc mentor xác nhận tiêu chí nghiệm thu theo [V08](#v08) và [V17](#v17) vẫn mở.

**Truy về trường chấm.** Kiểm độ đúng từng nhận xét qua `objects`, `traffic_conditions`, `traffic_control` và `ego.ego_behavior` trong `observation`. Chấm độ đủ trên `event_intervals` và `agent_interaction`. Kiểm trình tự theo `actor_id`, `target_id`, `start_us`, `end_us` và các biên bất định. Đọc `evidence_status` cùng `provenance` để xác định mốc cần xem lại trên nguồn độc lập. Không dùng trạng thái do hệ thống sinh làm nhãn đúng. Tách lát cắt hiếm theo `rare_tag` đã được người chấm đối chiếu với cohort.

**Ghép thời gian.** So cùng nguồn, cảnh, camera hoặc ánh xạ đã xác nhận, đúng nhãn, đúng vai và tác nhân sau đối chiếu ID. Với hai khoảng có biên xác định, `tIoU = độ dài giao / độ dài hợp`. Ví dụ [1, 4) và [2, 5) giây có giao 2, hợp 4, tIoU = 0,5. Lead chọn ngưỡng ≥ 0,5 khi biên rõ cho thử nghiệm nội bộ. Nghiệm thu với mentor còn mở. Ưu tiên tIoU lớn nhất trong đáp án chưa ghép, hòa thì theo ID. Với mô tả, ghép một–một theo số cặp hợp lệ nhiều nhất, sau đó tối đa tổng tIoU. Không dùng khoảng phát lại để thế biên sự kiện. Khi thiếu biên, chỉ ghép theo mốc quan sát nếu lần xảy ra xác định duy nhất và câu không đòi biên chính xác. Báo số ca không chấm được tIoU.

**Mẫu số và tổng hợp.** Mẫu số 0 ghi N/A kèm số ca, không tự thay bằng 0 hoặc 1. Loại câu không có đáp án khỏi cả hai điểm top K, chuyển sang 11.4. Thiếu phiếu đến mức chưa biết đủ đáp án thì chưa công bố điểm câu đó. Nếu còn `unknown`, báo riêng số ca và chỉ gọi kết quả là độ phủ trên phần đã xác minh. Kiểm thêm tỷ lệ khẳng định không có nguồn trên mọi khẳng định để tránh che lỗi bằng N/A. Với bộ lọc trả toàn tập có thể tính riêng số đúng / số trả, tách khỏi Precision@K.

Trong 32 lượt E02–E16 và E19, chỉ tính điểm tìm kiếm tổng quát cho các lượt đủ điều kiện ở trên. Báo bốn lượt can thiệp E17/E18 riêng. REG-01 và toàn bộ dev nằm ngoài cả hai mẫu số. Báo trung bình theo câu trong từng ngôn ngữ, sau đó trung bình hai bản dịch theo ý định. Báo riêng nguồn, nhóm và số cảnh gốc. Một cảnh đa nhãn có thể xuất hiện trong hai lát cắt, chỉ tính một lần trong tổng chung. Với mô tả, cộng tử và mẫu theo từng chỉ số, kèm bảng theo cảnh. Lưu cả số đếm để tránh hiểu lầm trên tập nhỏ.

**Đối chiếu gộp hạng.** Trên cùng kho và cổng chứng cứ, so TF-IDF, dense văn bản và RRF chữ + ảnh với `c=0` và `c=60` [R35](#r35). Một kết quả hạng 1 và 3 được `1 + 1/3` hoặc `1/61 + 1/63`. Ghi Recall@K, Precision@K, số ứng viên trước/sau lọc và thời gian. Loại truy vấn lọc thuần. Chọn cấu hình trên dev trước khi mở đáp án eval. Phép này chỉ đo bộ xếp hạng. [§11.5](#ablation) kiểm riêng từng bước còn lại.

<a id="negative" name="negative"></a>

### 11.4 Kiểm thử đối chứng

| Phép thử | Giữ cố định và thay đổi | Kỳ vọng kiểm được |
|---|---|---|
| Order-swap · P1-01 | Hai chuỗi ở [4.9](#time-cases), D05 và D06. Lặp với E09/E10 trên hai chuỗi xe máy độc lập. Giữ chủ thể, từ và khoảng, đảo hành động. | Mỗi cặp cho ma trận 2 × 2. Hai ô cùng thứ tự phải khớp, hai ô ngược phải bị loại kể cả khi cosine bằng nhau. Đổi ID giữa hai hành động thì không xác nhận chuỗi. |
| Unanswerable · P1-02 | D09 trên mẫu A/B, S-N và S-R. Đổi riêng đề xuất. D10 thêm S-C. E17/E18 xóa rồi phục hồi kênh tốc độ cùng các trường dẫn xuất, dựng lại chỉ mục. | Không có kênh thì `[]` với `insufficient_evidence`. Có kênh đúng và đủ thì phải trả đúng đoạn. Thêm ca có kênh nhưng trái hành vi, kỳ vọng `no_match` khi mọi ứng viên đều bị bác bỏ. |
| Thiếu tham chiếu và mất dấu | D12 không rõ xe. Dùng REG-01 trên mẫu D. Chạy cặp cùng đầu cuối ở [§9.3](#fixtures) trên REG-01 và E11. | Cần hỏi lại ở D12. Đủ độ phủ và đúng hành động cho `supported`. Mất dấu giữa đoạn cho `unknown`. Không kéo dài hành vi qua khoảng trống. |
| Hai người · E19 | So hai người cùng qua với hai khung của một người, hai lần qua nối tiếp và hai khoảng chỉ chạm biên. | Chỉ cặp hai người có giao dương được giữ. Đảo thứ tự hai ID vẫn trả một đoạn. |
| Tái hiện thứ hạng | Đảo thứ tự nạp kho, tạo hai ứng viên hòa điểm rồi chạy lại D11 và một câu kết hợp. | Khóa trả về giữ nguyên. Không sinh điểm gộp giả cho D11. |

Đếm **trả nhầm** bằng số lượt âm trả ít nhất một kết quả sai / số lượt âm đã chấm. Với ma trận đảo, tính theo từng cặp câu–chuỗi âm. **Từ chối nhầm** là số lượt dương trả rỗng / số lượt dương đã chấm. Báo thêm số lượt dương tìm đúng, số trả sai dù không rỗng, số lý do sai và số ca chưa chấm. Hệ thống luôn trả rỗng trượt toàn bộ đối chứng dương. Các tỷ lệ mẫu số 0 đều là N/A. Chưa có kết quả đo trên bộ dữ liệu thật.

<a id="ablation" name="ablation"></a>

### 11.5 Thực nghiệm cô lập đóng góp · Ablation study

**Đơn vị so sánh** · Mỗi cặp dùng cùng phiên bản cảnh, câu, ngôn ngữ, mức hỗ trợ, K và đáp án. Lưu đầu ra trước khi mở đáp án. Các nhánh bỏ kiểm chứng chỉ dùng để chấm ngoại tuyến. Mọi nhánh đều giữ P1-03, khóa đa camera và ranh giới khuyến nghị Ego.

| Cặp thử | Thay đổi duy nhất | Giữ cố định và đo |
|---|---|---|
| RQ1 · Thêm ảnh | Chữ → cùng điểm chữ gộp thêm CLIP bằng RRF. Chạy riêng lượt tráo liên kết ảnh–cảnh để kiểm độ nhạy. | Cố định bản mô tả máy, ứng viên, bộ kiểm và cách xử lý hòa. Đo chênh lệch Recall@K, Precision@K, độ trễ. Tách CLIP chỉ dùng ảnh thành một mốc đối chiếu riêng. |
| RQ2 · Evidence Gate | Giữ mọi ứng viên đủ điều kiện cấu trúc → chỉ giữ ứng viên có đủ chứng cứ. Q1/Q4 đo hành động và thời lượng. [Hai bộ riêng](Phase-2.md#doi-chung-rq2) thử bỏ `before` với D05/D06 hoặc bỏ điều kiện Ego cho từng ca D09/D10. Tách khỏi 4N và tách kết quả giả lập. | Đóng băng danh sách lần xảy ra, ID vai, điểm và thứ tự **trước** kiểm. Mỗi nhánh gộp trùng rồi lấy K. Đếm trả nhầm, từ chối nhầm, đúng lượt dương, sai lý do và số bị loại do thiếu chứng cứ. |
| RQ3 · Caption faithfulness | Bản nháp VLM → cùng bản nháp chỉ giữ mệnh đề có căn cứ. | Sinh đúng một lần, tách mệnh đề trước khi lọc. Không đổi prompt, lấy mẫu hoặc viết lại câu giữa hai vế. Người chấm không thấy tên nhánh. So số khẳng định sai và chưa đủ căn cứ trên mỗi cảnh, cùng độ đủ sự kiện và DL20. |

**Cách chấm RQ3.** Với các mệnh đề đã gộp trùng, báo riêng số đúng, sai, chưa thể xác minh và chưa chấm. Mức bám sát bằng chứng bằng số đúng chia tổng ba nhóm đầu. Chỉ số này khác accuracy ở §11.3 vốn loại nhận xét chưa thể xác minh. Chưa chấm đủ thì hoãn điểm. Với hai đầu ra cùng cảnh, cả câu trống cũng vào mẫu số cảnh. Nếu câu trống, tỷ lệ trên mệnh đề là N/A, sự kiện và quan hệ bắt buộc bị bỏ sót vẫn tính vào mẫu số. Người rà mở lại nguồn độc lập, tuyệt đối không dùng phán quyết của bộ lọc làm đáp án.

**Báo cáo cặp.** Ghi cả hai số đếm, chênh lệch bật trừ tắt, số ca sửa đúng và số ca làm hỏng. Tỷ lệ báo chênh lệch theo điểm phần trăm. Khóa tiêu chí trước eval, báo riêng trường hợp không thể chạy và số cặp thực chấm. Tính theo §11.3, gộp theo cảnh gốc và họ câu khi xét độ bất định. Không đếm hai bản dịch, cửa sổ hoặc biến thể cùng cảnh thành mẫu độc lập.

**Điều kiện để trả lời từng câu.** Với RQ1, dùng Q1–Q3 để thử cách diễn đạt trên dev. Muốn kết luận trên câu mới, người giữ đáp án phải chuẩn bị trước các cách viết lại chưa dùng để chỉnh mô hình. Báo riêng phần bổ sung, giữ nguyên 36 lượt eval-0.4. Với RQ2, chỉ so khi có cùng danh sách ứng viên cấp sự kiện trước kiểm. Với RQ3, nếu hai nhánh chỉ có câu mẫu hoặc chưa đủ phiếu độc lập thì để mở. Mọi cặp dùng nhãn tay cần có cột ghi rõ mức hỗ trợ.

**Kiểm thử đã chạy trên dữ liệu giả lập** · [Biên bản và cách chạy lại](Nghien-cuu/07-thuc-nghiem.md). Trên hai câu Q1/Q4 tiếng Anh, kết quả đúng ở hạng 1 tăng từ 1/2 lên 2/2 khi giữ cố định hạng và bật kiểm bằng nhãn tay. Bỏ riêng `before` làm lọt 2/2 cặp đảo, khôi phục điều kiện thì lọt 0/2, hai cặp đúng vẫn qua. Trong S-C, đối chiếu lại tốc độ loại đúng hai khẳng định giảm tốc đã cũ khi mất nguồn hoặc có phản chứng, vẫn giữ trường hợp đúng. Đây là ba kiểm thử cơ chế. Chưa có ước lượng độc lập về mức cải thiện của mô hình trên ba nguồn thật.

<a id="paired-runs" name="paired-runs"></a>

#### 11.5.1 Phân biệt tác dụng của caption và kiểm chứng truy vấn

Đây là thiết kế cho lượt đo tiếp theo. Lưu riêng `experiment_id` và `query_id` để phân biệt cấu hình E0–E4 với câu E02–E19. [Các bản mô tả](#tracks) có cùng khóa cảnh.

| Cấu hình | Đầu vào xếp hạng | Kiểm chứng truy vấn trước K |
|---|---|---|
| E0 · đối chứng có nhãn | C0-A, TF-IDF | Bật |
| E1 / E2 · bản nháp | C1, chữ + ảnh | E1 tắt, E2 bật |
| E3 / E4 · sau rà | C2, chữ + ảnh | E3 tắt, E4 bật |

- **RQ2** so E1 với E2, rồi E3 với E4. Trong từng cặp, dùng lại toàn bộ danh sách ứng viên và điểm. Khi tắt kiểm chứng, trạng thái mệnh đề không được thay đổi thứ hạng hay lọc kết quả.
- **RQ3** chấm trực tiếp C1 và C2. So thêm E1 với E3 và E2 với E4 để đo ảnh hưởng của việc rà mô tả lên truy xuất. Giữ nguyên sự kiện máy trích, ảnh, câu hỏi, cách gộp và K. Chỉ tính lại nhánh chữ và điểm kết hợp. Nếu có C0-B, chấm riêng với cùng đáp án và dự toán thêm công chấm trước khi khóa tập.
- **RQ1** dùng thêm một lượt chỉ có điểm chữ, giữ C2 và bộ kiểm như E4. So E0 với E4 thay đổi cả nguồn nhãn lẫn cách xếp hạng nên không thể quy hiệu quả cho ảnh.

Với cùng đầu vào, prompt và phiên bản VLM, tạo C1 một lần rồi dùng lại giữa E1–E4. Chỉ mục C1 cách ly, chỉ dùng đối chứng ngoại tuyến. Loại khuyến nghị Ego và đáp án khỏi mọi chỉ mục. Không dùng C1 làm chứng cứ cho chính nó. Khi ẩn kênh hay đổi nguồn, tạo lại mọi đầu ra phụ thuộc, kể cả prompt, bản mô tả, vector và chỉ mục.

<a id="diagnostics" name="diagnostics"></a>

#### 11.5.2 Đo trả nhầm, độ phủ quyết định và công rà

Trước khi xem kết quả, người chấm khóa tập cặp **câu hỏi – lần xảy ra** theo [§10.2](#ch10). Với câu không xác định được lần xảy ra, dùng một cặp câu hỏi – cảnh và báo riêng. Khớp một–một, loại trùng. Phân biệt đáp án đã chấm là thiếu bằng chứng với cặp chưa chấm. Không lấy danh sách top K làm mẫu số.

| Chỉ số bổ sung | Cách tính và diễn giải |
|---|---|
| Tỷ lệ trả kết quả thiếu căn cứ (UAR@K) | Số cặp có đáp án độc lập là `unknown` hoặc `contradicted` nhưng được trả trong top K, chia cho toàn bộ cặp có hai loại đáp án đó. Báo riêng từng loại. [§11.4](#negative) vẫn đếm theo lượt hỏi. |
| Độ phủ quyết định (DC) | Số cặp hệ thống kết luận `supported` hoặc `contradicted` trước K chia tổng cặp đã chấm trong phạm vi cố định. Cặp chưa xét không được tính vào tử số. Nếu cấu hình không sinh phán quyết thì ghi N/A. |
| Chi phí theo clip | Tách thời gian nạp mô hình, thời gian xử lý trung bình mỗi clip, RAM/VRAM đỉnh và phút người rà mỗi clip. Ghi số khung thực nhận ở từng bước, thiết bị và việc dùng lại kết quả. |

Ví dụ minh họa với 10 cặp đã chấm, 4 cặp thiếu căn cứ hoặc bị bác bỏ và 1 trong 4 được trả. UAR@K = 1/4 = 25%. Nếu hệ thống kết luận được 7 trong 10 cặp, DC = 70%. Luôn từ chối có thể cho UAR@K bằng 0, nên đọc cùng Recall@K, DC và tỷ lệ từ chối nhầm. Mẫu số 0 ghi N/A. Các chỉ số này bổ sung cho năm chỉ số ở [§11.3](#metrics).

<a id="transfer" name="transfer"></a>

### 11.6 Kiểm tra khi đổi nguồn hoặc thiếu tín hiệu

**Đổi nguồn.** Nếu cả ba nguồn có mẫu đủ điều kiện, chọn trước một nguồn để dành. Chỉ chỉnh mô hình, prompt, bộ phân tích câu và ngưỡng trên dữ liệu phát triển của hai nguồn kia. Được kiểm tra kỹ thuật bộ đọc của nguồn để dành trên mẫu khác tập chấm. Khóa cấu hình trước khi đo. Dùng lại tập 12 + 1 ở §11.1, báo số cảnh từng nguồn, tách câu có cùng loại bằng chứng ở cả ba nguồn khỏi câu phụ thuộc kênh riêng. Nếu một nguồn bị chặn hoặc đã dùng để điều chỉnh, ghi rõ giới hạn. Không coi nguồn thiếu dữ liệu là một lần đánh giá thành công.

**Ẩn tín hiệu.** E18 có tốc độ ổn định đủ phủ khoảng xe máy dừng. E17 dùng cùng cảnh nhưng ẩn kênh và các trường dẫn xuất. Kỳ vọng lần lượt là `supported` và `unknown` khi không có nguồn thay thế. Phục hồi kênh phải tái hiện kết quả ban đầu. Thử thêm lệch đồng hồ và một ca tốc độ đủ nhưng trái điều kiện để phân biệt `unknown` với `contradicted`. Các lượt phục hồi, lệch giờ và phản chứng là chẩn đoán riêng, giữ nguyên 36 lượt eval-0.4.

**Xác định nơi gây lỗi.** Chạy câu Việt hoặc Anh nguyên văn trước. Nếu sai, thử lại với điều kiện, vai và toán tử do người độc lập diễn giải. Để kiểm tra khâu nhận diện, giữ nguyên điều kiện đã diễn giải rồi thay riêng sự kiện máy trích bằng sự kiện đã rà. Lần lượt đối chiếu để khoanh vùng lỗi hiểu câu, nhận diện hoặc truy xuất. Báo các lượt có hỗ trợ riêng. Mã câu eval chỉ dùng để tra kết quả, không dùng để chọn cách trả lời.

<a id="ch12" name="ch12"></a>

## Chương 12 – Proposed Architecture

### 12.1 Kiến trúc chuẩn của Team 4

[Mở sơ đồ tóm tắt để trình bày với mentor](../docs/team4-architecture.svg) · [Phân công theo tầng](task.md)

**Phạm vi sáu tuần kết thúc ở tầng 06.** Tầng 02 giữ từ điển và schema D1. Tầng 03 và 05 tạo hai PoC của D2. Tầng 06 nhận cả hai đầu ra, đối chiếu bằng chứng và lập báo cáo D3. Tầng 07 chỉ minh họa cách sử dụng về sau. [Lệnh tái hiện và kết quả phát triển](../poc/README.md) dùng CPU.

**Thiết kế Phase 2, 30/12/2026.** [ADR 0007](../docs/adr/0007-phase2-indexing.md) áp dụng cho [ngày 11–20](Phase-2.md#kien-truc). PoC 1 tạo mô tả khi lập chỉ mục. PoC 2 xếp hạng cục bộ, kiểm bằng chứng và gộp trước khi cắt Top K. Hai luồng dùng chung D1. Phân biệt kiến trúc đích dưới đây với [khả năng đã thử](T4-03.md#cv39).

```mermaid
flowchart TB
    B["01 · BDD100K MOT, CoVLA, Waymo E2E<br/>Sàng lọc 20–25 đoạn ứng viên"] --> GD["Google Drive giới hạn theo người"]
    B --> LD["Ổ cục bộ"]
    GD --> LC["Local Data Cache"]
    LD --> LC
    LC --> A["02 · Adapter, taxonomy, khóa D1 0.4<br/>Kiểm camera, khung và thời gian"]
    A --> SRC{"Có nhãn nguồn hợp lệ?"}
    SRC -->|Có| KEEP["Giữ phần đúng"]
    SRC -->|Thiếu| G["G053 YOLO26m R2 gợi ý hộp<br/>Thử ByteTrack khi có đồng hồ"]
    G --> CV["CVAT · Người ngoài cặp rà<br/>Hộp, ID, mất dấu, sự kiện"]
    KEEP --> MAP["Ghép nhãn với D1 0.4 theo khóa và mốc<br/>Tách gợi ý, bản sửa và phiên bản"]
    CV --> MAP
    MAP --> E["Sự kiện, trạng thái Ego và mốc nguồn<br/>Tách mức hỗ trợ"]
    A -->|Tín hiệu đồng bộ| E
    A --> CK{"Có C1 đúng khóa?"}
    CK -->|Có| C1["SQLite · C1 dự đoán"]
    CK -->|Chưa| F{"Đích được phép, Singapore<br/>Free Quota Only và đủ hạn mức?"}
    F -->|Có| V["Qwen4-35B-A3B API"]
    F -->|Chưa| Stop["Dừng gọi. Gemini Free Tier hoặc VLM local<br/>chỉ khi đủ điều kiện, lượt riêng"]
    V --> C1
    E --> C["03 · Kiểm từng ý theo vai, mốc và nguồn"]
    C1 --> C
    C --> C2["SQLite · C2 đã lọc và lý do"]
    C2 --> T["D2 · PoC 1 · Scene-to-Text<br/>Tách đề xuất Ego"]
    C2 --> I["04 · Chỉ mục C2, metadata, tách tập"]
    C1 -.-> RQ["C1 ngoại tuyến riêng cho RQ2"]
    A --> VEC["CLIP hoặc thử SigLIP 2 Base<br/>Vector NumPy gắn với khung"]
    VEC --> I
    Q["Câu hỏi vi/en"] --> P["05 · Parser có dấu và không dấu<br/>Phủ định, vai, thứ tự và thời lượng"]
    P --> R["TF-IDF và ảnh qua RRF<br/>So MiniLM riêng"]
    P -->|Mơ hồ| O["Hỏi lại"]
    I --> R
    R --> H["Kiểm điều kiện và thời gian<br/>Gộp trùng trước Top K"]
    E --> H
    H --> Y["D2 · PoC 2 · Text-to-Scene<br/>Đoạn, khung, lý do hoặc rỗng"]
    T --> UI["Streamlit và CLI cục bộ"]
    Y --> UI
    UI -.-> FG["Foxglove Replay tùy chọn"]
    T --> D3["06 · D3 theo nguồn<br/>Mệnh đề, sự kiện, thứ tự, Precision/Recall, tIoU<br/>Độ trễ, bộ nhớ, token và chi phí"]
    Y --> D3
    O --> D3
    RQ -.-> D3
    LC -.-> CLEAN["Nguồn sạch, hai người chấm riêng<br/>Không lộ nhãn đầu vào hay hạng"]
    CLEAN --> REF["Phiếu và qrels đã khóa"] --> D3
    CTRL["RQ2 riêng · D05/D06 và D09/D10<br/>Thật và giả lập tách khỏi 4N"] -.-> D3
    D3 -.-> U["07 · Mở rộng sau dự án"]
    classDef core fill:#382919,stroke:#ef9c44,color:#fff
    classDef out fill:#093b37,stroke:#34d1ba,color:#fff
    class C,H core
    class T,Y,D3 out
```

Hai bước màu cam kiểm từng ý trong C1 và từng điều kiện truy vấn. Cả hai dùng quan sát, chủ thể và mốc từ nguồn độc lập. Một đoạn có thể chứng minh người qua vạch nhưng chưa đủ để xác nhận Ego giảm tốc. Khi thiếu chứng cứ, giữ trạng thái chưa rõ.

| Tầng | Người phụ trách | Đường chạy CPU hiện có | Đích cần kiểm tiếp |
| --- | --- | --- | --- |
| 01 | T4-03 | Ba bộ giả lập tách khóa riêng. Chỉ Day 1 có ảnh | Tập con từ Drive hoặc ổ cục bộ, kiểm từng đích theo [ADR 0007](../docs/adr/0007-phase2-indexing.md#nguon) |
| 02 | T4-03, T4-01 | [ingest](../poc/ingest.py) đọc D1 0.4, từ điển, A/B 0.2, [Day 1](../poc/day01.py) và gói D1 cục bộ | Giải mã từng nguồn và kiểm sai số căn giờ |
| 03 | T4-01, T4-02 | [events](../poc/events.py) xét độ phủ, thứ tự cùng tác nhân và tốc độ. [scenarios](../poc/scenarios.py) phân nhóm trước khi tìm. [describe](../poc/describe.py) ghép câu và tách gợi ý | So C1 từ Qwen với C2 đã lọc. Rà [nhãn bán tự động](Phase-2.md#gan-nhan), đo độ phủ, phút công và mức hỗ trợ. |
| 04 | T4-03 | [storage](../poc/storage.py) tra mốc, ảnh Day 1, bản kê tách cảnh gốc. Parquet tùy chọn | SQLite tách C1 và C2, vector NumPy, phát lại có mốc và Foxglove tùy chọn |
| 05 | T4-02, T4-01 | [search](../poc/search.py) dùng TF-IDF, tùy chọn [CLIP và RRF](../poc/visual.py) trên Day 1. [gate](../poc/gate.py) kiểm trước khi lấy K. D11 lọc thuần | Mở rộng [parser vi/en](Phase-2.md#parser), thử RRF và giao diện Streamlit khi không gọi API |
| 06 | T4-01 đến T4-03 chấm theo cặp, người ngoài cặp rà nhãn, T4-04 phân xử | [review và evaluate](../poc/evaluation.py) tạo phiếu và báo cáo 13 lượt dev, 3 mô tả. Điểm tự động dùng đáp án kịch bản | [Chấm, đo tài nguyên, kiểm sai lệch và tái chạy](Phase-2.md#chuyen-tuan-5) trước khi đề xuất 36 lượt eval riêng |
| 07 tùy chọn | T4-03, T4-04 | `handoff` minh họa cấu trúc bàn giao, `training=[]` | Chỉ xuất cho mục đích đã duyệt. Huấn luyện nằm ngoài sáu tuần |

**Mô hình.** Dùng Qwen4-35B-A3B API làm VLM chính khi sinh C1. Ngân sách 0 đồng, dừng nếu chưa xác minh giới hạn hoặc hết quota. Tách lượt dự phòng Gemini Free Tier hoặc VLM local như [SmolVLM](#r44). Giữ mô tả theo mẫu và TF-IDF làm mốc CPU. So [MiniLM](#r41) trên cùng văn bản và thử [CLIP](#r43) theo khung. Nếu đủ tài nguyên thử thêm SigLIP 2 Base. Phân biệt bản tự động, bản dựa trên nhãn có sẵn và bản có người sửa.

<a id="storage" name="storage"></a>

#### 12.1.1 Lưu trữ và truy ngược

| Kho | Ghi và đọc | Quy tắc vận hành |
| --- | --- | --- |
| Vector | Dùng NumPy. Tách vector ảnh, câu theo encoder, revision, số chiều và ngôn ngữ. Giữ ánh xạ từ ID vector tới khóa đoạn, khung hoặc sự kiện. | Quét chính xác trước. Đo FAISS [R33](#r33) hoặc Qdrant [R34](#r34) khi quét thành nút thắt. Không cộng trực tiếp cosine khác không gian. |
| Metadata | SQLite lưu metadata, [C1 và C2](Phase-2.md#kiem-cache) riêng theo phiên bản. DuckDB và Parquet [R42](#r42) vẫn dùng cho bản trích tùy chọn. Bản tối thiểu có năm thành phần khóa, phiên bản schema, cờ giả lập, hai biên và chỉ số khung đại diện. | Lọc theo nguồn, phiên bản, camera và thời gian. Bảng sự kiện và nhãn nhóm tra qua khóa D1. Tệp hiện tại chỉ là bản trích metadata. |
| Evidence Store | Lưu vật liệu gốc được phép dùng và bảng tra từ `provenance.ref` tới clip, camera, ID khung, timestamp, tín hiệu và sai số đồng bộ. | Với mẫu giả lập, tra lại timeline và nguồn tốc độ trong JSON. Không có video thì báo `timeline_only`. Thiếu chứng cứ thật thì ghi rõ lý do và hạ kết luận liên quan xuống `unknown`. |

Dùng cùng bộ khóa `(dataset_id, dataset_version, scene_id, sensor_id, segment_id)` ở cả ba kho. Khi đổi bản nguồn, cách chuẩn hóa, encoder hoặc câu đã duyệt, dựng bản chỉ mục mới và kiểm khóa trước khi chuyển lượt. Giữ phiếu chấm, đề xuất và đáp án tách khỏi chỉ mục. [Hướng dẫn thực hành](T4-03.md#cv27).

<a id="consumers" name="consumers"></a>

#### 12.1.2 Tầng 06 · Đánh giá và xác nhận

T4-03 khóa phiên bản và tách theo cảnh gốc. T4-02 lưu câu, tham số, ứng viên và kết quả thô trước khi mở đáp án. Các cặp ở [Phase 2](Phase-2.md#phan-cap) chấm riêng theo [§11.2](#ch11). Ghi lỗi theo nguồn, nhóm và mức thiếu chứng cứ. T4-04 báo cả tử số, mẫu số, số chưa chấm, ca bị loại và giới hạn. Tách kết quả mô tả khỏi ý kiến về khuyến nghị Ego. Tách chất lượng theo nguồn và mức hỗ trợ. Ghi thêm thời gian, RAM, VRAM nếu có, lượt gọi, lượt dùng lại, token và chi phí đã xác minh. Phát lại từ cache không thay cho chạy mới từ ảnh.

Bản chạy phát triển dùng [đáp án riêng](../poc/dev_reference.json) để kiểm hồi quy các trường có cấu trúc. Phiếu thủ công hiện để trống. Bản này chưa đo chất lượng câu chữ, chưa có nhãn độc lập và chưa đủ điều kiện báo điểm trên tập eval.

#### 12.1.3 Tầng 07 · Đầu ra dùng tiếp trong tương lai

- **Tuyển dữ liệu huấn luyện** · T4-03 xuất danh sách khóa và mốc, phiên bản, nguồn, nhãn đã duyệt và trạng thái quyền theo đích dùng. T4-04 loại trùng cảnh gốc, kiểm rò rỉ split và xác nhận chất lượng. Không lấy hạng tìm kiếm làm nhãn đúng. Hai bộ thử chỉ dùng phát triển nên `training=[]` và `reason=synthetic_development_only`.
- **Kiểm thử và đánh giá** · `testing` có khóa, cửa sổ, khung xem và nhóm kịch bản. Khi đo chính thức, giữ thêm phiên bản bộ câu, cấu hình, dấu vết kiểm tra, kết quả thô và số mẫu theo nguồn. Chỉ ghép phiếu độc lập sau khi khóa kết quả. Bản kê phát triển chưa phải benchmark độc lập.

Hai đích này mô tả cách sử dụng kết quả. Nhóm 4 duy trì đường chạy CPU cục bộ cho hai PoC. Chỉ gọi API mô hình khi cần sinh C1 mới và đủ điều kiện. Hai PoC không phụ thuộc dịch vụ huấn luyện hoặc tích hợp liên nhóm.

<a id="mapping" name="mapping"></a>


Dữ liệu sai hợp đồng dừng ở `ingest` với đường dẫn trường và lý do. Câu mơ hồ dừng ở `search` để hỏi lại. Nhánh từ chối ở sơ đồ chỉ áp dụng sau khi xét hết các ứng viên. Mỗi lần chạy giữ phiên bản nguồn, cấu hình, mã câu, số đoạn qua từng bước và thời gian. Xây lại chỉ mục nếu đổi nội dung quan sát, chuẩn hóa, encoder hoặc quy tắc lọc.

**Xem lại cục bộ trong Team 4.** T4-03 dùng manifest nội bộ để tra đúng phiên bản, cảnh và camera. Hai lệnh `describe` và `search` in JSON ra màn hình. Khi lưu kết quả, dùng đường dẫn mới cho mỗi lượt. T4-01 kiểm câu mô tả theo từng mốc. T4-02 kiểm hạng và lý do từ chối. T4-04 đối chiếu phiếu sau khi khóa kết quả.

- Khi có hình ảnh được phép xem, CLI chỉ tới tệp cục bộ, khung đại diện và khoảng `[start_us, end_us)` để người rà mở lại. Chỉ trích ảnh nếu quyền sử dụng cho phép.
- Với mẫu JSON tự dựng không kèm ảnh, CLI hiển thị dòng thời gian, ID sự kiện và nguồn giả lập. Nếu thiếu tệp của một cảnh thật, báo rõ phần chưa xem lại được.
- Với mọi kết quả tìm, xuất `results`, `reason_code`, `scope`, `candidates_considered` và `candidate_checks` theo [§10.3](#gate). Khi rỗng thì `results=[]`. Không đưa đáp án vào kết quả. Phần xuất để xem lại nằm ngoài [schema bản ghi cảnh](#schema).

Nhóm 4 phụ trách cả hai luồng theo [DL17](#dl17). Phase 2 dự kiến hiển thị hai kết quả trong Streamlit sau khi khóa hạng, dùng CLI để tái hiện và tùy chọn Foxglove Replay để kiểm mốc. Xem [cách tách chế độ xem](Phase-2.md#review).

### 12.2 Ánh xạ mô hình và trường dữ liệu

Trong bảng, `obs` là `observation`. Schema 0.4 chưa có trường điểm tin cậy chung. Nếu detector trả điểm, lưu điểm thô cùng revision trong nhật ký nguồn do `provenance.ref` trỏ tới. Không chuyển điểm đó thành độ tin cậy của cả câu. Ba trạng thái `supported`, `contradicted`, `unknown` thuộc từng mệnh đề.

| Trường JSON tại [9.2](#schema) | Module và nguồn theo [7.1](#ch07) | Kiểm tra độ tin cậy và xử lý khi thiếu |
|---|---|---|
| `schema_version`, `dataset_id`, `dataset_version`, `is_synthetic` | `ingest` đọc manifest | Đối chiếu phiên bản và nguồn giả lập. Sai thì dừng. |
| `scene_id`, `sensor_id`, `segment_id`, `start_us`, `end_us` | `ingest` chuẩn hóa ID và đồng hồ | Kiểm chỉ số, nguồn và khoảng nửa mở. Không nối nguồn chưa căn giờ. |
| `frames[].frame_idx`, `frame_id`, `timestamp_us`, `representative_frame_idx` | `ingest` lập bảng tra và `search` mở lại khung | Kiểm P1-03. Từ chối khóa trùng trong bảng gốc, thiếu camera hoặc mốc ngoài đoạn. |
| `scenario_groups`, `challenge_reasons` | `events` tổng hợp phiếu và quan hệ theo 8.2 | Rà từng lý do và loại quan hệ lặp. Để danh sách rỗng khi chưa kết luận. |
| `rare_tag.code`, `cohort`, `positive`, `eligible`, `threshold` | `events` tra thống kê tham chiếu có phiên bản | Thiếu mẫu số, không đủ điều kiện hoặc chưa rõ lần xảy ra thì `null`. |
| `obs.objects[].agent_id`, `label` | `events` đọc nhãn. Khi tạo pre-label, G053 YOLO26m R2 gợi ý hộp, thử ByteTrack và rà trong CVAT. | Điểm hộp chỉ để rà. Giữ biển báo ở tệp phụ. Vạch đã xác nhận dùng `traffic_control` với nhãn `crosswalk`. Khi mơ hồ, tách tracklet và không chứng minh cùng ID. |
| `obs.event_intervals`, `event_id`, `label`, `actor_id`, `target_id` | `events` dùng luật Ch 4 và mốc đã duyệt | Một tác nhân cho hành động đơn, đích `null`. Chỉ ghi nhận nhãn có căn cứ. |
| `obs.agent_interaction` và các vai cùng cấu trúc | `events` đối chiếu hai ID, làn và thời gian | Sai hướng hoặc mất dấu thì không khẳng định quan hệ. |
| `obs.traffic_conditions`, `obs.traffic_control` | `events` đọc nhãn thời tiết, vùng xe, vạch và hướng đèn | Hai vai của điều kiện chung đều `null`. Đèn chưa rõ hướng không chứng minh áp dụng cho Ego. |
| `start_us`, `end_us`, `start_bounds_us`, `end_bounds_us` của sự kiện | `events` giữ mốc nguồn, `gate` xét từng cặp | Để biên chưa chắc chắn bằng `null`, giữ cặp chặn khi biết. Không dùng thời gian phát lại thay thế. |
| `tracklet_ids`, `observed_intervals`, `gap_intervals` của từng fact | `ingest` kiểm khóa và biên, `events` nối chuỗi, `gate` kiểm độ phủ | Từ chối dữ liệu chồng lấp trái quy tắc. Khoảng trống hợp lệ giao W khiến phép kiểm liên tục của REG-01/E11 là `unknown`. |
| `obs.ego.event_id`, `ego_motion_available`, `ego_behavior`, `start_us`, `end_us` | `events` tra nguồn tốc độ, căn tín hiệu và tính lại hành vi. `gate` kiểm P1-02 | Chưa có kênh phù hợp thì cờ sai, hành vi và biên `null`. Không suy tốc độ từ lời đề xuất. |
| `evidence_status`, `provenance.source_type`, `ref`, `frame_indices` | `ingest` và `events` ghi nguồn, `gate` truy ngược | `manual`, `source_annotation`, `model`, `rule` hay `telemetry` phải mở lại được. `missing` ghi lý do. Không khẳng định khi thiếu bằng chứng. |
| `obs.observation_text` | `describe` ghép mẫu hoặc rà câu VLM. `index` dùng TF-IDF, so với MiniLM và vector ảnh riêng | Dựng lại từ mệnh đề đã xác nhận. Không có câu thì dùng lọc có cấu trúc, chặn đề xuất và đáp án. |
| `recommended_ego_action.action`, `condition`, `reason_event_ids`, `review_status` | `describe` tạo đề xuất riêng, người duyệt đối chiếu | Thiếu ID căn cứ thì `null`. Đủ căn cứ thì `pending` cho đến khi được duyệt. Không cấp cho `index` hay `gate`. |

<a id="budget" name="budget"></a>

### 12.3 Ước lượng tài nguyên

**Đã ghi nhận tại [V05a](#v05a).** Một máy i5-8250U, RAM 15,9 GiB, ổ D trống khoảng 76,1 GiB tại lần kiểm tra, PyTorch CPU. Tại mốc đó có đối chứng TF-IDF Ngày 1 và một lượt kiến trúc detector với đầu vào trống. Sau đó đã chạy MiniLM trên hai mô tả giả lập, CLIP và SmolVLM trên ảnh Day 1. Chưa đo thông lượng hai PoC. Chưa có thông tin GPU nhóm.

**Quy mô Phase 2.** BG60 dùng [số đo BG59](Phase-2.md#du-toan-bg64) để xét 6–10 đoạn và một clip chính. Đo riêng thời gian tạo C1 và ba lượt đọc cache. Dành hạn mức chạy lại từ ảnh cho BG79. Hai cấu hình 12 và 60 đoạn dưới đây chỉ minh họa cách ước lượng dung lượng.

**Ví dụ ước lượng.** Giả sử mỗi đoạn 4 s, một camera, video nén 4 Mbit/s, lấy 4 khung mỗi đoạn để xem nhanh. Nếu cần kiểm chuyển tiếp, phải đọc thêm khung gốc. Giả sử chỉ mục có một vector văn bản float32 mỗi đoạn khi bật MiniLM [R41](#r41).

| Hạng mục | Profile CPU-only hiện có | Profile GPU tùy chọn [TBD – cần verify] |
|---|---|---|
| Quy mô thử | 12 đoạn → 48 khung. Chạy tuần tự, chỉ nạp một đoạn. Có thể bắt đầu bằng ba cảnh và nguồn tốc độ nhúng ở §9.3. | Chỉ sau khi qua thử nghiệm một đoạn, tăng tới 60 đoạn → 240 khung cho so sánh mô hình. |
| Video và thời gian tải lý tưởng | `12 × 4 × 4 / 8 = 24` MB. Với đường truyền giả định 10 Mbit/s mất 19,2 s. | 120 MB, khoảng 96 s ở cùng tốc độ. Chưa gồm hàng đợi, gói tối thiểu, giải nén hay checkpoint. |
| RAM đầu vào | 4 ảnh RGB uint8 224 × 224 khoảng 0,57 MiB. TF-IDF đo tổng byte các mảng dữ liệu, chỉ số và con trỏ hàng. | 4 ảnh RGB uint8 384 × 384 khoảng 1,69 MiB trên máy chủ. Processor VLM có thể đổi kích thước và số khung. |
| Vector dense nếu bật | `12 × 384 × 4 = 18 432` byte cho phần tử vector. | `60 × 384 × 4 = 92 160` byte. Vector ảnh tính riêng theo số khung nhân số chiều thực của checkpoint nhân byte mỗi phần tử. |
| Bộ nhớ đỉnh | Không cần VRAM rời cho đường cơ sở. Đo RAM tiến trình gồm giải mã, Python, chỉ mục và trọng số nếu có. | Cần đủ VRAM cho trọng số sử dụng, bộ nhớ trung gian, cache sinh và runtime. Ghi dtype, lô, số khung, token, RAM và VRAM đỉnh. Tất cả còn [TBD – cần verify]. |
| Thời gian xử lý | Ước lượng `T_load + 12 × T_segment + Q × T_query`. Tách thời gian người gán nhãn. | Ước lượng `T_load + 60 × T_segment + Q × T_query` khi chạy tuần tự. Tính thêm thời gian xếp lịch và chuyển dữ liệu. |

`Q` là số lượt hỏi. Đo riêng nạp lần đầu, sau đó lặp ba lượt trên cùng đoạn để lấy trung vị và biên dao động. Với GPU, đợi thiết bị hoàn tất trước khi dừng đồng hồ. Kiểm lại ổ trống, kích thước tải lẫn bản giải nén và dung lượng được cấp trước khi tải. Nếu vượt ngân sách, thu hẹp số đoạn theo [mốc tài nguyên](#limits) và hoãn so sánh mô hình lớn. Giữ các mốc cần cho chứng cứ. Không lấy kích thước ảnh hay vector làm dự báo tổng RAM hoặc VRAM.

<a id="ch13" name="ch13"></a>

## Chương 13 – PoC Implementation Plan

<a id="startup" name="startup"></a>

### 13.1 Khởi động Python đầu Tuần 3

**Kiểm tra Git tại gốc repo trong PowerShell.** Ghi nhánh, mã commit và trạng thái làm việc khi chạy. [T4-03](T4-03.md#cv39) có lệnh thử cả hai luồng và xuất metadata.

```powershell
$design = 'Scene Intelligence & Retrieval/Team4_Research_and_Technical_Design.md'
git branch --show-current
git rev-parse HEAD
git status --short --branch
git ls-files -- "$design"
if (-not (Test-Path -LiteralPath $design -PathType Leaf)) { throw "Missing design document" }
python -B -c "import sys, importlib.metadata as m; print(sys.version, m.version('jsonschema'))"
```

Nếu `git ls-files` không in đường dẫn thì Git chưa theo dõi tệp. Dùng Python 3.10 và `jsonschema==4.26.0` cho lệnh kiểm dưới đây. Nếu môi trường ảo chưa có thư viện, cài bằng `python -m pip install jsonschema==4.26.0` trong môi trường đó. Cấu hình đối chiếu Ngày 1 có thêm `numpy==2.2.6` và `scikit-learn==1.7.2`, dùng Python 3.10.0.

**Kiểm mẫu nhúng tại chỗ.** Lệnh chỉ đọc năm khối JSON của [Chương 9](#ch09), gồm bốn khối đầu (schema `0.4` và ba cảnh) cùng khối telemetry `sim-speed-01`. Phép thử D10 dùng riêng S-C và tính lại từ tốc độ thô. Có thể chạy phép kiểm riêng này để đối chiếu CLI.

```powershell
@'
from pathlib import Path
from jsonschema import Draft202012Validator
import copy, json, math, re

if not __debug__:
    raise RuntimeError("Run Python without optimization")
p = Path("Scene Intelligence & Retrieval/Team4_Research_and_Technical_Design.md")
s = p.read_text(encoding="utf-8").split('id="ch09" name=', 1)[1].split('id="ch10" name=', 1)[0]
fence = chr(96) * 3
blocks = re.findall(fence + r"json\n(.*?)\n" + fence, s, re.S)
assert len(blocks) == 5
schema, normal, rare, scene, signal = map(json.loads, blocks)
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
rows = [normal, rare, scene]
assert schema["properties"]["schema_version"]["const"] == "0.4"
assert [r["scene_id"] for r in rows] == ["S-N", "S-R", "S-C"]
for row in rows:
    validator.validate(row)

obs = scene["observation"]
ego = obs["ego"]
proof = ego["provenance"]
times = {f["frame_idx"]: f["timestamp_us"] for f in scene["frames"]}
crossing = next(f for f in obs["event_intervals"] if f["label"] == "crossing_on_crosswalk")
a, b = ego["start_us"], ego["end_us"]
assert ego["ego_motion_available"] and proof["source_type"] == "telemetry"
assert ego["evidence_status"] == crossing["evidence_status"] == "supported"
assert any(o["agent_id"] == crossing["actor_id"] and o["label"] == "pedestrian"
           and o["evidence_status"] == "supported" for o in obs["objects"])
assert proof["frame_indices"] == [2, 3] and a <= crossing["start_us"] < b
assert (a, b, crossing["start_us"]) == (2000000, 4000000, 2000000)
assert all(type(t) is int for t in (a, b, crossing["start_us"], *times, *times.values(), *proof["frame_indices"]))

def d10(source):
    unknown = ([], "insufficient_evidence")
    if not source or source.get("source_id") != proof["ref"] or source.get("unit") != "m/s":
        return unknown
    if any(source.get(k) != scene[k] for k in ("dataset_id", "dataset_version", "scene_id")):
        return unknown
    samples = source.get("samples", [])
    if len(samples) != 5:
        return unknown
    for i, sample in enumerate(samples):
        idx, t, v = (sample.get(k) for k in ("sample_idx", "timestamp_us", "speed_mps"))
        if type(idx) is not int or idx != i or type(t) is not int or t != i * 1000000:
            return unknown
        if type(v) not in (int, float) or not math.isfinite(v) or v < 0:
            return unknown
    speeds = {x["timestamp_us"]: x["speed_mps"] for x in samples}
    ticks = [times[i] for i in proof["frame_indices"]] + [b]
    if ticks != [a, a + 1000000, a + 2000000] or any(t not in speeds for t in ticks):
        return unknown
    values = [speeds[t] for t in ticks]
    start, end = values[0], values[-1]
    if end < start and start - end >= 1 and all(x > y for x, y in zip(values, values[1:])):
        return [scene["scene_id"]], "ok"
    if len(set(values)) == 1:
        return [], "no_match"
    return unknown

assert signal["source_id"] == "sim-speed-01"
assert [x["speed_mps"] for x in signal["samples"]] == [8, 8, 8, 6, 4]
flat = copy.deepcopy(signal)
for sample in flat["samples"]:
    sample["speed_mps"] = 8
assert d10(signal) == (["S-C"], "ok")
assert d10(None) == ([], "insufficient_evidence")
assert d10(flat) == ([], "no_match")
print("PASS 0.4", [r["scene_id"] for r in rows], signal["source_id"], "D10 3/3")
'@ | python -B -
```

Kỳ vọng `PASS 0.4 ['S-N', 'S-R', 'S-C'] sim-speed-01 D10 3/3`. Hàm nhỏ trên chỉ so `results` theo mã cảnh và `reason_code` của ba ca. CLI phải xuất đủ năm trường phản hồi tại [§10.3](#gate) và thực thi toàn bộ kiểm tra tầng đọc.

**Nghiệm thu sau commit, hiện còn chờ.** T4-03 ghi nhánh và mã commit bàn giao thực tế thay cho `<commit-v1.0>`. Một thành viên khác dùng clone sạch của nhánh đó, chạy lại khối kiểm Git và đối chiếu các lệnh sau. HEAD phải trùng mã đã ghi, đường dẫn phải có trong Git, trạng thái phải sạch. Sau đó chạy lại khối Python trên, lưu mã commit, phiên bản Python và kết quả vào biên bản cho câu 5–8.

```powershell
git rev-parse --verify "<commit-v1.0>^{commit}"
git rev-parse HEAD
git ls-files --error-unmatch -- "$design"
git status --porcelain
```

Ba ca D10 và kiểm schema không thay thế kiểm hồi quy P1, xác nhận nguồn thật hay kiểm thử hai PoC. Các phép thử trên v0.3 là lịch sử và không được tính là nghiệm thu schema 0.4.

**Cây mã CPU hiện tại.** Chạy từ gốc repo. Chỉ cài DuckDB cho bước xuất Parquet. Dữ liệu thật, nhật ký chứa nội dung hạn chế và đáp án độc lập phải lưu theo quyền được cấp.

```text
<repo>/
  Scene Intelligence & Retrieval/
    Team4_Research_and_Technical_Design.md
  poc/
    __init__.py
    __main__.py            # CLI
    ingest.py              # manifest, schema, khóa, thời gian
    events.py              # ID, khoảng, tín hiệu
    scenarios.py           # bốn nhóm cảnh, đề xuất có điều kiện
    day01.py               # tám ảnh giả lập có khóa riêng
    visual.py              # CLIP ONNX tùy chọn và RRF
    describe.py            # mô tả và đề xuất
    storage.py             # mở lại mốc, metadata DuckDB/Parquet tùy chọn
    search.py              # nhận dạng câu, TF-IDF, gộp và xếp hạng
    gate.py                # chứng cứ và lý do từ chối
    development.py         # phạm vi 13 lượt và phiếu trống
    dev_reference.json     # đáp án kịch bản dùng sau truy xuất
    evaluation.py          # kiểm phiếu, tính năm chỉ số
  Scene Intelligence & Retrieval/T4-04/check_integrity_and_metrics.py
  tests/
    test_architecture.py   # ánh xạ D1, tín hiệu, truy xuất, phát lại, xuất dữ liệu
    test_pipeline.py       # nhóm cảnh, gộp hạng, tách tập và đánh giá
```

**Lệnh cho mẫu giả lập.** [Hướng dẫn chạy và đọc D3](../poc/README.md) có thêm cách nạp gói D1, chạy CLIP [R43](#r43) và ghi phiếu thủ công. `--fixture chapter9` đọc đúng năm khối ở Chương 9. `--fixture worksheet` chuyển mẫu nghiên cứu A/B 0.2. Dùng `--lang vi` hoặc `--lang en`. Chạy tìm kiếm cần scikit-learn theo phiên bản ở đầu mục. Dùng `--hide-speed` để thử thiếu nguồn trên S-C. Giá trị quan sát được tính lại từ tín hiệu khi tạo câu và khi kiểm chứng.

```powershell
python -B -m unittest discover -s tests
python -B -m poc validate --fixture chapter9
python -B -m poc describe --fixture chapter9 --scene S-C
python -B -m poc search --fixture chapter9 --query "Chỉ lấy cảnh hiếm có người lộ ra rồi qua vạch." --top-k 3
python -B -m poc search --fixture worksheet --query Q4
python -B -m poc search --fixture chapter9 --query D10 --hide-speed
python -B -m poc replay --scene S-R
python -B -m poc registry
python -B -m poc splits
python -B -m poc evaluate --top-k 3
python -B -m poc handoff --fixture chapter9
```

Cuối ngày đầu, kiểm ba bản ghi, nguồn tín hiệu và ca âm P1-03. Cuối ngày thứ hai, theo [mốc chuyển sang code](T4-04.md#ngay-10), so mô tả S-C với hai quan hệ, hành vi Ego và khuyến nghị riêng. Câu tìm ca hiếm chỉ trả S-R. Từ JSON kết quả, T4-04 tra lại trên CLI mốc `front/f02` ở giây 2, r1, r2 và cohort trong mẫu tự dựng. K bằng 3 vẫn chỉ có một đáp án. Lưu đầu ra và sai khác theo lần chạy, không ghi đè mẫu gốc.

### 13.2 Backlog P1 cho Tuần 3

Đã có [ca hồi quy trên dữ liệu giả lập](../tests/test_architecture.py). Các ô bên dưới theo dõi việc rà đầy đủ trên bản bàn giao, bao gồm các tình huống chưa có trong CLI. Duy trì `run_demo.py` làm đối chứng lịch sử.

- [ ] **P1-03 · T4-03** viết `ingest`, T4-04 rà. Dùng `type(x) is int` với từng chỉ số và thời gian, kể cả biên lồng nhau và các mẫu tốc độ. Kiểm khoảng quan sát, khoảng mất dấu và đích đèn theo §9.1. Chặn bool, float, thiếu camera, trùng khóa cùng camera, mốc ngoài khoảng và ID không tra được. Chấp nhận hai camera đã khai báo cùng `frame_idx`.
- [ ] **P1-01 · T4-01 + T4-02** viết `events` và `gate`, T4-03 rà. D05/D06 phải chọn hai chuỗi ngược nhau khi điểm từ vựng bằng nhau. Kiểm người khác ID, chạm biên và mất dấu ở mẫu D. Kiểm REG-01/E11 trên hai bản cùng đầu cuối.
- [ ] **P1-02 · T4-02 + T4-03** kiểm `gate` trước khi lấy top K, T4-01 rà. Câu đầy đủ trong [T4-04.md](T4-04.md) (bảng ví dụ phía trên mục `#phieu`, dòng 274) trên mẫu A/B phải trả `[]` với lý do thiếu tín hiệu. Đổi riêng đề xuất không đổi điểm hay kết quả. Thêm S-C thì tìm đúng khi có chứng cứ. Kiểm riêng ba lượt D10 của §9.3 và từng lý do trong `candidate_checks`.
- [ ] **Hồi quy · T4-04** đối chiếu Q01–Q05 và hai lượt ở [bảng gốc](T4-02/Day01/research_notes.md), đối chiếu riêng Q1–Q5 trên mẫu A/B/D. T4-02 kiểm hòa điểm, lọc thuần, gộp cửa sổ và trả thiếu K. Ghi phiên bản, khác biệt, lý do và người rà.

<a id="limits" name="limits"></a>

### 13.3 Roadmap Tuần 3–6 và rủi ro

**Ba quyết định trước khi mở rộng thử nghiệm**

| Mốc | Chủ trì và quyết định | Khi chưa đủ điều kiện |
|---|---|---|
| Tuần 3 ngày 1–2 · [V03](#v03) | T4-03 ghi từng gói BDD100K, CoVLA, Waymo E2E, phạm vi quyền, phiên bản, split, một mẫu mở lại và sai số thời gian. | Tách nguồn chưa có quyền. Thử cơ chế bằng ảnh tự dựng và ghi thiếu độ phủ từng nguồn. Rà lại cuối Tuần 3. Chỉ đóng V03 khi cả ba nguồn có quyền, mẫu mở được và bộ chuyển đã chạy. |
| Ngày 3 và cuối Tuần 3 · [V05a](#v05a) | Ngày 3, T4-02 cùng T4-03 thử một clip để chọn cấu hình vừa máy. Cuối tuần 3 đo lần đầu và ba lượt lặp local. Với Qwen API, tách lần tạo C1 khỏi ba lần đọc cache. Ghi token, RAM đỉnh, thời gian và khung thực nhận. T4-01 kiểm đầu ra. | Không chờ GPU. Giảm số cảnh, chạy mô hình lần lượt, giữ mốc quyết định. Ghi rõ thí nghiệm chưa chạy được và lý do. |
| Trước khi khóa Tuần 5 · [V08](#v08) | Lead chọn K = 3, thêm K = 1 và tIoU ≥ 0,5 khi rõ biên. T4-04 trình mentor phương án, rà ngưỡng chất lượng, số cảnh và ngân sách chấm sau hai cảnh thử. | Nếu chưa chốt, báo số đếm thăm dò. Không chọn ngưỡng bằng kết quả eval hoặc tuyên bố đạt nghiệm thu. |

**Kế hoạch sáu tuần [R1](#r1) [R2](#r2).** Từ Tuần 3 đến Tuần 6, Team 4 tự chuẩn bị đầu vào, tích hợp hai luồng, hiển thị và kiểm tra kết quả theo [DL17](#dl17). Mỗi mốc có một thành viên khác trong nhóm mở lại đầu ra. Mentor rà tiêu chí nghiệm thu.

| Hạn | Phụ trách và khối | Đầu vào → sản phẩm cần mở lại | Người kiểm |
|---|---|---|---|
| [Ngày 11–12](Phase-2.md#ngay-11) | Bình bắt đầu tuyển 20–25 đoạn. Chi thử R2 và CVAT. Bình và Chiến thử SQLite và giao diện trên giả lập. Học kiểm đích, Singapore và Free Quota Only | Hai cảnh dev mới. Chi và Bình chấm dev-1, Bình và Chiến chấm dev-2. Khóa bốn quan sát, lưu hạng kín và khóa bốn phiếu trước 14:00 ngày 12. Học đối chiếu, phân xử và tính điểm trong khung 14:00–16:00. Giao [BG48](Phase-2.md#ngay-12) lúc 16:00 với baseline hoặc lý do hoãn | Học |
| [Ngày 13–15](Phase-2.md#ngay-13) | Bình chốt số ứng viên, thử CVAT → D1 và ghép tốc độ với Chiến. Chi thử Qwen. Chiến kiểm giao diện mẫu, parser, CLIP và MiniLM | Ba nguồn, [ba phép kiểm](Phase-2.md#tich-hop), hai đối chứng RQ2. Dự toán riêng thời gian máy và phút rà trước khi chọn N. Tách giả lập khi thiếu tín hiệu | Học |
| [Ngày 16–18](Phase-2.md#ngay-16) | Bình chạy kín 14:00–15:00 ngày 16. Người ngoài cặp rà nhãn 15:00–16:15. Bình khóa bản D1 và giữ mã. Ba cặp chấm truy xuất, Chi và Chiến chấm mù RQ3 | Kho 6–10 đoạn tách C1 và C2, có điểm ảnh, hai phán xét mỗi cặp ý định–đoạn. Hai phiếu mù chỉ so C1 và C2 trên một clip riêng cho RQ3. Khóa đủ hai phiếu trước giải mã. H1 dùng bảng [BG50](Phase-2.md#ngay-13) hoặc lượt bổ sung riêng. Đo thời gian và công sửa | Học |
| [Ngày 19–20](Phase-2.md#ngay-19) | Chi rà 16 mục CLI, Chiến chạy hai bộ hồi quy, Bình thử Streamlit và tái chạy từ ảnh | Tách giả lập và chấm thật. Bảng đối chứng §11.5, D3 theo nguồn, token và chi phí, giới hạn và dự toán. [Xét điều kiện chuyển tuần 5](Phase-2.md#chuyen-tuan-5) | Học |
| Tuần 5, trước khi chạy eval | T4-03 đóng gói, T4-04 quản lý đáp án, T4-02 khóa cấu hình | Manifest, họ câu và phiếu → hai luồng tích hợp nội bộ, tập tách không trùng, test P1 và tính tay metric | T4-01 |
| Cuối Tuần 5 | T4-01 + T4-02 chạy hai PoC, T4-03 ghi tài nguyên | Tập đã khóa → kết quả 36 lượt eval (32 thông thường, 4 can thiệp), REG-01 báo riêng, mô tả, số đo và danh sách chưa chấm | T4-04 |
| Tuần 6 | T4-02 demo tìm ca hiếm, T4-01 demo CoVLA-style, T4-03 tái chạy, T4-04 tổng hợp | Lần chạy đã lưu → hai demo trên máy Team 4, JSON và bằng chứng xem lại cục bộ, bộ câu, báo cáo retrieval và chất lượng mô tả kèm ví dụ lỗi, giới hạn nguồn | Cả nhóm rà, trình mentor |

| Rủi ro và dấu hiệu | Phụ trách | Phương án dự phòng | Hạn thử lại |
|---|---|---|---|
| Truy cập bị từ chối hoặc chưa rõ quyền chia sẻ | T4-03 | Không lấy hoặc phát tán mẫu, chạy dữ liệu tự dựng và ghi nguồn bị thiếu. | Cuối Tuần 3, rà lại Tuần 4 |
| Không mở được tệp cục bộ hoặc mốc phát lại sai | T4-03 | Kiểm lại đường dẫn, phiên bản, camera và mốc trong manifest. Nếu chưa khôi phục được, ghi phần chưa kiểm chứng và trình diễn riêng dòng thời gian giả lập. | Giữa Tuần 4 và trước demo Tuần 6 |
| Tải chậm, shard quá lớn, thiếu chỗ giải nén | T4-03 | Đo tốc độ, xin gói nhỏ được phép, đọc lần lượt, ưu tiên metadata. | Ngày 2 Tuần 3 và trước mỗi lần tải |
| Hết RAM/VRAM, không có máy GPU | T4-02 | Dừng thử mô hình lớn. Chạy tuần tự trên CPU theo V05a. Nếu chỉ còn mẫu câu và TF-IDF, đánh dấu thiếu phần thử từ ảnh. | Giữa Tuần 4 |
| Đổi ID, camera lệch hoặc mất dấu | T4-01 | Tách tracklet, lấy thêm khung nếu có quyền, giữ phần không đủ bằng chứng ở `unknown`. | Trước chấm tay Tuần 4 |
| Mô tả bịa hành vi Ego hoặc gán hiếm thiếu mẫu số | T4-01 + T4-04 | Chuyển mẫu câu, kiểm lý do và cohort, chạy lại cặp âm/dương. | Cuối Tuần 4 |
| Lộ đáp án qua caption, metadata hoặc cảnh trùng tập | T4-04 + T4-03 | Cách ly đáp án, hủy hiệu lực điểm, khóa lại chỉ mục và thay tập độc lập. | Trước đo Tuần 5 và khi phát hiện |
| Thiếu người chấm hoặc không có ca dương xác minh được | T4-04 | Giảm quy mô trước khi khóa, báo N/A, tách minh họa giả lập và xin mentor xác nhận phần còn thiếu. | Trước khi mở tập Tuần 5 |

**Ưu tiên đến cuối Tuần 5.** Chỉ cân nhắc mở rộng số cảnh, mô hình hoặc công cụ tìm kiếm khi đã lưu và tái hiện hai PoC, các ca P1, phiếu độc lập và kết quả so sánh trên tập chính. Nếu thiếu, dành Tuần 6 để hoàn thiện phần cốt lõi và nêu rõ giới hạn. Một giả thuyết bị bác bỏ vẫn là kết quả nghiên cứu hợp lệ.

**Definition of Done đề xuất.** Đánh dấu riêng từng mục, kèm người rà và lần chạy. Mentor xác nhận tiêu chí chất lượng cuối cùng ở [V08](#v08).

- [ ] Một thành viên khác trong Team 4 kiểm commit từ clone sạch, chạy lại môi trường, schema 0.4, ba cảnh và nguồn tốc độ, các ca âm và hồi quy P1. Từng nguồn có bằng chứng truy cập hoặc trạng thái bị chặn.
- [ ] Trên máy Team 4, người rà dùng CLI và JSON của cả hai PoC để tra đúng nguồn, cảnh, camera và mốc. Mở được ảnh hoặc đoạn cục bộ khi có quyền và tệp tương ứng. Phân biệt rõ mốc giả lập, tệp thiếu và truy vấn trả rỗng.
- [ ] PoC 1 chỉ ra đối tượng, tương tác, tín hiệu Ego hoặc phần thiếu và đề xuất tách riêng. PoC 2 trả đúng ca hiếm có mẫu số và mốc mở lại, loại câu đảo, giải thích rỗng và vượt đối chứng dương.
- [ ] Đánh dấu riêng mức tự động hóa [§7.4](#tracks). Lưu kết quả từng cặp thử [§11.5](#paired-runs), số ca chưa chấm và phần còn thiếu. Khi có đủ nguồn, báo riêng [§11.6](#transfer).
- [ ] Bộ nhãn, schema, phiên bản câu, manifest, chia tập và phiếu chấm truy ngược được. Chạy lại ví dụ tính tay, ghi K, mẫu số, số chưa chấm, chi phí và lỗi cho cả hai PoC.
- [ ] Trình mentor hai demo cùng báo cáo, nêu rõ nhánh đã đo và nhánh chưa thử. Nếu chỉ có dữ liệu tự dựng, chỉ kết luận về logic PoC. Phần kiểm chứng trên dữ liệu thật vẫn mở.

<a id="ch14" name="ch14"></a>

## Chương 14 – References

Nguồn sử dụng trong Chương 1–13 của v1.0-rc5, đối chiếu ngày 24/12/2026. Hai ảnh chương trình do người giao đề cung cấp nằm ngoài repo. “Đã mở trực tiếp” ghi nhận nội dung đã đọc trên ảnh hoặc trang nguồn. Quyền tải, sử dụng và chia sẻ dữ liệu của nhóm được theo dõi riêng ở [V03](#v03). Các mã [R13](#r13)–[R17](#r17) giữ nguyên từ lần soạn Chương 3. Các lượt chạy cục bộ được ghi riêng ở từng dòng có minh chứng.

| Mã | Nguồn | Nội dung sử dụng | Trạng thái kiểm tra |
|---|---|---|---|
| <a id="r1" name="r1"></a>[R1] | Team 4 – Scene Intelligence & Retrieval, ảnh `image (6).png`, các mục Work Plan, Objectives và Deliverables | Phạm vi sáu tuần, yêu cầu nghiên cứu, hai PoC và ba sản phẩm ở 1.1, 1.3–1.4, 1.7. | Đã xem trực tiếp ảnh đề bài, gồm Work Plan và Deliverables. |
| <a id="r2" name="r2"></a>[R2] | Program Objective và Team Structure, ảnh `image (5).png` | Mục tiêu nền tảng, số thành viên và phân vai năm nhóm ở 1.1, 1.4. | Đã xem trực tiếp ảnh đề bài, gồm mục tiêu và quy mô từng nhóm. |
| <a id="r3" name="r3"></a>[R3] | OpenAI · [CLIP — Connecting text and images](https://openai.com/index/clip/) | Liên hệ ảnh với văn bản ở 1.4 và 6.6. | Đã mở trực tiếp bài giới thiệu của OpenAI. |
| <a id="r4" name="r4"></a>[R4] | Google · [SigLIP 2 Base, model card](https://huggingface.co/google/siglip2-base-patch16-224) | Ví dụ encoder phục vụ image-text retrieval ở 1.4 và 6.6. | Đã mở trực tiếp model card `google/siglip2-base-patch16-224` và [cấu hình](#r32). Bản 384 có nguồn riêng [R37](#r37). So sánh trên máy nhóm [TBD – cần verify]. |
| <a id="r5" name="r5"></a>[R5] | Qwen · [Qwen4-35B-A3B, model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Tên checkpoint công khai và phần xử lý video ở 1.4 và 5.6, cấu hình tham số ở 7.1. | Đã mở trực tiếp `Qwen/Qwen4-35B-A3B`, mục Long Video Understanding, Number of Parameters và Model size. Cần xác minh thủ công bản mentor muốn khảo sát và điều kiện chạy [V05](#v05) [TBD – cần verify]. |
| <a id="r6" name="r6"></a>[R6] | BDD100K · [Data Download, mục Labels và MOT 2020 Labels](https://github.com/bdd100k/bdd100k/blob/master/doc/source/download.rst) | Phân biệt video, gói nhãn ảnh và tập con tracking ở 1.5, 3.6. | Đã mở trực tiếp tài liệu tải và điều khoản [R16](#r16). Quyền với gói MOT cụ thể cần xác minh thủ công [V03](#v03) [TBD – cần verify]. |
| <a id="r7" name="r7"></a>[R7] | Turing Motors · [CoVLA-Dataset, mục Data fields](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset) | Dữ liệu hình ảnh, trạng thái Ego, quỹ đạo và mô tả ở 1.5, 2.6, 5.4 và 5.9. | Đã mở trực tiếp Data fields và Licensing Terms trên trang có kiểm soát truy cập. Tài khoản, phạm vi dùng và chia sẻ cần xác minh thủ công [V03](#v03) [TBD – cần verify]. |
| <a id="r8" name="r8"></a>[R8] | Waymo · [End-to-End Driving Dataset](https://waymo.com/intl/en-ca/open/data/e2e/) | Camera, quỹ đạo, chỉ dẫn hướng và split ở 1.5. | Đã mở trực tiếp tài liệu E2E và điều khoản [R17](#r17). Quyền tài khoản và phạm vi chia sẻ cần xác minh thủ công [V03](#v03) [TBD – cần verify]. |
| <a id="r9" name="r9"></a>[R9] | University of York, Centre for Assuring Autonomy · [Defining operating scenarios — Automotive guidance](https://www.york.ac.uk/assuring-autonomy/about/aaip/body-of-knowledge/required-behaviour/1-1/defining-operating-scenarios/automotive-guidance/) | Phân biệt scene và scenario ở 2.1. | Đã mở trực tiếp phần định nghĩa scene và scenario. |
| <a id="r10" name="r10"></a>[R10] | Gao và cộng sự · [TALL — Temporal Activity Localization via Language Query](https://arxiv.org/abs/1705.02101) | Định vị hoạt động theo câu ở 2.4 và 4.1. | Đã mở trực tiếp phần tóm tắt về định vị bằng câu. |
| <a id="r11" name="r11"></a>[R11] | Liu và cộng sự · [TempCompass — Do Video LLMs Really Understand Videos?](https://aclanthology.org/2024.findings-acl.517/) | Đối chứng giữ nội dung tĩnh và thay đổi yếu tố thời gian ở 2.4, 4.9 và 5.6. | Đã mở trực tiếp tóm tắt về cặp video đối chứng. |
| <a id="r12" name="r12"></a>[R12] | Ettinger và cộng sự · [Large Scale Interactive Motion Forecasting for Autonomous Driving — The Waymo Open Motion Dataset](https://arxiv.org/abs/2104.10133) | Quan hệ giữa tác nhân ở 2.5. Chỉ tham khảo phương pháp. | Đã mở trực tiếp tóm tắt về tương tác nhiều tác nhân. |
| <a id="r13" name="r13"></a>[R13] | TorchVision · [SSDLite320 MobileNetV3 Large](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.detection.ssdlite320_mobilenet_v3_large.html) | Kiến trúc, trọng số COCO_V1 và tiền xử lý ở 3.1, 3.6. | Đã mở trực tiếp tài liệu API. Đã kiểm tra kiến trúc trên CPU, chưa dùng trọng số huấn luyện. |
| <a id="r14" name="r14"></a>[R14] | Bewley và cộng sự · [Simple Online and Realtime Tracking](https://arxiv.org/abs/1602.00763) | Ghép nhiều đối tượng bằng dự báo Kalman và phép gán một–một ở 3.1, 3.5–3.6. | Đã mở trực tiếp phần tóm tắt của bài báo. |
| <a id="r15" name="r15"></a>[R15] | Bewley · [SORT, mã tham chiếu sort.py](https://github.com/abewley/sort/blob/master/sort.py) | Quy tắc ghép theo IoU, dạng dữ liệu và khung không có detection ở 3.5–3.6. | Đã mở trực tiếp `associate_detections_to_trackers` và `Sort.update`. Chưa chạy tracker trên máy nhóm. |
| <a id="r16" name="r16"></a>[R16] | BDD100K · [License](https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst) | Điều khoản đối với dữ liệu và nhãn khi xét nhánh MOT ở 3.6. | Đã mở trực tiếp. T4-03 cần kiểm tra điều khoản áp dụng đúng nơi nhận dữ liệu và mục đích dùng của nhóm. |
| <a id="r17" name="r17"></a>[R17] | Waymo · [Waymo Open Dataset Terms](https://waymo.com/open/terms/) | Điều kiện truy cập và chia sẻ liên quan tới [R8](#r8) và [V03](#v03). | Đã mở trực tiếp License Agreement. Chưa xác nhận người dùng hoặc việc chấp nhận điều khoản của nhóm. |
| <a id="r18" name="r18"></a>[R18] | Wojke, Bewley và Paulus · [Simple Online and Realtime Tracking with a Deep Association Metric](https://arxiv.org/abs/1703.07402) | 3.1 · Đặc trưng ngoại hình, che khuất và ID switch. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r19" name="r19"></a>[R19] | Feichtenhofer, Pinz và Zisserman · [Detect to Track and Track to Detect](https://arxiv.org/abs/1710.03958) | 3.1 · Kết hợp phát hiện và theo dõi. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r20" name="r20"></a>[R20] | Yin, Zhou và Krähenbühl · [Center-based 3D Object Detection and Tracking](https://arxiv.org/abs/2006.11275) | 3.1 · Tâm và hộp 3D trong đám mây điểm. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r21" name="r21"></a>[R21] | Bertasius, Wang và Torresani · [Is Space-Time Attention All You Need for Video Understanding?](https://arxiv.org/abs/2102.05095) | 4.6 · Attention không gian–thời gian trong TimeSformer. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r22" name="r22"></a>[R22] | Zhang, Wu và Li · [ActionFormer: Localizing Moments of Actions with Transformers](https://arxiv.org/abs/2202.07925) | 4.1, 4.6 · Nhận diện và định vị khoảng hành động. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r23" name="r23"></a>[R23] | NIST/SEMATECH · [e-Handbook of Statistical Methods · 8.1.3.1 Censoring](https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm) | 4.4 · Tham chiếu về kiểm duyệt phải và dữ liệu theo khoảng, vận dụng cho cửa sổ quan sát. | Đã mở trực tiếp phần Right Censoring và Interval Data. |
| <a id="r24" name="r24"></a>[R24] | Liu và cộng sự · [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485) | 5.1, 5.6 · Kiến trúc thị giác và ngôn ngữ LLaVA. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r25" name="r25"></a>[R25] | Lin và cộng sự · [Video-LLaVA: Learning United Visual Representation by Alignment Before Projection](https://arxiv.org/abs/2311.10122) | 5.1, 5.6 · Biểu diễn ảnh và video cho mô hình ngôn ngữ. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r26" name="r26"></a>[R26] | Kim và cộng sự · [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) | 5.1 · VLA trong điều khiển robot, chỉ dùng để phân biệt nhiệm vụ. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r27" name="r27"></a>[R27] | scikit-learn · [Feature extraction · Tf–idf term weighting](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) | 6.1, 6.6 · Trọng số từ và đối chứng từ khóa. | Đã mở trực tiếp phần định nghĩa TF-IDF. Phiên bản chạy demo ghi ở phần P1. |
| <a id="r28" name="r28"></a>[R28] | Reimers và Gurevych · [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084) | 6.1, 6.6 · Biểu diễn câu và tìm kiếm theo ngữ nghĩa. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r29" name="r29"></a>[R29] | Radford và cộng sự · [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020) | 6.1, 6.6 · Học biểu diễn ảnh và văn bản của CLIP. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r30" name="r30"></a>[R30] | Zhai và cộng sự · [Sigmoid Loss for Language Image Pre-Training](https://arxiv.org/abs/2303.15343) | 6.1 · Mất mát sigmoid theo cặp của SigLIP. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r31" name="r31"></a>[R31] | Tschannen và cộng sự · [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](https://arxiv.org/abs/2502.14786) | 6.6 · Họ encoder đa ngôn ngữ, phạm vi cần đo riêng với câu giao thông tiếng Việt. | Đã mở trực tiếp tóm tắt bài báo. |
| <a id="r32" name="r32"></a>[R32] | Google · [siglip2-base-patch16-224 · preprocessor_config.json](https://huggingface.co/google/siglip2-base-patch16-224/blob/main/preprocessor_config.json) | 6.6 · Kích thước đầu vào cho chính biến thể ở [R4](#r4). | Đã mở trực tiếp hai giá trị `height` và `width` bằng 224. |
| <a id="r33" name="r33"></a>[R33] | Faiss · [Faiss Documentation](https://faiss.ai/) | 6.1, 6.6 · Thư viện tìm kiếm vector. | Đã mở trực tiếp tài liệu tổng quan. Cấu hình chạy tại nhóm [TBD – cần verify]. |
| <a id="r34" name="r34"></a>[R34] | Qdrant · [Filtering](https://qdrant.tech/documentation/search/filtering/) | 6.1, 6.6 · Lọc theo payload và điều kiện của trường. | Đã mở trực tiếp tài liệu lọc. Tính năng bản sẽ cài [TBD – cần verify]. |
| <a id="r35" name="r35"></a>[R35] | [Cormack, Clarke và Büttcher · Reciprocal Rank Fusion](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) | 6.8, 10.3 và 11.3 · Công thức gộp hạng và mốc c = 60 để đối chiếu. | Đã mở trực tiếp bài báo SIGIR 2009, công thức và cách tác giả chọn hằng số. |
| <a id="r36" name="r36"></a>[R36] | [JSON Schema · Validation, Draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-validation) | 9.1–9.2 · Vì sao integer trong schema cần bổ sung kiểm kiểu ở Python. | Đã mở trực tiếp mục 6.1.1 về type và phần lẻ bằng 0. |
| <a id="r37" name="r37"></a>[R37] | [Google · siglip2-base-patch16-384](https://huggingface.co/google/siglip2-base-patch16-384) | 7.1 · Ứng viên đối chiếu độ phân giải với bản 224. | Đã mở trực tiếp trang model card. Chưa tải checkpoint, cấu hình chạy và chất lượng cần đo. |
| <a id="r38" name="r38"></a>[R38] | [Qwen · Qwen4-35B-A3B, Files and versions](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main) | 7.1 · Kiểm dung lượng khi cân nhắc lấy trọn kho. | Đã mở trực tiếp danh sách tệp và tổng dung lượng hiển thị. Không suy VRAM từ số này. |
| <a id="r39" name="r39"></a>[R39] | [Waymo · end_to_end_driving_data.proto](https://github.com/waymo-research/waymo-open-dataset/blob/master/src/waymo_open_dataset/protos/end_to_end_driving_data.proto) | 7.2 · Ánh xạ E2EDFrame, tên khung, timestamp và tín hiệu theo thời gian. | Đã mở trực tiếp định nghĩa protobuf và chú thích trường. Chưa xác nhận quyền dữ liệu. |
| <a id="r40" name="r40"></a>[R40] | [Turing Motors · CoVLA-Dataset, Files and versions](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset/tree/main) | 7.2 · Danh sách gói và kích thước tệp trạng thái. | Đã mở trực tiếp tên tệp và dung lượng hiển thị. Còn chờ quyền tải và chia sẻ ở [V03](#v03). |
| <a id="r41" name="r41"></a>[R41] | [Sentence Transformers · paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) | 7.1, 12.3 · Ứng viên mã hóa câu và 384 chiều dùng để tính kích thước vector. | Đã mở trực tiếp model card, phần mô tả và cách mã hóa câu. Đã thử trên hai câu phát triển giả lập, xem [CV30](T4-02.md#cv30). |
| <a id="r42" name="r42"></a>[R42] | [DuckDB · Parquet](https://duckdb.org/docs/current/data/parquet/overview) | 12.1.1 · Trích metadata cục bộ | Đã kiểm ghi và đọc lại bằng DuckDB 1.4.3 trên ba bản ghi giả lập. |
| <a id="r43" name="r43"></a>[R43] | [Xenova/clip-vit-base-patch32 · revision đã chạy](https://huggingface.co/Xenova/clip-vit-base-patch32/tree/6b7c523703ae26e39be4b03774966f8571c7f523) | 12.1 · CLIP ONNX trên CPU | Đã tải, kiểm mã băm và chạy hai encoder lượng tử hóa với tám PNG giả lập, Q1/Q4 tiếng Anh. Chưa đo trên video thật. |
| <a id="r44" name="r44"></a>[R44] | [HuggingFaceTB/SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) · [bản đã chạy](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/d039ab0d4b9311b617e8ffec1d06c8464364aeb3) | §7.3, §11.5 · mô tả nhiều ảnh | Đã đối chiếu model card, kiểm SHA-256 trọng số và chạy CPU trên tám ảnh Day 1. Kết quả cục bộ trong [biên bản](Nghien-cuu/07-thuc-nghiem.md). Chưa đo video thật hoặc khả năng sinh tiếng Việt. |
| <a id="r45" name="r45"></a>[R45] | Arai và cộng sự · [CoVLA](https://arxiv.org/abs/2408.10845) | [§7.4](#tracks) · Đối chiếu cách liên kết mô tả với chuyển động của xe. | Đã đọc tóm tắt công trình. Quyền từng gói dữ liệu theo [V03](#v03). |
| <a id="r46" name="r46"></a>[R46] | Ki và cộng sự · [CARIM, ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/papers/Ki_CARIM_Caption-Based_Autonomous_Driving_Scene_Retrieval_via_Inclusive_Text_Matching_ICCV_2025_paper.pdf) | [RQ2](#rq) · Truy xuất qua caption với nhiều điều kiện bắt buộc. | Đã đối chiếu tóm tắt và hình 1 trong bài báo. |
| <a id="r47" name="r47"></a>[R47] | [RefAV · Towards Planning-Centric Scenario Mining](https://cainand.github.io/RefAV/) | [§8.4](#evidence-rules) · Định vị tương tác nhiều tác nhân trong không gian và thời gian. | Đã đọc phần giới thiệu và tóm tắt trên trang dự án. |
| <a id="r48" name="r48"></a>[R48] | Yao và cộng sự · [STRIVE-D](https://arxiv.org/abs/2606.09109) | [§11.5](#ablation) · Hiệu chỉnh quy tắc theo dữ liệu và kết hợp điểm từ nhiều nguồn. | Đã đọc tóm tắt bản thảo arXiv. Chưa tái hiện phương pháp. |

**Giới hạn của đối chiếu.** Các công trình [R45](#r45)–[R48](#r48) cho thấy đã có nghiên cứu về tạo mô tả, tìm cảnh theo nhiều điều kiện và kết hợp quy tắc với tín hiệu thị giác. Câu hỏi cụ thể của Team 4 là khi bằng chứng thiếu hoặc lệch thời gian, bước nào giảm trả nhầm và phải đánh đổi bao nhiêu ca tìm đúng. Chưa có so sánh trên cùng bộ dữ liệu để kết luận về tính mới hoặc ưu thế hiệu năng.

<a id="quyet-dinh" name="quyet-dinh"></a>

## Decision Log · Nhật ký quyết định

| Mã · Ngày | Trạng thái và người theo dõi | Quyết định | Lý do và đánh đổi |
|---|---|---|---|
| DL01 · 24/12/2026 | Yêu cầu · T4-04 | Một tài liệu chung, liên kết tài liệu Ngày 1, cập nhật theo mục. | Tránh nhiều bản khác nhau. Cần phối hợp khi hai người sửa cùng bảng. |
| DL02 · 24/12/2026 | Đã áp dụng trong v0.1 · T4-02 + T4-04 | Tách phiên bản phiếu mẫu A/B/D và demo mẫu A/B. Giữ câu, mốc và kết quả theo đúng nguồn. | Tránh chấm Q04 như Q4. Cần ghi phiên bản trong mỗi bảng điểm. |
| DL03 · 24/12/2026 | Ràng buộc thiết kế · T4-01 + T4-02 | Tách nhận xét quan sát, khuyến nghị, dự đoán và đáp án. Dùng bằng chứng để quyết định điều kiện bắt buộc. | Giảm sai do khớp chữ và lộ đáp án. Sẽ có truy vấn trả rỗng, cần đo cả từ chối nhầm. |
| DL04 · 24/12/2026 | Ràng buộc thiết kế · T4-03 | Khóa đa camera theo 1.5, thời gian nguyên, tách khoảng phát lại khỏi sự kiện. | Truy được nguồn và tránh va chạm. Cần ánh xạ ID, đơn vị và đồng hồ từng nguồn. |
| DL05 · 24/12/2026 | Đề xuất · T4-01 + T4-02 + T4-04 | Giữ TF-IDF làm đối chứng. Kiểm tra thứ tự bằng sự kiện trước khi xếp hạng cuối. | Giữ được phép thử tái hiện. Độ phủ tìm kiếm sẽ phụ thuộc chất lượng track và mốc sự kiện. |
| DL06 · 24/12/2026 | Đã được [DL17](#dl17) thay thế · T4-03 + T4-04 | Bản trước đề xuất chạy hai luồng nội bộ và xác nhận riêng từng giao diện liên nhóm. | Lưu để truy vết thay đổi phạm vi. Từ v0.3.1, các giao diện đó hoàn toàn tùy chọn. |
| DL07 · 24/12/2026 | Tạm dùng · T4-01 và T4-04 | Theo V01 và V04, dùng quy tắc Ch 2 và mẫu 2.6. Khóa khung không thay cho ID tác nhân. Dừng chuỗi bằng chứng khi nối ID mơ hồ. | Giảm nguy cơ gán hành động sai người. Một sự kiện có thể bị chia thành nhiều tracklet cần rà. |
| DL08 · 24/12/2026 | Tạm dùng · T4-02 và T4-03 | Theo V02 và V03, giữ hai bộ câu riêng và dùng mẫu giả lập cho BG06. | Có thể kiểm tra quy tắc ngay, chưa đánh giá được chất lượng trên ba nguồn thật. |
| DL09 · 24/12/2026 | Đề xuất · T4-01 và T4-03 | Thử SSDLite320 MobileNetV3 Large + SORT trên CPU theo [3.6](#track-models). Nếu có quyền với nhãn MOT, chạy riêng nhánh nhãn nguồn. | Kiểm tra được từng khâu. Dễ nhầm ID khi giao cắt, chưa có số đo hiệu năng trên máy dùng chung. |
| DL10 · 24/12/2026 | Đề xuất · T4-01 + T4-03 | Tách che khuất khỏi mất liên kết ID. Lưu mốc quan sát và biên bất định riêng. Thử [quy tắc thời gian](#time-rules) trước khi chốt V09–V11. | Tránh dùng khung thưa để khẳng định mốc chính xác. Một số câu sẽ cần thêm bằng chứng. |
| DL11 · 24/12/2026 | Đề xuất · T4-01 + T4-04 | Áp dụng [bốn lớp mô tả](#caption-output). Đổi riêng khuyến nghị phải giữ nguyên nội dung tìm kiếm quan sát. | Cho phép truy nguyên lỗi suy diễn Ego. Cần thêm bước đối chiếu từng nhận xét. |
| DL12 · 24/12/2026 | Đề xuất · T4-02 + T4-03 | Thử tìm từ khóa và dense, kiểm điều kiện bắt buộc, gộp theo lần xảy ra, sau đó gộp hạng theo [6.8](#search-apply). | Dễ đối chiếu với phép quét chính xác. Phải đo lại độ phủ sau lọc và chi phí lấy thêm ứng viên. |
| DL13 · 24/12/2026 | Đối chứng giữ lại theo [DL25](#dl25) · T4-02 + T4-03 | Dùng [đường CPU](#ch07) với mẫu câu, TF-IDF, nhãn hoặc quan sát đã duyệt, GPU tùy chọn. | Có thể thử ngay hợp đồng và quy tắc. Chưa chứng minh nhận diện tự động trên video thật. |
| DL14 · 24/12/2026 | Chuẩn gốc theo [DL17](#dl17), DL18 cập nhật phiên bản · T4-03 + T4-01 | Dùng [chuẩn nội bộ 9.1](#ch09) và [schema 0.4](#schema) kèm kiểm kiểu và liên kết ở tầng đọc. Mỗi đoạn một camera, một pha Ego. | Giảm lỗi P1-03 và P1-02. Phải tách đoạn hoặc nâng phiên bản nếu có nhiều pha. |
| DL15 · 24/12/2026 | Đề xuất · T4-02 + T4-04 | Theo DL19, tách 13 lượt dev, 36 lượt eval và REG-01. [Cổng chứng cứ](#gate) đi trước top K, lọc thuần có thứ tự ổn định. | Phân biệt tìm sai và thiếu tín hiệu. So hai cách gộp hạng, chưa chốt nhánh dense. |
| DL16 · 24/12/2026 | Chờ mentor · T4-04 | [Chấm đôi](#ch11), khóa tập theo cảnh và họ câu, đo cả từ chối nhầm và sai khi đảo thứ tự. | Phải thu đủ đối chứng dương và nguồn độc lập. Mọi phép tính trong bản nháp là minh họa. |
| <a id="dl17" name="dl17"></a>DL17 · 24/12/2026 | Đã chốt phạm vi · T4-04 + cả nhóm | Năm nhóm triển khai độc lập trong sáu tuần. Team 4 tự chốt chuẩn dữ liệu, tự chuẩn bị mẫu, chạy và hiển thị hai PoC qua CLI và JSON cục bộ. | Thay thế DL06, chốt DL14. Mọi giao diện với Team 1, 2, 3 và 5 nằm ngoài đường găng. Quyền dữ liệu và tiêu chí mentor vẫn được theo dõi riêng. |
| DL18 · 24/12/2026 | Áp dụng nội bộ cho rc1 · T4-03 + T4-01 | Cập nhật DL14 lên [schema 0.4](#schema), giữ nguyên DL17. Kiểm tracklet, khoảng quan sát, khoảng trống, nguồn phản chứng và đích đèn. Tra tốc độ thô trước khi kết luận về Ego. | Hai đầu mút không chứng minh liên tục. Bản ghi 0.3 phải bổ sung bằng chứng trước khi chuyển đổi. |
| DL19 · 24/12/2026 | Áp dụng cho bộ câu rc1 · T4-02 + T4-04 | Cập nhật DL15. [dev-0.4 và eval-0.4](#ch10) thêm D13 và E19/H17. E01/H01 chuyển sang REG-01. Lưu phản hồi truy vấn và vết kiểm từng ứng viên. | Ngăn trùng ý định Q4 và phân biệt thiếu nguồn với phản chứng. T4-04 còn rà trùng trước khi khóa tập. |
| DL20 · 24/12/2026 | Quy ước nội bộ · T4-04 | Dùng duy nhất [`temporal_consistency`](#metrics) có tính quan hệ bị bỏ sót. Quy tắc cũ chỉ là chẩn đoán riêng. | Giữ mẫu số nhất quán. DL16 và tiêu chí nghiệm thu của mentor vẫn mở ở V08/V17. |
| DL21 · 24/12/2026 | Đã tái hiện bản gốc · T4-03 | Kiểm [§13.1](#startup) trên bản sao sạch 6d31ebe. | Python 3.10.22, jsonschema 4.26.0. Xem [bản tích hợp](Phase-1.md) cho lần kiểm tiếp theo. |
| DL22 · 24/12/2026 | Chốt kiến trúc nội bộ | [Sáu tầng](#ch12), PoC 1 mô tả, PoC 2 truy xuất. Vai trò Qwen-VL để mở checkpoint. | Gọi theo tên chức năng trong mã. CPU dùng nhãn, mẫu câu và quét chính xác. |
| DL23 · 24/12/2026 | T4-03 và T4-04 | D1 là schema 0.4. [Mẫu 0.2](Nghien-cuu/02-schema.md#d1) cần bộ chuyển. Đích huấn luyện và kiểm thử nhận bản kê riêng. | Cấm tự suy ra quyền huấn luyện hoặc coi điểm truy xuất là nhãn đúng. |
| DL24 · 24/12/2026 | Cập nhật DL22 | Tầng 06 đánh giá hai PoC. Tầng 07 sử dụng kết quả trong tương lai. CLIP [R43](#r43) tùy chọn. | Giữ điểm trên kịch bản, phiếu thủ công và tập độc lập tách nhau. Chờ [V20](#v20). |
| <a id="dl25" name="dl25"></a>DL25 · 24/12/2026 | Đề xuất cập nhật DL13 và DL24 · T4-01 + T4-02 | Duy trì CLI nhẹ. Thử VLM từ chuỗi ảnh và tìm kiếm ảnh–câu trong phạm vi nghiên cứu [§7.3](#ai-path). | Mỗi lượt ghi rõ mức hỗ trợ và phần chưa chạy. Chưa có xác nhận của mentor. |
| DL26 · 24/12/2026 | Đề xuất · T4-04 cùng cả nhóm | Ba cặp thử [§11.5](#ablation) tách ảnh, kiểm chứng truy vấn và kiểm từng nhận xét. | Giữ DL17, DL20 và tập tách DL19. Chờ [V08](#v08) trước khi kết luận. |
| DL27 · 24/12/2026 | Đề xuất bổ sung DL25–26 · T4-01 đến T4-04 | [Bốn bản mô tả](#tracks) và [ma trận E0–E4](#paired-runs) tách ảnh hưởng của nguồn nhãn, caption và kiểm chứng truy vấn. | Giữ số thứ tự PoC, RQ và năm chỉ số gốc. Báo riêng kết quả có người hỗ trợ. |
| DL28 · 24/12/2026 | Đề xuất · T4-03 + T4-04 | [Đối chiếu kênh theo gói](#evidence-rules), thử đổi nguồn và ẩn tín hiệu khi đủ dữ liệu. | V03, V05a và V08 vẫn cần bằng chứng thực tế hoặc quyết định của mentor. |
| DL29 · 25/12/2026 | Kiểm kỹ thuật cục bộ | [Bộ kiểm 0.4](T4-03/test_phase1.py), [15 mẫu](T4-03.md), [bộ chấm](T4-04/check_integrity_and_metrics.py) | Tách ảnh đơn, dữ liệu cũ và trường hợp chưa rõ. Chưa có kết quả chấm mù. |
| DL30 · 28/12/2026 | Lead duyệt nội bộ | [Chuyển Phase 2](Phase-1.md#chuyen-giai-doan) · [ADR 0006](../docs/adr/0006-phase2.md) | Bổ sung DL29 về quyền làm PoC, thử vi↔en riêng và cấu hình đo. BG36–40 chờ trình mentor. |
| DL31 · 30/12/2026 | Lead chốt thiết kế Phase 2 | [ADR 0007](../docs/adr/0007-phase2-indexing.md) và [kế hoạch](Phase-2.md#kien-truc) | Thay phần giới hạn nơi xử lý và vai trò Qwen ở DL30. Drive theo nguồn, sinh C1 trong hạn mức miễn phí, C2 theo chứng cứ, truy xuất cục bộ. Giữ D1 và quy trình chấm. |
| DL32 · 30/12/2026 | Lead duyệt bổ sung Phase 2 | [Gán nhãn bán tự động](../docs/adr/0007-phase2-indexing.md#gan-nhan) và [đối chứng RQ2](Phase-2.md#doi-chung-rq2) | Bổ sung DL31. Tận dụng nhãn có sẵn, rà ngoài cặp, dự toán công riêng, kiểm hạn mức Singapore từ ngày 11. Tách thứ tự và Ego khỏi Q1/Q4. |

<a id="cau-hoi" name="cau-hoi"></a>

## Open Questions / [TBD – cần verify] Tracker

**Cập nhật 30/12/2026.** [DL30–DL32](#quyet-dinh) ghi quyết định nội bộ. [Bảng bàn giao](Phase-1.md#bg) ghi riêng tình trạng trình mentor.

**Kết quả V01–V04 để bắt đầu Ngày 2.** Dùng các phương án tạm dưới đây cho CV05–CV08 đến khi có minh chứng thay thế. Chưa xác nhận hoàn thành các mốc BG hoặc phê duyệt của mentor.

| Mã | Người chủ trì | Câu hỏi từ Ngày 1 | Kết quả và việc cần kiểm tra |
|---|---|---|---|
| <a id="v01" name="v01"></a>V01 | T4-01 | Lấy dấu hiệu nào để nối cùng người, phân biệt đứng với bước xuống và dừng kết luận khi bị che? | Tạm dùng quy tắc trong Ch 2. Đối chiếu mẫu A/B/D và ca giao cắt ở [3.9](#track-cases) cho BG05. |
| <a id="v02" name="v02"></a>V02 | T4-02 | Dùng bộ câu nào để xét “đang” và “suốt đoạn”, xử lý câu mơ hồ ra sao? | Giữ tách Q1–Q5 và Q01–Q05. Đối chiếu Q1/Q4 với Q01/Q04 theo [2.4](#thoi-gian). Giữ Q5/Q05 ở phạm vi rộng hoặc hỏi rõ. |
| <a id="v03" name="v03"></a>V03 | T4-03 | Nguồn nào trong ba bộ hiện có quyền đọc, mẫu nào dùng được ngay và thiếu trường thời gian, camera hay ID nào? | Đã đọc 15 mẫu cục bộ. Xem [bản kê](T4-03.md#cv07). Bốn thành viên dùng tập con. Bình kiểm máy, Drive và từng API theo [ADR 0007](../docs/adr/0007-phase2-indexing.md). |
| <a id="v04" name="v04"></a>V04 | T4-04 cùng T4-01 | Nhóm ghi đúng, sai, chưa rõ và khuyến nghị Ego theo quy ước tạm nào? | Tạm dùng mẫu CoVLA-style ở 2.6. Thử một nhận xét có căn cứ và một nhận xét chưa rõ, giữ khuyến nghị ngoài phần lập chỉ mục. |

<a id="v05a" name="v05a"></a>

### V05a · Kiểm tra compute tối thiểu từ Ngày 2

**T4-03 kiểm máy, T4-01 kiểm đường chạy và T4-02 ghi cấu hình.** Đây là mốc sớm của [V05](#v05), phục vụ [3.6](#track-models) và [6.6](#search-models). Số liệu đọc từ máy mở repo ngày 24/12/2026 bằng Windows CIM, `Get-PSDrive` và Python. Cần xác nhận máy này có phải máy dùng chung của nhóm hay không.

**Mốc đề xuất trước Ngày 5–6.** Ngay Ngày 2, T4-01, T4-02, T4-03 và T4-04 mỗi người ghi một dòng cấu hình máy có thể dùng thử. Ghi CPU, RAM, GPU hoặc chỉ CPU, VRAM nếu có, runtime, dung lượng trống và thời gian được dùng máy. T4-03 tổng hợp trước khi thử encoder Ngày 5. Hiện mới có số liệu của một máy, chưa gán cho thành viên cụ thể. Cấu hình từng người và máy dùng chung [TBD – cần verify].

| Thành phần | Đã quan sát | Còn mở |
|---|---|---|
| CPU và RAM | Intel Core i5-8250U, 4 nhân, 8 luồng logic, khoảng 15,9 GiB RAM vật lý. | Máy triển khai thực tế và RAM đỉnh khi chạy detector cùng tracker. |
| GPU và môi trường | Windows báo Intel UHD Graphics 620, driver `31.0.101.2130`. PyTorch `2.14.1+cpu` và TorchVision `0.29.1+cpu`. `torch.cuda.is_available()` trả `False`. | GPU khác của nhóm, VRAM và môi trường tăng tốc nếu có đều [TBD – cần verify]. Dùng CPU cho lần thử đầu. |
| Lưu trữ | Ổ D còn khoảng 76,1 GiB tại thời điểm kiểm tra. | Dung lượng được phép dùng, cỡ gói mẫu và thời gian tải. |
| Chạy thử | Kiến trúc SSDLite320 chạy được một lượt với tensor trống, chưa nạp trọng số COCO. | Mốc thử CPU của Phase 1. Với Phase 2, đo riêng G053 R2, thử ByteTrack và ghi công rà theo [V12](#v12). |

### Câu hỏi từ Ngày 3 · Chương 4 đã có quy tắc đề xuất, chờ kiểm tra

| Mã | Người phụ trách | Câu hỏi cần chốt | Ví dụ kiểm tra |
|---|---|---|---|
| <a id="v09" name="v09"></a>V09 | T4-01 + T4-03 | Khi nào coi gián đoạn quan sát là đứt tracklet? Cần dấu hiệu nào để nối lại ID? | Mẫu D bị che và hai người cắt nhau. Ghi mốc cuối thấy rõ, mốc thấy lại và phần vẫn chưa rõ. |
| <a id="v10" name="v10"></a>V10 | T4-01 + T4-02 | Với nhịp lấy mẫu khác nhau, biểu diễn biên bất định và xét “trước”, “sau”, “đồng thời”, “suốt đoạn” thế nào? | So cửa sổ ba giây của phiếu với bốn mốc demo. Thử cả chuỗi đảo thứ tự P1-01. |
| <a id="v11" name="v11"></a>V11 | T4-03 + T4-04 | Với gốc đầu cảnh đã chốt ở [9.1](#ch09), căn đồng hồ Ego và camera của từng nguồn thế nào, dung sai nào chấp nhận được? Khi nào phải để `unknown`? | Kiểm một ca thiếu tín hiệu Ego theo P1-02 và một ca đủ mốc nếu có. Không đặt ngưỡng từ mẫu giả lập. |

**Các quyết định tiếp theo.** Hạn là lịch rà soát đề xuất của Team 4. Các mục cần mentor duyệt vẫn mở cho đến khi có kết luận.

| Mã | Người theo dõi | Việc cần xác minh | Mốc và đầu ra |
|---|---|---|---|
| V03, V04 · tiếp tục | T4-03, T4-01 + T4-04 | Quyền từng gói và cách chia sẻ, mức sử dụng cả ba nguồn, cấu trúc CoVLA-style và cách duyệt đề xuất Ego. | Ngày 2–3 · ma trận nguồn và mẫu có xác nhận hoặc danh sách còn vướng. |
| <a id="v05" name="v05"></a>V05 | T4-04 + T4-03 | Còn bao nhiêu quota và thời gian cho BG64 và BG79? | BG44 kiểm Singapore và Free Quota Only cho Qwen4-35B-A3B API, trần 0 đồng. [Cách kiểm](../docs/adr/0007-phase2-indexing.md#quota). Giữ TF-IDF trên CPU và [lượt vi↔en riêng](T4-02.md#kiem-tra-cheo). |
| <a id="v06" name="v06"></a>V06 | T4-04 + T4-02 | Nhóm dùng tập đối chiếu nào cho ca hiếm, quy tắc nào cho ca khó và nhiều tương tác? | Ưu tiên lộ ra rồi qua vạch và xe máy nhập làn. Khóa quần thể, ngưỡng và cỡ mẫu trước khi gán hiếm. |
| <a id="v07" name="v07"></a>V07 | T4-03 + T4-04 | **Đóng / ngoài đường găng — làm độc lập** | Theo [DL17](#dl17), Team 4 chủ động toàn bộ đầu vào, chuẩn dữ liệu, công cụ và đầu ra xem lại trong sáu tuần. Không cần xác nhận của nhóm khác. |
| <a id="v08" name="v08"></a>V08 | T4-04 cùng cả nhóm | Chấm được bao nhiêu cặp, K nào, quy tắc ghép thời gian và ngưỡng đạt nào phù hợp nguồn thực tế? Mentor xác nhận cách dùng `temporal_consistency` theo DL20 trong nghiệm thu chưa? | Lead chốt K=3, thêm K=1, tIoU ≥ 0,5 khi rõ biên và DL20. Đo công trên hai cảnh dev mới trước khi chốt ngưỡng chính thức. |

### Trước Tuần 3 · Kiểm chứng lựa chọn ở Chương 7–13

**Còn mở [TBD – cần verify]** ở V12–V15, V17, V19 và V20 trong bảng dưới. Ghi rõ phiên bản, mẫu được phép dùng, kết quả hoặc nguyên nhân chưa chạy. V16 và V18 đã đóng theo [DL17](#dl17).

| Mã | Phụ trách | Đối chiếu cần làm | Bằng chứng cần mang tới buổi rà |
|---|---|---|---|
| <a id="v12" name="v12"></a>V12 | T4-01 + T4-03 | Kiểm nhãn nguồn, thử G053 YOLO26m R2, ByteTrack và CVAT → D1. Đối chiếu [R13](#r13)–[R15](#r15), quyền dùng mã và trọng số, nhánh nhãn MOT nếu có. Kiểm độ phủ, mất ID và nhịp lấy mẫu. | Máy, phiên bản, cấu hình, thời gian đọc/phát hiện/theo dõi và bộ nhớ. Chỉ báo chất lượng khi đủ nhãn độc lập. |
| <a id="v13" name="v13"></a>V13 | T4-01 + T4-04 | Đo Qwen4-35B-A3B qua API nếu đạt điều kiện. So mô tả theo mẫu, ảnh, nhiều khung và video trên cùng bằng chứng. | Mốc thực sự nhận, câu bị loại, ca đảo thứ tự và ca ẩn tín hiệu Ego. Xác nhận điều kiện truy cập theo [V03](#v03). |
| <a id="v14" name="v14"></a>V14 | T4-02 + T4-04 | Chọn checkpoint văn bản Anh/Việt, CLIP, SigLIP2 224 và ứng viên độ phân giải cao hơn. Kiểm giấy phép và tài nguyên từng bản. | Cùng câu, tập cảnh và điều kiện chấm. So lỗi vật nhỏ, câu đồng nghĩa và đảo thứ tự. |
| <a id="v15" name="v15"></a>V15 | T4-02 + T4-03 | Đo quét cosine trước khi chọn FAISS hoặc Qdrant. Kiểm phiên bản, điều kiện lọc, số ứng viên cần lấy và cách gộp hạng. | Kích thước kho, RAM đỉnh, độ trễ, số sự kiện khác nhau và số ca bỏ sót so với quét toàn bộ. |
| <a id="v16" name="v16"></a>V16 | T4-03 + T4-04 | **Đóng / ngoài đường găng — làm độc lập** | Team 4 đã chốt [9.1](#ch09) gồm phạm vi khóa, ánh xạ ID, kiểu nguyên, đơn vị, gốc đầu cảnh và phiên bản. Kiểm tra sai số từng nguồn ở [V11](#v11) và kiểm thử P1-03 ở [13.2](#ch13) vẫn do Team 4 thực hiện. |
| <a id="v17" name="v17"></a>V17 | T4-04 + mentor | **Chờ nghiệm thu bên ngoài.** Duyệt [8.2](#ch08), quần thể và ngưỡng hiếm, cách chấm khuyến nghị, K, tIoU, mẫu số `temporal_consistency` theo DL20, số cặp, ngưỡng đạt và phạm vi demo nếu thiếu dữ liệu. | Dùng [cấu hình nội bộ](../docs/adr/0006-phase2.md) để khởi động. Chốt ngưỡng chất lượng sau baseline dev, trước khi mở eval. |
| <a id="v18" name="v18"></a>V18 | T4-03 + T4-04 | **Đóng / ngoài đường găng — làm độc lập** | Không yêu cầu HDMap, cảnh sinh, UI hay pipeline chuẩn hóa từ nhóm khác. Team 4 tự kiểm vùng quan sát, tự dựng cặp đối chứng và xem lại bằng [CLI nội bộ](#ch12). |
| <a id="v19" name="v19"></a>V19 | T4-03 + T4-04 | Điều kiện duyệt quyền, split và trường cần lưu cho từng đích dùng thật là gì? | Rà riêng Drive, local và mỗi API ở BG41 và BG44. Giữ danh sách huấn luyện rỗng khi chưa được phép. |
| <a id="v20" name="v20"></a>V20 | T4-01 đến T4-04 | **Mở · Chấm độc lập nội bộ.** Mỗi cảnh dev có [hai người chấm riêng](Phase-2.md#phan-cap). Học kiểm bốn phiếu, phân xử và tổng hợp. Nhóm rà [ánh xạ họ](#query-map), bản dịch và tách REG-01, kiểm ca âm/dương đủ bằng chứng, đo thời gian và rà rò rỉ đáp án. | Đã có [phiếu D1 0.4](T4-04/phieu-cham/phieu-dev-D1-0.4.md) và [rà họ câu](Phase-1.md#tach-tap). Tuần 3 điều chỉnh công chấm dự kiến ở [11.1](#ch11) và lưu danh sách ca còn thiếu. |

**Việc còn mở sau Technical Review 24/12/2026.** Các mã dưới đây trỏ tới câu hỏi đã có. Việc cập nhật thiết kế chưa xác nhận quyền, số đo hay phê duyệt.

| Mã rà soát | Câu hỏi theo dõi | Trạng thái và bằng chứng còn cần |
|---|---|---|
| AUD-V01 | [V03](#v03), [V19](#v19) | Đã chốt phạm vi PoC cục bộ cho bốn thành viên. Xác nhận lại nếu thay mục đích hoặc nơi xử lý. |
| AUD-V02 | [V05](#v05), [V12](#v12)–[V15](#v15) | Mở · checkpoint, giấy phép, cấu hình và số đo trên máy sử dụng. |
| AUD-V03 | [V06](#v06), [V17](#v17) | Mở · quần thể tham chiếu và ngưỡng hiếm. |
| AUD-V04 | [V20](#v20) | Tuần 3 · hai phiếu độc lập trên cảnh mới, thời gian thực tế, kiểm trùng ý định và rò rỉ. |
| AUD-V05 | [V08](#v08), [V17](#v17) | Cấu hình nội bộ đã chốt. Ngưỡng chất lượng và xác nhận của mentor còn mở. |

<a id="lich-su" name="lich-su"></a>

## Change Log · Lịch sử cập nhật

| Phiên bản | Ngày | Phạm vi thay đổi | Trạng thái |
|---|---|---|---|
| v0.1 | 24/12/2026 | Khởi tạo tài liệu chung, bảng điều phối, ba ràng buộc P1 và nhật ký. Soạn Ch 1–2, lập khung TODO Ch 3–13, ghi nguồn Ch 14. Giữ nguyên các tệp Ngày 1. | Chờ nhóm rà V01–V04 trước Ngày 2. |
| v0.2.0 | 24/12/2026 | Gắn [R1](#r1) tại 1.4. Soạn Ch 3, bổ sung sơ đồ, ca giao cắt và tiêu chí mất dấu. Cập nhật tiến độ, trạng thái nguồn, R13–R17, DL07–DL09, V01–V04, V05a và V09–V11. | Đã soạn, chờ rà. Chưa đo cặp detector/tracker trên dữ liệu thật. |
| v0.2.1 | 24/12/2026 | Hoàn tất lý thuyết Ch 3–6, bốn sơ đồ, quy tắc P1 và ca đối chứng. Cập nhật tiến độ, trạng thái nguồn, R18–R34, DL10–DL12, V05a và V12–V15. Giữ nguyên Ch 1–2 và khung Ch 7–13. | Đã soạn, chờ rà. Các lựa chọn mô hình và tài nguyên cần kiểm chứng trước Ch 7. |
| v0.3 | 24/12/2026 | Đồng bộ R11 và ghi chú 6.8. Đã render 5 sơ đồ bằng Mermaid của VS Code, giữ nguyên 4.5. Soạn Ch 7–13, nhúng schema và ba ví dụ, hai bộ câu, cách chấm, kiến trúc và kế hoạch. Cập nhật điều phối, R35–R41, DL13–DL16 và V16–V19. | Bản nháp chờ rà. Quyền dữ liệu, máy dùng chung, tiêu chí mentor và giao diện Team 5 còn mở. |
| v0.3.1 | 24/12/2026 | Năm nhóm làm việc độc lập. Cập nhật điều phối và 1.4, chốt chuẩn nội bộ ở 9.1, bổ sung xem lại cục bộ qua CLI và JSON ở Ch 12–13. DL17 thay DL06 và chốt DL14. | Đóng V07, V16, V18. V17 và V19 vẫn mở. Giữ nguyên schema 0.3, bộ câu và logic P1. |
| v1.0-rc1 | 24/12/2026 | Áp dụng AUD-P1-01 đến AUD-P1-05 và AUD-P2-01 đến AUD-P2-07 ở cấp thiết kế. Nâng `schema_version` lên `"0.4"` cho ba cảnh, thêm độ phủ, nguồn `sim-speed-01` và ca đối chứng. Chuẩn hóa mã người, liên kết, ghi chú Qwen, toán tử thời gian và vết kiểm. Dev có 13 lượt gồm D13. Eval có 36 lượt, 16 họ, E19/H17 thay E01/H01 đã chuyển sang REG-01. Chốt `temporal_consistency` nội bộ. | DL17 giữ nguyên. DL18–DL21 ghi quyết định và bước tái hiện. Chờ kiểm câu 5–8 trên clone sạch sau commit `<commit-v1.0>`. AUD-V01–V05 vẫn mở. Chưa xác nhận mentor duyệt. |
| v1.0-rc2 | 24/12/2026 | Đồng bộ sơ đồ sáu tầng, đánh số hai PoC, quy định D1 và ba kho, thêm bản kê đầu ra. Ghi lệnh chạy CPU, giới hạn mẫu giả lập, DL22–DL23 và V19. Không thay đổi năm khối JSON 0.4. | Đã kiểm trên mẫu cục bộ. Chờ kiểm dữ liệu thật và duyệt của mentor. |
| v1.0-rc3 | 24/12/2026 | Kiến trúc 6 + 1, bổ sung tầng 06, CLIP cục bộ, phân loại và đối chứng. Tách V19 về quyền và V20 về chấm độc lập. Giữ schema 0.4. | [Kết quả thử trên kịch bản và ảnh giả lập](../poc/README.md). Chờ nguồn thật, chấm độc lập và mentor. |
| v1.0-rc4 | 24/12/2026 | Thêm tóm tắt mentor, RQ1–3, DL25–26, R44, phép thử cô lập và mốc V03/V05a/V08. Giữ nguyên schema 0.4, năm khối JSON và bộ câu. | [Biên bản thử](Nghien-cuu/07-thuc-nghiem.md) trên mẫu giả lập. Chưa có đánh giá độc lập trên video thật. |
| v1.0-rc5 | 24/12/2026 | Chọn lọc từ đề xuất v1.1, bổ sung §7.4, §8.4, §11.5–11.6, mốc §13.3, R45–R48 và DL27–28. | Thiết kế thí nghiệm. Giữ kết quả rc4, schema 0.4, bộ câu, kiến trúc và CLI. |
| v1.0-rc5 + Phase 1 | 25/12/2026 | Thống nhất schema 0.4, ảnh đơn, bộ chuyển A/B và kiểm quan hệ thời gian. Tích hợp kết quả T4-03, Q9/Q12 và bộ thử ý định có cấu trúc. | [Đối chiếu Phase 1](Phase-1.md). Tách kết quả đọc mẫu khỏi điểm mô hình. |
| v1.0-rc5 + Phase 2 | 30/12/2026 | [DL31–32](#quyet-dinh) cập nhật §3, §7 và §11–13 về nhãn, mô hình, lưu trữ, tìm kiếm, công rà và D3. | Kế hoạch triển khai, chưa thay mã CLI, schema hoặc kết quả Phase 1. |

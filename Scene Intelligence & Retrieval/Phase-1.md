# Phase 1 · Hồ sơ nghiên cứu và đối chiếu 10 ngày

**Quyết định đề xuất** — Bắt đầu tuần 3 với [hai PoC dùng chung dữ liệu trên CPU](../poc/README.md). Tạo mô tả từ quan sát có nguồn, dùng TF-IDF làm đối chứng, so với MiniLM trên cùng văn bản. Kiểm điều kiện thời gian và nguồn tín hiệu trước khi trả kết quả. Chỉ thử mô hình video sau khi biết tài nguyên và phạm vi sử dụng.

[40 công việc](#cv) · [40 mốc bàn giao](#bg) · [Trình mentor](#mentor) · [Hướng dẫn kiểm dữ liệu](T4-03.md) · [Lịch gốc](task.md)

## Sáu đầu ra có thể rà ngay

| Đầu ra | Cần mở phần nào | Bằng chứng và giới hạn |
|---|---|---|
| [Taxonomy](Nghien-cuu/01-taxonomy.md) | Đối tượng, tương tác, bối cảnh, điều khiển giao thông, Ego | Phân biệt hiếm, khó và nhiều tương tác. Chưa suy tần suất hiếm từ mẫu chọn trước. |
| [Schema](Nghien-cuu/02-schema.md) | [Hợp đồng 0.4](Nghien-cuu/scene.schema.json), [tầng đọc](T4-03/scene04.py) | 258 bản ghi, trong đó 248 ảnh đơn có thời gian chưa xác định. Giữ bộ đọc 0.1/0.2 cho thí nghiệm cũ. |
| [Nhãn](Nghien-cuu/03-nhan-su-kien.md) | E01–E10 và đối chứng | Có quy tắc, ánh xạ và điều kiện thiếu bằng chứng. Chưa duyệt nhãn thật bằng hai người độc lập. |
| [Truy vấn](Nghien-cuu/04-truy-van.md) | 12 câu tiếng Việt, phiên bản tiếng Anh song song | 180 cặp câu tiếng Việt và cảnh đã sàng lọc. Chưa dùng để báo điểm mô hình. |
| [Báo cáo](Nghien-cuu/05-bao-cao.md) | [Thiết kế kỹ thuật](Team4_Research_and_Technical_Design.md), [nghiên cứu 15 mẫu](T4-03.md) | Nội dung cho năm phần báo cáo đã soạn. Phần trình bày và quyết định của mentor còn mở. |
| [Đánh giá](Nghien-cuu/06-danh-gia.md) | [Bộ chấm](T4-04/check_integrity_and_metrics.py) và [hồi quy](T4-03/test_phase1.py) | Kiểm lại 5 công thức, chặn tính điểm khi thiếu phán xét. Chưa đặt ngưỡng từ ví dụ giả lập. |

## Kết quả đối chiếu tám câu cuối tuần 2

| Câu | Bằng chứng hiện có | Mức kiểm tra |
|---|---|---|
| 1. Người dùng cần gì? | Một đoạn dẫn đến mô tả, một truy vấn dẫn lại về mốc nguồn. [Phạm vi](T4-04/ho-so-T4-04.md#cv04) | Đã mô tả hai luồng |
| 2. Khi nào kết luận một hành động? | Cặp A/B và ca D mất dấu. [Kiểm chứng theo người](T4-01.md#cv05) | Đã phân tích ví dụ và ranh giới |
| 3. Chọn mô hình nào? | [Lượt chạy lại CV38](T4-02.md#cv38) khớp cả 8 điểm TF-IDF và MiniLM trên hai câu tiếng Việt. CLIP chạy riêng trên 8 ảnh với câu tiếng Anh | Đã chọn đối chứng CPU, GPU còn mở |
| 4. Cảnh gồm gì? | [Nhãn và phản ví dụ](Nghien-cuu/03-nhan-su-kien.md). S-R có 1/100 trong quần thể giả lập | Đã kiểm công thức hiếm trên mẫu dựng |
| 5. Lưu cấu trúc nào? | So trực tiếp 5 khối JSON Chương 9, 3 cảnh, 1 nguồn tốc độ, các ca sai kiểu và khóa đa camera | Đã kiểm schema và tầng đọc |
| 6. Tìm được gì? | [Phép thử](T4-03/evidence.py) cho thứ tự D05/D06, D08, D09/D10, D12, D13, E19, Q11 và REG-01 | Đã chạy trên ý định có cấu trúc. Chưa đo hiểu câu tự do |
| 7. Đánh giá thế nào? | Precision@3 = 2/3, Recall@3 = 2/4, đúng 4/5, đủ 2/3, nhất quán 2/4 trong ví dụ §11.3. Q9 khác Q12 | Kiểm công thức với dữ liệu minh họa |
| 8. Bắt đầu tuần 3 ra sao? | Chạy [hai PoC và bộ kiểm tra tích hợp](#rc5) trên CPU. D10 dùng ba trường hợp tốc độ | Người thứ hai xác nhận môi trường và BG35/BG38 |

**Ranh giới đánh giá.** Lần kiểm kỹ thuật không xác nhận thay người nhận. Kết quả trên 15 mẫu đến từ phép đọc, ghép khóa và lọc metadata. Chưa có điểm chất lượng mô hình hoặc độ đồng thuận mù trên cảnh thật.

<a id="cv"></a>

## Bảng đối chiếu công việc

33/40 việc có sản phẩm hoàn thành (82,5%, bảng tính làm tròn 83%). CV04 cần xác nhận buổi họp, CV13 và CV16 có phiếu nhưng chưa xác minh chấm độc lập. CV37–CV40 đã có nội dung, còn bước trình bày. Tỷ lệ này đếm mã việc, khác với ước lượng mức sẵn sàng của thiết kế.

| Ngày | Mã | Người | Trạng thái | Hồ sơ và minh chứng |
|---:|---|---|---|---|
| 1 | CV01 | T4-01 | Hoàn thành | [Hai mô tả A/B và trạng thái Ego](T4-01.md#cv01) |
| 1 | CV02 | T4-02 | Hoàn thành | [Phân tích Q1–Q5 và câu cần làm rõ](T4-02.md#cv02) |
| 1 | CV03 | T4-03 | Hoàn thành | [Ba nguồn và cách tra ngược bằng chứng](T4-03.md#cv03) |
| 1 | CV04 | T4-04 | Chờ xác nhận | [Phạm vi PoC và ba mức phán xét](T4-04/ho-so-T4-04.md#cv04) |
| 2 | CV05 | T4-01 | Hoàn thành | [E01, E02 và trường hợp bị che](T4-01.md#cv05) |
| 2 | CV06 | T4-02 | Hoàn thành | [CLIP, SigLIP2 và lấy mẫu video](T4-02.md#cv06) |
| 2 | CV07 | T4-03 | Hoàn thành | [15 mẫu đã kiểm tra, giới hạn từng nguồn](T4-03.md#cv07) |
| 2 | CV08 | T4-04 | Hoàn thành | [Từ điển và nhóm cảnh hiếm, khó](T4-04/ho-so-T4-04.md#cv08) |
| 3 | CV09 | T4-01 | Hoàn thành | [CoVLA, mô tả ảnh và video](T4-01.md#cv09) |
| 3 | CV10 | T4-02 | Hoàn thành | [12 truy vấn và điều kiện khớp](T4-02.md#cv10) |
| 3 | CV11 | T4-03 | Hoàn thành | [Khóa đoạn, camera, hai bộ A/B](T4-03.md#cv11) |
| 3 | CV12 | T4-04 | Hoàn thành | [Phiếu chấm và cách tách đáp án](T4-04/ho-so-T4-04.md#cv12) |
| 4 | CV13 | T4-01 | Chờ xác nhận | [Phiếu CV13, đã biết kịch bản](T4-01/phieu-CV13.md) |
| 4 | CV14 | T4-02 | Hoàn thành | [Phủ định và lỗi trùng từ](T4-02.md#cv14) |
| 4 | CV15 | T4-03 | Hoàn thành | [Quét trực tiếp, bộ lọc, gộp trùng](T4-03.md#cv15) |
| 4 | CV16 | T4-04 | Chờ xác nhận | [Phiếu CV16 và biên bản BG14](T4-04/ho-so-T4-04.md#cv16) |
| 5 | CV17 | T4-01 | Hoàn thành | [Nhật ký 0.1 lên 0.2](T4-01.md#cv17) |
| 5 | CV18 | T4-02 | Hoàn thành | [Bảng so sánh mô hình và yêu cầu máy](T4-02.md#cv18) |
| 5 | CV19 | T4-03 | Hoàn thành | [Ánh xạ thực tế 258 bản ghi 0.4](T4-03.md#cv19) |
| 5 | CV20 | T4-04 | Hoàn thành | [Sàng lọc 180 cặp truy vấn và cảnh](T4-04/ho-so-T4-04.md#cv20) |
| 6 | CV21 | T4-01 | Hoàn thành | [Phương án mô tả trên CPU](T4-01.md#cv21) |
| 6 | CV22 | T4-02 | Hoàn thành | [TF-IDF và MiniLM, ma trận ba nguồn](T4-02.md#cv22) |
| 6 | CV23 | T4-03 | Hoàn thành | [Thứ tự thử và truy về đoạn gốc](T4-03.md#cv23) |
| 6 | CV24 | T4-04 | Hoàn thành | [Khóa tập phát triển, tách hồi quy](T4-04/ho-so-T4-04.md#cv24) |
| 7 | CV25 | T4-01 | Hoàn thành | [Hai mô tả 0.2 có bằng chứng](T4-01.md#cv25) |
| 7 | CV26 | T4-02 | Hoàn thành | [Cấu hình cố định trong protocol.json](T4-02.md#cv26) |
| 7 | CV27 | T4-03 | Hoàn thành | [Sơ đồ hai luồng và khóa nguồn](T4-03.md#cv27) |
| 7 | CV28 | T4-04 | Hoàn thành | [Năm chỉ số và quy tắc thiếu dữ liệu](T4-04/ho-so-T4-04.md#cv28) |
| 8 | CV29 | T4-01 | Hoàn thành | [Rà từng nhận xét trong mô tả A/B](T4-01.md#cv29) |
| 8 | CV30 | T4-02 | Hoàn thành | [Điểm hai phương pháp trong ranks.json](T4-02.md#cv30) |
| 8 | CV31 | T4-03 | Hoàn thành | [3.398 khóa, thử rỗng và sai mã](T4-03.md#cv31) |
| 8 | CV32 | T4-04 | Hoàn thành | [Đối chiếu hai phiếu và lỗi xếp hạng](T4-04/ho-so-T4-04.md#cv32) |
| 9 | CV33 | T4-01 | Hoàn thành | [Tính lại ba chỉ số mô tả](T4-01.md#cv33) |
| 9 | CV34 | T4-02 | Hoàn thành | [Ghép một lần và kiểm mẫu số](T4-02.md#cv34) |
| 9 | CV35 | T4-03 | Hoàn thành | [Kiểm ảnh thiếu, mốc, khóa đa camera](T4-03.md#cv35) |
| 9 | CV36 | T4-04 | Hoàn thành | [Sổ rủi ro và điều kiện đặt ngưỡng](T4-04/ho-so-T4-04.md#cv36) |
| 10 | CV37 | T4-01 | Đang làm | [Tài liệu BG36 đã soạn](T4-01.md#cv37) |
| 10 | CV38 | T4-02 | Đang làm | [Phiếu rà và kết quả chạy lại](T4-02.md#cv38), [6 slide kèm lời trình bày](T4-02/BG37.pptx). Chờ báo cáo |
| 10 | CV39 | T4-03 | Đang làm | [Kịch bản BG38 đã chạy thử cục bộ](T4-03.md#cv39) |
| 10 | CV40 | T4-04 | Đang làm | [Đề cương BG39 và BG40](T4-04/ho-so-T4-04.md#cv40) |

<a id="bg"></a>

## Bảng đối chiếu bàn giao

19 mục đã có tài liệu tham chiếu trên bản chung để người nhận rà. 21 mục còn bước chuyển hồ sơ mới, xác minh quy trình hoặc trình bày. Chưa ghi nhận mốc nào được bên nhận xác nhận hoàn thành. Bảng này phản ánh lần rà kỹ thuật, không thay cho biên bản cuộc họp.

| Mốc | Bên giao → nhận | Trạng thái | Hồ sơ | Việc còn lại |
|---|---|---|---|---|
| BG01 | T4-01 → T4-04 | Chờ xác nhận | [CV01](T4-01.md#cv01) | Bên nhận đối chiếu kết quả |
| BG02 | T4-02 → T4-04 | Chờ xác nhận | [CV02](T4-02.md#cv02) | Bên nhận đối chiếu kết quả |
| BG03 | T4-03 → T4-04 | Đang làm | [CV03](T4-03.md#cv03) | Giao báo cáo tổng hợp |
| BG04 | T4-04 → Nhóm 4 | Đang làm | [CV04](T4-04/ho-so-T4-04.md#cv04) | Xác minh biên bản họp |
| BG05 | T4-01 → T4-04 | Chờ xác nhận | [CV05](T4-01.md#cv05) | Bên nhận đối chiếu kết quả |
| BG06 | T4-03 → T4-04 | Đang làm | [CV07](T4-03.md#cv07) | Giao báo cáo tổng hợp |
| BG07 | T4-04 → T4-01 | Chờ xác nhận | [CV08](T4-04/ho-so-T4-04.md#cv08) | Bên nhận đối chiếu kết quả |
| BG08 | T4-03 → T4-01 | Đang làm | [CV11](T4-03.md#cv11) | Giao báo cáo tổng hợp |
| BG09 | T4-01 → T4-04 | Chờ xác nhận | [CV09](T4-01.md#cv09) | Bên nhận đối chiếu kết quả |
| BG10 | T4-02 → T4-04 | Chờ xác nhận | [CV10](T4-02.md#cv10) | Bên nhận đối chiếu kết quả |
| BG11 | T4-03 → T4-04 | Đang làm | [CV11](T4-03.md#cv11) | Giao báo cáo tổng hợp |
| BG12 | T4-04 → T4-01 | Đang làm | [CV12](T4-04/ho-so-T4-04.md#cv12) | Xác minh quy trình hai phiếu |
| BG13 | T4-01 → T4-04 | Đang làm | [CV13](T4-01/phieu-CV13.md) | Xác minh quy trình hai phiếu |
| BG14 | T4-04 → T4-01 | Chờ xác nhận | [CV16](T4-04/ho-so-T4-04.md#cv16) | Bên nhận đối chiếu kết quả |
| BG15 | T4-03 → T4-01 | Đang làm | [CV19](T4-03.md#cv19) | Giao báo cáo tổng hợp |
| BG16 | T4-02 → T4-01 | Chờ xác nhận | [CV18](T4-02.md#cv18) | Bên nhận đối chiếu kết quả |
| BG17 | T4-04 → T4-01 | Chờ xác nhận | [CV20](T4-04/ho-so-T4-04.md#cv20) | Bên nhận đối chiếu kết quả |
| BG18 | T4-01 → T4-02 | Chờ xác nhận | [CV21](T4-01.md#cv21) | Bên nhận đối chiếu kết quả |
| BG19 | T4-03 → T4-02 | Đang làm | [CV23](T4-03.md#cv23) | Giao báo cáo tổng hợp |
| BG20 | T4-04 → T4-02 | Chờ xác nhận | [CV24](T4-04/ho-so-T4-04.md#cv24) | Bên nhận đối chiếu kết quả |
| BG21 | T4-01 → T4-03 | Chờ xác nhận | [CV25](T4-01.md#cv25) | Bên nhận đối chiếu kết quả |
| BG22 | T4-04 → T4-03 | Chờ xác nhận | [CV28](T4-04/ho-so-T4-04.md#cv28) | Bên nhận đối chiếu kết quả |
| BG23 | T4-03 → T4-02 | Đang làm | [CV27](T4-03.md#cv27) | Giao báo cáo tổng hợp |
| BG24 | T4-01 → T4-04 | Chờ xác nhận | [CV29](T4-01.md#cv29) | Bên nhận đối chiếu kết quả |
| BG25 | T4-02 → T4-04 | Chờ xác nhận | [CV30](T4-02.md#cv30) | Bên nhận đối chiếu kết quả |
| BG26 | T4-03 → T4-04 | Đang làm | [CV31](T4-03.md#cv31) | Giao báo cáo tổng hợp |
| BG27 | T4-04 → T4-03 | Chờ xác nhận | [CV32](T4-04/ho-so-T4-04.md#cv32) | Bên nhận đối chiếu kết quả |
| BG28 | T4-03 → T4-04 | Đang làm | [CV35](T4-03.md#cv35) | Giao báo cáo tổng hợp |
| BG29 | T4-01 → T4-04 | Chờ xác nhận | [CV33](T4-01.md#cv33) | Bên nhận đối chiếu kết quả |
| BG30 | T4-02 → T4-04 | Chờ xác nhận | [CV34](T4-02.md#cv34) | Bên nhận đối chiếu kết quả |
| BG31 | T4-04 → T4-01 | Chờ xác nhận | [CV36](T4-04/ho-so-T4-04.md#cv36) | Bên nhận đối chiếu kết quả |
| BG32 | T4-04 → Nhóm 4 | Đang làm | [CV36](T4-04/ho-so-T4-04.md#cv36) | Rà trước buổi trình bày |
| BG33 | T4-01 → T4-04 | Đang làm | [CV37](T4-01.md#cv37) | Rà trước buổi trình bày |
| BG34 | T4-02 → T4-04 | Đang làm | [Phiếu đối chiếu CV38](T4-02.md#cv38) | T4-04 rà nguồn, cấu hình máy và kết quả Q4 |
| BG35 | T4-03 → T4-04 | Đang làm | [CV39](T4-03.md#cv39) | Rà trước buổi trình bày |
| BG36 | T4-01 → Mentor | Đang làm | [CV37](T4-01.md#cv37) | Trình mentor và ghi phản hồi |
| BG37 | T4-02 → Mentor | Đang làm | [Slide dữ liệu và mô hình](T4-02/BG37.pptx) | Trình mentor và ghi phản hồi |
| BG38 | T4-03 → Mentor | Đang làm | [CV39](T4-03.md#cv39) | Trình mentor và ghi phản hồi |
| BG39 | T4-04 → Mentor | Đang làm | [CV40](T4-04/ho-so-T4-04.md#cv40) | Trình mentor và ghi phản hồi |
| BG40 | T4-04 → Mentor | Đang làm | [CV40](T4-04/ho-so-T4-04.md#cv40) | Trình mentor và ghi phản hồi |

<a id="mentor"></a>

## Kịch bản trình bày và quyết định cần ghi

1. **BG36 · T4-01** mở A/B. Hai đoạn cùng bối cảnh, chỉ A có chủ thể bước lên vạch. Mất dấu giữa đoạn làm điều kiện “suốt đoạn” chưa rõ. Tách hành động quan sát được khỏi đề xuất.
2. **BG37 · T4-02** giải thích ba nguồn bổ sung cho nhau. Nêu lỗi MiniLM xếp A trên B cho Q4. Dùng TF-IDF làm mốc, giữ so sánh trên tập lớn hơn trước khi chọn mô hình.
3. **BG38 · T4-03** trình bày S-C, đường đi từ vận tốc 8, 6, 4 m/s đến kết luận D10. Bỏ kênh vận tốc cho kết quả thiếu bằng chứng, thay bằng tốc độ đều cho kết quả không khớp. Dùng [kịch bản cục bộ](T4-03.md) khi có quyền xem.
4. **BG39 · T4-04** xin quyết định về phạm vi dùng dữ liệu, môi trường xử lý, GPU, ngôn ngữ, mức khuyến nghị Ego và tập cảnh ưu tiên. [Sáu câu hỏi](T4-04/README.md) và [sổ rủi ro](T4-04/ho-so-T4-04.md#cv36).
5. **BG40 · T4-04** đối chiếu Q9 và Q12, nêu mẫu số năm chỉ số và kế hoạch nghiệm thu. Chốt ngưỡng sau khi có mốc đối chứng trên tập phát triển, trước khi mở tập đánh giá.

| Việc cần người thật xác nhận | Người ghi | Bằng chứng còn cần |
|---|---|---|
| Họp và rà cuối ngày | Lead cùng người chốt từng ngày | Kết luận và ngày xác nhận thực tế |
| Phiếu độc lập | T4-01 và T4-04 | Hai phiếu riêng trên tập được phép, trước khi mở đáp án. Không dùng ví dụ đã biết để tuyên bố đồng thuận mù. |
| Nhận sản phẩm và phản hồi mentor | Bên nhận từng BG | Ghi mốc nhận, nội dung cần sửa và người xử lý trên bảng nội bộ |

## Hai ngày đầu tuần 3

Ngày 11, T4-03 nạp ba cảnh công khai và kiểm khóa. T4-01 mô tả S-C kèm mốc. T4-02 trả về S-R cho D08 và lý do từ chối D09. T4-04 khóa phiếu và rà tách tập. Ngày 12, ghép hai luồng thành CLI, đổi kênh tốc độ để chạy lại D10, kiểm đường dẫn phát lại, ghi độ trễ, sai khác và giới hạn. Chỉ đưa nguồn thật vào môi trường đã được phép.

## Biên bản trước khi tích hợp RC5

Đã tạo thư mục thử tạm từ các tệp Git theo dõi và tệp mới không bị bỏ qua. Không sao chép thư mục data. Từ bản sao này đã chạy lại các lệnh kiểm chứng bằng Python 3.12. Đây là phép kiểm đóng gói ở mốc `0b1b15a`.

| Phép kiểm | Kết quả | Điều xác nhận được |
|---|---|---|
| T4-02 | 9/9 đạt | Điểm TF-IDF khớp bảng đã lưu, lệnh demo ngày đầu chạy lại được. MiniLM dùng kết quả lịch sử. |
| T4-03 và kiểm liên vai trò | 15/15 đạt | Năm khối JSON, hai ngôn ngữ A/B, đa camera, đảo thứ tự, che khuất, hai người, Q11 khác vật, thiếu kênh Ego và mẫu số. |
| T4-04 | Tự kiểm đạt | Hai phiên bản cũ, bảy ca cố tình sai và phép tính mẫu. |
| Ví dụ Chương 9 và §13.1 | Ba cảnh hợp lệ, D10 đạt 3/3 | Dữ liệu giả lập, tốc độ thực đo trên xe chưa được kiểm chứng. |
| Lượt riêng trên máy có dữ liệu | 451 mã băm khớp, 258 bản ghi hợp lệ, 0 cảnh báo | 3.398 khóa ảnh hoặc thời điểm, 7 phép lọc metadata, kiểm sai mã và thiếu ảnh. |
| Đối chiếu tài liệu | 40 mã CV, 40 mã BG | Đã đối chiếu trạng thái và phần minh chứng với bảng theo dõi. |

Q11 trong [bộ kiểm](T4-03/test_phase1.py) dùng một cảnh giả lập. Khi E10 đổi sang một vật khác, hai khoảng chồng nhau hoặc thiếu mã vật, hệ thống không trả kết quả dương. Ca này kiểm quan hệ giữa các vai, chưa thay cho nhãn trên dữ liệu thật.

<a id="rc5"></a>

## Tích hợp với RC5 · 25/12/2026

[Chạy hai PoC](../poc/README.md) · [10 phép thử tích hợp](../tests/test_phase1_integration.py) · [Thực nghiệm trên ảnh giả lập](Nghien-cuu/07-thuc-nghiem.md)

| Phạm vi | Kết quả đối chiếu |
|---|---|
| Mã công khai | 40 ca RC5, 10 ca tích hợp, 9 ca T4-02 và 15 ca T4-03. Bật DuckDB để chạy cả ca Parquet. Kiểm riêng lệnh tự kiểm T4-04 và ba biến thể D10 ở §13.1. |
| Quy tắc chấm | Q9 thiếu bằng chứng nên hoãn chấm. Q12 chỉ công nhận kết quả rỗng khi đã chấm đủ. Hai chiều đối lập của cùng quan hệ không thể đồng thời đúng. |
| Tập giả lập | 11 câu có đáp án và 2 ca đối chứng. Recall@3 đạt 11/11, Precision@3 trung bình 0,394. Ẩn tốc độ làm Recall@3 giảm còn 10/11. Chưa có phiếu chấm độc lập. |
| Lô riêng | 258 bản ghi qua cùng bộ kiểm, tra lại được 10 đoạn và 248 ảnh đơn. Phần văn bản hiển thị là tóm tắt bằng quy tắc, không dùng để tính điểm mô hình. D05, D09, D10 và Q4 đều thiếu bằng chứng trên lô này. |

## Chạy lại phần công khai

Từ gốc repo, dùng PowerShell và uv. Các lệnh dưới đây không đòi quyền đọc dữ liệu gốc. Xem thêm [cách chạy kiểm 15 mẫu riêng](T4-03.md).

```powershell
$team = 'Scene Intelligence & Retrieval'
$deps = @('--isolated','--python','3.10','--with','scikit-learn==1.7.2','--with','numpy==2.2.6','--with','jsonschema==4.26.0','--with','duckdb==1.4.3')
uv run @deps python -B -X utf8 -m unittest discover -s tests -v
uv run @deps python -B -X utf8 -m poc evaluate --top-k 3
uv run @deps python -B -X utf8 -m unittest discover -s "$team/T4-02" -v
uv run @deps python -B -X utf8 "$team/T4-03/test_phase1.py" -v
uv run @deps python -B -X utf8 "$team/T4-04/check_integrity_and_metrics.py" self-test
uv run @deps python -B -X utf8 "$team/T4-04/check_integrity_and_metrics.py" validate-scenes "$team/Nghien-cuu/mau/canh-0.4.json"
```

Kỳ vọng tổng cộng 74 bài kiểm tra tự động, bộ tự kiểm tương thích cũ và 3 bản ghi 0.4 hợp lệ. Khi thay schema, sửa tệp chuẩn rồi đồng bộ Chương 9. Phép thử đầu tiên đối chiếu nội dung JSON thực tế giữa hai nơi.

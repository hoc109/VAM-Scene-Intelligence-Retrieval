# Phase 1 · Hồ sơ nghiên cứu và đối chiếu 10 ngày

**Lead duyệt chuyển sang Phase 2 ngày 28/12/2026.** Hoàn tất 40/40 CV nội bộ và 35/40 BG. Năm mốc với mentor chờ trình và xác nhận nhận hồ sơ. [Quyết định và việc đầu tuần 3](#chuyen-giai-doan) · [Quyền dùng và tiêu chí](../docs/adr/0006-phase2.md)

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
| 3. Chọn mô hình nào? | [Lượt chạy lại CV38](T4-02.md#cv38) khớp cả 8 điểm TF-IDF và MiniLM trên hai câu tiếng Việt. CLIP chạy riêng trên 8 ảnh với câu tiếng Anh | Đã chọn đối chứng CPU, GPU là tùy chọn |
| 4. Cảnh gồm gì? | [Nhãn và phản ví dụ](Nghien-cuu/03-nhan-su-kien.md). S-R có 1/100 trong quần thể giả lập | Đã kiểm công thức hiếm trên mẫu dựng |
| 5. Lưu cấu trúc nào? | So trực tiếp 5 khối JSON Chương 9, 3 cảnh, 1 nguồn tốc độ, các ca sai kiểu và khóa đa camera | Đã kiểm schema và tầng đọc |
| 6. Tìm được gì? | [Phép thử](T4-03/evidence.py) cho thứ tự D05/D06, D08, D09/D10, D12, D13, E19, Q11 và REG-01 | Đã chạy trên ý định có cấu trúc. Chưa đo hiểu câu tự do |
| 7. Đánh giá thế nào? | Precision@3 = 2/3, Recall@3 = 2/4, đúng 4/5, đủ 2/3, nhất quán 2/4 trong ví dụ §11.3. Q9 khác Q12 | Kiểm công thức với dữ liệu minh họa |
| 8. Bắt đầu tuần 3 ra sao? | Đã chạy lại [hai PoC](#rc5) trên CPU, kiểm ba biến thể tốc độ của D10. | Chọn hai cảnh dev mới, tính công chấm và ghi baseline |

**Ranh giới đánh giá.** Lần kiểm kỹ thuật không xác nhận thay người nhận. Kết quả trên 15 mẫu đến từ phép đọc, ghép khóa và lọc metadata. Chưa có điểm chất lượng mô hình hoặc độ đồng thuận mù trên cảnh thật.

<a id="cv"></a>

## Bảng đối chiếu công việc

**40/40 CV nội bộ (100%).** Lead chốt CV04 bằng văn bản thay cho họp mở đầu. CV13 và CV16 được xác nhận là hai phiếu chấm riêng trên A/B đã biết đáp án. Theo quyết định ngày 28/12, CV37–40 hoàn tất khi Lead duyệt nội bộ năm phần bằng văn bản. Phần trình mentor tiếp tục theo BG36–40.

| Ngày | Mã | Người | Trạng thái | Hồ sơ và minh chứng |
|---:|---|---|---|---|
| 1 | CV01 | T4-01 | Hoàn thành | [Hai mô tả A/B và trạng thái Ego](T4-01.md#cv01) |
| 1 | CV02 | T4-02 | Hoàn thành | [Phân tích Q1–Q5 và câu cần làm rõ](T4-02.md#cv02) |
| 1 | CV03 | T4-03 | Hoàn thành | [Ba nguồn và cách tra ngược bằng chứng](T4-03.md#cv03) |
| 1 | CV04 | T4-04 | Hoàn thành | [Phạm vi PoC và ba mức phán xét](T4-04/ho-so-T4-04.md#cv04) |
| 2 | CV05 | T4-01 | Hoàn thành | [E01, E02 và trường hợp bị che](T4-01.md#cv05) |
| 2 | CV06 | T4-02 | Hoàn thành | [CLIP, SigLIP2 và lấy mẫu video](T4-02.md#cv06) |
| 2 | CV07 | T4-03 | Hoàn thành | [15 mẫu đã kiểm tra, giới hạn từng nguồn](T4-03.md#cv07) |
| 2 | CV08 | T4-04 | Hoàn thành | [Từ điển và nhóm cảnh hiếm, khó](T4-04/ho-so-T4-04.md#cv08) |
| 3 | CV09 | T4-01 | Hoàn thành | [CoVLA, mô tả ảnh và video](T4-01.md#cv09) |
| 3 | CV10 | T4-02 | Hoàn thành | [12 truy vấn và điều kiện khớp](T4-02.md#cv10) |
| 3 | CV11 | T4-03 | Hoàn thành | [Khóa đoạn, camera, hai bộ A/B](T4-03.md#cv11) |
| 3 | CV12 | T4-04 | Hoàn thành | [Phiếu chấm và cách tách đáp án](T4-04/ho-so-T4-04.md#cv12) |
| 4 | CV13 | T4-01 | Hoàn thành | [Phiếu CV13, đã biết kịch bản](T4-01/phieu-CV13.md) |
| 4 | CV14 | T4-02 | Hoàn thành | [Phủ định và lỗi trùng từ](T4-02.md#cv14) |
| 4 | CV15 | T4-03 | Hoàn thành | [Quét trực tiếp, bộ lọc, gộp trùng](T4-03.md#cv15) |
| 4 | CV16 | T4-04 | Hoàn thành | [Phiếu CV16 và biên bản BG14](T4-04/ho-so-T4-04.md#cv16) |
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
| 10 | CV37 | T4-01 | Hoàn thành | [Tài liệu BG36 đã duyệt nội bộ](T4-01.md#cv37) |
| 10 | CV38 | T4-02 | Hoàn thành | [Phiếu rà và kết quả chạy lại](T4-02.md#cv38), [6 slide kèm lời trình bày](T4-02/BG37-Phase-2.pptx) |
| 10 | CV39 | T4-03 | Hoàn thành | [Kịch bản BG38 đã chạy thử cục bộ](T4-03.md#cv39) |
| 10 | CV40 | T4-04 | Hoàn thành | [Đề cương BG39 và BG40](T4-04/ho-so-T4-04.md#cv40) |

<a id="bg"></a>

## Bảng đối chiếu bàn giao

**35/40 BG (87,5%).** T4-04 xác nhận các mốc nội bộ và yêu cầu rà lại từng hồ sơ theo [lịch và tiêu chí](task.md#lich). Bảng ghi kết quả đối chiếu ngày 28/12. BG04 chốt bằng văn bản. BG12–14 theo xác nhận riêng của Lead. Không suy ra ngày họp, giờ giao thực tế hoặc người trực tiếp chạy từ tên vai trò.

| Mốc | Bên giao → nhận | Trạng thái | Hồ sơ | Kết quả rà hoặc việc còn lại |
|---|---|---|---|---|
| BG01 | T4-01 → T4-04 | Hoàn thành | [CV01](T4-01.md#cv01) | A đứng rồi qua vạch, B đứng suốt. Chưa có tốc độ Ego. Đề xuất tách riêng. |
| BG02 | T4-02 → T4-04 | Hoàn thành | [CV02](T4-02.md#cv02) | Q1–Q3 cùng ý, Q4 đổi kết quả từ A sang B. Q5 cần làm rõ. |
| BG03 | T4-03 → T4-04 | Hoàn thành | [CV03](T4-03.md#cv03) | Ba nguồn có bản ghi đọc được. Đã kiểm đường từ khóa D1 về mốc hoặc ảnh. |
| BG04 | T4-04 → Nhóm 4 | Hoàn thành | [CV04](T4-04/ho-so-T4-04.md#cv04) | Lead chốt bằng văn bản hai PoC, phân công, nguồn và ba mức phán xét. Chưa họp. |
| BG05 | T4-01 → T4-04 | Hoàn thành | [CV05](T4-01.md#cv05) | A chuyển ở giây 1, B liên tục, D mất dấu hai giây cuối nên chưa rõ. |
| BG06 | T4-03 → T4-04 | Hoàn thành | [CV07](T4-03.md#cv07) | BDD có track, CoVLA có caption, Waymo có camera. Thiếu tốc độ đồng bộ cho Q9. |
| BG07 | T4-04 → T4-01 | Hoàn thành | [CV08](T4-04/ho-so-T4-04.md#cv08) | Phân biệt E02 đang qua với E03 đã đến lề. Mất dấu không chứng minh đứng yên. |
| BG08 | T4-03 → T4-01 | Hoàn thành | [CV11](T4-03.md#cv11) | Phân biệt worksheet 3 giây với Day 1 4 giây, khóa nguồn và µs nguyên. |
| BG09 | T4-01 → T4-04 | Hoàn thành | [CV09](T4-01.md#cv09) | Đọc phiếu 0.1, đối chiếu t0–t2, giữ đề xuất Ego ngoài quan sát. |
| BG10 | T4-02 → T4-04 | Hoàn thành | [CV10](T4-02.md#cv10) | 12 mã vi/en khớp họ. Q5 mơ hồ, Q12 có thể kết luận rỗng trên A/B. |
| BG11 | T4-03 → T4-04 | Hoàn thành | [CV11](T4-03.md#cv11) | Mở lại A/B theo phiên bản và camera, kiểm mốc đại diện giây 2. |
| BG12 | T4-04 → T4-01 | Hoàn thành | [CV12](T4-04/ho-so-T4-04.md#cv12) | Hai người dùng cùng A/B 0.1 và bốn cặp Q1/Q4. Mẫu phiếu riêng tách đáp án. |
| BG13 | T4-01 → T4-04 | Hoàn thành | [CV13](T4-01/phieu-CV13.md) | Lead xác nhận hai phiếu đã lưu riêng trước đối chiếu. Kịch bản đã biết. |
| BG14 | T4-04 → T4-01 | Hoàn thành | [CV16](T4-04/ho-so-T4-04.md#cv16) | Khớp 4/4 cặp. Bất đồng 5 và 4 ý ở A 0.1 được xử lý ở bản 0.2. |
| BG15 | T4-03 → T4-01 | Hoàn thành | [CV19](T4-03.md#cv19) | Thiếu đồng hồ giữ snapshot, thiếu tín hiệu Ego giữ chưa rõ. Kiểm D1 0.4. |
| BG16 | T4-02 → T4-01 | Hoàn thành | [CV18](T4-02.md#cv18) | Đã tách mô hình sinh mô tả, encoder truy xuất và phương án CPU. |
| BG17 | T4-04 → T4-01 | Hoàn thành | [CV20](T4-04/ho-so-T4-04.md#cv20) | 12 × 15 = 180 cặp, 27 gợi ý. Có phân công tìm thêm theo nhóm tình huống. |
| BG18 | T4-01 → T4-02 | Hoàn thành | [CV21](T4-01.md#cv21) | Chỉ mã hóa quan sát. Thay khuyến nghị không đổi điểm và thứ hạng. |
| BG19 | T4-03 → T4-02 | Hoàn thành | [CV23](T4-03.md#cv23) | Cùng hai ứng viên A/B khi so hai phương pháp. Truy lại theo từng nguồn. |
| BG20 | T4-04 → T4-02 | Hoàn thành | [CV24](T4-04/ho-so-T4-04.md#cv24) | Khóa A/B, Q1/Q4, K=1 và 2 của lượt gốc. Tách đáp án khỏi đầu vào. |
| BG21 | T4-01 → T4-03 | Hoàn thành | [CV25](T4-01.md#cv25) | Đọc hai bản 0.2, kiểm biên, nguồn, cờ giả lập và trường Ego khi chuyển D1. |
| BG22 | T4-04 → T4-03 | Hoàn thành | [CV28](T4-04/ho-so-T4-04.md#cv28) | Gộp lặp theo sự kiện, tách khoảng phát lại khỏi biên hành động được chấm. |
| BG23 | T4-03 → T4-02 | Hoàn thành | [CV27](T4-03.md#cv27) | Đối chiếu đầu vào theo mã băm. Hai encoder cùng nhận caption A và B. |
| BG24 | T4-01 → T4-04 | Hoàn thành | [CV29](T4-01.md#cv29) | A có 6 ý, B có 3. Chỉ đếm quan hệ nói rõ. Thứ tự đứng rồi bước chấm riêng. |
| BG25 | T4-02 → T4-04 | Hoàn thành | [CV30](T4-02.md#cv30) | Chạy lại TF-IDF và MiniLM. Cả tám điểm và thứ hạng khớp bảng gốc. |
| BG26 | T4-03 → T4-04 | Hoàn thành | [CV31](T4-03.md#cv31) | Kiểm ba ca mở SIM-A, thiếu bằng chứng D09 và sai mã SIM-X. |
| BG27 | T4-04 → T4-03 | Hoàn thành | [CV32](T4-04/ho-so-T4-04.md#cv32) | Rà lỗi Q4, từ chối khi thiếu Ego và cách tính. Trách nhiệm ghi ở CV32. |
| BG28 | T4-03 → T4-04 | Hoàn thành | [CV35](T4-03.md#cv35) | Kiểm khóa đa camera, mốc sai kiểu, ảnh thiếu và đọc lại Parquet. |
| BG29 | T4-01 → T4-04 | Hoàn thành | [CV33](T4-01.md#cv33) | Ca đảo kèm phanh đạt 2/3 ý kiểm được, đủ 2/2 sự kiện, thứ tự 0/1. |
| BG30 | T4-02 → T4-04 | Hoàn thành | [CV34](T4-02.md#cv34) | X, X, Y với bốn đáp án đúng cho Precision@3 = 2/3, Recall@3 = 2/4. |
| BG31 | T4-04 → T4-01 | Hoàn thành | [CV36](T4-04/ho-so-T4-04.md#cv36) | Đã thử điểm mô tả, xếp hạng và Q9/Q12. Ngưỡng chất lượng chờ baseline dev. |
| BG32 | T4-04 → Nhóm 4 | Hoàn thành | [CV36](T4-04/ho-so-T4-04.md#cv36) | Đủ năm phần, người trình bày, năm rủi ro và lịch rà ở Tuần 3. |
| BG33 | T4-01 → T4-04 | Hoàn thành | [CV37](T4-01.md#cv37) | Đã rà nhãn, caption, nguồn, giả thuyết H1 và giới hạn của mẫu dựng. |
| BG34 | T4-02 → T4-04 | Hoàn thành | [Phiếu đối chiếu CV38](T4-02.md#cv38) | Đã rà máy, ba nguồn, hai bộ A/B, Q4 và sáu slide. |
| BG35 | T4-03 → T4-04 | Hoàn thành | [CV39](T4-03.md#cv39) | Chạy lại S-C, D08 → S-R → f02, D10 có và thiếu tốc độ. Phân biệt demo với thiết kế. |
| BG36 | T4-01 → Mentor | Chờ trình | [CV37](T4-01.md#cv37) | Trình mentor, ghi nhận việc nhận hồ sơ và phản hồi |
| BG37 | T4-02 → Mentor | Chờ trình | [Slide và lời trình bày theo lịch Phase 2](T4-02/BG37-Phase-2.pptx) · [Phiếu rà](T4-02.md#cv38) | Trình mentor, ghi nhận việc nhận hồ sơ và phản hồi |
| BG38 | T4-03 → Mentor | Chờ trình | [CV39](T4-03.md#cv39) | Trình mentor, ghi nhận việc nhận hồ sơ và phản hồi |
| BG39 | T4-04 → Mentor | Chờ trình | [CV40](T4-04/ho-so-T4-04.md#cv40) | Trình mentor, ghi nhận việc nhận hồ sơ và phản hồi |
| BG40 | T4-04 → Mentor | Chờ trình | [CV40](T4-04/ho-so-T4-04.md#cv40) | Trình mentor, ghi nhận việc nhận hồ sơ và phản hồi |

<a id="mentor"></a>

## Kịch bản trình bày và quyết định cần ghi

**Bộ PDF ngày 28/12/2026** nằm tại `output/pdf/2026-12-28/` trên máy. Trang 1–4 của báo cáo trình bày kết quả cá nhân, trang 5–7 tổng hợp kết quả nhóm và các mốc chờ mentor. Bốn phiếu ôn tập dùng nội bộ. Liên kết GitHub mở tài liệu tại commit chốt Phase 1 ngày 28/12 trên `main` hoặc commit lịch sử. Phần chốt của Lead và lượt kiểm bổ sung theo [biên bản nội bộ](#chuyen-giai-doan). Chưa gửi hồ sơ.

1. **BG36 · T4-01** mở A/B. Hai đoạn cùng bối cảnh, chỉ A có chủ thể bước lên vạch. Mất dấu giữa đoạn làm điều kiện “suốt đoạn” chưa rõ. Tách hành động quan sát được khỏi đề xuất.
2. **BG37 · T4-02** dùng [bản đồng bộ với Phase 2](T4-02/BG37-Phase-2.pptx) để giải thích ba nguồn và lỗi MiniLM ở Q4. Học kiểm trực tiếp 15 mẫu, Bình rà ánh xạ. Trình bày dự kiến chọn đoạn, rà nhãn ngoài cặp, dùng Qwen khi lập chỉ mục, tìm cục bộ và kiểm hai PoC bằng D3 theo [ADR 0007](../docs/adr/0007-phase2-indexing.md).
3. **BG38 · T4-03** trình bày [kiến trúc 6 + 1](Team4_Research_and_Technical_Design.md#ch12), hai PoC và D3. Minh họa trên S-C đường đi từ vận tốc 8, 6, 4 m/s đến kết luận D10. Bỏ kênh vận tốc cho kết quả thiếu bằng chứng, thay bằng tốc độ đều cho kết quả không khớp. Dùng [kịch bản giả lập](T4-03.md#cv39) để minh họa mở lại đúng camera và phân biệt sai khóa với trả rỗng.
4. **BG39 · T4-04** nêu [quyết định của Lead](../docs/adr/0006-phase2.md), [sổ rủi ro](T4-04/ho-so-T4-04.md#cv36) và [câu hỏi còn cần hỗ trợ](T4-04/README.md) về tài nguyên, phạm vi ngoài máy cục bộ và yêu cầu nghiệm thu.
5. **BG40 · T4-04** đối chiếu Q9 và Q12, nêu mẫu số năm chỉ số và kế hoạch nghiệm thu. Chốt ngưỡng sau khi có mốc đối chứng trên tập phát triển, trước khi mở tập đánh giá.

| Mốc xác nhận | Người ghi | Trạng thái và bằng chứng |
|---|---|---|
| Mở đầu và rà nội bộ | T4-04 | Đã chốt bằng văn bản, giữ riêng lịch dự kiến trong kế hoạch gốc |
| Chấm độc lập trên cảnh mới | Chi và Bình, Bình và Chiến | Lưu [bốn phiếu riêng](T4-04/phieu-cham/phieu-dev-D1-0.4.md), hai bản mỗi cảnh. Học rà, phân xử và tổng hợp thời gian sau khi khóa đủ phiếu. |
| Nhận sản phẩm và phản hồi mentor | Bên nhận từng BG | Ghi mốc nhận, nội dung cần sửa và người xử lý trên bảng nội bộ |

<a id="chuyen-giai-doan"></a>

## Biên bản chuyển giai đoạn · 28/12/2026

**Người quyết định** · Đỗ Quốc Học, T4-04, Team Lead. Lead duyệt bằng văn bản phạm vi [CV04](T4-04/ho-so-T4-04.md#cv04), phân công và năm phần BG36–40 để nhóm bắt đầu Phase 2. Chưa trình mentor, chưa có phê duyệt của mentor hay xác nhận nộp PDF. Các xác nhận nội bộ ở đây cập nhật trạng thái của hồ sơ lịch sử, không thay đổi nội dung hai phiếu gốc hay bảng bên ngoài.

| Thành viên | Tỷ lệ Lead giữ nguyên | Minh chứng và trách nhiệm |
|---|---:|---|
| T4-04 · Đỗ Quốc Học | 45% | Trực tiếp kiểm lô 15 mẫu, tổng hợp schema, quy tắc chấm và tích hợp hai PoC. |
| T4-02 · Dương Minh Chiến | 30% | Hỗ trợ A/B, làm truy xuất, tổng hợp [tài liệu tham khảo](Nghien-cuu/Tai-lieu-tham-khao.md) ở `fd8b402`, bổ sung [CV38, BG34, BG37](T4-02.md#cv38) ở `3fb61b0`. |
| T4-01 · Trần Khánh Chi | 15% | Trực tiếp bổ sung so sánh bốn cách hiểu cảnh, [H1](T4-01.md#cv09) và [quy tắc CV29](T4-01.md#cv29) ở `376b527`. |
| T4-03 · Cao Quý Bình | 10% | Rà ánh xạ nguồn, camera, thời gian và khả năng mở lại bằng chứng của lô 15 mẫu. |

**Chấm thử.** Lead xác nhận T4-01 và T4-04 đã chấm A/B 0.1 riêng, lưu hai phiếu trước khi so và thống nhất sửa bản 0.2. Hai phiếu trùng 4/4 cặp. A 0.2 có 6 ý, B có 3. “Sau đó” nối bước lên vạch với đi tiếp. Quan hệ đứng trước khi bước được chấm ở Temporal Consistency. A/B đã công khai đáp án, không dùng để đo đồng thuận mù hay kiểm H1.

**Cập nhật 30/12/2026.** [ADR 0007](../docs/adr/0007-phase2-indexing.md) cập nhật nơi xử lý và VLM. Xem [phân công Phase 2](Phase-2.md#kien-truc). Số liệu và trạng thái bàn giao Phase 1 giữ nguyên.

**Quyết định ngày 28/12 cho tuần 3.** [ADR 0006](../docs/adr/0006-phase2.md) ghi phạm vi làm PoC cục bộ của bốn thành viên trên cả ba nguồn, phương án CPU, vi/en và thử nghiệm xuyên ngôn ngữ, cách rà khuyến nghị Ego, nhóm cảnh ưu tiên, K, tIoU và kế hoạch chấm. Chưa suy ra độ hiếm từ 15 mẫu chọn trước. Chưa khóa ngưỡng chất lượng hoặc mở eval.

<a id="tach-tap"></a>

### Rà họ truy vấn và tập dữ liệu

- Giữ Q1–Q3 và các bản dịch cùng phía phát triển. Giữ Q4 phía phát triển cùng hồi quy REG-01. Q04 của Day 1 chỉ hỏi trạng thái đang chờ. D09 và D10 có cùng câu nhưng khác phạm vi. Q9 cần so hai mốc bắt đầu, khác điều kiện đồng thời của D10.
- Q8 yêu cầu **xe phía trước** dừng đúng vị trí trước đèn đỏ áp dụng cho xe đó. E04/H04 yêu cầu **ô tô** dừng khi đèn hướng xe đỏ. Một xe tải phía trước có thể thỏa Q8 mà không thỏa E04. Một ô tô ở làn bên có thể thỏa E04 mà không thỏa Q8. Giữ ràng buộc này ở cả hai ngôn ngữ. Nếu câu viết lại làm mất khác biệt, chuyển cả họ trùng sang hồi quy và cập nhật mẫu số trước khi khóa.
- Giữ hai chiều đảo E09/E10 cùng H09, cặp can thiệp E17/E18 cùng H16. E19/H17 đòi hai người, khác Q1. Bản dịch và mọi camera, cửa sổ, phiên bản của cùng cảnh gốc phải theo cùng phía. [Ánh xạ đầy đủ](Team4_Research_and_Technical_Design.md#query-map) · [Khóa chia tập](T4-04/ho-so-T4-04.md#cv24).

### Hai ngày đầu tuần 3

Xem [lịch Phase 2 từ ngày 11 đến 20](Phase-2.md) để tra người giao, người kiểm, đầu ra và thời điểm của từng CV, BG.

| Người | Ngày 11 | Điều kiện kiểm lại ngày 12 |
|---|---|---|
| T4-03 | Chọn hai cảnh dev mới đủ quyền, ưu tiên cặp đứng và qua vạch từ BDD100K. Rà camera, thời gian và khóa gốc. | Giao hai D1 và bảng ánh xạ lúc 09:30 ngày 12. Bình chấm riêng cả hai cảnh sau khi nhận mô tả. Lưu hai phiếu trước 14:00. |
| T4-01 | Lập timeline riêng cho dev-1, ghi khoảng mất dấu trước khi đọc mô tả. | Lưu phiếu và căn cứ cho dev-1. Xác nhận đủ bốn phiếu trước 14:00 ngày 12. Đăng ký H1 để so ảnh đầu và chuỗi trên cùng cảnh và câu hỏi ở [BG50](Phase-2.md#ngay-13) hoặc lượt bổ sung riêng. Bác bỏ nếu một trong hai chỉ số đầy đủ, đúng thứ tự không tăng. |
| T4-02 | Khóa đầu vào, ngôn ngữ, K và cấu hình. Lập timeline riêng cho dev-2. | Giao mô tả và mã băm hạng kín lúc 11:30 ngày 12, chấm dev-2 trước 14:00. Báo riêng chiều ngôn ngữ, độ trễ, lỗi và trường hợp thiếu tín hiệu. |
| T4-04 | Kiểm tách cảnh và họ câu, thời điểm lưu [phiếu D1 0.4](T4-04/phieu-cham/phieu-dev-D1-0.4.md) theo [lịch ngày 12](Phase-2.md#ngay-12). | Từ 14:00 đến 16:00, khi đủ bốn bản gốc, đối chiếu, phân xử và khóa qrels trước khi mở hạng và tính điểm. Giao BG48 cho Bình lúc 16:00, ghi công chấm, bất đồng, giới hạn và baseline hoặc lý do hoãn. Chốt ngưỡng chất lượng sau baseline dev và trước khi mở eval. |

### Kết quả chạy lại trước khi chuyển giai đoạn

Python 3.10.22, CPU, DuckDB 1.4.3. **79/79** test, không bỏ qua. Tự kiểm T4-04 đạt, ba cảnh Chương 9 hợp lệ. Hai phép thử riêng [E19 và REG-01](T4-03/test_phase1.py) đã chặn trường hợp thời gian theo dõi dài hơn hành động. E19 cần hai người khác nhau có khoảng cùng qua vạch được quan sát dài hơn 0 µs. REG-01 giữ chưa rõ khi chỉ thấy một phần hành động. Hai phép thử này nằm ngoài D3.

| Phạm vi | Kết quả |
|---|---|
| D3 giả lập, `chapter9-dev-0.4.1`, vi | 11 câu và 2 đối chứng. Precision@3 ≈ 0,394, Recall@3 = 1. Ẩn tốc độ còn 10/11. Precision@1 = 1, Recall@1 ≈ 0,939. Mệnh đề 13/13, sự kiện 9/9, thứ tự 2/2 ở cấu hình có tốc độ. Phiếu CLI mặc định 0/16, khác hai phiếu CV13/CV16. |
| [Xếp hạng A/B](T4-02.md#kiem-tra-cheo) | Khớp tám điểm tiếng Việt và hạng. CLIP trên ảnh Day 1 giữ A cho Q1, B cho Q4 sau kiểm chứng. Báo riêng hai chiều vi↔en. |
| D1 cục bộ | Đọc lại 258 khóa đoạn khác nhau, 3.398 mốc hoặc ảnh, mở lại metadata của 10 đoạn và 248 ảnh đơn. D03 có ứng viên, D05/D09/D10/Q4 thiếu căn cứ. Không giải mã lại video. Chưa có điểm chất lượng trên dữ liệu thật. |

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

Sau lượt rà 28/12, kỳ vọng 79 bài kiểm tra tự động (50 chung, 11 T4-02, 18 T4-03), bộ tự kiểm tương thích cũ và 3 bản ghi 0.4 hợp lệ. Khi thay schema, sửa tệp chuẩn rồi đồng bộ Chương 9. Phép thử đầu tiên đối chiếu nội dung JSON thực tế giữa hai nơi.

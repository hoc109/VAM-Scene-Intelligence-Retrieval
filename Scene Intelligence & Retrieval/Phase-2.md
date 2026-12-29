# Phase 2 · Phát triển và kiểm chứng hai PoC trong tuần 3–4

**Ngày làm việc 11–20 · Lịch điều phối của Nhóm 4.** Từ mốc `3abbac9`, nhóm giữ mã và người giao nhận của Lead, bổ sung cách kiểm tích hợp và nghiệm thu của Chiến từ `96b049b`. [Biên bản chuyển giai đoạn](Phase-1.md#chuyen-giai-doan) và [ADR 0006](../docs/adr/0006-phase2.md) quy định phạm vi. Tất cả CV41–80 và BG41–80 đang chờ thực hiện.

[Tuần 3](#tuan-3) · [Tuần 4](#tuan-4) · [Chấm độc lập](#phan-cap) · [Ba phép kiểm](#tich-hop) · [Lệnh kiểm tra](#kiem-tra) · [Nghiệm thu](#chuyen-tuan-5)

## Đích của hai tuần

- **Cuối ngày 15**, một thành viên khác mở được hai cảnh dev mới, kiểm tra quy trình chấm riêng và chạy lại mốc so sánh CPU. BDD100K, CoVLA và Waymo E2E mỗi nguồn có một kết quả của từng PoC hoặc lý do chưa chạy và ngày thử lại.
- **Cuối ngày 20**, Bình chạy lại hai PoC trên ít nhất một cặp cảnh thật cùng nguồn. Từ câu hỏi vi/en, mở đúng đoạn và khung chứng minh, giải thích vì sao loại đoạn dễ nhầm và chỉ ra chính xác văn bản dùng xếp hạng. Tách nhãn có sẵn, mô tả từ ảnh và phần sửa tay. Hồ sơ tuần 5 vẫn giữ kín đáp án eval.

| Thành viên | Phần chịu trách nhiệm | Tài liệu bắt đầu |
|---|---|---|
| T4-01 · Trần Khánh Chi | PoC 1, mốc sự kiện, chấm dev-1 và chấm mù C1/C2 | [Mô tả và H1](T4-01.md#cv09), [tách mệnh đề](T4-01.md#cv29) |
| T4-02 · Dương Minh Chiến | PoC 2, đối chứng, chấm dev-2 và chấm mù C1/C2 | [So sánh mô hình](T4-02.md#cv38), [thử vi↔en](T4-02.md#kiem-tra-cheo) |
| T4-03 · Cao Quý Bình | D1, chỉ mục, phát lại, chấm cả hai cảnh dev và giữ mã C1/C2 | [Ánh xạ nguồn](T4-03.md#cv19), [lưu trữ](T4-03.md#cv39) |
| T4-04 · Đỗ Quốc Học | Lead, review gán nhãn, phân xử và D3 | [Tách tập](T4-04/ho-so-T4-04.md#cv24) và [phiếu chấm đôi](T4-04/phieu-cham/phieu-dev-D1-0.4.md) |

<a id="phan-cap"></a>

### Ai chấm và khi nào được mở kết quả

**Học chỉ kiểm quy trình, phân xử và tổng hợp qrels/D3.** Chi, Chiến và Bình lưu riêng từng bản quan sát trước khi xem nhãn, dự đoán hay đối chiếu với câu hỏi trên cảnh đó. Q1 và Q4 đã được biết từ lúc tập dượt. Chỉ gọi lượt so C1/C2 là chấm mù theo nhánh. Mỗi người dùng một [phiếu D1 0.4](T4-04/phieu-cham/phieu-dev-D1-0.4.md) cho từng cảnh được giao. Bên nhận chỉ kiểm mã lượt, phiên bản, giờ khóa và mã băm cho tới khi đủ bản gốc.

| Đợt | Người chấm | Đầu ra và thời điểm mở |
|---|---|---|
| dev-1 · ngày 11–12 | Chi và Bình | Hai bảng quan sát, hai phiếu Q1/Q4 và mô tả |
| dev-2 · ngày 11–12 | Bình và Chiến | Hai bảng quan sát, hai phiếu Q1/Q4 và mô tả. Chỉ mở hạng sau khi đủ cả bốn phiếu ngày 12. |
| RQ3 · ngày 16–18 | Chi và Chiến | Một clip chính, hai phiếu mù. Bình giữ một clip dự phòng chưa lộ, chỉ dùng để thay thế trước khi so. |
| RQ1/RQ2 · ngày 16–17 | Ba cặp luân phiên theo [bảng phân công](#kho-truy-xuat) | Hai phán xét độc lập cho mỗi cặp ý định–đoạn. Học đối chiếu trước khi mở hạng. |

Ba cảnh chấm sâu cho **2–2–2 lượt** theo thứ tự Chi, Chiến, Bình. Tính riêng công chấm truy xuất, rà checklist giả lập và sửa lỗi. Nếu clip chính lộ nhánh, ghi nhận lượt hỏng và công đã dùng. Không cộng clip thay thế thành cảnh thứ tư. Khi Chiến chấm, khóa cấu hình và cho chương trình lưu hạng vào tệp kín trước khi điền phần phán xét. Chiến chỉ thấy mã băm và giờ lưu.

## Lịch chung

Mọi giờ theo giờ Việt Nam. Giữ nguyên 40 liên kết CV/BG trong bảng dưới. CV theo người, BG theo giờ nhận. Ví dụ, CV43 giao ở BG41 và CV41 giao ở BG43. Dùng cặp mã cùng hàng khi tra Excel. [BG36–40](Phase-1.md#mentor) vẫn chờ trình mentor.

**Excel cục bộ** nằm tại `output/xlsx/Nhom-4_Phase-2_Ngay-11-20.xlsx` (nằm ngoài Git). Dùng trang **Tổng quan** (chọn ngày 11–20 ở ô `C5`) để xem đầu ra ngày và mục quá hạn, **Công việc** và **Bàn giao** để cập nhật từng mã (mỗi người 10 việc chính và nhận kiểm 10 đầu ra của thành viên khác), **Chốt ngày** để ghi minh chứng và hạn xử lý, và **Nghiệm thu** để theo dõi ba phép kiểm, số lượt chấm và kết quả theo nguồn. Chỉ ghi mã minh chứng và số tổng hợp; giữ phiếu riêng ngoài bảng.

| Ngày | Kết quả cần có cuối ngày | Người chốt | Công việc | Bàn giao |
|---|---|---|---|---|
| [11 · Khóa hai cảnh dev mới](#ngay-11) | Hai cảnh có quyền, bốn bảng quan sát và cấu hình CPU đã khóa. | Học | CV41–44 | BG41–44 |
| [12 · Chấm đôi và đo baseline](#ngay-12) | Bốn phiếu gốc, một bản đối chiếu và baseline CPU trên hai cảnh. | Học | CV45–48 | BG45–48 |
| [13 · Thử VLM, CLIP và MiniLM](#ngay-13) | So MiniLM với TF-IDF và thử VLM, CLIP trên cùng clip ngoài Day01. | Chiến | CV49–52 | BG49–52 |
| [14 · Kiểm chứng và vận tốc Ego](#ngay-14) | Kiểm CoVLA, hợp nhất quy tắc và chạy hồi quy Q6–Q12 riêng. | Chi | CV53–56 | BG53–56 |
| [15 · Rà ba nguồn và tích hợp](#ngay-15) | Ba hồ sơ nguồn, ba phép kiểm tích hợp, chi phí máy và quyết định phạm vi tuần 4. | Học | CV57–60 | BG57–60 |
| [16 · Khóa kho và quan sát](#ngay-16) | Kho 6–10 đoạn, một clip chính và một dự phòng. Khóa quan sát trước khi chạy. | Bình | CV61–64 | BG61–64 |
| [17 · Nối hai PoC trên kho dev](#ngay-17) | C2 và ảnh toàn kho, 4N lượt truy xuất, cặp dương/âm và kết quả RQ1/RQ2. | Chiến | CV65–68 | BG65–68 |
| [18 · Chấm mù và phân xử](#ngay-18) | Hai phiếu mù C1/C2, biên bản đối chiếu ba nguồn và lỗi cần sửa. | Học | CV69–72 | BG69–72 |
| [19 · Hồi quy và diễn tập](#ngay-19) | Hai bộ hồi quy tách biệt, demo thật, dự toán chấm và danh sách tuần 5. | Bình | CV73–76 | BG73–76 |
| [20 · Tái chạy và nghiệm thu](#ngay-20) | Bình tái chạy hai demo, Học chốt mức đạt từng nguồn và lộ trình tuần 5. | Học | CV77–80 | BG77–80 |

**Cách giao nhận.** Lúc 09:00 rà đầu vào. Đến giờ giao, ghi phiên bản, lệnh, mã minh chứng và cách kiểm. Bên nhận xác nhận từng BG sau khi thử được đầu ra. Nếu bị chặn, ghi nguyên nhân, người xử lý và giờ thử lại. Lúc 16:30 người chốt ghi kết luận ngày. Chốt ngày không tự đóng CV hoặc BG. Nếu một CV còn phần việc sau mốc giao, bên nhận chỉ xác nhận đầu ra của BG đó. Để CV mở đến khi xong phần còn lại. Ví dụ, BG45 chỉ kiểm D1, còn hai phiếu của Bình được kiểm tại BG47.

**Bảo mật.** Bốn thành viên dùng quyền của mình trên máy được phép. Giữ dữ liệu gốc, ID hạn chế, bản kê, phiếu riêng và kết quả chi tiết trong `data/` hoặc `output/` cục bộ, tách theo mã lượt và phiên bản. Chỉ đưa số tổng hợp phù hợp và cách tái hiện trên giả lập vào Git. Không gửi dữ liệu ra ngoài hoặc dùng để huấn luyện. Xem [phạm vi dữ liệu](../docs/adr/0006-phase2.md).

<a id="tuan-3"></a>

## Tuần 3 · Kiểm dữ liệu và đo mốc so sánh trên CPU

<a id="ngay-11"></a>

### Ngày 11 · Khóa hai cảnh dev mới

Bình cấp mã trung tính cho hai cảnh trước 10:00, kiểm quyền trên từng máy và loại cảnh đã có đáp án. Nếu [thử đổi nguồn](Team4_Research_and_Technical_Design.md#transfer), chỉ định trước nguồn để dành. Trên nguồn đó chỉ kiểm bộ đọc bằng mẫu tách khỏi lô đánh giá. Học rà tách cảnh và họ truy vấn.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV43 / BG41 | **Bình** → Học | Kiểm ba nguồn, quyền từng máy và khả năng tải states.tar.gz của CoVLA. Cấp hai cảnh mới trước 10:00 và lập quan sát riêng. | Bản kê nguồn, hai khóa D1, mốc phát lại, hai bảng của Bình và lịch kiểm tín hiệu. | Mở được hai cảnh trên máy có quyền. Loại cảnh đã biết đáp án, trùng cảnh gốc hoặc thuộc eval. |
| 11:30 · CV42 / BG42 | **Chiến** → Bình | Khóa cấu hình CPU, K=3 và K=1. Ghi quan sát dev-2 trước khi mở Q1/Q4. Thử D08, D09 trên giả lập. | Timeline riêng của Chiến, cấu hình, cặp câu vi/en, mã băm, phạm vi và kết quả S-R. | D08 mở front/f02 ở giây 2. D09 thiếu chứng cứ. Không để phiếu hoặc Ego đề xuất vào chỉ mục. |
| 14:00 · CV41 / BG43 | **Chi** → Chiến | Lập timeline riêng cho dev-1 và rà cách ghi mốc. Thử mô tả S-C, tách quan sát và đề xuất Ego. | Bản quan sát của Chi có chủ thể, mốc µs, khung, khoảng mất dấu và giờ khóa. | Chỉ kiểm số bản và giờ lưu. Giữ kín quan sát cho tới khi có đủ phiếu. |
| 15:30 · CV44 / BG44 | **Học** → Chiến | Kiểm tách tập và giờ lưu bốn bảng của hai cặp chấm. Rà S-C và S-R, xác định đầu vào hai demo. | Bản kê tách tập, nhật ký khóa và lịch hai demo. Học chỉ rà quy trình. | Đủ hai bảng mỗi cảnh. Không có câu cùng họ hoặc camera cùng cảnh ở hai tập. |

**Học chốt ngày 11.** Đủ hai bảng riêng mỗi cảnh. Mở được hai cảnh, S-C và D08 trên S-R. Học xác nhận đã tách tập, Chiến lưu cấu hình.

**Nếu vướng.** Nếu thiếu cặp đứng và qua vạch, Bình tìm tiếp cảnh mới có quyền. Học cho chạy hồi quy riêng trong lúc chờ và hẹn rà lại sáng ngày 12. Không dùng lại A/B hoặc lô đã biết để chấm độc lập.

<a id="ngay-12"></a>

### Ngày 12 · Chấm đôi và đo baseline

Mốc 09:30 và 11:30 chỉ dành cho đầu vào và bản chạy. Chiến tắt hiển thị thứ hạng và lý do, giữ cả stdout, log và tệp xuất ngoài gói chấm. Sau khi nhận mô tả, cả ba người xét Q1 và Q4 trên cảnh được giao, kể cả ngoài Top K. Chi, Chiến và Bình chuyển xác nhận lưu riêng cho Học trước 14:00. Học kiểm đủ bốn phiếu rồi mới mở đối chiếu. Trước khi báo điểm ở BG48, Học và Bình kiểm [bốn ca ghép D3](#ghep-d3) trên dữ liệu giả lập. Ngày 14 kiểm lại sau khi hợp nhất quy tắc.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 09:30 · CV47 / BG45 | **Bình** → Chiến | Kiểm D1 0.4, camera, đồng hồ hai cảnh và ghi rõ nguồn, mức hỗ trợ của từng nhãn sự kiện (nêu phần thiếu như vị trí vạch). Sau BG46, chấm riêng cả hai cảnh và xác nhận lưu trước 14:00. | Giao hai D1 kèm nguồn/mức hỗ trợ nhãn, ánh xạ khung và danh sách tín hiệu có hoặc thiếu lúc 09:30. | Nạp lại hai cảnh, chặn sai khóa và sai camera. Ngày 12 có thể chạy đối chứng nhãn sẵn có và ghi phần thiếu. Hai phiếu của Bình kiểm tại BG47. |
| 11:30 · CV46 / BG46 | **Chiến** → Bình | Sinh mô tả vi/en và lưu kín hạng TF-IDF. Sau BG46, chấm riêng dev-2 và xác nhận lưu phiếu trước 14:00. | Giao mô tả và mã băm lúc 11:30. Tệp kín lưu điểm, hạng, lý do, độ trễ và giờ xuất. | Kiểm mã lượt và giờ xuất trước khi chấm. Không hiển thị hạng cho cả ba người. Phiếu thuộc mốc BG47. |
| 14:00 · CV45 / BG47 | **Chi** → Học | Chấm riêng dev-1 và đăng ký phép thử H1. Tập hợp xác nhận từ Chi, Bình và Chiến trước 14:00. | Đủ bốn phiếu gốc lưu riêng. Chi và Bình chấm dev-1, Bình và Chiến chấm dev-2. | Học kiểm giờ khóa, số phút, căn cứ và cặp ngoài Top K. Chỉ mở hạng sau khi đủ bốn phiếu. |
| 16:00 · CV48 / BG48 | **Học** → Bình | Đủ bốn phiếu mới đối chiếu, phân xử và lập qrels dev. Kiểm bốn ca giả lập trước khi tính D3. Ghép từng hạng theo khóa D1, camera, vai và mốc. | Biên bản, bảng ghép theo hạng, kết quả bốn ca, thời lượng từng phiếu, mẫu số, baseline CPU hoặc lý do hoãn điểm. | Giữ bốn bản gốc. Sai camera hoặc vai vẫn chiếm hạng và được 0 điểm. Chưa rõ thì hoãn. Tách vi/en và hai chiều xuyên ngôn ngữ. |

**Học chốt ngày 12.** Đủ bốn phiếu trước khi mở hạng. Học đối chiếu từng cặp, ghi công chấm và bất đồng. Mỗi điểm có mẫu số hoặc lý do hoãn.

**Nếu vướng.** Nếu chưa có nhãn hành động hợp lệ, giữ đầu ra thiếu bằng chứng. Nếu thiếu phiếu hoặc đã lộ đáp án, hoãn đối chiếu và chọn cảnh mới. Tách lỗi nhập liệu khỏi lỗi mô hình.

<a id="ngay-13"></a>

### Ngày 13 · Thử VLM, CLIP và MiniLM

Thử CLIP và VLM nhỏ ngay trên cùng một clip tập dượt ngoài Day01, tách khỏi kho tuần 4. Lượt so MiniLM sau khi mở đáp án ngày 12 chỉ dùng cho dev. Chi và Chiến chuẩn bị trước bộ ca kiểm cho ngày 14.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 11:00 · CV51 / BG49 | **Bình** → Học | Trước 10:00 giao Chi và Chiến một clip ngoài Day01. Đo giải mã, RAM, nhịp khung và rà states.tar.gz. | Bản kê clip tập dượt, cấu hình máy, phép thử P1-03 và tình trạng kênh CoVLA. | Chấp nhận cùng chỉ số ở camera khác. Chặn khóa trùng, sai kiểu và mốc ngoài đoạn. |
| 14:30 · CV49 / BG50 | **Chi** → Học | Rà lỗi theo người và mốc. So H1 trên cùng cảnh. Thử VLM nhỏ trên clip BG49 và tách mệnh đề. | Bảng H1 có mẫu số hoặc lý do hoãn. Lệnh VLM, prompt, khung thực nhận, nháp và bản lọc. | Kiểm cùng đầu vào trừ số khung. Đối chiếu từng ý với nguồn độc lập. Tách phần dịch, sửa tay. |
| 15:30 · CV50 / BG51 | **Chiến** → Chi | Thử CLIP từng khung ngoài Day01. So MiniLM và TF-IDF trên cùng văn bản ở K=3 và K=1. Chuẩn bị hồi quy mở rộng. | Lệnh đọc ảnh, điểm từng khung, bốn chiều ngôn ngữ, độ trễ và bộ ca Q6–Q12, REG-01 có phiên bản. | Ghi rõ trọng số và đầu vào. Kiểm một ca đúng, một ca sai hoặc chưa rõ. Tách hạng trước và sau kiểm. |
| 16:00 · CV52 / BG52 | **Học** → Chi | Tính công từ bốn phiếu, kiểm mẫu số và chuẩn bị đáp án giả lập cho hồi quy mở rộng. Rà quy tắc hiếm. | Phút theo từng phần, ví dụ tính tay, Q01–Q05 tách Q1–Q5 và danh sách ca giả lập mới. | Tách A/B 3 giây với Day 1 dài 4 giây. Giữ mẫu số K. Không lấy đáp án eval làm ca thử. |

**Chiến chốt ngày 13.** Có bảng bốn chiều ngôn ngữ, H1 hoặc lý do hoãn, lệnh thử ảnh và dự toán từ bốn phiếu. Chốt ca giả lập cho ngày 14.

**Nếu vướng.** Thiếu trọng số thì giữ TF-IDF và liệt kê nhánh chưa đo. Nếu chưa sinh được hai bản H1, Chi chuyển phép so sang ngày 16–18. Chỉ hai cảnh không đủ để suy rộng hiệu quả mô hình.

<a id="ngay-14"></a>

### Ngày 14 · Kiểm chứng và vận tốc Ego

Bình phụ trách adapter và đối chiếu đồng hồ. Chiến phụ trách đường đọc vận tốc trong PoC, bộ kiểm chứng và lệnh hồi quy riêng. Chi kiểm ca thuận, đảo, chạm biên và mất dấu. Học đối chiếu đáp án giả lập, giữ kín eval. Xem [hợp đồng kiểm thử](#hoi-quy).

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV55 / BG53 | **Bình** → Học | Ghép video, chú thích và vận tốc CoVLA từ states.tar.gz nếu đủ quyền. Chuẩn hóa đơn vị, nguồn và đồng hồ. | D1 từ adapter, kênh m/s theo µs, bảng lệch mốc và ví dụ đúng, lệch giờ, sai nguồn, thiếu kênh. | Giải mã lại khung. Kiểm liên kết kênh với nguồn. Thiếu đồng bộ thì giữ Ego chưa rõ. |
| 13:30 · CV53 / BG54 | **Chi** → Bình | Lập mô tả CoVLA vi/en. Thử D05/D06, đổi người, chạm biên và mất dấu. Kiểm ánh xạ mệnh đề sang khung. | Hai bản mô tả và bảng P1-01 có ca thuận, đảo, sai ID và thiếu căn cứ. | Phân biệt nối tiếp và giao dương. Không nối qua mất dấu hoặc đổi chủ thể. |
| 15:00 · CV54 / BG55 | **Chiến** → Chi | Hợp nhất quy tắc Q11, toán tử giao dương hai người và REG-01 vào gate.py. Mở rộng Q6–Q12, D01–D13 vi/en, nối tốc độ và văn bản sau lọc (không dùng câu/đáp án họ E19/H17 của eval để chỉnh parser). | Bản chạy CoVLA, hồi quy riêng có lệnh, fixture, đáp án và bảng hỗ trợ. So D09 và ba ca D10. | Kiểm P1-02, đúng mốc và nguồn. Đổi đề xuất Ego không đổi hạng. Giữ bộ dev 16 mục và test T4-03. |
| 16:00 · CV56 / BG56 | **Học** → Chiến | Rà hai bộ hồi quy, Q9 với D10, toán tử giao dương hai người (giữ kín họ E19/H17) và REG-01. Kiểm P1-01 đến P1-03 và bước tiền đối chiếu khóa D1, camera, vai trước khi gọi hàm tính D3 (đủ bốn ca đối chứng). | Kết quả kiểm thử chung, bảng kiểm tiền đối chiếu camera/vai, bảng hỗ trợ vi/en, ca dương, âm, chưa rõ và lỗi cần sửa. | Q9 so hai mốc bắt đầu. D10 xét lúc bước lên vạch. Sai người hoặc sai camera không nhận điểm và vẫn giữ trong bảng hạng. Giữ riêng 11 câu và 2 đối chứng. |

**Chi chốt ngày 14.** Có một nguồn quy tắc, bảng vi/en và hồi quy tách bộ dev 16 mục. Kiểm đúng và sai đồng hồ. Mở được khung CoVLA hoặc ghi chặn theo nguồn.

**Nếu vướng.** Nếu vẫn chưa tải được `states.tar.gz` hoặc chưa căn được tốc độ đồng bộ, giữ Ego chưa rõ trên CoVLA và ghi rõ hạn tải bổ sung. Dùng tình huống nhìn thấy được để thử hai PoC, không suy thời điểm giảm tốc từ chú thích. Học ghi phần chưa thể chấm cho Q9.

<a id="ngay-15"></a>

### Ngày 15 · Rà ba nguồn và tích hợp

Chiến và Bình chạy [ba phép kiểm tích hợp](#tich-hop) trên lô tập dượt. Đo một lượt đầu và ba lượt lặp cho mỗi mô hình trên cùng clip. Học chỉ cho phép nhánh tùy chọn sau khi đã ước tính đủ thời gian chấm hai PoC. Nếu máy đáp ứng, thử thêm CLIP trên hai cảnh dev đã chấm của ngày 12 như trong [BG37](T4-02/BG37-Phase-2.pptx). Báo riêng kết quả này.

<a id="du-toan-bg64"></a>

**Dự toán cho BG64 ngày 16.** Từ số đo BG59 trên máy dự kiến dùng, Bình cộng thời gian nạp mô hình, xử lý **N đoạn và một clip chính** bằng VLM, CLIP và lệnh trích sự kiện, rồi kiểm tệp và lập bản kê. Tính theo số khung của từng clip và cách chạy thực tế. Giữ kín clip dự phòng. Học chọn N từ 6 đến 10 sao cho cả lượt chạy vừa khung **14:00–15:00** và đủ công chấm 4N lượt. Nếu 6 đoạn và clip chính vẫn vượt 60 phút, bỏ nhánh tùy chọn, đo lại hoặc hẹn giờ giao bổ sung trước BG66. Giữ mốc khóa quan sát lúc 14:00.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:00 · CV59 / BG57 | **Bình** → Chiến | Rà D1 Waymo đa camera, kiểm đọc ảnh ngoài Day01 và mở lại khung trên ba nguồn. | Bản kê ba nguồn, ảnh đúng góc, kết quả từng khung và lỗi hoặc lý do bị chặn. | Kiểm ảnh sai camera, thiếu tệp và lệch mốc. Khi ảnh đơn thiếu đồng hồ, giữ snapshot và thời gian null. |
| 14:00 · CV57 / BG58 | **Chi** → Học | Rà mô tả tĩnh Waymo, đầu ra VLM và mẫu vi/en. Giao lệnh trích tác nhân, hành động, mốc, mất dấu và khung chứng minh trên mẫu tập dượt trước BG59 để cung cấp bằng chứng độc lập cho C2 và gate.py. | Mô tả có camera, khung, lệnh trích sự kiện độc lập kèm nguồn/mức hỗ trợ, ý cần loại, phần chưa rõ và chi phí sửa tay. | Ảnh đơn không chứng minh chuyển làn hoặc phanh. Mọi ý giữ lại và trường `event_intervals` có căn cứ độc lập ngoài C1. |
| 15:15 · CV58 / BG59 | **Chiến** → Chi | Kiểm văn bản, ảnh và điều kiện Q1/Q4 (kiểm đủ nguồn bằng chứng `event_intervals` từ CV57/CV59). Tìm trên Waymo. Cùng Bình đo VLM nhỏ, CLIP và lệnh trích sự kiện. Cân nhắc SigLIP 2. | Ba biên bản kiểm tích hợp kèm mức hỗ trợ nhãn sự kiện. Ghi thời gian trích sự kiện, nạp và chạy từng mô hình (một lượt đầu, ba lượt lặp), RAM đỉnh và số khung. | So điểm TF-IDF tính lại và cực đại CLIP. Mở được cả ca chọn và ca loại. Tách thời gian nạp khỏi suy luận. |
| 16:00 · CV60 / BG60 | **Học** → Chiến | Rà ba nguồn, bốn phiếu, lỗi P1 và thời lượng. Chọn cấu hình và số đoạn N theo số đo BG59. | Quyết định theo nguồn, ba phép kiểm, dự toán chạy N đoạn và một clip chính trong 60 phút, 4N lượt truy xuất và hai phiếu mù. | Chỉ chạy khi phép kiểm tương ứng đạt. Nếu 6 đoạn và clip chính vẫn quá giờ, bỏ nhánh tùy chọn, đo lại hoặc hẹn giao bổ sung trước BG66. |

**Học chốt ngày 15.** Mỗi nguồn có kết quả hai chiều hoặc lý do chặn và lịch thử lại. Rà đủ bốn phiếu, ba phép kiểm và chi phí trước khi chốt kho.

**Nếu vướng.** Nếu thiếu RAM hoặc quyền dùng trọng số, giảm số khung và ghi thành cấu hình khác. Duy trì đối chứng CPU. Lượt chưa chạy vẫn mở, hẹn kiểm lại ngày 16. Hạ tầng lớn hơn là câu hỏi dành cho mentor.

<a id="tuan-4"></a>

## Tuần 4 · Thử từ ảnh, chấm và diễn tập

<a id="ngay-16"></a>

### Ngày 16 · Khóa kho và quan sát

Bình chuẩn bị trước 09:00 danh sách mã trung tính từ các nguồn có quyền. Tách riêng kho truy xuất, một clip chính và một clip dự phòng cho RQ3. Loại trùng video gốc, góc, cửa sổ và bản cắt giữa các lô độc lập, hai cảnh ngày 11, lô tập dượt và eval. Cặp thử dương/âm phải có căn cứ hai chiều. Nếu thiếu, đổi trước khi chạy rồi khóa lại.

<a id="kho-truy-xuat"></a>

**Kho truy xuất gồm 6–10 đoạn.** Bắt đầu với 6 đoạn, trong đó có hai đoạn cùng nguồn để đối chiếu qua vạch và đứng chờ suốt đoạn. Mở rộng tới 10 khi đủ công. Khóa thứ tự và hai ý định Q1/Q4 tại BG61 (giữ dự toán 24–40 lượt; dùng D05/D06, D09/D10 trong hồi quy riêng và không suy kết quả giả lập sang kho thật; nếu muốn đo thêm ý định trên kho thật phải khóa ngay từ BG61, mỗi ý định thêm tăng 2N lượt cá nhân). Chỉ dùng chung đáp án nếu bản vi và en tương đương. Mỗi cặp phụ trách cả hai ý định cho từng đoạn được giao.

| Đoạn theo thứ tự đã khóa | Người chấm riêng | Số đoạn nếu kho có 6 đoạn |
|---|---|---|
| 1, 4, 7, 10 nếu có | Chi và Bình | 2 |
| 2, 5, 8 nếu có | Bình và Chiến | 2 |
| 3, 6, 9 nếu có | Chi và Chiến | 2 |

1. Ngày 16, trước 14:00, mỗi người lưu timeline từ nguồn cho các đoạn của mình. Chi và Chiến lưu thêm quan sát trên clip chính. Học kiểm đủ bản trước khi Bình chạy mô hình. Trước đó chỉ dùng mẫu tập dượt để chỉnh lệnh.
2. Bình sinh C1 một lần cho mỗi đoạn và clip chính. Sau khi khóa quy tắc, tạo C2 từ cùng C1 trên **toàn kho**. Lưu phiên bản, ngôn ngữ, văn bản sau lọc, khung, điểm ảnh và lý do bản rỗng. Với kho truy xuất, chạy tự động và giữ kín nội dung sinh, nhãn, điểm và lý do kể cả với Bình cho tới khi Học khóa đủ phán xét. Các bước kiểm nội dung trước đó chỉ dùng mẫu tập dượt. Tách tệp đáp án khỏi đầu vào. CLIP và VLM chỉ nhận dữ liệu được phép cho nhánh đó.
3. Ngày 17, sau khi chương trình lưu kín hạng, mỗi người ghi mức phù hợp, mã sự kiện, biên, phản chứng và phần chưa rõ. Với N đoạn, cần 2N cặp và 4N lượt cá nhân, tức 24–40 lượt. Mỗi ý định thêm cần thêm 2N lượt. Tính thêm bản dịch lệch nghĩa. Học đối chiếu đủ cả các đoạn ngoài Top K rồi mới cho mở hạng. Không coi đoạn nền là ca âm.
4. Học lưu [qrels dev](T4-04/phieu-cham/qrels.schema.json) theo phiên bản nguồn, giữ bảng nối đủ năm khóa D1. Chỉ ghi `exhaustive_pool_judged=true` khi đã xét hết. Thiếu C2, phán xét hoặc còn `unknown` ảnh hưởng điểm thì báo phạm vi, độ trễ và số còn thiếu, hoãn chỉ số liên quan. Chỉ công bố hạng sau khi khóa đủ phán xét. Thiếu quyền hoặc không đủ cặp thì giữ phép thử ở mức kiểm kỹ thuật.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 09:30 · CV64 / BG61 | **Học** → Chi | Khóa kho 6–10 đoạn, cặp thật cùng nguồn, một clip chính và một dự phòng. Giao thứ tự đoạn và cặp chấm. | Danh sách Q1/Q4, thiết kế RQ1–RQ3, phân công 2N cặp và 4N lượt, điều kiện mở hạng. | Tách lô tập dượt, kho, clip mù và eval. Rà quyền, trùng cảnh và hạn khóa quan sát. |
| 11:00 · CV61 / BG62 | **Chi** → Chiến | Chốt prompt trung tính, đầu vào H1 và cách tách mệnh đề trên mẫu tập dượt. Lưu quan sát được giao trước 14:00. | Lệnh VLM và ví dụ ảnh đầu, chuỗi có cùng mốc đầu. Lưu riêng bản quan sát. | Không dùng caption, đáp án hay nhãn. Người chấm chưa xem C1/C2 thật. |
| 11:30 · CV62 / BG63 | **Chiến** → Chi | Khóa câu vi/en và cách gộp điểm CLIP. Kiểm bộ đọc và xếp hạng kín trên mẫu tập dượt. Lưu quan sát trước 14:00. | Cấu hình K và RRF, ánh xạ khung, lệnh lưu hạng không hiển thị nội dung và điều kiện thử SigLIP 2. | Kiểm khóa ảnh, câu cùng nghĩa và khả năng tách hạng khỏi gói chấm. Giữ đường CPU. |
| 15:00 · CV63 / BG64 | **Bình** → Chiến | Sau khóa quan sát lúc 14:00, chạy kín VLM, CLIP từng khung và lệnh trích sự kiện độc lập (CV57) trên kho đã khóa và clip chính. Ghi rõ nhãn tự trích, nhãn nguồn hoặc nhãn tay. | Giữ C1 gốc, bằng chứng sự kiện và bảng nối riêng. BG64 chỉ giao mã trung tính, mức hỗ trợ, số bản, mã băm, thời lượng và tình trạng ảnh. | Chiến kiểm độ phủ và thời gian thực chạy so với BG60. Bình tự kiểm khung trong vùng riêng. Không dùng qrels, phiếu riêng hoặc C1 chứng minh chính C1. |

**Bình chốt ngày 16.** Đủ timeline theo cặp và bản kê mã trung tính. Bình giữ kín C1 và điểm ảnh. Chiến chỉ nhận xác nhận độ phủ.

**Nếu vướng.** Chưa đủ hai bản quan sát thì dừng lượt liên quan. Nếu đến 15:00 còn thiếu C1, điểm ảnh hoặc bằng chứng sự kiện, giữ BG64 mở. Ghi số đoạn đủ, phần thiếu và giờ thử lại trước BG66. Giữ nguyên kho đã khóa. Dưới 6 đoạn chỉ kiểm liên kết. Không thay C1 bằng câu theo mẫu.

<a id="ngay-17"></a>

### Ngày 17 · Nối hai PoC trên kho dev

Chi thử lọc trên mẫu tập dượt. Bình chạy tự động, giữ riêng C1, C2, nhật ký loại và bảng nối nhánh. Với kho RQ1/RQ2, cả ba người chỉ thấy nguồn và tình trạng kỹ thuật cho đến khi khóa qrels. Bình được xem riêng hai nhánh của clip RQ3 vì không chấm clip này. Chiến chỉ nhận lệnh, mã trung tính và bản kê kỹ thuật. Từ 13:00 chạy tự động, lưu kín hạng trước 13:45. Ba người hoàn tất phán xét trước 15:00. Học kiểm số lượng và khóa bản đối chiếu trước khi xem hạng. Nếu chưa đủ, BG67 chỉ giao mã băm và tình trạng chạy. Học kiểm nhật ký đã che nội dung. Không mở nhánh RQ3.

<a id="rq1"></a>

**Khi nào có thể đánh giá tác động của CLIP?** Ở BG67, Chiến đếm số ứng viên riêng biệt còn lại sau kiểm điều kiện và gộp trùng, trước khi cắt Top K, cho từng câu, ngôn ngữ và cấu hình. So hai cách xếp hạng trên cùng tập ứng viên. Nếu tập khác nhau, ghi rõ chênh lệch độ phủ và tìm nguyên nhân trước khi quy kết cho điểm ảnh.

| Số ứng viên còn lại | Kết luận được phép cho RQ1 |
|---|---|
| 0 hoặc 1 | Chỉ kiểm tích hợp, lý do trả rỗng hoặc kết quả duy nhất và độ trễ. Chưa thể kết luận CLIP cải thiện thứ hạng. |
| 2 hoặc 3 | Có thể so hạng đầu ở K=1. Nếu cả hai cách trả đủ ứng viên, đổi thứ tự không làm thay đổi tập Top 3. |
| Từ 4 trở lên | Có thể so cả K=1 và K=3. Đối chiếu phần tử vào, ra Top K và điểm với qrels đã khóa trước khi kết luận. |

Vẫn báo các chỉ số dev tính được trên toàn bộ câu đã khóa. Ghi riêng số câu có thể phân biệt hai cách xếp hạng ở từng K. Không bỏ câu khó hoặc đổi kho sau khi xem hạng.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV65 / BG65 | **Chi** → Bình | Giao quy tắc lọc C1 thành C2 trên mẫu tập dượt. Sau khi lưu hạng kín, chấm riêng các đoạn được giao trước 15:00. | Bộ lọc, ca mất dấu, cách ghi công sửa tay và xác nhận lưu phán xét cho Học. | Chỉ giữ ý có nguồn độc lập từ cùng bản nháp. Chi không xem nội dung hay mã nhánh thật. |
| 13:00 · CV67 / BG66 | **Bình** → Chiến | Tạo C2 tự động toàn kho và clip chính. Lập **hai chỉ mục riêng** cho kho truy xuất: nhánh `C1` cách ly ngoại tuyến (cho E1/E2) và nhánh `C2` (cho E3/E4), tách hẳn clip mù RQ3. Giữ kín nhật ký loại. Sau khi lưu hạng, chấm phần được giao trước 15:00. | BG66 giao hai chỉ mục tách biệt (`C1` ngoại tuyến, `C2`) qua lệnh chạy kín và bản kê độ phủ. Bình giữ riêng hai bản ẩn mã và bảng giải mã clip RQ3. | Chiến chỉ kiểm số khóa, phiên bản và mã băm. Bình kiểm ý giữ, ý loại và khung trên clip RQ3. Chỉ mở nội dung kho sau khi khóa qrels. |
| 15:30 · CV66 / BG67 | **Chiến** → Học | Chạy kín RQ1 trên `C2` (chữ, ảnh, gộp, tráo ảnh) và chạy kín RQ2 trên **hai cặp tách biệt**: `E1/E2` trên cùng chỉ mục `C1` ngoại tuyến và `E3/E4` trên cùng chỉ mục `C2` (cùng tập ứng viên và điểm trước kiểm trong từng cặp), lưu hạng trước 13:45 rồi chấm phần được giao trước 15:00. Chỉ mở hạng sau khi Học khóa qrels. | Hạng K=3 và K=1 cho RQ1 và hai cặp RQ2. Nếu chỉ chạy `C2`, ghi `E1/E2 chưa đo`. Kèm số ứng viên sau kiểm và gộp theo câu, ngôn ngữ và cấu hình, thời gian và mã băm. | RQ1 cần ≥ 2 ứng viên để so Top 1 và ≥ 4 để so thành phần Top 3. RQ2 giữ cùng ứng viên và điểm trước kiểm trong từng cặp. Thiếu phiếu chỉ nhận mã băm và nhật ký đã che. |
| 16:00 · CV68 / BG68 | **Học** → Chi | Khóa phán xét độc lập trước khi mở hạng. Kiểm bước tiền đối chiếu khóa D1, camera, vai và bảng nối camera của Bình trước khi tính D3. Rà hai PoC trên cùng cặp thật, H1, RQ1–RQ3 và điều kiện gán hiếm. | qrels dev theo nguồn, bảng nối camera/vai riêng, độ phủ, bất đồng, lý do hoãn và bằng chứng mở lại ca dương, âm. | Rà đủ 4N lượt, kể cả ngoài Top K. Dự đoán sai camera/vai giữ nguyên trong bảng hạng để tính lỗi. Giữ rare_tag=null khi thiếu căn cứ. Giữ kín lô mù đến ngày 18. |

**Chiến chốt ngày 17.** Mỗi đoạn có C2 và điểm ảnh. Đủ hai phán xét mỗi cặp trước khi mở hạng. Truy từ kết quả về văn bản và khung của hai vế. Ghi rõ phần hoãn.

**Nếu vướng.** Chưa khóa đủ phán xét thì giữ hạng kín, chuyển đối chiếu sang ngày 18 và hoãn điểm. Nếu thiếu C2 hoặc ảnh cùng phạm vi, báo riêng nhánh còn chạy được. Không dùng chênh lệch E0 với E4 để kết luận ảnh có ích.

<a id="ngay-18"></a>

### Ngày 18 · Chấm mù và phân xử

Bình giao hai bản ẩn mã theo thứ tự xáo riêng cho từng người. Không kèm tên nhánh, nhật ký lọc, điểm, hạng, đáp án hay tên tệp gợi ý. Chi và Chiến chấm độc lập trên nguồn. Trước 13:30, cả hai lưu phiếu và gửi xác nhận cho Bình. Lúc 14:30 Bình mới chuyển khóa cho Học nếu đủ hai bản. BG71 lúc 15:00 là mốc giao tổng hợp, không kéo dài hạn khóa phiếu.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 13:30 · CV69 / BG69 | **Chi** → Bình | Chấm mù hai bản ẩn mã trên clip chính. Rà từng ý, phần bị bỏ sót, H1 và khuyến nghị Ego riêng. | Phiếu Chi có nguồn, đúng, sai, chưa rõ, sự kiện và thứ tự bị bỏ, thời gian chấm. | Xác nhận giờ lưu trước giải mã. Chấm cả bản trống. Không dùng kết luận của bộ lọc làm đáp án. |
| 14:30 · CV71 / BG70 | **Bình** → Chiến | Kiểm hai xác nhận trước 13:30. Mở lại khung, thử ẩn và khôi phục tín hiệu. Chỉ giải mã khi đủ hai phiếu. | Nhật ký khóa và phát lại cho Chiến. Gửi riêng bảng giải mã cho Học lúc 14:30. | Đủ cả Chi và Chiến trước giải mã. Tạo lại đầu ra khi đổi tín hiệu. Không đổi dữ liệu còn lại. |
| 15:00 · CV70 / BG71 | **Chiến** → Học | Lưu kín kết quả ba nguồn trước khi chấm. Khóa phiếu mù trước 13:30 và báo Bình. Giao bảng tổng hợp lúc 15:00. | Phiếu Chiến đã khóa, bảng ba nguồn theo ngôn ngữ, K, ca trả nhầm, từ chối nhầm và lý do rỗng. | Kiểm giờ khóa và phạm vi. Tách dữ liệu giả lập, xuyên ngôn ngữ và ca chưa đủ phán xét. |
| 16:00 · CV72 / BG72 | **Học** → Chi | Sau giải mã, đối chiếu hai phiếu, phân xử trên nguồn và tổng hợp H1, RQ1–RQ3 theo từng nguồn. | Biên bản riêng, lỗi đã sửa hoặc phát sinh, mức hỗ trợ, phần chưa chấm, người sửa và hạn. | Giữ nguyên hai bản gốc. Lượt lộ nhánh chỉ báo có hỗ trợ, không tính là chấm mù. |

**Học chốt ngày 18.** Cả hai khóa trước 13:30, chỉ giải mã khi đủ phiếu. Có kết quả hoặc giới hạn từng nguồn. H1 và từng RQ có số đếm hoặc lý do hoãn.

**Nếu vướng.** Bình đổi sang clip dự phòng chưa lộ và lặp lại từ bước khóa quan sát nếu đủ thời gian. Nếu không, báo lượt có hỗ trợ và để mở RQ3. Ảnh tĩnh chỉ chấm phần quan sát được. Học giao người sửa lỗi trước ngày 19.

<a id="ngay-19"></a>

### Ngày 19 · Hồi quy và diễn tập

Chi rà 16 mục giả lập trong 1–2 giờ, tách riêng phần chấm thật. Chiến chạy hai bộ hồi quy. Nếu có sửa sau ngày 18, khóa bản mới và chạy lại mọi truy vấn chịu ảnh hưởng, kể cả thay đổi IDF do một văn bản đổi. Người chấm theo cặp gốc kiểm lại trước 15:30. Ghi rõ lượt đã biết nhánh. Nếu không kịp, báo kết quả của bản đã chấm và đánh dấu bản mới chưa chấm lại.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:00 · CV74 / BG73 | **Chiến** → Chi | Khóa phiên bản. Chạy poc evaluate ở K=3, K=1 và ẩn tốc độ. Chạy riêng hồi quy Q6–Q12 và REG-01. | Hai báo cáo riêng, lỗi P1-02, hòa điểm, trùng cửa sổ và kết quả tìm kiếm trên kho 6–10 đoạn. | Bộ cũ đủ 11 câu và 2 đối chứng. Ẩn tốc độ làm D10 thiếu bằng chứng. Kiểm lại toàn kho nếu đổi IDF. |
| 14:00 · CV73 / BG74 | **Chi** → Bình | Rà checklist 16 mục CLI trong 1–2 giờ. Hoàn thiện mô tả vi/en cho cảnh ưu tiên và kiểm lại phần đã sửa. | Checklist giả lập riêng và bộ mô tả demo có bằng chứng qua vạch, che khuất hoặc xe máy nhập làn. | Phân biệt D09, D12 và D13. Mỗi mệnh đề truy được về khung. Tách rõ bản sửa tay. |
| 15:00 · CV75 / BG75 | **Bình** → Học | Rà phiên bản, họ câu, camera và trùng cảnh. Kiểm gói chạy lại và danh sách dự kiến cho tuần 5. | Bảng tách dev, regression, eval và độ phủ 12+1. Nhật ký P1-03 và mở lại cảnh demo. | Kiểm ID đổi tên, Q8 khác E04. Giữ các camera, bản dịch và cửa sổ cùng cảnh ở cùng phía. |
| 16:00 · CV76 / BG76 | **Học** → Chi | Rà checklist, chất lượng demo, lỗi sau sửa và dự toán chấm tuần 5. Đề xuất ngưỡng từ baseline dev. | Biên bản rà, ngưỡng còn mở và phút công cho 130, 130, 128 lượt của Chi, Chiến, Bình. | Kiểm mẫu số, DL20 và tIoU. Học phân xử riêng. Tách công lập timeline, dịch, mô tả và chấm lại. |

**Bình chốt ngày 19.** Kiểm 16 mục, hồi quy mở rộng, gói tái chạy và phần cần chấm lại. Dự toán từ phút công thực đo. Chưa mở đáp án eval.

**Nếu vướng.** Nếu sửa mã làm đổi đầu ra CLI, tăng phiên bản rồi chạy lại hồi quy và cập nhật checklist tương ứng. Nếu trùng cảnh hoặc họ câu trong bản kê tuần 5, tách lại trước khi khóa. Học để mở ngưỡng chưa có đủ cơ sở.

<a id="ngay-20"></a>

### Ngày 20 · Tái chạy và nghiệm thu

Chi và Chiến giao lệnh, cấu hình và đầu vào có quyền của cùng phiên bản đã chấm. Bình tái chạy trong môi trường sạch, gồm cả ca dễ nhầm. Học chốt mức đạt [theo từng nguồn](#chuyen-tuan-5), ghi việc cần mentor xác nhận và giữ eval đóng.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV77 / BG77 | **Chi** → Bình | Demo PoC 1 trên cặp thật đã khóa và ca giới hạn. Mở khung cho từng ý. | Lệnh chạy từ ảnh, cấu hình, hai mô tả vi/en, phần Ego và kết luận H1 trong phạm vi đã chấm. | Đúng tác nhân, sự kiện, phản chứng và mốc. Tách nhãn D1, đầu ra máy và phần người sửa. |
| 11:30 · CV78 / BG78 | **Chiến** → Bình | Demo PoC 2 trên cùng cặp và kho đã khóa. Nêu lý do chọn, loại, thiếu bằng chứng và thử D08 riêng. | Lệnh tìm vi/en, văn bản thực nạp, điểm từng ảnh, hạng, khung và lý do cho cả hai vế. | Chạy lại cùng phạm vi. Kiểm điều kiện, trùng trước K và giới hạn về độ hiếm. |
| 14:30 · CV79 / BG79 | **Bình** → Học | Từ gói CV77–78, chạy lại hai PoC trong môi trường sạch có quyền. Kiểm thử chung và tách gói công khai. | Biên bản tái chạy từ ảnh, đối chiếu với bản đã chấm, sai khác, test đạt, bỏ qua và lỗi. | Khớp phiên bản, nguồn, camera, đoạn, mốc, hạng và lý do. Gói công khai không chứa dữ liệu hay phiếu riêng. |
| 16:00 · CV80 / BG80 | **Học** → Bình | Chốt từng nguồn và toàn nhóm theo bảng nghiệm thu. Xác định phần đủ điều kiện đề xuất đánh giá và việc còn mở. | Biên bản ngày 20, D3 theo nguồn, dự toán, người xử lý, hạn, nội dung cần mentor xác nhận. | Mỗi kết luận gắn mã minh chứng. Tách duyệt nội bộ và phê duyệt mentor. Chưa mở eval. |

**Học chốt ngày 20.** Có lệnh tái chạy, kết luận theo nguồn, D3 dev, chi phí, hạn xử lý lỗi và việc cần mentor. Chỉ đề xuất đánh giá trong phạm vi có bằng chứng.

**Nếu vướng.** Nếu thiếu bằng chứng bắt buộc, ghi phạm vi có thể tích hợp và việc phải làm lại trước khi đánh giá. Không công bố điểm nghiệm thu hoặc tự ghi mentor đã nhận hồ sơ.

<a id="kiem-tra"></a>

## Cách kiểm tra dùng chung

<a id="tich-hop"></a>

### Ba phép kiểm tích hợp trước khi chạy lô chính

Bình giao bản kê khung theo năm trường `dataset_id, dataset_version, scene_id, sensor_id, segment_id`, chỉ số khung và mốc. Chi giao định dạng, tệp mô tả tập dượt và lệnh trích bằng chứng sự kiện độc lập theo khóa đó cùng mã lượt, phiên bản, ngôn ngữ, tác nhân, mệnh đề, nguồn và mức hỗ trợ. Với lô chính, Bình chạy kín lệnh của Chi và giữ kín đầu ra. Nếu chưa có trích xuất tự động từ ảnh (chỉ dùng nhãn nguồn hoặc nhãn tay), ghi rõ mức có hỗ trợ và không xác nhận tự động hoàn toàn tại BG79–80. Mỗi tổ hợp khóa, nhánh và ngôn ngữ nhận đúng một bản. Kiểm D1 có đủ tác nhân, mốc và phản chứng trước khi chạy. Không chép đáp án từ phiếu vào D1, không dùng C1 để chứng minh chính C1 và không thêm trường vào D1. Chiến lưu chuỗi thực nạp, điểm trước kiểm và lý do từng ứng viên. Tách kho dựa vào nhãn, kho mô tả máy và bản sửa tay.

| Kiểm ở BG59 | Thử thay đổi có kiểm soát | Đủ điều kiện đi tiếp |
|---|---|---|
| Văn bản | Giữ D1 và câu cố định. Bỏ một ý có từ khóa phân biệt trên bản sao. Lập lại chỉ mục rồi thay riêng đề xuất Ego ở lượt khác. | Khớp phép tính TF-IDF trực tiếp trên hai bộ văn bản, điểm thay đổi như dự kiến khi bỏ ý. Đổi đề xuất không đổi điểm hoặc hạng. |
| Ảnh | Dùng clip ngoài Day01. Thử thiếu ảnh, sai camera, sai mốc và đổi ảnh. | Cực đại CLIP khớp bảng từng khung. Không dùng ảnh khác bù tệp lỗi. Tách khung điểm cao khỏi khung xác nhận sự kiện. |
| Điều kiện | Cùng truy vấn trên cặp qua vạch và đứng suốt. Thử thêm mất dấu. Ngày 15 dùng worksheet, ngày 17 lặp trên cặp thật. | Q1 chọn người qua vạch, Q4 chọn người đứng suốt. Có phản chứng khi loại, thiếu căn cứ thì chưa rõ. Mở lại được cả hai vế. |

**Bốn mốc quyết định.** Ngày 12 cần bốn phiếu và baseline. Ngày 15 cần ba phép kiểm trên mẫu tập dượt. Ngày 17 cần truy ngược cả cặp thật và đủ phán xét để báo điểm. Ngày 20 cần tái chạy từ ảnh. Nếu trượt mốc, ghi người xử lý và hạn theo từng ngày, chỉ tiếp tục phần độc lập.

<a id="hoi-quy"></a>

### Phần cần triển khai để người khác chạy lại được

Mỗi thay đổi kỹ thuật dưới đây thuộc mã việc đã giao. Bàn giao gồm mã hoặc cấu hình tái hiện, lệnh chạy, kết quả thử đúng và đối chứng. Với lỗi mới, giữ ca tái hiện trước khi sửa. Tách thư viện mô hình khỏi lệnh CPU mặc định.

| Người thực hiện | Hạn và phần cần nối | Cách kiểm tối thiểu |
|---|---|---|
| Bình | CV43, CV47, CV51, CV55 kiểm adapter, video và gói `states.tar.gz` của CoVLA trên máy được phép. CV59, CV63, CV67 nối ảnh, chỉ mục và phát lại. | Dùng [bundle](../poc/ingest.py) có kênh gắn nguồn, phiên bản, cảnh, tham chiếu và thời gian. `--approved-local-scenes` hiện không đưa kênh vào PoC. Kiểm sai khóa, lệch đồng hồ, mất mẫu và thiếu kênh. |
| Chi | CV49 thử VLM, CV53/57 đối chiếu theo nguồn, CV61/65 giao lệnh và quy tắc lọc để Bình chạy. CV73 chuẩn bị demo vi/en. | Kiểm một ca thấy rõ thứ tự và một ca mất dấu. Tách C1, C2 và bản sửa tay, lưu cả lần sinh rỗng. |
| Chiến | CV50/54 mở rộng `poc/search.py`, gom quy tắc từ `T4-03/evidence.py` vào `poc/gate.py`. Nối vận tốc thật tại [motion](../poc/events.py). CV58/62/66 tích hợp chữ và ảnh. | Giữ tương thích import [test_phase1.py](T4-03/test_phase1.py). S-C giả lập kiểm riêng. Kênh thật phải khớp nguồn, mốc và đơn vị trước khi xét Q9. Không dùng mốc giả lập cho CoVLA. |
| Học | CV52/56 kiểm ca giả lập và mẫu số. CV64/68/72 giữ qrels và bảng đối chiếu riêng. CV76/80 rà hồi quy và D3. | Tính tay một câu có đáp án, một ca bị loại hết và một ca thiếu căn cứ. Ghi từng ý, bất đồng và lý do phân xử. |

**Hai bộ hồi quy tại BG55, BG56 và BG73.** Giữ nguyên [collect](../poc/development.py), [evaluate](../poc/evaluation.py) và [đáp án D3](../poc/dev_reference.json) cho bộ chuẩn 3 mô tả và 13 câu D tiếng Việt. Chiến giao thêm lệnh chạy riêng, fixture, đáp án, phiên bản và báo cáo theo mã cho Q6–Q12 và D01–D13 vi/en. Kiểm **toán tử giao dương hai người** trên sự kiện giả lập như bộ test hiện có, **không dùng câu hỏi, bản dịch hay đáp án họ E19/H17 của tập eval** để chỉnh bộ hiểu câu hoặc trọng số (nếu đã dùng toàn bộ ý định đó cho dev thì phải thay thế hoặc tính lại mẫu số trước khi khóa tuần 5). Báo REG-01 riêng. Không đưa các ca bổ sung vào mẫu số 11 câu của CLI hoặc 36 lượt eval. Học đối chiếu kết quả từng bộ với đáp án riêng của bộ đó. Nếu thiếu lệnh, đáp án hoặc sai hành vi thì giữ phần mở rộng ở trạng thái chưa đạt.

**Vận tốc Ego.** Hiện `motion` chỉ nhận S-C giả lập. Bình đo độ lệch và khai báo căn cứ đồng bộ. Chiến kiểm đường nhận dữ liệu thật bằng ca đúng đồng hồ, sai nguồn, lệch mốc và thiếu kênh. Với D10 trên riêng S-C, giảm tốc phải khớp, ẩn tốc độ trả `insufficient_evidence`, tốc độ đều trả `no_match`. Q9 cần thứ tự hai mốc bắt đầu. Không suy vận tốc từ caption. Đây là các đầu ra cần phát triển.

### Đường chạy đã có

Dùng [môi trường Python 3.10](../poc/README.md) từ gốc repo. Các lệnh sau chỉ kiểm chứng cơ chế trên dữ liệu giả lập. Khi sửa mã dùng chung, chạy thêm [đủ các nhóm test](../AGENTS.md#kiem-tra), gồm phép đối chiếu năm khối JSON Chương 9.

```powershell
python -B -X utf8 -m poc validate
python -B -X utf8 -m poc describe --scene S-C
python -B -X utf8 -m poc search --query D08 --top-k 3
python -B -X utf8 -m poc replay --scene S-R
python -B -X utf8 -m poc search --query D09
python -B -X utf8 -m poc search --query D10 --hide-speed
python -B -X utf8 -m poc search --query D12
python -B -X utf8 -m poc evaluate --top-k 3
python -B -X utf8 -m poc evaluate --top-k 1
python -B -X utf8 -m poc evaluate --top-k 3 --hide-speed
foreach ($lang in 'vi','en') {
    foreach ($q in 'Q1','Q4') {
        python -B -X utf8 -m poc search --fixture worksheet --lang $lang --query $q
    }
}
$report = Join-Path $env:TEMP ("team4-dev-" + [guid]::NewGuid() + ".json")
$sheet = Join-Path $env:TEMP ("team4-review-" + [guid]::NewGuid() + ".json")
python -B -X utf8 -m poc evaluate --top-k 3 --raw --out $report
python -B -X utf8 -m poc review --top-k 3 --out $sheet
Write-Output $report, $sheet
```

Tại mốc xuất phát, D08 trả S-R, mở khung f02 ở giây 2. Ẩn tốc độ làm D10 thiếu bằng chứng. Đối chiếu [P1-01 đến P1-03](Team4_Research_and_Technical_Design.md#p1) trên bản bàn giao. Kiểm riêng toán tử giao dương giữa hai người trên sự kiện giả lập và hồi quy REG-01 về đứng suốt đoạn. Giữ kín câu hỏi, bản dịch và đáp án họ E19/H17 cho eval.

Với worksheet, Q1 chỉ trả SIM-A, Q4 chỉ trả SIM-B ở cả hai ngôn ngữ. D09 thiếu bằng chứng, D12 cần hỏi lại. Trong `run.items` của báo cáo thô, D05, D06, D13 lần lượt chọn S-N, reverse và red-moto trên các phạm vi riêng. Chi tạo một checklist hồi quy 16 mục. Điền `reviewer`, `ratings` và căn cứ trong `note` rồi chạy `python -B -X utf8 -m poc evaluate --top-k 3 --review $sheet`. Giữ null khi chưa chấm. Checklist này tách khỏi bốn phiếu ngày 12 và hai phiếu mù ngày 18.

| Phần cần làm trong Phase 2 | Giới hạn hiện tại và cách kiểm đầu ra mới |
|---|---|
| D1 và mở lại nguồn | [Bộ đọc](../poc/ingest.py) kiểm D1 0.4. Mỗi đoạn có nguồn, phiên bản, cảnh, camera, đoạn. Dùng µs nguyên và khoảng nửa mở. [Replay](../poc/storage.py) có thể chỉ trả mốc. Bình cần giải mã khung gốc hoặc mở ảnh đúng góc, lưu sai lệch thực đo và chủ động kiểm/tải bổ sung gói `states.tar.gz` của CoVLA (từ Ngày 11–13) để có vận tốc Ego đồng bộ cho Ngày 14. Ảnh đơn thiếu đồng hồ dùng `snapshot` và thời gian `null`. |
| PoC 1 | [Mô tả](../poc/describe.py) hiện dựa vào quan sát đã có. Bản mới phải chỉ được tác nhân, hành động, đối tượng, mốc và bằng chứng cho từng ý. Người rà xét khuyến nghị Ego ở mức hành vi riêng. Không đưa khuyến nghị, dự đoán hoặc `source_rule_summary` vào xếp hạng hay điểm quan sát. |
| PoC 2 | [Tìm kiếm](../poc/search.py) nhận Q1–Q5 song ngữ. D01–D13 dùng câu tiếng Việt kể cả khi chọn `--lang en`. CV54 cần kiểm cả văn bản thật của câu hỏi và mô tả cho bốn chiều ngôn ngữ. Chiến chuyển quy tắc Q11, toán tử giao dương hai người và REG-01 từ [evidence.py](T4-03/evidence.py) sang [gate.py](../poc/gate.py) (không dùng câu/đáp án họ E19/H17 của eval để phát triển), mở rộng Q6–Q12 và thêm câu tiếng Anh cho D01–D13. [Thử MiniLM cũ](T4-02/run_week2.py) giới hạn ở A/B. [CLI CLIP](../poc/__main__.py) chỉ nhận Day01. Ngày 13 thử clip mới, tuần 4 mở rộng sang kho 6–10 đoạn dev. Giữ đối chứng TF-IDF. |
| Tình huống ưu tiên | Tìm người lộ ra rồi qua vạch và xe máy nhập làn trước Ego, kèm ca đảo thứ tự, sai người hoặc sai vị trí. [Schema](Nghien-cuu/scene.schema.json) và [bộ phân loại](../poc/scenarios.py) hiện chỉ nhận mã hiếm `occluded_entry`. Theo dõi xe máy nhập làn như một tình huống riêng. Chưa khóa quần thể, ngưỡng và cỡ mẫu tối thiểu theo nguồn thì giữ `rare_tag=null`. |
| D3 | [Phiếu CLI](../poc/development.py) áp dụng cho ba cảnh giả lập và D01–D13 tiếng Việt. Chi rà theo [hướng dẫn](../poc/README.md). Cảnh thật dùng [phiếu D1 0.4](T4-04/phieu-cham/phieu-dev-D1-0.4.md) và [qrels dev](T4-04/phieu-cham/qrels.schema.json) tách khỏi chỉ mục. |

<a id="ghep-d3"></a>

### Kiểm ghép trước khi tính D3

Áp dụng từ **BG48 ngày 12**, kiểm lại tại **BG56 và BG68**. [Hàm `score_single_query_ranking`](T4-04/check_integrity_and_metrics.py) hiện ghép theo đoạn và có thể kiểm tIoU. Hàm chưa tự phân biệt người hoặc camera trong cùng mã đoạn. Gọi trực tiếp có thể cho điểm nhầm.

1. Sau khi khóa phiếu và qrels, Học lập bảng ghép riêng theo từng hạng. Bình rà năm trường khóa D1, gồm cả `sensor_id`. Học đối chiếu nhãn, chủ thể, đối tượng, lần xảy ra và mốc. Ghép một lần cho mỗi `gt_event_uid`. Giữ nguyên schema qrels 0.1 và bản hạng gốc.
2. Trước khi báo điểm, dùng cùng một đáp án giả lập có biên rõ và thay riêng từng yếu tố. Ở K=1, ca đúng hoàn toàn phải được 1 lần khớp. Ba ca sai người, sai camera và tIoU = 0,2 đều phải được 0. Đặt thêm kết quả đúng ở hạng 2 để kiểm rằng lỗi hạng 1 vẫn chiếm chỗ.
3. Khi chưa có cách tính tự động qua đủ bốn ca, Học tính tay từ bảng ghép và Bình kiểm lại. Ghi rõ cách tính. Nếu thiếu căn cứ ghép hoặc chưa xác minh được kết quả, hoãn chỉ số liên quan và lưu lý do. Khi sửa cách ghép, tính lại các lượt bị ảnh hưởng trên bản hạng đã khóa.

### Chấm và so sánh

- **Khóa trước khi chấm.** Ghi phiên bản nguồn, câu, cấu hình, thiết bị, K, thời gian và mức hỗ trợ. Giữ hai bản gốc của từng cặp. Học phân xử trên nguồn và lưu biên bản mới. Sai đáp án thì tăng phiên bản và chấm lại tất cả lượt bị ảnh hưởng.
- **Rà thủ công.** Chấm tính đúng và đủ của mô tả, mức phù hợp của truy xuất theo [§11.2](Team4_Research_and_Technical_Design.md#ch11). Phân biệt chưa chấm, đã xem nhưng chưa rõ, có phản chứng và không áp dụng. Tách câu ngoài phạm vi, câu cần hỏi lại, thiếu căn cứ và đã loại hết. Đo phút lập timeline, phút mỗi cặp, phút chấm mô tả và công phân xử riêng.
- **Đo dev.** Áp dụng [quy tắc ghép D3](#ghep-d3) và tIoU ≥ 0,5 khi hai biên rõ. Gộp trùng trước Top K. Precision@K chia cho K kể cả khi trả thiếu, Recall@K chia cho số đáp án đúng riêng biệt đã xác định. Mẫu số bằng 0 ghi N/A, chưa đủ phán xét thì hoãn điểm. Báo accuracy kèm số ý chưa rõ, độ đầy đủ sự kiện và tính nhất quán thời gian theo DL20, gồm cả quan hệ bắt buộc bị bỏ sót. [Quy tắc tính](Team4_Research_and_Technical_Design.md#metrics).
- **Chọn cấu hình.** K chính là 3, báo thêm K=1 để lộ lỗi hạng đầu khi kho chỉ có hai cảnh. Tuần 4, dùng 6–10 đoạn để kiểm cả các kết quả ngoài Top 3. Giữ TF-IDF nếu hòa hoặc chưa đủ số đo. Chỉ đề xuất đổi khi Recall@K tăng, Precision@K không giảm, số ca âm trả nhầm không tăng và máy đáp ứng. Báo thêm từ chối nhầm, số trả, lý do sai và chi phí. Nếu máy chạy ổn định CLIP ONNX trong ngày 15, thử thêm tùy chọn `SigLIP 2 Base` cho truy vấn ảnh tiếng Việt. Nếu thiếu tài nguyên thì ghi lý do và giữ CLIP làm mốc. Qwen4 chỉ khảo sát. Chưa cần đổi chỉ mục hoặc đợi GPU.

### Bảng đối chứng cần bàn giao

Mỗi cặp ghi rõ hai kết quả, số ca chấm được, chênh lệch, ca được sửa, ca làm hỏng và điều chưa kiểm được. Dùng [quy ước C0–C2](Team4_Research_and_Technical_Design.md#tracks) và [cấu hình E0–E4](Team4_Research_and_Technical_Design.md#paired-runs). Mã cấu hình khác mã truy vấn eval.

| Phép thử | Hai vế cần so | Điều kiện để kết luận |
|---|---|---|
| H1 · Chi | Ảnh đầu và chuỗi khung có mốc trên cùng cảnh thật, cùng câu hỏi | Cả độ đủ sự kiện và tính đúng thứ tự phải tăng. Bác bỏ khi một chỉ số không tăng trên mẫu chấm được. Thiếu mẫu số thì để mở. |
| RQ1 · Chiến | Chỉ chữ với C2 và cùng C2 thêm điểm CLIP (tùy chọn SigLIP 2) qua RRF trên kho 6–10 đoạn. Có lượt chỉ ảnh và lượt tráo ảnh | Giữ nguyên câu, kho 6–10 đoạn, mức hỗ trợ và bộ kiểm. So Recall@K, Precision@K (K=3, K=1) và độ trễ theo [số ứng viên còn lại](#rq1). Thử hằng số RRF 0 và 60 riêng khi đủ điều kiện. |
| RQ2 · Chiến và Bình | E1 với E2 trên cùng chỉ mục `C1` ngoại tuyến; E3 với E4 trên cùng chỉ mục `C2`. Thử riêng bỏ điều kiện thứ tự và kênh Ego | Giữ cùng danh sách lần xảy ra, điểm và hạng trước kiểm trong từng cặp (`C1` tách riêng khỏi `C2`; nếu chỉ chạy `C2`, báo E3/E4 và ghi E1/E2 chưa đo). Đếm trả nhầm, từ chối nhầm và số đúng ở ca dương. Tắt kiểm chỉ để chấm ngoại tuyến. |
| RQ3 · Chi và Chiến | C1 là bản VLM sinh một lần. C2 chỉ giữ những ý của C1 có bằng chứng độc lập | Chi và Chiến chấm mù trên nguồn độc lập, ẩn tên nhánh (Bình giữ bảng nối mã, Học rà và phân xử sau giải mã). Đếm ý sai, ý thiếu căn cứ, câu trống và sự kiện bị sót. Bản sửa tay phải báo riêng. |

<a id="chuyen-tuan-5"></a>

## Nghiệm thu ngày 20 và điều kiện chuyển tuần 5

Bình cập nhật trạng thái từng nguồn ngày 11, 15, 16 và 20 trên trang Nghiệm thu. Giữ lịch sử thay đổi và mã minh chứng trong Chốt ngày. Học điền bảng trong biên bản CV80. Mỗi mục ghi đạt, chưa đạt, chưa thử hoặc bị chặn kèm mã minh chứng. Nguồn mới mở được mẫu ghi “chưa kiểm chứng PoC”. Giữ ảnh, khóa hạn chế và phiếu trên máy có quyền.

| Nguồn | Quyền trên máy và D1 | Mô tả từ ảnh | Tìm vi/en | Mở lại bằng chứng | Phiếu và phạm vi | Người xử lý và hạn |
|---|---|---|---|---|---|---|
| BDD100K MOT | Chờ kiểm máy | Chưa thử | Chưa thử | Chưa thử | Chưa chấm | Bình rà ngày 11 |
| CoVLA | Chờ kiểm máy | Chưa thử | Chưa thử | Chưa thử | Chưa chấm | Bình rà ngày 11 |
| Waymo E2E | Chờ kiểm máy | Chưa thử | Chưa thử | Chưa thử | Chưa chấm | Bình rà ngày 11 |

Xét theo thứ tự dưới đây, dừng ở mức đầu tiên phù hợp.

1. **Chưa sẵn sàng** nếu lẫn tập, lộ đáp án, sai khóa, dùng sai văn bản, bịa hành vi Ego hoặc không tái chạy được kết quả đã báo. Dừng báo điểm bị ảnh hưởng.
2. **Đủ cơ sở đề xuất đánh giá trong phạm vi đã kiểm** khi mở lại được mẫu ở cả ba nguồn, đạt ba phép kiểm, đủ bốn phiếu dev, hai phiếu mù và phán xét toàn kho. Có ít nhất một cặp thật cùng nguồn chạy qua hai PoC. Mô tả từ ảnh giữ đúng tác nhân và sự kiện hoặc phản chứng. Cùng ý định vi/en chọn đúng ca dương và loại đúng ca âm. Bình tái chạy CV79 khớp phiên bản đã chấm. Rà đủ bốn hồ sơ dưới đây.
3. **Đạt một phần** cho các trường hợp còn lại. Nêu nguồn, phần đã thử, rào cản, người xử lý và hạn. Không suy rộng sang nguồn chỉ có metadata hoặc ảnh đơn.

| Hồ sơ ngày 20 | Người giao | Người kiểm | Điều kiện xác nhận |
|---|---|---|---|
| D1 và bằng chứng từng nguồn | Bình | Học | Có phiên bản, máy được phép, khóa, khung mở lại và phần chưa thể xác minh. Cảnh trùng hoặc lộ đáp án phải loại khỏi lượt độc lập. |
| Hai demo D2 | Chi và Chiến | Bình | Chạy lại được từ đầu vào đến mốc nguồn. Tách đối chứng có nhãn, thử từ ảnh và kết quả có người sửa. Thiếu lượt từ ảnh thì phần tự động còn mở. |
| D3 phát triển | Học | Bình | Có kết quả chấm đôi của ba cặp luân phiên, biên bản phân xử của Học, checklist hồi quy CLI tách riêng, bộ cảnh thật mở rộng cho demo, bảng H1 và RQ1–RQ3, thời gian, lỗi, dự toán, kiểm thử và giới hạn. Gắn người xử lý và hạn cho mọi phần còn thiếu. |
| Kế hoạch đánh giá | Học và Chiến | Chi và Bình | Rà [họ câu và cảnh](Phase-1.md#tach-tap), chốt ngưỡng chất lượng sau baseline dev và trước khi mở eval. Ghi riêng nội dung cần mentor xác nhận theo [V17](Team4_Research_and_Technical_Design.md#v17). |

**Dự toán tuần 5.** Với 12 cảnh gốc và 16 ý định, mỗi người chấm 8 cảnh. Chi và Chiến phụ trách cảnh 1–4, Chiến và Bình phụ trách 5–8, Bình và Chi phụ trách 9–12. Mỗi người có 128 lượt. Trên cảnh thứ 13, giữ Chi và Chiến cho cả E17 và E18 để so cùng người giữa hai biến thể. Tổng 194 cặp, **388 lượt cá nhân** gồm Chi 130, Chiến 130, Bình 128 nếu bản dịch tương đương. Học phân xử và tổng hợp riêng. Tính thêm thời gian lập timeline, chấm mô tả, soát dịch và chấm lại. Nếu vượt công, giảm phạm vi trước khi khóa.

Khóa mã, cấu hình, họ và tập trước khi mở eval. Dự kiến 32 lượt truy vấn vi/en thông thường và 4 lượt can thiệp. Báo riêng hai nhóm. Không cộng REG-01, dev, giả lập hoặc thử xuyên ngôn ngữ vào 36 lượt này.

**Quyết định của Lead ngày 20.** Ghi phần được tích hợp tiếp và phần phải thử lại. Nếu chưa đủ phiếu, còn rò rỉ giữa tập, chưa có ngưỡng hoặc thiếu bằng chứng cho phép đo, giữ phép đo đó ở trạng thái chờ. Chỉ mở eval sau bước khóa riêng của tuần 5 theo [lộ trình kỹ thuật](Team4_Research_and_Technical_Design.md#limits).

# Phase 2 · Phát triển và kiểm chứng hai PoC trong tuần 3–4

**Ngày làm việc 11–20 · Nhóm 4 · Cập nhật 30/12/2026.** Từ [mốc Phase 1](Phase-1.md#chuyen-giai-doan) `3abbac9`, bản `85de926` kết hợp lịch của Lead với đề xuất `96b049b` của Chiến. [ADR 0007](../docs/adr/0007-phase2-indexing.md) cập nhật cách dùng dữ liệu, mô hình và công cụ của [ADR 0006](../docs/adr/0006-phase2.md). Giữ 40 cặp CV/BG, giờ và người giao nhận. **CV41–80 và BG41–80 chờ thực hiện.**

[Sơ đồ](../docs/team4-architecture.svg) · [Bốn cải tiến](#kien-truc) · [Chọn dữ liệu](#chon-lo) · [Gán nhãn bán tự động](#gan-nhan) · [Đối chứng RQ2](#doi-chung-rq2) · [Tuần 3](#tuan-3) · [Tuần 4](#tuan-4) · [Chấm độc lập](#phan-cap) · [Ba phép kiểm](#tich-hop) · [Lệnh kiểm tra](#kiem-tra) · [Nghiệm thu](#chuyen-tuan-5)

## Đích của hai tuần

- **Cuối ngày 15**, một thành viên khác mở được hai cảnh dev mới, kiểm tra quy trình chấm riêng và chạy lại mốc so sánh CPU. BDD100K, CoVLA và Waymo E2E mỗi nguồn có một kết quả của từng PoC hoặc lý do chưa chạy và ngày thử lại.
- **Cuối ngày 20**, Bình chạy lại hai PoC trên ít nhất một cặp cảnh thật cùng nguồn. Từ câu hỏi vi/en, mở đúng đoạn và khung chứng minh, giải thích vì sao loại đoạn dễ nhầm và chỉ ra chính xác văn bản dùng xếp hạng. Tách nhãn có sẵn, mô tả từ ảnh và phần sửa tay. Hồ sơ tuần 5 vẫn giữ kín đáp án eval.

<a id="kien-truc"></a>

## Kiến trúc làm việc và bốn cải tiến

| Giai đoạn | Đầu ra và người phụ trách | Khi nào gọi API mô hình? |
|---|---|---|
| Chuẩn bị | Bình kiểm tập con từ Drive hoặc máy. Ưu tiên nhãn có sẵn. Chi thử G053 YOLO26m R2 cho phần thiếu, thử ByteTrack và rà trong CVAT. Bình nối với D1 0.4. Phiếu chấm độc lập chỉ đi vào D3. | Không gọi |
| Lập chỉ mục | Chi thiết kế prompt và bộ lọc. Bình lưu C1 gốc, C2 có bằng chứng và metadata trong SQLite. NumPy lưu vector. PoC 1 xuất C2 và tách đề xuất Ego. | Chỉ sinh C1 khi chưa có bản phù hợp, đã kiểm nguồn và có hạn mức miễn phí |
| Tìm kiếm và phát lại | Chiến phân tích câu, xếp hạng trên kho C2, kiểm chứng, gộp trùng và trả Top K kèm lý do của PoC 2. Học đánh giá hai đầu ra D2 bằng D3. | Không gọi, kể cả khi tìm lại hoặc thiếu caption |

**Ngân sách API 0 đồng.** Dùng **Qwen4-35B-A3B API** làm VLM chính. Từ BG44 ngày 11, Học kiểm dự án Singapore, đúng model, hiệu lực Free Quota Only, hạn dùng và số dư. Kiểm lại trước BG50, BG60 và mỗi lô, kể cả BG79. Chỉ dùng suy luận trực tiếp trong phạm vi miễn phí đã xác minh. Nếu không chứng minh được trần chi phí, hết quota hoặc chưa rõ trạng thái tính phí, dừng gọi. Gemini Free Tier dự phòng theo điều kiện riêng, VLM local chỉ đối chứng hoặc dự phòng. Khóa mã lượt riêng trước khi đổi nhánh, không tự chuyển hoặc trộn kết quả. Duy trì CLI CPU, mô tả theo mẫu và TF-IDF. [Quy tắc chi phí](../docs/adr/0007-phase2-indexing.md#quota)

| Cải tiến | Người thực hiện và đầu ra có thể kiểm |
|---|---|
| 1. Hiểu câu tự nhiên | Chiến làm [parser vi/en](#parser) ở BG51, BG55 và BG73. Học kiểm câu đồng nghĩa, không dấu, đảo thứ tự và phủ định ở BG56. |
| 2. Dùng lại mô tả | Bình kiểm [SQLite C1/C2](#kiem-cache) ở BG49, BG59, BG64 và BG66. Đổi bộ lọc chỉ tạo C2 mới. Đổi ảnh hoặc prompt không được dùng lại C1 cũ. |
| 3. Rà nhãn và xem kết quả | Chi phụ trách CVAT và rà mệnh đề. Bình cùng Chiến nối [Streamlit và phát lại](#review) ở BG70, BG74–75 và BG77–79. Tách dự đoán, bản người sửa và phiếu riêng. |
| 4. Đánh giá hai PoC | Học đối chiếu [bảng ghép D3](#ghep-d3) từ BG48, tổng hợp chất lượng và chi phí ở BG72, BG76 và BG80. Báo đúng phạm vi từng nguồn và mức hỗ trợ. |

**Thứ tự ưu tiên.** Bảo toàn đường chạy CPU, hai PoC, bằng chứng, chấm độc lập và tái chạy từ ảnh. Dành Streamlit tối giản cho demo sau khóa. Nếu BG60 cho thấy thiếu thời gian, hoãn SigLIP 2 Base, ByteTrack, Foxglove và giao diện nâng cao trước. Ghi rõ phần chưa thử. Không tính mở lại cache là tái chạy mô hình.

| Thành viên | Phần chịu trách nhiệm | Tài liệu bắt đầu |
|---|---|---|
| T4-01 · Trần Khánh Chi | PoC 1, G053, CVAT, C1/C2, chấm dev-1 và RQ3 | [Mô tả và H1](T4-01.md#cv09), [tách mệnh đề](T4-01.md#cv29) |
| T4-02 · Dương Minh Chiến | PoC 2, parser, quy tắc sự kiện, chấm dev-2 và RQ3 | [So sánh mô hình](T4-02.md#cv38), [thử vi↔en](T4-02.md#kiem-tra-cheo) |
| T4-03 · Cao Quý Bình | Tập con, CVAT → D1, SQLite, phát lại, chấm dev và giữ mã | [Ánh xạ nguồn](T4-03.md#cv19), [lưu trữ](T4-03.md#cv39) |
| T4-04 · Đỗ Quốc Học | Lead, kiểm quota và tách tập, phân xử và D3 | [Tách tập](T4-04/ho-so-T4-04.md#cv24) và [phiếu chấm đôi](T4-04/phieu-cham/phieu-dev-D1-0.4.md) |

<a id="phan-cap"></a>

### Ai chấm và khi nào được mở kết quả

**Học chỉ kiểm quy trình, phân xử và tổng hợp qrels/D3.** Chi, Chiến và Bình lưu riêng từng bản quan sát trước khi xem nhãn, dự đoán hay đối chiếu với câu hỏi trên cảnh đó. Q1 và Q4 đã được biết từ lúc tập dượt. Chỉ gọi lượt so C1/C2 là chấm mù theo nhánh. Mỗi người dùng một [phiếu D1 0.4](T4-04/phieu-cham/phieu-dev-D1-0.4.md) cho từng cảnh được giao. Bên nhận chỉ kiểm mã lượt, phiên bản, giờ khóa và mã băm cho tới khi đủ bản gốc.

| Đợt | Người chấm | Đầu ra và thời điểm mở |
|---|---|---|
| dev-1 · ngày 11–12 | Chi và Bình | Hai bảng quan sát, hai phiếu Q1/Q4 và mô tả |
| dev-2 · ngày 11–12 | Bình và Chiến | Hai bảng quan sát, hai phiếu Q1/Q4 và mô tả. Ngày 12 khóa đủ bốn phiếu trước 14:00. Học đối chiếu và tính điểm trong khung 14:00–16:00, giao BG48 lúc 16:00. |
| RQ3 · ngày 16–18 | Chi và Chiến | Một clip chính, hai phiếu mù chỉ so C1 với C2. Bình giữ một clip dự phòng chưa lộ, chỉ dùng để thay thế trước khi so. H1 dùng bảng BG50 hoặc lượt bổ sung riêng. |
| RQ1/RQ2 · ngày 16–17 | Ba cặp luân phiên theo [bảng phân công](#kho-truy-xuat) | Hai phán xét độc lập cho mỗi cặp ý định–đoạn. Học đối chiếu trước khi mở hạng. |

Ba cảnh chấm sâu cho **2–2–2 lượt** theo thứ tự Chi, Chiến, Bình. Tính riêng công chấm truy xuất, rà checklist giả lập và sửa lỗi. Nếu clip chính lộ nhánh, ghi nhận lượt hỏng và công đã dùng. Không cộng clip thay thế thành cảnh thứ tư. Khi Chiến chấm, khóa cấu hình và cho chương trình lưu hạng vào tệp kín trước khi điền phần phán xét. Chiến chỉ thấy mã băm và giờ lưu.

## Lịch chung

Mọi giờ theo giờ Việt Nam. Giữ nguyên 40 liên kết CV/BG trong bảng dưới. CV theo người, BG theo giờ nhận. Ví dụ, CV43 giao ở BG41 và CV41 giao ở BG43. Dùng cặp mã cùng hàng khi tra Excel. [BG36–40](Phase-1.md#mentor) vẫn chờ trình mentor.

**Excel cục bộ** nằm tại `output/xlsx/Nhom-4_Phase-2_Ngay-11-20.xlsx` (nằm ngoài Git). Dùng trang **Tổng quan** (chọn ngày 11–20 ở ô `C5`) để xem đầu ra ngày và mục quá hạn, **Công việc** và **Bàn giao** để cập nhật từng mã (mỗi người 10 việc chính và nhận kiểm 10 đầu ra của thành viên khác), **Chốt ngày** để ghi minh chứng và hạn xử lý, và **Nghiệm thu** để theo dõi ba phép kiểm, số lượt chấm, kết quả theo nguồn và bốn cải tiến. Dòng 63–89 của Nghiệm thu theo dõi tuyển đoạn, người rà nhãn, đối chứng RQ2 và điều kiện gọi Qwen. Ghi ngân sách và số đo API riêng theo lượt. Chỉ ghi mã minh chứng và số tổng hợp. Giữ phiếu riêng ngoài bảng.

| Ngày | Kết quả cần có cuối ngày | Người chốt | Công việc | Bàn giao |
|---|---|---|---|---|
| [11 · Khóa hai cảnh dev mới](#ngay-11) | Hai cảnh mới, bốn quan sát, kê nguồn và đích, kết quả kiểm Singapore và Free Quota Only, môi trường G053/CVAT. | Học | CV41–44 | BG41–44 |
| [12 · Chấm đôi và đo baseline](#ngay-12) | Khóa bốn phiếu trước 14:00. Học đối chiếu 14:00–16:00, giao baseline CPU hoặc lý do hoãn lúc 16:00 (BG48). Thử SQLite và Streamlit trên mẫu giả lập. | Học | CV45–48 | BG45–48 |
| [13 · Thử VLM, CLIP và MiniLM](#ngay-13) | Bản kê hướng tới 20–25 đoạn, kiểm CVAT → D1, SQLite và giao diện mẫu. Thử Qwen, MiniLM, CLIP hoặc ghi lý do hoãn. | Chiến | CV49–52 | BG49–52 |
| [14 · Kiểm chứng và vận tốc Ego](#ngay-14) | Nhãn bán tự động trên clip tập dượt, parser vi/en và hai đối chứng riêng về thứ tự và tốc độ. | Chi | CV53–56 | BG53–56 |
| [15 · Rà ba nguồn và tích hợp](#ngay-15) | Rà ba nguồn, ba phép kiểm và quota. Dự toán 60 phút chạy máy, công rà nhãn và số lượt chấm. | Học | CV57–60 | BG57–60 |
| [16 · Khóa kho và quan sát](#ngay-16) | Khóa 6–10 đoạn và hai clip RQ3 riêng. Khóa quan sát trước khi chạy kín. Rà nhãn chéo, giữ bản D1 có phiên bản. | Bình | CV61–64 | BG61–64 |
| [17 · Nối hai PoC trên kho dev](#ngay-17) | Hai chỉ mục C1/C2, Q1/Q4 đủ 4N lượt trước mở hạng. Báo riêng đối chứng thứ tự và Ego. | Chiến | CV65–68 | BG65–68 |
| [18 · Chấm mù và phân xử](#ngay-18) | Hai phiếu mù chỉ chấm RQ3. H1 có bảng riêng. D3 theo nguồn, tách kết quả RQ2 thật và giả lập. | Học | CV69–72 | BG69–72 |
| [19 · Hồi quy và diễn tập](#ngay-19) | Hai bộ hồi quy, kiểm lại gói nhãn và chế độ xem, diễn tập Streamlit, đối soát token. | Bình | CV73–76 | BG73–76 |
| [20 · Tái chạy và nghiệm thu](#ngay-20) | Tái chạy từ ảnh, tách mức hỗ trợ nhãn và phát lại. Nghiệm thu hai PoC, D3 và giới hạn từng phép thử. | Học | CV77–80 | BG77–80 |

**Cách giao nhận.** Lúc 09:00 rà đầu vào. Đến giờ giao, ghi phiên bản, lệnh, mã minh chứng và cách kiểm. Bên nhận xác nhận từng BG sau khi thử được đầu ra. Nếu bị chặn, ghi nguyên nhân, người xử lý và giờ thử lại. Lúc 16:30 người chốt ghi kết luận ngày. Chốt ngày không tự đóng CV hoặc BG. Nếu một CV còn phần việc sau mốc giao, bên nhận chỉ xác nhận đầu ra của BG đó. Để CV mở đến khi xong phần còn lại. Ví dụ, BG45 chỉ kiểm D1, còn hai phiếu của Bình được kiểm tại BG47.

**Dữ liệu.** Theo Lead, mentor đã đồng ý cho nhóm tải tập con, dùng Google Drive chung và gọi Qwen4-35B-A3B API (Singapore, Free Quota Only) trên tập mẫu của cả ba nguồn BDD100K, CoVLA và Waymo E2E để sinh C1. Bình giới hạn thư mục theo người và nguồn, kiểm bản cục bộ trước khi đọc. Ở BG41–44 ghi riêng trạng thái kỹ thuật của từng đích local, Drive, Qwen và Gemini theo [điều kiện từng nguồn](../docs/adr/0007-phase2-indexing.md#nguon). Nếu một đích chưa sẵn sàng hoặc chưa xác minh trần 0 đồng, tiếp tục trên máy được phép. Không mở link công khai. Giữ dữ liệu gốc, ID hạn chế, bản kê chi tiết, phiếu, đáp án, mã giải và cache ngoài Git. Không đưa phiếu, khóa hoặc hạng kín vào Drive chung. Chỉ ghi số tổng hợp và mã lượt. Không lưu bí mật vào log, không huấn luyện.

<a id="chon-lo"></a>

### Chọn dữ liệu trước khi khóa kho

**Ngày 11–13, Bình lập danh sách 20–25 đoạn ứng viên** sau khi loại trùng để có lựa chọn thay thế. Đây là mục tiêu sàng lọc. Số đoạn đủ điều kiện mới quyết định có thể chạy lô nào. Không cần tải toàn bộ ba bộ dữ liệu. Chọn theo thông tin nguồn, lập mã trung tính, kiểm camera, đồng hồ, khả năng mở lại và đích xử lý. Đối chiếu video gốc, bản cắt, góc khác và mã đổi tên với các tập đã dùng và eval. Ghi mức đã kiểm trùng với tập huấn luyện G053 nếu dùng R2. Chưa có bản kê train thì ghi chưa xác minh.

| Phần dùng | Số đoạn | Điều kiện và hạn |
|---|---:|---|
| dev-1 và dev-2 | 2 | Cấp trước 10:00 ngày 11. Hai cảnh mới, ưu tiên cặp qua vạch và đứng chờ. Không đưa trở lại kho. |
| Tập dượt | ≥ 1 | Trước 10:00 ngày 13. Dùng để thử công cụ, H1 và đối chứng phụ nếu có đủ tín hiệu. Tăng số đoạn khi cần. |
| Kho truy xuất | N = 6–10 | Cần cặp cùng nguồn, gồm qua vạch và đứng suốt. Cảnh nền phải được chấm. Không coi thiếu căn cứ là âm. |
| RQ3 | 2 | Một clip chính, một dự phòng khác cảnh gốc. Cả hai ở ngoài chỉ mục. Chưa xử lý clip dự phòng cho đến khi kích hoạt thay thế. |

Với một đoạn tập dượt, cần **N + 5 = 11–15 đoạn** cho bốn phần. Mỗi đoạn tập dượt thêm làm tăng nhu cầu một đoạn. Không tính ảnh đơn thiếu đồng hồ vào số đoạn chuyển động. Ảnh Waymo vẫn dùng kiểm góc và mô tả tĩnh. Không lấy 10 đoạn và 248 ảnh từng đọc làm bằng chứng rằng đã đủ mẫu.

- **BG41–45.** Bình mở hai cảnh trước, kiểm nhãn có sẵn và lập danh sách ứng viên theo nguồn. Học rà tách tập. Không trình chiếu pre-label cho cặp chấm. Nếu cần người xem trước để chọn cặp, giao người ngoài cặp chấm và giữ nguyên phân công với cảnh đó.
- **BG49 và cuối ngày 13.** Bình báo tổng ứng viên, số loại, số đủ điều kiện theo từng phần và số thiếu. Chiến ghi vào Chốt ngày. Nếu thiếu, Bình bổ sung đến BG57 ngày 15. Tách các ví dụ dùng chỉnh mô hình khỏi kho đo.
- **BG60–61.** Học chọn N dựa trên độ phủ, thời gian và quota, rồi khóa danh sách, hai ý định và người rà. Không đủ 6 đoạn hoặc thiếu cặp thật thì chỉ thử tích hợp, ghi thiếu và hẹn lại. Nếu thiếu clip RQ3 thì hoãn phần bị ảnh hưởng. Không vay cảnh chấm từ eval hoặc dùng lại cảnh đã biết đáp án.

<a id="tuan-3"></a>

## Tuần 3 · Kiểm dữ liệu và đo mốc so sánh trên CPU

<a id="ngay-11"></a>

### Ngày 11 · Khóa hai cảnh dev mới

Bình cấp mã trung tính và ảnh nguồn sạch cho hai cảnh trước 10:00, kiểm quyền trên từng máy và loại cảnh đã có đáp án. Nếu [thử đổi nguồn](Team4_Research_and_Technical_Design.md#transfer), chỉ định trước nguồn để dành. Trên nguồn đó chỉ kiểm bộ đọc bằng mẫu tách khỏi lô đánh giá. Học rà tách cảnh và họ truy vấn. Sau khi lưu quan sát, Chi chuẩn bị G053/CVAT, Chiến thống nhất định dạng sự kiện. Chỉ dùng mẫu giả lập để thử công cụ.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV43 / BG41 | **Bình** → Học | Kiểm local, Drive, API và states.tar.gz. Cấp hai cảnh trước 10:00, lập quan sát riêng và bắt đầu tuyển 20–25 đoạn. | Kê đích và mã băm, hai khóa D1, mốc, hai bảng của Bình, số ứng viên ban đầu và lịch kiểm tín hiệu. | Mở được hai cảnh trên máy có quyền. Loại cảnh đã biết đáp án, trùng cảnh gốc hoặc thuộc eval. |
| 11:30 · CV42 / BG42 | **Chiến** → Bình | Khóa CPU, K=3 và K=1. Quan sát dev-2 trước khi mở Q1/Q4. Thử D08, D09. Soạn mẫu sự kiện. | Timeline riêng, cấu hình, câu vi/en, mã băm hạng, phạm vi S-R và mẫu vai, mốc, mất dấu. | D08 mở front/f02 ở giây 2. D09 thiếu chứng cứ. Không để phiếu hoặc Ego đề xuất vào chỉ mục. |
| 14:00 · CV41 / BG43 | **Chi** → Chiến | Lập timeline dev-1. Thử mô tả S-C, tách Ego. Kiểm G053 R2 và CVAT cục bộ trên ảnh giả lập. | Quan sát riêng có người, mốc µs, khung, mất dấu và giờ khóa. Ghi phiên bản công cụ, mã băm R2 hoặc lỗi. | Chỉ kiểm số bản và giờ lưu. Giữ kín quan sát. Kiểm bảng lớp và đường nhập hộp giả lập. |
| 15:30 · CV44 / BG44 | **Học** → Chiến | Rà tách tập và đích. Kiểm dự án Singapore, đúng model, Free Quota Only, hạn và số dư. Rà S-C, S-R. | Bản kê, giờ khóa bốn bảng, lịch demo và quyết định được thử hay dừng Qwen. Không ghi khóa API. | Hai bảng mỗi cảnh. Không trùng họ hoặc cảnh. Chưa rõ miễn phí thì dừng API, chuẩn bị nhánh dự phòng. |

**Học chốt ngày 11.** Đủ bốn quan sát, mở được hai cảnh, S-C và S-R. Lưu kết quả kiểm nguồn, Singapore, giới hạn 0 đồng và trạng thái G053/CVAT.

**Nếu vướng.** Nếu thiếu cặp đứng và qua vạch, Bình tìm tiếp cảnh mới có quyền. Học cho chạy hồi quy riêng trong lúc chờ và hẹn rà lại sáng ngày 12. Không dùng lại A/B hoặc lô đã biết để chấm độc lập.

<a id="ngay-12"></a>

### Ngày 12 · Chấm đôi và đo baseline

Mốc 09:30 và 11:30 chỉ dành cho đầu vào và bản chạy. Bình nạp D1 qua lệnh kín. Chiến chỉ kiểm mã băm, phiên bản và trạng thái nạp. Không giao nhãn sự kiện cho cặp chấm. Chiến tắt hiển thị thứ hạng và lý do, giữ cả stdout, log và tệp xuất ngoài gói chấm. Sau khi lưu kín kết quả, cả ba người xét Q1 và Q4 trên nguồn sạch của cảnh được giao, kể cả ngoài Top K. Lưu phần phù hợp rồi mới mở mô tả để chấm riêng. Chi, Chiến và Bình chuyển xác nhận lưu riêng cho Học trước 14:00.

**14:00–16:00, Học đối chiếu và tính điểm.** Khi đủ bốn phiếu gốc, Học đối chiếu, phân xử và khóa qrels dev trước khi mở hạng. Học và Bình kiểm [bốn ca ghép D3](#ghep-d3) trên dữ liệu giả lập rồi rà từng hạng trước khi tính điểm. **16:00 là hạn Học giao BG48 cho Bình**, gồm baseline CPU hoặc lý do hoãn. Nếu thiếu phiếu, giữ kín hạng và hẹn lại. Ngày 14 kiểm lại sau khi hợp nhất quy tắc.

Sau khi nộp phiếu, Bình tạo SQLite mẫu trên dữ liệu giả lập. Chiến dựng khung Streamlit chỉ đọc với hai chế độ quan sát sạch và xem kết quả. Chi thử chuyển hộp nguồn, gợi ý và bản sửa thành ba lớp riêng trong CVAT. Kiểm cuối ngày, không để hoạt động này lùi hạn khóa phiếu.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 09:30 · CV47 / BG45 | **Bình** → Chiến | Kiểm D1 0.4, nguồn nhãn, camera và đồng hồ bằng lệnh kín. Sau BG46 chấm riêng hai cảnh trước 14:00, rồi thử SQLite giả lập. | Hai D1 niêm phong. Giao mã băm, trạng thái nạp và mức hỗ trợ lúc 09:30. Giữ riêng nhãn, khung và tín hiệu. | Nạp lại tự động, chặn sai khóa và camera. Không mở nhãn cho người chấm. Kiểm hai phiếu của Bình tại BG47. |
| 11:30 · CV46 / BG46 | **Chiến** → Bình | Sinh mô tả vi/en và lưu kín hạng TF-IDF. Chấm dev-2 trước 14:00. Sau đó dựng khung Streamlit giả lập. | Giao gói mô tả niêm phong và mã băm lúc 11:30. Tệp kín lưu điểm, hạng, lý do, độ trễ và giờ xuất. | Kiểm mã lượt và giờ xuất trước khi chấm. Không hiển thị hạng cho cả ba người. Phiếu thuộc mốc BG47. |
| 14:00 · CV45 / BG47 | **Chi** → Học | Chấm riêng dev-1 và đăng ký phép thử H1. Gom bốn xác nhận trước 14:00. Sau đó thử tách lớp CVAT. | Đủ bốn phiếu gốc lưu riêng. Chi và Bình chấm dev-1, Bình và Chiến chấm dev-2. | Học kiểm giờ khóa, số phút, căn cứ và cặp ngoài Top K. Chỉ mở hạng sau khi đủ bốn phiếu. |
| 16:00 · CV48 / BG48 | **Học** → Bình | Trong khung 14:00–16:00, đối chiếu đủ bốn phiếu, phân xử và khóa qrels dev trước khi mở hạng. Kiểm bốn ca giả lập rồi tính D3. | Giao biên bản lúc 16:00 kèm bảng ghép từng hạng theo khóa D1, camera, vai và mốc, kết quả bốn ca, phút mỗi phiếu, mẫu số, baseline CPU hoặc lý do hoãn. | Đối chiếu 14:00–16:00. Giữ bốn bản gốc. Thiếu phiếu thì giữ kín hạng. Sai camera hoặc vai vẫn chiếm hạng và được 0 điểm. Chưa rõ thì hoãn. Tách vi/en và hai chiều xuyên ngôn ngữ. |

**Học chốt ngày 12.** Kiểm việc giao BG48 lúc 16:00, công chấm, bất đồng và baseline hoặc lý do hoãn. Kiểm SQLite, CVAT và Streamlit trên giả lập, ghi lỗi cần sửa ngày 13.

**Nếu vướng.** Nếu chưa có nhãn hành động hợp lệ, giữ đầu ra thiếu bằng chứng. Nếu thiếu phiếu hoặc đã lộ đáp án, hoãn đối chiếu và chọn cảnh mới. Tách lỗi nhập liệu khỏi lỗi mô hình.

<a id="ngay-13"></a>

### Ngày 13 · Thử VLM, CLIP và MiniLM

Trước 10:00, Bình cấp cùng một clip tập dượt ngoài Day01, tách khỏi lô tuần 4. Học kiểm nguồn và trần chi phí trước khi Chi gọi Qwen. Bình giao cách đọc và ghi SQLite lúc 11:00. Chi thử ảnh đầu và chuỗi có cùng mốc đầu, ghi hai khóa khác nhau. Chiến thử CLIP trên chính clip đó. Lượt so MiniLM sau khi mở đáp án ngày 12 chỉ dùng cho dev. Chiến nối giao diện mẫu với SQLite giả lập. Bình thử ánh xạ CVAT về D1 trên bản xuất của Chi. Gói chấm chỉ được phép đọc nguồn sạch.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 11:00 · CV51 / BG49 | **Bình** → Học | Cấp clip trước 10:00. Đo giải mã, RAM, nhịp khung. Rà states.tar.gz, bản kê 20–25 đoạn, CVAT → D1 và cache giả lập. | Bản kê tạm, số thiếu từng lô, máy, P1-03, CoVLA, ánh xạ khung, ca dùng lại và đổi khóa C1/C2. | Chặn trùng khóa, sai kiểu, sai mốc. Cùng chỉ số khác camera hợp lệ. Đổi ảnh phải tạo khóa C1 mới. |
| 14:30 · CV49 / BG50 | **Chi** → Học | Rà lỗi theo người và mốc. So ảnh đầu với chuỗi khung cho H1. Thử Qwen4-35B-A3B API trên clip BG49 sau kiểm quota. Tách mệnh đề. | Bảng H1 riêng có mã lượt hoặc lý do hoãn. Lệnh, model, prompt, khung, C1, bản lọc, token và chi phí. | Chỉ đổi số khung khi thử H1. So từng ý với nguồn độc lập. Tách dịch, sửa tay và VLM dự phòng. Không phát sinh phí. |
| 15:30 · CV50 / BG51 | **Chiến** → Chi | Thử CLIP từng khung ngoài Day01. So MiniLM và TF-IDF trên cùng văn bản ở K=3 và K=1. Thử giao diện mẫu và soạn hồi quy. | Lệnh, điểm từng khung, bốn chiều ngôn ngữ, độ trễ và ca Q6–Q12, REG-01, trước/sau và không dấu. Kiểm ẩn nhãn. | Ghi rõ trọng số và đầu vào. Kiểm một ca đúng, một ca sai hoặc chưa rõ. Tách hạng trước và sau kiểm. |
| 16:00 · CV52 / BG52 | **Học** → Chi | Kiểm lại hạn, số dư và Free Quota Only trước BG50. Tính công từ bốn phiếu, rà mẫu số và điều kiện hiếm. Soạn đáp án hồi quy riêng. | Trạng thái hạn mức, phút công, ví dụ tính tay, Q01–Q05 tách Q1–Q5 và ca giả lập mới. | Tách A/B 3 giây với Day 1 dài 4 giây. Giữ mẫu số K. Không lấy đáp án eval làm ca thử. |

**Chiến chốt ngày 13.** Ghi số ứng viên so với 20–25 và phần thiếu. Rà CVAT → D1, giao diện mẫu, cache, bốn chiều ngôn ngữ, H1, CLIP, công chấm và hạn mức.

**Nếu vướng.** Bình bổ sung đoạn đến BG57. Chưa chắc miễn phí thì dừng API. Dự phòng Gemini Free Tier hoặc VLM local theo lượt riêng. Thiếu trọng số giữ TF-IDF. Nếu chưa đo H1, hẹn lượt riêng ngày 16–18, tách khỏi hai phiếu mù RQ3.

<a id="ngay-14"></a>

### Ngày 14 · Kiểm chứng và vận tốc Ego

Bình phụ trách adapter và đối chiếu đồng hồ. Chiến phụ trách đường đọc vận tốc trong PoC, bộ kiểm chứng và lệnh hồi quy riêng. Chi kiểm ca thuận, đảo, chạm biên và mất dấu. Học đối chiếu đáp án giả lập, giữ kín eval. Xem [hợp đồng kiểm thử](#hoi-quy). Chi và Bình đo phút rà một đoạn tập dượt theo [quy trình bán tự động](#gan-nhan). Chiến giữ riêng [hai đối chứng RQ2](#doi-chung-rq2), Học kiểm cách tính.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV55 / BG53 | **Bình** → Học | Ghép video, chú thích và vận tốc CoVLA từ states.tar.gz nếu đủ quyền. Chuẩn hóa đơn vị, nguồn và đồng hồ. | D1 từ adapter, kênh m/s theo µs, bảng lệch mốc và ví dụ đúng, lệch giờ, sai nguồn, thiếu kênh. | Giải mã lại khung. Kiểm liên kết kênh với nguồn. Thiếu đồng bộ thì giữ Ego chưa rõ. |
| 13:30 · CV53 / BG54 | **Chi** → Bình | Lập mô tả CoVLA vi/en. Thử D05/D06, đổi người, chạm biên và mất dấu. Rà hộp G053 R2 trên clip tập dượt trong CVAT. | Hai mô tả, P1-01, bản gợi ý, bản sửa, ID, mốc và phút rà. Thử ByteTrack nếu đủ giờ. | Kiểm nối tiếp và giao dương. Không nối qua mất dấu. Mở lại đúng khung trong D1. Hộp không chứng minh hành động. |
| 15:00 · CV54 / BG55 | **Chiến** → Chi | Gom Q11, giao dương hai người và REG-01 vào gate.py. Mở Q6–Q12, D01–D13 vi/en. Tách trước/sau, phủ định, câu không dấu. Nối tốc độ và C2. | Bản chạy CoVLA, lệnh hồi quy, fixture, đáp án, bảng hỗ trợ parser. Tách RQ2 thứ tự và Ego. So D09 và ba ca D10. | Kiểm P1-02, mốc và nguồn. Đề xuất Ego không đổi hạng. Giữ dev 16 mục, test T4-03 và giữ kín E19/H17. |
| 16:00 · CV56 / BG56 | **Học** → Chiến | Rà RQ2, hai bộ hồi quy, Q9/D10, giao dương hai người ngoài E19/H17 và REG-01. Kiểm P1-01 đến P1-03 và bước tiền đối chiếu khóa D1, camera, vai trước khi gọi hàm tính D3 (đủ bốn ca đối chứng). | Kiểm thử chung, bảng ghép camera/vai, ca parser vi/en cùng nghĩa, đảo, phủ định, thiếu căn cứ và lỗi cần sửa. | Q9 so hai mốc bắt đầu. D10 xét lúc bước lên vạch. Sai người hoặc sai camera không nhận điểm và vẫn giữ trong bảng hạng. Giữ riêng 11 câu và 2 đối chứng. |

**Chi chốt ngày 14.** Kiểm parser, quy tắc, hai đối chứng RQ2 tách khỏi 16 mục CLI và CVAT → D1. Ghi phút rà nhãn, độ lệch đồng hồ và lỗi còn mở.

**Nếu vướng.** Nếu vẫn chưa tải được `states.tar.gz` hoặc chưa căn được tốc độ đồng bộ, giữ Ego chưa rõ trên CoVLA và ghi rõ hạn tải bổ sung. Dùng tình huống nhìn thấy được để thử hai PoC, không suy thời điểm giảm tốc từ chú thích. Học ghi phần chưa thể chấm cho Q9.

<a id="ngay-15"></a>

### Ngày 15 · Rà ba nguồn và tích hợp

Chiến và Bình chạy [ba phép kiểm tích hợp](#tich-hop) trên lô tập dượt. Với mô hình local đo một lượt đầu và ba lượt lặp. Với API, tách lần sinh mới khỏi ba lần đọc cache và ghi số lượt thực gọi, token, thời gian chờ, lỗi, chi phí. Không gọi lặp chỉ để đo tốc độ. Nếu còn thời gian, thử CLIP trên hai cảnh dev đã chấm ngày 12 và báo riêng.

<a id="du-toan-bg64"></a>

**Dự toán cho BG64 ngày 16.** Từ số đo BG59 trên máy dự kiến dùng, Bình cộng thời gian nạp mô hình, xử lý **N đoạn và một clip chính** bằng VLM, CLIP, lệnh trích sự kiện và ghi cache, rồi kiểm tệp và lập bản kê. Tính theo số khung của từng clip và cách chạy thực tế. Dự toán như khi chưa có C1. Tách thời gian local và chờ API, tính đủ biến thể ngôn ngữ, H1 nếu cần. Dành quota riêng cho BG79 và giữ kín clip dự phòng. Học chọn N từ 6 đến 10 sao cho cả lượt chạy vừa khung **14:00–15:00** và đủ công chấm 4N lượt. Nếu 6 đoạn và clip chính vẫn vượt 60 phút, bỏ nhánh tùy chọn, đo lại hoặc hẹn giờ giao bổ sung trước BG66. Giữ mốc khóa quan sát lúc 14:00.

**Tách thời gian máy và công người.** BG59 ghi số phút dựng quan sát, rà nhãn đầu vào, gán sự kiện thiếu và chấm từng cặp trên mẫu tập dượt. BG60 ước lượng riêng theo số đoạn giao cho từng người. Kiểm đủ thời gian khóa quan sát trước 14:00 ngày 16, rà nhãn sau khi có bản máy, và chấm từ khi đã lưu hạng tới 15:00 ngày 17 (75 phút nếu lưu lúc 13:45). Nếu quá tải, giảm N trước khi khóa hoặc hẹn lại mốc phụ thuộc. Không tính công rà vào 60 phút máy hay giảm số người chấm.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:00 · CV59 / BG57 | **Bình** → Chiến | Báo số đoạn đủ từng lô. Rà D1 Waymo đa camera, kiểm đọc ảnh ngoài Day01 và mở lại khung trên ba nguồn. | Bản kê ba nguồn theo lô, số thiếu, ảnh đúng góc, kết quả từng khung và lỗi hoặc lý do bị chặn. | Kiểm ảnh sai camera, thiếu tệp và lệch mốc. Khi ảnh đơn thiếu đồng hồ, giữ snapshot và thời gian null. |
| 14:00 · CV57 / BG58 | **Chi** → Học | Rà mô tả tĩnh Waymo, C1 và mẫu vi/en. Trước BG59 giao lệnh trích sự kiện độc lập trên clip tập dượt, kèm vai, mốc, mất dấu và khung. | Mô tả có camera, lệnh, bản CVAT → D1, mức hỗ trợ, ý loại hoặc chưa rõ, số hộp sửa và công rà. | Ảnh đơn không chứng minh chuyển làn hay phanh. Mỗi event_intervals có căn cứ ngoài C1. Hộp, track và nhãn tay tách riêng. |
| 15:15 · CV58 / BG59 | **Chiến** → Chi | Kiểm chữ, ảnh, Q1/Q4 và event_intervals từ CV57/CV59. Tìm trên Waymo. Cùng Bình đo mô hình, trích sự kiện và SQLite. | Ba biên bản, mức hỗ trợ, công rà, số khung, thời gian nạp, chạy, đọc cache và chờ API, RAM đỉnh, VRAM nếu có, token. | So TF-IDF và cực đại CLIP. Mở ca chọn, loại. Đổi riêng bộ lọc chỉ tạo C2. Ba lần đọc cache và truy vấn đều không gọi API. |
| 16:00 · CV60 / BG60 | **Học** → Chiến | Rà ba nguồn, bốn phiếu, lỗi P1, ba phép kiểm và trần 0 đồng. Chốt N theo số đoạn đủ và số đo BG59. | Quyết định từng nguồn, N + 1 trong 60 phút, phút rà theo người, 4N lượt, hai phiếu mù và quota BG79. | Thiếu cặp hoặc dưới 6 đoạn chỉ thử tích hợp. Quá giờ thì bỏ tùy chọn hoặc hẹn lại trước BG66. Dự phòng tách lượt. |

**Học chốt ngày 15.** Rà ba nguồn, bốn phiếu, ba phép kiểm, cache, trần 0 đồng, số đoạn đủ, hai đối chứng RQ2 và thời gian máy, công người trước khi chọn N.

**Nếu vướng.** Thiếu RAM thì thử ít khung hơn ở cấu hình khác. Thiếu quyền hoặc quota thì chuyển sang nhánh đã đủ điều kiện với mã riêng. Giữ đối chứng CPU, hẹn kiểm lại ngày 16 và ghi phần chưa đo.

<a id="tuan-4"></a>

## Tuần 4 · Thử từ ảnh, chấm và diễn tập

<a id="ngay-16"></a>

### Ngày 16 · Khóa kho và quan sát

Bình chuẩn bị trước 09:00 danh sách mã trung tính từ các nguồn có quyền. Tách riêng kho truy xuất, một clip chính và một clip dự phòng cho RQ3. Loại trùng video gốc, góc, cửa sổ và bản cắt giữa các lô độc lập, hai cảnh ngày 11, lô tập dượt và eval. Cần cặp dự kiến có cả ca qua vạch và đứng suốt, được người ngoài cặp chấm sàng lọc. Học giữ phân công từ lúc sàng lọc. Chỉ thay trước khóa BG61. Nếu sau khóa không đủ bằng chứng thì báo thiếu, không đổi đoạn theo kết quả.

<a id="kho-truy-xuat"></a>

**Kho truy xuất gồm 6–10 đoạn.** Bắt đầu với 6 đoạn, gồm cặp qua vạch và đứng chờ suốt đoạn cùng nguồn. Tăng tới 10 khi đủ công. Khóa thứ tự và hai ý định Q1/Q4 tại BG61. D05/D06 và D09/D10 dùng cho [đối chứng RQ2 riêng](#doi-chung-rq2), ngoài 4N. Câu viết lại báo riêng. Nếu đo thêm ý định trên kho thật, khóa ngay tại BG61 và cộng 2N lượt cá nhân cho mỗi ý định. Chỉ dùng chung đáp án nếu bản vi và en tương đương. Khi thêm ý định, cập nhật số lượt trong Excel và dự toán lại trước khi khóa. Mỗi cặp chấm cả hai ý định trên từng đoạn được giao.

| Đoạn theo thứ tự đã khóa | Người chấm riêng | Số đoạn nếu kho có 6 đoạn |
|---|---|---|
| 1, 4, 7, 10 nếu có | Chi và Bình | 2 |
| 2, 5, 8 nếu có | Bình và Chiến | 2 |
| 3, 6, 9 nếu có | Chi và Chiến | 2 |

**Dự toán theo người tại BG60.** Với hai ý định Q1/Q4 và bản dịch tương đương, mỗi đoạn có bốn lượt cá nhân. Số đoạn cần bố trí người rà đã tính cả clip chính RQ3 của Bình. Chỉ tính phút rà thực tế trên phần cần can thiệp, không cộng clip dự phòng khi chưa dùng.

| N | Lượt của Chi | Lượt của Chiến | Lượt của Bình | Tổng lượt truy xuất | Đoạn phân công rà đầu vào (Chi, Chiến, Bình) |
|---|---:|---:|---:|---:|---|
| 6 | 8 | 8 | 8 | 24 | 2, 2, 3 |
| 7 | 10 | 8 | 10 | 28 | 2, 3, 3 |
| 8 | 10 | 10 | 12 | 32 | 3, 3, 3 |
| 9 | 12 | 12 | 12 | 36 | 3, 3, 4 |
| 10 | 14 | 12 | 14 | 40 | 3, 4, 4 |

Tại Nghiệm thu dòng 87, điền phút chạy máy và phút rà dự kiến cho từng người. Cột F lấy thời lượng chấm truy xuất lớn nhất trong ba người. Ví dụ với N = 10, nếu mỗi lượt cần 6 phút thì 14 lượt cần 84 phút, vượt khung 75 phút. Giảm N trước BG61 hoặc dời mốc mở hạng. Dùng số đo BG59 thay cho ví dụ khi chốt.

1. Ngày 16, trước 14:00, mỗi người lưu timeline từ nguồn cho các đoạn của mình. Chi và Chiến lưu thêm quan sát trên clip chính. Học kiểm đủ bản trước khi Bình chạy mô hình. Trước đó chỉ dùng mẫu tập dượt để chỉnh lệnh.
2. Bình kiểm khóa cache sau khi Học xác nhận đủ quan sát. Mỗi cấu hình khung và ngôn ngữ có một C1 gốc cho mỗi đoạn và clip chính. Khi đã khóa phiên bản nhãn và bộ lọc, tạo C2 từ cùng C1 trên **toàn kho**. Nếu người rà sửa dữ liệu sự kiện thì kiểm lại phiên bản bằng chứng trước khi lọc. Ghi phiên bản, khung, điểm ảnh và lý do bản rỗng. Giữ kín C1/C2, điểm và lý do của kho với cả ba người, kể cả Bình, tới khi Học khóa đủ phán xét. Người ngoài cặp chỉ được rà nhãn đầu vào của đoạn mình phụ trách, không thấy kết quả hay phiếu. Tách tệp đáp án khỏi đầu vào. Không cho kho đọc cache lô tập dượt hoặc clip mù.
3. Ngày 17, sau khi chương trình lưu kín hạng, mỗi người ghi mức phù hợp, mã sự kiện, biên, phản chứng và phần chưa rõ. Với N đoạn, cần 2N cặp và 4N lượt cá nhân, tức 24–40 lượt. Mỗi ý định thêm cần thêm 2N lượt. Tính thêm bản dịch lệch nghĩa. Học đối chiếu đủ cả các đoạn ngoài Top K rồi mới cho mở hạng. Không coi đoạn nền là ca âm.
4. Học lưu [qrels dev](T4-04/phieu-cham/qrels.schema.json) theo phiên bản nguồn, giữ bảng nối đủ năm khóa D1. Chỉ ghi `exhaustive_pool_judged=true` khi đã xét hết. Thiếu C2, phán xét hoặc còn `unknown` ảnh hưởng điểm thì báo phạm vi, độ trễ và số còn thiếu, hoãn chỉ số liên quan. Chỉ công bố hạng sau khi khóa đủ phán xét. Thiếu quyền hoặc không đủ cặp thì giữ phép thử ở mức kiểm kỹ thuật.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 09:30 · CV64 / BG61 | **Học** → Chi | Khóa kho 6–10 đoạn, cặp thật cùng nguồn, một clip chính và một dự phòng. Giao thứ tự, cặp chấm và người rà nhãn ngoài cặp. | Danh sách Q1/Q4, thiết kế RQ1–RQ3, phân công 2N cặp và 4N lượt, điều kiện mở hạng. | Tách lô tập dượt, kho, clip mù và eval. Rà quyền, trùng cảnh và hạn khóa quan sát. |
| 11:00 · CV61 / BG62 | **Chi** → Chiến | Khóa prompt trung tính, cấu hình Qwen hoặc nhánh riêng đã duyệt, đầu vào H1 và cách tách ý trên mẫu tập dượt. Lưu quan sát trước 14:00. | Lệnh VLM, khóa cache và ví dụ ảnh đầu, chuỗi cùng mốc đầu. Bản quan sát riêng. | Không dùng caption, đáp án hay nhãn. Người chấm chưa xem C1/C2 thật. |
| 11:30 · CV62 / BG63 | **Chiến** → Chi | Khóa parser vi/en, câu, cách gộp điểm CLIP. Thử xếp hạng kín không gọi API trên mẫu tập dượt. Lưu quan sát trước 14:00. | K, RRF, ánh xạ vector NumPy về khung, lệnh giữ kín hạng, điều kiện thử SigLIP 2 Base. | Kiểm khóa ảnh, câu cùng nghĩa và khả năng tách hạng khỏi gói chấm. Giữ đường CPU. |
| 15:00 · CV63 / BG64 | **Bình** → Chiến | Sau khóa lúc 14:00, chạy kín trên kho và clip chính. Kiểm SQLite, sinh C1, tính CLIP, chạy lệnh CV57 và tách gói nhãn theo người rà. | Giữ C1 gốc, vector NumPy, chứng cứ và bảng nối riêng. Chỉ giao mã trung tính, mức hỗ trợ, số bản, mã băm, thời gian, token và tình trạng ảnh. | Kiểm độ phủ và dự toán BG60 qua số tổng. Không dùng qrels, phiếu hay C1 để chứng minh C1. Dừng nếu hết quota. |

**Bình chốt ngày 16.** Kiểm số timeline, bản máy và tình trạng rà nhãn ngoài cặp. Giữ kín C1 và điểm. Ghi phiên bản D1, mức hỗ trợ, số lượt gọi, cache, token và thời gian.

**Nếu vướng.** Chưa đủ quan sát hoặc hết quota thì dừng lượt liên quan. Thiếu đầu ra máy lúc 15:00 thì giữ BG64 mở. Hẹn bổ sung trước BG66, không đổi kho hoặc dùng câu mẫu thay C1. Dưới 6 đoạn chỉ thử tích hợp.

<a id="ngay-17"></a>

### Ngày 17 · Nối hai PoC trên kho dev

Chi thử lọc trên mẫu tập dượt. Bình kiểm trạng thái khóa D1 và mã băm nhật ký qua lệnh tự động trước BG66, giữ riêng C1, C2, nhật ký loại và bảng nối nhánh. Với kho RQ1/RQ2, hai người chấm của mỗi đoạn chỉ thấy nguồn sạch và tình trạng kỹ thuật cho đến khi khóa qrels. Bình được xem riêng hai nhánh của clip RQ3 vì không chấm clip này. Chiến chỉ nhận lệnh, mã trung tính và bản kê kỹ thuật. Từ 13:00 chạy tự động, lưu kín hạng trước 13:45. Ba người hoàn tất phán xét trước 15:00. Học kiểm số lượng và khóa bản đối chiếu trước khi xem hạng. Nếu chưa đủ, BG67 chỉ giao mã băm và tình trạng chạy. Học kiểm nhật ký đã che nội dung. Không mở nhánh RQ3.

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
| 10:30 · CV65 / BG65 | **Chi** → Bình | Giao quy tắc lọc C1 thành C2 trên mẫu tập dượt. Sau lưu hạng kín, chấm phần được giao trước 15:00. | Bộ lọc có phiên bản, ca mất dấu, bản rỗng, công sửa tay và xác nhận lưu phán xét cho Học. | Chỉ giữ ý trong C1 có chứng cứ ngoài C1. Đổi quy tắc thì lọc lại, không gọi Qwen. Chi không xem nhánh thật. |
| 13:00 · CV67 / BG66 | **Bình** → Chiến | Khóa nhãn D1, lọc C2 từ C1 toàn kho và clip chính. Lập hai chỉ mục SQLite và NumPy, C1 ngoại tuyến cho E1/E2, C2 cho E3/E4. Cách ly RQ3. Chấm phần được giao sau lưu hạng và trước 15:00. | Hai chỉ mục, bản kê mức hỗ trợ và lệnh kín. Bình giữ nhật ký loại, hai bản ẩn mã và khóa RQ3. | Chiến kiểm số khóa, phiên bản và mã băm. Bình chỉ kiểm nội dung clip RQ3. Mở kho sau khóa qrels. |
| 15:30 · CV66 / BG67 | **Chiến** → Học | Chạy kín RQ1 và RQ2 trên Q1/Q4, C1 và C2 riêng. Lưu hạng trước 13:45, chấm trước 15:00. Mở sau khóa qrels. | Hạng K=3 và K=1, số ứng viên sau kiểm và gộp, thời gian, mã băm, 0 lần gọi API. Hai đối chứng RQ2 báo riêng. | RQ1 cần ≥ 2 ứng viên cho Top 1 và ≥ 4 cho Top 3. RQ2 khóa ứng viên, điểm và hạng trước kiểm. Thiếu phiếu chỉ giao mã băm và log đã che. |
| 16:00 · CV68 / BG68 | **Học** → Chi | Khóa phán xét độc lập trước khi mở hạng. Kiểm bước tiền đối chiếu khóa D1, camera, vai và bảng nối camera của Bình trước khi tính D3. Rà hai PoC trên cặp thật, H1, RQ1, RQ2 và điều kiện hiếm. Chỉ kiểm tình trạng RQ3. | qrels dev theo nguồn, bảng nối camera/vai riêng, độ phủ, bất đồng, lý do hoãn và bằng chứng mở lại ca dương, âm. | Rà đủ 4N lượt, kể cả ngoài Top K. Dự đoán sai camera/vai giữ nguyên trong bảng hạng để tính lỗi. Giữ rare_tag=null khi thiếu căn cứ. Giữ kín lô mù đến ngày 18. |

**Chiến chốt ngày 17.** Đủ nhãn có phiên bản, C2 và điểm ảnh. Đủ 4N lượt trước mở hạng. Truy về khung, xác nhận tìm cục bộ. Tách đối chứng thứ tự và Ego khỏi 4N.

**Nếu vướng.** Chưa khóa đủ phán xét thì giữ hạng kín, chuyển đối chiếu sang ngày 18 và hoãn điểm. Nếu thiếu C2 hoặc ảnh cùng phạm vi, báo riêng nhánh còn chạy được. Không dùng chênh lệch E0 với E4 để kết luận ảnh có ích.

<a id="ngay-18"></a>

### Ngày 18 · Chấm mù và phân xử

**Hai phiếu mù chỉ dùng cho RQ3.** Bình giao C1 và C2 của cùng clip chính dưới hai mã trung tính, xáo thứ tự riêng cho từng người. Không kèm tên nhánh, nhật ký lọc, điểm, hạng, đáp án hay tên tệp gợi ý. Chi và Chiến chấm độc lập trên nguồn. Trước 13:30, cả hai lưu phiếu và gửi xác nhận cho Bình. Lúc 14:30 Bình mới chuyển khóa cho Học nếu đủ hai bản. BG71 lúc 15:00 là mốc giao tổng hợp, không kéo dài hạn khóa phiếu.

**H1 có bảng kết quả riêng.** Khi tổng hợp BG72, Học dùng bảng [BG50](#ngay-13) hoặc lượt bổ sung có mã riêng để so ảnh đầu với chuỗi khung trên cùng cảnh và câu hỏi. Nếu chưa đủ căn cứ, ghi lý do hoãn H1. Không đưa kết quả H1 vào gói chấm hoặc hai phiếu mù RQ3.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 13:30 · CV69 / BG69 | **Chi** → Bình | Chỉ chấm mù RQ3 trên hai bản ẩn mã của cùng clip chính. Rà từng ý và phần bỏ sót. Ghi khuyến nghị Ego riêng. | Phiếu RQ3 của Chi lưu trước 13:30, có nguồn, ý đúng, sai, chưa rõ, sự kiện và thứ tự bị bỏ sót, thời gian chấm. | Kiểm giờ khóa phiếu RQ3 trước 13:30. Chấm cả bản trống. Không dùng kết luận của bộ lọc làm đáp án. Chỉ giải mã lúc 14:30 khi đủ cả hai phiếu. |
| 14:30 · CV71 / BG70 | **Bình** → Chiến | Kiểm hai xác nhận trước 13:30. Mở lại khung, thử ẩn và khôi phục tín hiệu. Chỉ giải mã khi đủ phiếu. Sau đó thử Streamlit trên mẫu tập dượt. | Nhật ký phát lại và kiểm ẩn nhánh. Gửi riêng bảng giải mã cho Học lúc 14:30 nếu đủ phiếu. | Đủ Chi và Chiến trước giải mã. Đổi tín hiệu chỉ tính lại phần phụ thuộc. Không để giao diện lộ nhánh hoặc hạng. |
| 15:00 · CV70 / BG71 | **Chiến** → Học | Lưu kín kết quả ba nguồn trước khi chấm. Khóa phiếu mù trước 13:30 và báo Bình. Giao bảng tổng hợp lúc 15:00. | Phiếu Chiến đã khóa, bảng ba nguồn theo ngôn ngữ, K, ca trả nhầm, từ chối nhầm và lý do rỗng. | Kiểm giờ khóa và phạm vi. Tách dữ liệu giả lập, xuyên ngôn ngữ và ca chưa đủ phán xét. |
| 16:00 · CV72 / BG72 | **Học** → Chi | Sau giải mã, đối chiếu hai phiếu RQ3 và phân xử trên nguồn. Tổng hợp RQ1–RQ3 theo nguồn. Báo riêng H1 từ BG50 hoặc lượt bổ sung. | D3 theo nguồn, mức hỗ trợ, độ trễ, hai đối chứng RQ2 tách thật và giả lập, lỗi, phần chưa chấm, người sửa và hạn. | Giữ nguyên hai bản gốc. Lượt lộ nhánh chỉ báo có hỗ trợ, không tính là chấm mù. |

**Học chốt ngày 18.** Khóa hai phiếu RQ3 trước 13:30, đủ cả hai mới giải mã lúc 14:30. D3 ghi số đếm hoặc lý do hoãn từng RQ theo nguồn. Báo riêng H1 từ BG50 hoặc lượt bổ sung.

**Nếu vướng.** Bình đổi sang clip dự phòng chưa lộ và lặp lại từ bước khóa quan sát nếu đủ thời gian. Nếu không, báo lượt có hỗ trợ và để mở RQ3. Ảnh tĩnh chỉ chấm phần quan sát được. Học giao người sửa lỗi trước ngày 19.

<a id="ngay-19"></a>

### Ngày 19 · Hồi quy và diễn tập

Chi rà 16 mục giả lập trong 1–2 giờ, tách riêng phần chấm thật. Chiến chạy hai bộ hồi quy. Nếu có sửa sau ngày 18, khóa bản mới và chạy lại mọi truy vấn chịu ảnh hưởng, kể cả thay đổi IDF do một văn bản đổi. Người chấm theo cặp gốc kiểm lại trước 15:30. Ghi rõ lượt đã biết nhánh. Nếu không kịp, báo kết quả của bản đã chấm và đánh dấu bản mới chưa chấm lại.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:00 · CV74 / BG73 | **Chiến** → Chi | Khóa phiên bản. Chạy poc evaluate ở K=3, K=1 và ẩn tốc độ. Chạy riêng hồi quy parser vi/en, Q6–Q12, D01–D13 và REG-01. | Hai báo cáo riêng, lỗi P1-02, đảo và phủ định, hòa điểm, trùng cửa sổ và kết quả trên kho 6–10 đoạn. | Bộ cũ đủ 11 câu và 2 đối chứng. Ẩn tốc độ làm D10 thiếu bằng chứng. Kiểm lại toàn kho nếu đổi IDF. |
| 14:00 · CV73 / BG74 | **Chi** → Bình | Rà checklist 16 mục CLI trong 1–2 giờ. Hoàn thiện mô tả vi/en cho cảnh ưu tiên và kiểm lại phần đã sửa. | Checklist riêng, mô tả demo và đối chiếu C2 với khung trên Streamlit. Ghi phần không chạy được. | Phân biệt D09, D12 và D13. Truy mỗi ý về khung. Tách bản sửa tay, người sửa và lý do. |
| 15:00 · CV75 / BG75 | **Bình** → Học | Rà phiên bản, họ câu, camera, trùng cảnh và gói tái chạy. Hoàn thiện giao diện mẫu cho hai PoC. Thử Foxglove Replay nếu đủ giờ. | Bảng tách dev, regression, eval và độ phủ 12+1. Nhật ký P1-03, phát lại CLI và trạng thái giao diện. | Kiểm ẩn nhãn, ID đổi tên, Q8 khác E04. Giữ camera, bản dịch và cửa sổ cùng cảnh ở cùng phía. Đối chiếu mốc và hộp khi phát lại. |
| 16:00 · CV76 / BG76 | **Học** → Chi | Rà checklist, demo, lỗi sau sửa, chi phí và dự toán tuần 5. Đề xuất ngưỡng từ baseline dev. | Đối soát lượt gọi, cache, token, RAM, VRAM, độ trễ và chi phí. Dự toán phút công cho 130, 130, 128 lượt của Chi, Chiến, Bình. | Kiểm mẫu số, DL20 và tIoU. Tách công timeline, dịch, mô tả, chấm lại và phân xử. Thiếu số đo ghi chưa xác minh. |

**Bình chốt ngày 19.** Kiểm 16 mục, hồi quy mở rộng, demo Streamlit, đối soát token và gói chạy lại. Tách công chấm lại. Chưa mở đáp án eval.

**Nếu vướng.** Nếu sửa mã làm đổi đầu ra CLI, tăng phiên bản rồi chạy lại hồi quy và cập nhật checklist tương ứng. Nếu trùng cảnh hoặc họ câu trong bản kê tuần 5, tách lại trước khi khóa. Học để mở ngưỡng chưa có đủ cơ sở.

<a id="ngay-20"></a>

### Ngày 20 · Tái chạy và nghiệm thu

Chi và Chiến giao lệnh, cấu hình và đầu vào có quyền của cùng phiên bản đã chấm. Bình tái chạy trong môi trường sạch, gồm cả ca dễ nhầm. Học chốt mức đạt [theo từng nguồn](#chuyen-tuan-5), ghi việc cần mentor xác nhận và giữ eval đóng.

| Giờ và mã | Giao → nhận | Việc cần làm | Đầu ra phải lưu | Bên nhận kiểm gì? |
|---|---|---|---|---|
| 10:30 · CV77 / BG77 | **Chi** → Bình | Demo PoC 1 trên cặp thật đã khóa và ca giới hạn. Mở từng ý C2 về khung, giải thích ý loại khỏi C1. | Lệnh từ ảnh, cấu hình, hai mô tả vi/en, phần Ego và kết luận H1 trong phạm vi đã chấm. | Đúng tác nhân, sự kiện, phản chứng và mốc. Tách nhãn D1, đầu ra máy và phần người sửa. |
| 11:30 · CV78 / BG78 | **Chiến** → Bình | Demo PoC 2 trên cùng cặp và kho đã khóa. Thử câu viết lại, giải thích chọn, loại và thiếu bằng chứng. Thử D08 riêng. | Lệnh vi/en, văn bản thực nạp, điểm từng ảnh, hạng, khung và lý do cho cả hai vế. | Chạy không gọi API. Kiểm điều kiện, gộp trùng trước K và giới hạn độ hiếm. Báo riêng ca viết lại. |
| 14:30 · CV79 / BG79 | **Bình** → Học | Từ CV77–78, tái chạy từ ảnh trong môi trường sạch, bỏ qua cache đầu ra. Tách phát lại, nhãn nguồn và nhãn người sửa. Chạy test, tách gói công khai. | Hai biên bản, phiên bản, so với bản đã chấm, sai khác, token, test đạt, bỏ qua và lỗi. | Khớp phiên bản nhãn, khóa, mốc, hạng và lý do. Chỉ đọc cache chưa đạt tái chạy. Gói công khai không có dữ liệu hay phiếu riêng. |
| 16:00 · CV80 / BG80 | **Học** → Bình | Chốt từng nguồn và toàn nhóm. Đối chiếu hai đầu ra D2 với phiếu độc lập và chi phí. Nêu phạm vi đủ cơ sở đề xuất đánh giá. | D3 theo nguồn và mức hỗ trợ, RQ2 riêng, dự toán, quota, phần chưa thử, người xử lý, hạn và việc cần mentor xác nhận. | Mỗi kết luận có minh chứng. Không nhận lượt phát sinh phí hoặc lẫn model. Tách duyệt nội bộ và phê duyệt mentor. Chưa mở eval. |

**Học chốt ngày 20.** Hai lượt chạy, phiên bản nhãn, D3 hai PoC theo nguồn, kết luận riêng cho thứ tự và Ego, chi phí, hạn xử lý và việc cần mentor. Chỉ đề xuất phần đã kiểm.

**Nếu vướng.** Nếu chưa đủ quota tái chạy hoặc thiếu chứng cứ, giữ mở nhánh liên quan. Ghi phần có thể tích hợp, hạn thử lại và trạng thái giao diện. Không công bố điểm nghiệm thu hoặc tự ghi mentor đã nhận hồ sơ.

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

<a id="parser"></a>

### Ca kiểm parser ở BG55, BG56 và BG73

Chiến chạy các câu sau trên cùng tập giả lập với D05/D06 và ghi ý định, vai, mốc, ngôn ngữ và lý do. Học kiểm riêng bản dịch trước khi so. Đây là mục tiêu của bản mới. [Parser hiện tại](../poc/search.py) còn giới hạn ở câu đăng ký và một số cách viết lại.

| Đầu vào | Hành vi cần kiểm |
|---|---|
| “Trước khi đi qua vạch, người đi bộ đứng bên vạch.” hoặc “Người đi bộ đi qua vạch sau khi đứng bên vạch.” | Cả hai cùng thứ tự D05. Trên ba cảnh Chương 9 phải tìm được S-N. |
| “Nguoi di bo dung ben vach roi di qua vach.” hoặc “The pedestrian stood by the crosswalk before crossing it.” | Giữ người và thứ tự của D05. Nếu câu không dấu có nhiều cách hiểu, yêu cầu làm rõ. |
| “After crossing the crosswalk, the pedestrian stood by it.” | Theo D06. Trên kho có thêm đối chứng đảo, chọn đúng `reverse`, không trả S-N vì trùng từ. |
| “Người đứng bên vạch suốt đoạn và không bước xuống đường.” | Trên worksheet, giữ phủ định và thời lượng Q4. Chọn B, loại A. Mất dấu chưa đủ kết luận đứng suốt. |
| Đổi người giữa hai vế, tráo camera hoặc bỏ kênh tốc độ | Không nối sự kiện khác chủ thể hay camera. Không suy giảm tốc từ caption. Phân biệt mơ hồ, ngoài phạm vi, thiếu bằng chứng và có phản chứng. |

<a id="kiem-cache"></a>

### Kiểm lại cache và chi phí

Bình lưu [khóa cache](../docs/adr/0007-phase2-indexing.md#cache) theo nguồn, phiên bản, cảnh, camera, đoạn, khung có mốc và mã băm, prompt, model/revision, tham số và ngôn ngữ. C2 phụ thuộc thêm C1, phiên bản lọc và bằng chứng. Bản sửa tay chỉ dùng khi review. Kiểm bằng bộ đếm lệnh gọi trên mẫu giả lập trước khi dùng dịch vụ.

| Phép thử | Điều kiện kiểm và người nhận |
|---|---|
| BG49 và BG59 | Cùng đầu vào đọc lại đúng C1. Đổi khung, prompt, ngôn ngữ hoặc model phải trượt cache. Đổi quy tắc hoặc vận tốc chỉ tính lại C2 và chỉ mục liên quan. Chi kiểm ba lần đọc không phát sinh lần gọi mới. |
| BG60 và BG64 | Học duyệt từng nhánh. Bình ghi số lần sinh mới, số lần đọc lại, lỗi, token vào/ra, chi phí đã xác minh và thời gian. Kiểm khi hết quota bằng giả lập. Không gửi clip dự phòng. |
| BG66 và BG67 | Chiến thử truy vấn và thiếu caption khi ngắt mạng trên bản sao tập dượt. Chỉ dùng C2 trong tìm kiếm thông thường. Kết quả có lý do, không gọi VLM. Học kiểm số lần gọi bằng 0. |
| BG76 và BG79 | Học đối soát chi phí. Bình chạy hai lượt riêng. Phát lại từ cache không gọi API. Tái chạy từ ảnh dùng thư mục mới, không đọc C1/C2 cũ. Nếu không thể tái chạy cùng cấu hình, hoãn nghiệm thu phần đó. |

<a id="review"></a>

### Rà nhãn, chấm mù và demo

<a id="gan-nhan"></a>

#### Gán nhãn bán tự động và kiểm tra D1

**Tận dụng nhãn sẵn có trước.** Với mỗi đoạn, chỉ bổ sung trường còn thiếu hoặc sửa lỗi có căn cứ. Tách bản nguồn, dự đoán, bản người sửa và phiếu chấm độc lập. [ADR 0007](../docs/adr/0007-phase2-indexing.md#gan-nhan) quy định phạm vi và phiên bản.

| Bước | Người làm và đầu ra cần kiểm |
|---|---|
| 1. Nhập nhãn | Bình chạy kiểm tra tự động trên khóa video, camera, ID, khung và mốc. Khi cần mở nhãn để kiểm, giao người ngoài cặp. Dùng hộp và ID MOT hợp lệ, giữ tệp gốc chỉ đọc. Không vẽ lại hộp đã đúng. |
| 2. Tạo gợi ý | Chi cấu hình G053 YOLO26m R2 cho phần thiếu. Ghi mã băm trọng số, kích thước ảnh, ngưỡng và ánh xạ lớp. R2 gợi ý người đi bộ, ô tô, xe tải, xe buýt, biển báo. Vạch qua đường và xe máy cần nhãn nguồn hoặc người rà. Chỉ thử ByteTrack trên chuỗi có trục thời gian. |
| 3. Rà trong CVAT | Người rà đối chiếu hộp, lớp, ID đổi, đối tượng thiếu, trùng và che khuất. Đánh dấu mất dấu, tách tracklet khi cần. Giữ, sửa, thêm hoặc loại kèm lý do. Bản xuất ảnh G053 chỉ có hộp theo ảnh. Muốn dùng track phải nối riêng ID, khung và camera rồi kiểm lại. |
| 4. Xác định sự kiện | Chiến giao quy tắc, Chi giao lệnh trích trên mẫu tập dượt. Người rà bổ sung sự kiện thiếu khi thấy đủ chủ thể, đối tượng, hành động, khoảng quan sát và mốc. Với Q4, một khung đứng chưa chứng minh đứng suốt. Có khung bước xuống thì ghi phản chứng. Mất dấu chưa phân định thì giữ `unknown`. Chỉ dùng tín hiệu đồng bộ để xác nhận tốc độ Ego. |
| 5. Chuyển về D1 | Bình dùng bộ chuyển tự động ghép bản xuất CVAT với bảng khung gốc, giữ đủ năm trường khóa và thời gian µs nguyên theo khoảng nửa mở. Ánh xạ ID sang `agent_id`, `actor_id`, `target_id` và `tracklet_ids` theo vai. Ghi `event_intervals`, `observed_intervals`, `gap_intervals`, trạng thái và nguồn. Kiểm [schema](Nghien-cuu/scene.schema.json) và [bộ đọc](T4-03/scene04.py). |
| 6. Khóa và truy nguyên | Lưu mã băm bản nhập, bản gợi ý và bản rà, phiên bản quy tắc, người rà, phút công và số mục giữ, sửa, thêm, loại ở nhật ký cục bộ. Dùng `provenance.source_type`, `ref` và `frame_indices` để mở lại căn cứ. Phân biệt tự động, dùng nhãn nguồn và người hỗ trợ. |

Vạch có căn cứ được ghi trong `traffic_control` với nhãn `crosswalk`. Hộp, hình học vạch, độ tin cậy và lớp chưa có trong `objects[].label` như `traffic sign` nằm ở tệp phụ có phiên bản. Không ép kiểu thành lớp khác, thêm trường vào D1 hay dùng hộp thay sự kiện. Ảnh đơn thiếu đồng hồ giữ `snapshot` và mốc `null`.

**Ai được xem nhãn đầu vào?** Chỉ người ngoài cặp chấm của chính đoạn đó. Học phân quyền, kiểm phiên bản, phân xử và tổng hợp, không gán nhãn. Bình chạy công cụ kín theo lô, chỉ xem nội dung nhãn đã được phân cho mình. Mỗi người nhận gói riêng, không xem C1/C2 hoặc qrels khi sửa nhãn.

| Đoạn | Hai người chấm độc lập | Người được rà nhãn đầu vào nếu cần |
|---|---|---|
| dev-1 và đoạn 1, 4, 7, 10 trong kho | Chi và Bình | Chiến |
| dev-2 và đoạn 2, 5, 8 | Bình và Chiến | Chi |
| Đoạn 3, 6, 9 và clip RQ3 chính | Chi và Chiến | Bình |

- **Ngày 11–12.** Sau khi khóa quan sát, nếu cần bổ sung nhãn trước BG45, người ngoài cặp rà riêng theo bảng. Không kịp thì chạy baseline nhãn nguồn, báo rõ phần thiếu. Phiếu đánh giá mô tả tách khỏi phán xét truy xuất. Khi đã lưu hạng kín, chốt phần phù hợp từ nguồn trước khi đọc mô tả.
- **Ngày 13–15.** Tập trên clip riêng. BG54 kiểm một hộp đúng, một hộp sai hoặc thiếu và một lần mất dấu. BG58–59 thử xuất rồi nhập lại, đổi camera, tráo ID và làm lệch mốc trên bản sao. Phải phát hiện sai và mở được đúng khung ở ca chuẩn.
- **Ngày 16–17.** Trước 14:00 chỉ xem nguồn sạch trên đoạn chấm. BG64 lúc 15:00 giao tình trạng bản máy. Từ 15:00 đến 16:15 người ngoài cặp rà phần thiếu nếu cần, chốt bản D1 hoặc ghi vướng. Nếu chưa xong, hẹn lại trước BG66. Bình chỉ lọc C2 sau khi khóa bản bằng chứng. Thay riêng nhãn thì tính lại C2 và chỉ mục liên quan từ C1. Đổi ảnh phải kiểm lại khóa C1.
- **Ngày 18–20.** Chấm RQ3 theo mã mù. BG79 chạy lại nhánh tự động từ ảnh. Nếu phải nạp thêm nhãn đã rà thì đóng gói riêng phiên bản và báo lượt có hỗ trợ. Không báo người sửa là mô hình tự phát hiện.

**Kiểm cách ly trước khi giao.** Trên mẫu giả lập, Học thử mở cùng đoạn dưới hai vai. Người rà thấy nhãn nguồn và gợi ý, không thấy đáp án. Người chấm chỉ thấy khung sạch, không có lớp hộp, log, tên tệp hoặc lỗi làm lộ nhãn. Với đoạn Bình chấm, lệnh nhập và kiểm chỉ trả mã, số lượng, giờ và trạng thái. Nếu có lỗi cần xem chi tiết, chuyển người ngoài cặp. Không bảo đảm cách ly thì dùng gói riêng và hoãn phần có nguy cơ lộ.

**Mẫu nhật ký rà cục bộ.** Một dòng cho từng thay đổi hoặc lần xác nhận. Dùng mã liên kết sang bảng khung và phiên bản cục bộ. Trong Excel chỉ ghi số tổng hợp và mã biên bản.

| Mã đoạn và lần rà | Người rà, giờ, phút công | Bản nguồn và gợi ý | Giữ, sửa, thêm hoặc loại | Vai, khung và khoảng µs | Lý do, mức hỗ trợ và bản D1 |
|---|---|---|---|---|---|
| … | … | … | … | … | … |

**Điều kiện dùng đoạn.** Khớp nguồn, camera, khung và ID, đúng schema, mở lại được chứng cứ, đã phân loại mức hỗ trợ và tách khỏi đáp án. Sai khóa, lộ nhãn hoặc thiếu bản gốc thì cách ly khỏi lượt độc lập, ghi nguyên nhân và không tự thay sau khóa. Nếu chỉ thiếu chứng cứ hành động, giữ đoạn để kiểm từ chối, hoãn điểm chưa đủ phán xét. Trước khi mở hạng, Học kiểm ma trận người rà và hai người chấm, bản khóa và ca đối chứng.

- **Bình, BG64–70, bảo vệ gói chấm.** Trước khóa, người chấm chỉ xem khung nguồn sạch. RQ3 chỉ thêm hai bản ẩn mã. Tách tệp, đường dẫn, thông báo lỗi, lịch sử và cache khỏi gói chấm. Nếu giao diện chưa bảo đảm ẩn nhánh, dùng phiếu riêng. Không dùng nhãn đã sửa hay qrels làm đầu vào xếp hạng.
- **Chi, Chiến và Bình, BG74–79.** Sau khi mở đúng lô, Streamlit hiển thị mệnh đề và khung của PoC 1, ô tìm vi/en, kết quả kèm lý do và phát lại của PoC 2. Lưu xác nhận, sửa hoặc loại cùng người rà và phiên bản riêng. Foxglove Replay tùy chọn qua MCAP cục bộ. Căn dấu thời gian theo cùng khung, đổi µs sang ns bằng cách nhân 1.000. Không dựng chuyển động cho ảnh đơn. Nếu chỉ chạy CLI, ghi rõ phần giao diện chưa đạt.

<a id="hoi-quy"></a>

### Phần cần triển khai để người khác chạy lại được

Mỗi thay đổi kỹ thuật dưới đây thuộc mã việc đã giao. Bàn giao gồm mã hoặc cấu hình tái hiện, lệnh chạy, kết quả thử đúng và đối chứng. Với lỗi mới, giữ ca tái hiện trước khi sửa. Tách thư viện mô hình khỏi lệnh CPU mặc định.

| Người thực hiện | Hạn và phần cần nối | Cách kiểm tối thiểu |
|---|---|---|
| Bình | CV43, CV47, CV51, CV55 kiểm adapter, video và gói `states.tar.gz` của CoVLA trên máy được phép. CV51, CV59, CV63, CV67 nối ảnh, SQLite, NumPy và phát lại. Thử SQLite từ CV47, nối giao diện mẫu của Chiến ở CV51 và hoàn thiện CV71/75. | Dùng [bundle](../poc/ingest.py) có kênh gắn nguồn, phiên bản, cảnh, tham chiếu và thời gian. `--approved-local-scenes` hiện không đưa kênh vào PoC. Kiểm sai khóa, lệch đồng hồ, mất mẫu và thiếu kênh. |
| Chi | CV41/45 chuẩn bị G053 và CVAT, CV49 thử Qwen, CV53/57 rà CVAT và đối chiếu theo nguồn, CV61/65 giao lệnh và quy tắc lọc để Bình chạy. CV73 chuẩn bị demo vi/en. | Kiểm một ca thấy rõ thứ tự và một ca mất dấu. Tách C1, C2 và bản sửa tay, lưu cả lần sinh rỗng. |
| Chiến | CV46 dựng khung Streamlit giả lập. CV50/54 mở rộng `poc/search.py`, kiểm parser và gom quy tắc từ `T4-03/evidence.py` vào `poc/gate.py`. Nối vận tốc thật tại [motion](../poc/events.py). CV58/62/66 tích hợp chữ và ảnh. | Giữ tương thích import [test_phase1.py](T4-03/test_phase1.py). S-C giả lập kiểm riêng. Kênh thật phải khớp nguồn, mốc và đơn vị trước khi xét Q9. Không dùng mốc giả lập cho CoVLA. |
| Học | CV44/52 kiểm Singapore và quota. CV52/56 kiểm ca giả lập và mẫu số. CV64/68/72 giữ qrels và bảng đối chiếu riêng. CV76/80 rà hồi quy, chi phí và D3. | Tính tay một câu có đáp án, một ca bị loại hết và một ca thiếu căn cứ. Ghi từng ý, bất đồng và lý do phân xử. |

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
| PoC 1 | [Mô tả](../poc/describe.py) hiện dựa vào quan sát đã có. Bản mới phải chỉ được tác nhân, hành động, đối tượng, mốc và bằng chứng cho từng ý. Người rà xét khuyến nghị Ego ở mức hành vi riêng. Chỉ mục C1 chỉ phục vụ đối chứng ngoại tuyến E1/E2. Tìm kiếm thường dùng C2. Loại khuyến nghị và `source_rule_summary` khỏi xếp hạng và điểm quan sát. |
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
- **Báo cáo vận hành D3.** BG72, BG76 và BG80 tách thời gian lập chỉ mục, chờ API, đọc cache, tìm và phát lại. Theo từng cấu hình ghi số khung, lần gọi, token vào/ra, số lỗi, RAM đỉnh, VRAM nếu có và chi phí. Ghi cả số ý thiếu căn cứ, trả nhầm và từ chối nhầm. Đối chiếu phiên bản, ngôn ngữ, K và mức hỗ trợ trước khi so. Tách thử nghiệm từ ảnh, baseline và bản đã sửa.
- **Chọn cấu hình.** K chính là 3, báo thêm K=1 để lộ lỗi hạng đầu khi kho chỉ có hai cảnh. Tuần 4, dùng 6–10 đoạn để kiểm cả các kết quả ngoài Top 3. Giữ TF-IDF nếu hòa hoặc chưa đủ số đo. Chỉ đề xuất đổi khi Recall@K tăng, Precision@K không giảm, số ca âm trả nhầm không tăng và máy đáp ứng. Báo thêm từ chối nhầm, số trả, lý do sai và chi phí. Nếu máy chạy ổn định CLIP ONNX trong ngày 15, thử thêm tùy chọn `SigLIP 2 Base` cho truy vấn ảnh tiếng Việt. Nếu thiếu tài nguyên thì ghi lý do và giữ CLIP làm mốc. Qwen4 sinh C1 khi lập chỉ mục theo ADR 0007. Thay VLM phải tách lượt và kiểm lại đầu ra.

### Bảng đối chứng cần bàn giao

Mỗi cặp ghi rõ hai kết quả, số ca chấm được, chênh lệch, ca được sửa, ca làm hỏng và điều chưa kiểm được. Dùng [quy ước C0–C2](Team4_Research_and_Technical_Design.md#tracks) và [cấu hình E0–E4](Team4_Research_and_Technical_Design.md#paired-runs). Mã cấu hình khác mã truy vấn eval.

| Phép thử | Hai vế cần so | Điều kiện để kết luận |
|---|---|---|
| H1 · Chi | Ảnh đầu và chuỗi khung có mốc trên cùng cảnh thật, cùng câu hỏi. Lưu bảng riêng tại [BG50](#ngay-13) hoặc ở lượt bổ sung. | Cả độ đủ sự kiện và tính đúng thứ tự phải tăng. Bác bỏ khi một chỉ số không tăng trên mẫu chấm được. Thiếu mẫu số thì để mở. |
| RQ1 · Chiến | Chỉ chữ với C2 và cùng C2 thêm điểm CLIP (tùy chọn SigLIP 2) qua RRF trên kho 6–10 đoạn. Có lượt chỉ ảnh và lượt tráo ảnh | Giữ nguyên câu, kho 6–10 đoạn, mức hỗ trợ và bộ kiểm. So Recall@K, Precision@K (K=3, K=1) và độ trễ theo [số ứng viên còn lại](#rq1). Thử hằng số RRF 0 và 60 riêng khi đủ điều kiện. |
| RQ2 · Chiến và Bình | Q1/Q4 trên kho thật. E1 so E2 cùng chỉ mục C1 ngoại tuyến, E3 so E4 cùng chỉ mục C2. Đo riêng thứ tự và Ego theo [bảng đối chứng](#doi-chung-rq2). | Tắt kiểm chỉ ở phép đo ngoại tuyến. Giữ ứng viên cấp sự kiện, vai, điểm và hạng trước kiểm trong từng cặp. Đếm trả nhầm, từ chối nhầm và đúng ca dương. Thiếu C1 thì ghi E1/E2 chưa đo. |
| RQ3 · Chi và Chiến | C1 là bản VLM sinh một lần. C2 chỉ giữ những ý của C1 có bằng chứng độc lập | Chi và Chiến dùng hai phiếu mù riêng cho RQ3, đối chiếu nguồn độc lập và ẩn tên nhánh (Bình giữ bảng nối mã, Học rà và phân xử sau giải mã). Đếm ý sai, ý thiếu căn cứ, câu trống và sự kiện bị sót. Bản sửa tay phải báo riêng. |

<a id="doi-chung-rq2"></a>

### Đối chứng RQ2 ngoài bộ Q1/Q4

**Kho chính** trả lời việc kiểm hành động và đứng suốt có giảm trả nhầm hay không. Q1/Q4 không yêu cầu quan hệ trước–sau hoặc vận tốc Ego. Không suy hiệu quả hai điều kiện đó từ điểm trên kho chính.

| Bộ riêng | Phép thử trên cùng ứng viên | Kết quả cần đối chiếu khi bật kiểm |
|---|---|---|
| Thứ tự · D05/D06 | Cùng người đứng rồi qua vạch và ca đảo. Giữ vai, mốc, điểm, phạm vi cố định trong mỗi cặp bật/tắt. Chỉ bỏ điều kiện `before`. | Trên bộ giả lập, D05 chọn S-N, D06 chọn `reverse`. Ca tráo người hoặc mất dấu không được nối. Đếm ca đảo bị trả nhầm khi tắt và ca đúng bị loại khi bật. |
| Ego · D09/D10 | Cùng câu, hai phạm vi. D09 trên S-N/S-R thiếu kênh. D10 trên riêng S-C thử giảm tốc, ẩn tốc độ và tốc độ đều. Với từng ca chỉ bật/tắt yêu cầu tín hiệu. | D09 thiếu bằng chứng. Ba ca D10 lần lượt khớp, `insufficient_evidence` và `no_match`. Báo riêng lỗi khẳng định khi thiếu kênh. Không so trực tiếp D09 với D10 như một cặp bật/tắt. Q9 so hai mốc bắt đầu riêng. |

**Thực hiện.** Chiến chuẩn bị ca và lệnh riêng ở BG51, BG55. Học đối chiếu kỳ vọng ở BG56. Bình ghi mốc và phạm vi dữ liệu. BG67 lưu hạng và lý do theo từng cấu hình, BG72/80 báo hai dòng riêng và BG73 chạy hồi quy. Mỗi dòng ghi nguồn thật hoặc giả lập, số ca đủ căn cứ, trả nhầm, từ chối nhầm, đúng ca dương, mã lỗi và giới hạn. Khi không có C1/C2 trên fixture, chỉ báo kiểm quy tắc, không gắn nhãn E1–E4.

Ưu tiên đoạn tập dượt có quan sát và tín hiệu phù hợp. Muốn báo điểm độc lập trên ca thật phải tách đoạn chưa dùng chỉnh mô hình, khóa trước câu, phạm vi, cặp chấm và phán xét riêng. Không đủ thì chỉ báo thử nghiệm hoặc giả lập và để mở kết luận trên dữ liệu thật. Không cộng vào 4N, 11 câu dev, checklist 16 mục hoặc 36 lượt eval. Không thêm D05/D06 hay D09/D10 vào kho chính theo mặc định.

<a id="chuyen-tuan-5"></a>

## Nghiệm thu ngày 20 và điều kiện chuyển tuần 5

Bình cập nhật trạng thái từng nguồn ngày 11, 15, 16 và 20 trên trang Nghiệm thu. Giữ lịch sử thay đổi và mã minh chứng trong Chốt ngày. Học điền bảng trong biên bản CV80. Mỗi mục ghi đạt, chưa đạt, chưa thử hoặc bị chặn kèm mã minh chứng. Nguồn mới mở được mẫu ghi “chưa kiểm chứng PoC”. Điền riêng bốn cải tiến, sổ lượt API, số đoạn theo lô, phiên bản nhãn, người rà và kết quả hai đối chứng RQ2. Giữ khóa hạn chế và phiếu trên máy có quyền.

| Nguồn | Quyền trên máy và D1 | Mô tả từ ảnh | Tìm vi/en | Mở lại bằng chứng | Phiếu và phạm vi | Người xử lý và hạn |
|---|---|---|---|---|---|---|
| BDD100K MOT | Chờ kiểm máy | Chưa thử | Chưa thử | Chưa thử | Chưa chấm | Bình rà ngày 11 |
| CoVLA | Chờ kiểm máy | Chưa thử | Chưa thử | Chưa thử | Chưa chấm | Bình rà ngày 11 |
| Waymo E2E | Chờ kiểm máy | Chưa thử | Chưa thử | Chưa thử | Chưa chấm | Bình rà ngày 11 |

Xét theo thứ tự dưới đây, dừng ở mức đầu tiên phù hợp.

1. **Chưa sẵn sàng** nếu lẫn tập, lộ đáp án, sai khóa, dùng sai văn bản, bịa hành vi Ego hoặc không tái chạy được kết quả đã báo. Dừng báo điểm bị ảnh hưởng.
2. **Đủ cơ sở đề xuất đánh giá trong phạm vi đã kiểm** khi mở lại được mẫu ở cả ba nguồn, đạt ba phép kiểm, đủ bốn phiếu dev, hai phiếu mù và phán xét toàn kho. Có ít nhất một cặp thật cùng nguồn chạy qua hai PoC. Mô tả từ ảnh giữ đúng tác nhân và sự kiện hoặc phản chứng. Cùng ý định vi/en chọn đúng ca dương và loại đúng ca âm. Bình tái chạy từ ảnh ở CV79 khớp phiên bản đã chấm. Với nhánh API, xác minh chi phí 0 đồng. Kiểm các ca parser và cache trong phạm vi đề xuất. Bản nhãn đầu vào phải mở lại được và không lộ cho cặp chấm. Đối chứng chỉ có giả lập không được dùng để kết luận RQ2 trên dữ liệu thật. Rà đủ bốn hồ sơ dưới đây.
3. **Đạt một phần** cho các trường hợp còn lại. Nêu nguồn, phần đã thử, rào cản, người xử lý và hạn. Không suy rộng sang nguồn chỉ có metadata hoặc ảnh đơn.

| Hồ sơ ngày 20 | Người giao | Người kiểm | Điều kiện xác nhận |
|---|---|---|---|
| D1 và bằng chứng từng nguồn | Bình | Học | Có phiên bản, phạm vi local, Drive và mỗi API, số đoạn từng lô, khung mở lại, nhật ký CVAT → D1, mức hỗ trợ, phân công ngoài cặp và phần chưa xác minh. Cảnh trùng hoặc lộ đáp án phải loại khỏi lượt độc lập. |
| Hai demo D2 | Chi và Chiến | Bình | Chạy lại được từ đầu vào đến mốc nguồn. Tách đối chứng có nhãn, thử từ ảnh và kết quả có người sửa. Tách cache với lần sinh mới, xác minh tìm kiếm không gọi API và ghi trạng thái Streamlit. |
| D3 phát triển | Học | Bình | Có kết quả chấm đôi của ba cặp luân phiên, biên bản phân xử của Học, checklist hồi quy CLI tách riêng, bộ cảnh thật mở rộng cho demo, bảng H1 và RQ1–RQ3 với hai đối chứng RQ2 tách khỏi Q1/Q4, thời gian, lỗi, dự toán, kiểm thử và giới hạn. Gắn người xử lý và hạn cho mọi phần còn thiếu. |
| Kế hoạch đánh giá | Học và Chiến | Chi và Bình | Rà [họ câu và cảnh](Phase-1.md#tach-tap), chốt ngưỡng chất lượng sau baseline dev và trước khi mở eval. Ghi riêng nội dung cần mentor xác nhận theo [V17](Team4_Research_and_Technical_Design.md#v17). |

**Dự toán tuần 5.** Với 12 cảnh gốc và 16 ý định, mỗi người chấm 8 cảnh. Chi và Chiến phụ trách cảnh 1–4, Chiến và Bình phụ trách 5–8, Bình và Chi phụ trách 9–12. Mỗi người có 128 lượt. Trên cảnh thứ 13, giữ Chi và Chiến cho cả E17 và E18 để so cùng người giữa hai biến thể. Tổng 194 cặp, **388 lượt cá nhân** gồm Chi 130, Chiến 130, Bình 128 nếu bản dịch tương đương. Học phân xử và tổng hợp riêng. Tính thêm thời gian lập timeline, chấm mô tả, soát dịch và chấm lại. Nếu vượt công, giảm phạm vi trước khi khóa.

Khóa mã, cấu hình, họ và tập trước khi mở eval. Dự kiến 32 lượt truy vấn vi/en thông thường và 4 lượt can thiệp. Báo riêng hai nhóm. Không cộng REG-01, dev, giả lập hoặc thử xuyên ngôn ngữ vào 36 lượt này.

**Quyết định của Lead ngày 20.** Ghi phần được tích hợp tiếp và phần phải thử lại. Nếu chưa đủ phiếu, còn rò rỉ giữa tập, chưa có ngưỡng hoặc thiếu bằng chứng cho phép đo, giữ phép đo đó ở trạng thái chờ. Chỉ mở eval sau bước khóa riêng của tuần 5 theo [lộ trình kỹ thuật](Team4_Research_and_Technical_Design.md#limits).

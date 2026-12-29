# CHANGELOG · Scene Intelligence & Retrieval

Ghi thay đổi cấp dự án theo ngày commit, mới nhất trước. Phiên bản `rc` chỉ bản thiết kế kỹ thuật. Xem [lịch sử thiết kế](Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#lich-su) cho từng chương và [PROJECT_STATUS.md](PROJECT_STATUS.md) để tiếp tục công việc.

## Chưa phát hành

### 2026-12-29

- **Điều kiện chấm và kết luận trong Phase 2.** Từ BG48 kiểm [bốn ca ghép D3](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#ghep-d3) và đối chiếu thủ công khi cần. Dùng số đo BG59 để [chọn quy mô chạy BG64](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#du-toan-bg64). Ghi [số ứng viên sau gộp](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#rq1) khi so CLIP với chỉ chữ. Tách phép thử giao dương trên sự kiện giả lập khỏi họ E19/H17 của eval. Chưa sửa mã PoC.
- **Hồ sơ bàn giao.** Đồng bộ 13 ô Excel theo CV48, CV58, CV60, CV63, CV66 và cách xử lý chậm BG64. Lưu phiên bản trước trong `output/xlsx/archive/`. Xuất lại sáu trang lời trình bày từ [BG37](Scene%20Intelligence%20%26%20Retrieval/T4-02/BG37-Phase-2.pptx) tại `output/pdf/2026-12-29/BG37/BG37-Phase-2_Loi-trinh-bay.pdf`. Trang 6 ghi đủ hai cặp chấm và người phân xử. BG36–40 vẫn chờ trình mentor.
- **Excel Phase 1.** Bỏ theo dõi tệp Excel và gỡ liên kết cũ trong README tại `4719d7e`. Bản cục bộ trong `output/xlsx/` khớp với bản ở `3abbac9`. Lịch sử Git được giữ nguyên.

### 2026-12-28

- **Hoàn thiện sáu điểm trước khi commit Phase 2.** Đồng bộ [hồ sơ T4-04](Scene%20Intelligence%20%26%20Retrieval/T4-04/ho-so-T4-04.md#cv40) sang phân công bốn phiếu mới, gộp đoạn mô tả Excel 5 trang bị lặp trong [Phase-2.md](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md), tách rõ hai chỉ mục `C1`/`C2` cho `RQ2` (`E1/E2` vs `E3/E4`) tại `BG66–67`, bổ sung nguồn bằng chứng sự kiện độc lập tại `BG45`/`BG58–59`/`BG64`, khóa ranh giới toán tử hai người (không dùng họ `E19/H17` của eval) và bước tiền đối chiếu khóa D1/camera/vai trước khi tính D3 tại `BG48`/`BG56`/`BG68`. Chuẩn hóa metadata của [BG37-Phase-2.pptx](Scene%20Intelligence%20%26%20Retrieval/T4-02/BG37-Phase-2.pptx), cập nhật phần phân công Phase 2 trong báo cáo và phiếu ôn tập ở `output/pdf/2026-12-28/` và đồng bộ lại Excel 5 trang tại `output/xlsx/Nhom-4_Phase-2_Ngay-11-20.xlsx`.
- **Hợp nhất nội dung kế hoạch Phase 2 trên máy.** Giữ 40 cặp CV/BG của Lead. Bổ sung từ `96b049b` của Chiến ba phép kiểm tích hợp, bốn mốc quyết định, tái chạy từ ảnh và [nghiệm thu theo nguồn](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#chuyen-tuan-5). Đồng bộ Excel ngoại tuyến cả 10 ngày, thêm trang Nghiệm thu và giữ bản cũ trong `output/xlsx/archive/`.
- **Sáu điểm sau rà soát.** Tách bốn mốc ngày 12, giữ kín nhánh RQ3 đến khi đủ hai phiếu, thống nhất người chấm trong [BG37 và lời trình bày](Scene%20Intelligence%20%26%20Retrieval/T4-02/BG37-Phase-2.pptx), phiếu và thiết kế. Quy định chấm đủ kho RQ1/RQ2, bổ sung đường đọc tốc độ và hồi quy riêng vào kế hoạch, tách một clip chính và một dự phòng. Tuần 5 dự kiến Chi và Chiến cùng chấm E17/E18. Chưa triển khai các thay đổi PoC, chưa mở eval.

- **Theo dõi Phase 1** Đã cập nhật và đọc lại Google Sheets theo [hồ sơ chốt](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#chuyen-giai-doan). Hoàn thành 40/40 CV và 35/40 BG. Năm mốc BG36–40 chờ trình mentor. Giữ bản Excel gốc trong `output/xlsx/` trên máy và bỏ liên kết cũ ở README. Đã chuẩn bị thay đổi Git cục bộ.

- **Kế hoạch Phase 2** Từ mốc `3abbac9`, lập [lịch ngày 11–20](Scene%20Intelligence%20%26%20Retrieval/Phase-2.md) cho bốn thành viên, gồm CV41–80 và BG41–80. Đã cập nhật [ADR 0006](docs/adr/0006-phase2.md), [ADR 0004](docs/adr/0004-evaluation.md) và [phiếu D1 0.4](Scene%20Intelligence%20%26%20Retrieval/T4-04/phieu-cham/phieu-dev-D1-0.4.md). Chi, Chiến và Bình chấm theo cặp luân phiên. Học rà quy trình, phân xử và tổng hợp `qrels`/`D3`. Kế hoạch gồm hợp nhất `T4-03/evidence.py` vào `poc/gate.py` và mở rộng `poc/search.py` (`Q6–Q12`, `D01–D13` `vi/en`), tải sớm `states.tar.gz` của CoVLA, kho 6–10 đoạn ứng viên cho PoC 2 Tuần 4 (tùy chọn `SigLIP 2 Base`), tối ưu Ngày 19 cho mở rộng cảnh thật demo và đồng bộ bảng theo dõi Excel ngoại tuyến tại `output/xlsx/Nhom-4_Phase-2_Ngay-11-20.xlsx`. Các mốc Phase 2 chưa có xác nhận thực hiện.
- **BG37** [Bản ngày 28/12](Scene%20Intelligence%20%26%20Retrieval/T4-02/BG37-2026-12-28.pptx) giữ nguyên bố cục và lưu riêng với bản gốc. Slide 2 ghi đúng vai trò kiểm mẫu và phạm vi làm PoC. Slide 6 cập nhật phân công tuần 3 và câu hỏi về hạ tầng. Đã rà sáu slide, điều chỉnh lời trình bày, đối chiếu điểm TF-IDF, MiniLM, CLIP và thử sửa cả ba bảng trên bản sao trong PowerPoint. Đã sửa khung ghi chú để in được sáu trang tại `output/pdf/2026-12-28/BG37/BG37_Loi-trinh-bay.pdf`. BG37 chờ trình mentor.
- **Báo cáo Phase 1** Đã xuất bản mới vào `output/pdf/2026-12-28/` gồm 7 trang báo cáo và 4 phiếu ôn tập theo vai trò, mỗi phiếu 2 trang. Đã rà 15 trang và 128 liên kết, giữ nguyên 5 PDF gốc. Các liên kết GitHub trong bộ PDF sau lượt chốt này trỏ tới commit chốt Phase 1 ngày 28/12 trên `main` hoặc commit lịch sử. Đồng bộ [năm phần trình mentor](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/05-bao-cao.md#tong-hop) và [mục lục minh chứng](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/README.md).
- **Duyệt nội bộ** T4-04 xác nhận [Phase 1](Scene%20Intelligence%20%26%20Retrieval/Phase-1.md#chuyen-giai-doan) từ 33 lên 40/40 CV. CV04 và CV37–40 chốt bằng văn bản, CV13/CV16 lưu hai phiếu trước khi so. Đã rà BG01–35, BG36–40 chờ trình mentor.
- **Quyết định** [ADR 0006](docs/adr/0006-phase2.md) ghi quyền làm PoC cục bộ cho bốn thành viên, đối chứng CPU, thử vi↔en riêng, cách duyệt Ego, ưu tiên cảnh và tiêu chí đo. Đồng bộ khóa chia tập và [phiếu trống D1 0.4](Scene%20Intelligence%20%26%20Retrieval/T4-04/phieu-cham/phieu-dev-D1-0.4.md).
- **Sửa lỗi** E19 chỉ giữ hai người cùng qua vạch khi hành động và quan sát có giao dương. REG-01 kiểm cả biên hành động khi xác nhận đứng suốt đoạn. Bổ sung hồi quy về biên, mất dấu và thứ tự hai người.
- **Thử nghiệm** [CV38](Scene%20Intelligence%20%26%20Retrieval/T4-02.md#kiem-tra-cheo) tái hiện đủ điểm A/B và CLIP trên CPU. Bổ sung `run_week2.py --cross-language` ở lượt riêng, giữ nguyên đầu vào và bảng điểm mặc định. Tổng 79/79 test gồm 50 chung, 11 T4-02 và 18 T4-03.

- **Thay đổi** Git bỏ qua cả thư mục `/output/` ở gốc repo để giữ báo cáo và phiếu ôn tập trên máy. Giữ nguyên quy tắc `/data/`.
- **Thêm** [quy tắc Codex](AGENTS.md), hồ sơ trạng thái, nhật ký thay đổi và [năm ADR](docs/adr/README.md) để bàn giao giữa các phiên. Các ADR ghi lại quyết định nội bộ đã có, giữ nguyên phạm vi và kiến trúc.
- **Ghi nhận tại `6d358b3`** trường hợp E19 nhận nhầm hai lượt qua vạch nối tiếp khi thời gian theo dõi chồng nhau. Đã sửa sau mốc này như ghi ở trên.
- **Thêm** `3fb61b0` · T4-02 ghi kết quả chạy lại TF-IDF, MiniLM và CLIP trên mẫu giả lập trong CV38, bổ sung phiếu rà BG34 và sáu slide BG37. Chờ Lead rà và trình mentor.

## 2026-12-25

- **Thay đổi** `376b527` · T4-01 so sánh bốn cách hiểu cảnh, bổ sung giả thuyết H1 và điều kiện bác bỏ. Sửa CV29 để chỉ tách quan hệ được nói rõ trong caption. Cảnh A vẫn có 6 ý ở bản 0.2. Thứ tự đứng trước khi bước được kiểm ở Temporal Consistency.
- **Thêm** `fd8b402` · [Danh mục nguồn](Scene%20Intelligence%20%26%20Retrieval/Nghien-cuu/Tai-lieu-tham-khao.md) theo chủ đề và vai trò, nối tới R1–R48.
- **Tích hợp và sửa lỗi** `2026f58` · Merge nhánh RC5 vào `main`. CLI, kiểm dữ liệu và bộ chấm dùng chung bộ đọc 0.4. Hỗ trợ đọc danh sách D1 riêng trên máy, mở đúng camera và trả ảnh đơn không gán thời gian giả. Tách tóm tắt hiển thị khỏi điểm tìm kiếm. Chặn quan hệ thời gian đảo hoặc tạo chu trình khi chấm. Thêm 10 test tích hợp.
- **Thêm** `0b1b15a` · Hồ sơ 40 CV/40 BG, bộ kiểm và tra cứu 15 mẫu, phép thử ý định có cấu trúc, phiên bản cũ của schema và bản chuyển A/B. Đưa `/data/` vào `.gitignore`.
- **Sửa lỗi** `0b1b15a` · Chặn sai kiểu thời gian, trùng khóa cùng camera và tham chiếu sai. Hoãn chấm khi thiếu bằng chứng hoặc thiếu phán xét. Phân biệt Q9 chưa rõ với Q12 có tập đáp án rỗng đã xác minh.

## 2026-12-24

- **Thêm** `128d726` · Trên nhánh RC5, bổ sung đánh giá D3 và phiếu chấm, các đối chứng giả lập, phân loại cảnh, tích hợp ảnh Day 1, nhánh CLIP ONNX tùy chọn, sơ đồ 6 + 1 và thiết kế v1.0-rc5.
- **Thêm** `25b1679` · Tổ chức sáu tầng, đưa CLI Python chạy CPU, mô tả từ quan sát, kiểm thứ tự, truy xuất, mở lại đoạn và kiểm thử kiến trúc vào repo. Tách mã đối chứng D09 khỏi câu tự nhiên cùng nội dung với D10.
- **Thay đổi** `6d31ebe` · Hỗ trợ mẫu và truy vấn vi/en, bổ sung hồ sơ Lead, phiếu CV16, schema qrels, công cụ kiểm tính toàn vẹn và tính chỉ số.
- **Thêm và tích hợp** `faf522a`, `9289559` · Hồ sơ T4-01/02, CV13, caption 0.2 cùng cấu hình, điểm và test tái hiện TF-IDF/MiniLM. Merge PR #2.
- **Thêm** `5f10bc0` · Thiết kế v1.0-rc1 nêu D1 0.4, nhãn, các bộ truy vấn, quy tắc chấm và phương án triển khai. Mốc đồng bộ tệp schema thực thi nằm ở ngày 25/12.
- **Thêm** `589e61c` · Sáu tài liệu nghiên cứu Phase 1 cho BDD100K, CoVLA, Waymo E2E cùng mẫu cảnh và truy vấn tiếng Việt.
- **Thay đổi** `6554448` · Demo ngày 1 nhận caption và truy vấn tùy chọn, giữ lượt A/B mặc định.
- **Loại bỏ** `078a35b` · Gỡ bốn kế hoạch của các nhóm khác. Thu gọn README và cập nhật mẫu theo dõi cho Nhóm 4.
- **Thay đổi và tích hợp** `8aae56d`, `a323769` · Chuyển sang kế hoạch độc lập, thêm bài học, phiếu ngày 1 và merge demo vào `main`.

## 2026-12-23

- **Thêm** `65083ad`, `4082dff` · Phác thảo A/B, phân tích năm truy vấn, tám ảnh giả lập và chương trình xếp hạng TF-IDF ngày 1.
- **Khởi tạo** `42e9536` · Kế hoạch 10 ngày, phân công, kế hoạch Lead và mẫu Excel theo dõi.

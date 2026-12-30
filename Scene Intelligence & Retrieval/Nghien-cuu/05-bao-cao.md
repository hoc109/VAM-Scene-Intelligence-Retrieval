# 05 · Báo cáo nghiên cứu và đề xuất thử nghiệm

## Tóm tắt trình mentor

**Câu hỏi quyết định** — Khi kỹ sư tìm một hành động, nhóm phải trả đúng chủ thể và mở lại được bằng chứng tại mốc đã nêu. Cặp A/B cho thấy một ảnh đầu giống nhau có thể dẫn đến kết luận khác nhau. Chỉ một từ trùng hoặc một mệnh đề phủ định cũng có thể đổi thứ hạng.

1. **Ưu tiên bằng chứng theo thời gian.** 1.415 trong 1.996 hộp BDD100K mang cờ bị che. Dùng ID và khoảng quan sát, kiểm riêng khoảng mất dấu trước khi suy diễn “suốt đoạn”.
2. **Phân biệt chú thích nguồn và tín hiệu đo.** Có 3.000 cặp khung và mô tả CoVLA. Một thay đổi trong lời mô tả chưa xác nhận đèn đổi pha hay Ego giảm tốc. Cần tín hiệu được căn đồng hồ cho Q9.
3. **Tách ảnh đơn và đoạn liên tục.** 31 bản ghi Waymo có tám góc mỗi mốc nhưng timestamp đều bằng 0. Ghi snapshot và truy ngược đến camera, không suy thời lượng. [Sổ kiểm tra 15 mẫu](../T4-03.md).

**Kết quả trên mẫu giả lập.** [CV38](../T4-02.md#kiem-tra-cheo) chạy lại trên CPU, khớp cả tám điểm và hạng của Q1/Q4 trên A/B 0.2 tiếng Việt. Ở Top 1, TF-IDF đúng 2/2, MiniLM đúng 1/2. MiniLM xếp A trước B ở Q4 dù A chỉ đứng một giây. Lượt riêng theo chiều câu hỏi → caption cho MiniLM đúng 2/2 với vi → en, 1/2 với en → vi. TF-IDF trả rỗng vì thiếu từ chung. Tách khỏi [thử nghiệm ảnh Day 1](07-thuc-nghiem.md) và điểm D3.

**Cập nhật khi trình BG37, ngày 30/12/2026.** Theo [ADR 0007](../../docs/adr/0007-phase2-indexing.md), nhóm dùng Drive và bản sao cục bộ theo nguồn, dự kiến gọi Qwen4-35B-A3B ở bước lập chỉ mục với trần 0 đồng. Trình bày [quy trình bán tự động](../Phase-2.md#gan-nhan) và [đối chứng thứ tự, Ego](../Phase-2.md#doi-chung-rq2) tách khỏi Q1/Q4. Mục tiêu 20–25 đoạn là kế hoạch, số đo Phase 1 dưới đây giữ nguyên.

**Lead chốt ngày 28/12/2026.** [ADR 0006](../../docs/adr/0006-phase2.md) ghi phạm vi cho bốn thành viên dùng cả ba nguồn để nghiên cứu và làm PoC cục bộ trên máy được phép, giữ kín dữ liệu gốc. Dùng mô tả theo mẫu và TF-IDF trên CPU, kiểm chứng và gộp trước Top K. Tách khuyến nghị Ego mức cao để người rà. Ưu tiên người lộ ra rồi qua vạch và xe máy nhập làn. Chỉ gán hiếm sau khi chốt quần thể, ngưỡng và cỡ mẫu.

**Kế hoạch tuần 3.** [Hai cảnh dev mới](../Phase-1.md#chuyen-giai-doan) dùng để chấm riêng, đo chi phí và xác lập baseline. Ngày 12, sau khi đủ bốn phiếu, Học đối chiếu, phân xử và tính điểm trong khung 14:00–16:00, giao [BG48](../Phase-2.md#ngay-12) lúc 16:00. [H1](../T4-01.md#cv09) còn chờ kiểm trên cảnh thật. Ghi kết quả ở [BG50](../Phase-2.md#ngay-13) hoặc lượt bổ sung riêng. Hai phiếu mù [ngày 18](../Phase-2.md#ngay-18) chỉ dành cho RQ3. Chốt ngưỡng chất lượng sau baseline dev, trước khi mở eval. [Năm phần trình mentor](#tong-hop) đã được duyệt nội bộ, chưa có xác nhận nhận hồ sơ.

[Điều phối 10 ngày](README.md) · [Lý thuyết](#ly-thuyet) · [Mô hình](#mo-hinh) · [Dữ liệu](#du-lieu) · [So sánh](#so-sanh) · [Tổng hợp](#tong-hop)

**Phạm vi.** Các phần khảo sát và đề xuất ban đầu bên dưới giữ lại để đối chiếu với [danh mục nguồn](Tai-lieu-tham-khao.md). Xem [biên bản chuyển giai đoạn](../Phase-1.md#chuyen-giai-doan) để tra quyết định hiện hành, lần chạy lại và phân công. Chưa đo chất lượng trên video thật.

## Câu hỏi quyết định

Một kỹ sư tìm “người đang qua đường trên vạch”. Để chọn đúng đoạn, nhóm cần biết người nào, đang làm gì, so với vạch ở đâu và vào lúc nào. Nếu câu đổi thành “Ego giảm tốc sau khi người bước lên vạch”, cần thêm tín hiệu của xe và thứ tự hai mốc. Do đó, nhóm sẽ thử cả **khả năng viết đúng sự kiện** và **khả năng tìm lại đúng sự kiện**. Một phép đo đơn lẻ sẽ khó chỉ ra lỗi nằm ở đâu.

**Đề xuất ban đầu cho tuần 3.** Dùng mô tả kiểm tra bằng tay làm đầu vào đối chứng, đo tìm theo từ khóa rồi thay riêng cách biểu diễn. Sau đó giữ cách tìm và thay mô tả tay bằng mô tả mô hình trên cùng đoạn. So sánh trực tiếp ảnh với câu là một nhánh thử riêng. Sau BG18–BG20, chốt thứ tự thử BDD100K, CoVLA và Waymo E2E theo quyền truy cập và máy thực tế. Các phép thử hỗ trợ câu hỏi và mô tả bằng cả **tiếng Việt (`vi`) và tiếng Anh (`en`)** (bao gồm khai thác trực tiếp caption tiếng Anh gốc của CoVLA và đối chiếu xuyên ngữ `vi ↔ en`).

<a id="ly-thuyet" name="ly-thuyet"></a>

## 1. Đọc có mục đích

Đọc phần tóm tắt, một hình về phương pháp và phần giới hạn trước. Chỉ đọc sâu phần quyết định cách ghi nhãn, chọn dữ liệu hoặc so sánh. Từng thành viên viết kết luận vào đúng mục của báo cáo này. Đối chiếu một kết luận với một ca dễ nhầm.

| Ai · ngày | Nội dung và nguồn đọc | Cần giải thích với nhóm | Minh chứng để giữ |
| --- | --- | --- | --- |
| T4-01 · 1–2 | [DETR](https://arxiv.org/abs/2005.12872) và [ByteTrack](https://arxiv.org/abs/2110.06864) | Phát hiện cho vị trí, lớp ở một khung. Theo dõi nối các quan sát thành chuỗi. Khi nào hai người bị lẫn, mất dấu hoặc đổi mã? | Vẽ một dòng thời gian cho P01 và một chỗ đứt cho P03. Đánh dấu bước nào còn thiếu để gọi là qua đường. |
| T4-01 · 1–3 | [DriveLM](https://arxiv.org/abs/2312.14150) và [CoVLA, hình 1 và phần tạo caption](https://openaccess.thecvf.com/content/WACV2025/papers/Arai_CoVLA_Comprehensive_Vision-Language-Action_Dataset_for_Autonomous_Driving_WACV_2025_paper.pdf) | Hiểu cảnh đòi hỏi nối đối tượng, quan hệ, hành vi và thời gian. VLM xử lý thị giác và ngôn ngữ. VLA còn biểu diễn hoặc dự đoán hành động, ví dụ quỹ đạo trong CoVLA. Viết một câu khuyến nghị chưa chứng minh khả năng điều khiển. | Tách câu thành quan sát, diễn giải và đề xuất. Chỉ ra bằng chứng cho phần quan sát, đánh dấu phần vượt phạm vi PoC. |
| T4-02 · 1–2 | [CLIP](https://proceedings.mlr.press/v139/radford21a.html), [SigLIP 2](https://arxiv.org/abs/2502.14786) | Vì sao có thể so khớp một ảnh với một câu qua vector? Đổi từ mà giữ ý hoặc đổi hành động mà giữ nhiều từ thì kết quả mong đợi thay đổi thế nào? | Vẽ đường đi của một ảnh và một câu tới điểm tương đồng. Nêu một cặp câu cùng ý, một cặp khác ý. |
| T4-02 · 3–5 | [QVHighlights](https://arxiv.org/abs/2107.09609) và [VideoLLaMA 2](https://arxiv.org/abs/2406.07476) | Xếp hạng cả đoạn khác định vị khoảnh khắc ra sao? Một truy vấn có thể khớp nhiều khoảng. Lấy trung bình cùng tập vector khung sẽ cho cùng kết quả khi đảo thứ tự khung. | Vẽ hai chuỗi có cùng khung nhưng thứ tự ngược. Nêu truy vấn nào cần mô hình hoặc quy tắc giữ thứ tự. |
| T4-03 · 1–3 | [Ba nguồn dữ liệu](#du-lieu) và [ASAM OpenLABEL](https://www.asam.net/standards/detail/openlabel/) | Dữ liệu nào gắn với cả cảnh, một khung, một đối tượng hay một khoảng? Khóa nào cho phép mở lại cùng bằng chứng? | Ánh xạ một trường của từng nguồn vào [schema](02-schema.md). Ghi chỗ có nguy cơ mất thông tin. |
| T4-03 · 4–6 | [pgvector, Indexing và Filtering](https://github.com/pgvector/pgvector) | Phân biệt lưu vector, tìm chính xác, tìm gần đúng và lọc metadata. Khi lọc sau tìm gần đúng, điều gì có thể làm thiếu kết quả? | Hai sơ đồ cùng truy vấn, cùng bộ lọc. Nêu khi nào cần chỉ mục gần đúng. |
| T4-04 · 1–4 | [OpenLABEL](https://www.asam.net/standards/detail/openlabel/), [các nhóm tình huống Waymo](https://waymo.com/intl/en-ca/open/data/e2e/) | Nhãn loại cảnh, hành động, độ khó và độ hiếm có ý nghĩa gì? Trường nào có thể chồng lấp? | [Bảng phân loại](01-taxonomy.md), một trường hợp có nhiều nhãn và một bất đồng giả định cần giải quyết. |
| T4-04 · 3–7 | [Đánh giá tính đúng của mô tả video](https://aclanthology.org/2023.emnlp-main.723/), [ir-measures](https://ir-measur.es/en/latest/measures.html), [ActivityNet](https://github.com/activitynet/ActivityNet/blob/master/Evaluation/utils.py) | Vì sao câu trôi chảy vẫn sai? Khi nào thứ hạng tốt nhưng thời điểm sai? Vì sao tìm trúng một lần chưa chắc thu hồi đủ? | [Quy tắc chấm](06-danh-gia.md) và một phép tính để người khác kiểm lại. |

**Mẫu ghi một phát hiện.** Ghi tên nguồn, đường dẫn, mục hoặc hình, phiên bản và ngày xem. Viết lại kết luận bằng lời của mình, giới hạn bằng chứng, ví dụ phản chứng, quyết định bị ảnh hưởng, người ghi và người kiểm tra. Ghi riêng trạng thái *theo tài liệu*, *đã xem mẫu*, *đã chạy* hoặc *đề xuất*. Nếu hai nguồn mâu thuẫn, lưu cả hai và đối chiếu đúng phiên bản trước khi chọn.

> **Ví dụ · T4-03, CV07.** [BDD100K, mục MOT 2020](https://github.com/bdd100k/bdd100k/blob/master/doc/source/download.rst) mô tả lấy mẫu lại video theo dõi ở 5 Hz. Vậy cách tính thời gian theo chỉ số khung video gốc có thể gây lỗi. Cần xem gói, mốc gốc và tần số thực trước khi quy đổi. Trạng thái hiện tại là theo tài liệu. T4-01 nên thử lại với một cặp khung có thời gian đã biết.

<a id="mo-hinh" name="mo-hinh"></a>

## 2. So sánh đúng chức năng

**Phần viết của T4-01 và T4-02.** [So sánh ảnh, video, VLM và VLA](../T4-01.md#cv09) · [Mã hóa ảnh–chữ và lấy mẫu](../T4-02.md#cv06) · [Mô hình video và giới hạn máy](../T4-02.md#cv18) · [Ma trận ba nguồn](../T4-02.md#cv22). Lead trực tiếp kiểm tra [15 mẫu trên máy cá nhân](../T4-03.md#cv07). Chưa có điểm mô hình trên các mẫu này.

**T4-02** tổng hợp bảng công cụ cho BG16 và BG37. **T4-01** chịu trách nhiệm giả thuyết về mô tả, **T4-03** chịu trách nhiệm phần lưu trữ. So sánh trong từng nhóm chức năng. Không xếp hạng chung một mô hình sinh văn bản với một bộ mã hóa ảnh.

| Phương án khảo sát | Đầu vào → đầu ra và căn cứ | Câu hỏi cần thử trước khi chọn |
| --- | --- | --- |
| Chú thích ảnh, ví dụ [BLIP](https://arxiv.org/abs/2201.12086) | Ảnh → câu. Lấy một khung, sau đó lấy nhiều khung và gắn thời gian cho từng câu. | Ảnh đầu của A và B giống nhau. Chú thích nào có thể viết được? Khi nối các câu có lẫn đối tượng không? |
| Mô tả video, ví dụ [VideoLLaMA 2](https://arxiv.org/abs/2406.07476) và [Qwen4](https://huggingface.co/docs/transformers/model_doc/qwen4) | Chuỗi ảnh hoặc video và yêu cầu → mô tả. [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) là VLM chính dự kiến cho Phase 2 qua API. Cần kiểm phiên bản thực gọi và hạn mức trước khi chạy. | Đảo thứ tự, che một khung hoặc thiếu tốc độ Ego có làm thay đổi câu đúng chỗ? Có xuất được trường chưa rõ? Kiểm tra hỗ trợ video của đúng bản chạy. |
| Mô tả kiểu [CoVLA](https://arxiv.org/abs/2408.10845) | Kết hợp dấu hiệu từ dữ liệu xe và mô tả thị giác. Nghiên cứu cách tách thông tin hành vi và nhận định về bối cảnh. | Nếu lời mô tả và tín hiệu mâu thuẫn thì lưu hai nguồn thế nào? Phần nào cần con người xác nhận? |
| Tìm theo từ khóa | Câu và mô tả tay → điểm TF-IDF. [Kết quả ngày 1](../T4-02/Day01/research_notes.md) cho thấy đổi một từ có thể đảo hạng. | Chạy cùng câu với cách diễn đạt khác. Sự thay đổi do từ xuất hiện trong mô tả hay do khác hành vi? |
| Tìm theo nghĩa của mô tả | Mã hóa câu và mô tả cùng không gian, chẳng hạn [multilingual E5](https://arxiv.org/abs/2402.05672). | Giữ nguyên mô tả và câu, đổi duy nhất bộ mã hóa. Thử đồng nghĩa, phủ định và cụm chỉ thời gian. Xác minh cách đặt tiền tố truy vấn, tài liệu theo đúng phiên bản. |
| Tìm ảnh bằng câu | [CLIP](https://proceedings.mlr.press/v139/radford21a.html) và [SigLIP 2](https://arxiv.org/abs/2502.14786) tạo biểu diễn ảnh và chữ. Có thể xếp hạng đoạn từ điểm các khung. | Với cùng số khung và cùng mốc, so sánh lấy điểm cao nhất với trung bình. Một khung có điểm cao có đủ cho “suốt đoạn” không? Đối chiếu độ ổn định giữa câu tiếng Anh (`en`) và câu tiếng Việt (`vi`) trên cùng khung hình. |
| Tìm trên vector | Quét chính xác làm đối chứng. Khảo sát [pgvector](https://github.com/pgvector/pgvector) với lọc trường, lưu bền và chỉ mục gần đúng nếu cần. | Cùng vector, K và bộ lọc, so tốc độ, bộ nhớ, tỷ lệ trùng top K với tìm chính xác. Tỷ lệ trùng này khác Recall@K theo nhãn người chấm. |

**Bổ sung trước BG18–BG20.** Với từng ứng viên, điền mã phiên bản, cách chạy cục bộ hoặc qua dịch vụ được phép, bằng chứng hỗ trợ tiếng Anh (`en`) và tiếng Việt (`vi`), số khung và độ phân giải, độ dài câu, phần cứng, bộ nhớ, thời gian mỗi đoạn, điều khoản sử dụng, loại minh chứng và hạn chế. Phân biệt yêu cầu do tác giả công bố, ước tính và số đo tại nhóm. Nếu thiếu máy, giữ phương án trên giấy và dùng mô tả thủ công để thử quy tắc. Không suy ra mô hình chạy được chỉ từ số tham số.

### Ví dụ cách so sánh hai mô hình cho CV06

| Câu cần trả lời | CLIP | SigLIP 2 |
| --- | --- | --- |
| Học cách ghép ảnh và chữ ra sao? | [Bài gốc, hình 3](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf) minh họa cách chuẩn hóa hai vector và so sánh các cặp ảnh–câu trong cùng lô bằng độ tương đồng cosine. | [Bài gốc, mục 2.2](https://arxiv.org/html/2502.14786v1) mô tả cách học với hàm mất mát sigmoid trên cặp ảnh–chữ và nhiệm vụ bổ trợ. |
| Cần tra phiên bản nào? | [Bản ViT-B/32](https://huggingface.co/openai/clip-vit-base-patch32) phù hợp làm mốc đối chứng cho truy vấn tiếng Anh (`en`), nhưng hạn chế với truy vấn tiếng Việt (`vi`). | [Ví dụ base-patch16-224](https://huggingface.co/google/siglip2-base-patch16-224) thuộc họ mô hình đa ngôn ngữ, cho phép thử trực tiếp cả `en` và `vi` trên cùng khung hình. |
| Sai ở đâu nếu chỉ xét một ảnh? | Ảnh đầu của A và B giống nhau, không chứa chuyển động tiếp theo. | Dù có biểu diễn đa ngôn ngữ, ảnh đầu vẫn không cho biết người sẽ bước xuống hay đứng yên. |

**Thiết kế thử song ngữ Việt – Anh (`vi` / `en`).** Khảo sát cả CLIP và SigLIP 2 trên hai ngôn ngữ. Với mỗi phiên bản, ghi rõ mức hỗ trợ `en` và `vi` theo công bố của tác giả và kết quả nhóm tự đo. Dùng TF-IDF trên cặp văn bản cùng ngôn ngữ (`vi → vi`, `en → en`) làm đối chứng từ khóa; giữ nguyên mô tả và truy vấn để thử thêm bộ mã hóa ngữ nghĩa đa ngôn ngữ (`MiniLM` / `multilingual-e5`), đồng thời thử truy xuất xuyên ngôn ngữ (`vi ↔ en`) mà không dịch ngầm câu hỏi. Nếu dùng pipeline dịch tự động thì tách thành cấu hình riêng để đo lỗi dịch.

**Cách kiểm tra.** Dùng Q1–Q3 để xem thứ hạng có ổn định khi thay “qua đường” bằng “băng qua đường”. So Q1 với Q4 để kiểm tra từ “chưa” và cụm “suốt đoạn”. Với Q9, đổi “sau khi” thành “trước khi” trên một bản thử riêng, đối chiếu với mốc đã xác minh. So sánh thứ hạng và lỗi theo từng họ truy vấn. Mỗi phương pháp có thể dùng thang điểm khác nhau.

**Bài tập không cần GPU.** Giả sử một đoạn có ba điểm khung là 0,1 – 0,9 – 0,2, đoạn khác có 0,6 – 0,6 – 0,6. Lấy điểm cao nhất cho đoạn đầu đứng trước, lấy trung bình cho đoạn sau đứng trước vì 0,4 nhỏ hơn 0,6. Đảo thứ tự ba khung trong mỗi đoạn vẫn giữ cả hai kết quả. Dùng Q9 để giải thích cần giữ thêm thông tin gì. Đây là số giả định để học cách gộp điểm.

<a id="du-lieu" name="du-lieu"></a>

## 3. Ma trận dữ liệu ban đầu

**T4-03 · CV03, CV07, CV19, CV23.** Bảng dưới tổng hợp tài liệu công khai cho [ba bộ đã chọn](README.md#ba-nguon). Kiểm tra từng gói và tập con riêng. Xác nhận quyền dùng dữ liệu trong kỳ thực tập trước khi lấy mẫu.

| Nguồn, căn cứ | Nên khai thác gì? | Bẫy dễ gặp và việc cần xác minh | Cách sử dụng trong nhóm |
| --- | --- | --- | --- |
| BDD100K · [công bố](https://arxiv.org/abs/1805.04687), [gói dữ liệu](https://github.com/bdd100k/bdd100k/blob/master/doc/source/download.rst), [thuộc tính](https://github.com/bdd100k/bdd100k/blob/master/doc/source/format.rst) | Video, ảnh, nhãn đối tượng. Tra `weather`, `scene`, `timeofday`, `trafficLightColor` và thông tin che khuất theo gói. | Gói ảnh 100K lấy khung ở giây 10. MOT 2020 là tập con lấy mẫu lại ở 5 Hz. Kiểm tra danh tính theo video và sự hiện diện thực của các trường. Một nhãn màu đèn chưa cho biết đèn áp dụng cho làn nào. | Bối cảnh, vật thể, đèn. Với chuỗi có thể theo dõi, thử phân biệt đứng cạnh vạch và băng qua. |
| CoVLA · [bài WACV](https://arxiv.org/abs/2408.10845), [mô tả các trường và điều kiện](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset) | Tra `frame_id`, `timestamp`, `vEgo`, `aEgo`, `brakePressed`, `trajectory`, `caption`. So sánh mô tả từ tín hiệu và thông tin do mô hình bổ sung. | Xác minh đơn vị thời gian, vận tốc, cách ghép khung. Mô tả sinh tự động có thể sai. Tách câu đề xuất trước khi lập chỉ mục. Đối chiếu riêng điều kiện cho video, CAN và mô tả. | Tham khảo cấu trúc mô tả và kiểm tra hành vi Ego. Phân biệt giảm tốc với đạp phanh. |
| Waymo E2E · [End-to-End Driving](https://waymo.com/intl/en-ca/open/data/e2e/), [định nghĩa E2EDFrame](https://github.com/waymo-research/waymo-open-dataset/blob/master/src/waymo_open_dataset/protos/end_to_end_driving_data.proto), [điều khoản](https://waymo.com/open/terms/) | Chuỗi nhiều camera, `frame`, `past_states`, `intent`. Đọc nhóm tình huống xe chen vào làn, người đi bộ, vật rơi. | Chọn đúng tập E2E. Tách ý định định tuyến khỏi chuyển động quan sát. Không dùng `future_states` hay điểm quỹ đạo làm bằng chứng về hành vi đã xảy ra hoặc mức khớp truy vấn. Kiểm tra trường theo tập con. | Kiểm tra góc nhìn, tương tác, Ego và tình huống khó. Tỷ lệ trong tập chọn lọc chưa đại diện cho giao thông thực. |

**Phiếu kiểm từng bộ dữ liệu.** Học trực tiếp kiểm 15 mẫu trên máy cá nhân. Bình rà ánh xạ nguồn, camera và thời gian. Phạm vi dùng cho PoC theo [ADR 0007](../../docs/adr/0007-phase2-indexing.md). Kiểm tra khả năng truy cập thực tế trên từng máy.

| Nguồn | Phiên bản, gói, tập con và mẫu ban đầu | Mã cảnh, camera, gốc thời gian, tần số, đơn vị | Trường đã thấy, thiếu, suy ra, chưa xác minh | Minh chứng và việc cần rà |
| --- | --- | --- | --- | --- |
| BDD100K | MOT val, bản sao 3ecc542, 5 đoạn cá nhân | videoName, front, frameIndex × 200.000 µs | 150 ảnh, 1.996 hộp. Còn thiếu ngữ nghĩa của làn và vạch. | [Nhật ký](../T4-03.md#cv07), chọn hai cảnh dev có thể mở lại |
| CoVLA | 0a6d39e, 5 video cá nhân | video_id, front, khung i × 50.000 µs | 3.000 cặp khung và caption. Chưa có tín hiệu xe độc lập. | [T4-03](../T4-03.md#cv11), rà quyền và đồng hồ khi thêm nguồn |
| Waymo E2E | camera v1.0.0 val, 5 chuỗi cá nhân | 31 bản ghi × 8 góc, thời gian chưa biết | 248 ảnh, lịch sử 4 Hz. Không ghép liên tục bằng hậu tố. | [T4-03](../T4-03.md#cv19), cần nguồn thời gian trước khi gán diễn biến |

Nếu được phép mở một mẫu, lấy hai mốc liên tiếp, kiểm tra khóa, đổi về thời gian tương đối, mở lại đoạn và ghi một trường có thể dùng ngay cùng một trường còn thiếu. Nếu chưa được cấp mẫu, ghi cách kiểm tra dự kiến và dùng [A/B giả lập](mau/canh.json) để duyệt cấu trúc. Giữ dữ liệu, đường dẫn nội bộ và quyền truy cập trong nơi nhóm được phép sử dụng.

<a id="so-sanh" name="so-sanh"></a>

## 4. Quyết định ở ngày 6 và phép thử ở ngày 8

| Câu hỏi | Giữ nguyên | Thay một yếu tố | Quan sát và cách quyết định |
| --- | --- | --- | --- |
| Một ảnh có đủ mô tả hành động? | Cùng người, đoạn và câu yêu cầu | Ảnh đầu → chuỗi có thời gian | Ghi nhận xét đúng, bỏ sót và đảo thứ tự. Nếu không phân biệt được, ưu tiên chuỗi ở các câu động. |
| Lỗi do từ hay do mô tả? | Cùng mô tả tay, câu, tập ứng viên, quy tắc chấm | TF-IDF → mã hóa nghĩa của mô tả | Xem Q1, Q4 có đổi đúng thứ hạng. Sau này thêm họ câu khác để kiểm tra tính ổn định. |
| Lỗi mô tả tác động thế nào đến tìm kiếm? | Đoạn, câu, bộ xếp hạng và K | Mô tả tay → mô tả mô hình | Nếu câu đúng bị mất, lần lại chi tiết bị thiếu trong mô tả. Chấm cả hai tầng. |
| Cách lấy khung có bỏ lỡ sự kiện ngắn? | Cùng đoạn, số khung và cách tính điểm | Lấy đều → ưu tiên lúc chuyển động theo tín hiệu đầu vào | Đếm lần thấy mốc cần thiết. Nếu dùng biên sự kiện do người chấm cung cấp thì ghi là phân tích có gợi ý, tách khỏi phép đo tìm kiếm. |

Ngày 8 ưu tiên **kiểm tra mô tả thủ công và một lượt xếp hạng**. Các phép còn lại là phương án nếu có tài nguyên hoặc chuyển sang tuần 3. Khi thay cả đầu vào và mô hình, chỉ so sánh toàn bộ phương án, chưa thể kết luận riêng bộ mã hóa tốt hơn.

**Quy tắc ra quyết định.** Lọc trước theo quyền dùng và khả năng chạy. Trong số phương án đủ điều kiện, ưu tiên phân biệt đúng cặp dễ nhầm, truy được bằng chứng và có chi phí phù hợp. Nếu bằng chứng ít, chọn cách đơn giản có thể tái hiện để lấy mốc đối chiếu. Ghi một điều kiện cụ thể khiến nhóm thử phương án khác, ví dụ kết quả thường bỏ sót thời điểm hoặc độ trễ vượt nhu cầu đã thống nhất.

<a id="tong-hop" name="tong-hop"></a>

## 5. Năm phần chờ trình mentor

Lead đã duyệt 40/40 CV nội bộ. Nhóm đã xác nhận 35/40 BG. Sau khi trình, ghi ngày mentor nhận từng phần, phản hồi và người xử lý vào [bảng bàn giao](../Phase-1.md#bg).

| Mốc | Người trình bày | Nội dung cần trình | Minh chứng và giới hạn |
| --- | --- | --- | --- |
| BG36 | T4-01 | Giải thích [nhãn](03-nhan-su-kien.md) và mô tả kiểu CoVLA qua A/B và ca D mất dấu. Tách quan sát khỏi đề xuất Ego. | [CV37](../T4-01.md#cv37) và [CV29](../T4-01.md#cv29). Hai phiếu A/B 0.1 lưu riêng trước khi so, trùng 4/4 trên đáp án đã biết. Bản 0.2 có 6 ý ở A, 3 ý ở B. |
| BG37 | T4-02 | Ba nguồn, lỗi Q4 của MiniLM, lựa chọn công cụ và giới hạn máy. | [Slide và lời trình bày](../T4-02/BG37-Phase-2.pptx) · [CV38](../T4-02.md#cv38). Học trực tiếp kiểm mẫu, Bình rà ánh xạ. Nêu vai trò API khi tạo C1, tìm kiếm cục bộ và nghiệm thu D3. |
| BG38 | T4-03 | [Kiến trúc 6 + 1](../Team4_Research_and_Technical_Design.md#ch12), hai PoC và D3. Mở lại kết quả đúng camera, minh họa rỗng và sai khóa. | [CV39](../T4-03.md#cv39). D10 khớp khi vận tốc giả lập của S-C giảm từ 8 xuống 6 rồi 4 m/s lúc người bước, chưa rõ khi ẩn tốc độ và không khớp khi giữ đều. |
| BG39 | T4-04 | [Sổ rủi ro](../T4-04/ho-so-T4-04.md#cv36), phương án dự phòng CPU và phân công tuần 3. | [Trao đổi với mentor](../T4-04/README.md) về hạ tầng, nhu cầu ngoài phạm vi đã chốt và yêu cầu nghiệm thu. |
| BG40 | T4-04 | [Taxonomy](01-taxonomy.md), [truy vấn](04-truy-van.md), Q9 so với Q12 và [năm chỉ số](06-danh-gia.md). | K chính 3, thêm K = 1, tIoU ≥ 0,5 khi rõ hai biên, DL20. Dự kiến 12 + 1 cảnh cho 32 lượt chính và 4 lượt can thiệp vi/en. Tách REG-01 và lượt xuyên ngôn ngữ. |

**Bảng quyết định để cập nhật sau mỗi lần rà**

| Ngày · tác giả | Câu hỏi và kết luận tạm | Nguồn hoặc nhật ký, mức kiểm chứng | Hạn chế, cách thử lại | Người duyệt, hạn |
| --- | --- | --- | --- | --- |
| 5 · T4-01 | Giữ E02 tách E03, ghi căn cứ theo câu. | [Nhật ký 0.2](../T4-01.md#cv17), đã rà trên kịch bản. | Kịch bản A/B đã công khai kỳ vọng; cần chấm mù lại trên cảnh thật tuần 3. | **T4-04 đã rà kịch bản** · [CV16](../T4-04/phieu-CV16.md) |
| 6 · T4-02 | Cùng caption, hai bộ mã hóa văn bản, K = 1 và 2. | [Cấu hình CV26](../T4-02/protocol.json), phát triển. | Ảnh–chữ và xuyên ngữ `vi ↔ en` thử riêng khi mở mẫu thật. | **T4-04 đã duyệt cấu hình `dev`** · [CV24](../T4-04/ho-so-T4-04.md#cv24) |
| 8 · T4-01 và T4-02 | Giữ TF-IDF làm mốc. MiniLM xếp A trên B cho Q4. | [Rà câu](../T4-01.md#cv29) · [điểm thô](../T4-02/ranks.json), đã chạy trên kịch bản. | Điểm chưa cho biết nguyên nhân. Cần kiểm E01 có phủ suốt đoạn hay không. | **T4-04 đã phân tích lỗi** · [CV32](../T4-04/phieu-cham/bien-ban-BG14-CV32.md) |
| 8 · T4-03 | Dùng bản kê và mở cục bộ, từ chối mã sai. | [BG26 và BG28](../T4-03.md#cv31), 3.398 khóa và 7 bộ lọc | Chưa chấm truy vấn ngữ nghĩa trên dữ liệu thật. | T4-04 đã rà BG35, chờ trình BG38 |
| 9–10 · T4-04 | Khóa quy tắc `DL20`, mở song ngữ `vi`/`en`, tách `REG-01`/dev khỏi eval và lập cổng kiểm toàn vẹn tự động. | [Hồ sơ T4-04](../T4-04/ho-so-T4-04.md) · [Script tự kiểm](../T4-04/check_integrity_and_metrics.py), đã vượt test 0.1 & 0.2. | Chưa đặt ngưỡng nghiệm thu số học khi chưa có đáp án độc lập. Hẹn sau lượt đối chứng đầu tuần 3. | Nhóm 4 & Mentor, BG39–BG40 |

**Dàn ý tóm tắt một trang.** Nêu người dùng và hai chức năng. Chọn một cảnh đi từ bằng chứng đến kết quả. Viết ba kết luận có nguồn, một lựa chọn kèm lý do, lỗi quan trọng nhất, điều chưa đo được và quyết định cần mentor hỗ trợ. Chốt việc đầu tuần 3 bằng tên người, đầu vào, minh chứng và giờ xem lại.

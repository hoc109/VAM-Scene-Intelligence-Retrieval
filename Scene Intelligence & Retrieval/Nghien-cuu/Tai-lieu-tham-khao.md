# Tài liệu tham khảo · Scene Intelligence & Retrieval

Danh mục tập hợp các nguồn nhóm đã trích dẫn trong hồ sơ Phase 1, theo bản `2026f58` ngày 25/12/2026. Các mã **R1–R48** dẫn về từng mục trong [Chương 14 của bản thiết kế](../Team4_Research_and_Technical_Design.md#ch14). Với nguồn bổ sung, cột cuối dẫn về tài liệu đã trích nguồn đó.

[Đề bài](#de-bai) · [Dữ liệu và nhãn](#du-lieu) · [Theo dõi và thời gian](#thoi-gian) · [Mô tả cảnh](#mo-ta) · [Truy xuất](#truy-xuat) · [Lưu trữ](#luu-tru) · [Đánh giá](#danh-gia)

## Tra nhanh theo công việc

| Cần giải thích điều gì? | Nguồn nên đọc cùng nhau | Minh chứng của nhóm |
| --- | --- | --- |
| T4-01 · Làm sao biết cùng một người đã đứng rồi bước xuống đường? | SORT và ByteTrack cho cách nối đối tượng qua các khung. TempCompass gợi ý thử đảo thứ tự. | [Quy tắc gán sự kiện](03-nhan-su-kien.md) · [Hồ sơ mô tả](../T4-01.md) |
| T4-02 · Vì sao cảnh có điểm cao vẫn có thể sai câu “đứng chờ suốt đoạn”? | TF-IDF, MiniLM và CLIP cho điểm ứng viên. CARIM đề cập truy vấn có nhiều điều kiện. QVHighlights giúp xác định khoảng cần kiểm. | [Bảng điểm hai câu tiếng Việt](../T4-02.md#cv30) · [Thử CLIP và kiểm thời gian](07-thuc-nghiem.md) |
| T4-03 · Làm sao mở lại đúng ảnh, camera và thời điểm? | Đối chiếu định dạng BDD100K, trường dữ liệu CoVLA và E2EDFrame của Waymo với các khóa trong schema 0.4. | [Ánh xạ nguồn](../T4-03.md#cv19) · [Kết quả mở lại](../T4-03.md#cv31) |
| T4-04 · Khi nào một kết quả đủ căn cứ để chấm? | FActScore gợi ý tách nhận xét. TREC và ir-measures cung cấp quy ước về đáp án và chỉ số truy xuất. | [Quy tắc chấm](06-danh-gia.md) · [Hồ sơ đánh giá](../T4-04/ho-so-T4-04.md) |

<a id="de-bai"></a>

## Đề bài và phạm vi dự án

| Tài liệu nội bộ | Nội dung dùng trong dự án | Dẫn chiếu |
| --- | --- | --- |
| *Team 4 – Scene Intelligence & Retrieval*, ảnh `image (6).png` | Kế hoạch sáu tuần, hai PoC và ba sản phẩm bàn giao. | [R1](../Team4_Research_and_Technical_Design.md#r1) |
| *Program Objective and Team Structure*, ảnh `image (5).png` | Mục tiêu chương trình và phân công giữa năm nhóm. | [R2](../Team4_Research_and_Technical_Design.md#r2) |

Bản thiết kế ghi tên hai ảnh đề bài. Hai tệp ảnh gốc nằm ngoài bản Git đã rà. [Kế hoạch nhóm](../task.md) · [Hồ sơ Phase 1](../Phase-1.md)

<a id="du-lieu"></a>

## Dữ liệu, phân loại cảnh và cấu trúc nhãn

Lead trực tiếp kiểm 5 mẫu mỗi nguồn. T4-03 phụ trách rà ánh xạ dữ liệu. 15 mẫu tạo ra 10 đoạn có trục thời gian và 248 ảnh Waymo lưu riêng theo camera. Nhóm dùng lô này để kiểm dữ liệu, lọc theo thuộc tính và mở lại bằng chứng. Kết quả xếp hạng mô hình hiện có dùng mẫu giả lập. [Nhật ký đọc 15 mẫu](../T4-03.md#cv07) · [Kết quả tích hợp](../Phase-1.md#rc5)

| Tài liệu | Cách nhóm sử dụng | Dẫn chiếu |
| --- | --- | --- |
| **BDD100K** · Yu và cộng sự, 2018. [A Diverse Driving Dataset for Heterogeneous Multitask Learning](https://arxiv.org/abs/1805.04687) | Xác định các nhiệm vụ, loại nhãn và phạm vi của bộ dữ liệu lái xe. | [Báo cáo](05-bao-cao.md#du-lieu) |
| **BDD100K MOT 2020** · [Gói dữ liệu](https://github.com/bdd100k/bdd100k/blob/master/doc/source/download.rst) · [Định dạng nhãn](https://github.com/bdd100k/bdd100k/blob/master/doc/source/format.rst) · [Điều khoản](https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst) | Tra ID theo video, hộp bao, cờ che khuất và nhịp lấy mẫu 5 Hz của MOT. | [R6](../Team4_Research_and_Technical_Design.md#r6) · [R16](../Team4_Research_and_Technical_Design.md#r16) · [Taxonomy](01-taxonomy.md) |
| **BDD100K-MOT** · [Bản sao cộng đồng của dronefreak](https://huggingface.co/datasets/dronefreak/BDD100K-MOT) | Nguồn của 5 chuỗi B01–B05, bản `3ecc542`. T4-03 đối chiếu 150 ảnh JPEG với 150 khung xem nhanh. | [T4-03](../T4-03.md#cv03) |
| **CoVLA** · Arai và cộng sự. [Comprehensive Vision-Language-Action Dataset for Autonomous Driving, WACV 2025](https://openaccess.thecvf.com/content/WACV2025/papers/Arai_CoVLA_Comprehensive_Vision-Language-Action_Dataset_for_Autonomous_Driving_WACV_2025_paper.pdf) · [arXiv](https://arxiv.org/abs/2408.10845) | Tham khảo cách nối mô tả thị giác với hành vi xe và cách ghi nguồn của từng nhận xét. | [R45](../Team4_Research_and_Technical_Design.md#r45) · [Schema](02-schema.md) |
| **CoVLA** · Turing Motors. [Trường dữ liệu và điều kiện truy cập](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset) · [Danh sách gói](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset/tree/main) | Lô `0a6d39e` gồm 5 MP4 và 5 JSONL, đã đọc 3.000 khung. Cần thêm gói trạng thái xe để xác minh vận tốc Ego độc lập. | [R7](../Team4_Research_and_Technical_Design.md#r7) · [R40](../Team4_Research_and_Technical_Design.md#r40) · [T4-03](../T4-03.md#cv07) |
| **Waymo End-to-End Driving** · [Tổng quan](https://waymo.com/intl/en-ca/open/data/e2e/) · [Tải dữ liệu](https://waymo.com/open/download/) · [Điều khoản](https://waymo.com/open/terms/) · [Định nghĩa E2EDFrame](https://github.com/waymo-research/waymo-open-dataset/blob/master/src/waymo_open_dataset/protos/end_to_end_driving_data.proto) | Đối chiếu 31 bản ghi từ 5 mã chuỗi, ghép ảnh theo camera. Các ảnh rời trong lô hiện tại thiếu mốc để xác nhận thời lượng hành động. | [R8](../Team4_Research_and_Technical_Design.md#r8) · [R17](../Team4_Research_and_Technical_Design.md#r17) · [R39](../Team4_Research_and_Technical_Design.md#r39) · [T4-03](../T4-03.md#cv11) |
| **Waymo Open Motion Dataset** · Ettinger và cộng sự, 2021. [Large Scale Interactive Motion Forecasting for Autonomous Driving](https://arxiv.org/abs/2104.10133) | Tham khảo cách mô tả tương tác nhiều tác nhân. Lô Waymo của nhóm lấy từ bộ End-to-End Driving. | [R12](../Team4_Research_and_Technical_Design.md#r12) |
| University of York · [Defining operating scenarios — Automotive guidance](https://www.york.ac.uk/assuring-autonomy/about/aaip/body-of-knowledge/required-behaviour/1-1/defining-operating-scenarios/automotive-guidance/) | Phân biệt trạng thái tại một thời điểm với diễn biến của một tình huống. | [R9](../Team4_Research_and_Technical_Design.md#r9) |
| ASAM · [OpenLABEL](https://www.asam.net/standards/detail/openlabel/) | Tham khảo cách tổ chức nhãn đối tượng, quan hệ và thẻ tình huống cho bộ phân loại nội bộ. | [Taxonomy](01-taxonomy.md) · [Báo cáo](05-bao-cao.md#ly-thuyet) |
| JSON Schema · [Draft 2020-12](https://json-schema.org/draft/2020-12) · [Validation](https://json-schema.org/draft/2020-12/json-schema-validation) | Quy định trường bắt buộc, kiểu dữ liệu và các kiểm tra bổ sung khi đọc bản ghi D1. | [R36](../Team4_Research_and_Technical_Design.md#r36) · [Schema 0.4](scene.schema.json) |

<a id="thoi-gian"></a>

## Phát hiện, theo dõi và diễn biến theo thời gian

| Tài liệu | Đóng góp cho thiết kế | Dẫn chiếu |
| --- | --- | --- |
| **DETR** · Carion và cộng sự, 2020. [End-to-End Object Detection with Transformers](https://arxiv.org/abs/2005.12872) | Phát hiện loại và vị trí của từng đối tượng trên một khung ảnh. | [T4-01](../T4-01.md#cv05) |
| **SSDLite** · TorchVision. [SSDLite320 MobileNetV3 Large](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.detection.ssdlite320_mobilenet_v3_large.html) | Tra đầu vào và trọng số của bộ phát hiện trên CPU. Nhóm mới kiểm kiến trúc với đầu vào trống. | [R13](../Team4_Research_and_Technical_Design.md#r13) |
| **SORT** · Bewley và cộng sự, 2016. [Simple Online and Realtime Tracking](https://arxiv.org/abs/1602.00763) · [Mã tham chiếu](https://github.com/abewley/sort/blob/master/sort.py) | Ghép hộp dự đoán với hộp quan sát theo quan hệ một–một khi có nhiều người trong khung. | [R14](../Team4_Research_and_Technical_Design.md#r14) · [R15](../Team4_Research_and_Technical_Design.md#r15) |
| **Deep SORT** · Wojke, Bewley và Paulus, 2017. [Simple Online and Realtime Tracking with a Deep Association Metric](https://arxiv.org/abs/1703.07402) | Dùng đặc trưng ngoại hình để nhận lại đối tượng sau khi bị che khuất. | [R18](../Team4_Research_and_Technical_Design.md#r18) |
| **ByteTrack** · Zhang và cộng sự, 2021. [Multi-Object Tracking by Associating Every Detection Box](https://arxiv.org/abs/2110.06864) | Xem xét các hộp có điểm thấp để nối lại vệt theo dõi khi đối tượng bị che một phần. | [T4-01](../T4-01.md#cv05) |
| Feichtenhofer, Pinz và Zisserman, 2017. [Detect to Track and Track to Detect](https://arxiv.org/abs/1710.03958) | Phối hợp phát hiện và theo dõi để liên kết quan sát qua các khung. | [R19](../Team4_Research_and_Technical_Design.md#r19) |
| **CenterPoint** · Yin, Zhou và Krähenbühl, 2020. [Center-based 3D Object Detection and Tracking](https://arxiv.org/abs/2006.11275) | Tham khảo cách biểu diễn đối tượng bằng tâm và hộp 3D khi có đám mây điểm. | [R20](../Team4_Research_and_Technical_Design.md#r20) |
| **TimeSformer** · Bertasius, Wang và Torresani, 2021. [Is Space-Time Attention All You Need for Video Understanding?](https://arxiv.org/abs/2102.05095) | Tìm hiểu cơ chế chú ý theo không gian và thời gian giữa các khung. | [R21](../Team4_Research_and_Technical_Design.md#r21) |
| **ActionFormer** · Zhang, Wu và Li, 2022. [Localizing Moments of Actions with Transformers](https://arxiv.org/abs/2202.07925) | Định vị mốc bắt đầu và kết thúc của hành động trong video dài. | [R22](../Team4_Research_and_Technical_Design.md#r22) |
| NIST/SEMATECH · [Censoring, mục 8.1.3.1](https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm) | Ghi nhận biên cuối chưa quan sát được khi đoạn phim kết thúc lúc người vẫn đang qua đường. | [R23](../Team4_Research_and_Technical_Design.md#r23) |

<a id="mo-ta"></a>

## Mô tả cảnh và mô hình thị giác–ngôn ngữ

PoC 1 tạo câu từ quan sát có bằng chứng. Nhóm đã thử riêng SmolVLM trên bốn ảnh mỗi cảnh, theo thứ tự thuận và đảo. Lượt thử này cho thấy mô hình có thể kể đúng bối cảnh nhưng bỏ sót diễn biến của người đi bộ. [Biên bản thử mô hình](07-thuc-nghiem.md) · [So sánh các ứng viên](../Team4_Research_and_Technical_Design.md#ch07)

| Tài liệu | Đóng góp cho thiết kế | Dẫn chiếu |
| --- | --- | --- |
| **DriveLM** · Sima và cộng sự, 2023. [Driving with Graph Visual Question Answering](https://arxiv.org/abs/2312.14150) | Liên kết câu hỏi về đối tượng với quan hệ và hành vi trong cảnh lái xe. | [T4-01](../T4-01.md#cv09) |
| **BLIP** · Li và cộng sự, 2022. [Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation](https://arxiv.org/abs/2201.12086) | Tham khảo cách sinh chú thích từ từng ảnh và giới hạn khi suy hành động từ một khung. | [Báo cáo](05-bao-cao.md#mo-hinh) |
| **LLaVA** · Liu và cộng sự, 2023. [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485) | Tìm hiểu cách kết hợp đầu vào thị giác với chỉ dẫn bằng ngôn ngữ. | [R24](../Team4_Research_and_Technical_Design.md#r24) |
| **Video-LLaVA** · Lin và cộng sự, 2023. [Learning United Visual Representation by Alignment Before Projection](https://arxiv.org/abs/2311.10122) | Khảo sát biểu diễn chung cho ảnh và video khi sinh mô tả. | [R25](../Team4_Research_and_Technical_Design.md#r25) |
| **VideoLLaMA 2** · Cheng và cộng sự, 2024. [Advancing Spatial-Temporal Modeling and Audio Understanding in Video-LLMs](https://arxiv.org/abs/2406.07476) · [Bản 7B](https://huggingface.co/DAMO-NLP-SG/VideoLLaMA2-7B) | Khảo sát cách xử lý chuỗi khung, ngôn ngữ đầu ra và yêu cầu máy. | [T4-02](../T4-02.md#cv18) |
| **SmolVLM** · Hugging Face. [SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) · [Bản đã thử trên CPU](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/d039ab0d4b9311b617e8ffec1d06c8464364aeb3) | Kiểm tra khả năng mô tả thay đổi trên tám ảnh Ngày 1 và độ nhạy khi đảo chuỗi. | [R44](../Team4_Research_and_Technical_Design.md#r44) |
| **Qwen4** · Qwen. [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Transformers](https://huggingface.co/docs/transformers/model_doc/qwen4) · [Danh sách tệp](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/main) · [Bản đã rà](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8) | Đối chiếu khả năng nhận video và dung lượng tải. Nhóm còn chờ xác nhận phiên bản và tài nguyên chạy. | [R5](../Team4_Research_and_Technical_Design.md#r5) · [R38](../Team4_Research_and_Technical_Design.md#r38) · [T4-02](../T4-02.md#cv18) |
| **OpenVLA** · Kim và cộng sự, 2024. [An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) | Tham khảo sự khác biệt giữa mô tả quan sát, đề xuất hành động và dự đoán hành động trong robot. | [R26](../Team4_Research_and_Technical_Design.md#r26) |

<a id="truy-xuat"></a>

## Truy xuất cảnh bằng câu hỏi

Trong phép thử tiếng Việt trên hai mô tả A/B, TF-IDF xếp đúng cả Q1 và Q4, MiniLM xếp đúng Q1. Ở lượt ảnh–chữ tiếng Anh, CLIP và TF-IDF cùng ưu tiên A cho Q4. Kiểm tra thời gian bằng nhãn sẵn có đã loại A vì người đó bước xuống đường. [Thử trên văn bản](../T4-02.md#cv30) · [Thử trên ảnh](07-thuc-nghiem.md) · [Quy tắc kiểm chứng](../Team4_Research_and_Technical_Design.md#gate)

### Tìm theo từ khóa và ngữ nghĩa

| Tài liệu | Đóng góp cho PoC 2 | Dẫn chiếu |
| --- | --- | --- |
| Stanford CS124 · *Introduction to Information Retrieval*. [Xếp hạng, trang 2–5](https://web.stanford.edu/class/cs124/lec/ir-2.pdf#page=2) · [Nhu cầu tìm kiếm, trang 70](https://web.stanford.edu/class/cs124/lec/ir-2.pdf#page=70) | Xác định đơn vị kết quả và tiêu chí để người chấm đối chiếu câu hỏi với đoạn video. | [Bài giảng Ngày 1](../Ngay-01/Bai-giang-5-khai-niem.md) |
| scikit-learn · [TF-IDF](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) · [Cosine similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) | Cách tính trọng số từ và mức tương đồng giữa truy vấn với mô tả. Nhóm dùng TF-IDF làm mốc so sánh trên CPU. | [R27](../Team4_Research_and_Technical_Design.md#r27) · [Thử thay một từ](../T4-02/Day01/research_notes.md) |
| **Sentence-BERT** · Reimers và Gurevych, 2019. [Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084) · [Hướng dẫn Semantic Search](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) | Biểu diễn câu hỏi và mô tả thành vector để tìm các cách diễn đạt gần nghĩa. | [R28](../Team4_Research_and_Technical_Design.md#r28) · [Ghi chú Ngày 1](../T4-02/Day01/research_notes.md) |
| **MiniLM đa ngôn ngữ** · Sentence Transformers. [paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) | Mã hóa câu thành vector 384 chiều. Nhóm thử bản ONNX lượng tử hóa trên cùng đầu vào với TF-IDF. | [R41](../Team4_Research_and_Technical_Design.md#r41) · [Cấu hình](../T4-02/protocol.json) · [Điểm thô](../T4-02/ranks.json) |
| **Multilingual E5** · Wang và cộng sự, 2024. [Multilingual E5 Text Embeddings](https://arxiv.org/abs/2402.05672) | Ứng viên để thử cách diễn đạt lại, phủ định và câu hỏi đa ngôn ngữ. | [Báo cáo](05-bao-cao.md#mo-hinh) |

### So khớp ảnh với câu và gộp thứ hạng

| Tài liệu | Đóng góp cho PoC 2 | Dẫn chiếu |
| --- | --- | --- |
| **CLIP** · Radford và cộng sự, ICML 2021. [Learning Transferable Visual Models From Natural Language Supervision](https://proceedings.mlr.press/v139/radford21a.html) · [PDF, hình 3](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf) · [arXiv](https://arxiv.org/abs/2103.00020) | Giải thích cách mã hóa ảnh và văn bản trong cùng không gian để xếp hạng khung hình. | [R29](../Team4_Research_and_Technical_Design.md#r29) · [So sánh encoder](05-bao-cao.md#mo-hinh) |
| **CLIP ViT-B/32** · OpenAI. [Giới thiệu](https://openai.com/index/clip/) · [Mã nguồn](https://github.com/openai/CLIP) · [Thẻ mô hình](https://huggingface.co/openai/clip-vit-base-patch32) · [Bản ONNX của Xenova](https://huggingface.co/Xenova/clip-vit-base-patch32/tree/6b7c523703ae26e39be4b03774966f8571c7f523) | Nhóm dùng bản ONNX của Xenova để chấm từng khung trên CPU với câu hỏi tiếng Anh. | [R3](../Team4_Research_and_Technical_Design.md#r3) · [R43](../Team4_Research_and_Technical_Design.md#r43) · [T4-02](../T4-02.md#cv06) |
| **SigLIP** · Zhai và cộng sự, 2023. [Sigmoid Loss for Language Image Pre-Training](https://arxiv.org/abs/2303.15343) | Cơ sở của cách học từ từng cặp ảnh–chữ bằng hàm mất mát sigmoid. | [R30](../Team4_Research_and_Technical_Design.md#r30) |
| **SigLIP 2** · Tschannen và cộng sự, 2025. [Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](https://arxiv.org/abs/2502.14786) · [Toàn văn, mục 2.2](https://arxiv.org/html/2502.14786v1) | Đề xuất thử tìm ảnh bằng câu tiếng Việt và tiếng Anh trên cùng khung hình. | [R31](../Team4_Research_and_Technical_Design.md#r31) · [Báo cáo](05-bao-cao.md#mo-hinh) |
| **SigLIP 2 Base** · Google. [Bản 224](https://huggingface.co/google/siglip2-base-patch16-224) · [Cấu hình tiền xử lý](https://huggingface.co/google/siglip2-base-patch16-224/blob/main/preprocessor_config.json) · [Bản 384](https://huggingface.co/google/siglip2-base-patch16-384) | Hai ứng viên để so chi phí với khả năng nhận ra vật nhỏ, như đèn hoặc người đi bộ ở xa. | [R4](../Team4_Research_and_Technical_Design.md#r4) · [R32](../Team4_Research_and_Technical_Design.md#r32) · [R37](../Team4_Research_and_Technical_Design.md#r37) |
| **Reciprocal Rank Fusion** · Cormack, Clarke và Büttcher, SIGIR 2009. [Bài báo RRF](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) | Gộp hạng do TF-IDF và CLIP tạo ra. Phép thử của nhóm dùng hằng số 60. | [R35](../Team4_Research_and_Technical_Design.md#r35) · [Thực nghiệm](07-thuc-nghiem.md) |

### Định vị khoảnh khắc và truy vấn nhiều điều kiện

| Tài liệu | Đóng góp cho PoC 2 | Dẫn chiếu |
| --- | --- | --- |
| **TALL** · Gao và cộng sự, 2017. [Temporal Activity Localization via Language Query](https://arxiv.org/abs/1705.02101) | Gắn câu hỏi với khoảng thời gian xảy ra hành động trong video. | [R10](../Team4_Research_and_Technical_Design.md#r10) |
| **QVHighlights** · Lei, Berg và Bansal, 2021. [Detecting Moments and Highlights in Videos via Natural Language Queries](https://arxiv.org/abs/2107.09609) | Một câu có thể khớp nhiều khoảng. Chấm riêng việc chọn đúng đoạn và xác định đúng thời điểm. | [T4-02](../T4-02.md#cv14) · [Đánh giá](06-danh-gia.md) |
| **CARIM** · Ki và cộng sự, ICCV 2025. [Caption-Based Autonomous Driving Scene Retrieval via Inclusive Text Matching](https://openaccess.thecvf.com/content/ICCV2025/papers/Ki_CARIM_Caption-Based_Autonomous_Driving_Scene_Retrieval_via_Inclusive_Text_Matching_ICCV_2025_paper.pdf) | Phân tích lỗi chỉ khớp một phần câu hỏi, chẳng hạn đúng chủ thể nhưng sai hành động. | [R46](../Team4_Research_and_Technical_Design.md#r46) |
| **RefAV** · Davidson, Ramanan và Peri, CVPR 2026. [Towards Planning-Centric Scenario Mining](https://cainand.github.io/RefAV/) | Xác định đúng các bên tham gia tương tác và quan hệ giữa họ trong không gian và thời gian. | [R47](../Team4_Research_and_Technical_Design.md#r47) |
| **STRIVE-D** · Yao và cộng sự, 2026. [Driving Video Retrieval for Complex Queries with Structured Grounding](https://arxiv.org/abs/2606.09109) | Tham khảo cách kiểm độ tin cậy của quy tắc theo dữ liệu và kết hợp nhiều tín hiệu tìm kiếm. | [R48](../Team4_Research_and_Technical_Design.md#r48) |

<a id="luu-tru"></a>

## Lưu trữ, chỉ mục và bộ lọc

| Tài liệu | Cách nhóm sử dụng | Dẫn chiếu |
| --- | --- | --- |
| DuckDB · [Reading and Writing Parquet Files](https://duckdb.org/docs/current/data/parquet/overview) | Đã thử ghi và đọc lại metadata của ba cảnh giả lập bằng DuckDB 1.4.3. | [R42](../Team4_Research_and_Technical_Design.md#r42) · [Kiểm tra lưu trữ](../T4-03.md#cv35) |
| Faiss · [Tài liệu tìm kiếm vector](https://faiss.ai/) | Phương án lập chỉ mục cục bộ khi chi phí quét hết kho tăng cao. | [R33](../Team4_Research_and_Technical_Design.md#r33) |
| Qdrant · [Filtering](https://qdrant.tech/documentation/search/filtering/) · [Đường dẫn trong hồ sơ T4-03](https://qdrant.tech/documentation/concepts/filtering/) | Khảo sát lọc theo các trường đi kèm vector, như nguồn và camera. | [R34](../Team4_Research_and_Technical_Design.md#r34) · [T4-03](../T4-03.md#cv15) |
| pgvector · [Kho mã và chỉ mục](https://github.com/pgvector/pgvector) · [Filtering](https://github.com/pgvector/pgvector#filtering) | Phân tích nguy cơ bỏ sót ứng viên khi lọc sau bước tìm gần đúng. | [Báo cáo](05-bao-cao.md#ly-thuyet) · [T4-03](../T4-03.md#cv15) |

<a id="danh-gia"></a>

## Chấm mô tả và đánh giá truy xuất

Nhóm đã sàng lọc 180 cặp câu hỏi–mẫu để ưu tiên xem lại nguồn. Việc xác lập đáp án cho dữ liệu thật còn chờ chấm độc lập. Khi báo cáo, cần ghi rõ tập phát triển 13 lượt, ca hồi quy REG-01 và thiết kế đánh giá 36 lượt song ngữ. [Sàng lọc 12 truy vấn](04-truy-van.md#sang-loc) · [Thiết kế bộ câu](../Team4_Research_and_Technical_Design.md#ch10) · [Quy tắc chấm](../Team4_Research_and_Technical_Design.md#ch11)

| Tài liệu | Đóng góp cho đánh giá | Dẫn chiếu |
| --- | --- | --- |
| **TempCompass** · Liu và cộng sự, Findings of ACL 2024. [Do Video LLMs Really Understand Videos?](https://aclanthology.org/2024.findings-acl.517/) | Dùng cặp cùng nội dung tĩnh nhưng thay đổi thứ tự để kiểm khả năng hiểu diễn biến. | [R11](../Team4_Research_and_Technical_Design.md#r11) |
| Liu và Wan, EMNLP 2023. [Models See Hallucinations: Evaluating the Factuality in Video Captioning](https://aclanthology.org/2023.emnlp-main.723/) | Kiểm tra mô tả có thêm chi tiết thiếu bằng chứng trong video hay không. | [Đánh giá mô tả](06-danh-gia.md) |
| **FActScore** · Min và cộng sự, EMNLP 2023. [Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](https://aclanthology.org/2023.emnlp-main.741/) | Gợi ý tách câu thành từng nhận xét có thể kiểm chứng. Nhóm thiết kế quy tắc chấm thủ công cho cảnh giao thông. | [Đánh giá mô tả](06-danh-gia.md) |
| NIST TREC · [English Relevance Judgements](https://trec.nist.gov/data/qrels_eng/) | Cách lưu phán xét mức phù hợp của từng cặp truy vấn–đoạn trong bảng đáp án `qrels`. | [Bài giảng Ngày 1](../Ngay-01/Bai-giang-5-khai-niem.md) · [Mẫu qrels](../T4-04/phieu-cham/qrels.schema.json) |
| ir-measures · [Measures](https://ir-measur.es/en/latest/measures.html) | Đối chiếu định nghĩa Precision@K, Recall@K và Success@K khi lập bảng kết quả. | [Đánh giá truy xuất](06-danh-gia.md) |
| ActivityNet · [Mã tính segment_iou](https://github.com/activitynet/ActivityNet/blob/master/Evaluation/utils.py) | Đo mức chồng lấp của khoảng thời gian dự đoán với khoảng tham chiếu. | [Đánh giá truy xuất](06-danh-gia.md) |
| Google Machine Learning Crash Course · [Categorical data, phần Human raters](https://developers.google.com/machine-learning/crash-course/categorical-data/issues) | Nhận diện sai lệch khi gán nhãn, lưu phiếu riêng và rà bất đồng giữa người chấm. | [T4-04](../T4-04.md#nghiem-thu) |
| scikit-learn · [Cross-validation iterators for grouped data](https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data) | Giữ các đoạn cắt và các góc máy cùng cảnh gốc ở cùng một phía khi chia tập. | [T4-04](../T4-04.md#nghiem-thu) |

**Cách ghi nguồn.** Năm đi kèm tên hội nghị là năm công bố tại hội nghị. Với các bài dẫn theo arXiv, năm là năm đăng bản đầu. Danh mục giữ 83 địa chỉ web khác nhau trong các liên kết Markdown của dự án, gồm 47 địa chỉ ở Chương 14 và 36 địa chỉ bổ sung. Các bản xuất bản, tệp PDF và phiên bản mô hình của cùng một công trình được đặt cạnh nhau.

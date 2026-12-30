# ADR 0007 · Tạo mô tả khi lập chỉ mục, tìm kiếm cục bộ

**Đã chốt thiết kế nội bộ ngày 30/12/2026.** T4-04 Đỗ Quốc Học duyệt cho Phase 2. Trạng thái triển khai và các phép đo còn mở. [Sơ đồ](../team4-architecture.svg) · [Lịch và người nhận](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#kien-truc) · [Thiết kế §12](../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch12)

## Phạm vi thay đổi

- Thay phần giới hạn nơi xử lý ở [0005](0005-local-data.md) và mục 1–2 của [0006](0006-phase2.md) về Drive, API và vai trò Qwen4. Giữ phạm vi bốn thành viên, mục đích nghiên cứu và PoC, CPU, tách tập, quy trình chấm và các chỉ số.
- Cụ thể hóa [0001](0001-scope.md) và bổ sung [0003](0003-evidence.md) về truy vấn, chỉ mục và [0004](0004-evaluation.md) về kiểm lại. Giữ [D1 0.4](0002-d1.md), D2 cho hai PoC, D3 đánh giá. Tầng 07 ngoài sáu tuần.
- Theo Lead, mentor đã đồng ý cho nhóm tải từng phần, dùng Google Drive chung và gọi Qwen4-35B-A3B API (vùng Singapore, Free Quota Only) trên tập clip mẫu của cả ba nguồn BDD100K, CoVLA và Waymo E2E để sinh mô tả C1 trong phạm vi nghiên cứu và PoC. Việc chọn công cụ và phân công dưới đây là quyết định nội bộ; BG44 vẫn kiểm điều kiện kỹ thuật 0 đồng, hạn mức và số dư trước khi gọi. BG36–40 vẫn chờ trình và xác nhận.

## Vì sao chia thành ba bước?

Máy tham chiếu từng không đủ chỗ cho bộ tệp Qwen4 đầy đủ. Mô hình nhận diện cục bộ gợi ý người và xe trong khung. VLM diễn đạt diễn biến giữa các khung. Hai kết quả có thể sai độc lập. Khi một người đứng sát vạch rồi bước xuống đường, điểm giống câu “đứng suốt đoạn” vẫn có thể cao. Nhóm cần mở lại đúng khung để kiểm tra.

| Bước | Lựa chọn và đầu ra | Dùng API mô hình |
|---|---|---|
| Chuẩn bị | Bình lọc tập con theo metadata, kiểm tự động nhãn có sẵn và chuẩn hóa khung D1. G053 R2 gợi ý hộp thiếu. Người ngoài cặp chấm rà CVAT. Bình ghép nhãn và sự kiện với D1 0.4. | Không |
| Lập chỉ mục | Chi chuẩn bị lệnh. Bình kiểm cache, tạo bản dự đoán C1, dùng quy tắc và bằng chứng độc lập để lọc thành C2. C2 cung cấp mô tả PoC 1. Lưu metadata và mô tả trong SQLite, vector trong NumPy. | Chỉ khi cần sinh C1 mới, đủ điều kiện và còn hạn mức miễn phí |
| Tìm và phát lại | Chiến phân tích câu vi/en, xếp hạng, kiểm chứng từng ứng viên, gộp trùng rồi cắt Top K. Mở đoạn và lý do trong PoC 2. Học tổng hợp D3 sau khi khóa phiếu. | Không, kể cả khi thiếu caption |

**Lựa chọn khác.** Dùng VLM lớn ngay trên máy vượt khả năng máy tham chiếu ở lần khảo sát. Gọi VLM mỗi truy vấn sẽ lặp chi phí và làm thay đổi đầu vào giữa các lượt đo. Giữ đường CPU theo mẫu và TF-IDF để nhóm có thể chạy khi thiếu mạng hoặc trọng số. MiniLM là đối chứng văn bản, CLIP là nhánh ảnh, SigLIP 2 Base là thử nghiệm tùy tài nguyên. Kho 6–10 đoạn dùng quét toàn bộ. Chưa cần FAISS hay Qdrant.

<a id="nguon"></a>

## Nguồn và môi trường

BG41 do Bình lập bản kê theo nguồn, phiên bản, người nhận và máy. BG44 do Học rà. Tách ba quyền đọc tại máy, lưu trong Drive của nhóm và gửi khung tới từng nhà cung cấp. Ghi căn cứ và trạng thái cho **từng đích**. Khi một đích chưa rõ, giữ phần đó ở máy đã được phép và tiếp tục phần khác. Chỉ tải phần cần dùng. Kiểm mã băm sau khi đồng bộ. Không mở liên kết công khai hoặc đồng bộ trực tiếp cơ sở SQLite đang ghi.

| Nguồn | Cách áp dụng khi chuẩn bị lô |
|---|---|
| [BDD100K MOT](https://huggingface.co/datasets/dronefreak/BDD100K-MOT) | Ưu tiên cặp qua vạch và đứng chờ. Đối chiếu [giấy phép dữ liệu](https://raw.githubusercontent.com/bdd100k/bdd100k/master/doc/source/license.rst) của bản dùng, giữ đủ thông báo bản quyền và điều kiện trên bản sao. |
| [CoVLA](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset) | Dùng video và tín hiệu đồng bộ để kiểm Ego. Mục 2 và 4 yêu cầu chấp thuận trước bằng văn bản của Turing khi phân phối lại hoặc tiết lộ cho bên thứ ba. Nếu chưa có căn cứ cho đích đó, dùng bản tại máy. |
| [Waymo E2E](https://waymo.com/open/terms/) | Kiểm đăng ký và chấp nhận điều khoản của người nhận theo mục Sharing, phạm vi phi thương mại và điều kiện cho đích xử lý. Không suy quyền gửi API từ quyền tải. Với lô ảnh đơn thiếu đồng hồ, giữ `snapshot` và `null`. |

Drive giới hạn thành viên được phép theo từng thư mục. Giữ phiếu riêng, đáp án, bảng giải mã, cache thí nghiệm và hạng kín trong vùng cục bộ có kiểm soát. Không đưa khóa API, tệp gốc, ID hạn chế hay liên kết cấp quyền vào Git, bảng theo dõi hoặc log. Prompt không chứa bí mật, ID gốc hay đáp án. Khi gửi khung đã duyệt, chỉ gửi khung cần thiết và yêu cầu trung tính. Không mở rộng sang huấn luyện, thương mại hoặc phát hành bộ dữ liệu.

<a id="quota"></a>

## Giới hạn API 0 đồng

1. VLM chính là [Qwen4-35B-A3B](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/qwen4-35b-a3b) qua API. Tại BG44 ngày 11, Học đối chiếu [điều kiện miễn phí của Alibaba Cloud](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/new-free-quota). Hạn mức miễn phí chỉ áp dụng cho model có quota tại Singapore, với suy luận trực tiếp. Free Quota Only mặc định tắt. Phải thấy chế độ này có hiệu lực cho đúng model, hạn dùng và số dư đủ. Nếu không xác minh được thì dừng. Không bật dịch vụ tính phí hoặc mặc định tài khoản đã được cấp quota.

   Kiểm lại đúng nguồn, đích, tài khoản, model, hạn, số dư và chế độ chặn phí trước BG50, BG60 và từng lượt mới, kể cả BG79. Ghi mã biên bản, thời điểm và kết quả, không lưu thông tin xác thực. Bảng Excel chỉ nhắc kiểm tra, không điều khiển tài khoản.

2. Nếu không xác nhận được giới hạn 0 đồng, hết hạn, hết lượt hoặc lỗi không rõ đã trừ token chưa, dừng gọi, đối soát rồi mới thử tiếp. Không tự chuyển sang trả phí hoặc đổi model giữa lô. Ghi số lượt gọi, token vào/ra, thời gian, lỗi và chi phí đã xác minh. Thiếu số đo ghi “chưa xác minh”. Không dùng số 0 thay số thiếu.
3. [Gemini Free Tier](https://ai.google.dev/gemini-api/docs/pricing) chỉ dự phòng khi đúng dự án miễn phí và đáp ứng [điều kiện xử lý riêng](https://ai.google.dev/gemini-api/terms#unpaid-services). Nếu không, chọn VLM local làm đối chứng hoặc dự phòng. Mỗi phương án có mã lượt, phiên bản và báo cáo riêng. Muốn so trọn kho phải chạy đồng nhất trên cùng phạm vi và chấm lại phần bị ảnh hưởng. Câu theo mẫu chỉ là baseline CPU.
4. Mẫu tập dượt ngày 13–15 dùng để ước tính chi phí. BG60 dành trước thời gian và quota cho N đoạn, clip chính, biến thể H1 nếu cần và lượt tái chạy từ ảnh BG79. Giữ kín clip dự phòng. Không tính một lượt đọc cache thành một lần suy luận mới.

<a id="gan-nhan"></a>

## Gán nhãn bán tự động và tách đáp án

**Lý do.** Hộp cho biết vị trí trong một khung. Câu “đứng suốt đoạn” cần thêm đúng người, đúng vạch và độ phủ thời gian. Vẽ lại toàn bộ hộp đã có làm tăng công. Nếu người chấm thấy nhãn gợi ý của cảnh mình chấm, phán xét có thể bị ảnh hưởng.

1. **Chọn dữ liệu.** [Bình sàng lọc 20–25 đoạn ngày 11–13](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#chon-lo). Loại trùng theo video gốc, tách dev, tập dượt, kho, RQ3 và eval. Với một đoạn tập dượt, cần 11–15 đoạn đủ điều kiện gồm hai dev, một tập dượt, N = 6–10 cho truy xuất và hai clip RQ3. Học chốt N sau khi xem cả thời gian chạy máy và công rà từng người. Không dùng ảnh đơn để bù số đoạn thiếu.
2. **Tạo nhãn đầu vào.** Ưu tiên nhãn nguồn hợp lệ. Khi thiếu, Chi thử [G053 YOLO26m R2](https://github.com/hoc109/g053-adas-dataengine/blob/0b0c172141a0e06e7e38cc9f2364084cefcf984d/engine.py#L9) và tùy chọn ByteTrack. [Bản xuất CVAT theo ảnh](https://github.com/hoc109/g053-adas-dataengine/blob/0b0c172141a0e06e7e38cc9f2364084cefcf984d/cvat_export.py#L8-L62) không thay cho track đã rà. Tách nhãn nguồn và gợi ý thành các lớp riêng trước khi rà. Ghi mã băm model và mức đã kiểm trùng với dữ liệu huấn luyện.
3. **Rà và chuyển đổi.** Người ngoài cặp kiểm hộp, ID, khoảng mất dấu, khung và sự kiện. Chiến giao quy tắc, Chi giao lệnh trích, Bình kiểm D1. Vạch có căn cứ dùng `traffic_control` với nhãn `crosswalk`. Giữ hình học, hộp và lớp chưa được schema hỗ trợ trong tệp phụ. Dùng nguồn và khung trong `provenance` để truy ngược, không sửa hợp đồng D1. Thiếu chứng cứ thì giữ chưa rõ.
4. **Giữ độc lập.** [Bảng phân công](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#gan-nhan) tách người rà nhãn khỏi hai người chấm trên mỗi đoạn, kể từ lúc sàng lọc. Bình vận hành tự động với mã trung tính. Nếu cần mở nhãn trên đoạn Bình chấm, chuyển người ngoài cặp xử lý. Cặp chấm quan sát nguồn sạch, chốt phán xét truy xuất trước khi đọc mô tả. Với RQ3 chỉ mở hai bản ẩn mã sau khi khóa quan sát. Hai phiếu mù [ngày 18](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#ngay-18) chỉ so C1 với C2. Ghi riêng H1 (ảnh đầu và chuỗi khung) tại [BG50](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#ngay-13) hoặc lượt bổ sung. Học rà quy trình, phân xử và giữ qrels ngoài D1, prompt và hai chỉ mục.
5. **Phiên bản.** Bảo toàn nguồn, pre-label, bản người sửa, bản kê và biên bản. Chỉ ghi sửa mới, căn cứ, người và thời gian. Nếu chỉ sửa bằng chứng thì lọc lại C2 từ C1 và dựng lại phần phụ thuộc. Nếu sửa sau khi chấm, khóa phiên bản mới và đánh giá lại phần bị ảnh hưởng. Tách kết quả tự động, dùng nhãn nguồn và có người hỗ trợ.

**Khối lượng.** Ngày 11–13 thử G053, CVAT, SQLite và khung Streamlit trên giả lập hoặc lô tập dượt. Ngày 16 dành 14:00–15:00 cho máy và 15:00–16:15 cho phần rà nhãn. Nếu trễ, ghi lý do và dời phần phụ thuộc trước khi lọc C2. Không bỏ lượt chấm để kịp giờ.

## Bốn cải tiến và cách kiểm

### 1. Phân tích câu hỏi

Tách mệnh đề tiếng Việt có dấu, không dấu và tiếng Anh trong các ý định đã đăng ký. Chuẩn hóa thứ tự theo “trước khi”, “sau khi”, “rồi”, “before”, “after”, “then”. Giữ phủ định, vai, lượng từ “suốt”, phạm vi và từng khoảng quan sát. Câu mơ hồ cần hỏi lại. Với câu ngoài phạm vi, trả `unsupported_query`. Thiếu căn cứ giữ `unknown`. Không nối hai người, hai camera hay hai đoạn ngăn bởi mất dấu. [Ca kiểm BG55–56](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#parser) tách khỏi mẫu số dev và eval.

TF-IDF làm mốc. So MiniLM trên cùng văn bản. Khi gộp chữ và ảnh dùng RRF, thử c = 60 và c = 0 riêng. Lưu điểm từng kênh. Kiểm điều kiện và gộp trùng trước K = 3 và K = 1. Tách bốn chiều ngôn ngữ.

<a id="cache"></a>

### 2. Cache C1 và C2 có phiên bản

| Bản lưu | Khóa và điều kiện dùng lại | Khi thay đổi |
|---|---|---|
| C1 gốc | Năm trường khóa D1, phiên bản chuẩn hóa, danh sách khung theo thứ tự cùng mốc và mã băm nội dung, nhà cung cấp, model/revision, cấu hình suy luận, prompt và ngôn ngữ đầu ra | Kiểm trước khi gọi. Đổi bất kỳ thành phần nào tạo khóa mới. Chỉ dùng lại bản đầy đủ cùng cấu hình. Giữ riêng kết quả rỗng hợp lệ và lỗi. |
| C2 đã lọc | Khóa và mã băm C1, phiên bản bộ lọc và mã băm bằng chứng độc lập kể cả tín hiệu Ego | Đổi quy tắc hoặc chứng cứ chỉ lọc lại từ C1. Ghi ý giữ, ý loại, lý do, trường chưa rõ và phiên bản. Lưu bản sửa tay riêng. |
| Chỉ mục | Bản kê tập, nhánh, ngôn ngữ, khóa đoạn, mã băm văn bản và cấu hình encoder. Vector ảnh gắn cả khung và mốc. | Đổi văn bản thì dựng lại IDF và hạng bị ảnh hưởng. Đổi encoder thì mã hóa lại kho và câu trong cùng không gian. Không cần gọi lại VLM. |

Mỗi lượt có bản kê bất biến. Tách kho C1 ngoại tuyến cho RQ2 E1/E2 và C2 cho E3/E4, RQ1 và tìm kiếm. Clip mù RQ3 không vào hai kho. Không lấy C1 làm bằng chứng cho chính nó. Phát lại chỉ đọc. Tái chạy BG79 dùng thư mục mới, bỏ qua cache đầu ra và so sai khác với bản khóa, không ghi đè.

<a id="review"></a>

### 3. Công cụ review

CVAT phục vụ rà hộp, ID và track. G053 R2 gợi ý người đi bộ, ô tô, xe tải, xe buýt và biển báo. Vạch qua đường và xe máy cần nguồn khác. Track chỉ gợi ý liên kết. Người rà đánh dấu đổi ID và khoảng mất dấu. Ghi rõ mức tự động, nhãn nguồn hoặc người hỗ trợ.

Streamlit hiển thị C2, khung, mốc, hạng và lý do cho hai PoC. Tách xác nhận, sửa, loại và lịch sử người sửa khỏi bản chấm. Chế độ quan sát chỉ hiện nguồn sạch. Chế độ mù RQ3 chỉ thêm hai bản ẩn mã. Không mở hộp dự đoán, nhãn, tên nhánh, điểm, hạng hay nhật ký cho người chấm. Foxglove Replay tùy chọn để đối chiếu ảnh, hộp và tín hiệu qua MCAP cục bộ sau mở khóa. Giữ phát lại CLI nếu công cụ chưa sẵn sàng.

### 4. Đánh giá D3

Đầu vào gồm hai đầu ra D2 đã khóa và phán xét độc lập. Báo theo nguồn, mức hỗ trợ và phiên bản. Đo tính đúng mệnh đề, ý thiếu căn cứ, độ đủ sự kiện và thứ tự theo DL20. Đo Precision@K, Recall@K, trả nhầm, từ chối nhầm và tIoU ≥ 0,5 với biên rõ. Ghi độ trễ, RAM, VRAM nếu có, token, chi phí và lượt dùng lại cache. Học phân xử, không gán nhãn. Giữ riêng số đo giả lập, dev, regression và eval.

**[Đối chứng RQ2](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#doi-chung-rq2).** Giữ Q1/Q4 cho kho chính, 4N lượt khi hai ngôn ngữ tương đương. Đo riêng D05/D06 cho thứ tự và D09/D10 cho bằng chứng Ego. Trong từng cặp, chỉ bật hoặc tắt một điều kiện trên cùng phạm vi, ứng viên, vai, điểm và hạng trước kiểm. D09 và D10 dùng cùng câu nhưng khác phạm vi. Ghi riêng đúng ca dương, trả nhầm và từ chối nhầm. Đối chứng giả lập chỉ kiểm quy tắc. Thiếu dữ liệu thật hoặc phiếu độc lập thì để mở kết luận thực tế. Không gộp các lượt thử phụ vào mẫu số chính.

## Căn cứ và điều kiện xem lại

Tham khảo [truy vấn tiếng Việt](https://github.com/hoalandodat-png/context-video-retrieval/blob/b25f42638a934714beb0676efdb2194823c12ba0/sir/vietnamese.py), [tiếng Anh](https://github.com/hoalandodat-png/context-video-retrieval/blob/b25f42638a934714beb0676efdb2194823c12ba0/sir/bilingual.py) và [cache SQLite](https://github.com/hoalandodat-png/context-video-retrieval/blob/b25f42638a934714beb0676efdb2194823c12ba0/sir/describe.py) của context-video-retrieval. Tham khảo [G053 ADAS DataEngine](https://github.com/hoc109/g053-adas-dataengine/tree/0b0c172141a0e06e7e38cc9f2364084cefcf984d) cho pre-label. Nhóm tự kiểm bằng D1 và ca giao thông của mình. Không chuyển điểm benchmark, ngưỡng, đơn vị thời gian hoặc đáp án từ dự án khác.

Xem lại khi thay đổi nguồn nhãn, quy trình rà, cách ly người chấm, nhà cung cấp, quota, phạm vi dữ liệu, parser, khóa cache, encoder hoặc điều kiện nghiệm thu. Nếu đổi kết quả, khóa bản mới và chạy lại các ca chịu ảnh hưởng. Chỉ đề xuất mở eval sau [nghiệm thu](../../Scene%20Intelligence%20%26%20Retrieval/Phase-2.md#chuyen-tuan-5) và bước khóa riêng.

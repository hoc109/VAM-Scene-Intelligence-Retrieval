# Nhóm 4 · Năm khái niệm để tìm đúng đoạn video

**Bài giảng ngày 1** · Dành cho T4-04 hướng dẫn nhóm trong 15 phút.

[Phiếu bài toán gốc](Phieu-bai-toan.md) · [Hướng dẫn công việc](Huong-dan.md) · [Bài tập nhóm và đáp án](#bai-tap)

## Bắt đầu bằng một câu hỏi

> “Một công cụ tìm được 100 video có người và vạch qua đường. Kỹ sư mở thử 10 video đầu, cả 10 chỉ có người đứng chờ. Mọi người nghĩ công cụ đã làm tốt phần nào và còn thiếu phần nào?”

Công cụ đã tìm thấy đúng loại đối tượng và bối cảnh. Kỹ sư còn cần đúng **hành động** và đúng **thời điểm**. Hãy dùng tình huống đó để đi qua năm câu hỏi.

| Câu hỏi của kỹ sư | Khái niệm |
| --- | --- |
| Trong kho video, nên xem những đoạn nào trước? | 1. Information Retrieval · Truy xuất thông tin |
| Nếu tôi đổi “qua đường” thành “băng qua đường” thì sao? | 2. Semantic Search · Tìm kiếm theo ngữ nghĩa |
| Trong video đó, người bắt đầu bước lên vạch lúc nào? | 3. Video Temporal Grounding · Xác định khoảng thời gian theo mô tả |
| Đoạn vừa tìm được có thực sự thỏa mãn câu hỏi của tôi? | 4. Relevance Judgment · Đánh giá mức độ phù hợp |
| Dựa vào đâu để chấm hai cách tìm một cách nhất quán? | 5. Ground Truth · Đáp án tham chiếu |

**Dữ liệu dùng suốt bài** · Ba đoạn A, B, D đều là ví dụ giả lập, mỗi đoạn dài 3 giây. Để luyện cách xác định thời gian, ta quy ước ở A người bắt đầu bước lên vạch đúng giây 1. Khi làm việc với video thật, nhóm phải xem lại chuyển động giữa các khung để kiểm tra mốc này.

| Đoạn | Từ đầu đến trước giây 1 | Từ giây 1 đến hết đoạn |
| --- | --- | --- |
| A | P01 đứng cạnh vạch. | P01 bước lên vạch và tiếp tục đi sang đường. |
| B | P02 đứng cạnh vạch. | P02 vẫn ở mép vỉa hè, quan sát được liên tục. |
| D | P03 đứng cạnh vạch. | Một xe che khuất P03, sau đó mất dấu. |

## 1. Information Retrieval · Truy xuất thông tin

### Hình dung hệ thống từ phía người dùng

Một kỹ sư muốn xem lại cảnh người đi bộ băng qua đường trên vạch để chọn đoạn kiểm thử. Kỹ sư chưa biết mã cảnh hoặc thời gian cụ thể. Họ gõ **Q1 “Tìm đoạn người đi bộ đang qua đường trên vạch”**. Công việc của hệ thống là tìm các đoạn có khả năng đáp ứng nhu cầu đó và sắp xếp để người dùng xem kết quả hữu ích trước.

| Thuật ngữ | Áp dụng vào bài toán của nhóm |
| --- | --- |
| Information need · Nhu cầu | Tìm ví dụ về hành động qua đường thực sự xảy ra. |
| Query · Câu truy vấn | Dòng chữ người dùng gõ. Nhiều câu khác nhau có thể thể hiện cùng nhu cầu. |
| Corpus · Kho dữ liệu | Toàn bộ các đoạn được phép tìm. Hôm nay dùng A, B, D. |
| Retrieval unit · Đơn vị kết quả | Một đoạn có thời gian và cảnh nguồn. Nhiều khung hình có thể thuộc cùng một kết quả. |
| Index · Chỉ mục | Cấu trúc giúp tra nhanh từ khóa hoặc các biểu diễn đã tính trước của đoạn. Có thể thử duyệt lần lượt với kho nhỏ. |
| Ranking · Xếp hạng | Thứ tự hệ thống đề nghị người dùng xem. Top 1 là kết quả đầu tiên, Top K là K kết quả đầu. |

**Thử bằng tay.** Giả sử có hai danh sách cho Q1. Danh sách thứ nhất đưa B rồi A. Danh sách thứ hai đưa A rồi B. Cả hai đều có A, nhưng nếu người dùng chỉ mở một kết quả thì danh sách thứ hai hữu ích hơn. Cứ để D ở trạng thái chờ bằng chứng khi so sánh này.

**Liên hệ thành viên.** T4-03 chuẩn bị kết quả có mã cảnh, khoảng thời gian, camera, khung đại diện và lý do chọn. T4-04 xác định người dùng cần kết quả nào và tiêu chí để xem kết quả đó có hữu ích.

Đọc thêm [Stanford CS124 về truy xuất có xếp hạng, trang 2–5](https://web.stanford.edu/class/cs124/lec/ir-2.pdf#page=2) và [nhu cầu tìm kiếm, trang 70](https://web.stanford.edu/class/cs124/lec/ir-2.pdf#page=70).

## 2. Semantic Search · Tìm kiếm theo ngữ nghĩa

Đây là một cách thực hiện truy xuất thông tin. Hãy thử làm một công cụ tìm kiếm rất đơn giản bằng tay trước khi nói về mô hình AI.

**Thí nghiệm 1 · Đếm cụm từ.** Trích ba cụm “người đi bộ”, “qua đường”, “vạch” từ Q1. Bỏ qua chữ hoa và cộng một điểm cho mỗi cụm xuất hiện nguyên văn trong mô tả.

| Đoạn | Mô tả dùng để tìm | Số cụm khớp |
| --- | --- | --- |
| A | P01 đang sang đường trên lối kẻ sọc dành cho người đi bộ. | 1/3 |
| B | Người đi bộ đứng cạnh vạch qua đường suốt đoạn. | 3/3 |

Nếu chỉ đếm như vậy, B đứng trước A. Ở B, cụm “qua đường” nằm trong tên của vạch. Động từ mô tả người lại là “đứng”. Ví dụ này chỉ ra giới hạn của phép đếm vừa đặt ra. Các hệ thống tìm từ khóa khác có thể dùng quy tắc tinh vi hơn.

**Thí nghiệm 2 · So sánh ý nghĩa.** Một phương án cho T4-02 là tìm trên mô tả văn bản.

1. T4-01 mô tả từng đoạn dựa trên dấu hiệu quan sát được, không chèn đáp án kiểu “đúng với Q1”.
2. Một mô hình mã hóa mỗi mô tả thành một dãy số gọi là *embedding*. Các dãy số cùng nằm trong một không gian để có thể so sánh.
3. Khi có Q1, mô hình mã hóa câu hỏi thành một dãy số tương thích.
4. T4-02 đo độ gần, chẳng hạn bằng *cosine similarity*. Có thể hình dung các dãy số như mũi tên. Hai mũi tên càng cùng hướng thì điểm cosine càng cao. T4-03 dùng điểm cùng các quy tắc lọc, gộp để sắp thứ tự.

**Giới hạn quan trọng.** Nếu mô tả A và B đều chỉ viết “có người gần vạch”, công cụ chỉ đọc hai mô tả đó rất khó biết người nào đi qua. Cần quay lại bằng chứng hình ảnh hoặc chuỗi khung. Điểm cosine 0,90 cũng không có nghĩa là xác suất đúng 90%.

**Hai cách thử cần nhớ.** Đổi Q1 thành Q2 “Ai đang băng qua đường theo vạch dành cho người đi bộ?” thì kỳ vọng A vẫn ở trên B. Đổi thành Q4 “Ai đứng cạnh vạch suốt đoạn và chưa bước xuống đường?” thì kỳ vọng B ở trên A. Đây là kỳ vọng để kiểm tra, chưa có mô hình nào được chạy trong bài này.

Đọc thêm [Sentence Transformers về cách mã hóa truy vấn và tìm theo ngữ nghĩa](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html).

## 3. Video Temporal Grounding · Xác định khoảng thời gian theo mô tả

Một cảnh dài có thể chứa nhiều sự kiện. Khi người dùng hỏi về một hành động, cần tìm cả vị trí của nó trên trục thời gian. Trong bài toán này, đầu vào là video và câu mô tả, đầu ra là khoảng thời gian có bằng chứng phù hợp với câu đó. [Bài báo TALL, phần tóm tắt](https://arxiv.org/abs/1705.02101).

### Ba mốc dễ nhầm khi mở lại kết quả

| Thông tin | Ví dụ A | Mục đích |
| --- | --- | --- |
| Khoảng hành động quan sát được | `[1, 3)` giây | Chỉ phần nhìn thấy P01 bước lên vạch và đi tiếp. |
| Khoảng phát lại | `[0, 3)` giây | Phát sớm một giây để người duyệt thấy P01 từ đâu bước xuống. |
| Khung đại diện | Giây 2 | Cho xem trước một ảnh rõ hành động trong danh sách kết quả. |

Ký hiệu `[1, 3)` tính từ giây 1 đến ngay trước giây 3. Giây 3 là biên cuối dữ liệu quan sát được. Ta chưa biết P01 đã sang đến lề bên kia chưa. Nếu câu hỏi đổi thành “đã sang hẳn bên kia đường”, A chưa cho đủ bằng chứng để trả lời có.

**Bài kiểm tra cho lead.** Hệ thống chọn đúng A nhưng chỉ ra khoảng `[0, 1)` cho hành động qua đường. Hỏi nhóm lỗi ở đâu. Nếu hệ thống dự đoán sai khoảng thì kiểm tra cách xác định thời gian. Nếu hệ thống trả đúng `[1, 3)` nhưng giao diện chỉ mở ảnh ở giây 0 và không cho xem tiếp thì T4-03 cần kiểm tra lại cách mở đoạn trong PoC. Nếu giao diện phát từ 0 đến 3 giây theo quy ước thì việc thấy người đứng ở giây đầu là bình thường.

**Phạm vi ngày 1.** Nhóm có thể vẽ mốc bằng tay. Việc tìm trong các đoạn đã cắt sẵn cũng chưa chứng minh mô hình có thể tự tìm chính xác điểm đầu và cuối trong video dài.

## 4. Relevance Judgment · Đánh giá mức độ phù hợp

Đây là thao tác người chấm dùng tiêu chí đã thống nhất để quyết định **một đoạn cụ thể đáp ứng một nhu cầu cụ thể đến đâu**. Đơn vị cần chấm là cặp câu hỏi và đoạn. Mức độ phù hợp được xét theo nhu cầu của người dùng. [Stanford CS124, đánh giá kết quả truy xuất](https://web.stanford.edu/class/cs124/lec/ir-2.pdf#page=70).

Trong bài tập này, Nhóm 4 dùng hai kết luận khi đủ bằng chứng, đồng thời tách riêng những cặp chưa rõ để xem lại. Nếu chưa ai xem một cặp, hãy để ở trạng thái *chưa chấm*.

### Cách chấm một cặp trong vai trò T4-04

1. Đọc câu hỏi, khoanh các điều kiện bắt buộc. Với Q1, tìm người đi bộ, hành động băng qua đường và vị trí trên vạch. Q4 thêm điều kiện “suốt đoạn”.
2. Xem chuỗi hình. Theo dõi cùng người so với mốc trên đường, nhất là khi camera trên xe cũng dịch chuyển. Ghi đoạn bị khuất nếu có.
3. Kiểm tra từng điều kiện. Chỉ kết luận *không phù hợp* khi có đủ căn cứ loại đoạn đó. Khi bằng chứng còn thiếu đến mức chưa quyết định được, ghi *chưa rõ*.
4. Lưu kết luận cùng khung hoặc khoảng bằng chứng, lý do, người chấm và phiên bản. Giữ kết quả xếp hạng ngoài phiếu khi chấm độc lập.

| Cặp | Kết luận minh họa | Căn cứ |
| --- | --- | --- |
| Q1 × A | Phù hợp | P01 đi từ mép vỉa hè lên vạch, tiếp tục di chuyển trong khoảng quan sát. |
| Q1 × B | Không phù hợp | Quan sát được toàn đoạn, P02 vẫn ở mép. |
| Q1 × D | Chưa rõ | Từ giây 1 xe che P03. Thiếu phần quyết định. |
| Q4 × A | Không phù hợp | P01 đã bước xuống giữa đoạn, vi phạm điều kiện “suốt đoạn”. |
| Q4 × B | Phù hợp | P02 vẫn đứng bên vạch trong cả đoạn. |
| Q4 × D | Chưa rõ | Không thấy đủ ba giây để xác nhận P03 đứng suốt đoạn. |

**Câu hỏi dễ gây tranh luận.** Q5 “Tìm cảnh có người ở chỗ vạch qua đường” không nói người ấy đang làm gì. Nếu chỉ cần thấy người gần vạch tại một thời điểm, cả ba đoạn đều có bằng chứng ở đầu đoạn. Nếu người dùng muốn tìm hành động, hãy hỏi rõ. Q5 thiếu điều kiện trong câu hỏi, còn Q1 × D thiếu bằng chứng trong video. Hai trường hợp cần xử lý khác nhau.

## 5. Ground Truth · Đáp án tham chiếu

Một quyết định chấm là một *relevance judgment*. Các quyết định được nhóm kiểm tra và chấp nhận để dùng làm chuẩn đối chiếu tạo nên bộ đáp án tham chiếu của bài tìm kiếm. Trong lĩnh vực truy xuất, bảng nối mã truy vấn với mã tài liệu và mức độ phù hợp thường được gọi là *qrels*. Nhóm có thể dùng mã đoạn thay cho mã tài liệu. [NIST TREC, cấu trúc bảng phán định](https://trec.nist.gov/data/qrels_eng/).

### Có ba loại thông tin cần lưu riêng

| Loại | Ví dụ | Ai chịu trách nhiệm |
| --- | --- | --- |
| Quan sát và nhãn sự kiện | P01 bắt đầu bước lên vạch tại giây 1 của A. | T4-01 soạn quy tắc, T4-04 kiểm tra bằng chứng. |
| Đáp án cho nhu cầu tìm kiếm | A phù hợp Q1, không phù hợp Q4. | T4-04 tổng hợp sau khi chấm độc lập. |
| Dự đoán của hệ thống | Một lần chạy đưa B lên trước A cho Q1. | T4-02 tính điểm, T4-03 trả danh sách. |

### Từ hai phiếu chấm đến một đáp án có thể kiểm tra lại

- **Ngày 1–2** · Viết quy tắc và phản ví dụ. Giữ A/B ở mức giả thuyết cho tới khi có bằng chứng thực tế.
- **Ngày 3** · Chọn hai câu thử và hai đoạn, tạo bốn cặp. Chuẩn bị hai bản phiếu trống. Q1 và Q4 là hai ứng viên minh họa.
- **Ngày 4** · Bạn và T4-01 chấm riêng. Giữ bản gốc, đối chiếu từng bất đồng, ghi lý do xử lý. Nếu dữ liệu không đủ, giữ lại để xem xét tiếp. Hai người có thể cùng mắc một lỗi. [Google, phần Human raters](https://developers.google.com/machine-learning/crash-course/categorical-data/issues).
- **Ngày 6 và 8** · Chốt phiên bản bộ thử trước khi kiểm tra thứ hạng. Tách đáp án khỏi dữ liệu dùng tạo mô tả và chỉ mục. Nếu có dữ liệu, dành riêng các cảnh gốc và câu hỏi chưa dùng để chỉnh hệ thống cho đánh giá độc lập.

**Ví dụ một dòng tham chiếu giả lập sau đối chiếu**

| Trường | Giá trị minh họa |
| --- | --- |
| Câu hỏi, cảnh và phiên bản | Q1 · SIM-A · demo-day1 |
| Người và mốc bằng chứng | P01 · từ 1 000 000 đến trước 3 000 000 microgiây, tương đối đầu cảnh |
| Kết luận | Phù hợp |
| Lý do | P01 từ mép vỉa hè bước vào vạch và tiếp tục đi. |
| Giới hạn | Chỉ thấy tới cuối đoạn. Chưa xác nhận đã tới lề bên kia. |
| Nguồn | Giả lập để học cách chấm. Khi làm thật cần thêm người chấm, phiên bản quy tắc và liên kết khung gốc. |

**Tại sao phải giữ đáp án riêng?** Nếu mô tả cho chỉ mục chứa “A là đáp án đúng của Q1”, hệ thống có thể tìm thấy đáp án ghi sẵn. Khi đó điểm cao không cho biết nó có nhận ra hành động hay không. Hãy cung cấp mô tả quan sát được cho bên tìm kiếm và giữ phần kết luận theo truy vấn ở bên đánh giá.

**Một lưu ý về chấm điểm.** Nếu hệ thống đặt D ở vị trí đầu của Q1, đừng tự coi D là sai hoặc âm thầm bỏ D để đưa A lên hạng nhất. Giữ nguyên thứ hạng, báo thiếu bằng chứng và hoãn chỉ số bị ảnh hưởng theo quy ước của Nhóm 4. Nếu có đủ bằng chứng cho A/B, thử quy trình chấm trên hai đoạn này. Số liệu từ vài ví dụ dựng tay không đại diện cho chất lượng tìm kiếm trên toàn kho.

<a id="bai-tap" name="bai-tap"></a>

## Kịch bản họp 15 phút

| Phút | Người dẫn | Cách triển khai |
| --- | --- | --- |
| 0–2 | Bạn | Đọc Q1. Chỉ cho thấy một ảnh đầu. Mỗi người nêu điều biết chắc và điều chưa biết. |
| 2–5 | T4-01 | Kể diễn biến A/B/D. Yêu cầu tìm mốc khiến kết luận thay đổi. |
| 5–8 | T4-02 | Dùng hai câu mô tả ở phần 2 để mọi người tự đếm cụm từ. Đổi Q1 thành Q2 rồi Q4. |
| 8–11 | T4-03 | Vẽ khoảng hành động, khoảng phát lại và vị trí ảnh đại diện. Cho một người chỉ ra điểm cần mở. |
| 11–15 | Bạn | Mời mọi người chấm Q1 × B và Q1 × D, rồi giải thích khi nào một kết luận đủ điều kiện dùng làm đáp án. |

### Năm câu hỏi tự kiểm tra

1. A đứng hạng 20 và người dùng chỉ xem ba kết quả đầu. Khâu nào cần xem lại?
2. Q1 trả A nhưng Q2 bỏ sót A. Bạn sẽ kiểm tra gì trước khi đổi mô hình?
3. A bắt đầu đi ở giây 1. Giao diện phát từ giây 0. Điều này có chắc là lỗi?
4. B không phù hợp Q1. Có nên loại B khỏi kho tìm kiếm?
5. Hai người đều chấm D là không phù hợp vì sau giây 1 không nhìn thấy ai qua đường. Có nên dùng làm đáp án?

### Đáp án gợi ý

1. Kiểm tra xếp hạng và các kết quả trùng phía trước A. Hệ thống đã tìm thấy A nhưng chưa ưu tiên tốt theo nhu cầu.
2. Kiểm tra hai câu có cùng ý và cùng tập ứng viên, mô tả còn giữ hành động hay không, cách xử lý ngôn ngữ (`vi` / `en` hoặc đối sánh xuyên ngữ), điểm tương đồng và bộ lọc sau khi tính điểm.
3. Có thể đúng nếu đó là khoảng xem lại có thêm ngữ cảnh. Kiểm tra riêng khoảng hệ thống gán cho hành động.
4. Giữ B. Đây là kết quả phù hợp cho Q4 và một ví dụ dễ gây nhầm cho Q1.
5. Chưa. P03 bị che. Sự đồng thuận của người chấm không thay thế phần bằng chứng còn thiếu.

### Câu kết bạn có thể dùng

> Nhóm mình cần mô tả đúng diễn biến, tìm đúng đoạn, mở đúng lúc và giải thích được vì sao chọn. T4-01 giúp giữ đúng diễn biến, T4-02 so ý nghĩa, T4-03 xếp hạng và mở lại kết quả. Mình phụ trách cùng mọi người thống nhất cách chấm, giữ bằng chứng và chuẩn bị đáp án để so sánh các phương pháp.

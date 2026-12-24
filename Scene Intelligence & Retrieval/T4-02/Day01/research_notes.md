# Vì sao tìm “đang qua đường” lại gặp người đứng chờ?

**Câu hỏi nghiên cứu của T4-02** · Khi câu hỏi và mô tả có nhiều từ giống nhau, làm thế nào để biết chúng có nói về cùng một hành động?

## 1. Từ câu hỏi đến đoạn video

**Truy xuất thông tin (Information Retrieval).** Người dùng muốn xem một sự kiện. Nhóm chọn đoạn có khoảng thời gian làm đơn vị tìm kiếm. T4-02 tính điểm giữa câu hỏi và từng đoạn. T4-03 dùng các điểm này để xếp hạng, gộp trùng và chọn khung mở. T4-04 kiểm tra kết quả bằng đáp án độc lập.

**Hiểu truy vấn (Query Understanding).** Xác định điều kiện mà người dùng thực sự yêu cầu. Trong “người đang qua đường”, người thực hiện hành động “qua”. Trong “người đứng chờ bên vạch qua đường”, chính cụm “đứng chờ” mới mô tả hành động. [Bộ năm câu](query_analysis.md) kiểm tra hai cách dùng này.

| Cách tìm | So sánh những gì? | Điểm cần kiểm tra ở A/B |
| --- | --- | --- |
| [Từ khóa với TF-IDF](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) | Biểu diễn câu hỏi và mô tả bằng trọng số của các từ. Từ xuất hiện trong nhiều mô tả thường có trọng số IDF thấp hơn. | Khi tách từng tiếng, “qua” trong “qua đường” và “qua các khung” được tính chung. |
| [Tìm theo nghĩa của văn bản](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) | Bộ mã hóa biến câu hỏi và mô tả nhiều khung thành các vector trong cùng một không gian. Các vector này gọi là embedding. | Kiểm tra xem “băng qua đường” và “đi sang phía bên kia” có tìm được cùng đoạn. Nếu mô tả chỉ ghi “người cạnh vạch”, dữ liệu đầu vào đã bỏ mất diễn biến. |
| [Đối chiếu văn bản và ảnh bằng CLIP](https://openai.com/index/clip/) | Hai bộ mã hóa tương thích đưa câu hỏi và ảnh về một không gian chung để tính độ tương đồng. | Xem điểm từng khung. Ảnh sát thời điểm người vừa bước xuống có thể rất giống ảnh người còn đứng bên vạch. |

**Độ tương đồng cosine.** Với hai vector khác 0, chia tích vô hướng cho tích độ dài của chúng. Khi cả hai đã có độ dài bằng 1, chỉ cần lấy tích vô hướng. Ví dụ, với `q = (1, 0)` và `d = (0.8, 0.6)`, điểm là `1 × 0.8 + 0 × 0.6 = 0.8`. Điểm này dùng để so thứ hạng trong cùng phép thử. Không thể suy ra xác suất đúng 80% từ con số đó. [Công thức cosine của scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html).

## 2. Thử đổi một từ mà giữ nguyên hành động

Đầu vào là trường `caption` của A và B trong [segments.json](../../samples/day01/segments.json) và trường `query` trong [queries.json](queries.json). Nhóm 4 tự soạn hai mô tả và dựng [hai chuỗi ảnh minh họa](../../samples/day01/README.md) với `is_synthetic = true`. Các ảnh dùng cho bài quan sát của CV01. TF-IDF chỉ xử lý văn bản.

Lượt 1 dùng nguyên văn A và B. Lượt 2 thay “Qua các khung” bằng “Trong các khung” ở B. Mỗi lượt dựng lại từ điển TF-IDF từ đúng hai mô tả, sau đó chấm cùng năm câu. Điểm làm tròn đến bốn chữ số thập phân.

| Câu hỏi | A lượt 1 | B lượt 1 | A lượt 2 | B lượt 2 | Đoạn đứng đầu |
| --- | ---: | ---: | ---: | ---: | --- |
| Q01 · Đang qua đường | 0.5199 | 0.5446 | 0.5387 | 0.4395 | B → A |
| Q02 · Băng qua đường | 0.4585 | 0.5403 | 0.4817 | 0.4492 | B → A |
| Q03 · Đi sang phía bên kia | 0.5903 | 0.4547 | 0.5820 | 0.4477 | A → A |
| Q04 · Đứng chờ | 0.4157 | 0.6504 | 0.4406 | 0.5623 | B → B |
| Q05 · Ở gần vạch | 0.5199 | 0.5446 | 0.5387 | 0.4395 | B → A |

**Vì sao điểm A cũng đổi?** Trong lượt 1, cả hai mô tả đều chứa “qua”. Sang lượt 2, chỉ A còn từ này nên trọng số IDF của “qua” tăng. Việc dựng lại từ điển ảnh hưởng cả vector A lẫn vector câu hỏi. Hành động của người trong hai mô tả vẫn giữ nguyên.

Đây là ví dụ về độ nhạy với cách viết trên một tập rất nhỏ. Q05 không chỉ định hành động nên việc đổi thứ hạng của câu này chưa cho thấy lỗi. Chưa có kết quả của mô hình ngữ nghĩa để so sánh.

Để chạy lại, dùng `python run_demo.py` trong thư mục chứa [run_demo.py](run_demo.py) với scikit-learn. Mỗi hàng là một câu, bốn cột lần lượt là điểm A và B của hai lượt. Biểu thức tách từ giữ cả tiếng chỉ có một ký tự như “ở”. Lượt 2 chỉ thay mô tả trong bộ nhớ, giữ nguyên tệp mẫu.

## 3. Vì sao phải giữ thứ tự khung hình?

Giả sử ba khung liên tiếp có điểm tương đồng với câu “đang qua đường” lần lượt là `0.2, 0.5, 0.8`. Nếu đảo thứ tự thành `0.8, 0.5, 0.2`, điểm trung bình vẫn là `0.5` và điểm cao nhất vẫn là `0.8`. Hai phép gộp này làm mất thông tin về thứ tự. Ngay cả khi điểm tăng, chỉ dựa vào điểm cũng chưa xác nhận được người bắt đầu bước lúc nào.

Vì vậy, khi thử trên ảnh thật, cần giữ mốc thời gian và đối chiếu cùng một người với mép đường, vạch và hướng di chuyển. Nếu bị che đúng lúc chuyển trạng thái, giữ kết luận “chưa đủ bằng chứng”. Cách chọn hai đoạn có nội dung tĩnh tương tự nhưng khác diễn biến cũng được dùng trong nghiên cứu [TempCompass, ACL 2024](https://aclanthology.org/2024.findings-acl.517/).

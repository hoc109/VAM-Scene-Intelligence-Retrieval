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

Hai mô tả dưới đây do nhóm dùng để minh họa cách tính, với `is_synthetic = true`. Chưa có video hay nhãn xác nhận. Các mô tả chỉ phục vụ bài tập này.

- **A** · Ở các khung liên tiếp, một người đi bộ bước xuống đường rồi đi qua các sọc trắng trên vạch sang bên kia.
- **B** · Một người đi bộ đứng chờ bên vạch kẻ đường. Qua các khung liên tiếp, người đó vẫn ở trên vỉa hè.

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

<details>
<summary>Chạy lại hai lượt bằng Python và scikit-learn</summary>

Chạy đoạn sau trong thư mục có [queries.json](queries.json). Mỗi hàng tương ứng một câu từ Q01 đến Q05. Hai cột lần lượt là A và B. Biểu thức tách từ giữ cả tiếng chỉ có một ký tự như “ở”.

```python
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

rows = json.loads(Path("queries.json").read_text(encoding="utf-8"))
queries = [row["query"] for row in rows]
a = "Ở các khung liên tiếp, một người đi bộ bước xuống đường rồi đi qua các sọc trắng trên vạch sang bên kia."
b = "Một người đi bộ đứng chờ bên vạch kẻ đường. Qua các khung liên tiếp, người đó vẫn ở trên vỉa hè."

for desc in (b, b.replace("Qua các khung", "Trong các khung")):
    model = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
    docs = model.fit_transform([a, desc])
    scores = model.transform(queries) @ docs.T
    print(scores.toarray().round(4))
```

</details>

## 3. Vì sao phải giữ thứ tự khung hình?

Giả sử ba khung liên tiếp có điểm tương đồng với câu “đang qua đường” lần lượt là `0.2, 0.5, 0.8`. Nếu đảo thứ tự thành `0.8, 0.5, 0.2`, điểm trung bình vẫn là `0.5` và điểm cao nhất vẫn là `0.8`. Hai phép gộp này làm mất thông tin về thứ tự. Ngay cả khi điểm tăng, chỉ dựa vào điểm cũng chưa xác nhận được người bắt đầu bước lúc nào.

Vì vậy, khi thử trên ảnh thật, cần giữ mốc thời gian và đối chiếu cùng một người với mép đường, vạch và hướng di chuyển. Nếu bị che đúng lúc chuyển trạng thái, giữ kết luận “chưa đủ bằng chứng”. Cách chọn hai đoạn có nội dung tĩnh tương tự nhưng khác diễn biến cũng được dùng trong nghiên cứu [TempCompass, ACL 2024](https://aclanthology.org/2024.findings-acl.517/).

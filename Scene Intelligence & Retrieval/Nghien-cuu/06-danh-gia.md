# 06 · Tiêu chí đánh giá và cách thử chấm

[Điều phối](README.md) · [Phiếu chấm trống](../T4-04.md#phieu) · [Tình huống kiểm tra](04-truy-van.md) · [Biên bản nghiên cứu](05-bao-cao.md#tong-hop)

**T4-04** chủ trì. T4-01 kiểm tra mô tả, T4-02 tính lại chỉ số xếp hạng, T4-03 xác nhận mốc và cách mở đoạn. Đây là đề xuất cần thử chấm trước khi chốt.

**Đích ngày 10** là người khác áp dụng được cùng quy tắc, tính lại được ví dụ và chỉ ra lúc nào chưa thể báo điểm. Ngưỡng chất lượng PoC cần có dữ liệu phát triển và quyết định của nhóm cùng mentor. Không dùng kết quả trên hai mô tả tay làm mục tiêu chất lượng cho tuần 5–6.

## 1. Chuẩn bị đáp án và kiểm tra độ nhất quán

1. **Ngày 3, BG12.** Khóa phiên bản nguồn, truy vấn và mô tả bằng tiếng Việt. Khi đọc mô tả, kiểm kỹ chủ thể, từ phủ định và thứ tự hành động. Tạo hai [phiếu](../T4-04.md#phieu) cho T4-01 và T4-04. Mỗi người xem nguồn trước để ghi người, hành động, khoảng và mức chắc chắn. Sau đó mới đọc mô tả cần xét. Giữ riêng đáp án, cấu hình mô hình và bảng thứ hạng.
2. **Ngày 4, BG13.** Từng người chấm hai mô tả và bốn cặp Q1/Q4 × A/B. Ghi một bằng chứng cho mỗi kết luận. Ghi *phù hợp* nếu đủ mọi điều kiện, *không phù hợp* nếu bằng chứng bác bỏ điều kiện bắt buộc trên phạm vi cần xét, *chưa rõ* nếu còn khả năng nhưng thiếu chứng cứ.
3. **Ngày 4, BG14.** Lưu hai phiếu gốc rồi đối chiếu. Ghi số cặp trùng kết luận trên tổng cặp, số cùng chưa rõ và bảng các cặp bất đồng. Ví dụ 3/4 trùng, trong đó 1 cặp cùng chưa rõ. Tỷ lệ này chỉ mô tả sự thống nhất của người chấm trên ví dụ đã biết. Nếu còn tranh cãi, nhờ T4-03 kiểm nguồn và giữ chưa rõ cho tới khi đủ căn cứ.
4. **Ngày 6–7, BG20–BG23.** Ấn định câu, ứng viên, phiên bản nhãn, cách ghép, K, cách xử lý hòa điểm, thời gian và các trường hợp loại trước khi mở kết quả. Cảnh cùng nguồn gốc và câu cùng họ phải ở cùng phần dữ liệu. Khi chưa có phần độc lập, ghi rõ chỉ đang thử phát triển.
5. **Ngày 8–9, BG24–BG31.** T4-02 lưu đầu ra trước khi nhận đáp án. T4-04 chấm, T4-01 tính lại một ví dụ. Phân loại lỗi theo nguồn, mô tả, truy vấn, xếp hạng, mở đoạn hoặc quy tắc chấm. Khi sửa quy tắc, ghi phiên bản và chấm lại các mẫu bị ảnh hưởng.

## 2. Scene-to-Text

Phân rã câu thành các nhận xét có thể bác bỏ, đối chiếu từng nhận xét với nguồn. Cách làm lấy gợi ý từ [FActScore](https://aclanthology.org/2023.emnlp-main.741/) về việc tách nhận xét và [nghiên cứu kiểm chứng mô tả video](https://aclanthology.org/2023.emnlp-main.723/). Các công thức dưới đây là quy ước thủ công của nhóm.

| Tiêu chí | Cách tính trên cùng phiên bản | Bắt buộc báo kèm |
| --- | --- | --- |
| Độ đúng của nhận xét | Số nhận xét đúng / (đúng + sai) trong phần có thể kiểm chứng. Tách một câu ghép thành nhiều nhận xét. | Số đúng, sai, chưa rõ, tổng và tỷ lệ chưa rõ. Ghi thêm đúng / tổng để thấy ảnh hưởng của các câu chưa kiểm chứng. |
| Độ đầy đủ sự kiện | Số sự kiện tham chiếu được nhắc đúng chủ thể và hành động / tổng sự kiện tham chiếu cần mô tả. Ghép mỗi sự kiện tối đa một lần. | Danh sách bị bỏ sót, nhắc thừa, nhầm người. Lập danh sách chuẩn trước khi xem mô tả. |
| Nhất quán thời gian | Theo [DL20](../Team4_Research_and_Technical_Design.md#metrics), số quan hệ bắt buộc đúng thứ tự / tổng quan hệ bắt buộc xác định được trong tham chiếu, kể cả quan hệ bị bỏ sót. | Báo số cặp bị đảo, không nói rõ thứ tự, thiếu ít nhất một sự kiện và tổng cặp cần xét. Tách diễn biến đồng thời khỏi trước–sau. |
| Hành vi và khuyến nghị Ego | Chấm sự kiện Ego đã quan sát như các sự kiện khác. Xem riêng khuyến nghị theo các mục có căn cứ, tách khỏi quan sát, chờ người có trách nhiệm duyệt. | Thiếu chuẩn duyệt thì chỉ báo tình trạng và lỗi trộn hai loại thông tin. Không coi câu khuyên là bằng chứng xe đã hành động. |

**Bài tính cho người duyệt.** Cảnh A có E01 rồi E02. Mô tả thử “P01 đang qua vạch, sau đó mới đứng ở mép xuất phát. Ego đã phanh.” Hai hành động đều có trong nguồn, quan hệ thứ tự sai và việc phanh chưa rõ. Nếu tách thành bốn nhận xét gồm hai hành động, một quan hệ thứ tự và một nhận xét Ego thì độ đúng trên phần kiểm chứng là 2/3, chưa rõ 1/4, đúng trên tổng là 2/4. Độ đầy đủ là 2/2, thứ tự đúng 0/1. Nếu chỉ mô tả E02 thì độ đầy đủ là 1/2, nhất quán thời gian 0/1 vì thiếu quan hệ bắt buộc. Nếu chỉ xét cặp đã nhắc đủ, chỉ số phụ `temporal_order_accuracy_mentioned_only` là N/A. [Bảng tính lại của T4-01](../T4-01.md#cv33).

## 3. Text-to-Scene và hiểu thời gian

Tham khảo [quy ước Precision, Recall, Success của ir-measures](https://ir-measur.es/en/latest/measures.html), [QVHighlights](https://arxiv.org/abs/2107.09609) và [hàm segment_iou của ActivityNet](https://github.com/activitynet/ActivityNet/blob/master/Evaluation/utils.py).

**Chọn đơn vị trước khi đếm.** Với truy vấn hành động, một đáp án là một lần sự kiện hoặc một chuỗi thỏa yêu cầu. Với truy vấn bối cảnh như Q7, dùng một đoạn đã quy định hoặc một khoảng liên tục cùng điều kiện. Chốt cách gộp cửa sổ chồng lắp trước khi tính. Trên A/B, mỗi đoạn có tối đa một đáp án cho từng câu đang chấm. Không cộng số khung thay số sự kiện.

1. Duyệt từ hạng cao xuống. Kiểm tra cảnh, đúng chủ thể, đối tượng liên quan, hành động, bối cảnh bắt buộc và quan hệ thời gian. Với câu phủ định “suốt đoạn”, cần quan sát đủ toàn bộ khoảng.
2. Nếu có cả khoảng dự đoán và khoảng chuẩn đáng tin cậy, tính `tIoU = thời lượng giao / thời lượng hợp` trên **khoảng hành động**. Ví dụ [2,6) và [3,7) giây cho 3/5. Chọn ngưỡng trên tập phát triển trước khi chấm độc lập. Nếu chỉ có mã đoạn, chỉ báo truy xuất đoạn. Không lấy cửa sổ phát lại thay biên dự đoán.
3. Ghép với tối đa một đáp án chưa ghép. Khi có nhiều lựa chọn hợp lệ, ưu tiên giao thời gian lớn nhất rồi theo mã đã định trước. Kết quả trùng chiếm vị trí nhưng không tăng số đúng. Với điểm bằng nhau, quy định thứ tự ổn định trước khi chạy. Demo chữ hiện giữ thứ tự đầu vào.
4. Gọi H là số đáp án khác nhau ghép đúng trong K vị trí đầu, R là tổng đáp án phù hợp trong tập ứng viên đã chấm đầy đủ cho câu đó.

| Chỉ số | Công thức và điều kiện | Câu hỏi được trả lời |
| --- | --- | --- |
| Precision@K | H/K. Giữ mẫu số K nếu hệ thống trả thiếu, báo số vị trí trống. Chọn K không vượt quy mô tập. | Trong số vị trí người dùng xem, bao nhiêu vị trí giúp họ tìm một ca đúng mới? |
| Recall@K | H/R khi R > 0 và đủ căn cứ xác định hết đáp án. | Trong các ca cần tìm, hệ thống lấy được bao nhiêu? |
| Tìm thấy ít nhất một ca | Ghi 1 nếu H > 0, ngược lại 0, với câu có đáp án. Báo riêng khi cần. | Người dùng có tìm thấy ít nhất một kết quả phù hợp không? |
| Trả rỗng đúng | Số câu có R = 0 được trả rỗng / tổng câu đã xác minh R = 0. | Khi tập không chứa đáp án, hệ thống có trả nhầm không? |

**Ví dụ tách biệt với A/B.** Một tập đã chấm có bốn sự kiện đúng. Ba vị trí đầu lần lượt trỏ tới X, lặp lại X và Y. H = 2, Precision@3 = 2/3, Recall@3 = 2/4. Dù có ít nhất một kết quả đúng, vẫn bỏ sót một nửa. Với A/B chỉ thử K = 1 và 2.

**Trường hợp ngoại lệ.** Câu mơ hồ như Q5 chuyển sang làm rõ. Với R = 0, báo riêng bài thử trả rỗng. Nếu có vị trí chưa chấm được trong top K, hoãn số đo bị ảnh hưởng. Nếu chưa rõ tổng đáp án, chỉ dùng số đúng trong top K để chẩn đoán và hoãn công bố điểm câu đó theo [quy ước nhóm](../Team4_Research_and_Technical_Design.md#metrics). Mọi mẫu số bằng 0 ghi *không áp dụng*. Khi tổng hợp, báo trung bình theo câu hợp lệ, số câu loại và lý do. Để Q1–Q3 không lấn át các ý khác, báo thêm trung bình theo họ, tính trung bình từng họ trước. Báo riêng theo BDD100K, CoVLA và Waymo E2E, sau đó theo nhóm tình huống khi đủ mẫu. Ghi số cảnh thực tế đã chấm trên từng bộ. Nếu chưa có mẫu của bộ nào thì ghi “chưa đánh giá” cho bộ đó.

## 4. Kiểm tra đã chạy trên mô tả giả lập

**Bản 0.2 · CV26 và CV30.** [Cấu hình](../T4-02/protocol.json) · [Điểm TF-IDF và MiniLM](../T4-02.md#cv30) · [Lệnh chạy lại](../T4-02.md#chay). Giữ riêng [phiếu thử](../T4-01/phieu-CV13.md) và [lần rà bản giao](../T4-01.md#cv29). Chưa có hai phiếu con người độc lập.

### Đối chứng lịch sử 0.1

**Dữ liệu phát triển, không có phép đo trên video thật.** Dùng [hai mô tả viết tay](mau/canh.json) theo kịch bản ba giây, lấy Q1 và Q4 tiếng Việt từ [bộ câu](mau/truy-van.json). Đây là ví dụ kiểm tra dữ liệu cho ngày 8. Hai câu gần với cách viết mô tả nên có lợi cho tìm từ khóa.

| Câu | Hạng đầu · TF-IDF | Hạng tiếp theo | Điều kiểm tra được |
| --- | --- | --- | --- |
| Q1 | A · 0,6339 | B · 0,3479 | Đổi hành động yêu cầu làm đổi thứ hạng trong cặp này. |
| Q4 | B · 0,8645 | A · 0,3323 | Thay nội dung khuyến nghị cho Ego và giữ nguyên mô tả không làm thay đổi điểm. |

Các điểm trên là độ tương đồng văn bản. Chưa có phiếu chấm độc lập hay bằng chứng mô hình tự nhận biết hành động. Không so trực tiếp với điểm Q01/Q04 của [demo bốn giây](../T4-02/Day01/research_notes.md). Hai bộ khác câu chữ và mô tả.

**Tái hiện tùy chọn từ thư mục gốc** với PowerShell và `uv`. Lệnh tạo tệp câu hỏi tạm, xóa đúng tệp đó sau khi chạy. Chương trình dùng văn bản, không mở video.

```powershell
$team = 'Scene Intelligence & Retrieval'
$sample = "$team/Nghien-cuu/mau"
$questions = Get-Content -LiteralPath "$sample/truy-van.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$selected = @($questions | Where-Object { $_.query_id -in 'Q1', 'Q4' })
$tempFile = New-TemporaryFile
try {
    ConvertTo-Json -InputObject $selected | Set-Content -LiteralPath $tempFile.FullName -Encoding UTF8
    uv run --isolated --python 3.12 --with scikit-learn==1.7.2 python "$team/T4-02/Day01/run_demo.py" --captions "$sample/canh.json" --queries $tempFile.FullName
} finally {
    Remove-Item -LiteralPath $tempFile.FullName
}
```

## 5. Phiếu chốt phép đo · BG31 và BG40

| Phép đo và phiên bản | Người đo, người kiểm | Tập, K hoặc đơn vị, số mẫu | Tử số, mẫu số, ca loại và lý do | Ngưỡng hoặc ngày đề xuất | Minh chứng |
| --- | --- | --- | --- | --- | --- |
| Đúng, đủ, thời gian | T4-01, chờ T4-04 | A/B 0.2, kịch bản | 9/9 nhận xét, 3/3 sự kiện, 1/1 quan hệ. B không có cặp. | Chưa đặt ngưỡng, rà sau lượt tuần 3 | [Ca đảo và thiếu](../T4-01.md#cv33) |
| Precision@K, Recall@K, trả rỗng | T4-02, chờ T4-04 | Hai đoạn, hai câu, K = 1 và 2 | Đầu bảng đúng 2/2 và 1/2 câu theo phiếu thử. Chưa đo trả rỗng. | Chưa đặt ngưỡng, rà sau lượt tuần 3 | [CV30](../T4-02.md#cv30) · [CV34](../T4-02.md#cv34) |
| Mở đúng mã, đúng khoảng và gộp trùng | T4-03, T4-04 | | | | |

**Báo cáo theo nguồn.** Khi bắt đầu đánh giá trên dữ liệu thật, dùng cùng bộ quy tắc tiếng Việt cho từng nguồn và ghi rõ câu nào đủ điều kiện chấm. Tách các ca giả lập khỏi số đo trên ba bộ.

| Bộ dữ liệu | Mã câu đã thử | Số cảnh gốc, số cặp chấm được | Kết quả mô tả và tìm kiếm | Giới hạn và bằng chứng |
| --- | --- | --- | --- | --- |
| BDD100K | | | Chưa đánh giá | |
| CoVLA | | | Chưa đánh giá | |
| Waymo E2E | | | Chưa đánh giá | |

**Điều kiện duyệt quy trình.** Người thứ hai tính lại được ví dụ, chỉ ra vì sao D chưa rõ, xử lý kết quả trùng và phân biệt đúng đoạn với đúng mốc. Nếu chưa thể đặt ngưỡng, T4-04 ghi hẹn sau lượt đối chứng đầu tuần 3, thống nhất trước khi mở tập đánh giá độc lập. Ghi rõ các tiêu chí chưa có khả năng kiểm tra.

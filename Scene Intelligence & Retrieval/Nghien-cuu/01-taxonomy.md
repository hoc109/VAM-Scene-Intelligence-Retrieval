# 01 · Taxonomy · Phân loại cảnh theo nhiều thuộc tính

[Điều phối](README.md) · [Quy tắc sự kiện](03-nhan-su-kien.md) · [Cách lưu](02-schema.md) · [Bộ câu hỏi](04-truy-van.md)

**T4-04 phụ trách.** T4-01 kiểm tra dấu hiệu, T4-03 đối chiếu trường dữ liệu, T4-02 dùng câu hỏi để tìm chỗ thiếu. Bản đề xuất 0.1 cho CV08, chỉnh sau CV16 và CV20, rà cuối ở BG40.

## 1. Bắt đầu bằng ba câu hỏi

- “Có gì trong cảnh?” cho biết thực thể và bối cảnh, chẳng hạn người đi bộ, xe, vạch kẻ đường.
- “Điều gì xảy ra với ai, ở đâu và khi nào?” cho biết sự kiện. Cùng người có thể đứng cạnh vạch rồi đi qua.
- “Tại sao chọn cảnh này để đánh giá?” cho biết độ phủ, tần suất, độ khó và mức tương tác. Một cảnh có thể vừa thường gặp vừa khó vì bị che.

Học cách tách nhãn dữ liệu và thẻ kịch bản từ [ASAM OpenLABEL](https://www.asam.net/standards/detail/openlabel/), đối chiếu [thuộc tính BDD100K](https://github.com/bdd100k/bdd100k/blob/master/doc/source/format.rst) và [nhóm tình huống Waymo E2E](https://waymo.com/intl/en-ca/open/data/e2e/). Các mã dưới đây là đề xuất của nhóm, chưa tuyên bố tuân thủ một chuẩn bên ngoài.

## 2. Từ điển ban đầu

Một cảnh chứa nhiều đoạn. Mỗi đoạn có thể có nhiều thực thể và sự kiện. Chọn giá trị theo đúng đơn vị ở cột đầu. Nếu thay đổi theo thời gian, ghi mốc thay đổi thay vì gắn một giá trị cho toàn video.

| Trục và đơn vị | Giá trị gợi ý và vị trí trong schema | Bằng chứng tối thiểu | Phản ví dụ hoặc lúc phải để chưa rõ |
| --- | --- | --- | --- |
| Bối cảnh · đoạn | `context` với đường đô thị, cao tốc, giao lộ, ngày, đêm, mưa | Thuộc tính đã kiểm hoặc dấu hiệu quan sát được ở thời gian đang xét. | Mặt đường ướt chưa đủ xác nhận đang mưa. |
| Điều kiện giao thông · khoảng | `context` với thưa, đông, dừng–đi, tầm nhìn hạn chế | Định nghĩa vùng quan sát, chiều đường, khoảng đếm và mật độ trước khi gán. | Nhiều xe đỗ sát lề có thể làm ảnh trông đông. Thiếu vùng đo thì chưa phân mức. |
| Điều khiển giao thông · thực thể và trạng thái | `entities` cho vạch, đèn, biển. `controls` cho màu, hướng và khoảng áp dụng. | Tách việc thấy tín hiệu, đọc trạng thái và xác định hướng áp dụng. | Đèn đỏ của hướng cắt ngang không đủ để kết luận xe phía trước đang dừng theo đèn đó. |
| Chủ thể · thực thể | `entities` với `pedestrian`, `car`, `motorcycle`, `truck`, `ego`, `object` | Mã duy nhất trong cảnh, loại, các mốc quan sát. Tách xe Ego mang cảm biến khỏi xe khác. | Hai xe cùng màu hoặc hai mã giống nhau ở hai video khác nhau chưa chắc là một xe. |
| Hành động và tương tác · sự kiện | `events` với chủ thể, đối tượng liên quan, mã nhãn, khoảng và bằng chứng | Vị trí tương đối qua thời gian, đối tượng chịu tác động và sự thay đổi có thể quan sát. | Nhiều xe cùng xuất hiện chưa chứng minh có tương tác. Hai việc nối tiếp chưa chứng minh quan hệ nhân quả. |
| Hành vi Ego · sự kiện | `ego_observed` liên kết các sự kiện của Ego, ví dụ giảm tốc, dừng, đi tiếp | Tín hiệu đã đồng bộ hoặc bằng chứng chuyển động được duyệt. Ghi nguồn và đơn vị. | Câu “nên giảm tốc”, lệnh rẽ hoặc quỹ đạo dự đoán không chứng minh hành vi đã xảy ra. |
| Quan sát và thời gian · từng kết luận | `evidence`, `gaps`, biên sự kiện và cờ bị cắt | Mốc đầu/cuối nhìn thấy và nguyên nhân thiếu quan sát. | Mất dấu người sau giây 1 chỉ cho biết khoảng đó chưa kiểm chứng được. |

**Quy ước giá trị thiếu.** Phân biệt *thấy có*, *quan sát đủ và thấy không có*, *chưa đủ bằng chứng* và *không áp dụng*. Mảng trống chỉ có nghĩa chưa ghi nhận mục nào. Để kết luận phủ định cần ghi rõ phạm vi đã kiểm tra. Câu khuyến nghị dành riêng cho `ego_recommendation`.

## 3. Chọn tình huống để đánh giá

Duy trì bảng phân tích riêng theo `dataset_version + scene_id`, thêm mã đoạn khi cần. Không cho tần suất, lý do lựa chọn mẫu hoặc đáp án của người chấm làm tín hiệu xếp hạng mặc định.

| Nhóm mục tiêu | Cách kiểm chứng và quyết định | Ví dụ ứng viên |
| --- | --- | --- |
| Thông thường | Ghi điều kiện đối chiếu và nguồn. Chọn cảnh có đủ bằng chứng, hành vi quen thuộc, làm mẫu so với ca khó. Nếu chưa đo tần suất, ghi “đối chứng dự kiến”. | Một xe giữ làn, tầm nhìn tốt. |
| Hiếm | Đếm số cảnh gốc khác nhau có nhãn trong số cảnh đủ điều kiện kiểm tra trên cùng nguồn, tập con và quy tắc. Ghi số chưa rõ riêng. Chốt ngưỡng với mentor hoặc ghi “ưu tiên do mentor chỉ định”. | Hàng từ xe tải rơi xuống làn. Đang là ứng viên, chưa có tỷ lệ. |
| Khó | Ghi nguyên nhân gây khó cho quan sát hoặc cho phương pháp, ví dụ che khuất, đêm, hành động ngắn, nhầm chủ thể hoặc phủ định. | D mất dấu P03. Trường hợp này dùng để kiểm tra cách xử lý thiếu dữ liệu. |
| Nhiều tương tác | Liệt kê các quan hệ có liên kết qua chủ thể hoặc vật thể. Thử quy ước ít nhất hai quan hệ có bằng chứng, rồi kiểm tra nhóm có gán nhất quán không. | Hàng rơi từ xe tải, sau đó xe máy đi vòng qua cùng vật đó. |

**Ví dụ tính tay.** Có 100 cảnh gốc, 10 cảnh bị che không xét được và 3 cảnh trong 90 cảnh còn lại có sự kiện. Ghi 3/90, kèm 10/100 chưa rõ, nguồn và cách lấy mẫu. Mười khung của một lần rơi vẫn thuộc một cảnh. Một tập chủ đích chọn ca khó không cho biết tỷ lệ trong giao thông ngoài đời.

## 4. Cách làm việc trong ngày 2–5

1. **CV08, trước BG05.** Từ Q1 và Q4, gạch chân người, vị trí, hành động và lượng từ “suốt”. Tra lần lượt từng dòng từ điển để thấy trường còn thiếu.
2. **BG05–BG07.** T4-01 chỉ mốc chuyển trạng thái và mốc mất dấu. T4-03 ghi trường sẵn có, cần suy ra hoặc chưa kiểm tra. T4-04 sửa định nghĩa và nhờ một người áp dụng lại trên D.
3. **CV12–CV16.** Thử tách hai người cùng cảnh. Một người đứng yên không loại trừ việc người kia qua đường. Chấm theo chủ thể trước, sau đó mới kết luận truy vấn có tồn tại người phù hợp.
4. **CV20.** Từ [12 câu](04-truy-van.md), đánh dấu nhóm nào chỉ có câu hỏi mà thiếu cảnh, nhóm nào thiếu phản ví dụ. Ưu tiên bổ sung ca có thể thay đổi quyết định chọn phương pháp.

| Mã hoặc trục cần sửa | Bất đồng và bằng chứng | Giữ, tách hay gộp? | Tác động đến nhãn, schema, câu hỏi, phiếu chấm | Người phụ trách, phiên bản |
| --- | --- | --- | --- | --- |
| Hiện diện, trạng thái và sự kiện | A và B giống nhau lúc 0 s. D bị che từ 1 s. | Tách vị trí, E01 và E02 theo người. | Không gán chuyển động từ một ảnh. D chưa đủ cho cả Q1 và Q4. | [T4-01 · CV05](../T4-01.md#cv05), đề xuất 0.2 |
| Tương tác với xe | B có người và vạch nhưng thiếu căn cứ về xe. | Tách `unknown` khỏi `absent`. | Giữ `vehicle_interaction` riêng, không gán phản ứng Ego. | [T4-01 · CV17](../T4-01.md#cv17), đề xuất 0.2 |

**Điều kiện để duyệt.** Bốn chủ đề của mentor đều có định nghĩa, dấu hiệu, phản ví dụ và cách ghi thiếu bằng chứng. Một thành viên khác giải thích được vì sao B có người cạnh vạch nhưng chưa có tương tác với xe. Mọi nhãn mới có liên kết tới câu cần trả lời hoặc lý do đánh giá. Giữ mã cũ khi đổi tên hiển thị, lưu bảng chuyển đổi và chấm lại mẫu chịu ảnh hưởng nếu đổi nghĩa.

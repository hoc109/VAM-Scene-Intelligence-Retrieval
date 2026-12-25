# 01 · Taxonomy · Phân loại cảnh theo nhiều thuộc tính

**Đối chiếu với 0.4.** Các trục phân loại giữ nguyên. Bản ghi mới dùng observation.objects cho tác nhân, event_intervals và agent_interaction cho hành động, traffic_conditions cho điều kiện, traffic_control cho đèn hoặc vạch, ego cho chuyển động. Trạng thái của một nhận định là supported, contradicted hoặc unknown. Danh sách rỗng biểu thị chưa ghi nhận, không chứng minh đối tượng vắng mặt. [Quy tắc và phiên bản](02-schema.md).

Trong 15 mẫu chỉ có nhãn nguồn, cờ hoặc nhóm tình huống ứng viên. Không tự gán normal vì thiếu nhãn, rare vì mẫu chỉ xuất hiện một lần, hay interaction-heavy vì có nhiều hộp. S-R là đối chứng hiếm giả lập. B04 có thể dùng rà che khuất, W04 để tìm vật thể trên đường và C03 để rà pha đèn. Mỗi trường hợp cần bằng chứng bổ sung trước khi gán sự kiện.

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

**Quy ước giá trị thiếu và tương thích với `scene-legacy.schema.json`.** Phân biệt 4 trạng thái trong `context`, `controls` và `extensions.vehicle_interaction`:
- `observed` (*thấy có*): Quan sát đủ căn cứ xác nhận thuộc tính mang giá trị `value` (bắt buộc `value != null` và `evidence_ids` có ít nhất 1 mốc).
- `absent` (*quan sát đủ và thấy không có*): Đã quan sát rõ vùng/khoảng cần xét và đủ bằng chứng **bác bỏ** một giả thuyết cụ thể. Lưu ý trong [scene-legacy.schema.json](scene-legacy.schema.json), `status = "absent"` vẫn **bắt buộc `value` là chuỗi khác `null`** và có `evidence_ids` — dùng `value` để ghi chính điều kiện đã kiểm tra và bác bỏ (ví dụ: `name = "precipitation"`, `value = "rain"`, `status = "absent"` khi thấy rõ bầu trời/kính chắn gió không mưa dù mặt đường ướt).
- `unknown` (*chưa đủ bằng chứng*): Bị khuất, góc quay không thấy, thiếu cảm biến hoặc độ phân giải không đủ (`value = null`).
- `not_applicable` (*không áp dụng*): Thuộc tính không tồn tại cho bối cảnh/thực thể đang xét (`value = null`).

Mảng trống chỉ có nghĩa chưa ghi nhận mục nào. Câu khuyến nghị dành riêng cho `ego_recommendation`, tuyệt đối không chuyển thành sự kiện trong `events` hay `ego_observed`.

### 2.1. Từ điển mã chuẩn hóa (Controlled Vocabulary v0.1 / v0.2)

Để `T4-01` (gán nhãn/mô tả bằng `vi` hoặc `en`), `T4-02` (phân tích truy vấn song ngữ) và `T4-03` (lập bộ lọc metadata) không dùng lệch khóa giữa hai ngôn ngữ, thống nhất dùng **mã khóa tiếng Anh dạng `snake_case`** làm tầng trung gian độc lập ngôn ngữ trong JSON:

| Vị trí trong Schema | Khóa `name` / `kind` chuẩn | Các giá trị `value` chuẩn | Ghi chú kiểm chứng |
| --- | --- | --- | --- |
| `entities[].kind` | `ego`, `pedestrian`, `car`, `motorcycle`, `bicycle`, `truck`, `bus`, `crosswalk`, `traffic_light`, `traffic_sign`, `stop_line`, `lane_marking`, `lane`, `object` | *(Định danh thực thể qua `entity_id`, ví dụ `EGO`, `P01`, `V01`, `Z01`, `TL01`, `O01`)* | Nếu có sự kiện liên quan tới xe gắn cảm biến, khai báo thực thể có `kind = "ego"`. |
| `context[]` | `road_type`, `time_of_day`, `weather`, `road_surface`, `traffic_density`, `visibility_condition` | `urban_street`/`intersection`/`highway`; `daytime`/`night`/`dawn_dusk`; `clear`/`overcast`/`rain`/`fog`; `dry`/`wet`; `low`/`moderate`/`heavy`/`stop_and_go`; `clear`/`glare`/`low_light`/`heavy_spray`/`partially_obstructed` | Tách `road_surface = "wet"` khỏi `weather = "rain"` cho `Q7`. Với `traffic_density`, chỉ đếm xe đang lưu thông trong vùng nhìn chính (loại dãy xe đỗ tĩnh sát lề). |
| `controls[]` | `signal_state`, `visibility` | `red`/`yellow`/`green`/`flashing_yellow`/`off`; `visible`/`partially_visible`/`occluded` | Trường `applies_to` ghi hướng/làn áp dụng (`ego_lane`, `cross_traffic`, `pedestrian_crossing` hoặc mã thực thể) hay `null` nếu chưa xác định được hướng. |
| `extensions.vehicle_interaction` *(bản 0.2)* | `pedestrian_vehicle_interaction` | `yielding`, `conflict`, `no_interaction`, hoặc `null` khi `unknown` | Tách rõ `unknown` (không thấy xe/tín hiệu) khỏi `absent` (quan sát đủ và không có tương tác). |
| `events[].relations[].role` | `crosswalk`, `ego_ref`, `ahead_of`, `from_lane`, `to_lane`, `target_lane_of`, `traffic_control`, `source_vehicle`, `obstacle` | `entity_id` của thực thể liên quan | Khớp với cả ví dụ `E01`/`E02` trên vạch và ví dụ `E04` xe máy chuyển làn của `T4-01`. |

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
| Hiện diện, trạng thái và sự kiện | A và B giống nhau lúc 0 s. D bị che từ 1 s. | Tách vị trí, E01 và E02 theo người. | Không gán chuyển động từ một ảnh. D chưa đủ cho cả Q1 và Q4. | [T4-01 · CV05](../T4-01.md#cv05), T4-04 đã duyệt ở 0.2 |
| Tương tác với xe | B có người và vạch nhưng thiếu căn cứ về xe. | Tách `unknown` khỏi `absent`. | Giữ `vehicle_interaction` riêng, không gán phản ứng Ego. | [T4-01 · CV17](../T4-01.md#cv17), T4-04 đã duyệt ở 0.2 |
| Trạng thái xe dừng sẵn vs `E05` (chuyển sang dừng) | `Q8` và `Q10` trên clip ngắn hay gặp xe đã đứng yên sẵn từ đầu đoạn (`left_censored`), chưa thấy lúc giảm tốc dừng lại. | Giữ `E05` cho chuyển tiếp dừng; khi mở clip thật đầu tuần 3, kiểm xem có cần nhãn `stationary` riêng cho `Q10` không. | Ảnh hưởng điều kiện khớp `Q8`, `Q10` ở [04-truy-van.md](04-truy-van.md). | [T4-04 · CV20](../T4-04/ho-so-T4-04.md#cv20), rà tuần 3 |
| Mưa (`weather=rain`) vs Đường ướt (`road_surface=wet`) | Mặt đường bóng nước dễ bị nhầm là trời đang mưa ở `Q7`. | Tách 2 thuộc tính `weather` và `road_surface` trong `context[]`. | Giữ đối chứng âm rõ ràng cho `Q7` trên BDD100K. | T4-04 & T4-03 · chuẩn hóa v0.2 |

**Điều kiện để duyệt.** Bốn chủ đề của mentor đều có định nghĩa, dấu hiệu, phản ví dụ và cách ghi thiếu bằng chứng. Một thành viên khác giải thích được vì sao B có người cạnh vạch nhưng chưa có tương tác với xe. Mọi nhãn mới có liên kết tới câu cần trả lời hoặc lý do đánh giá. Giữ mã cũ khi đổi tên hiển thị, lưu bảng chuyển đổi và chấm lại mẫu chịu ảnh hưởng nếu đổi nghĩa.

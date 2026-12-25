# 02 · Schema cho mô tả cảnh và bằng chứng

## Bản dùng cho dữ liệu mới · 0.4

[Tệp chuẩn](scene.schema.json) · [Ba cảnh kiểm thử](mau/canh-0.4.json) · [Tín hiệu tốc độ](mau/sim-speed-01.json) · [A/B tiếng Việt](mau/ab-0.4.json) · [A/B tiếng Anh](mau/ab-0.4-en.json) · [Tầng kiểm tra](../T4-03/scene04.py)

Tệp chuẩn kiểm từng bản ghi. Hàm validate kiểm toàn bộ danh sách, khóa, thời gian và quan hệ giữa các đối tượng. Khối JSON trong [Chương 9](../Team4_Research_and_Technical_Design.md#schema) phải giống tệp chuẩn. Bộ kiểm tra so cả năm khối nhúng, tránh để tài liệu và mã chạy lệch nhau.

| Thành phần | Chuẩn 0.4 | Quy tắc chuyển |
|---|---|---|
| Nguồn | dataset_id, dataset_version, scene_id, sensor_id, segment_id | Giữ khóa theo luồng. Tách camera. Cảnh minh họa dùng synthetic và giữ mã phiên bản phiếu. |
| Thời gian | time_basis, frames, representative_frame_idx | scene_relative dùng µs nguyên, khoảng [đầu, cuối). snapshot có đúng một khung, start_us, end_us và timestamp_us đều null. Cấm gán khoảng sự kiện hoặc hành vi Ego trên ảnh đơn. |
| Hành động | observation.event_intervals, agent_interaction, traffic_conditions, traffic_control | Dùng mã từ [bảng nhãn](03-nhan-su-kien.md). Có nguồn, mã chủ thể, độ phủ và khoảng mất dấu. Biên thật bị cắt chuyển thành null, giữ phần quan sát được. |
| Mô tả | observation.observation_text, language, description_origin | Mỗi bản xuất mới ghi ngôn ngữ. Hai bản dịch giữ cùng mã cảnh, tạo hai bộ riêng. Các thuộc tính bổ sung là tùy chọn để đọc được ba mẫu 0.4 gốc. |
| Ego | observation.ego, recommended_ego_action | Chỉ ghi chuyển động khi có tín hiệu đồng bộ. Không đưa lời khuyên hoặc đáp án vào trường tìm kiếm. |
| Phiếu cũ | [Bộ đọc 0.1/0.2](scene-legacy.schema.json) | migrate_example chỉ chiếu phiếu A/B đã biết, giữ nguyên bản gốc có claims, ghi chú, khuyến nghị tự do và quan hệ chi tiết. Không tự đoán mã hành động khuyến nghị. |

Mọi lô phát hành chỉ chứa một hợp đồng. Bộ chấm chọn hợp đồng 0.4 hoặc bộ cũ khi không truyền --schema. Thí nghiệm T4-02 dùng riêng 0.2 theo cấu hình đã khóa. Khi thêm nguồn, thêm bộ chuyển, trường hợp thử đúng và sai, cập nhật từ điển và phiên bản nếu thay đổi ý nghĩa trường. Xem [ánh xạ cụ thể ba nguồn](../T4-03.md#cv19).

## Lịch sử hình thành phiếu 0.1 và 0.2

Các ví dụ và đường dẫn sau dùng để tái hiện thí nghiệm A/B cũ.

[Điều phối](README.md) · [JSON Schema 0.1 và 0.2](scene-legacy.schema.json) · [Bản gốc 0.1 `vi`](mau/canh.json) · [Bản gốc 0.1 `en`](mau/canh-en.json) · [Bản giao 0.2 `vi`](mau/canh-0.2.json) · [Bản giao 0.2 `en`](mau/canh-0.2-en.json) · [Đối chiếu ba nguồn](05-bao-cao.md#du-lieu)

**T4-01** thiết kế ý nghĩa trường và mô tả. **T4-03** kiểm tra ánh xạ, khóa và thời gian. **T4-02** xác nhận trường dùng tìm kiếm. **T4-04** duyệt việc tách đáp án và khuyến nghị ở BG09, BG18 và BG22.

## 1. Một đoạn có thể trả lời được gì?

Trong bản ghi A, cửa sổ phát lại dài ba giây. P01 đứng ở mép trong giây đầu, sau đó bước lên vạch. Sự kiện E02 chỉ có bằng chứng trong [1,3). Khung xem trước ở giây 2. Nếu muốn biết xe Ego đã giảm tốc hay chưa, bản ghi này trả về *chưa rõ*. Có thể tìm lại phần diễn biến quan sát được mà vẫn giữ riêng lời đề xuất của người viết.

Cách tách thông tin này lấy cảm hứng từ [cách tạo mô tả của CoVLA](https://arxiv.org/abs/2408.10845) và [các trường gốc](https://huggingface.co/datasets/turing-motors/CoVLA-Dataset). Đây là thiết kế nội bộ của nhóm cho cả ba nguồn. Tên trường có thể điều chỉnh sau khi xem dữ liệu được cấp.

## 2. Bốn loại bản ghi trong quá trình nghiên cứu

| Loại | Đầu vào và trường chính | Người giữ và người sử dụng |
| --- | --- | --- |
| Cảnh có mô tả | Đối tượng, bối cảnh, khoảng, sự kiện, nguồn, `caption`, quan sát và khuyến nghị riêng. [Schema](scene-legacy.schema.json) áp dụng cho từng phần tử của [mảng cảnh](mau/canh.json). | T4-01 và T4-03. T4-02 nhận bản trích dành cho tìm. |
| Câu hỏi | Mảng truy vấn song ngữ ([tiếng Việt](mau/truy-van.json) · [tiếng Anh](mau/truy-van-en.json)) có `query_id`, họ, kiểu hỏi, `language` (`"vi"` hoặc `"en"`) và nội dung trong `query`. | T4-02. Dùng văn bản `query` làm câu tìm. Mã chỉ để đối chiếu. |
| Đáp án tham chiếu | Phiên bản tập, mã câu, mã cảnh, đoạn hoặc sự kiện, khoảng chuẩn, phán xét, lý do, người chấm. | T4-04 giữ [phiếu độc lập](../T4-04.md#phieu) ngoài chỉ mục. Không cung cấp nhãn đúng sai hay mốc chuẩn cho bộ xếp hạng. |
| Kết quả truy xuất | Mã lượt, phương pháp, phiên bản, câu, hạng, điểm, mã đoạn, khoảng dự đoán nếu có, khoảng phát, khung xem và lý do. | T4-02 và T4-03 xuất sau truy vấn. T4-04 đối chiếu với đáp án sau khi chốt lượt. |

**Quy ước song ngữ Việt – Anh (`vi` / `en`).** Hệ thống chấp nhận cả `language = "vi"` và `language = "en"` cho mô tả cảnh lẫn câu truy vấn ở cả bản `0.1` và `0.2`:
- Người soạn giữ nguyên bản gốc của nguồn ở nơi được phép (ví dụ nạp trực tiếp `caption` tiếng Anh gốc của CoVLA với `language = "en"`). Khi viết hoặc sinh mô tả bằng tiếng Việt hay tiếng Anh từ bằng chứng, kiểm lại chủ thể, hành động, phủ định và mốc thời gian.
- Khi một đoạn có sẵn cả hai bản mô tả đối xứng, trường `caption` giữ ngôn ngữ ghi trong `language`, còn trường tùy chọn `captions_i18n` (`{"vi": "...", "en": "..."}`) và `ego_recommendation.text_i18n` lưu cặp văn bản song ngữ phục vụ ba chế độ truy xuất: **đơn ngữ Việt (`vi → vi`)**, **đơn ngữ Anh (`en → en`)** và **xuyên ngôn ngữ (`vi ↔ en`)**. Riêng tệp [mau/canh-0.2.json](mau/canh-0.2.json) giữ nguyên khóa băm SHA-256 của lượt chạy cố định `dev-vi-ab-02`, còn bản đối xứng tiếng Anh nằm tại [mau/canh-0.2-en.json](mau/canh-0.2-en.json).

**Chỉ mục thử đầu tiên** nhận `segment_id` và `caption` quan sát. Khi thêm bộ lọc, chỉ nhận những thuộc tính mà hệ thống có thể lấy được ở lúc tìm và đã thống nhất cho cả hai phương pháp. Mã hóa lại nếu đổi mô hình biểu diễn. Không đưa toàn bộ JSON, nội dung khuyến nghị, các trường bổ sung tùy ý hay đáp án vào văn bản để tìm.

## 3. Từ điển trường của một bản ghi cảnh

| Nhóm trường bắt buộc ở bản 0.1 | Kiểu dữ liệu và ý nghĩa | Điều cần kiểm bằng mắt hoặc logic bổ sung |
| --- | --- | --- |
| `schema_version`, `taxonomy_version` | Chuỗi chỉ phiên bản mẫu và từ điển. | Chọn đúng cách đọc trước khi ghép bản cũ với bản mới. |
| `dataset_id`, `dataset_version`, `scene_id`, `segment_id`, `sensor_id`, `is_synthetic` | Năm chuỗi và một cờ đúng/sai. Định danh theo nguồn, phiên bản, cảnh gốc, đoạn và kênh. | Khi gộp nhiều nguồn, tạo mã đoạn duy nhất trong lượt thử và giữ bảng truy về khóa gốc. Tách tập theo cảnh gốc, tránh đưa camera khác của cùng cảnh sang tập độc lập. |
| `start_us`, `end_us`, `representative_frame_id` | Hai số nguyên microgiây từ đầu cảnh, khung xem trước là chuỗi hoặc `null`. | `0 ≤ start_us < end_us`, đầu đóng cuối mở. Nếu thiếu khung, ghi chưa thể xem trước. |
| `description_origin`, `language`, `caption` *(và tùy chọn `captions_i18n`)* | Nguồn mô tả, mã ngôn ngữ (`"vi"` hoặc `"en"`) và nội dung quan sát tương ứng. | Tách bản người soạn, mô tả sẵn có và bản mô hình sinh. Lưu cấu hình để tái hiện. Tách đề xuất trước khi tìm. |
| `entities`, `context`, `controls` | Mảng thực thể, thuộc tính bối cảnh và điều khiển. Thuộc tính có tên, giá trị, trạng thái, khoảng, mã chứng cứ. Điều khiển có `entity_id` và `applies_to`. | Trạng thái `observed` hoặc `absent` cần bằng chứng. Với `unknown` hoặc `not_applicable` dùng `null`. Đèn nhìn thấy nhưng chưa rõ hướng thì `applies_to` là `null`. |
| `events` | Mỗi sự kiện có `event_id` riêng, `label` trong [danh mục](03-nhan-su-kien.md), `subject_id`, `relations` gồm vai trò và mã thực thể, khoảng, cờ biên trái/phải, mã chứng cứ. | Cùng chủ thể có thể có nhiều lần hành động. Kiểm xem sự kiện có đúng đối tượng và loại nhãn của phiên bản hiện tại. |
| `evidence`, `gaps` | Mốc chứng cứ có mã, loại nguồn, tham chiếu, thời gian, diễn giải. Khoảng mất quan sát có chủ thể, hai biên và lý do. | Mở được tham chiếu đúng nguồn. Bằng chứng đặt trước và sau chuyển tiếp có thể nằm ngoài phần hành động nhưng phải nằm trong cửa sổ quan sát. |
| `ego_observed`, `ego_recommendation` | Quan sát có trạng thái, danh sách mã sự kiện và lý do. Khuyến nghị có văn bản, trạng thái duyệt, chứng cứ hoặc cả trường bằng `null`. | Các mã sự kiện quan sát của Ego trỏ tới đúng xe. Khuyến nghị chưa duyệt không được tính thành phản ứng của xe. |

Các mảng có thể rỗng khi chưa ghi nhận phần tử, ngoại trừ `evidence`. Dùng `extensions` tùy chọn để giữ thuộc tính theo nguồn, ví dụ thời gian tuyệt đối gốc, nhiều kênh, phương pháp đồng bộ, mã phiên bản mô hình hoặc liên kết từng nhận xét tới mốc chứng cứ. Khi đổi ý nghĩa, đơn vị hoặc trường bắt buộc, lập bản mới và bảng chuyển đổi. Giữ nguyên mẫu 0.1 để kiểm tra hồi quy.

<a id="ban-02"></a>

### Bản làm việc 0.2 · CV17, CV25 và CV26

[Schema dùng chung](scene-legacy.schema.json) giữ nhánh 0.1 để đọc bản gốc và nhánh 0.2 (hỗ trợ `language` là `"vi"` hoặc `"en"`) cho bản có gắn chứng cứ từng câu ([0.2 `vi`](mau/canh-0.2.json) · [0.2 `en`](mau/canh-0.2-en.json)). [Schema 0.4 của thiết kế PoC](../Team4_Research_and_Technical_Design.md#ch09) có cấu trúc khác. Không đưa thẳng bản ghi 0.2 vào bộ kiểm 0.4.

| Thành phần | Cách chuyển từ 0.1 sang 0.2 | Kiểm tra |
| --- | --- | --- |
| Khóa và phiên bản | Giữ nguồn, camera, khoảng, mốc, thực thể và sự kiện. Đặt hai phiên bản thành `0.2` và `description_origin=ai_assisted_script` cho bản soạn lại này. | Dùng cùng sự kiện, chỉ cho phép [E01–E10](03-nhan-su-kien.md#ban-02). |
| `extensions.claims[]` bắt buộc | Mỗi câu có `text` và `evidence_ids` không rỗng. Tách thêm mệnh đề khi chấm. | Mã chứng cứ tồn tại trong cùng bản ghi. Ghép các câu theo thứ tự với một dấu cách phải bằng `caption`. |
| `extensions.vehicle_interaction` bắt buộc | Dùng kiểu thuộc tính gồm tên, khoảng, trạng thái, giá trị và căn cứ. Thiếu bằng chứng về tương tác người–xe của A/B thì `unknown`, `null` và danh sách chứng cứ rỗng. | Không suy “xe đã nhường” từ sự hiện diện của người. `extensions` bản 0.2 chỉ nhận hai khóa ở bảng này. |
| Bản trích tìm kiếm | Từ bản đã rà, chỉ mã hóa `caption`. Giữ `segment_id` để tra nguồn. | [Các ca âm](../T4-02/test_week2.py) thử sai người, mã lạ, ngoài biên, thời gian boolean, trường đáp án và sửa riêng đề xuất. |

[Chạy kiểm tra](../T4-02.md#chay) trước BG21/BG23. Schema kiểm kiểu và hình dạng. Chương trình kiểm thêm tham chiếu và phiên bản đầu vào cho A/B. Người rà chịu trách nhiệm xác nhận câu có thật sự được chứng minh.

<a id="d1"></a>

### D1 · Chuyển mẫu nghiên cứu 0.2 sang hợp đồng PoC 0.4

[Kiến trúc chuẩn](../Team4_Research_and_Technical_Design.md#ch12) dùng D1 cho cả hai PoC. CLI và T4-04 cùng đọc [schema 0.4](scene.schema.json). [Chương 9](../Team4_Research_and_Technical_Design.md#schema) chứa bản sao được kiểm thử. Đầu vào A/B 0.2 dùng [schema cũ](scene-legacy.schema.json) trước khi chuyển. [Bộ chuyển](../../poc/ingest.py) đọc riêng từng ngôn ngữ của A/B. Chạy `python -B -X utf8 -m poc manifest --fixture worksheet --lang vi` từ gốc repo để xem bản ghi. Đổi `vi` thành `en` để kiểm bản tiếng Anh.

| Nguồn 0.2 | D1 · 0.4 | Cách giữ đúng nghĩa |
| --- | --- | --- |
| `t4-worksheet/demo-day1` | `synthetic/demo-day1`, `is_synthetic=true` | Bảo toàn mã cảnh, camera, đoạn và khoảng µs. Ghi tham số fixture và ngôn ngữ cùng lượt. Hai bản dịch có cùng khóa, không nhân đôi tập cảnh. |
| `evidence[]`, `source_ref` | `frames[].frame_idx`, `frame_id` và `timestamp_us` | Chỉ số theo thứ tự mốc từ 0, giữ nguyên mã khung kịch bản. Tra `representative_frame_id` để ra chỉ số đại diện. Sai khóa thì từ chối. |
| `entities`, `controls` | `observation.objects`, `traffic_control` | P01/P02 là người. Z01 là điều khiển loại `crosswalk` có căn cứ. Không tạo đối tượng xe từ một lời khuyên. |
| `events[].label`, `subject_id` | `event_intervals[].label`, `actor_id` | E01 → `standing_by_crosswalk`, E02 → `crossing_on_crosswalk`. Dùng ID sự kiện gốc và ID vệt cục bộ. Các nhãn ngoài phạm vi bị từ chối. |
| Biên cắt và khoảng đã thấy | `start_us`, `end_us`, `observed_intervals` | Biên bị cắt thành `null`. Giữ phần đã thấy. A-2 bắt đầu 1 s, chưa biết kết thúc thật. B-1 có hai biên chưa biết nhưng phủ cả cửa sổ ba giây. |
| `evidence_ids` | `evidence_status`, `provenance` | Phép chiếu có loại `rule`. `ref` ghi mã cảnh và phiên bản phiếu. ID thực thể và sự kiện giữ từ phiếu gốc. Chỉ số khung trỏ về mốc gốc. |
| `caption` và `claims` | `observation.observation_text` | Kiểm câu khớp các nhận xét và mã mốc. Giữ bản gốc để rà. Khi tìm, dựng lại câu từ nhãn có bằng chứng. |
| `ego_observed`, `ego_recommendation` | `observation.ego`, `recommended_ego_action` | A/B chưa có tốc độ nên `unknown` và nguồn `missing`. Lời khuyên tự do thiếu mã hành động được duyệt, giữ ở nguồn và để `null` trong D1. S-C có mã riêng, tách khỏi chỉ mục. |

**Giới hạn chuyển đổi.** Mẫu A/B giả định liên tục theo kịch bản. Không suy liên tục từ ba ảnh rời. Mất dấu, nhãn ngoài E01/E02 và nguồn thật cần quy tắc riêng. Mật độ, thời tiết, tương tác chưa xác định giữ ở bản gốc. Mảng rỗng trong D1 không chứng minh sự vắng mặt. Bản 0.4 giữ `language` và `description_origin`. Giữ phiếu gốc để truy lại toàn văn từng mệnh đề và khuyến nghị. [Bản kê và phép thử](../T4-03.md#cv11) chỉ ra cách quay lại đúng cảnh.

## 4. Từ ba nguồn về cùng cách biểu diễn

- **BDD100K** · Thử ánh xạ `weather` vào `context`, đèn và màu đèn vào `entities` và `controls`. Tách gói ảnh tĩnh với gói có theo dõi. Không tự tạo nhãn E02 từ hộp người.
- **CoVLA** · Kiểm tra khả năng ghép `frame_id`, `timestamp`, `vEgo`, `aEgo`, `brakePressed`, `caption`. Lưu giá trị gốc và đơn vị. Cần chuỗi tín hiệu để kết luận E07.
- **Waymo E2E** · Tra `frame` cùng `past_states` để ghép hình ảnh với chuyển động của Ego. Lưu `intent` ở phần bối cảnh riêng nếu cần. Kiểm tra gốc tọa độ và mốc thời gian trước khi suy ra hành động.
- **Cùng một phép thử** · Lấy hai thời điểm từ mẫu được phép sử dụng, lưu số gốc và hệ số chuyển đổi. Thử đi từ đoạn về nguồn rồi từ nguồn về đúng đoạn. Nếu chưa có bằng chứng về đơn vị, đánh dấu chưa chuyển đổi được. [Căn cứ và mục cần xác minh](05-bao-cao.md#du-lieu).

## 5. Thử làm sai để biết giới hạn của schema

[JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12) giúp kiểm kiểu và các trường bắt buộc. Các ràng buộc giữa bản ghi, ngữ nghĩa và thực tế cần được kiểm riêng. Mỗi người sao chép một mẫu rồi thay đúng một chi tiết để thử.

| Ca kiểm | Kết quả cần thấy | Ai kiểm |
| --- | --- | --- |
| Thiếu `scene_id`, thêm `query_id` ở cấp gốc, hoặc ghi trạng thái Ego chưa rõ kèm mã sự kiện đã xảy ra | Bộ kiểm schema từ chối từng mẫu sai. | T4-03 |
| Đảo đầu và cuối sự kiện, đặt khung xem ở đúng `end_us` | Kiểm tra thời gian từ chối, dù kiểu dữ liệu vẫn đúng. | T4-03 |
| Đổi mã người sang một mã không tồn tại, nhập nhãn ngoài từ điển | Kiểm tra liên kết và phiên bản phát hiện mã lạ. | T4-01 |
| Đổi lời đề xuất thành “Ego đã giảm tốc” trong mô tả A | Người duyệt phát hiện câu thiếu chứng cứ. Không dùng bản đó làm mô tả chuẩn. | T4-04 |
| Thay riêng khuyến nghị, giữ nguyên phần quan sát | Với cùng cấu hình, nội dung gửi bộ tìm và điểm văn bản phải giữ nguyên. | T4-02 |

**Để duyệt BG21–BG23**, lưu hai bản ghi, phiên bản, bảng chứng cứ và cách mở lại. Ví dụ hiện tại mô phỏng [kịch bản ba giây](../Ngay-01/Phieu-bai-toan.md#bang-chung). `SIM-A-F02` là mã minh họa ở giây 2. Các tệp [ảnh bốn giây](../samples/day01/README.md) thuộc bộ khác. Không ghép hai bộ bằng chữ A/B.

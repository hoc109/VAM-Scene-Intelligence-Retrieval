# Phiếu bài toán · Mô tả và tìm cảnh người đi bộ qua vạch

**Nhóm 4 · Ngày 1 · T4-04 tổng hợp**

[Hướng dẫn điều hành](Huong-dan.md) · [Bằng chứng](#bang-chung) · [Mô tả](#mo-ta) · [Năm câu hỏi](#truy-van) · [Kết quả mẫu](#ket-qua) · [Ghi chốt ngày](#chot-ngay)

> **Ví dụ điền sẵn để thảo luận.** Toàn bộ mã, thời gian và diễn biến bên dưới là giả lập. Nhóm đã chọn BDD100K, CoVLA và Waymo E2E. Cần xác nhận riêng quyền truy cập và kiểm tra chất lượng trên từng bộ. Khi dùng cho báo cáo thật, thay từng giả định bằng quan sát có liên kết hoặc giữ trạng thái chờ.

## Quyết định đề xuất · CV04 · T4-04

| Mục | Nội dung mẫu |
| --- | --- |
| Người dùng dự kiến | Một kỹ sư cần xem lại tình huống đi bộ qua vạch để chọn đoạn kiểm tra. Nhóm dùng tình huống này để kiểm tra cách hiểu. |
| Scene-to-Text | Với mỗi đoạn, tạo mô tả tự nhiên bằng tiếng Việt hoặc tiếng Anh (`vi` / `en`) và bản ghi có cấu trúc. Phân biệt đối tượng, tương tác, diễn biến và hành vi Ego với khuyến nghị. |
| Text-to-Scene | Dùng câu truy vấn tiếng Việt hoặc tiếng Anh để tìm lại đoạn, xem đúng thời điểm và giải thích căn cứ chọn. |
| Câu hỏi chính Q1 | `vi`: “Tìm đoạn người đi bộ đang qua đường trên vạch.” · `en`: “Find segments where a pedestrian is crossing the street on a crosswalk.” |
| Đầu vào | Một câu truy vấn (`vi` hoặc `en`) và tập đoạn video hoặc chuỗi ảnh có thời gian mà nhóm được phép dùng. |
| Đơn vị kết quả | Một đoạn ngắn cho một sự kiện, có cảnh nguồn, thời gian bắt đầu và kết thúc, khung đại diện, camera và lý do chọn. |
| Người dùng làm gì tiếp? | Xem ảnh đại diện, bấm để xem lại từ trước lúc người đi bộ bước lên vạch, đối chiếu chuyển động. |
| Điều cần chứng minh hôm nay | Một đồng đội có thể mô tả cả hai đoạn và giải thích vì sao ưu tiên đoạn A cho Q1, khi nào chọn B và khi nào cần thêm dữ liệu. |

### Quy tắc chấm tạm thời cho Q1

1. **Phù hợp** khi theo dõi được cùng một người bước lên phần đường dành cho người đi bộ và tiếp tục di chuyển qua đường trong phạm vi vạch. Ghi các mốc cho thấy thay đổi vị trí so với vạch.
2. **Không phù hợp** khi quan sát đủ diễn biến và thấy người vẫn ở mép vỉa hè suốt đoạn, hoặc thấy rõ họ đi dọc vỉa hè. Tránh suy đoán về ý định của người đó.
3. **Chưa đủ bằng chứng** khi chỉ có một ảnh, mất dấu đúng lúc cần phân biệt, không chắc là cùng người hoặc không xác định được vị trí so với vạch. Ghi phần cần xem thêm.

Các quy tắc trên áp dụng cho **người và khoảng thời gian đang xét**. Nếu trong cùng cảnh có hai người, ghi riêng từng người. Một người đứng yên không loại trừ khả năng có người khác đang đi qua.

<a id="bang-chung" name="bang-chung"></a>

## Hai mẫu cần tìm và một ca kiểm tra bổ sung · CV01 · T4-01

**Một ảnh đầu tiên** cho thấy một người ở mép vỉa hè, cạnh vạch qua đường. Từ ảnh này có thể mô tả vị trí. Cần xem tiếp để xác định hành động.

Trong ví dụ dưới đây, A và B là hai đoạn giả lập để T4-03 chọn mẫu đối chiếu khi có nguồn được phép dùng. D là bài tập giả lập về mất quan sát. Các mốc 0, 1 và 2 giây chỉ tóm tắt diễn biến của một đoạn liên tục dài 3 giây.

| Đoạn | 0 giây | 1 giây | 2 giây | Kết luận dự kiến cho Q1 |
| --- | --- | --- | --- | --- |
| A | P01 ở mép vỉa hè. | P01 bước lên sọc đầu tiên. | P01 tiến sâu hơn vào phần vạch, hướng sang bên kia đường. | Phù hợp. Quan sát được cùng người đi từ mép vào vạch. |
| B | P02 ở mép vỉa hè. | P02 vẫn đứng tại mép. | P02 vẫn ở đó, quan sát liên tục tới hết đoạn. | Không phù hợp. Trong đoạn được xem, người này chưa bước xuống. |
| D | P03 ở mép vỉa hè. | Xe che khuất P03. | Vẫn mất dấu tới hết đoạn. | Chưa đủ bằng chứng. Cần thêm góc nhìn hoặc ảnh tiếp nối. |

**Điểm cần kiểm tra trên nguồn thật** · So vị trí người với mép vỉa hè và sọc vạch ở từng mốc. Nếu xe gắn camera đang chạy, chỉ nhìn sự dịch chuyển trên màn hình có thể khiến người đứng yên trông như đang đi. Ba ảnh rời nhau cũng có thể bỏ sót đoạn chuyển động ở giữa.

<a id="mo-ta" name="mo-ta"></a>

## Mô tả kiểu CoVLA · CV01 · T4-01

**A.** “Một người đứng ở mép vỉa hè, bước lên vạch ở giây thứ nhất rồi tiếp tục đi về phía bên kia đường. Đoạn kết thúc khi người này vẫn còn trên vạch.”

**B.** “Một người đứng cạnh vạch, vẫn ở mép vỉa hè trong toàn bộ ba giây quan sát. Không thấy người này bước xuống đường trong đoạn đó.”

| Trường đề xuất | A | B |
| --- | --- | --- |
| Đối tượng và vị trí | P01 bên vạch, sau đó ở trên vạch. | P02 ở cạnh vạch suốt đoạn. |
| Sự kiện và bằng chứng | Từ giây 1 đến trước giây 3, P01 đi qua phần vạch. Chưa biết lúc kết thúc hành động ngoài đoạn. | Quan sát liên tục từ 0 đến trước 3 giây, P02 vẫn ở mép vỉa hè. |
| Điều kiện và điều khiển giao thông | Nhìn thấy vạch. Chưa đủ dữ liệu về đèn hay mật độ xe. | Nhìn thấy vạch. Chưa đủ dữ liệu về đèn hay mật độ xe. |
| Tương tác với phương tiện | Chưa có bằng chứng về phản ứng của xe. | Chưa có bằng chứng về phản ứng của xe. |
| Hành vi Ego quan sát được | Chưa có dữ liệu chuyển động của Ego. | Chưa có dữ liệu chuyển động của Ego. |
| Khuyến nghị Ego · văn bản minh họa cần duyệt | “Đề xuất xem xét nhường đường cho người đang trên vạch.” | Chưa đủ ngữ cảnh để đề xuất. |

Tách phần khuyến nghị khỏi mô tả tìm kiếm. Với truy vấn “Tìm xe đã giảm tốc”, cả hai ví dụ đều thiếu căn cứ. Không chuyển câu đề xuất thành nhãn sự kiện đã xảy ra. Đây là bản phác của nhóm, cần đối chiếu mẫu mentor mong muốn.

<a id="truy-van" name="truy-van"></a>

## Năm câu hỏi để thử cách hiểu · CV02 · T4-02

Tách Q1 thành **đối tượng** là người đi bộ, **hành động** là đang đi qua đường, **vị trí** là trên vạch dành cho người đi bộ và **ngữ cảnh** là khoảng thời gian quan sát. Q1 không đặt điều kiện về ban ngày, ban đêm hay thời tiết.

| Mã | Câu hỏi mẫu | Loại | Điều mong đợi trên ví dụ |
| --- | --- | --- | --- |
| Q1 | Tìm đoạn người đi bộ đang qua đường trên vạch. | Câu gốc | Ưu tiên A. |
| Q2 | Đoạn nào cho thấy người đi bộ đang băng qua đường theo vạch kẻ dành cho họ? | Cùng ý | Vẫn ưu tiên A dù đổi từ. |
| Q3 | Cho xem lúc có người đang đi sang đường trên vạch dành cho người đi bộ. | Cùng ý | Vẫn ưu tiên A. |
| Q4 | Tìm đoạn người đứng cạnh vạch suốt đoạn và chưa bước xuống đường. | Đổi hành động | Ưu tiên B. A chỉ đứng bên vạch lúc đầu. |
| Q5 | Tìm cảnh có người ở chỗ vạch qua đường. | Mơ hồ | Hỏi lại “Bạn cần người đang đi qua hay người đứng bên vạch?”. |

Dùng bảng này để kiểm tra ý nghĩa của câu hỏi. Các kỳ vọng là giả thuyết về mẫu minh họa. Không đưa cột kỳ vọng vào mô tả dùng để tìm kiếm.

<a id="ket-qua" name="ket-qua"></a>

## Người dùng sẽ nhận kết quả thế nào? · CV03 · T4-03

| Lựa chọn | Ưu điểm | Hạn chế |
| --- | --- | --- |
| Một ảnh | Xem nhanh người và vị trí vạch. | Khó kiểm tra chuyển động chỉ từ một thời điểm. |
| Một đoạn ngắn | Xem lại lúc bắt đầu và diễn biến. | Cần chọn đúng khoảng và đúng camera. |
| Cả cảnh | Có bối cảnh rộng, xem được diễn biến dài. | Người duyệt có thể phải tự dò thời điểm cần tìm. |

**Bản phác một kết quả cho Q1**

> **SIM-A · Người đi bộ bước lên vạch**
>
> Đoạn xem lại từ 0 đến trước 3 giây, camera trước. Ảnh xem trước ở giây thứ 2. Khi nhấn mở, phát từ giây 0 để thấy cả thời điểm trước khi bước xuống.
>
> **Lý do đề xuất** · Cùng người P01 ở mép vỉa hè, bước lên sọc đầu tiên rồi tiếp tục sang đường.
>
> **Đề xuất của T4-03** · Thử xem ảnh ở giây 2 rồi mở từ giây 0 trên cùng bản ghi.

Ví dụ dữ liệu đi kèm để đồng đội có thể lần lại đúng khung. T4-03 đối chiếu tên trường với dữ liệu thực tế ngày 2–3. Đây là bản ghi trả về sau khi tìm. Bản ghi dùng lập chỉ mục không chứa mã truy vấn.

```json
{
  "is_synthetic": true,
  "query_id": "Q1",
  "dataset_version": "demo-day1",
  "scene_id": "SIM-A",
  "sensor_id": "CAM_FRONT_DEMO",
  "start_us": 0,
  "end_us": 3000000,
  "frame_id": "SIM-A-F02",
  "timestamp_us": 2000000,
  "evidence": "P01 bước từ mép vỉa hè lên vạch và đi tiếp qua đường."
}
```

Đây là thời gian tương đối tính từ đầu cảnh giả lập, đơn vị microgiây. Khung đại diện hợp lệ vì `0 ≤ 2 000 000 < 3 000 000`. Khoảng trên phục vụ xem lại, có cả phần trước hành động. T4-01 và T4-04 sẽ thống nhất quy tắc ở BG05 ngày 2. Trong A chỉ thấy hành động từ giây 1 đến trước giây 3.

## Yêu cầu dữ liệu và lỗi dự kiến · CV04 · T4-04

| Cần hỏi | Vì sao cần | Nếu thiếu thì làm gì? |
| --- | --- | --- |
| Chuỗi ảnh, mã cảnh, mã khung, kênh, thời gian và đơn vị | Tìm lại đúng người ở các thời điểm theo đúng thứ tự. | T4-03 kiểm tra từng nguồn. Chỉ dùng ảnh đơn để mô tả đối tượng và vị trí. |
| Mã người hoặc nhãn có sẵn, nếu có | Kiểm tra có theo dõi đúng một người suốt đoạn hay không. | Xem chuỗi bằng tay nếu được phép. Nếu có thể nhầm người, đánh dấu chưa rõ. |
| Nguồn mẫu, phiên bản, quyền đọc | Giúp người thứ hai kiểm tra lại cùng dữ liệu. | T4-03 xác minh quyền truy cập hiện có. Dùng mã minh họa riêng khi chưa mở được nguồn. |

**Bảng nguồn cần điền ở BG03** · Dưới đây là trạng thái minh họa ban đầu. Thay bằng kết quả thực tế và liên kết kiểm chứng.

| Nguồn | Quyền đọc | Việc T4-03 xác minh ngày 2 |
| --- | --- | --- |
| BDD100K | Chưa xác minh | Mẫu video, thời gian, điều kiện giao thông và nhãn sự kiện có thể dùng. |
| CoVLA | Chưa xác minh | Dữ liệu mô tả, khung thời gian và trường liên quan đến hành vi Ego. |
| Waymo E2E | Chưa xác minh | Cách lấy đoạn, mốc tham chiếu, nguồn quan sát và thông tin Ego. |

**Hai lỗi T4-04 cần đưa vào phiếu**

- **Dương tính giả** · Một ảnh có người ngay sát vạch bị mô tả là “đang qua đường”. Kiểm tra thêm các mốc trước và sau, so với vạch. Nếu chỉ có một ảnh, giữ kết luận chưa rõ.
- **Âm tính giả** · Người bị xe che lúc bắt đầu bước xuống bị coi là đứng yên. Kiểm tra khoảng mất dấu và kênh bổ sung. Khi chưa nhìn thấy diễn biến, giữ kết luận chưa rõ.

<a id="chot-ngay" name="chot-ngay"></a>

## Ví dụ báo cáo cuối ngày · T4-04

**Tình huống minh họa** · Giả sử nhóm có đủ bốn tài liệu, ba lần giao đầu đã được xác nhận và còn đợi phản hồi về phiếu cuối. Chỉ dùng các trạng thái dưới đây khi có minh chứng thực tế.

| Mục | Giá trị ví dụ | Minh chứng hoặc việc kế tiếp |
| --- | --- | --- |
| CV01–CV04 | Hoàn thành | Có hai mô tả, năm truy vấn, bảng ba nguồn kèm mẫu kết quả và phiếu phạm vi. |
| BG01–BG03 | Hoàn thành | T4-04 đã kiểm tra tài liệu của ba thành viên và ghi xác nhận. |
| BG04 | Chờ xác nhận | T4-04 đã chuyển phiếu cho nhóm, đang chờ một thành viên phản hồi. |
| Chốt ngày · H7 | Đã rà hai chức năng trên A/B/D giả lập, 4/4 việc và 3/4 mốc có xác nhận hoàn thành. | Gắn minh chứng và ghi thông tin chưa đủ để kết luận về Ego. |
| Chốt ngày · I7 | T4-04 kiểm tra lại BG04 đầu ngày 2. T4-03 xác minh quyền dùng ba nguồn. | Nếu chưa có nguồn, tiếp tục thảo luận quy tắc trên dữ liệu giả lập. |

**Mẫu phát biểu trong 30 giây**

> Hôm nay nhóm dùng cùng một ví dụ để tập mô tả và tìm cảnh. Trong A có người bước lên vạch, B có người đứng tại mép vỉa hè, D bị che. Q1 ưu tiên A và Q4 ưu tiên B. Chúng ta chưa biết xe Ego đã giảm tốc hay chưa. Ngày mai nhóm sẽ đối chiếu ba nguồn, viết quy tắc sự kiện, khảo sát mô hình và thống nhất bộ nhãn.

Chọn G7 theo thực tế cuộc họp. Nếu đã chốt nội dung nhưng còn mốc chờ xác nhận, giữ nguyên trạng thái thật của mốc đó. Nếu chưa thống nhất nội dung chính, giữ “Chưa chốt”.

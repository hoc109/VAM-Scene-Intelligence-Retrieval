# 03 · Bộ nhãn sự kiện và quy tắc gán thử

## Đối chiếu nhãn với schema 0.4 và lô 15 mẫu

Mã E trong bảng chỉ sự kiện, khác mã câu E trong bộ đánh giá Chương 10. Cột cuối mô tả giới hạn nguồn, chưa phải kết quả xác nhận nhãn thật.

| Mã | Giá trị 0.4 | Căn cứ hiện có và điều còn thiếu |
|---|---|---|
| E01 | standing_by_crosswalk | A/B đã thử. Cần vị trí vạch và độ phủ liên tục của cùng người. |
| E02 | crossing_on_crosswalk | A và S-N đã thử. BDD có ID, còn phải kiểm hướng bước và vạch. |
| E03 | reached_opposite_curb | A kết thúc khi người vẫn trên vạch. Cần thấy lề đích. |
| E04 | cut_in | S-C đã thử. Kiểm đúng xe máy và quan hệ cuts_in_front_of với Ego trên ứng viên W02. |
| E05 | stop | S-C minh họa ô tô dừng. Cần thấy chuyển từ chạy sang dừng. |
| E06 | turns_green | Đặt trong traffic_control, gắn đúng hướng đích. C03 chỉ có dấu hiệu đổi từ trong caption. |
| E07 | decelerating | S-C có tín hiệu tốc độ giả lập. Lô thật thiếu cặp thời gian cần thiết cho Q9. |
| E08 | resume_motion | Cần vận tốc sau dừng và đúng tín hiệu áp dụng. |
| E09 | fall_from_vehicle | W04 chỉ gợi ý vật thể. Cần xác định xe nguồn, vật và mốc tách. |
| E10 | avoid_object | Cần xác minh cùng vật E09 và quỹ đạo tránh. Chưa chứng minh từ ảnh rời. |

**Q11 cần nối hai vai khác nhau.** Với E09, actor_id là mã vật, target_id là xe nguồn. Với E10, actor_id là xe tránh và target_id là vật. Chỉ giữ Q11 khi đúng xe tải, xe máy, cùng mã vật và lần rơi kết thúc trước hoặc đúng lúc thao tác tránh bắt đầu. Thử với hai vật khác nhau và khoảng chồng lấn đều không trả kết quả. Minh chứng là ví dụ tự dựng, chưa gán Q11 cho W04.

Khi hành động thuộc Ego, ghi tại observation.ego cho các trạng thái được hỗ trợ. Chủ thể khác ghi tại event_intervals. Trường hợp thiếu vai hoặc không nối được ID, giữ phán xét unknown. [Phép thử theo mốc](../T4-03/evidence.py).

[Điều phối](README.md) · [Phân loại cảnh](01-taxonomy.md) · [Schema](02-schema.md) · [Truy vấn](04-truy-van.md)

**T4-01** viết quy tắc từ bằng chứng. **T4-04** quản lý mã, giải quyết bất đồng và duyệt thay đổi. **T4-03** xác nhận tín hiệu có sẵn. Mười nhãn dưới đây là bản khởi đầu cho ngày 2–5. Nhóm chỉ cần gán thử những nhãn có bằng chứng, các nhãn khác giữ ở trạng thái cần tìm mẫu.

## Quy tắc dùng chung

1. Chọn nguồn, mã cảnh, chủ thể và cửa sổ quan sát trước khi quyết định nhãn. Dùng cùng đồng hồ cho hình ảnh và tín hiệu xe. Nếu chưa thể đồng bộ thì ghi rõ phần chưa chấm được.
2. Xem trước, trong và sau diễn biến. Mỗi lần xảy ra có một `event_id` riêng. Mã loại `label` có thể lặp lại ở nhiều người hoặc nhiều lần. Một trạng thái kéo dài cũng được lưu bằng một khoảng.
3. Dùng khoảng `[start_us, end_us)` tương đối từ đầu cảnh. Mốc đầu là lúc đầu tiên đủ căn cứ. Mốc cuối là lúc thoát khỏi trạng thái hoặc hết phần quan sát. Ghi cờ cắt trái, cắt phải nếu không thấy ranh giới thật. Với thay đổi ngắn, giữ hai mốc kẹp chuyển tiếp và ghi độ phân giải thay vì đoán thời điểm chính xác.
4. Khi bị che, dừng phần đã xác nhận, ghi khoảng thiếu trong `gaps`. Khi thấy lại, chỉ nối nếu có căn cứ cùng danh tính và tính liên tục. Không gán hành động vào khoảng trống chỉ vì nó có vẻ hợp lý.
5. Mỗi trường hợp chưa đủ căn cứ có lý do và cách xác minh. Chỉ ghi sự kiện quan sát được vào danh sách `events`. Phần phủ định và chưa thể kết luận cho một truy vấn nằm trong phiếu chấm riêng.

## Danh mục nhãn 0.1

| Mã `label` · tên song ngữ (`vi` / `en`) | Chủ thể và điều kiện bắt đầu | Kết thúc và căn cứ cần giữ | Phản ví dụ hoặc trường hợp chưa rõ |
| --- | --- | --- | --- |
| E01 · Đứng cạnh vạch / *Standing by crosswalk* | Người ở mép vỉa hè, sát đầu vạch, vị trí ổn định qua các mốc. | Tới khi rời vị trí, mất dấu hoặc hết đoạn. So với mốc cố định trên đường. | Đi dọc vỉa hè. Một ảnh chỉ cho biết vị trí. Chưa suy ra ý định chờ. |
| E02 · Đang qua đường trên vạch / *Crossing on crosswalk* | Cùng người từ mép bước vào vùng vạch rồi di chuyển sang phía bên kia. Ghi từ lần đầu thấy trên vạch khi đã xác nhận diễn biến. | Khi rời vạch, dừng hẳn, bị che hoặc hết đoạn. Lưu mốc trước và trong lúc qua. | Chỉ đứng trên sọc trắng. Nếu bắt đầu giữa hành động, ghi biên thiếu và xem quy tắc của câu hỏi. |
| E03 · Tới lề đối diện / *Reaching opposite curb* | Theo được cùng người đi từ vùng vạch lên lề bên kia. | Kết thúc tại cuối khoảng xác nhận chuyển tiếp, giữ khung cuối trên đường và khung đầu trên lề. | Vẫn đang ở trên vạch lúc video kết thúc. Không tự hoàn thành phần còn lại. |
| E04 · Xe chuyển làn vào trước Ego / *Cut-in ahead of Ego* | Xe ban đầu ở làn khác, tiến qua ranh giới vào làn Ego ở phía trước. | Tới lúc xe vào ổn định hoặc mất quan sát. Ghi làn, vị trí tương đối và mã Ego. | Xe đã đi trước từ đầu, hoặc chính Ego đổi làn. Thiếu ranh giới, cần thêm góc nhìn. |
| E05 · Xe chuyển sang dừng / *Coming to a stop* | Xe đang di chuyển rồi đi vào trạng thái đứng yên theo tiêu chí đã thống nhất. | Đến lúc đi tiếp hoặc hết quan sát. Kiểm tra chuyển động so với nền đường, hoặc tốc độ nếu là Ego. | Một ảnh có đèn phanh. Xe vẫn bò chậm. Tách trạng thái đèn đường khỏi hành động xe. |
| E06 · Đèn chuyển xanh / *Light turning green* | Cùng cụm đèn của hướng xét có trạng thái trước khác xanh và chuyển sang xanh. | Giữ khoảng chuyển tiếp từ quan sát cuối trước đổi tới quan sát đầu sau đổi, kèm mã hướng. | Đèn khác hướng chuyển xanh hoặc chỉ thấy một khung xanh. |
| E07 · Giảm tốc / *Decelerating* | Độ lớn vận tốc chủ thể giảm theo chuỗi đã đồng bộ, vượt mức nhiễu đã chọn. | Tới khi tốc độ ổn định, tăng hoặc mất tín hiệu. Ghi giá trị đầu, cuối, đơn vị và nguồn. | Một giá trị tốc độ, lời khuyên giảm tốc hay tín hiệu phanh riêng lẻ chưa đủ. |
| E08 · Xe bắt đầu đi tiếp / *Resuming motion from stop* | Cùng xe từ trạng thái đứng yên chuyển sang di chuyển. | Giữ khoảng chuyển từ đứng yên tới xác nhận xe chạy, kèm căn cứ E05 hoặc quan sát đã dừng từ trước. | Xe đang đi chậm rồi tăng tốc. Chưa chứng minh có dừng. |
| E09 · Vật rơi từ xe xuống làn / *Object falling onto lane* | Vật tách khỏi xe nguồn và di chuyển xuống phần đường. | Khi thấy vật chạm mặt đường hoặc mất dấu. Muốn kết luận rơi xuống làn phải xác nhận cả vị trí đến. | Thấy vật đã nằm trên đường, thiếu mốc tách khỏi xe. |
| E10 · Xe đi vòng qua vật / *Swerving around obstacle* | Xe thay đổi đường đi bên cạnh vật và tiếp tục đi qua vị trí vật. | Tới khi vượt qua vật. Ghi quỹ đạo tương đối, mã xe và mã vật. | Hai xe ở hai làn khác nhau hoặc xe đổi hướng ở xa vật. Tránh gán ý định cho người lái. |

Đối với E05, E07 và E08, đến ngày 6 ghi nguồn tốc độ, đơn vị, sai số, độ dài khoảng và ngưỡng thử phù hợp với tín hiệu. Với E04, ghi cách xác định vị trí xe so với ranh giới làn. Khi thiếu điều kiện, chỉ mô tả dấu hiệu nhìn thấy và đánh dấu cần kiểm tra. Không có một ngưỡng vật lý mặc định cho cả ba nguồn.

## Bài tập kiểm tra quy tắc

Dùng [phiếu ba giây](../Ngay-01/Phieu-bai-toan.md#bang-chung). Đây là diễn biến giả định liên tục. Ba mốc tóm tắt không cho phép suy rộng sang video thật lấy mẫu thưa.

| Mẫu | Cách mã hóa dự kiến | Câu hỏi để người duyệt thử bác bỏ |
| --- | --- | --- |
| A · P01 | E01 trong [0,1), tiếp theo E02 trong [1,3), cắt phải. | Có bằng chứng E03 không? Người vẫn trên vạch khi hết đoạn. |
| B · P02 | E01 trong [0,3), kết thúc quan sát khi người còn đứng. | Nếu chỉ nhìn giây đầu, có phân biệt A với B được không? |
| D · P03 | Chỉ biết người ở mép lúc đầu. Ghi mất quan sát [1,3), chưa xác nhận E02. | Có căn cứ để kết luận người đứng cả đoạn không? |
| Hai người · giả định bổ sung | Một người E01 suốt đoạn, người kia E02 ở một phần đoạn, tách mã người. | Hai câu hỏi tưởng đối lập có thể cùng khớp một cảnh nếu xét hai người khác nhau không? |

<a id="ban-02"></a>

## Bản làm việc 0.2 · CV05, CV17, CV21

Giữ định nghĩa nền 0.1 ở trên, bổ sung giới hạn dưới đây. [Mốc và phản ví dụ](../T4-01.md#cv05) dựa trên kịch bản, chưa xác nhận trên dữ liệu thật.

| Mã | Bổ sung khi xét biên và chủ thể | Tình trạng |
| --- | --- | --- |
| E01, E02 | Đứng suốt đoạn cần độ phủ liên tục của cùng người. Xác nhận tiến qua rồi mới gán E02 từ mốc bước đầu. Nếu bị che, kết thúc phần có chứng cứ và lưu khoảng trống. | Đã thử A/B và D bị che |
| E03 | Ghi mốc đặt chân lên lề đích. Bị cắt khi còn trên vạch thì chưa thấy hoàn tất trong đoạn. | A/B chỉ có đối chứng âm, thiếu ca dương |
| E04 | Lưu làn đi, làn đến, xe đích và kiểm việc Ego giữ làn. | [Đã thử trên giấy](../T4-01.md#cv17), thiếu chuỗi thật |
| E05, E07, E08 | Kiểm trạng thái xe trước và sau chuyển tiếp. Không gán tốc độ Ego cho xe trước. | E07 có [dữ liệu tốc độ giả lập](../Team4_Research_and_Technical_Design.md#ch09), E05/E08 chờ chuỗi |
| E06 | Cùng cụm, hướng áp dụng và mốc trước, sau. | Chờ mẫu có đổi pha |
| E09, E10 | Ghép `subject_id` vật của E09 với mã vật được xe tránh trong E10. Tách xe nguồn và xe đi vòng. | Chờ mẫu Q11, chưa suy tần suất |

**Quy tắc thử tín hiệu.** Với S-C giả lập, lấy kênh `sim-speed-01` lý tưởng, bước 1 s, không giả thiết nhiễu. Trong [2,4) s lấy cả mốc biên đo, tốc độ 8 → 6 → 4 m/s giảm từng bước, tổng giảm 4 m/s đạt ngưỡng thử 1 m/s của thiết kế. Tín hiệu bắt đầu giảm cùng lúc người bước nên chưa thỏa Q9. Mốc 4 s là biên đo, không phải khung phát lại.

Để thử E05/E08 trên giấy, dùng riêng chuỗi lý tưởng 2 → 0 → 0 → 2 m/s ở giây 0, 1, 2, 3. Quy ước thử là 0 m/s đúng hai mốc liên tiếp cách nhau 1 s để xác nhận dừng từ giây 1. Bắt đầu đi lại nằm giữa mốc 2 và 3, chưa xác định chính xác hơn. Chuỗi 2 → 0,2 → 0,2 → 2 không đủ theo quy ước này. Chưa áp dụng các ngưỡng đó cho cảm biến. Với CoVLA lấy `vEgo`, với Waymo E2E đối chiếu trạng thái quá khứ. T4-03 kiểm đơn vị, lệch đồng hồ và nhiễu ở tuần 3. T4-01 cùng T4-04 chốt ngưỡng đứng, ngưỡng chạy và số mốc ổn định theo từng nguồn trên tập phát triển. Nếu thiếu tín hiệu hoặc không biết sai số thì ghi chưa rõ.

## Quy trình duyệt

- **BG05–BG07** · T4-01 thử E01 và E02, T4-04 kiểm tra cách ghi mất dấu. T4-03 chỉ ra trường nguồn cho ít nhất một nhãn ngoài ví dụ đi bộ.
- **BG13–BG14** · Hai người chấm riêng, lưu bất đồng theo chủ thể, vị trí, biên, mức quan sát hoặc nghĩa nhãn. Giữ hai phiếu gốc.
- **BG15–BG17** · Sửa từng mục, ghi bản cũ, bản mới, lý do, câu và bản ghi cần kiểm tra lại. T4-02 thử diễn đạt lại nhãn bằng cả câu tiếng Việt và tiếng Anh tự nhiên.
- **BG33 và BG36** · Công bố danh mục theo trạng thái *đã thử trên mẫu*, *chỉ mới định nghĩa*, *chờ nguồn*. Duyệt khi mỗi mã có định nghĩa, chủ thể, biên, dấu hiệu, phản ví dụ và cách hồi cứu minh chứng. Số mã có thể thay đổi theo kết quả chấm.

# Mẫu A/B ngày 1 · Nhóm 4

**Dữ liệu giả lập do Nhóm 4 tạo để thử CV01 và CV02 trong khi chờ Nhóm 5.** Hai chuỗi dùng cùng một góc nhìn cố định. Mỗi cột cách nhau một giây. Chọn ảnh để xem kích thước gốc.

| Đoạn | 0 giây · f00 | 1 giây · f01 | 2 giây · f02 | 3 giây · f03 |
| --- | --- | --- | --- | --- |
| **A** | ![A, người ở mép đường](frames/001_00.png) | ![A, bước vào vạch](frames/001_01.png) | ![A, ở giữa vùng vạch](frames/001_02.png) | ![A, tiến về phía bên kia](frames/001_03.png) |
| **B** | ![B, người ở mép đường](frames/002_00.png) | ![B, vẫn trên vỉa hè](frames/002_01.png) | ![B, vẫn bên đầu vạch](frames/002_02.png) | ![B, vị trí chân không đổi](frames/002_03.png) |

## CV01 · Quan sát theo thời gian

1. Chỉ xem cột đầu. Hai khung giống nhau nên chưa có căn cứ để biết người nào sẽ bước xuống đường.
2. So sánh vị trí chân với mép vỉa hè và vạch trắng từ trái sang phải. Ở A, lần đầu thấy người trong vùng vạch là `f01`. Người đã rời vỉa hè trong khoảng sau 0 giây đến hết giây thứ nhất. Chưa xác định được thời điểm chính xác hay lúc qua đường xong.
3. Ở B, người vẫn ở cạnh vạch tại cả bốn mốc. Có thể mô tả là đứng chờ trong chuỗi minh họa. Không suy ra lý do họ đứng chờ.

## CV02 · Chạy thử năm câu

Từ thư mục gốc của repo, chạy lệnh sau với Python và scikit-learn. Ví dụ đã thử với Python 3.10 và scikit-learn 1.7.2. Nếu thiếu thư viện, cài bằng `python -m pip install scikit-learn` trong môi trường Python của dự án.

```powershell
python "Scene Intelligence & Retrieval/T4-02/Day01/run_demo.py"
```

Chương trình đọc [hai đoạn](segments.json) và [năm câu](../../T4-02/Day01/queries.json), kiểm tra đường dẫn khung, sau đó tính TF-IDF từ văn bản. Đối chiếu với [bảng kết quả hai lượt](../../T4-02/Day01/research_notes.md). Ảnh minh họa để người đọc kiểm tra chuyển động. Thuật toán chỉ nhận nội dung `query` và `caption`, không đọc điểm ảnh hay các trường phân tích truy vấn.

## Nguồn và giới hạn

- Nhóm 4 dựng hình bằng đồ họa vector, xuất 8 ảnh PNG 640 × 360 và soạn mô tả bằng tay. Hai cảnh có mã riêng `t4_sim_001` và `t4_sim_002`. Các mốc đứng yên có thể dùng lại cùng hình.
- `dataset_version = t4-day01-synthetic-v1`, `is_synthetic = true`. `SIM_FIXED` là góc nhìn minh họa. Không có dữ liệu camera thực, LiDAR, tư thế xe hoặc hiệu chuẩn. Gói này độc lập với v0.1 và v0.2 của Nhóm 5.
- `path` tính từ thư mục chứa `segments.json`. Khóa tra khung gồm `dataset_version`, `scene_id`, `frame_id`. Trong mỗi cảnh, `timestamp_us` tính bằng micro giây từ đầu cảnh. Khoảng `[0, 4000000)` là cửa sổ lấy mẫu, không phải biên sự kiện đã chấm. Dùng `f02` làm khung đại diện minh họa.
- Chỉ thử đọc dữ liệu, quan sát và tính điểm. Giữ riêng đáp án chấm độc lập. Khi có nguồn thật, dùng mã nguồn, mốc thời gian và đường dẫn của Nhóm 5 trong bộ riêng, rồi đối chiếu lại [yêu cầu chọn mẫu](../../T4-01/Day01/README.md). Không đổi cờ của bộ này thành dữ liệu thật.

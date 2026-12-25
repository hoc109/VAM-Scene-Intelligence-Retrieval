# Team 4 · Implementation Plan

[Hướng dẫn tái hiện và kết quả kiểm thử](../../../poc/README.md) · [Sơ đồ kiến trúc](../../team4-architecture.svg)

**Goal** — Chạy sáu tầng trên CPU, tách đầu ra tương lai và đo hai PoC theo D3.

**Architecture** — D1 cung cấp từ điển và bằng chứng. Sự kiện, nhóm cảnh, lời khuyên và chỉ mục dùng cùng quan sát. Chấm sau khi lấy kết quả.

**Tech Stack** — Python 3.10, jsonschema, scikit-learn. Tùy chọn ONNX CLIP.

**Spec** — [Thiết kế §8–13](../../../Scene%20Intelligence%20%26%20Retrieval/Team4_Research_and_Technical_Design.md#ch12)

## Global Constraints

D1 0.4, thời gian µs, giữ năm khối JSON. Tách dữ liệu giả lập, đáp án, khuyến nghị và quyền sử dụng. Không cần GPU hay dịch vụ ngoài để chạy mặc định.

## Review Focus

- [x] Không nối sự kiện mất dấu hoặc khác người.
- [x] Không gán hiếm nếu thiếu tập tham chiếu, không đếm lặp quan hệ.
- [x] Không đưa khuyến nghị vào chỉ mục, giữ phủ định khi đổi cách hỏi.
- [x] Không để hai camera cùng cảnh lọt qua hai tập.
- [x] Mẫu số rỗng trả null, trả thiếu vẫn chia K. Phiếu chưa chấm không tạo điểm độc lập.

### 1. Tầng 02–03

- [x] Viết và chạy `tests/test_pipeline.py` với `python -B -m unittest discover -s tests -p test_pipeline.py`. Xác nhận thiếu phân loại và gợi ý khi xóa đề xuất.
- [x] Dùng `poc/events.py` trích thứ tự và `poc/scenarios.py` phân loại, tích hợp vào `poc/describe.py`, `poc/gate.py`, `poc/search.py`. Kiểm tra D08 đổi cách hỏi, D10 thiếu tốc độ.
- [x] Chạy lại bộ thử, kiểm thay đổi.

### 2. Tầng 04–05

- [x] Thử tách sai cảnh gốc, vector sai chiều và kết quả trái bằng chứng trong `tests/test_pipeline.py`.
- [x] Thêm bản kê có phiên bản ở `poc/storage.py`, luồng ảnh CLIP cục bộ và gộp hạng trong `poc/visual.py`, `poc/search.py`. Giữ TF-IDF mặc định.
- [x] Chạy lại bộ thử và thử ảnh Day 1 riêng, không gán ảnh cho kịch bản khác.

### 3. Tầng 06 và đầu ra 07

- [x] Kiểm thử `evaluate` thiếu phiếu, kết quả sai và thiếu K.
- [x] Dùng `poc/evaluation.py`, đáp án riêng và `poc/__main__.py` để xuất phiếu, báo cáo năm chỉ số, ca đối chứng và bản kê. Dùng quy tắc §11.
- [x] Cập nhật README, §12–13, lịch và hồ sơ T4-03. Chạy toàn bộ unittest, tự kiểm T4-04, kiểm lại CLI, sơ đồ và git diff.

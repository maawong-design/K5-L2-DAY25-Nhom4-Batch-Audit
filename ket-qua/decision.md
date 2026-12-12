# Quyết định cho 6 lô · Nhóm 04

Seed QC: `random.seed("04")` · 60 mẫu (lo1 11, lo2 9, lo3 12, lo4 8, lo5 12, lo6 8) · QC ngoại tuyến bằng ảnh camera chiếu từ calibration + crop point cloud; đối chiếu metric của `src/batch_checks.py`. Reviewer P1 (Codex hỗ trợ). Chưa mở trực tiếp 60 annotation trong giao diện CVAT; các ca mơ hồ được giữ thận trọng.

| Lô | Quyết định | Lỗi cả lô sau sửa | Lỗi `chinh` trong mẫu | Lỗi `nang` | Nguyên nhân gốc | Số liệu và lý do |
|---|---|---|---:|---:|---|---|
| lo1 | Release | L-Z; L-YAW; L-XY | 3 | 3 | model | E2 6/11 mẫu; `batch_report_sau_sua` còn L-Z. Lo6 cũng có đáy cao cùng kiểu, ghi nhận là lỗi model dùng chung theo luật README; đã xóa 2 Cyclist giả ở `lo1_fixed.json`. |
| lo2 | Release | L-XY | 1 | 1 | — | QC 9 mẫu: 2 lỗi mức chính/nặng, 4 cờ E3 nhẹ và không lặp cùng chiều đủ mạnh; L-XY cũng xuất hiện rộng ở các lô khác, không dùng một mình để trả lô. |
| lo3 | Release | L-Z; L-YAW; L-XY | 2 | 0 | — | QC 12 mẫu: E2 2/12, không lặp quá ngưỡng; trung vị Pedestrian theo mốc toàn tập lệch nhưng so với nền cục bộ tại mẫu không cho cùng kết luận. |
| lo4 | Rework | L-Z; L-SIZE; L-YAW; L-XY | 2 | 6 | model | Cả 8/8 Car trong QC tiếp tục ngoài Bảng 4.3; 5/8 lỗi E3 mức chính/nặng. Bản thử +15% chưa được xác minh biên bằng ảnh nên giữ nguyên tệp gốc và trả về sửa. |
| lo5 | Hold | L-SIZE; L-YAW; L-XY | 2 | 0 | model | L-SIZE tập trung Pedestrian (10 box đủ điều kiện trong batch); QC chỉ có 1 Pedestrian, chưa đủ xác minh lỗi class này. Giữ Hold để kiểm thêm thay vì kết luận theo mẫu lệch class. |
| lo6 | Release | L-Z; L-SIZE; L-YAW; L-XY | 3 | 3 | model | E2 5/8 mẫu và batch còn L-Z; cùng kiểu lệch đáy đã thấy ở lo1, đồng thời L-SIZE Pedestrian xuất hiện ở lo5. Ghi nhận lỗi model dùng chung, không trả riêng lô. |

Luật áp dụng: Hold khi cảnh báo chỉ dựa vào một nhóm nhỏ/thiếu bằng chứng; Rework khi một lỗi cùng class lặp lại rõ sau sửa; Release nếu lỗi còn lại là lỗi chung của model và đã được ghi trong báo cáo model, hoặc chỉ còn lỗi lẻ. Không dùng E7 một mình: tâm điểm LiDAR thường lệch do vật chỉ phản xạ một phần bề mặt.

Giới hạn: Ảnh chiếu/crop là QC ngoại tuyến, không thay thế thao tác mở box 3D và xác nhận lưu annotation trên CVAT. Trước khi khóa/nộp, P4 cần rà trực tiếp các mẫu, nhất là E2 ở lo1/lo6, E3 ở lo4 và nhóm Pedestrian lo5. Không có dữ liệu Coach công bố đáp án hoặc phản biện trong repo; chưa tạo `verdict_revised.json`.

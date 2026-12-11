
# Báo cáo nhóm · Day 25

- Mã nhóm và level
- Phân công trong [TEAM.md](../../TEAM.md)
- Bảng 6 batch: chẩn đoán ban đầu, phép sửa giữ lại, kết quả QC, quyết định
- Dẫn chứng trong [thư mục bài nộp](../../ket-qua/)
- Kết luận sau phản biện và điều nhóm bỏ sót

## Đóng góp P3 · T1, T4, T5 và T6

- T1 chạy lại PointPillars trên `s01f44` từ Data-VF: 42 giữ, 1 sửa, 0 xóa, 1 thêm; công 1,5 so với 44 đơn vị vẽ mới. Phép đo công sửa dùng snapshot Day 24 vòng 1 làm mốc. Hai phép đối chiếu v1 chờ CSV Coach chỉ định. [Số liệu và ví dụ](../../ket-qua/prelabel_report.md)
- T4 đọc lo5, đo lo3/lo4 và lập danh sách xác minh lo1/lo2. LiDAR ở lo5 cho 7/10 Pedestrian cờ E2. Thử lo3 xoay Cyclist 180° cho tín hiệu >135° giảm 7/17 → 3/17; giữ bản gốc chờ xác nhận hướng. Ở lo4, tăng kích thước Car 15% cho 61/135 box vào Bảng 4.3. Cờ L-SIZE mất; E3 của P2 135 → 74, E2 cùng mốc nền giữ 36/128 và E7 120/126 → 128/132. Bản thử chưa được chốt làm tệp cuối. [Nhật ký mở](../../ket-qua/audit_log.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv)
- T5 có bảng 6 lô theo class và khoảng cách, đối chiếu khớp 1.689 cờ trên 956 box với script P2; TK-1 lo4 kích thước, TK-2 lo6 đáy cao và TK-3 lo5 E2 Pedestrian đều có frame/box để kiểm. [Báo cáo và các phiếu lỗi](../../ket-qua/model_defect_report.md)
- T6 cần nhóm đối chiếu nguyên nhân gốc của từng Hold/Rework từ kết quả sau sửa. Trên nhánh P3 chưa có QC đã xem hay quyết định của nhóm để kiểm. P3 chưa có lượt mở CVAT được ghi nhận. Bằng chứng hiện có để phản biện là số đo trước/sau và giới hạn của so sánh yaw với Car gần.

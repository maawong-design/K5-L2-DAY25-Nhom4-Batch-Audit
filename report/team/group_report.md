
# Báo cáo nhóm · Day 25

- Mã nhóm và level
- Phân công trong [TEAM.md](../../TEAM.md)
- Bảng 6 batch: chẩn đoán ban đầu, phép sửa giữ lại, kết quả QC, quyết định
- Dẫn chứng trong [thư mục bài nộp](../../ket-qua/)
- Kết luận sau phản biện và điều nhóm bỏ sót

## Đóng góp P3 · T1, T4, T5 và T6

- T1 chạy lại PointPillars trên `s01f44` từ Data-VF: 42 giữ, 1 sửa, 0 xóa, 1 thêm; công 1,5 so với 44 đơn vị vẽ mới. Phép đo công sửa dùng snapshot Day 24 vòng 1 làm mốc. Hai phép đối chiếu v1 chờ CSV Coach chỉ định. [Số liệu và ví dụ](../../ket-qua/prelabel_report.md)
- T4 đọc lo5, đo lo3/lo4 và lập danh sách xác minh lo1/lo2. LiDAR ở lo5 cho 7/10 Pedestrian cờ E2. Thử lo3 xoay Cyclist 180° cho tín hiệu >135° giảm 7/17 → 3/17; giữ bản gốc chờ xác nhận hướng. Ở lo4, tăng kích thước Car 15% cho 61/135 box vào Bảng 4.3. Cờ L-SIZE mất; E3 của P2 135 → 74, E2 cùng mốc nền giữ 36/128 và E7 120/126 → 128/132. P3 giữ bản gốc tại thời điểm bàn giao và giữ bản thử làm đối chứng. [Nhật ký mở](../../ket-qua/audit_log.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv)
- T5 có bảng 6 lô theo class và khoảng cách, đối chiếu khớp 1.689 cờ trên 956 box với script P2; TK-1 lo4 kích thước, TK-2 lo6 đáy cao và TK-3 lo5 E2 Pedestrian đều có frame/box để kiểm. [Báo cáo và các phiếu lỗi](../../ket-qua/model_defect_report.md)
- T6 cần nhóm đối chiếu nguyên nhân gốc của từng Hold/Rework từ kết quả sau sửa. Trên nhánh P3 chưa có QC đã xem hay quyết định của nhóm để kiểm. P3 chưa có lượt mở CVAT được ghi nhận. Phần P3 đã chuẩn bị hai câu hỏi phản biện có số liệu trước/sau trong [phiếu cá nhân](2A202603347_HoangQuangTruong.md).

## Đầu vào cần nhóm xác nhận cho P3

| Chặng | Đã chuẩn bị | Đầu vào còn chờ |
|---|---|---|
| T1 | Job CVAT dự thảo `s01f44` có 43 pre-label; phép đo lịch sử và danh sách `pp_id` 0–9 | Coach/P1 xác nhận frame và CSV nhãn Day 24 v1; cần CSV xuất sau lượt rà T1. |
| T4 · lo3–lo4 | Nhật ký API/LiDAR, các box và phiên bản CVAT để đối chiếu | Người giữ task xác nhận hướng Cyclist lo3 và biên, đỉnh, đáy Car lo4 qua CVAT. P3 giữ bản gốc hiện tại cho hai lô. |
| T4 · lo1–lo2 | P3 đã đối chiếu 4 ID trên bản gốc với nhật ký P2. Lo1: P2 báo 2 cuboid Cyclist nằm trên cây. Lo2: P2 báo chỉnh `s01f44:p27` và xóa `s05f28:p16` trên CVAT. | Lo1 chờ quyết định giữ/xóa 2 cuboid. Lo2 chờ bản xuất sau sửa có hình học `p27` và trạng thái xóa `p16`. P3 chưa xác minh bản cuối. P2 chạy lại `batch_report_sau_sua.json` sau khi nhóm chốt tệp sáu lô. |
| T6 · QC và quyết định | Đã nêu giới hạn của cờ yaw, footprint và trọng tâm điểm | P1/P4 đưa QC và `diagnosis.json` để P3 kiểm bằng chứng sau sửa, `final_file` và `root_cause` của Hold/Rework. |
| T7–T8 · Phản biện | Số liệu, hai câu hỏi và kết luận P3 trước phản biện đã có | Kết luận Coach/nhóm để ghi ý giữ hoặc đổi quyết định sau phản biện. |

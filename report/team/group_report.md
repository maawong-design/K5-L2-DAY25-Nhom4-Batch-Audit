# Báo cáo nhóm · Day 25 · Nhóm 04 · L2

## Kết quả

Nhóm đã chạy bộ kiểm tra trên 6 lô, sửa và xuất lại lo1/lo2, rồi lấy mẫu QC seed `04` đủ 60 box (tối thiểu 8 mỗi lô). Dữ liệu dựa trên `batch_report.json`, `batch_report_sau_sua.json`, log audit/fix, snapshot CVAT, ảnh camera chiếu calibration và LiDAR.

| Lô | QC | Kết luận |
|---|---:|---|
| lo1 | 11 | Release; L-Z lặp cùng kiểu ở lo6, theo dõi như lỗi model chung. Đã xóa 2 Cyclist giả được P2 xác nhận trên cây. |
| lo2 | 9 | Release; lỗi kích thước lẻ, chưa đủ chứng cứ cho lỗi lô; L-XY cần thận trọng vì E7 dễ báo nhầm. |
| lo3 | 12 | Release; giữ hướng Cyclist gốc vì so với Car gần không xác nhận hướng đầu/đuôi. |
| lo4 | 8 | Rework; Car bị thiếu kích thước ở cả 8 mẫu. Bản thử +15% chưa đủ bằng chứng để dùng làm bản cuối. |
| lo5 | 12 | Hold; cảnh báo size tập trung Pedestrian nhưng mẫu chỉ có 1 Pedestrian. |
| lo6 | 8 | Release; lỗi base cao tương tự lo1 và có size Pedestrian tương tự lo5, ghi nhận lỗi model chung. |

## Quy trình và bằng chứng

- T1 chạy PointPillars trên `s01f44`: 43 box được ghép với pre-label lịch sử; snapshot Day 24 vòng 1 cho phép đo 42 giữ, 1 sửa, 0 xóa, 1 thêm, công sửa 1,5 so với 44 đơn vị vẽ mới. Đây là đối chiếu lịch sử dự thảo; phép so chính thức với CSV v1/job T1 Coach chỉ định vẫn thiếu đầu vào.
- Kế hoạch T2 dùng ngưỡng đã đăng ký trước: median base ±0,25 m, E2 ±0,30 m, E3 theo Bảng 4.3, E7 >0,30 m và H4 so yaw Cyclist/Car gần. E7 được xem là tín hiệu chọn box, không phải xác nhận lỗi.
- T4 xóa `s03f49:p18` và `s03f21:p19` khỏi lo1; cập nhật `lo2_fixed.json` theo snapshot P2. CVAT local có 6 task `D25-04-lo1` … `D25-04-lo6`; task lo1/lo2 nạp bản fixed. Export qua API có số box và hình học khớp JSON nguồn.
- Nhật ký ghi 4 lượt mở trong ngân sách 40; sửa/verify T4 và QC T6 không cộng lẫn nhau. Fix log giữ riêng hai lần sửa lo1 và lịch sử thận trọng của lo3/lo4.
- QC được tổng hợp trong `ket-qua/qc.csv`; các cờ E2/E3 dựa trên LiDAR và Bảng 4.3. Camera được chiếu từ calibration bằng script cục bộ. Đây là QC hỗ trợ ngoại tuyến, chưa thay cho việc P4 mở trực tiếp mọi annotation 3D trong giao diện CVAT.

## Đối chiếu P3 sau bàn giao

- P3 đã xác minh tệp cuối `lo1–lo2` và chạy lại batch trên đúng tệp của main. Lo1 xóa 2 box, lo2 xóa 1 box. Chỉ số mới của `lo2:s01f44:p27` khớp bản gốc làm tròn hai chữ số. [Nhật ký audit](../../ket-qua/audit_log.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv)
- Bàn giao P4 xác minh vòng 3 trên **bản gốc lo3 và lo4**. Hai biến đổi thử được giữ làm đối chứng. Lo3 ưu tiên chiếu camera `s03f14:p25` và `s03f45:p3`. Lo4 ưu tiên xem biên và đáy `s05f09:p19` và `s02f06:p6`. [Chi tiết P3](../../ket-qua/model_defect_report.md)
- Nhật ký `day25-p4` ghi thêm 9 lượt mở đã xác nhận E6 ở lo5–lo6, ngoài 4 lượt P2 trên main. Khi tổng hợp ngân sách hiện có ít nhất 13 lượt thực tế. Tệp lo5 đã sửa nằm trên nhánh P4; lo6 còn chờ bản xuất. [TK-2 lo6](../../ket-qua/tickets/TK-2.md) · [TK-3 lo5](../../ket-qua/tickets/TK-3.md)

## Bài học và việc cần chốt

Nhóm ban đầu dễ đọc cờ E7 như lỗi định vị; so ảnh và LiDAR cho thấy nhiều box chỉ chứa một mặt xe nên trọng tâm điểm lệch. Ngược lại, kích thước Car lo4 thiếu nhất quán ở toàn bộ mẫu nên không thể bỏ qua theo vài box đẹp. Lỗi độ cao lo1/lo6 và size Pedestrian lo5/lo6 có dấu hiệu chung giữa lô, cần ghi ticket model thay vì đổ riêng cho một lô.

`decision.md` và `diagnosis.json` là quyết định ban đầu từ bằng chứng trong repo. Không có biên bản đáp án Coach hoặc phản biện T8, vì vậy chưa bịa verdict sửa. Trước khi tag `lock-d25`/`submit-d25`, P4 cần mở CVAT xác minh các mẫu, P1 cần chốt lại Hold lo5 sau khi bổ sung mẫu Pedestrian, và nhóm cần điền phần tự phản tư cá nhân.

## Tệp liên quan

- [Kế hoạch audit](../../ket-qua/audit_plan.md), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md), [chẩn đoán](../../ket-qua/diagnosis.json)
- [Báo cáo batch sau sửa](../../ket-qua/batch_report_sau_sua.json), [audit log](../../ket-qua/audit_log.csv), [fix log](../../ket-qua/fix_log.csv)

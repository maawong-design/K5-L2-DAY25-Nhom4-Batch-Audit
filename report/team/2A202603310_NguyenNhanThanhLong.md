# Báo cáo cá nhân · 2A202603310 · Nguyễn Nhân Thành Long · P4

## Phần việc

Vai trò được giao: task CVAT, QC, `qc.csv`, `decision.md` và slide. Nhóm đã tạo 6 task CVAT local `D25-04-lo1` … `D25-04-lo6`; lo1/lo2 dùng JSON fixed và các export API khớp số box/hình học. QC sample đã rút đủ 60 box, mỗi lô 8–12. Trong lượt hoàn thiện này Codex hỗ trợ P1 đối chiếu ngoại tuyến bằng crop LiDAR và ảnh camera chiếu calibration; file QC ghi rõ giới hạn, không giả nhận là đã mở mọi box bằng GUI.

## Exit ticket

1. Lỗi cả lô có cùng kiểu sai lệch lặp lại; lỗi box riêng không đủ để trả cả batch. Lo4 có L-SIZE Car, cả 8/8 mẫu ngoài Bảng 4.3.
2. Chỉ giữ sửa khi nhiều box ở nhiều frame cùng cải thiện và hình học khớp ảnh; lo4 scale 1,15 cải thiện median nhưng chưa xác nhận đường bao/đỉnh, vì vậy giữ bản gốc và chọn Rework.
3. Bảy box đủ điều kiện thì Hold; ghi `qc_shortfall` vào `diagnosis.json`, số thực vào `decision.md`, và không tự bù bằng box ngoài lô.

## Việc P4 cần chốt

Mở CVAT 3D để xác minh từng mẫu có dấu E2/E3, đặc biệt 8 Car lo4, các box base cao lo1/lo6 và Pedestrian lo5. Nếu kết quả GUI khác ảnh chiếu, cập nhật QC và chạy lại summary trước khi nhóm khóa bài.

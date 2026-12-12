# Báo cáo cá nhân · 2A202603310 · Nguyễn Nhân Thành Long · P4

## Phần việc

Vai trò được giao: task CVAT, QC, `qc.csv`, `decision.md` và slide. Nhóm đã tạo 6 task CVAT local `D25-04-lo1` … `D25-04-lo6`; lo1/lo2 dùng JSON fixed và các export API khớp số box/hình học. QC sample đã rút đủ 60 box, mỗi lô 8–12. Trong lượt hoàn thiện này Codex hỗ trợ P1 đối chiếu ngoại tuyến bằng crop LiDAR và ảnh camera chiếu calibration; file QC ghi rõ giới hạn, không giả nhận là đã mở mọi box bằng GUI.

## Exit ticket

1. Lỗi cả lô có cùng kiểu sai lệch lặp lại; lỗi box riêng không đủ để trả cả batch. Lo4 có L-SIZE Car, cả 8/8 mẫu ngoài Bảng 4.3.
2. Chỉ giữ sửa khi nhiều box ở nhiều frame cùng cải thiện và hình học khớp ảnh; lo4 scale 1,15 cải thiện median nhưng chưa xác nhận đường bao/đỉnh, vì vậy giữ bản gốc và chọn Rework.
3. Bảy box đủ điều kiện thì Hold; ghi `qc_shortfall` vào `diagnosis.json`, số thực vào `decision.md`, và không tự bù bằng box ngoài lô.

## Việc P4 cần chốt

Mở CVAT 3D để xác minh từng mẫu có dấu E2/E3, đặc biệt 8 Car lo4, các box base cao lo1/lo6 và Pedestrian lo5. Nếu kết quả GUI khác ảnh chiếu, cập nhật QC và chạy lại summary trước khi nhóm khóa bài.

## P4 kiểm lại sau khi khóa

Làm sau `lock-d25`, nên không sửa `qc.csv` và `audit_log.csv` đã khóa; kết quả ghi ở đây. Cách xem: chiếu cuboid của file cuối từng lô lên ảnh camera theo `calib.json`, kèm các điểm LiDAR nằm trong box.

### Vòng 3 · xác minh lo3, lo4 trên bản gốc (4 lượt mở, ngân sách nhóm 15 → 19/40)

| Lô | Frame · box | pp_id | Kết quả |
|---|---|---:|---|
| lo3 | s03f14 · p25 | 787 | Người đi xe quay lưng về camera, đầu box hướng ra xa camera. Hướng gốc đúng, không phải E1. |
| lo3 | s03f45 · p3 | 957 | Box trên bãi cỏ sau hàng rào, đáy cách nền +0,62 m, 74 điểm. Không thấy rõ Cyclist. Chưa kết luận, cần phân xử. |
| lo4 | s05f09 · p19 | 278 | Box 3,60 × 1,53 × 1,35 m ôm xe, đầu đúng, đáy +0,02 m. |
| lo4 | s02f06 · p6 | 93 | Box 3,42 × 1,55 × 1,33 m ôm SUV, đầu đúng, đáy +0,16 m. |

Hai box Car lo4 nhìn khớp xe trên ảnh dù nằm ngoài Bảng 4.3. Ảnh chiếu không đủ chính xác để bác bỏ sai lệch cỡ 15%, nên không đổi Rework lo4 (E3 theo luật README: ngoài Bảng 4.3).

### Kiểm lại 12 box QC mã E6/E4

| Lô | Frame · box | QC đã khóa | P4 | Căn cứ |
|---|---|---|---|---|
| lo1 | s01f29 · p9 | E6 | E6 | Bụi cây cạnh thân cây, không có Cyclist |
| lo1 | s01f29 · p31 | E6 | E6 | Thân cây, hàng rào cây |
| lo1 | s01f59 · p32 | E6 | E6 | Thân cây và bụi |
| lo1 | s03f49 · p3 | E6 | E6 | Bồn cây sau lan can |
| lo1 | s03f49 · p13 | E6 | **OK** | 10 điểm thành vệt mái xe ở 32,3 m, sau xe gần che khuất; đáy chạm nền; 3,87 × 1,71 × 1,52 m. Xe thật bị che |
| lo1 | s05f39 · p43 | E6 | E6 | 2 điểm trên cột, đáy +0,84 m |
| lo2 | s05f28 · p3 | E4 | E4 | 3,11 × 1,37 × 1,43 m, 59 điểm trên mái xe con: xe con gán Cyclist |
| lo3 | s03f45 · p24 | E6 | E6 | Hàng rào cây |
| lo3 | s03f45 · p30 | E4 | **E6** | 64 điểm là tán cây sau hàng rào, không phủ xe con |
| lo5 | s01f40 · p3 | E6 | **E7** | 12 điểm ở mép xe thật phía sau, box lệch sang làn bên |
| lo5 | s01f40 · p23 | E6 | E6 | Xe đạp công cộng đang đỗ cạnh thân cây; người đứng ngoài box |
| lo6 | s02f34 · p4 | E6 | E6 | Vùng cây tối |

9/12 giữ nguyên, 3/12 khác mã. Chạy lại `qc_sample.py summary` với các mã của P4: lo1 lỗi `chinh` 7 → 6, E6 6/10 → 5/10, vẫn trên 30% nên vẫn Rework. lo3 và lo5 đổi loại lỗi nhưng không đổi số lỗi `chinh`. Cả 6 gợi ý giữ nguyên (lo1 Rework, lo2 Release, lo3 Release, lo4 Rework, lo5 Release, lo6 Rework), nên không tạo `verdict_revised.json`.

Điều tôi rút ra: box nằm trên cây/bụi là lỗi lặp nhất của model ở lo1, lo5, lo6 (trước đó tôi đã mở 4 box lo6 và 5 Pedestrian lo5, đều là box gắn vào cây hoặc bụi). Một box ít điểm sau xe gần (lo1 p13) có thể là xe thật bị che; cần xem điểm LiDAR trước khi gọi là box ma.

# Pre-label có tiết kiệm công không · Nhóm 4

## T1 · Chạy PointPillars và đối chiếu Day 24

Chạy lại PointPillars Day 14 trên frame `s01f44` của đoạn L3 với trọng số `epoch_160.pth` và cấu hình lưu từ Day 24. BIN trong WSL khớp kích thước 1.059.072 byte và CRC32 `64083013` của mục tương ứng trong `Data-VF.zip`. Kết quả gồm 43 box (21 Car, 21 Cyclist, 1 Pedestrian). Lệnh `cost` ghép đủ 43/43 box với pre-label lịch sử, 0 sửa theo ngưỡng của lab. Để đo công sửa, dùng snapshot CVAT Day 24 sau vòng 1 `ket-qua/snapshots/r1_L3_T.csv` ở commit `1243e16`, với bán kính 50 m và ngưỡng ghép BEV IoU 0,5.

| So sánh | Giữ | Sửa | Xóa | Thêm | Công sửa |
|---|---:|---:|---:|---:|---:|
| Pre-label → snapshot vòng 1, cả frame | 42 | 1 | 0 | 1 | 1,5 |
| Pre-label → snapshot vòng 1, chỉ 10 box đầu theo `pp_id` | 10 | 0 | 0 | 0 | 0 |
| Pre-label → Day 24 v1 do Coach chỉ định | | | | | Chờ CSV v1 |
| Bản sửa T1 → Day 24 v1 do Coach chỉ định | | | | | Chờ job T1 và CSV v1 |

Vẽ từ đầu 44 box tốn 44 đơn vị. Công sửa theo phép đo lịch sử là 1,5 đơn vị, tiết kiệm 96,6% ở frame này. Vế sau của phép so dùng snapshot CVAT vòng 1 có sẵn. Mười box đầu giữ nguyên hình học qua snapshot chỉ cho biết các box tương ứng đã được giữ ở vòng 1. Gói `Data-VF.zip` có LiDAR, ảnh và calib, còn hai so sánh chính thức chờ CSV v1 và job T1; bản xuất Day 24 có cột `provenance=mo_phong_lidar` trên nhánh khác không được lấy làm v1.

Danh sách 24 frame seed `04` trên repo nhóm là danh sách timestamp. Đã ánh xạ đủ 24 timestamp sang mã frame của Data-VF. Không có frame nào trùng tập frame có trong manifest làm bài Day 24 của nhóm; `s01f44` (timestamp `1616442625800`) cũng nằm ngoài mẫu. Kết quả ở trên giữ vai trò đối chiếu lịch sử cho frame L3 của nhóm và cần đợi Coach xác nhận frame cùng CSV v1. [Mẫu frame của nhóm](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/3eea90b/ket-qua/day24_frame_sample.csv)

CVAT local đã có job T1 dự thảo `D25-04-T1-s01f44-P3-du-thao` với 1 frame, 7 ảnh camera và 43 cuboid PointPillars. Đã kiểm đủ `pp_id` từ 0 đến 42, kể cả ID 0. Sau khi Coach/P1 xác nhận frame, dùng `pp_id` 0–9 để rà mười box đầu và xuất snapshot job T1. Dùng chính snapshot đó và CSV v1 cùng frame để tính hai phép đối chiếu còn thiếu.

Chạy checker Day 24 `ket-qua/checks.py` trên 43 box gốc trả về 16 cờ. Checker bắt E3 cho `s01f44:p24` (ID 101 trong snapshot, chiều dài 1,14 → 0,90 m). Checker duyệt box sẵn có và bỏ sót vật Cyclist ở 9,3 m được bổ sung thành ID 251 trong vòng 1. Dữ kiện sửa đến từ bàn giao Day 24.

## Ba box có căn cứ giữ trong snapshot

| Frame | Box · `pp_id` | Class | `pp_score` | Căn cứ |
|---|---|---|---:|---|
| s01f44 | p1 · 0 | Car | 0,9748 | 10,4 m, hình học giữ nguyên ở ID 78 |
| s01f44 | p2 · 1 | Car | 0,9580 | 8,9 m, hình học giữ nguyên ở ID 79 |
| s01f44 | p3 · 2 | Car | 0,9571 | 16,7 m, hình học giữ nguyên ở ID 80 |

## Ba box cần đối chiếu thêm

| Frame | Box · `pp_id` | Class | `pp_score` | Căn cứ |
|---|---|---|---:|---|
| s01f44 | p8 · 7 | Car | 0,7772 | Checker cờ E1; hướng trong snapshot giữ nguyên và cần góc camera để phân xử |
| s01f44 | p23 · 22 | Car | 0,4830 | Checker cờ E2 và E7; cần đối chiếu mặt đường và tâm vật |
| s01f44 | p24 · 23 | Pedestrian | 0,4690 | Cờ E3 và đã thu chiều dài từ 1,14 xuống 0,90 m ở vòng 1 |

Ở frame này, ba Car 8,9–16,7 m có `pp_score` ≥ 0,95 là ứng viên dùng lại. Trường hợp `p8` cho thấy phải kiểm hướng riêng. Trường hợp ID 251 cho thấy điểm tin cậy của các box sẵn có không đo được vật bị bỏ sót.

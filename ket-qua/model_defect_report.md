# Báo cáo lỗi model · Nhóm 4 · P3

## 1. Tóm tắt

Đo 1.060 box trong bán kính 50 m trên 36 frame của 6 lô. Starter phát 516 cờ E2/E3/E6 trên 456 box khác nhau. Dấu hiệu lặp rõ nhất là Car bị thu kích thước ở lo4 và đáy box nâng ở lo6. Lo3 có tín hiệu yaw đáng mở camera, lo5 có cờ nền tập trung ở Pedestrian. Bản thử lo4 đã đo trước/sau; kết quả bên dưới là số từ script, nhật ký hiện ghi 0 lượt CVAT P3.

## 2. Class × khoảng cách × lô

Mỗi ô là **số box có ≥ 1 cờ E2/E3/E6 / số box** trong dải. Mỗi box chỉ đếm một lần. Hai dải đầu lấy cận dưới và bỏ cận trên. Dải cuối nhận cả 50 m. Dấu gạch ngang chỉ ô không có box. E2 dùng nền cục bộ, E3 dùng biên dung sai starter, E6 dùng dưới 5 điểm trong box. Các số này đo cờ, chưa đo tỷ lệ lỗi đã xác minh.

| Lô | Class | <15 m | 15–<30 m | 30–50 m |
|---|---|---:|---:|---:|
| lo1 | Car | 10/29 | 22/55 | 24/57 |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 |
| lo2 | Car | 1/17 | 3/17 | 4/27 |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 |
| lo2 | Truck | 0/3 | 1/3 | 0/2 |
| lo2 | Bus | — | — | 1/2 |
| lo3 | Car | 4/31 | 6/43 | 23/64 |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 |
| lo3 | Pedestrian | — | 1/3 | 2/4 |
| lo4 | Car | 17/28 | 24/51 | 24/56 |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 |
| lo4 | Pedestrian | — | 0/2 | 2/3 |
| lo5 | Car | 8/29 | 17/36 | 16/58 |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 |
| lo6 | Car | 29/32 | 32/51 | 32/45 |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 |
| lo6 | Pedestrian | — | 2/3 | 2/2 |

## 3. Nguyên nhân gốc và phương án kiểm

| Lô | Dấu hiệu đo được | Nguyên nhân cần phân biệt |
|---|---|---|
| lo1 | Cyclist có 31/67 đáy cao quá 0,30 m, 4/67 đáy thấp quá ngưỡng. | Chờ bản P2 và đối chiếu nền/camera; kiểm offset xuất nhãn và sai số nền cục bộ. |
| lo2 | Cyclist có 8/30 cờ E3 ở 3 frame; 0/3 cặp Cyclist–Car gần nhất lệch yaw >135°. | Mẫu yaw quá ít. Tách chiều dài và chiều cao, kiểm lỗi rải rác trước khi sửa cả class. |
| lo3 | Cyclist lệch yaw >135° so với Car gần nhất ở 7/17 cặp, trên 4 frame; lo1 9/35 và lo6 10/27. Starter cờ L-Z do 7 Pedestrian có đáy trung vị −1,73 m theo mốc toàn tập; trung vị chênh so với nền tại chỗ chỉ +0,005 m. | So Car với Cyclist có thể chọn xe đi hướng khác. Ưu tiên 2–3 box xem đầu/đuôi; kiểm nền tại chỗ trước khi quy L-Z. |
| lo4 | 0/135 Car trong cả ba dải kích thước Bảng 4.3, so với 84/138 ở lo3 và 85/123 ở lo5. | Giả thuyết lớp Car bị co khi xuất nhãn; so kích thước trước/sau chuyển đổi để phân biệt quy trình với đầu ra model. |
| lo5 | Pedestrian có 7/10 E2; 6 nằm cao và 1 thấp. Trung vị +0,494 m, trong khi Car +0,143 m, Cyclist +0,026 m. | Chưa đủ để quy lỗi cả lô. Kiểm vỉa, mặt dốc và hướng nhìn cạnh ở các frame trong TK-3. |
| lo6 | 90/117 Car và 40/56 Cyclist có đáy cao >0,30 m; trung vị +0,518 m và +0,555 m. | Ưu tiên kiểm offset z/tọa độ xuất nhãn cùng P1, rồi đối chiếu nền/đỉnh vật trước và sau. |

### Lo3 · Phép thử yaw giữ ngoài kết quả

Thử xoay 38 Cyclist thêm π rad. Cặp Cyclist–Car lệch >135° giảm 7/17 → 3/17, nhưng E2 giữ 15/37 và hình hộp trong LiDAR không phân biệt được phép quay 180°. P3 giữ bản gốc đến khi thấy đầu–đuôi trên camera.

### Lo4 · Kết quả phép thử giữ đáy Car

Hệ số thử 1,15 cho dài/rộng/cao, xấp xỉ nghịch đảo của mức hụt kích thước so với Car lo3/lo5. Chạy `scripts/fix_lot.py` với `--class Car --scale-l 1.15 --scale-w 1.15 --scale-h 1.15 --keep-base`. Đáy trung vị giữ ở −1,699 m.

| Chỉ số Car lo4 | Gốc | Sau thử |
|---|---:|---:|
| Trung vị dài/rộng/cao (m) | 3,540 / 1,486 / 1,274 | 4,071 / 1,709 / 1,465 |
| Trong đủ 3 dải Bảng 4.3 | 0/135 | 61/135 |
| Cờ E3 | 48/135 | 1/135 |
| Cờ E2 / box ước lượng được nền | 36/128 | 39/127 |
| Số điểm trong box, trung vị | 46 | 109 |

Box còn cờ E3 là `s05f09:p1` (`pp_id=949`, chiều dài 2,43 → 2,80 m). Xem riêng box này và các box khác như `s04f07:p2` (`pp_id=698`) và `s03f52:p14` (`pp_id=792`) trước khi duyệt bản sửa. Số điểm tăng có thể gồm nền hoặc vật bên cạnh, nên cần kiểm biên và đỉnh. Bản thử chưa được chọn làm `final_file`.

## 4. So với Day 24

Ở `s01f44`, vòng 1 sửa chiều dài riêng một Pedestrian (ID 101) và bổ sung một Cyclist bị bỏ sót (ID 251). Cùng là lỗi hình học, nhưng lo4 có dấu hiệu trên một class xuyên cả 6 frame. E2 từng xuất hiện rải rác ở Day 24; ở lo6, dấu hiệu cùng chiều trên nhiều frame và hai class mạnh hơn. Đối chiếu lịch sử và giới hạn của T1 nằm ở [báo cáo pre-label](prelabel_report.md).

## 5. Chưa xem

Cần camera để phân xử E1/E4/E8 và xác nhận E5/E6. Các box xa, vật bị che, 2 Bus lo2 và các class hiếm cần giữ mẫu số cạnh kết luận. Chưa có bản P2 cho lo1/lo2 để P3 làm vòng xác minh. T6 cần kiểm từng Hold/Rework trong `diagnosis.json`, kèm bằng chứng hậu kiểm, nguyên nhân trong bốn giá trị hợp lệ và `qc_shortfall` nếu dưới 8 box hợp lệ. Ba phiếu có frame/box cụ thể ở [TK-1](tickets/TK-1.md), [TK-2](tickets/TK-2.md) và [TK-3](tickets/TK-3.md).

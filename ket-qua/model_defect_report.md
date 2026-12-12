# Báo cáo lỗi model · Nhóm 4 · P3

## 1. Tóm tắt

Đo 1.060 box trong bán kính 50 m trên 36 frame. Chạy lại script P2 ở commit `14e3e82` và kiểm khớp báo cáo cùng 1.689 cờ trên 956 box khác nhau với GitHub. Dấu hiệu lặp rõ nhất trong phần P3 của lo4 là kích thước Car bị hụt. Ở lo3, chỉ số so hướng với Car gần giúp chọn box kiểm camera. P3 đối chiếu số liệu và tệp xuất; lượt mở trực tiếp do P2 và P4 ghi ở các nhánh của nhóm. [Báo cáo P2](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/14e3e82/ket-qua/batch_report.json)

## 2. Class × khoảng cách × lô

Mỗi ô là **số box có ít nhất một cờ P2 / số box** trong dải. Một box có thể mang E1, E2, E3, E6 hoặc E7 và chỉ được đếm một lần. E1 và E6 là tín hiệu chọn box; E7 cũng có thể cao vì LiDAR chỉ thấy một mặt của xe. E3 ở đây dùng trực tiếp Bảng 4.3. Hai dải đầu bỏ cận trên; dải cuối nhận 50 m. Dấu gạch ngang chỉ ô không có box. [Danh sách cờ P2](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/14e3e82/ket-qua/flags.csv)

| Lô | Class | <15 m | 15–<30 m | 30–50 m |
|---|---|---:|---:|---:|
| lo1 | Car | 29/29 | 55/55 | 55/57 |
| lo1 | Cyclist | 9/9 | 35/35 | 16/25 |
| lo1 | Pedestrian | 1/1 | 3/3 | 5/5 |
| lo2 | Car | 17/17 | 17/17 | 27/27 |
| lo2 | Cyclist | 1/3 | 10/16 | 7/11 |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 |
| lo2 | Truck | 3/3 | 3/3 | 2/2 |
| lo2 | Bus | — | — | 2/2 |
| lo3 | Car | 30/31 | 43/43 | 63/64 |
| lo3 | Cyclist | 4/9 | 9/15 | 9/14 |
| lo3 | Pedestrian | — | 1/3 | 2/4 |
| lo4 | Car | 28/28 | 51/51 | 56/56 |
| lo4 | Cyclist | 4/4 | 12/16 | 2/10 |
| lo4 | Pedestrian | — | 2/2 | 2/3 |
| lo5 | Car | 29/29 | 36/36 | 58/58 |
| lo5 | Cyclist | 4/4 | 12/24 | 7/21 |
| lo5 | Pedestrian | 2/2 | 5/6 | 2/2 |
| lo6 | Car | 32/32 | 51/51 | 45/45 |
| lo6 | Cyclist | 9/9 | 30/31 | 12/19 |
| lo6 | Pedestrian | — | 3/3 | 2/2 |

## 3. Nguyên nhân gốc và phương án kiểm

| Lô | Dấu hiệu đo được | Nguyên nhân cần phân biệt |
|---|---|---|
| lo1 | Cyclist có 31/67 đáy cao quá 0,30 m, 4/67 đáy thấp quá ngưỡng. | Đã xác minh tệp cuối bỏ 2 box ảo P2 ghi nhận. Kiểm các Cyclist thật còn lại trước khi quy offset xuất nhãn. |
| lo2 | Cyclist có 8/30 cờ E3 ở 3 frame; 0/3 cặp Cyclist–Car gần nhất lệch yaw >135°. | Mẫu yaw quá ít. Tách chiều dài và chiều cao, kiểm lỗi rải rác trước khi sửa cả class. Ở Car, tất cả 61 box có E7; tín hiệu cũng xuất hiện ở Car của các lô khác. |
| lo3 | Cyclist lệch yaw >135° so với Car gần nhất ở 7/17 cặp, trên 4 frame; lo1 9/35 và lo6 10/27. Starter cờ L-Z do 7 Pedestrian có đáy trung vị −1,73 m theo mốc toàn tập; trung vị chênh so với nền tại chỗ chỉ +0,005 m. | So Car với Cyclist có thể chọn xe đi hướng khác. Ưu tiên 2–3 box xem đầu/đuôi; kiểm nền tại chỗ trước khi quy L-Z. |
| lo4 | 0/135 Car trong cả ba dải kích thước Bảng 4.3, so với 84/138 ở lo3 và 85/123 ở lo5. | Giả thuyết lớp Car bị co khi xuất nhãn; so kích thước trước/sau chuyển đổi để phân biệt quy trình với đầu ra model. |
| lo5 | Pedestrian có 7/10 E2 và 8/10 E3 theo P2; 6 đáy cao và 1 thấp. Trung vị +0,494 m, trong khi Car +0,143 m, Cyclist +0,026 m. | P4 xác nhận 5/5 ứng viên nổi là box ảo trên cây, bụi hoặc cột cạnh cây. Đối chiếu bản xóa trên nhánh P4 trước khi quy L-Z cho người thật. |
| lo6 | 90/117 Car và 40/56 Cyclist có đáy cao >0,30 m; trung vị +0,518 m và +0,555 m. | P4 xác nhận 4/4 ứng viên L-Z/L-YAW đã mở là box ảo. Đối chiếu nền và đỉnh ở vật thật trước khi quy offset z cho lô. |

### Lo3 · Giữ bản gốc

Chạy lại P2 trên hai task lấy số liệu qua CVAT cho bản xoay 38 Cyclist thêm π rad. Tín hiệu lệch >135° giảm từ 7/17 xuống 3/17. Cả 38/38 giữ cùng tập điểm LiDAR; E2 giữ 15/37. Giữ bản gốc vì phép so với Car gần chưa xác nhận đầu–đuôi. Ca ưu tiên bàn giao là `s03f14:p25` và `s03f45:p3`.

### Lo4 · Giữ bản gốc tạm, giữ bản thử để đối chiếu

Chạy P2 trên bản thử tăng dài/rộng/cao 1,15 và giữ đáy. Cờ L-SIZE mất vì cả ba trung vị Car vào Bảng 4.3. Cờ L-XY còn và E7 tăng; hộp mở rộng thu thêm điểm nên có thể dịch trọng tâm điểm, trong khi tâm x/y của box giữ nguyên. Cần xem biên và nguồn điểm trước khi quyết định dùng bản thử làm tệp cuối.

| Chỉ số Car lo4 | Gốc | Sau thử |
|---|---:|---:|
| Trung vị dài/rộng/cao (m) | 3,540 / 1,486 / 1,274 | 4,071 / 1,709 / 1,465 |
| Trong đủ 3 dải Bảng 4.3 | 0/135 | 61/135 |
| Cờ E3 theo P2 | 135/135 | 74/135 |
| Cờ E2 dùng lại mốc nền gốc | 36/128 | 36/128 |
| Cờ E2 tính lại nền quanh mỗi footprint | 36/128 | 39/127 |
| Cờ E7 / box có ≥ 5 điểm | 120/126 | 128/132 |
| Khoảng cách tâm–trọng tâm điểm, trung vị (m) | 0,914 | 1,061 |
| Số điểm trong box, trung vị | 46 | 109 |

`s05f09:p1` (`pp_id=949`) vẫn còn cờ E3 và đáy cao khoảng 0,36 m. Ở `s03f52:p14`, 136/240 điểm thêm nằm ở hoặc dưới mốc ground gốc +0,15 m; khi thay mốc thành +0,10 hoặc +0,20 m, số điểm là 82/240 hoặc 140/240. Ở hai ca kiểm độc lập `s05f09:p19` (`pp_id=278`) và `s02f06:p6` (`pp_id=93`), bản thử vào Bảng 4.3 và số điểm tương ứng là 207 → 613 và 63 → 199. Các phép đo chưa phân biệt hết điểm thân xe, nền và vật bên cạnh. P3 tạm giữ bản gốc làm đầu vào hiện tại để nhóm quyết định sau xác minh. [Đối chiếu từng box qua API](audit_log.csv) · [Nhật ký sửa](fix_log.csv)

### Lo1–lo2 · Xác minh bản xuất cuối

- **Lo1.** `lo1_fixed.json` trên main giảm 220 → 218 box và chỉ xóa hai Cyclist P2 xác nhận nằm trên cây, `s03f49:p18` (986) và `s03f21:p19` (309). Hai box gốc có 26 và 35 điểm, vượt ngưỡng dưới 5 điểm của cờ E6 tự động. Cần dùng cờ E2 và quan sát vật thể để phát hiện các ca như vậy. [Ghi nhận P2](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/commit/e21063e) · [Bản cuối](lo1_fixed.json)
- **Lo2.** Bản cuối giảm 145 → 144 box và xóa đúng Car `s05f28:p16`. Ở Car `s01f44:p27`, tâm chênh 0,00262 m; cả 7 thông số hình học đều khớp bản gốc làm tròn hai chữ số. Box còn 4 điểm thay vì 5, nên script không còn đủ mẫu đo trọng tâm và đổi cờ E7 thành E6. Bản xuất chưa cho bằng chứng dịch tâm vượt sai số làm tròn. [Bản xuất P2](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/commit/69b3ba3)
- P3 chạy lại script trên bộ tệp cuối của main và đối chiếu khớp toàn bộ 18 dòng trong `batch_report_sau_sua.json`. Lo1 còn L-Z, L-YAW, L-XY; lo2 còn L-XY. Đây là xác minh tệp và số đo. [Báo cáo batch sau sửa](batch_report_sau_sua.json)

## 4. So với Day 24

Ở `s01f44`, vòng 1 sửa chiều dài riêng một Pedestrian (ID 101) và bổ sung một Cyclist bị bỏ sót (ID 251). Cùng là lỗi hình học, nhưng lo4 có dấu hiệu trên một class xuyên cả 6 frame. E2 từng xuất hiện rải rác ở Day 24; ở lo6, dấu hiệu cùng chiều trên nhiều frame và hai class mạnh hơn. Đối chiếu lịch sử và giới hạn của T1 nằm ở [báo cáo pre-label](prelabel_report.md).

## 5. Hạn chế và bàn giao hiện tại

P3 đã đối chiếu tệp cuối lo1–lo2 và chạy lại batch. P4 xác nhận trực tiếp trên CVAT 5 ghost Pedestrian ở lo5 và 4 ghost ở lo6; P1 hỗ trợ kiểm thêm hai box lo5 bằng camera projection/LiDAR rồi cập nhật tệp fixed, không thao tác CVAT GUI. Lo5/lo6 đã có file fixed và CVAT local task được đồng bộ qua API. Batch sau sửa còn L-YAW/L-XY ở lo5 và L-Z/L-SIZE/L-YAW/L-XY ở lo6.

QC đủ 60 dòng, khớp hash file cuối, được làm ngoại tuyến bằng camera chiếu calibration, crop LiDAR và metric. QC phát hiện thêm ca nghi E6 ở lo1/lo5/lo6 và E4 ở lo2/lo3. Chúng vẫn còn trong final file nếu chưa có thao tác sửa/log tương ứng; P4 cần mở trực tiếp trên CVAT trước khi xóa hoặc đổi class. Lo4 vẫn giữ gốc và Rework: Car E3 lặp 8/8 mẫu.

T1 chưa có CSV v1 và job do Coach chỉ định; so sánh lịch sử với snapshot vòng 1 chỉ là dự thảo. Repo không có phản hồi Coach/T8, vì vậy verdict trong `decision.md` là quyết định ban đầu, chưa có `verdict_revised.json`.

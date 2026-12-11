# Ghi chú script · Nhóm 04 · P2

Áp dụng [kế hoạch P1](audit_plan.md) ở commit `3eea90b`, trong bán kính ngang ≤ 50 m. Các số bên dưới là phép đo trên pre-label gốc, **chưa xác minh bằng CVAT**. Một box có thể có nhiều cờ; không cộng số cờ thành số box đã mở.

| Quy tắc | Số đo và điều kiện chọn mẫu |
| --- | --- |
| H1 · L-Z | Theo từng class có ≥ 5 box, so trung vị đáy z − h/2 với đáy tham chiếu class; cờ khi độ lệch tuyệt đối > 0,25 m (ngưỡng nhóm chọn). E2 riêng từng box dùng đáy so với nền cục bộ, ngưỡng > 0,30 m. |
| H2 · L-SIZE | Theo từng class có ≥ 5 box, cờ khi ít nhất một trung vị dài/rộng/cao nằm ngoài Bảng 4.3. E3 từng box dùng trực tiếp khoảng gốc, bỏ nới 15% hai đầu của starter. Không có kích thước thật của từng vật để xác định sai số tương đối trong khoảng. |
| H3 · L-XY | Với box có ≥ 5 điểm LiDAR bên trong, lấy khoảng cách Euclid **3D** giữa trọng tâm điểm và tâm box; E7 khi > 0,30 m. Cờ lô/class khi có ≥ 5 box đo được và trung vị các khoảng cách > 0,30 m. Không dùng độ dài của vectơ trung vị; đây cũng không phải tham số dịch ngang. |
| H4 · L-YAW | Ghép Cyclist với Car gần nhất trong 8 m cùng frame. Chỉ box có góc lệch vòng tròn **> 135°** mới là ứng viên E1; báo số cặp và tỉ lệ. Với ≥ 5 cặp và có ứng viên, báo tín hiệu để chọn mẫu, không hàm ý đa số quay ngược. Phải kiểm tra đầu–đuôi trên camera ở ít nhất hai trường hợp trước khi kết luận. |

**Đọc [báo cáo](batch_report.json).** Mỗi lô có thể có nhiều dòng. Mục `evidence.class_stats` ở dòng đầu tổng hợp số box, tỉ lệ class, số frame, các trung vị và số mẫu đo được. Tỉ lệ E là số cờ chia mẫu số đủ điều kiện; E4/E5/E8 để null vì script không đo được. E6 (< 5 điểm) chỉ là nghi vấn. [Danh sách cờ](flags.csv) dùng để tìm frame và box; không phải nhật ký mở CVAT.

**Bàn giao vòng 1 cho P3.** Ở lo3, 7/17 Cyclist có Car gần lệch > 135° (41%); lo1 là 9/35 và lo6 là 10/27. Ưu tiên kiểm tra camera ở `s03f14:p25` và `s03f45:p3`. Ở lo4, **0/135 Car** có cả ba kích thước trong Bảng 4.3; trung vị là 3,54 × 1,49 × 1,27 m. Đối chiếu lo3: 4,02 × 1,74 × 1,50 m. Ưu tiên kiểm kích thước, không suy ra hệ số sửa từ một box.

**Vòng 2 của P2.** Ở lo1, đáy Cyclist cao hơn tham chiếu 0,377 m (69 box): xem góc bên ở `s03f49:p18` và `s03f21:p19` để phân biệt dịch z với mặt đường. Ở lo2, độ lệch trọng tâm Car trung vị 1,236 m trên 61 box; **cùng cờ xuất hiện ở Car cả sáu lô** (các lô khác 0,91–1,06 m). Có thể do LiDAR chỉ thấy một phía, không đủ để dịch cả lô; kiểm hình học ở `s01f44:p27` hoặc `s05f28:p16`. Các mã là ứng viên tự động, chưa trừ lượt. P3 kiểm ngân sách trước khi mở và ghi mọi lượt thực.

**Giới hạn.** H3 cũng nhạy với dịch đứng; H4 nhầm xe thực sự đi ngược chiều. Xe xa hoặc bị che có thể ít điểm. Không bắt được vật bị bỏ sót, sai class hoặc che khuất chỉ từ nhãn hiện có. Chưa có cảnh báo nhầm nào do P2 xác nhận bằng CVAT; bổ sung lô, frame/box và quan sát sau vòng kiểm.

**Kiểm lại quy tắc có hỗ trợ AI.** Kiểm dữ liệu giả ở ngưỡng 4/5 box, góc 135°, khoảng cách 0,30 m và cạnh vừa ra ngoài bảng. Bộ kiểm thử công cụ gốc đạt 4/5: ca nâng box chỉ mong L-Z/E2, trong khi phép đo 3D đã đăng ký còn báo L-XY/E7. Ca hoàn tác dịch đứng vẫn xóa cờ. Không dùng các số kiểm thử làm bằng chứng của lô thật.

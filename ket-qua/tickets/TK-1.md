# TK-1 · Kích thước Car ở lo4 hụt trên cả 6 frame

- **Mã** TK-1
- **Lô** lo4
- **Mức đề xuất** chinh
- **Trạng thái** Mở, chờ kiểm CVAT
- **Kiểu nghi ngờ** L-SIZE / E3
- **Hiện tượng** 0/135 Car trong đủ ba dải kích thước Bảng 4.3. E3 theo bảng tham chiếu của P2 cờ 135/135.
- **Bằng chứng** Trung vị dài/rộng/cao 3,540/1,486/1,274 m, thấp hơn Car lo3 (4,019/1,737/1,495 m) và lo5 (4,116/1,741/1,504 m). Xem [báo cáo](../model_defect_report.md) và [nhật ký](../audit_log.csv).
- **Ví dụ** `s03f52:p14`, `pp_id=792`, 3,721 × 1,436 × 1,240 m. `s04f07:p2`, `pp_id=698`, 3,195 × 1,429 × 1,233 m.
- **Tác động** Khi biên box hụt, một phần vật thật có thể lọt ngoài nhãn; phép thử tăng điểm trong box trung vị 46 → 109 trên 135 Car.
- **Đề nghị** So kích thước trước/sau bộ chuyển đổi và kiểm riêng Car. Xác nhận biên xe, đỉnh xe và box còn E3 `s05f09:p1`.
- **Đã làm** P3 thử nhân ba chiều 1,15, giữ đáy. E3 theo P2 giảm 135 → 74. E2 giữ 36/128 khi so cùng mốc nền, thành 39/127 khi ước lượng lại nền. E7 tăng từ 120/126 lên 128/132. Bản thử chờ xác minh trên hai box khác đã ghi trong nhật ký.

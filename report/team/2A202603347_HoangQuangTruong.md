# Hoàng Quang Trường · 2A202603347 · P3

Nhóm 4 · Day 25

| Phần | Kết luận | Dấu hiệu | Cần đối chiếu |
|---|---|---|---|
| T1 · mốc Day 24 | Chạy lại PointPillars trên `s01f44` và so với snapshot vòng 1: 42 giữ, 1 sửa, 0 xóa, 1 thêm. | Công 1,5 so với 44 nếu vẽ mới. | CSV v1 Coach chỉ định và job T1 để chạy hai so sánh còn thiếu. |
| T4 vòng 1 · lo5 | Ưu tiên Pedestrian. | 7/10 cờ E2, trung vị chênh đáy +0,494 m. | Xem chân vật và mặt đường/vỉa trên `s02f33:p18`, `s05f19:p31`. |
| T4 vòng 2 · lo3 | Chưa áp xoay 180° cho Cyclist. | Tín hiệu yaw >135° giảm 7/17 xuống 3/17 sau thử. Car gần nhất có thể chạy hướng khác. | Đối chiếu đầu–đuôi ở `s01f33:p23`, `s03f14:p25` và `s03f45:p3`. |
| T4 vòng 2 · lo4 | Giữ bản gốc tạm. Bản thử +15% giữ đáy được lưu để đối chiếu. | E3 theo P2 135 → 74; E2 cùng mốc nền 36/128 → 36/128; E7 120/126 → 128/132. | Kiểm hai box ngoài nhóm xác nhận và kiểm lại `s05f09:p1`. |
| T4 vòng 3 · lo1, lo2 | Đã có ca so sánh cho vòng xác minh trên bản gốc. | P3 xác minh lo1 xóa đúng 2 Cyclist, lo2 xóa đúng `s05f28:p16`; `s01f44:p27` chênh tâm 0,00262 m và khớp làm tròn 2 chữ số. Batch sau sửa chạy lại khớp GitHub. | Xác minh độc lập trên CVAT; nếu cần chứng minh dịch tâm `p27`, đối chiếu hình học từ job gốc của P2. |
| Cảnh báo script cần nghi ngờ | Cờ L-Z với Pedestrian lo3. | Đáy trung vị −1,73 m theo mốc toàn tập. Khi lấy nền cục bộ cho 7 box, trung vị chênh chỉ +0,005 m. | Xem góc cạnh và nền quanh vật trước khi quy lỗi. |
| Box cần xem trước khi giữ | `lo4:s05f09:p1` còn E3 sau thử. | Dài 2,431 → 2,795 m, vẫn dưới cận có dung sai; đáy chênh gần +0,36 m. | Kiểm đủ thân xe và lớp. Chưa có quan sát CVAT để ghi đổi quyết định. |

Sau khi đối chiếu số, tôi giữ lo3 ở bản gốc. Phép xoay có thể giảm cờ so với Car tham chiếu nhưng đổi hướng cả 38 Cyclist, trong khi chỉ 17 box có Car gần trong 8 m. Khi áp cùng mốc nền, tôi thấy E2 của lo4 giữ 36/128. E7 tăng và 74/135 Car vẫn nằm ngoài Bảng 4.3, nên chỉ giữ phép +15% làm bản thử ưu tiên xác minh. T7 còn chờ đối chiếu phản biện.

## Bằng chứng P3 bàn giao cho phần phản biện

- **Lo3.** Tôi giữ nguyên yaw. Sau phép xoay 180°, tín hiệu lệch hướng với Car gần giảm từ 7/17 xuống 3/17, còn tập điểm LiDAR của 38/38 Cyclist giữ nguyên. Câu hỏi cho đội model là căn cứ nào phân biệt đầu và đuôi của Cyclist ở `s03f14:p25` hoặc `s03f45:p3`.
- **Lo4.** Tôi giữ bản gốc ở thời điểm bàn giao. Bản thử +15% đưa 61/135 Car vào Bảng 4.3, còn E7 tăng từ 120/126 lên 128/132. Câu hỏi cho đội model là hệ số nào làm hụt ba cạnh ở bản gốc, và số điểm thêm ở `s03f52:p14` có thuộc thân xe hay đến từ vùng nền. Hai ca độc lập để xác minh là `s05f09:p19` và `s02f06:p6`.
- **Điều chỉnh sau đối chiếu số.** Cờ E2 tăng khi tính lại nền quanh footprint lớn hơn. Dùng cùng mốc nền, E2 giữ 36/128. Đầu mối còn cần kiểm là nguồn điểm được hộp mở rộng thu thêm và cờ E3 còn lại. Kết luận trên dùng số liệu hiện có; phần phản biện thực tế cần cập nhật khi nhóm có biên bản.

## Exit ticket

1. **Dấu hiệu lặp trên cả lô.** L-SIZE ở lo4 lặp xuyên 6 frame và 0/135 Car đạt đủ ba cạnh Bảng 4.3. Đối chiếu cùng class, lo3 có 84/138 Car đạt và lo5 có 85/123. E3 của riêng Pedestrian `s01f44:p24` ở Day 24 là một ca riêng lẻ, sửa trên một box.
2. **Giữ hay hoàn tác sau sửa.** Bản thử lo4 giảm E3 theo P2 từ 135/135 xuống 74/135. E2 cùng mốc nền giữ 36/128, trong khi E7 tăng 120/126 lên 128/132. Phải xem biên, đỉnh và đáy ở ít nhất hai box khác các ca dùng để xác nhận, ví dụ `s05f09:p19` và `s02f06:p6` ở hai dải khoảng cách. Nếu có lỗi hình học mới hoặc xấu hơn, giữ bản gốc hoặc chỉnh lại rồi chạy đủ phép kiểm.
3. **Chỉ còn 7 box đủ điều kiện QC.** Xem cả 7, chọn Hold, ghi `qc_shortfall` của lô trong `ket-qua/diagnosis.json` (7 box trong phạm vi 50 m sau sửa) và giữ Hold đến lúc nộp. Ghi lý do và tổng số thực xem trong `decision.md` theo kết quả nhóm.

[Báo cáo T1](../../ket-qua/prelabel_report.md) · [Nhật ký mở](../../ket-qua/audit_log.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv) · [Báo cáo model và ticket](../../ket-qua/model_defect_report.md)

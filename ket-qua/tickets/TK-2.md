# TK-2 · Đáy Car và Cyclist cao so với nền ở lo6

- **Mã** TK-2
- **Lô** lo6
- **Mức đề xuất** chinh
- **Trạng thái** Mở, chờ kiểm CVAT
- **Kiểu nghi ngờ** L-Z / E2
- **Hiện tượng** 90/117 Car và 40/56 Cyclist đo được nền có đáy cao hơn 0,30 m; trung vị độ lệch tương ứng +0,518 m và +0,555 m.
- **Bằng chứng** Car có cờ cùng chiều trên cả 6 frame. Xem [báo cáo](../model_defect_report.md) và [nhật ký](../audit_log.csv).
- **Ví dụ** `s01f43:p19`, `pp_id=996`, Car, +0,557 m; `s02f34:p29`, `pp_id=602`, Car, +0,799 m.
- **Tác động** Box có thể thiếu phần tiếp xúc với mặt đường. Nếu dùng trực tiếp, sai lệch z cùng chiều sẽ lặp qua nhiều frame và class.
- **Đề nghị** So quy ước tâm/đáy và offset hệ tọa độ trước/sau xuất. Kiểm hình chiếu cạnh, đáy và đỉnh của box ở hơn một frame.
- **Đã làm** P3 đo số liệu từ script và bàn giao dấu hiệu cho vòng sửa lo6 của P1.

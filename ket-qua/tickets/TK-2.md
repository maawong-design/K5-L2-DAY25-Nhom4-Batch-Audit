# TK-2 · Đáy Car và Cyclist cao so với nền ở lo6

- **Mã** TK-2
- **Lô** lo6
- **Mức đề xuất** chinh
- **Trạng thái** P4 đã xác nhận 4 box ảo, chờ tệp xuất cuối và kiểm L-Z trên vật thật
- **Kiểu** E6 đã xác nhận theo ghi nhận P4; L-Z / E2 còn nghi ngờ ở vật thật
- **Hiện tượng** 90/117 Car và 40/56 Cyclist đo được nền có đáy cao hơn 0,30 m; trung vị độ lệch tương ứng +0,518 m và +0,555 m.
- **Bằng chứng** Car có cờ cùng chiều trên 6 frame trong pre-label gốc. P4 mở 4 ứng viên và xác nhận 4/4 là box ảo: hai Car từ cờ L-Z và hai Cyclist từ cờ L-YAW. Loại cả bốn khỏi mẫu dùng để kết luận lỗi độ cao hoặc hướng của vật thật. [Báo cáo](../model_defect_report.md) · [Nhật ký P4](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/24f4363/ket-qua/audit_log.csv)
- **Ví dụ** P4 xác nhận E6 ở Car `s04f47:p14` (818), `s03f57:p7` (784) và Cyclist `s01f56:p6` (918), `s02f34:p10` (468). Hai ca E2 riêng để kiểm vật và mặt nền là `s01f43:p19` (+0,557 m) và `s02f34:p29` (+0,799 m).
- **Tác động** Box có thể thiếu phần tiếp xúc với mặt đường. Nếu dùng trực tiếp, sai lệch z cùng chiều sẽ lặp qua nhiều frame và class.
- **Đề nghị** So quy ước tâm/đáy và offset hệ tọa độ trước/sau xuất. Kiểm hình chiếu cạnh, đáy và đỉnh của box ở hơn một frame.
- **Đã làm** P4 ghi đã xóa 4 box trên CVAT, 192 → 188. Chưa có `lo6_fixed.json` trong repo để P3 đối chiếu bản xuất và đo hậu kiểm L-Z. [Nhật ký sửa P4](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/83adac2/ket-qua/fix_log.csv)

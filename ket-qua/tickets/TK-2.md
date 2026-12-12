# TK-2 · Đáy Car/Cyclist cao và ghost box ở lo6

- **Mã / lô:** TK-2 / lo6
- **Trạng thái:** 4 ghost P4 đã xóa; còn Rework để xác minh L-Z/L-SIZE trên vật thật.
- **Bằng chứng mở box:** P4 xác nhận 4/4 ứng viên ban đầu là ghost trên CVAT: Car `s04f47:p14` (818), `s03f57:p7` (784), Cyclist `s01f56:p6` (918), `s02f34:p10` (468). Tệp final có 188 box, khớp lần xuất local đã nạp lại qua API.
- **QC sau sửa:** 9 box ngoại tuyến; E2 6/9. Đây là tín hiệu cần P4 kiểm trực tiếp, không được xem là xác nhận ground bằng ảnh chiếu.
- **Hành động:** Mở nhiều Car/Cyclist trên CVAT, xem đáy/đỉnh và mặt đường; nếu có thay đổi thì ghi trước/sau vào audit/fix log rồi chạy batch lại.
- **Giới hạn:** P1 chưa thao tác GUI cho mẫu QC; QC ngoại tuyến không xác nhận box còn lại đúng/sai.

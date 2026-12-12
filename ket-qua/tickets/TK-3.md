# TK-3 · Box ma Pedestrian bám cây và bụi ở lo5

- **Mã** TK-3
- **Lô** lo5
- **Mức đề xuất** chinh
- **Trạng thái** P4 đã xác nhận 5 box ảo và xuất bản sửa; chờ nhóm chốt phiên bản
- **Kiểu** E6 đã xác nhận theo ghi nhận P4; E2 là tín hiệu chọn mẫu
- **Hiện tượng** 7/10 Pedestrian có |đáy − nền| > 0,30 m trên 5 frame có Pedestrian. Trong 7 ca, 6 cao hơn và 1 thấp hơn nền. P4 mở 5 ca nổi và cả 5/5 là box ảo quanh cây hoặc bụi theo ghi nhận của P4. Ở một ca, camera cho thấy thân cây hoặc cột phía sau xe con.
- **Bằng chứng** Trung vị phần chênh có dấu +0,494 m (Car +0,143 m, Cyclist +0,026 m). P2 cũng báo 8/10 cờ E3, với chiều dài Pedestrian trung vị 0,982 m so với cận trên 0,90 m. Nền lấy từ vành lân cận, nên vỉa hoặc dốc có thể làm sai mốc. P3 đối chiếu tệp P4, xác nhận xóa đúng 5 ID và giữ nguyên các box còn lại. [Báo cáo](../model_defect_report.md) · [Nhật ký P4](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/83adac2/ket-qua/audit_log.csv)
- **Ví dụ** P4 xác nhận E6 ở `s02f33:p18` (124), `s01f18:p21` (487), `s05f19:p7` (885), `s05f19:p31` (754) và `s01f40:p29` (634). Số trong ngoặc là `pp_id`.
- **Tác động** Box ma làm lệch thống kê kích thước và độ cao của Pedestrian. Sau khi bỏ 5 box đã xác nhận, cờ E2 giảm từ 7/10 xuống 2/5.
- **Đề nghị** Kiểm riêng các Pedestrian còn lại; 3/5 vẫn ngoài Bảng 4.3. Dùng ảnh để xác minh vật thể trước khi áp phép dịch cả class.
- **Đã làm** P4 loại 5 box và xuất `lo5_fixed.json` trên `day25-p4` (182 → 177 box). P3 chạy lại batch với tệp đó, trung vị chênh nền +0,494 → −0,194 m; cờ L-SIZE còn. Hồ sơ QC trên main vẫn tham chiếu lo5 gốc. [Bản xuất P4](https://github.com/maawong-design/K5-L2-DAY25-Nhom4-Batch-Audit/blob/83adac2/ket-qua/lo5_fixed.json)

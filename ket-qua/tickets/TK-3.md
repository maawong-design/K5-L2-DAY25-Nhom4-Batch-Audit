# TK-3 · Cờ E2 tập trung ở Pedestrian lo5

- **Mã** TK-3
- **Lô** lo5
- **Mức đề xuất** chinh
- **Trạng thái** Mở, chờ kiểm CVAT
- **Kiểu** E2
- **Hiện tượng** 7/10 Pedestrian có |đáy − nền| > 0,30 m trên 5 frame có Pedestrian. Trong 7 ca, 6 cao hơn và 1 thấp hơn nền.
- **Bằng chứng** Trung vị phần chênh có dấu +0,494 m (Car +0,143 m, Cyclist +0,026 m). P2 cũng báo 8/10 cờ E3, với chiều dài Pedestrian trung vị 0,982 m so với cận trên 0,90 m. Nền lấy từ vành lân cận, nên vỉa hoặc dốc có thể làm sai mốc. Xem [báo cáo](../model_defect_report.md) và [nhật ký](../audit_log.csv).
- **Ví dụ** `s02f33:p18`, `pp_id=124`, 16,30 m, +1,065 m; `s05f19:p31`, `pp_id=754`, 22,37 m, +0,742 m.
- **Tác động** Sai mốc đáy có thể làm mất phần chân trong nhãn. Tập Pedestrian có 10 box nên cần xác nhận từng góc nhìn trước khi suy rộng.
- **Đề nghị** Xem góc cạnh/camera, phân biệt chân vật với mặt đường và vỉa; nếu cờ được xác nhận, kiểm lại cách ước lượng z cho Pedestrian.
- **Đã làm** P3 đọc lô theo phân công và chọn hai ca để bàn giao vòng mở box.

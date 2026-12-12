# Quyết định ban đầu · Nhóm 04 · Day 25

QC seed `04` (`random.seed("04")`): 60 box (lo1 10, lo2 9, lo3 12, lo4 8, lo5 12, lo6 9). Reviewer ghi trong `qc.csv` là P1 (Codex hỗ trợ). Đánh giá dùng ảnh camera chiếu theo calibration, crop LiDAR và số đo starter; đây là kiểm tra ngoại tuyến, không phải xác nhận mở đủ 60 annotation 3D trong giao diện CVAT.

| Lô | Quyết định | Batch sau sửa | QC lỗi nặng / chính | Căn cứ |
|---|---|---|---:|---|
| lo1 | Rework | L-Z, L-YAW, L-XY | 1 / 7 | QC thấy 6/10 box có dấu hiệu ghost E6; E2 lặp 5/10. Giữ hai Cyclist false positive P2 xác nhận đã xóa. Cần P4 mở lại các box E6 trước khi sửa hàng loạt. |
| lo2 | Release | L-XY | 1 / 2 | QC có lỗi size và một box Cyclist nghi sai lớp; chưa lặp đủ để trả cả lô. L-XY là tín hiệu tâm điểm LiDAR, không tự chứng minh box sai. |
| lo3 | Release | L-Z, L-YAW, L-XY | 0 / 4 | QC có E2 ở 2/12, không lặp quá ngưỡng; giữ hướng Cyclist gốc vì chưa xác minh đầu/đuôi. |
| lo4 | Rework | L-Z, L-SIZE, L-YAW, L-XY | 4 / 4 | 8/8 Car mẫu ngoài Bảng 4.3, E3 là lỗi lặp cùng class; chưa dùng bản scale thử vì biên xe chưa xác minh. |
| lo5 | Release | L-YAW, L-XY | 1 / 3 | L-SIZE không còn sau khi loại 7 Pedestrian false positive đã ghi log. QC có lỗi lẻ; giữ kết luận theo mẫu, chuyển các ca E6 sang ticket xác minh. |
| lo6 | Rework | L-Z, L-SIZE, L-YAW, L-XY | 4 / 3 | E2 lặp 6/9 mẫu sau khi xóa 4 ghost P4; cần xác minh offset z trên nhiều class/frame trước khi phát hành. |

Quyết định áp dụng quy tắc rubric: lỗi lặp cùng loại vượt 30% mẫu dẫn tới Rework; lỗi rải rác hoặc chỉ số batch chưa được ảnh xác nhận không tự động trả cả lô. T1 vẫn thiếu CSV v1 và job do Coach chỉ định, vì vậy phép so sánh chính thức chưa thể kết luận. Không có phản hồi Coach/T8 trong repo; chưa tạo `verdict_revised.json`.

## Giới hạn QC

QC này đủ 60 dòng, hash và ID khớp các file cuối tại thời điểm rút mẫu. Ảnh chiếu camera/crop LiDAR giúp sàng lọc, nhưng không thay thế việc P4 mở box 3D trong CVAT. Các box E6/E4 nghi vấn được giữ trong file nếu chưa có thao tác audit/fix tương ứng. Trước khi xem đây là bản đã xác minh đầy đủ, P4 cần mở các ca E6 của lo1, E4 lo2/lo3, E6 lo5/lo6 trên CVAT. Mỗi thành viên vẫn cần xác nhận exit ticket trong báo cáo cá nhân.

# Báo cáo nhóm · Day 25 · Nhóm 04 · L2

## Kết quả hiện tại

Nhóm đã chạy batch check trên sáu lô, lưu log T4, tạo 60 dòng QC seed `04`, cập nhật quyết định ban đầu và tạo slide PDF. QC được P1 (Codex hỗ trợ) làm ngoại tuyến bằng ảnh camera chiếu theo calibration, crop LiDAR và số đo starter; chưa mở đủ từng annotation 3D trong giao diện CVAT. Vì vậy đây là hồ sơ để Coach xem/chấm và chỉ ra các ca cần xác minh, chưa nên mô tả là đã được P4 kiểm duyệt CVAT đầy đủ.

| Lô | Số mẫu | nặng / chính | Quyết định |
|---|---:|---:|---|
| lo1 | 10 | 1 / 7 | Rework; E6 6/10 và E2 5/10, cần mở CVAT xác minh |
| lo2 | 9 | 1 / 2 | Release; lỗi size/sai lớp rải rác |
| lo3 | 12 | 0 / 4 | Release; E2 2/12, giữ yaw gốc |
| lo4 | 8 | 4 / 4 | Rework; Car E3 lặp 8/8 |
| lo5 | 12 | 1 / 3 | Release; đã xóa 7 Pedestrian false positive có log, L-SIZE không còn |
| lo6 | 9 | 4 / 3 | Rework; E2 6/9 sau khi xóa 4 ghost P4 |

## T1 và quy trình

T1 chạy PointPillars trên `s01f44`: 43 box ghép với pre-label lịch sử; snapshot Day 24 vòng 1 cho phép đo 42 giữ, 1 sửa, 0 xóa, 1 thêm, chi phí 1,5 so với 44 đơn vị vẽ mới. Đây là so sánh lịch sử dự thảo; CSV v1 và job T1 do Coach chỉ định vẫn chưa có trong repo, nên so sánh chính thức đang chờ đầu vào.

T4 ghi lại 15 lượt mở trong `audit_log.csv`: 4 của P2, 9 P4 xác nhận trực tiếp trên CVAT và 2 P1 hỗ trợ ngoại tuyến bằng camera projection/LiDAR, không thao tác GUI. `lo1_fixed.json`, `lo2_fixed.json`, `lo5_fixed.json`, `lo6_fixed.json` là các file fixed đã dùng để chạy lại batch và rút QC. Lo1/lo2 đã được P3 đối chiếu xuất cuối: lo1 bỏ hai Cyclist P2 xác nhận; lo2 bỏ đúng Car `s05f28:p16`, còn thay đổi hình học `s01f44:p27` chỉ khác 0,00262 m và nằm trong độ làm tròn. `lo3` và `lo4` giữ pre-label gốc; các bản thử xoay/scale chưa đủ bằng chứng để thay file cuối.

## Bàn giao P3/P4

- P3 chạy lại batch trên các tệp cuối và ghi đối chiếu vào audit/fix log. P4 xác nhận 5 false positive Pedestrian ở lo5 và 4 ghost ở lo6; hai box lo5 khác được P1 kiểm tra bằng ảnh chiếu/crop LiDAR và xóa trên tệp fixed. Tổng 7 box bị loại khỏi lo5, 4 khỏi lo6. [TK-2](../../ket-qua/tickets/TK-2.md) · [TK-3](../../ket-qua/tickets/TK-3.md)
- QC sau sửa vẫn phát hiện box nghi E6 ở lo1/lo5/lo6 và nghi E4 ở lo2/lo3. Đây là ca còn trong final file; cần P4 xác nhận trực tiếp trên CVAT trước khi sửa thêm. Lo4 Rework vì 8/8 Car mẫu ngoài Bảng 4.3.

QC phản ánh lỗi box còn sót trong mẫu, không tự sửa các ca đó. Các lỗi cùng loại lặp lại ở lo1/lo4/lo6 dẫn đến Rework; lỗi rải rác giữ Release kèm ticket. E7 chỉ là tín hiệu vì LiDAR có thể chỉ thấy một mặt xe. Không có phản hồi Coach/T8 trong repo nên chưa tạo `verdict_revised.json`.

## Trạng thái nộp

Hồ sơ đã có các tệp cấu trúc chính và báo cáo cá nhân theo TEAM.md. Trước khi mô tả bài là đã kiểm duyệt đầy đủ, P4 cần mở các box E6 lo1, E4 lo2/lo3 và E6 lo5/lo6 trong CVAT, xác nhận nhãn/đối tượng và cập nhật log nếu có sửa. Từng thành viên cũng cần xác nhận exit ticket của mình. LMS không kết nối trong phiên này; Coach cần nhận URL fork do thành viên nộp trên LMS.

## T7–T8 · Bản trình bày gửi Coach

`ket-qua/present.pdf` đã được tạo lại theo 60 mẫu QC và các quyết định ở trên. Repo chưa có đáp án hoặc phản hồi Coach, nên đây là phán quyết ban đầu; nhóm không tạo `verdict_revised.json` khi chưa có bằng chứng phản biện. Mỗi thành viên nộp URL fork này trên LMS bằng tài khoản cá nhân.

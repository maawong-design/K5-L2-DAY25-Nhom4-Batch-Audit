# Ghi chú script · Nhóm 04

Đầu ra tạo từ pre-label sáu lô bằng:

```powershell
python -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
```

`-X utf8` tránh lỗi in dấu tiếng Việt trong PowerShell. Script lọc box theo tầm ngang 50 m; vì vậy số box trong báo cáo có thể thấp hơn census `check_setup.py --counts`, vốn đếm mọi box trong pre-label.

## 1. Quy tắc và tín hiệu

- L-Z: class có ít nhất 5 box; cờ khi trung vị `z − h/2` lệch hơn 0,25 m so với đáy tham chiếu. Box-level E2 dùng ground ước lượng quanh box, cờ khi độ lệch tuyệt đối >0,30 m.
- L-SIZE: class có ít nhất 5 box; cờ khi trung vị một chiều dài/rộng/cao nằm ngoài khoảng class ở Bảng 4.3. E3 box-level dùng điều kiện nằm ngoài các khoảng đó.
- L-XY: class có ít nhất 5 box đủ điểm; cờ khi trung vị khoảng cách Euclid 3D giữa tâm box và trọng tâm điểm trong box >0,30 m. Box-level E7 dùng cùng ngưỡng.
- L-YAW: chỉ sàng lọc Cyclist có Car gần nhất trong 8 m cùng frame; cần ít nhất 5 cặp và có ít nhất một cặp lệch yaw >135°. Tỉ lệ và tối đa 3 ví dụ được ghi trong JSON. Đây không phải E1 đã xác nhận; cần xem camera ít nhất 2 trường hợp.
- Box flags hiện đo được: E2 (độ cao), E3 (kích thước ngoài Bảng 4.3), E6 (dưới 5 điểm trong box, chỉ là ứng viên box ma), E7 (lệch tâm điểm). E1/E4/E5/E8 được để `null` trong bảng class vì script không thể kết luận các lỗi đó từ dữ liệu này.

Kết quả thực chạy: 1.657 cờ box tổng cộng — E2: 400, E3: 422, E6: 50, E7: 785. Cờ cả lô: L-Z ở lo1, lo3, lo4, lo6; L-SIZE ở lo4, lo5, lo6; L-YAW ở lo1, lo3, lo4, lo5, lo6; L-XY ở cả sáu lô. Đây là danh sách ưu tiên kiểm tra, chưa phải chẩn đoán hay quyết định.

Ví dụ bằng chứng trong số liệu: lo4 Car có trung vị dài/rộng/cao 3,54/1,49/1,27 m và 0% box Car nằm trong Bảng 4.3; lo6 Car có trung vị đáy −1,230 m so với tham chiếu −1,74 m (lệch +0,510 m). Cần mở box/đối chiếu point cloud trước khi quy lỗi và sửa.

## 2. Cảnh báo nhầm

Chưa xác định được cảnh báo nhầm nào vì nhóm chưa mở box kiểm tra các ứng viên. Không coi số cờ hoặc danh sách L-* là tỷ lệ false positive. Các tín hiệu cần thận trọng gồm L-XY (điểm trong box có thể phân bố lệch do che khuất), E6 (vật thật ở xa/che khuất cũng có thể ít điểm), và L-YAW (Cyclist có thể hướng khác Car gần nhất). P3 ghi kết quả xác minh vào `audit_log.csv` sau khi xem.

## 3. Điểm script bỏ sót và cách bù

- Không phát hiện vật có thật nhưng thiếu box (E5), box sai class (E4), hoặc nhãn occlusion sai (E8); cần mở CVAT và xem camera/point cloud.
- Không thể xác nhận E1 chỉ từ so sánh yaw Cyclist–Car lân cận; đó là L-YAW signal, không phải heading ground truth.
- E6 dùng ngưỡng ít hơn 5 điểm để chọn ứng viên, không chứng minh box ma. Xác minh thủ công trước khi xóa.
- E3 đang kiểm tra khoảng Bảng 4.3; do không có kích thước chuẩn đơn trị cho mọi đối tượng, script chưa tách riêng phép đo “lệch >15%” với tham chiếu nominal. Các trường hợp còn trong bảng nhưng đáng ngờ cần xem thủ công.
- `ground_z` có thể không ước lượng được khi vòng điểm đất quá thưa; điểm trong box có thể thiếu do vật bị che. Báo cáo số mẫu hợp lệ và không xem giá trị thiếu là đạt.
- Yaw cần xem camera ít nhất 2 trường hợp. Với mọi cảnh báo L-*, nhóm chọn tối đa 3 ứng viên khác frame để kiểm tra theo kế hoạch; chỉ sau xác minh mới quyết định sửa cả lô.

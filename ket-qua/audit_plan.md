# Kế hoạch kiểm định · Nhóm 04

> **Kế hoạch P1 của Mai Văn Phong · nhóm 04 · L2.** Đây là tiêu chí kiểm định được đăng ký trước khi xem box; không phải kết quả quan sát. Số lượt T1 bên dưới là số lượt được ghi nhận trong repo tại thời điểm lập kế hoạch; nếu thành viên đã mở box của sáu lô ngoài repo, phải cộng vào trước khi tiếp tục kiểm tra.

## 1. Giả thuyết có thể bác bỏ

- **H1 · L-Z (độ cao):** có ít nhất một cặp lô/class đủ mẫu (n ≥ 5) có trung vị đáy box (`z − h/2`) lệch quá 0,25 m so với đáy tham chiếu theo class. Bác bỏ cho cặp lô/class đó nếu độ lệch trung vị ≤ 0,25 m; trước khi quy lỗi cả lô, đối chiếu thêm với `ground_z` và mở box xác nhận. Với từng box, dùng E2 khi đáy box cách mặt đất cục bộ > 0,30 m theo quy tắc starter.
- **H2 · L-SIZE (kích thước):** có ít nhất một lô/class đủ mẫu (n ≥ 5) có trung vị dài/rộng/cao nằm ngoài khoảng kích thước Bảng 4.3. Bác bỏ cho cặp lô/class đó nếu cả ba trung vị nằm trong khoảng. Box-level vẫn ghi E3 khi kích thước lệch >15% hoặc ra ngoài khoảng tham chiếu; chỉ kết luận lỗi lặp cả lô nếu box mở xác nhận cùng class và cùng chiều sai lệch.
- **H3 · L-XY (lệch tâm):** có ít nhất một lô/class đủ mẫu (n ≥ 5) có trung vị khoảng cách giữa tâm box và tâm các điểm LiDAR nằm trong box >0,30 m. Bác bỏ nếu trung vị ≤0,30 m; nếu point cloud thưa khiến phép đo không tin cậy thì ghi hạn chế, không suy diễn thành lỗi.
- **H4 · tín hiệu L-YAW cần xác nhận:** với từng Cyclist, tìm Car gần nhất trong cùng frame, cách tâm không quá 8 m; tính góc lệch vòng tròn `min(|yaw_cyclist − yaw_car|, 360° − |yaw_cyclist − yaw_car|)`. Một cặp là tín hiệu khi lệch **lớn hơn 135°**. Batch chỉ được gắn cờ xem xét khi có ít nhất 5 cặp hợp lệ và có ít nhất 1 tín hiệu (tỉ lệ >0); ghi cả tử số, mẫu số và tỉ lệ. Không có Car trong 8 m thì không tính box đó vào phép so sánh. Đây chỉ là tín hiệu để chọn box xem; phải kiểm tra ảnh camera ít nhất 2 trường hợp trước khi kết luận hoặc sửa hướng cả lô.

Các ngưỡng trên là tiêu chí kiểm định đã đăng ký trước khi xem box, không phải kết quả quan sát. **n ≥ 5** là mức tối thiểu nhóm chọn để không kết luận theo class quá thưa; đây không phải ngưỡng Coach quy định. H1 dùng **0,25 m** vì đó là ngưỡng cảnh báo median-base đang có trong starter; mã nguồn ghi đây là placeholder, nên script note cần nêu đây là lựa chọn của nhóm. E2 là phép đo khác: đáy từng box so với mặt đất cục bộ, cờ khi **>0,30 m**. H2 dùng khoảng kích thước class ở Bảng 4.3; tiêu chí batch là trung vị class nằm ngoài một trong các khoảng. README mô tả E3 là kích thước lệch >15% **hoặc** ngoài Bảng 4.3; bản script hiện thực hóa nhánh ngoài Bảng 4.3, còn chưa có kích thước nominal thống nhất để đo nhánh >15% nằm bên trong khoảng. Ghi giới hạn này trong `script_note.md`; không coi cảnh báo E3 là xác nhận. H3 dùng khoảng cách Euclid 3D giữa tâm box và trọng tâm các điểm LiDAR trong box; **>0,30 m** lấy từ ngưỡng E7. H4 dùng **>135°** và bán kính **8 m** theo hướng dẫn lab; camera là bước xác minh bắt buộc, không phải ngưỡng thống kê.

## 2. Thống kê sẽ tính

Chạy trên đủ sáu lô, theo class, trong bán kính ngang 50 m; so sánh class giữa các lô, với tham chiếu trong README/Bảng 4.3 và với point cloud cùng frame.

| Chỉ số | Theo class | Đối chiếu | Dùng để |
|---|---|---|---|
| Số box và tỉ lệ từng class | Từng lô | Giữa sáu lô | Chọn nhóm có đủ mẫu; không suy diễn khi n < 5 |
| Trung vị dài/rộng/cao; tỉ lệ box trong Bảng 4.3; tỉ lệ E3 | Từng lô | Bảng 4.3 và các lô khác | H2, dấu hiệu L-SIZE |
| Trung vị đáy box `z − h/2` | Từng lô | Đáy tham chiếu theo class trong README và `ground_z` cục bộ | H1, dấu hiệu L-Z |
| Trung vị độ lệch tâm box với tâm điểm LiDAR trong box | Từng lô | Các lô khác; ngưỡng E7 0,30 m | H3, dấu hiệu L-XY |
| Tỉ lệ box bị cờ theo E1–E8; số box thiếu điểm trong box | Từng lô/class | Các lô khác và xác minh CVAT | Tìm box cần kiểm tra; cờ lẻ không tự động chứng minh lỗi cả lô |
| Tỉ lệ Cyclist lệch yaw >135° so với Car gần nhất trong 8 m | Từng lô | Các lô khác; camera | H4, chỉ là tín hiệu cho đến khi xem camera |

### Kiểm kê đầu vào đã xác nhận (chỉ đếm, chưa mở xem box)

Lấy bằng `python -X utf8 check_setup.py --data data --counts` sau khi giải nén. Mỗi lô có 6 frame. Các số dưới đây là số box pre-label theo class, không phải số box đã kiểm định và không cho biết chất lượng nhãn.

### Mẫu ngẫu nhiên 24 frame từ Data-VF

Theo yêu cầu nhóm, đã lấy mẫu 24 frame LiDAR từ 300 file `.bin` có trong `Data-VF/sequence_01`–`sequence_05`, dùng `random.Random("04")` trên danh sách đường dẫn đã sắp xếp. Danh sách và seed được lưu tại [`day24_frame_sample.csv`](day24_frame_sample.csv). ID trong file là timestamp của dữ liệu VF, chưa phải alias `sSSfII` của task CVAT. Mẫu này **không thay thế** yêu cầu T1: chọn một frame Day 24 có CSV v1 tương ứng. Cần map timestamp sang frame/CSV Day 24 trước khi chạy phép đo T1.

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 |

## 3. Ngân sách mở box: tối đa 40 lượt cho cả nhóm

Đề xuất tối đa 5 lượt mỗi lô cho hai vòng kiểm tra (3 lượt xác minh/tầm soát có mục tiêu và 2 lượt kiểm tra độc lập/sau sửa), tổng 30; giữ 10 lượt dự phòng chung. Lượt T1 nào thuộc 6 lô này phải trừ vào ngân sách. Trước khi push, Trường và Phong cần đếm lượt `opened=Y` trong T1 để điền cột T1 và giảm phần dự phòng tương ứng. Nếu T1 đã dùng hơn 10 lượt hoặc tổng vượt dự toán, chia lại ngân sách trước khi xem tiếp.

| Lô | T1 đã mở* | Vòng 2: xác minh/tầm soát | Vòng 3: kiểm tra độc lập/sau sửa | Dự phòng riêng | Phân bổ cơ bản |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 ghi nhận* | tối đa 3 | tối đa 2 | 0 | tối đa 5 |
| lo2 | 0 ghi nhận* | tối đa 3 | tối đa 2 | 0 | tối đa 5 |
| lo3 | 0 ghi nhận* | tối đa 3 | tối đa 2 | 0 | tối đa 5 |
| lo4 | 0 ghi nhận* | tối đa 3 | tối đa 2 | 0 | tối đa 5 |
| lo5 | 0 ghi nhận* | tối đa 3 | tối đa 2 | 0 | tối đa 5 |
| lo6 | 0 ghi nhận* | tối đa 3 | tối đa 2 | 0 | tối đa 5 |
| **Cộng** | **0 ghi nhận*** | **tối đa 18** | **tối đa 12** | **dự phòng chung: 10** | **tối đa 40** |

\* `0 ghi nhận` nghĩa là chưa có `audit_log.csv`/lượt mở nào trong repo khi lập kế hoạch; P1 cần hỏi các thành viên xem có mở box của sáu lô ngoài repo không trước khi bắt đầu. Chỉ tính lượt T1 mở box thuộc các lô `lo1`–`lo6`; box của frame Day 24 riêng không tính. Nếu đã có lượt mở ngoài repo, trừ từng lượt khỏi dự phòng 10 trước khi kiểm tra tiếp; nếu hơn 10 thì chia lại ngân sách. Không mở quá 3 box bổ sung để xác nhận một nghi ngờ lỗi cả lô; số đó lấy trong phần lượt đã phân cho lô, không cộng ngoài 40. Ghi mọi lần mở, kể cả mở lại, vào `audit_log.csv` với reviewer là mã vai. Tránh chọn trùng box giữa các vòng nếu có thể.

**Cách chọn box:** theo từng lô, chọn tối đa 3 box từ cảnh báo có bằng chứng rõ nhất, ưu tiên khác frame và class có đủ mẫu; nếu không có cảnh báo thì lấy mẫu đại diện thay vì gán lỗi. Dùng tối đa 2 box khác để xác minh sau sửa; lô không sửa thì dùng chúng làm kiểm tra độc lập. Dự phòng 10 lượt được P1 phân bổ sau khi thấy kết quả script và trừ các lượt T1 đã dùng. Ghi cách chọn thực tế và mọi thay đổi có giờ/lý do.

## 4. Điều kiện dừng và kết luận

- Cờ từ script chỉ là dấu hiệu. Mở tối đa 3 box để xác nhận cùng một lỗi lặp; xem góc bên/ảnh camera khi cần. Nếu box xác nhận không nhất quán, không áp dụng sửa cả lô; ghi cảnh báo nhầm hoặc giữ Hold nếu bằng chứng chưa đủ.
- Chỉ áp dụng phép sửa đồng nhất cho cả lô khi số đo cho thấy cùng hướng sai lệch và box xác nhận ủng hộ. Ghi tham số, phạm vi, số box và chỉ số trước/sau trong `fix_log.csv`.
- Sau phép sửa, mở ít nhất 2 box khác để xác minh. Chạy lại `batch_checks.py` trên dữ liệu sau sửa. Nếu chỉ số xấu đi, hoàn tác hoặc thử bản tạm; không giữ bản làm kết quả cuối.
- Phân biệt lỗi lẻ (box ma/thiếu box hoặc lỗi xuất hiện rải rác) với lỗi cả lô. Ghi lỗi lẻ vào ticket, không dùng riêng chúng để kết luận cả lô hỏng.
- Chọn Release/Hold/Rework theo bằng chứng sau sửa và QC. Hold khi bằng chứng/mẫu chưa đủ; Rework khi lỗi cả lô còn tồn tại và nhóm không sửa được; lỗi chung của model nhưng lô dùng được sau sửa vẫn có thể Release và báo model riêng.

## 5. Thay đổi sau khi push kế hoạch

- thay đổi 15:51: ghi rõ L-YAW chỉ là cờ sàng lọc khi có ≥5 cặp Cyclist–Car và ít nhất một cặp lệch >135°, vì cần khóa quy tắc batch trước khi chạy script; vẫn bắt buộc xem camera ít nhất 2 trường hợp.
- thay đổi 15:53: làm rõ E3 hiện kiểm tra ngoài khoảng Bảng 4.3; chưa có nominal class thống nhất để đo riêng nhánh lệch >15% còn bên trong khoảng, vì cần mô tả đúng giới hạn đã thấy khi chạy T3.

## Đầu vào còn thiếu cho các bước tiếp theo

1. Trước lượt mở box đầu tiên, P3 hỏi nhóm xem có lượt mở sáu lô nào đã thực hiện ngoài repo; nếu có, trừ vào dự phòng trước khi mở tiếp.
2. Dùng mã nhóm `04` trong lệnh T1/T6 và seed chuỗi `"04"` cho QC.
3. Để hoàn tất T1, cần CSV Day 24 v1 và mapping timestamp → frame `sSSfII`. Mẫu 24 frame ở trên chỉ là dữ liệu LiDAR thô, chưa có nhãn đối chiếu.

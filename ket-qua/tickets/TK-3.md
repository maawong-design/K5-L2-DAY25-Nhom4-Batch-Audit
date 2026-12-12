# TK-3 · Pedestrian ghost box ở lo5

- **Mã / lô:** TK-3 / lo5
- **Trạng thái:** P4 xóa 5 ghost đã xác nhận trên CVAT; P1 hỗ trợ xóa thêm 2 box sau camera projection/crop LiDAR ngoại tuyến. Còn ca E6 trong mẫu cần P4 xác nhận.
- **Bằng chứng:** P4 xác nhận E6 ở `s02f33:p18` (124), `s01f18:p21` (487), `s05f19:p7` (885), `s05f19:p31` (754), `s01f40:p29` (634). P1 ghi thêm `s02f33:p4` và `s04f13:p26`, có chú thích rõ không mở CVAT GUI.
- **File sau sửa:** 175 box; task local được tái tạo, export API khớp số box/hình học. Batch không còn L-SIZE; còn L-YAW và L-XY.
- **QC sau sửa:** 12 box ngoại tuyến, có 2 E6; một ca Pedestrian `s01f40:p23` chiếu lên cây/bụi trong khi người gần đó ở ngoài box. Chưa xóa ca này vì cần P4 xác nhận trong CVAT.
- **Hành động:** P4 mở `s01f40:p23` và các ca E2 còn lại trên giao diện 3D, xác nhận object/ground rồi cập nhật log và export nếu sửa.

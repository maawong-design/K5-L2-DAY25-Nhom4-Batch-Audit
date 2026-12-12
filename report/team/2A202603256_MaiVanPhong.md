# Báo cáo cá nhân · 2A202603256 · Mai Văn Phong · P1

## Phần việc

Điều phối kế hoạch, ngân sách và quyết định của nhóm. Đăng ký trước các ngưỡng trong `ket-qua/audit_plan.md`; đối chiếu kết quả sau sửa với QC 60 mẫu; ghi quyết định ban đầu trong `ket-qua/decision.md` và `ket-qua/diagnosis.json`. QC ngoại tuyến do Codex hỗ trợ P1, dùng ảnh camera chiếu calibration và crop LiDAR; chưa xác minh trực tiếp từng box trên CVAT GUI.

## Exit ticket

1. Lỗi cả lô lặp trên cùng class/chiều sai lệch, còn lỗi lẻ chỉ ở một vài box. Ví dụ lo4 L-SIZE: Car ngoài Bảng 4.3 ở 8/8 box QC; số đo và frame nằm trong `qc.csv`.
2. Giữ sửa khi phép sửa cải thiện chỉ số trên nhiều box độc lập và biên vật khớp ảnh; hoàn tác khi chỉ cải thiện heuristic nhưng không xác nhận được vật. Ở lo4 scale thử 1,15 đưa 61/135 Car vào Bảng 4.3, nhưng E3 vẫn 74/135 và E7 tăng 120/126 lên 128/132 nên nhóm giữ file gốc.
3. Nếu chỉ còn 7 box đủ điều kiện, chọn Hold, ghi `qc_shortfall` trong `diagnosis.json` và giữ rõ số lượng/mẫu đã xem trong `decision.md`.

## Tự đối chiếu

Bản nháp dựa trên tệp và số liệu hiện có. Cần P1 đọc lại quyết định lo5 sau khi P4 bổ sung đủ mẫu Pedestrian và điền một điều cá nhân bỏ sót sau khi Coach công bố đáp án.

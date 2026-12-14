# Báo cáo cá nhân — Nguyễn Công Quý (2A202603149)

## 1. Thông tin thành viên

- Họ tên: Nguyễn Công Quý
- MSSV: 2A202603149
- Email: Chưa khai báo
- Bí danh & vai trò trong nhóm: P4 · Trưởng QC (sở hữu `ket-qua/qc6.csv` và `ket-qua/decision.md`, kiểm mỗi nhận định có một con số)
- Nhánh Git phụ trách: `feat/p4-quy-qc-decision`
- Sequence CVAT phụ trách trên máy: `sequence_04`

## 2. Phân tích theo vai trò

Bản tổng hợp từ số liệu nhóm, cần thành viên xác nhận phần cá nhân. Các quan sát CVAT thuộc về người ghi trong nhật ký.

Track 5 của 04 có CV bằng 0 nhưng dài 9,50 m trong 20 frame. Kích thước ổn định vẫn có thể sai. Cụm điểm dọc chỉ khoảng 4,77 m nên cần kiểm lớp xe trước khi sửa. Track 90 có 0 điểm suốt f4–11, vượt điều kiện dưới 10 điểm trong 3 frame. Chưa có lượt ảnh của P4 trong nhật ký. Cả hai track giữ Hold.

QC6 tách riêng camera và lỗi nhãn. 01 cam03 lệch cả xe đỗ và xe chạy (18,71 và 20,53 px), còn 03 cam05 chủ yếu lệch xe chạy (1,93 và 12,48 px). Đối chứng này giúp giới hạn phần cần sửa. Xem ket-qua/qc6.csv và ket-qua/decision.md.

## 3. Exit ticket đề xuất

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lỗi gì?** Nghi đồng bộ SNS vì xe đỗ vẫn khớp. Đối chiếu timestamp và thứ tự ghép trước khi kết luận. Nếu lỗi nằm ở ghép ảnh, chuyển PRC.

2. **Vì sao khóa ngưỡng trước sequence 05?** Để quyết định Hold và Rework của tập kiểm tra dùng cùng tiêu chí với bốn sequence trước, tránh chọn lại ngưỡng có lợi cho kết quả.

3. **Phân biệt hai nguyên nhân của cờ 80 m/s bằng một lượt xem thế nào?** Xem một ảnh ở vị trí mới và so cụm LiDAR. Nếu hai hộp vẫn ôm hai xe nhưng đổi danh tính, sửa ID. Nếu hộp trượt ra ngoài cụm điểm, kiểm lại tọa độ tâm. Giữ Hold nếu xe bị che.

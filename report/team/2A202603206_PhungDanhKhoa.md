# Báo cáo cá nhân — Phùng Danh Khoa (2A202603206)

## 1. Thông tin thành viên

- Họ tên: Phùng Danh Khoa
- MSSV: 2A202603206
- Email: Chưa khai báo
- Bí danh & vai trò trong nhóm: P5 · Điều phối & Báo cáo (canh giờ `timer-lab-27.html`, soát `labkit`, 5 slide `ket-qua/present.pdf`, `report/team/group_report.md`, tùy chọn +10đ bonus CVAT)
- Nhánh Git phụ trách: `feat/p5-khoa-slide-report`
- Sequence CVAT phụ trách trên máy: `sequence_05`

## 2. Phân tích theo vai trò

Bản tổng hợp từ số liệu nhóm, cần thành viên xác nhận phần cá nhân. Các quan sát CVAT thuộc về người ghi trong nhật ký.

Báo cáo nhóm tách 8 cờ khỏi 6 cờ đã xem. Hai cờ tốc độ 84 m/s là một lần tráo ID nên mẫu xác nhận có 5 sự kiện. Với 10/30 lượt đã dùng, hàng đợi còn 2 dòng trên 8 dòng thực hành. Chưa có lượt xem ảnh của P5 trong nhật ký.

Khi trình bày, cần so hai nhóm xe trên đúng đoạn lỗi. Ở cam05 của 03, trung vị xe chạy toàn chuỗi là 9,59 px, trong f0–9 đạt 12,48 px. Ngưỡng 6 px áp dụng cho chênh lệch theo frame, không áp cho từng xe. Xem ket-qua/present.pdf và ket-qua/cvat_features.md.

## 3. Exit ticket đề xuất

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lỗi gì?** Xe chạy lệch riêng khiến đồng bộ là giả thuyết ưu tiên. Ghi SNS nếu cảm biến lệch thời gian hoặc PRC nếu chọn sai ảnh. 10 px chưa đủ để suy ra độ trễ khi chưa biết độ sâu.

2. **Vì sao khóa ngưỡng trước sequence 05?** Tag lưu mốc so sánh để người khác biết chính xác cấu hình nào đã tạo kết quả 05. Dùng 05 chọn cấu hình sẽ làm mất tính độc lập của phép thử.

3. **Phân biệt hai nguyên nhân của cờ 80 m/s bằng một lượt xem thế nào?** Hai khả năng là tráo ID và đặt sai hộp. Chọn góc nhìn rõ hai vị trí tại frame sau. So ảnh với đường đi trước đó và cụm điểm để xem ID bám sang xe khác hay tâm hộp nằm sai chỗ.

# Báo cáo cá nhân — Trần Đình Quang Vinh (2A202603041)

## 1. Thông tin thành viên

- Họ tên: Trần Đình Quang Vinh
- MSSV: 2A202603041
- Email: Chưa khai báo
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh & Script (`labkit --health`, `scripts/fusion_checks_l2.py` Nhánh B/C, `flags_01..04.csv`, `flags_holdout.csv`, `check_report.md`)
- Nhánh Git phụ trách: `feat/p2-vinh-script-checks`
- Sequence CVAT phụ trách trên máy: `sequence_02`

## 2. Phân tích theo vai trò

Bản tổng hợp từ số liệu nhóm, cần thành viên xác nhận phần cá nhân. Các quan sát CVAT thuộc về người ghi trong nhật ký.

Hai luật bổ sung kiểm tra mức giảm điểm trên 70% và đáy hộp cao hơn trung vị 0,30 m trong ít nhất hai frame. Kiểm thử biên 100 xuống 30 điểm phát hiện lỗi làm tròn. Công thức mới so trực tiếp tỷ lệ điểm mất, nên đúng 70% không phát cờ.

Ở sequence 02, ngưỡng 4 px trong một frame cho hai cảnh báo tại f1. Cấu hình 6 px trong 3 frame loại cả hai và vẫn bắt đủ f0–9 ở 03 cam05. P2 chưa có lượt xem ảnh ghi trong nhật ký. Đối chứng từ P3 cho thấy track 7 lệch 18,36 px trên cam05 nhưng chỉ 1,78 px trên cam01 tại f0. Độ dốc hồi quy 2,166 px/(m/s) ở đoạn lỗi củng cố giả thuyết đồng bộ.

Các tệp liên quan gồm scripts/fusion_checks_l2.py, scripts/camera_summary.py, ket-qua/check_report.md và năm bảng cờ. Lần chạy 05 sau tag 81fa60c sinh 3 cờ.

## 3. Exit ticket đề xuất

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lỗi gì?** Kiểm độ trễ camera–LiDAR. Khi xe đứng yên, dịch chuyển trong khoảng trễ gần 0. Với xe chạy, sai số tăng theo vận tốc. Dùng SNS cho lệch đồng hồ, PRC cho ghép sai frame.

2. **Vì sao khóa ngưỡng trước sequence 05?** Khóa mã và ngưỡng để kết quả trên tập mới phản ánh khả năng áp dụng quy tắc. Điều chỉnh sau khi biết kết quả sẽ gây rò rỉ thông tin.

3. **Phân biệt hai nguyên nhân của cờ 80 m/s bằng một lượt xem thế nào?** 80 m/s tương ứng 8 m trong 0,1 s. Mở ảnh tại frame sau cú nhảy và so với quỹ đạo số trước đó. Hộp ôm đúng xe khác kèm đổi vị trí hai ID gợi ý tráo ID. Hộp nằm xa cụm điểm gợi ý sai tâm.

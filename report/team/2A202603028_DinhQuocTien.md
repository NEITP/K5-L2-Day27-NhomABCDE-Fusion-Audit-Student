# Báo cáo cá nhân — Đinh Quốc Tiến (Lead) (2A202603028)

## 1. Thông tin thành viên

- Họ tên: Đinh Quốc Tiến (Lead)
- MSSV: 2A202603028
- Email: 101045359+NEITP@users.noreply.github.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline & Lead (chốt `thresholds.yaml`, tích hợp `main`, tag `lock-d27` & nộp cuối)
- Nhánh Git phụ trách: `feat/p1-tien-guideline-lead`
- Sequence CVAT phụ trách trên máy: `sequence_01`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: ...
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): ...
- Một lần đổi ý khi thấy số liệu mới: ...
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: ...

## 3. Bằng chứng

- Các tệp / dòng phụ trách trong `ket-qua/`: `TEAM.md`, `ket-qua/thresholds.yaml` (6 ngưỡng kèm `# lý do:`), tag `lock-d27`

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - **Trả lời:** Nhiều khả năng là **lỗi đồng bộ thời gian (time-sync)** giữa ảnh camera và LiDAR/cuboid. Vì xe đỗ có vận tốc `v = 0` nên chênh lệch thời gian `Δt` không làm dịch hình chiếu, còn xe đang chạy đã đi thêm `v · Δt` khiến cuboid trượt khỏi thân xe `~10 px` (tăng theo tốc độ). Nếu là lỗi calibration thì cả xe đỗ lẫn xe chạy phải lệch cùng một khoảng như nhau. **Mã nguyên nhân gốc:** **`SNS`** hoặc **`PRC`** (theo `RUBRIC.md`, lỗi đồng bộ chấp nhận cả hai mã này).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - **Trả lời:** `sequence_05` là **tập kiểm tra độc lập (hold-out)** dùng để đánh giá khả năng tổng quát hóa của bộ ngưỡng/luật xây dựng từ `sequence_01..04`. Nếu chỉnh ngưỡng sau khi đã xem kết quả `sequence_05` sẽ gây **rò rỉ dữ liệu / quá khớp vào tập kiểm tra (overfitting)**, làm sai lệch đánh giá precision và tỷ lệ cờ sai thực tế. Gắn tag `lock-d27` giúp cố định ngưỡng trước khi nhận hold-out để Coach chấm khách quan trên đúng cấu hình đã cam kết.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - **Trả lời:** Với nhịp `0,1 s/frame`, tốc độ `80 m/s` tương đương tâm cuboid nhảy `~8 m` chỉ sau 1 frame. **Hai nguyên nhân có thể:** (a) **Tráo/nhảy ID (`ID switch`, mã `LBL`)** — `track_id` của xe con nhảy sang gán nhầm cho một xe khác ở làn/vị trí khác; hoặc (b) **Lỗi đặt hộp / box ma (`bad box` hoặc `ghost`, mã `LBL`/`MDL`)** — hộp 3D ở frame đó bị đặt sai vị trí vào khoảng trống (không gắn với xe thật) hoặc sinh hộp giả rồi frame sau quay lại vị trí cũ. **Một lượt mở ảnh để phân biệt:** Mở đúng ảnh camera tại frame xảy ra bước nhảy (`frame_to`) cho `track_id` đó (tốn 1 lượt trong quỹ 30) — nếu hộp chiếu **ôm khít một chiếc xe thật khác** (khác màu/kiểu xe/vị trí so với xe ở `frame_from`) thì là **ID switch**; nếu hộp nằm **lệch vào khoảng trống không có xe thật hoặc không có cụm điểm LiDAR** thì là **bad box / box ma**.

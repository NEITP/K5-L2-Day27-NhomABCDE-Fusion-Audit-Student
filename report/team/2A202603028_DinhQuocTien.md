# Báo cáo cá nhân — Đinh Quốc Tiến (Lead) (2A202603028)

## 1. Thông tin thành viên

- Họ tên: Đinh Quốc Tiến (Lead)
- MSSV: 2A202603028
- Email: 101045359+NEITP@users.noreply.github.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline & Lead (chốt `thresholds.yaml`, tích hợp `main`, tag `lock-d27` & nộp cuối)
- Nhánh Git phụ trách: `feat/p1-tien-guideline-lead`
- Sequence CVAT phụ trách trên máy: `sequence_01`

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ (`ket-qua/thresholds.yaml`):** Giữ nguyên `calib_deg: 0.5` theo tiêu chí lô và chốt đủ 6+1 ngưỡng dựa trên phân bố tất cả `41` track (`767` bước chuyển frame) trên `sequence_01..04`: `calib_min_frames: 3` (lọc nhiễu đơn lẻ 1 frame của `seq02`, bắt gọn lỗi kéo dài `12` frame `seq01 cam03` và `10` frame `seq03 cam05`), `moving_px: 6.0` (trên ngưỡng nhiễu cực đại `4.5 px` của `seq02` sạch, dưới xa biên độ lỗi đồng bộ `6.3–13.8 px`, trung vị `9.7 px` của `seq03 cam05 f0–9`), `moving_speed_ms: 1.5` (tách cụm `25` track đỗ `0.00–0.75 m/s` và `16` track chạy `6.77–13.36 m/s`), `size_cv: 0.05` (`40/41` track `≤ 0.021`, chỉ `seq01 track 3` đạt `0.111`, trôi dài `+25%`), `yaw_jump_deg: 120` (`40/41` track `0.0°`, chỉ `seq03 track 2` lật `180.0°`), `v_max_car_ms: 35` (`765/767` bước `≤ 14.1 m/s`, `2` bước tráo ID nhảy `84.4–84.5 m/s`), `no_support_frames: 3` (`40/41` track `≥ 336` điểm LiDAR mỗi frame, chỉ `seq04 track 90` đạt `0` điểm suốt `8` frame).
- **Một cờ đã kiểm tra và đối chiếu (`sequence_01`):** Cờ `calib_step` trên `sequence_01 / cam03 / frame 8–19` (độ lệch trung vị `1.10° > 0.5°`) — **đúng lỗi calibration (`SNS`)**, vì từ `frame 0–7` cả xe đỗ (`1.8 px`) lẫn xe chạy (`3.1 px`) đều khớp tốt, nhưng từ `frame 8–19` cả hai nhóm đồng loạt nhảy lệch tương đương nhau (xe đỗ `18.7 px`, xe chạy `20.5 px`). Ngoài ra trên `sequence_01` còn cờ `size_drift` tại `track 3 / frame 10–19` (`l` phình `+25%`, `size_cv = 0.111`, đúng lỗi nhãn `LBL`). *(Lưu ý: đã kiểm định lượng từ LiDAR/projection trên `data/sequence_01`; khi bật CVAT ≥ v2.84.0 mở job `D27-NhomABCDE-seq01` tại `frame 8` và `frame 10` để xác nhận trực quan và gửi P3 ghi `audit_log.csv`.)*
- **Một lần đổi ý khi thấy số liệu mới:** Ban đầu dự định giữ mặc định `v_max_car_ms: 50` và thử hạ `moving_px` xuống `4.0 px` cho nhạy hơn; sau khi đọc phân bố cả 4 sequence đã đổi ý hai điểm: (1) siết `v_max_car_ms` từ `50` xuống **`35 m/s`** (`126 km/h`) vì `765/767` bước thực tế chỉ `≤ 14.1 m/s` — giảm ngưỡng vẫn dư an toàn `2.5×` nhưng bắt được thêm tình huống tráo ID giữa hai xe đỗ cách nhau `4–5 m` (`40–50 m/s`) trên hold-out `sequence_05`; (2) không hạ `moving_px` dưới `6.0 px` vì `sequence_02` sạch có nhiễu đơn lẻ `4.5 px` (`cam03 f1`) và `4.3 px` (`cam05 f1`), giữ `moving_px: 6.0` kết hợp `calib_min_frames: 3` đảm bảo `0` cờ giả trên chuỗi sạch.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** So sánh trực tiếp sai lệch chiếu trung vị giữa **nhóm xe đỗ** và **nhóm xe chạy** trên cùng một camera: lỗi **calibration (`SNS`)** làm cả xe đỗ lẫn xe chạy lệch cùng biên độ và giữ bước nhảy từ một frame trở đi (ví dụ `seq01 cam03 f8–19`: xe đỗ `18.7 px` ≈ xe chạy `20.5 px`), trong khi lỗi **đồng bộ thời gian (`SNS`/`PRC`)** giữ xe đỗ khớp ảnh và chỉ làm xe chạy lệch mạnh theo tốc độ (ví dụ `seq03 cam05 f0–9`: xe đỗ `1.9 px`, xe chạy `12.5 px`, chênh `moving - static` trung vị `9.7 px`).

## 3. Bằng chứng

- Các tệp / dòng phụ trách trong `ket-qua/`: `TEAM.md`, `ket-qua/thresholds.yaml` (6 ngưỡng kèm `# lý do:`), tag `lock-d27`

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - **Trả lời:** Nhiều khả năng là **lỗi đồng bộ thời gian (time-sync)** giữa ảnh camera và LiDAR/cuboid. Vì xe đỗ có vận tốc `v = 0` nên chênh lệch thời gian `Δt` không làm dịch hình chiếu, còn xe đang chạy đã đi thêm `v · Δt` khiến cuboid trượt khỏi thân xe `~10 px` (tăng theo tốc độ). Nếu là lỗi calibration thì cả xe đỗ lẫn xe chạy phải lệch cùng một khoảng như nhau. **Mã nguyên nhân gốc:** **`SNS`** hoặc **`PRC`** (theo `RUBRIC.md`, lỗi đồng bộ chấp nhận cả hai mã này).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - **Trả lời:** `sequence_05` là **tập kiểm tra độc lập (hold-out)** dùng để đánh giá khả năng tổng quát hóa của bộ ngưỡng/luật xây dựng từ `sequence_01..04`. Nếu chỉnh ngưỡng sau khi đã xem kết quả `sequence_05` sẽ gây **rò rỉ dữ liệu / quá khớp vào tập kiểm tra (overfitting)**, làm sai lệch đánh giá precision và tỷ lệ cờ sai thực tế. Gắn tag `lock-d27` giúp cố định ngưỡng trước khi nhận hold-out để Coach chấm khách quan trên đúng cấu hình đã cam kết.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - **Trả lời:** Với nhịp `0,1 s/frame`, tốc độ `80 m/s` tương đương tâm cuboid nhảy `~8 m` chỉ sau 1 frame. **Hai nguyên nhân có thể:** (a) **Tráo/nhảy ID (`ID switch`, mã `LBL`)** — `track_id` của xe con nhảy sang gán nhầm cho một xe khác ở làn/vị trí khác; hoặc (b) **Lỗi đặt hộp / box ma (`bad box` hoặc `ghost`, mã `LBL`/`MDL`)** — hộp 3D ở frame đó bị đặt sai vị trí vào khoảng trống (không gắn với xe thật) hoặc sinh hộp giả rồi frame sau quay lại vị trí cũ. **Một lượt mở ảnh để phân biệt:** Mở đúng ảnh camera tại frame xảy ra bước nhảy (`frame_to`) cho `track_id` đó (tốn 1 lượt trong quỹ 30) — nếu hộp chiếu **ôm khít một chiếc xe thật khác** (khác màu/kiểu xe/vị trí so với xe ở `frame_from`) thì là **ID switch**; nếu hộp nằm **lệch vào khoảng trống không có xe thật hoặc không có cụm điểm LiDAR** thì là **bad box / box ma**.

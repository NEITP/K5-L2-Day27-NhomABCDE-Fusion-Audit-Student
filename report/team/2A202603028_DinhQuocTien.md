# Day 27 · Đinh Quốc Tiến · 2A202603028

## 1. Thông tin thành viên

- **Họ tên** Đinh Quốc Tiến · **MSSV** 2A202603028
- **Email** 101045359+NEITP@users.noreply.github.com
- **Vai trò** P1, trưởng nhóm phụ trách ngưỡng kiểm tra và đối chiếu `sequence_01` trên CVAT.
- **Nhánh Git** `feat/p1-tien-guideline-lead`

## 2. Kết quả phụ trách

### Chọn ngưỡng từ bốn sequence luyện tập

Trong 41 track, 40 track có hệ số biến thiên kích thước tối đa 0,021. Riêng track 3 của sequence 01 đạt 0,1111. Tôi chọn `size_cv = 0,05`. Luật `size_drift` so từng chiều với trung vị ba frame đầu và báo khi thay đổi vượt 2 × 0,05 = 10%. Mức này cao hơn biến động lớn nhất của 40 track còn lại (4,36%) và vẫn bắt được mức tăng 25% của track 3.

### Hai cờ của sequence 01

Đối chiếu trên CVAT 2.85 với hỗ trợ của Codex. Số px dưới đây do script đo giữa tâm hộp chiếu và tâm phát hiện 2D gần nhất. Frame 0 dùng để làm quen. Ba lượt kiểm tra tiếp theo gồm cam03 và cam01 tại frame 8, rồi cam01 tại frame 10.

| Cờ và phạm vi | Bằng chứng tại lượt xem | Kết luận |
| --- | --- | --- |
| `calib_step` · cam03 · frame 8–19 | Ở frame 8, đường chiếu dịch sang trái trên cả xe đỗ 4 và xe chạy 8. Sai lệch lần lượt là 18,97 và 18,30 px. Cùng frame trên cam01, hai xe chỉ lệch 3,86 và 2,88 px. | Cờ đúng, nghi lỗi ngoại tham số (SNS). Trung vị góc lệch của đoạn là 1,10°, vượt 0,5°. Kiểm lại riêng cam03 từ frame 8. |
| `size_drift` · track 3 · frame 10–19 | Trên cam01, đường chiếu vừa xe ở frame 8 nhưng vượt biên xe ở frame 10. Từ frame 9 sang 10, chiều dài nhãn tăng từ 4,35 lên 5,44 m trong khi cụm điểm theo trục dài vẫn trải khoảng 4,35 m. | Cờ đúng, lỗi kích thước nhãn (LBL). Kiểm lại chiều dài track 3 từ frame 10, giữ nguyên các track khác. |

### Một lần đổi ý

Ban đầu tôi định hạ `moving_px` xuống 4 px. Khi thử với một frame, sequence 02 sinh hai cờ ở frame 1 trên cam03 và cam05 (4,48 và 4,32 px). Yêu cầu ba frame liên tiếp đã loại cả hai. Tôi giữ 6 px và ba frame vì tại cam05 của sequence 03, cả 10 frame đầu đều vượt 6 px. Sequence 02 không có cờ với bộ luật hiện tại. Nhóm chưa có nhãn chuẩn để kết luận sequence này hoàn toàn sạch.

### Dấu hiệu phân biệt calibration và đồng bộ

Chia nhóm theo tốc độ trung vị của track với mốc 1,5 m/s. Bảng ghi trung vị của các phép ghép hợp lệ trong từng nhóm trên toàn khoảng frame.

| Sequence | Camera | Frame | Xe đỗ (px) | Xe chạy (px) |
| --- | --- | --- | ---: | ---: |
| 01 | cam03 | 0–7 | 1,37 | 2,89 |
| 01 | cam03 | 8–19 | 18,71 | 20,53 |
| 03 | cam05 | 0–9 | 1,93 | 12,48 |

Xe đỗ là đối chứng quan trọng nhất. Ở sequence 01 cả hai nhóm lệch từ frame 8, phù hợp với lỗi calibration. Ở sequence 03 xe đỗ vẫn khớp, chỉ xe chạy lệch nhiều, gợi ý lỗi đồng bộ. Luật `moving_only` lấy hiệu hai trung vị **ở từng frame** rồi mới lấy trung vị của các hiệu, được 9,7 px trên cam05 trong frame 0–9.

## 3. Bằng chứng

- [Ghi nhận T1](../../TEAM.md) và [các ngưỡng kèm căn cứ](../../ket-qua/thresholds.yaml).
- Bốn bảng `track_health_01.csv` đến `track_health_04.csv` cho 41 track. Đối chiếu thêm 767 bước chuyển và 808 hộp với thời gian, kích thước và số điểm LiDAR.
- CVAT local, task `D27-NhomABCDE-seq01` có 20 frame, 10 track và 200 cuboid. Phạm vi kiểm ảnh gồm frame 0, 8 và 10. Khoảng lỗi do script xác định trên toàn chuỗi.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nào và mã gì?**
   Nghi lệch thời gian giữa camera và LiDAR (SNS). Trong khoảng lệch Δt, xe chạy dịch thêm khoảng v × Δt, xe đỗ gần như đứng yên. Nếu dấu thời gian đúng nhưng công đoạn ghép frame chọn sai ảnh, dùng PRC.

2. **Vì sao khóa ngưỡng trước khi chạy sequence 05?**
   Sequence 05 dùng để đo khả năng áp dụng các luật lên dữ liệu chưa xem. Chỉnh ngưỡng theo kết quả của nó sẽ làm sai lệch đánh giá. Tag `lock-d27` cố định cấu hình và mã để coach đối chiếu với lần chạy duy nhất.

3. **Cờ `implied_speed` báo 80 m/s ở xe con. Một lượt mở ảnh phân biệt hai nguyên nhân thế nào?**
   Với nhịp 0,1 giây, tâm hộp nhảy 8 m. Hai khả năng là tráo ID hoặc đặt sai tâm hộp. Mở camera thấy rõ vị trí mới ở frame sau bước nhảy. Nếu hộp ôm một xe khác và quỹ đạo hai ID đổi chỗ theo số liệu LiDAR, nghi tráo ID. Nếu hộp rơi vào vùng trống, thiếu cả xe trên ảnh lẫn điểm LiDAR, nghi đặt sai hộp. Nếu xe bị che khuất, giữ trạng thái chưa xác định.

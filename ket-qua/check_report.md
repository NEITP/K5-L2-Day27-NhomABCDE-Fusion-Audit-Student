# Kiểm định Camera–LiDAR trên 41 track

Bốn sequence có lần lượt 2, 0, 4 và 2 cờ. P1 và P3 ghi 10/30 lượt trong [nhật ký](audit_log.csv). Mức dùng cao nhất là 7/10 lượt cho một sequence và 2/3 lượt cho một track. Chưa có lượt xác nhận ảnh ở 04.

| Luật | Seq | Cờ | Đã xem | Đúng | Sai | Precision | Kết luận |
|---|---|---:|---:|---:|---:|---|---|
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03 f8–19, 1,10° |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | Track 3 dài thêm 25% từ f10 |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 f0–9 |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 | Track 2 đảo 180° ở f6, trở lại ở f10 |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | Track 4 và 6 cùng đổi ID ở f11–12 |
| size_plausible | 04 | 1 | 0 | 0 | 0 | Chưa tính | Track 5 dài 9,50 m, cụm điểm dọc khoảng 4,77 m suốt 20 frame |
| no_support | 04 | 1 | 0 | 0 | 0 | Chưa tính | Track 90 có 0 điểm trong 8 frame, không ghép được detection |
| points_drop | 01–04 | 0 | 0 | 0 | 0 | Chưa tính | Chỉ xét hai frame kề nhau, mất trên 70% từ ít nhất 10 điểm |
| floating_box | 01–04 | 0 | 0 | 0 | 0 | Chưa tính | Đáy cao hơn trung vị trên 0,30 m trong 2 frame liên tục |

Precision trên mẫu đã xem là 6/6. Nếu gộp cặp tráo ID thành một sự kiện, bộ kiểm tra bắt được 5/5 sự kiện mà P1 và P3 đã xác nhận. Recall này có thiên lệch vì nhóm ưu tiên xem nơi có cờ. Chưa có nhãn chuẩn để đo recall toàn lô. Hai luật mới có thể bỏ sót hộp rỗng ngay từ đầu hoặc báo nhầm trên đường dốc.

## Sequence 02 làm đối chứng

Thử ngưỡng 4 px trong 1 frame tạo hai cảnh báo ngắn ở f1 trên cam03 (4,48 px) và cam05 (4,32 px). Yêu cầu 3 frame liên tiếp loại cả hai. Chọn 6 px để cách đỉnh nền 1,52 px mà vẫn giữ đoạn 6,28–13,79 px của 03. Không có cờ ở 02 với cấu hình cuối. Chưa có xác nhận ảnh để coi hai cảnh báo thử là lỗi báo sai đã kiểm.

### Kiểm lại ngưỡng trên 02 và 03

P5 chạy lại mã tại `lock-d27` trên 01–04 trong thư mục riêng. Cả 41 dòng sức khỏe, 8 cờ trước bước xác nhận ảnh và 14 dòng thống kê camera đều khớp hồ sơ nhóm. Bảng dưới chỉ thay hai tham số của `moving_only` trong bộ nhớ trên dữ liệu thực hành.

| Mức chênh | Số frame liên tiếp tối thiểu | Sequence 02 | Sequence 03, cam05 |
|---|---:|---|---|
| > 4 px | 1 | cam03 và cam05 cùng báo tại f1 | f0–11 và f13 |
| > 4 px | 3 | Không có cờ | f0–11 |
| > 6 px | 3 | Không có cờ | f0–9 |

Yêu cầu 3 frame đã đủ loại hai đỉnh ngắn ở 02. Tăng mức chênh từ 4 lên 6 px thu hẹp đoạn 03 thêm hai frame. Chưa có đối chứng ảnh để khẳng định f10–11 là báo sai.

### Kiểm tra chéo ID bằng vị trí tâm hộp

Tại 03, lấy khoảng cách Euclid trên mặt phẳng XY từ từng tâm ở f11 đến cả hai tâm ở f12. Khoảng cách nhỏ hơn khi ghép chéo phù hợp với [quan sát của P3](audit_log.csv#L10-L11) về hai xe đỗ đổi ID.

| ID tại f11 | Giữ ID tại f12 | Ghép chéo tại f12 |
|---|---:|---:|
| 4 | 8,446 m (84,46 m/s) | tới ID 6 còn 0,099 m |
| 6 | 8,444 m (84,44 m/s) | tới ID 4 còn 0,061 m |

Hai tốc độ trong chú thích ngưỡng khóa được liệt kê theo thứ tự tăng dần. Bảng trên ghi rõ giá trị ứng với từng ID. Kết quả này chỉ áp dụng cho 03. CSV của 05 ghi tốc độ, thiếu tọa độ để tính khoảng cách chéo.

## Độ lệch tâm trung vị theo camera (px)

Mỗi ô ghi xe đỗ / xe chạy, tách tại 1,5 m/s. Gộp các cặp ghép trong 120 px suốt f0–19. Số mẫu và hệ số có trong [bảng chi tiết](camera_summary.csv), tính lại bằng `python scripts/camera_summary.py`.

| Seq | cam01 | cam03 | cam05 |
|---|---:|---:|---:|
| 01 | 2,41 / 2,01 | 15,84 / 13,28 | 2,44 / 2,15 |
| 02 | 1,70 / 2,31 | 1,60 / 3,06 | 2,07 / 2,50 |
| 03 | 2,19 / 1,71 | 2,05 / 2,23 | 2,08 / 9,59 |
| 04 | 2,58 / 2,09 | 1,79 / 2,92 | 3,08 / 2,31 |

**Calibration, SNS.** 01 cam03 f8–19 có trung vị 18,71 và 20,53 px. Tại f8, track 4 và 8 lệch 18,97 và 18,30 px. CUSUM một phía cộng phần chênh giữa trung vị xe đỗ mỗi frame và fx × tan(0,5°), đặt lại tại 0 khi tổng âm hoặc thiếu mẫu. Khi tổng đạt hai lần ngưỡng sau ít nhất 3 frame, lấy đầu đoạn dương. Chỉ cam03 của 01 cho mốc f8. Hồi quy trên đoạn lỗi cho độ lệch dự đoán 20,695 − 0,100 × v (px).

**Đồng bộ, SNS hoặc PRC.** 03 cam05 f0–9 có trung vị 1,93 và 12,48 px. Hồi quy cho 0,537 + 2,166 × v (v theo m/s). Track 7 ở f0 lệch 18,36 px trên cam05 và 1,78 px trên cam01. Trung vị chênh lệch tính riêng từng frame là 9,67 px. Chênh lệch hai trung vị gộp là 10,55 px. Phối cảnh, khoảng cách và ghép nhầm có thể ảnh hưởng hệ số. Cần kiểm timestamp trước khi quy trách nhiệm.

Codex hỗ trợ viết mã và tổng hợp số liệu. Bảng sức khỏe khớp 41 dòng của P1. Cờ đã xem dựa trên nhật ký và bàn giao của P1/P3. Không đưa ảnh vào AI.

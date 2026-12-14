# Báo cáo cá nhân — Trần Đình Quang Vinh (2A202603041)

## 1. Thông tin thành viên

- Họ tên: Trần Đình Quang Vinh
- MSSV: 2A202603041
- Email: 122031101+QuVinh123@users.noreply.github.com (GitHub)
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh & Script (`labkit --health`, `scripts/fusion_checks_l2.py` Nhánh B/C, `flags_01..04.csv`, `flags_holdout.csv`, `check_report.md`)
- Nhánh Git phụ trách: `feat/p2-vinh-script-checks`
- Sequence CVAT phụ trách trên máy: `sequence_02`

## 2. Kiểm tra sequence 02 và chọn ngưỡng

Sequence 02 có 10 track, mỗi track tồn tại 20 frame. Sáu xe đỗ có tốc độ trung vị từ 0,41 đến 0,57 m/s. Bốn xe chạy đạt 8,64–13,06 m/s. Ngưỡng chung 1,5 m/s tách hai nhóm trong cả 20 frame. Cả 10 track đều có hệ số biến thiên kích thước bằng 0 và không có bước nhảy yaw.

### Vì sao bỏ hai cảnh báo thử?

Với ngưỡng thử 4 px trong một frame, cả cam03 và cam05 đều báo lệch đồng bộ tại f1. Bảng dưới ghi chênh lệch giữa trung vị xe chạy và xe đỗ trên từng camera, tính bằng px.

| Camera | f0 | f1 | f2 |
|---|---:|---:|---:|
| cam01 | 1,15 | 1,91 | 1,57 |
| cam03 | 1,36 | 4,48 | 3,66 |
| cam05 | 0,16 | 4,32 | 2,25 |

Ở cam03 f1, trung vị của ba xe đỗ là 1,13 px và của bốn xe chạy là 5,61 px. Riêng track 7 lệch 8,10 px. Nếu chỉ nhìn track này, cảnh báo đồng bộ có vẻ đáng tin. Hai frame kề lại đều dưới 4 px. Chỉ cần yêu cầu 3 frame liên tiếp, cả hai cảnh báo đã biến mất. Mốc 6 px trong 3 frame giữ thêm khoảng cách với nền, đồng thời vẫn bắt đủ 10 frame lỗi ở sequence 03 cam05.

### Kiểm tra task CVAT 2.85.0

Task 3D `D27-NHOMABCDE-seq02` trên máy P2 có 20 frame. Mỗi frame có đủ cam01, cam03 và cam05. Sau khi nạp dữ liệu, đối chiếu qua CVAT SDK cho thấy 10/10 track ID và 200/200 cuboid khớp dữ liệu nguồn theo từng frame. Cả 60/60 cặp camera và frame có ma trận nội tại và ngoại tại khớp với nhật ký hiệu chuẩn sau khi đổi chiều phép biến đổi sang LiDAR–camera.

Phép kiểm này xác nhận dữ liệu đã nạp đúng. Việc đối chiếu đường chiếu với biên xe trên ảnh vẫn cần người xem. Tại f1 có thể so track 4 với 7 trên cam03 (1,13 và 8,10 px) hoặc track 6 với 8 trên cam05 (1,03 và 5,71 px), rồi đối chiếu f0 hoặc f2. Các số này là khoảng cách tâm tính từ dữ liệu số. Không ghi thêm lượt vào nhật ký khi chỉ kiểm tra thông số.

### Đối chiếu cờ với nhật ký CVAT

Cấu hình khóa không sinh cờ ở 02. Nhật ký không ghi lượt xem của P2. Cờ dùng để đối chiếu là moving_only ở 03 cam05 f0–9 do P3 xác nhận. Tại f0, cùng track 7 lệch 18,36 px trên cam05 và 1,78 px trên cam01. Trên cam05, xe đỗ chỉ lệch 1,93 px còn xe chạy lệch 12,48 px trong đoạn này. Hệ số dốc đạt 2,166 px/(m/s), phù hợp với giả thuyết lệch thời gian. Ngược lại, ở 01 cam03 f8–19, xe đỗ cũng lệch 18,71 px và CUSUM chỉ ra mốc f8, nên ưu tiên kiểm ngoại chuẩn.

## 3. Mã và kết quả bàn giao

- [Bộ kiểm tra](../../scripts/fusion_checks_l2.py) bổ sung points_drop và floating_box. Luật đầu yêu cầu mất trên 70% điểm giữa hai frame kề nhau. Khi từ 100 còn 30 điểm, phép tính trực tiếp tỷ lệ mất tránh báo nhầm ở đúng biên. Luật thứ hai yêu cầu đáy hộp cao hơn trung vị 0,30 m trong ít nhất 2 frame. Đường dốc có thể làm sai mốc mặt đường.
- [Bảng camera](../../ket-qua/camera_summary.csv) ghi số mẫu, trung vị và hồi quy. Chạy lại trên 01–04 cho kết quả trùng 41 dòng sức khỏe và 8 cờ trước khi thêm trạng thái kiểm ảnh. [Bảng kiểm](../../ket-qua/check_report.md) ghi 6/6 cờ đã xem là đúng theo [nhật ký P1 và P3](../../ket-qua/audit_log.csv).
- [Kết quả holdout](../../ket-qua/flags_holdout.csv) từ một lần chạy sau khi đẩy tag lock-d27 tại 81fa60c. Cam01 f12–19 đạt 0,75°. Track 3 và 8 đạt 95 và 91 m/s tại f14–15. Hai ID cùng nhảy cần kiểm chéo trước khi kết luận tráo ID.
- Codex hỗ trợ viết mã, chạy thử và tổng hợp số liệu. Kiểm lại bằng cách đối chiếu ngưỡng đã khóa, dữ liệu số và các dòng nhật ký do P1, P3 ghi. Không đưa ảnh vào AI.

## 4. Exit ticket

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lỗi gì?** Kiểm độ trễ camera–LiDAR. Khi xe đứng yên, dịch chuyển trong khoảng trễ gần 0. Với xe chạy, sai số tăng theo vận tốc. Dùng SNS cho lệch đồng hồ, PRC cho ghép sai frame.

2. **Vì sao khóa ngưỡng trước sequence 05?** Khóa mã và ngưỡng để kết quả trên tập mới phản ánh khả năng áp dụng quy tắc. Điều chỉnh sau khi biết kết quả sẽ gây rò rỉ thông tin.

3. **Phân biệt hai nguyên nhân của cờ 80 m/s bằng một lượt xem thế nào?** 80 m/s tương ứng 8 m trong 0,1 s. Mở ảnh tại frame sau cú nhảy và so với quỹ đạo số trước đó. Hộp ôm đúng xe khác kèm đổi vị trí hai ID gợi ý tráo ID. Hộp nằm xa cụm điểm gợi ý sai tâm.

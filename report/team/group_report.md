# NhomABCDE · Kiểm định Camera–LiDAR ngày 27

**Nhóm duyệt 2 cặp camera–sequence, yêu cầu sửa 2 cặp và tạm giữ 11 cặp.** Hai góc được duyệt là cam01 của 01 và 03, trong phạm vi mẫu đã kiểm. Các lỗi nhãn 3D vẫn cần xử lý riêng trước khi bàn giao dữ liệu hợp nhất.

## Căn cứ chọn ngưỡng

[Nhóm K5-L2](../../TEAM.md) làm nhánh B và bổ sung CUSUM, hồi quy cùng đánh giá theo sự kiện. Trong 808 hộp thuộc 41 track thực hành, 25 track có tốc độ trung vị tối đa 0,75 m/s và 16 track còn lại từ 6,77 m/s. Mốc 1,5 m/s tách hai nhóm để đo độ lệch trên từng camera.

Nhóm giữ giới hạn ngoại chuẩn 0,5°. Với đồng bộ, nhóm xét chênh lệch trung vị xe chạy trừ xe đỗ trên từng frame. Ở sequence 02 cam03, số đo đi từ 1,36 lên 4,48 rồi về 3,66 px trong f0–2. Ngưỡng thử 4 px trong một frame tạo cảnh báo tại f1. Mức 6 px trong 3 frame liên tiếp loại được đỉnh ngắn này và vẫn phát hiện đoạn 6,28–13,79 px ở 03 cam05. Chưa kiểm ảnh tại f1 nên chưa thể gọi đây là cờ sai đã xác nhận.

## Kết quả thực hành

| Sequence | Cờ đã kiểm / tổng | Bằng chứng và xử lý |
|---|---:|---|
| 01 | 2/2 | Cam03 từ f8 lệch 1,10°. Sửa ngoại chuẩn và đo lại đến khi ≤ 0,5°. Track 3 từ f10 dài thêm 25% trong khi cụm điểm giữ khoảng 4,35 m. Sửa nhãn và kiểm biến thiên ≤ 10%. |
| 02 | 0/0 | Cả 3 camera chưa có lượt đối chứng. Kiểm f1 và frame lân cận trước khi duyệt từng góc. |
| 03 | 4/4 | Rà đồng bộ cam05 f0–9 đến khi chênh ≤ 6 px. Sửa yaw track 2 đảo 180° và nối lại ID 4, 6 tại f11–12. |
| 04 | 0/2 | Track 5 có hộp dài 9,50 m so với cụm điểm 4,77 m. Track 90 không có điểm trong 8 frame. Kiểm loại xe và che khuất trước khi sửa hoặc xóa. |

P1 dùng 3 lượt, P3 dùng 7 lượt theo [nhật ký](../../ket-qua/audit_log.csv). Precision trên mẫu đã xem là **6/6**, với 0 cờ sai được xác nhận. Hai cờ 84 m/s ở 03 cùng phản ánh một lần tráo ID. Nhóm phát hiện 5/5 sự kiện đã đối chứng, nhưng cách chọn mẫu ưu tiên nơi có cờ nên chưa ước lượng được recall toàn lô.

**Kiểm tra cặp ID 4 và 6.** Giữa f11 và f12 của 03, tổng quãng dịch chuyển của hai tâm hộp là 16,89 m nếu giữ nguyên ID và 0,16 m nếu ghép chéo. P5 xem lại hai frame cam01 trên trang chiếu cuboid cục bộ và xác nhận hai ID đổi chỗ, khớp với [nhật ký CVAT của P3](../../ket-qua/audit_log.csv#L10-L11). Lần xem lại không phát sinh lượt mới. [Bảng kiểm chéo](../../ket-qua/check_report.md) cũng cho thấy vì sao quy tắc 3 frame loại được hai đỉnh ngắn trên 02.

### Vì sao hai camera cần hai cách sửa?

| Camera và đoạn | Xe đỗ | Xe chạy | Hướng kiểm tra |
|---|---:|---:|---|
| 01 cam03 f8–19 | 18,71 px | 20,53 px | Cả hai nhóm lệch. CUSUM trên xe đỗ xác định mốc f8. Kiểm ngoại chuẩn SNS. |
| 03 cam05 f0–9 | 1,93 px | 12,48 px | Độ lệch dự đoán tăng 2,166 px mỗi 1 m/s. Kiểm đồng hồ SNS và chuyển sang PRC nếu ghép sai frame. |

[Bảng camera](../../ket-qua/camera_summary.csv) gộp các mẫu trong đoạn. Với 03 cam05, hiệu hai trung vị gộp là 10,55 px. [Bộ kiểm tra](../../ket-qua/check_report.md) lấy hiệu riêng từng frame rồi tính trung vị, cho 9,67 px. Hai phép tính trả lời hai câu hỏi khác nhau.

## Sequence 05 và điều kiện bàn giao

Nhóm chạy một lần sau khi đẩy [tag lock-d27 tại 81fa60c](https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student/tree/lock-d27). Ngưỡng hiện tại khớp bản đã khóa. [Ba cờ](../../ket-qua/flags_holdout.csv) đều chờ đối chứng ảnh.

- **Cam01 f12–19** đạt 0,75°. So xe đỗ và xe chạy hai phía mốc f11–12. Chỉ hiệu chỉnh ngoại chuẩn nếu cả hai nhóm cùng lệch.
- **Track 3 và 8 tại f14–15** đạt 95 và 91 m/s. So quỹ đạo chéo và cụm điểm để phân biệt tráo ID với sai tâm hộp. Giữ cả hai track đến khi xác định được nguyên nhân.
- **Cam03 và cam05** chưa phát sinh cờ camera. Kiểm từng góc ở f12 trước khi duyệt.

[QC6](../../ket-qua/qc6.csv) đếm 15 cặp camera–sequence. [Quyết định](../../ket-qua/decision.md) xử lý mỗi lỗi nhãn một lần theo track. [Hàng đợi CVAT](../../ket-qua/cvat_features.md) còn 2 cờ thực hành và 3 cờ holdout. Quỹ còn 20/30 lượt, tối đa 10 lượt mỗi sequence và 3 lượt mỗi track.

## Phân công và kiểm chứng

P1 phụ trách ngưỡng, P2 chạy kiểm tra, P3 quản lý nhật ký, P4 lập QC6 và P5 tổng hợp [5 slide](../../ket-qua/present.pdf), báo cáo và hàng đợi. Codex hỗ trợ viết mã, soạn thảo và tổng hợp số liệu. Nhóm đối chiếu 41 track với bảng P1, kiểm lại số cờ với nhật ký P1/P3 và so kết quả QC6 với quyết định. Cả 5 checkpoint của labkit đã qua kiểm tra cấu trúc. Không cung cấp ảnh cảm biến cho AI.

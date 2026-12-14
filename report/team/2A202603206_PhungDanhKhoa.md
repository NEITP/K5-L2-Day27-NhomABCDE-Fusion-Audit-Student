# Phùng Danh Khoa · 2A202603206

**P5 · Điều phối và báo cáo** · NhomABCDE · K5-L2
Email GitHub công khai dùng cho commit là `91509922+khoaph0712@users.noreply.github.com`. Nhánh phụ trách là `feat/p5-khoa-slide-report`.

## Đóng góp và đối chiếu số liệu

Tôi tổng hợp kết quả kiểm định theo ba đơn vị. Nhóm đã dùng 10 lượt mở ảnh để kiểm 6 cờ. Hai cờ tốc độ của track 4 và 6 tại sequence 03, f11–12 cùng mô tả một lần tráo ID. Vì thế 6 cờ đúng chỉ tương ứng 5 sự kiện. Hai cờ của sequence 04 vẫn chờ xem.

**Đề xuất giữ ngưỡng 6 px trong 3 frame liên tiếp.** Ở sequence 02, cam03 lần lượt có chênh lệch xe chạy trừ xe đỗ là 1,36, 4,48 và 3,66 px tại f0–2. Nếu dùng 4 px trong một frame, riêng f1 sẽ bật cờ. Đoạn f0–9 của sequence 03 cam05 lại duy trì 6,28–13,79 px. Ngưỡng nhóm đã khóa tách được hai tình huống trên mẫu này. Mức thấp nhất của đoạn lỗi chỉ cao hơn ngưỡng 0,28 px nên cần theo dõi các trường hợp sát biên.

**Cờ tôi đã kiểm chéo trên sequence 03, cam01.** Tôi xem lại f11 và f12 trên trang chiếu cuboid cục bộ ngoài CVAT và thấy ID 4 và 6 đổi chỗ giữa hai xe. Theo [nhật ký CVAT của P3](../../ket-qua/audit_log.csv#L10-L11), xe đỗ gần mang ID 4 ở f11 rồi chuyển sang ID 6 ở f12. Xe đỗ xa đổi theo chiều ngược lại. Tôi xác nhận hai cờ `implied_speed` cùng phản ánh một lỗi tráo ID (LBL). Đề xuất Rework từ f12, nối lại ID theo từng xe và kiểm tra tốc độ sau sửa ở mức ≤ 35 m/s. Hai ảnh đã được P3 ghi nhận nên lần xem lại này không phát sinh lượt mới.

**Kiểm chéo phần P2.** Mã và ngưỡng từ `lock-d27` cho kết quả khớp 41 dòng sức khỏe, 8 cờ tự động và 14 dòng thống kê camera. Khi giữ 4 px và tăng từ 1 lên 3 frame, cả hai cảnh báo ở 02 đã biến mất. Vì vậy, việc loại hai đỉnh ngắn ở 02 có thể giải thích bằng điều kiện thời gian. Tác dụng riêng của việc tăng lên 6 px thể hiện ở 03 cam05, khi đoạn f0–11 thu về f0–9.

**Từ hai cờ đến một sự kiện.** Với 03 f11–12, phép ghép theo ID ban đầu cho tổng quãng dịch chuyển 16,89 m. Ghép 4 sang 6 và 6 sang 4 chỉ còn 0,16 m. [Kết quả chi tiết](../../ket-qua/check_report.md) giúp phân biệt một lần tráo ID với hai lỗi đặt tâm độc lập. Với 05, hai tốc độ 95 và 91 m/s cùng xuất hiện tại f14–15 nhưng CSV thiếu vị trí tâm. Tôi giữ cả hai cờ ở mức Hold đến khi có đối chứng.

**Dấu hiệu phân biệt hai lỗi.** Tôi ưu tiên xem xe đỗ trên cùng camera và cùng đoạn với xe chạy. Ở 01 cam03 f8–19, cả hai nhóm đều lệch lớn (18,71 và 20,53 px), phù hợp với lỗi ngoại chuẩn. Ở 03 cam05 f0–9, xe đỗ lệch 1,93 px còn xe chạy lệch 12,48 px. Trường hợp thứ hai cần kiểm đồng hồ và cách ghép frame.

## Bằng chứng

- [Slide 1–5](../../ket-qua/present.pdf) và [báo cáo nhóm](group_report.md) tổng hợp ngưỡng, cờ, chẩn đoán, holdout và quyết định.
- [Hai cờ tốc độ](../../ket-qua/flags_03.csv#L4-L5) khớp với [quyết định sửa nhãn](../../ket-qua/decision.md) cho cặp ID 4 và 6. [Ba cờ giữ lại](../../ket-qua/flags_holdout.csv#L2-L4) lấy từ lần chạy đã có của nhóm.
- [Hàng đợi kiểm ảnh](../../ket-qua/cvat_features.md) hỗ trợ phân bổ lượt còn lại. P3 quản lý nhật ký.
- Codex hỗ trợ soạn thảo, kiểm số liệu và viết mã chiếu cuboid. Tôi trực tiếp xem ảnh trên máy. Các bước kiểm gồm đếm lại CSV, so ngưỡng với tag `lock-d27`, đối chiếu 15 dòng QC6 và chạy 5 checkpoint của labkit. Không cung cấp ảnh cảm biến cho AI.

## Exit ticket

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lỗi gì?** Ưu tiên kiểm đồng bộ Camera–LiDAR. Trong khoảng trễ, xe chạy đã đổi vị trí còn xe đỗ gần như đứng yên. Nếu đồng hồ cảm biến lệch, ghi SNS. Nếu quy trình chọn sai frame, ghi PRC. Cần kiểm timestamp trước khi chốt mã.
2. **Vì sao khóa ngưỡng trước sequence 05?** Nếu dùng kết quả 05 để chọn lại ngưỡng, nhóm đã dùng chính tập đánh giá để tinh chỉnh luật. Tag cố định cấu hình đã chọn từ 01–04 để có thể kiểm chứng phép thử trên dữ liệu mới.
3. **Một lượt xem để phân biệt hai nguyên nhân của cờ 80 m/s?** Từ quỹ đạo số, chọn camera thấy rõ cả hai vị trí ở frame ngay sau cú nhảy. Nếu hộp bám đúng xe khác và hai ID đổi chỗ cho nhau, ưu tiên giả thuyết tráo ID. Nếu hộp lệch khỏi thân xe và cụm điểm trong khi ID còn lại đi liên tục, nghi đặt sai tâm. Nếu bị che khuất, giữ Hold.

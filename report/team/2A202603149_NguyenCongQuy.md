# Nguyễn Công Quý · 2A202603149

**P4 · Trưởng QC** — NhomABCDE, K5-L2

Phạm vi phụ trách gồm sequence 04, phiếu QC6 và quyết định bàn giao. Nhánh làm việc là `feat/p4-quy-qc-decision`.

## Quyết định QC

QC6 có 2 dòng Release giới hạn ở mẫu đối chứng cam01 f8 của seq01 và cam01 f0 của seq03. Duyệt cả đoạn cần kiểm thêm mẫu. Hai đoạn Rework là seq01 cam03 f8–19 và seq03 cam05 f0–9. Có 11 cặp camera–sequence cần thêm đối chứng (Hold). Mỗi lỗi nhãn 3D được ghi một lần theo track.

### Hai cờ cần kiểm trên sequence 04

**Track 5, f0–19.** Nếu chỉ xét biến thiên kích thước, CV bằng 0 cho thấy hộp ổn định. Khi so với giới hạn chiều dài 3–6 m của lớp Car, hộp dài 9,50 m vượt trần 3,50 m. Độ trải dọc của cụm điểm chỉ khoảng 4,77 m suốt 20 frame. Vì vậy quyết định chuyển từ nhận xét “kích thước ổn định” sang Hold để kiểm loại xe và biên hộp trên cam01 f0. Nếu xác nhận hộp quá dài, sửa nhãn LBL trên toàn track.

**Track 90, f4–11.** Đề xuất giữ ngưỡng dưới 10 điểm trong ít nhất 3 frame liên tiếp. Trong 808 hộp thực hành, 800 hộp có ít nhất 336 điểm sau lọc. Cả 8 hộp của track 90 có 0 điểm. Điều kiện thời gian loại các lần hụt điểm ngắn 1–2 frame. Giữ Hold. Cần xem cam01 f4 và cam05 f8 để phân biệt nhãn ma với xe bị che trước khi quyết định có xóa track hay không.

Mình chưa kiểm hai cờ của seq04 trên CVAT nên cả hai giữ Hold. Các góc và frame trên là đề xuất kiểm ảnh. P3 sẽ cập nhật [nhật ký nhóm](../../ket-qua/audit_log.csv) sau khi có lượt xem thực tế.

### Đối chiếu một cờ đã được nhóm xác nhận

Ở sequence 03 cam05 f0, P3 ghi nhận track 7 lệch 18,36 px trong khi cùng xe trên cam01 chỉ lệch 1,78 px. Trong f0–9 trên cam05, trung vị xe đỗ là 1,93 px và xe chạy là 12,48 px. Cờ `moving_only` đúng theo nhật ký. Ưu tiên kiểm đồng bộ và phân biệt lỗi đồng hồ SNS với lỗi ghép frame PRC.

Dấu hiệu phân biệt đáng tin nhất là xe đỗ có lệch cùng xe chạy trên chính đoạn nghi vấn hay không. Tại 01 cam03 f8–19, xe đỗ lệch 18,71 px và xe chạy lệch 20,53 px. Cả hai cùng lệch từ f8 nên cần kiểm ngoại chuẩn của camera này.

## Bằng chứng và kiểm chứng

- [QC6, dòng 11–13](../../ket-qua/qc6.csv#L11-L13) ghi điều kiện duyệt từng camera của 04. [Quyết định](../../ket-qua/decision.md) tách các lỗi nhãn và điều kiện mở lại.
- [Bảng sức khỏe 04](../../ket-qua/track_health_04.csv) và [hai cờ 04](../../ket-qua/flags_04.csv) cung cấp số đo và khoảng frame. [Nhật ký P3](../../ket-qua/audit_log.csv#L5-L7) cung cấp đối chứng đồng bộ.
- Codex hỗ trợ soạn báo cáo và kiểm tra số liệu. Phép kiểm dùng tọa độ dọc lớn nhất trừ nhỏ nhất của các điểm sau lọc trong hệ trục hộp, đối chiếu số điểm từng frame với luật `no_support` và kiểm đủ 15 cặp QC6. Không cung cấp ảnh cảm biến cho AI.

## Exit ticket

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lỗi gì?** Ưu tiên kiểm đồng bộ Camera–LiDAR. Trong khoảng trễ, xe chạy dịch chuyển còn xe đỗ gần như giữ nguyên vị trí. Chọn SNS nếu lệch đồng hồ, PRC nếu quy trình ghép nhầm frame. Một số đo 10 px chưa đủ để phân biệt hai nguyên nhân.
2. **Vì sao khóa ngưỡng trước sequence 05?** Các ngưỡng được chọn từ 01–04. Nếu sửa sau khi thấy 05, tập kiểm tra đã tham gia vào việc chọn luật. Tag `lock-d27` lưu cấu hình dùng để đánh giá khả năng áp dụng trên dữ liệu mới.
3. **Cờ 80 m/s có thể do đâu và kiểm thế nào trong một lượt?** Dùng quỹ đạo và vị trí ở frame trước cú nhảy làm mốc. Chọn một góc thấy rõ hai xe và mở đúng một ảnh ở frame sau cú nhảy. Nếu cả hai hộp vẫn ôm xe nhưng mỗi ID bám sang chiếc xe kia, nghi tráo ID. Nếu một hộp lệch khỏi cụm điểm và thân xe trong khi ID kia liên tục, nghi sai tâm hộp. Giữ Hold khi che khuất làm mất căn cứ phân biệt.

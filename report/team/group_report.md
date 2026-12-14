# NhomABCDE · Kiểm định Camera–LiDAR ngày 27

## Kết quả thực hành

[Nhóm K5-L2](../../TEAM.md) thực hiện nhánh B và bổ sung CUSUM, hồi quy cùng ước lượng recall của nhánh C. Trên 41 track, 25 track có vận tốc trung vị tối đa 0,75 m/s và 16 track còn lại từ 6,77 m/s. Mốc 1,5 m/s tách hai nhóm. Giữ tiêu chí 0,5° và yêu cầu 3 frame liên tiếp. [Ngưỡng và căn cứ](../../ket-qua/thresholds.yaml) nằm ở tag [lock-d27](https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student/tree/lock-d27).

| Sequence | Cờ | Đã xem | Quyết định chính |
|---|---:|---:|---|
| 01 | 2 | 2 | Sửa ngoại chuẩn cam03 từ f8 và chiều dài track 3 từ f10. |
| 02 | 0 | 0 | Chênh tối đa 4,48 px. Chờ đối chứng ảnh trước khi duyệt. |
| 03 | 4 | 4 | Kiểm đồng bộ cam05 f0–9, sửa yaw track 2 và cặp ID 4–6. |
| 04 | 2 | 0 | Giữ track 5 và 90 để xác minh loại xe và che khuất. |

P1 và P3 dùng 10/30 lượt. Cả 6 cờ đã xem đều đúng theo [nhật ký](../../ket-qua/audit_log.csv). Hai cờ tốc độ cùng phản ánh một lần tráo ID. Mẫu 5/5 sự kiện có thiên lệch chọn mẫu. [Bảng kiểm](../../ket-qua/check_report.md) giải thích vì sao 01 cam03 lệch cả hai nhóm còn 03 cam05 chủ yếu lệch xe chạy.

## Holdout và bàn giao

Sau khi đẩy tag ở commit 81fa60c, lần chạy duy nhất trên 05 sinh [3 cờ](../../ket-qua/flags_holdout.csv). Cam01 f12–19 đạt 0,75°. Track 3 và 8 nhảy 95 và 91 m/s ở f14–15. Chưa xác nhận bằng ảnh. Giữ các đoạn này để kiểm tra thủ công. Không điều chỉnh ngưỡng.

[QC6](../../ket-qua/qc6.csv) bao phủ 15 cặp camera và sequence. [Quyết định chi tiết](../../ket-qua/decision.md) tách riêng nhãn 3D và điều kiện mở lại. [Hàng đợi CVAT](../../ket-qua/cvat_features.md) lọc 8 dòng thực hành còn 2 dòng cần xem.

## Phân công và kiểm chứng

P1 phụ trách ngưỡng, P2 phụ trách script, P3 quản lý lượt xem, P4 phụ trách QC và P5 tổng hợp trình bày. Codex hỗ trợ tích hợp các nhánh, tính số liệu, viết mã và soạn báo cáo. Kiểm chứng bằng cách so bốn bảng sức khỏe với bản P1, đối chiếu bàn giao P1/P3 và chạy kiểm thử. Không dùng ảnh làm đầu vào cho AI. Các bản cá nhân P2, P4, P5 cần chính thành viên xác nhận.

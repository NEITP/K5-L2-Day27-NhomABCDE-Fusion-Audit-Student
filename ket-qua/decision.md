# Quyết định bàn giao

**QC6 có 2 dòng Release giới hạn ở mẫu đối chứng, 2 dòng Rework và 11 dòng Hold.** Hai đoạn cần sửa là seq01 cam03 f8–19 và seq03 cam05 f0–9. Ba lỗi nhãn đã xác nhận gồm một hộp đổi chiều dài, một track lật hướng và một cặp tráo ID.

[QC6](qc6.csv) đếm cờ gắn trực tiếp với camera. Mỗi cờ nhãn 3D được ghi một lần theo track. Các dòng Hold chờ đối chứng theo điều kiện trong bảng.

| Seq | Đơn vị | Quyết định | Bằng chứng | Điều kiện mở lại |
|---|---|---|---|---|
| 01 | cam03 f8–19 | Rework SNS | 1,10°, xe đỗ cũng lệch 18,71 px | Kiểm lại ngoại chuẩn tại f7–8, sửa đoạn sau và đo lại ≤ 0,5°. |
| 01 | Track 3 f10–19 | Rework LBL | Từ 4,35 lên 5,44 m | Căn theo cụm điểm và giữ biến thiên từng chiều ≤ 10% so với 3 frame đầu. |
| 01 | cam01 f8 | Release mẫu đối chứng | Track 8 lệch 2,88 px và track 4 lệch 3,86 px | Kiểm thêm mẫu trước khi duyệt cả đoạn. Tách nhãn track 3 f10–19 trước khi dùng dữ liệu hợp nhất. |
| 03 | cam01 f0 | Release mẫu đối chứng | Track 7 lệch 1,78 px. Nhật ký ghi nhận hình chiếu xe đỗ và xe chạy bám thân xe | Kiểm thêm mẫu trước khi duyệt cả đoạn. Tách nhãn track 2 f6–9 và cặp ID 4–6 bị tráo từ f12 trước khi dùng dữ liệu hợp nhất. |
| 01, 03 | 01 cam05 và 03 cam03 | Hold | 01 cam05 đạt 2,44 / 2,15 px và 03 cam03 đạt 2,05 / 2,23 px (đỗ / chạy), chưa có lượt ảnh | Đối chứng một xe đỗ và một xe chạy trên từng camera. |
| 02 | cam01, cam03, cam05 xét riêng | Hold | 0 cờ. Chênh lệch tại f1 là 4,48 px trên cam03 và 4,32 px trên cam05 | Kiểm f1 và một frame lân cận, duyệt từng camera khi ảnh khớp. |
| 03 | cam05 f0–9 | Rework SNS | Trung vị gộp của xe đỗ và xe chạy lần lượt là 1,93 và 12,48 px. Trung vị chênh lệch tính theo từng frame là 9,67 px | Kiểm dấu thời gian và ghép frame. Chuyển PRC nếu ghép sai. Sau sửa đo lại chênh trung vị xe chạy trừ xe đỗ theo frame (≤ 6 px) và rà riêng track 8 ở f15. |
| 03 | Track 2 f6–9 | Rework LBL | Đảo 180° hai lần | Khớp hướng f5 và f10, không còn bước nhảy trên 120°. |
| 03 | Track 4 và 6 tại f11–12 | Rework LBL | Hai bước khoảng 84 m/s trên xe đỗ | Nối đúng danh tính từ f12, so lại vị trí và tốc độ ≤ 35 m/s. |
| 04 | Track 5 f0–19 | Hold, nghi LBL | Hộp 9,50 m, cụm điểm dài 4,77 m | Xác minh loại xe và biên ảnh ở cam01 f0. Nếu là Car, sửa theo cụm điểm trong khoảng 3–6 m. |
| 04 | Track 90 f4–11 | Hold, nghi LBL hoặc MDL | 0 điểm suốt 8 frame | Kiểm cam01 f4 và cam05 f8. Nếu có xe bị che, giữ nhãn để rà lại. Chỉ xóa khi xác nhận không có vật thể. |
| 04 | Từng camera | Hold | Trung vị lớn nhất của hai nhóm là 3,08 px | Đối chiếu ảnh riêng từng góc, tách hai track nghi vấn khỏi mẫu. |
| 05 | cam01 f12–19 | Hold, nghi SNS | 0,75° so với 0,5° | So f11 với f12 trên hai nhóm xe. Chỉ hiệu chỉnh nếu cả hai cùng lệch. |
| 05 | Track 3 và 8 f14–15 | Hold, nghi LBL | 95 và 91 m/s | So quỹ đạo hai ID và điểm tại f14–15. Phân biệt tráo ID với sai tâm trước khi sửa. |
| 05 | cam03 và cam05 xét riêng | Hold | 0 cờ camera, chưa xem ảnh | Kiểm đối chứng ở f12 trước khi duyệt. |

Không chạy lại bộ kiểm tra trên 05. Các điều kiện kiểm ảnh dùng cho lần rà soát thủ công tiếp theo, trong quỹ còn 20 lượt.

## Kiểm chéo sequence 04

- **Track 5** có 357–386 điểm mỗi frame sau lọc. Trong cả 20 frame, độ trải dọc của các điểm trong hộp chỉ đạt 4,77 m. Hộp dài 9,50 m vượt giới hạn Car 6 m dù hệ số biến thiên bằng 0. Ưu tiên cam01 vì ở f0, hình chiếu trên cam03 vượt mép phải ảnh. Nếu xác nhận sai kích thước, chuyển Rework LBL và căn hộp theo thân xe.
- **Track 90** có 0 điểm và 0 phép ghép detection trong f4–11. Ở f4 và f8, hộp chiếu được lên cam01 và cam05, nằm ngoài cam03. Nếu cả hai góc không thấy xe, rà nguồn nhãn trước khi quy lỗi cho người gán (LBL) hoặc mô hình (MDL). Nếu chưa loại trừ che khuất, tiếp tục Hold.

Track 5 và track 90 giữ Hold vì chưa được kiểm trên CVAT. Ba lượt nêu trên là kế hoạch kiểm ảnh. P3 cập nhật [nhật ký](audit_log.csv) sau khi có nhận xét thực tế. Đối chiếu [cờ 04](flags_04.csv), [thống kê camera](camera_summary.csv), [bảng kiểm](check_report.md) và [ba cờ holdout](flags_holdout.csv) khi thay đổi quyết định.

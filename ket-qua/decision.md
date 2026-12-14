# Quyết định bàn giao

QC6 đếm cờ gắn trực tiếp với camera. Cờ nhãn 3D ghi riêng dưới đây để tránh nhân ba khi cùng vật thể xuất hiện ở nhiều góc. Release chỉ áp dụng cho phần camera đã lấy mẫu. Hold ở camera chưa kiểm có nghĩa là chờ đối chứng, chưa quy lỗi cảm biến.

| Seq | Đơn vị | Quyết định | Bằng chứng | Điều kiện mở lại |
|---|---|---|---|---|
| 01 | cam03 f8–19 | Rework SNS | 1,10°, xe đỗ cũng lệch 18,71 px | Kiểm lại ngoại chuẩn tại f7–8, sửa đoạn sau và đo lại ≤ 0,5°. |
| 01 | Track 3 f10–19 | Rework LBL | Từ 4,35 lên 5,44 m | Căn theo cụm điểm và giữ biến thiên từng chiều ≤ 10% so với 3 frame đầu. |
| 01, 03 | cam01 | Release camera | 01 f8 có 2,88 và 3,86 px. 03 f0 có 1,78 px ở track 7 | Tách các nhãn lỗi bên dưới trước khi dùng dữ liệu hợp nhất. |
| 01 cam05, 03 cam03 | Từng camera | Hold | Trung vị hai nhóm ≤ 2,44 px, chưa có lượt ảnh | Đối chứng một xe đỗ và một xe chạy trên từng camera. |
| 02 | cam01, cam03, cam05 xét riêng | Hold | 0 cờ, đỉnh chênh 4,48 px | Kiểm f1 và một frame lân cận, duyệt từng camera khi ảnh khớp. |
| 03 | cam05 f0–9 | Rework SNS | Chênh trung vị theo frame 9,67 px | Kiểm dấu thời gian và ghép frame. Chuyển PRC nếu ghép sai. Kiểm lại chênh ≤ 6 px và rà ngoài đoạn vì track 8 còn lệch ở f15. |
| 03 | Track 2 f6–9 | Rework LBL | Đảo 180° hai lần | Khớp hướng f5 và f10, không còn bước nhảy trên 120°. |
| 03 | Track 4 và 6 tại f11–12 | Rework LBL | Hai bước khoảng 84 m/s trên xe đỗ | Nối đúng danh tính từ f12, so lại vị trí và tốc độ ≤ 35 m/s. |
| 04 | Track 5 f0–19 | Hold, nghi LBL | Hộp 9,50 m, cụm điểm dài 4,77 m | Xác minh loại xe và biên ảnh ở f0. Nếu là Car, sửa theo cụm điểm trong khoảng 3–6 m. |
| 04 | Track 90 f4–11 | Hold, nghi LBL hoặc MDL | 0 điểm suốt 8 frame | Kiểm vùng chiếu và che khuất ở f4, f8. Chỉ xóa nếu không có vật thể. |
| 04 | Từng camera | Hold | Trung vị lớn nhất của hai nhóm là 3,08 px | Đối chiếu ảnh riêng từng góc, tách hai track nghi vấn khỏi mẫu. |
| 05 | cam01 f12–19 | Hold, nghi SNS | 0,75° so với 0,5° | So f11 với f12 trên hai nhóm xe. Chỉ hiệu chỉnh nếu cả hai cùng lệch. |
| 05 | Track 3 và 8 f14–15 | Hold, nghi LBL | 95 và 91 m/s | So quỹ đạo hai ID và điểm tại f14–15. Phân biệt tráo ID với sai tâm trước khi sửa. |
| 05 | cam03 và cam05 xét riêng | Hold | 0 cờ camera, chưa xem ảnh | Kiểm đối chứng ở f12 trước khi duyệt. |

Không chạy lại bộ kiểm tra trên 05. Các điều kiện kiểm ảnh dùng cho lần rà soát thủ công tiếp theo, trong quỹ còn 20 lượt.

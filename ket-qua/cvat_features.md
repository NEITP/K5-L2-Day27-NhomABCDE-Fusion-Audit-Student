# Xưởng CVAT của NhomABCDE

## 1. Hàng đợi theo quỹ kiểm ảnh (đã triển khai)

P1 và P3 đã kiểm 6/8 cờ thực hành. Sequence 05 bổ sung 3 cờ chờ xác minh. Khi chuyển từ CSV sang CVAT, người rà soát cần biết cả cờ còn lại lẫn số lượt có thể dùng. Bảng cục bộ ghép trạng thái với nhật ký, ưu tiên cờ chưa xem và lấy hạn mức nhỏ nhất theo nhóm, sequence và track. CVAT hiển thị từng job, còn quỹ 30 lượt của lớp nằm ngoài job.

## 2. So sánh hai nhóm vận tốc

Ở 03 cam05 f0–9, xe đỗ lệch 1,93 px còn xe chạy lệch 12,48 px. Khi chọn đoạn, người rà soát cần thấy hai trung vị để tránh chỉnh nhầm ngoại chuẩn. Phép chiếu hiển thị từng hộp, phần thống kê theo vận tốc nằm ở camera_summary.csv. Có thể đưa bảng này cạnh ảnh.

## 3. Ghép cảnh báo tráo ID

Ở 03 f11–12, track 4 và 6 cùng nhảy khoảng 84 m/s. Khi hai ID đổi chỗ, giao diện nên ghép hai cờ vào một lần so sánh trước và sau. Cần kiểm tra khoảng cách chéo vì hai xe chạy song song có thể cùng tăng tốc. Bảng hiện tại vẫn tách hai dòng.

## Chạy và trình diễn

Từ gốc repo, chạy `python ket-qua/tinh-nang/review.py`, mở [review.html](tinh-nang/review.html) và bỏ chọn bộ lọc để xem toàn bộ. Bật lại để tìm track 5 và 90 của sequence 04 cùng 3 cờ của sequence 05. Mỗi track còn tối đa 3 lượt, cùng chia quỹ 10 lượt của 04 và 20 lượt toàn nhóm.

| Sequence | Dòng cờ phải rà trong CSV | Dòng hiện khi lọc |
|---|---:|---:|
| 01 | 2 | 0 |
| 02 | 0 | 0 |
| 03 | 4 | 0 |
| 04 | 2 | 2 |
| 05 | 3 | 3 |
| Tổng | 11 | 5 |

Bật thêm **Chỉ hiện sequence 05** để xem riêng 3 dòng từ `flags_holdout.csv`. Công cụ chỉ đọc CSV đã có. Nếu chưa có tệp holdout, bảng vẫn chạy trên 01–04.

1. Cam01 có bước 0,75° từ f12. Chọn track đối chứng từ danh sách trên máy P2, kiểm hạn mức với P3 rồi so f11 và f12. Ghi rõ ID thực tế cho từng lượt.
2. Track 3 và 8 cùng nhảy từ f14 sang f15. Dùng quỹ đạo số chọn góc thấy rõ hai xe. Kiểm xem hộp bám sang xe kia hay lệch khỏi cụm điểm. Ghi riêng từng lượt theo track.
3. Báo P3 kết quả gồm sequence, frame, track, camera, lý do, nhận định và người xem. Trạng thái hiển thị lấy từ CSV cờ khi tạo bảng. Nhật ký chỉ dùng để tính quỹ.

Bộ lọc ẩn 6/11 dòng đã xử lý. Đây là số dòng trên cùng đầu vào, chưa đo thời gian hoặc số click. Bảng không đồng bộ trực tiếp với CVAT. Cần tạo lại sau khi sửa CSV và kiểm quỹ track khi cờ chỉ nêu camera. Chưa khảo sát bản trả phí. Codex hỗ trợ viết mã, kiểm bằng cách đếm lại CSV và nhật ký. Công cụ không mở ảnh.

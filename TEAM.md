# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): NhomABCDE
- Lớp / Level: K5-L2
- Nhánh thực hiện: B và phân tích mở rộng C (CUSUM, hồi quy và recall trên mẫu đã kiểm)
- Repo nhóm: `K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` (`https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student`)

## Thành viên

Đầy đủ 5 thành viên. Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Đinh Quốc Tiến | 2A202603028 | 101045359+NEITP@users.noreply.github.com | P1 | Trưởng guideline & Lead (chốt `ket-qua/thresholds.yaml` kèm `# lý do:`, giữ `seq01`, tích hợp `main` và tag `lock-d27`) |
|   2 | Trần Đình Quang Vinh | 2A202603041 | — | P2 | Người chạy lệnh & Script (`labkit --health`, `scripts/fusion_checks_l2.py` Nhánh B/C, `flags_01..04.csv`, `flags_holdout.csv`, `check_report.md`, giữ `seq02`) |
|   3 | Trần Phạm Hoàng Phong | 2A202603198 | — | P3 | Trưởng nhật ký (`ket-qua/audit_log.csv`, kiểm soát chặt quỹ 30 lượt / ≤ 3 lượt mỗi track / ≤ 10 lượt mỗi sequence, giữ `seq03`) |
|   4 | Nguyễn Công Quý | 2A202603149 | — | P4 | Trưởng QC (`ket-qua/qc6.csv`, `ket-qua/decision.md`, kiểm mỗi nhận định có một con số, giữ `seq04`) |
|   5 | Phùng Danh Khoa | 2A202603206 | — | P5 | Điều phối & Báo cáo (canh giờ `timer-lab-27.html`, soát `labkit`, 5 slide `ket-qua/present.pdf`, `report/team/group_report.md`, hỗ trợ `seq05` & điểm cộng CVAT) |

Chia sequence 01–04 cho các máy: `P1 → sequence_01`, `P2 → sequence_02` (+ chạy `sequence_05` sau `lock-d27`), `P3 → sequence_03`, `P4 → sequence_04`, `P5 → hỗ trợ mở seq05 & kiểm chéo`. Một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký (`P3`) là người duy nhất ghi `ket-qua/audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng tại frame 0 của sequence_01

Trên CVAT 2.85, các cụm điểm LiDAR nằm trong cuboid và đường chiếu bám theo biên xe ở cả ba góc nhìn của hai track đối chứng. Chưa thấy dấu hiệu lệch hệ thống tại frame 0.

- **Xe đỗ, track 4** có tốc độ trung vị 0,36 m/s và 372 điểm LiDAR trong hộp sau khi lọc mặt đường. Sai lệch tâm trên cam01, cam03 và cam05 lần lượt là 1,57 / 1,27 / 2,94 px.
- **Xe chạy, track 8** có tốc độ trung vị 10,74 m/s và 376 điểm sau lọc. Sai lệch tâm theo cùng thứ tự là 0,34 / 1,19 / 0,87 px.

Script ghép được 27/30 cặp track và camera, với sai lệch từ 0,34 đến 3,43 px. Các track 4–10 có đủ ba góc. Track 1 và 3 thiếu phép ghép trên cam03, track 2 thiếu trên cam05. Các cặp thiếu được loại khỏi phép tính. Lượt làm quen ở frame 0 được miễn theo T1.

## Cá nhân

Mỗi thành viên tạo báo cáo riêng trong `report/team/` trên nhánh của mình (`feat/p1-tien-guideline-lead` đến `feat/p5-khoa-slide-report`), theo dạng `2A202603028_DinhQuocTien.md` kèm 3 câu Exit ticket.

# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): NhomABCDE
- Lớp / Level: K5-L2
- Nhánh thực hiện: B (nâng lên C nếu kịp trước mốc phút 80)
- Repo nhóm: `K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` (`https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student`)

## Thành viên

Đầy đủ 5 thành viên. Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Đinh Quốc Tiến (Lead) | 2A202603028 | 101045359+NEITP@users.noreply.github.com | P1 | Trưởng guideline & Lead (chốt `ket-qua/thresholds.yaml` kèm `# lý do:`, giữ `seq01`, tích hợp `main` và tag `lock-d27`) |
|   2 | Trần Đình Quang Vinh | 2A202603041 | cap-nhat-khi-nop | P2 | Người chạy lệnh & Script (`labkit --health`, `scripts/fusion_checks_l2.py` Nhánh B/C, `flags_01..04.csv`, `flags_holdout.csv`, `check_report.md`, giữ `seq02`) |
|   3 | Trần Phạm Hoàng Phong | 2A202603198 | cap-nhat-khi-nop | P3 | Trưởng nhật ký (`ket-qua/audit_log.csv`, kiểm soát chặt quỹ 30 lượt / ≤ 3 lượt mỗi track / ≤ 10 lượt mỗi sequence, giữ `seq03`) |
|   4 | Nguyễn Công Quý | 2A202603149 | cap-nhat-khi-nop | P4 | Trưởng QC (`ket-qua/qc6.csv`, `ket-qua/decision.md`, kiểm mỗi nhận định có một con số, giữ `seq04`) |
|   5 | Phùng Danh Khoa | 2A202603206 | cap-nhat-khi-nop | P5 | Điều phối & Báo cáo (canh giờ `timer-lab-27.html`, soát `labkit`, 5 slide `ket-qua/present.pdf`, `report/team/group_report.md`, hỗ trợ `seq05` & điểm cộng CVAT) |

Chia sequence 01–04 cho các máy: `P1 → sequence_01`, `P2 → sequence_02` (+ chạy `sequence_05` sau `lock-d27`), `P3 → sequence_03`, `P4 → sequence_04`, `P5 → hỗ trợ mở seq05 & kiểm chéo`. Một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký (`P3`) là người duy nhất ghi `ket-qua/audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: `track 4` (`v_med = 0.36 m/s`, kích thước `4.35 × 1.80 × 1.46 m`, `372` điểm LiDAR trên mặt đường trong cuboid, sai lệch chiếu `cam01: 1.6 px`, `cam03: 1.3 px`, `cam05: 2.9 px`)
- Xe chạy track: `track 8` (`v_med = 10.74 m/s`, kích thước `4.24 × 1.82 × 1.49 m`, `376` điểm LiDAR trên mặt đường trong cuboid, sai lệch chiếu `cam01: 0.3 px`, `cam03: 1.2 px`, `cam05: 0.9 px`)
- Nhân chứng đang bất đồng (nếu có): Không có bất đồng tại frame 0 — cả `10/10` track đều khớp ba nhân chứng (`364–383` điểm LiDAR trong box, sai lệch chiếu `0.3–3.4 px` trên `cam01/cam03/cam05`, thấp hơn nhiều ngưỡng `0.5° ≈ 9 px`; bước nhảy lệch calibration của `cam03` chỉ xuất hiện về sau từ frame 8)

## Cá nhân

Mỗi thành viên tạo báo cáo riêng trong `report/team/` trên nhánh của mình (`feat/p1-tien-guideline-lead` đến `feat/p5-khoa-slide-report`), theo dạng `2A202603028_DinhQuocTien.md` kèm 3 câu Exit ticket.

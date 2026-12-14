# Hướng dẫn hoàn thành Day 27 · P2 (Trần Đình Quang Vinh)

- **MSSV:** `2A202603041`
- **Bí danh ghi trong `audit_log.csv` (`reviewer`):** `P2`
- **Nhóm / Lớp / Nhánh:** `NhomABCDE` · `K5-L2` · Nhánh **B** *(lên C nếu kịp trước phút 80)*
- **Nhánh Git phụ trách:** `feat/p2-vinh-script-checks`
- **Sequence CVAT phụ trách:** `sequence_02`
- **Vai trò chính:** Người chạy lệnh & Script (`labkit --health`, `scripts/fusion_checks_l2.py` Nhánh B/C, `flags_01..04.csv`, `flags_holdout.csv`, `check_report.md`)
- **Tệp độc quyền trên nhánh (chống conflict):** `scripts/fusion_checks_l2.py`, `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/check_report.md`, `report/team/2A202603041_TranDinhQuangVinh.md`, `docs/huong-dan/P2_Vinh.md`

> **QUY TẮC BẮT BUỘC (`RULES.md`):**
> - **CVAT yêu cầu `v2.84.0` trở lên** để chiếu cuboid 3D lên ảnh 3 camera (`cam01`, `cam03`, `cam05`). Nếu máy đang ở bản cũ hơn (Day 25 `2.83` hoặc Day 26 `2.81`), nâng cấp bằng `bash scripts/upgrade_cvat.sh <thu-muc-cvat>` (trên Git Bash / WSL).
> - **Quỹ mở ảnh cả nhóm:** tối đa **30 lượt**, **≤ 3 lượt/track**, **≤ 10 lượt/sequence**. Mọi lượt mở ảnh đều gửi ngay cho **P3 (Phong)** ghi vào `ket-qua/audit_log.csv` (đủ `track_id`, `reason`, `finding`).
> - **Không commit dữ liệu cấm:** `data/`, `.zip`, `.bin`, `.pcd`, ảnh camera/ảnh chụp CVAT (`.jpg`/`.png`), `manifest`, `credentials`, `coach_*` (`labkit` tự động quét và chặn!).
> - **Hold-out (`sequence_05`):** chỉ chạy **đúng 1 lần sau khi tag `lock-d27` đã push** (phút 80), **không chỉnh lại `thresholds.yaml`** sau tag!

---

## Bước 0 · Chuẩn bị môi trường & dựng task CVAT (phút 0–15)

### 0.1. Clone repo, chuyển nhánh và cài Python

```powershell
git clone https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student.git
cd K5-L2-Day27-NhomABCDE-Fusion-Audit-Student
git checkout feat/p2-vinh-script-checks
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
```

*(Nếu Windows gặp lỗi SSL khi clone/push: `git config --global http.sslBackend openssl`. Trên macOS/Linux thay kích hoạt venv bằng `source .venv/bin/activate`.)*

### 0.2. Giải nén `day27_practice.zip` & tạo task CVAT

Khi Coach phát `day27_practice.zip`, giải nén vào thư mục `data/` (đã nằm trong `.gitignore`), rồi chạy:

```powershell
python check_setup.py --data data --cvat-url http://localhost:8080
python scripts/build_cvat_task.py --seq data/sequence_02 --out ../d27-cvat/seq02.zip
python scripts/push_cvat_labels.py create --seq data/sequence_02 --zip ../d27-cvat/seq02.zip --group NhomABCDE --host http://localhost:8080 --user <tai-khoan-cvat>
```
*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến `CVAT_PASSWORD`; tuyệt đối không ghi mật khẩu vào tệp hay commit `../d27-cvat/`.)*
---

## Lộ trình thực hiện theo từng chặng (Vai trò P2 · Người chạy lệnh & Script)

### T2 · Chạy bảng sức khỏe track cho 4 sequence (phút 15–40) → `ket-qua/track_health_01..04.csv`
1. Chạy lệnh xuất 4 tệp sức khỏe track (chạy script KHÔNG tốn lượt mở ảnh):
   ```powershell
   foreach ($s in "01","02","03","04") { python -m labkit --health "sequence_$s" }
   ```
2. Đọc phân bố `speed_ms, l_mean, size_cv, max_yaw_jump_deg, median_residual_px` trên cả 4 tệp và gửi tóm tắt số liệu cho **P1 (Tiến)** chốt 6 ngưỡng trong `ket-qua/thresholds.yaml`.
3. **(Nhánh B — để đạt mức "Vượt" trong Rubric):** Mở `scripts/fusion_checks_l2.py`, sao chép `rule_template()` để viết thêm **2 luật mới** có `@rule("<tên>")` (ví dụ: `floating_box` kiểm đáy `z - h/2` lơ lửng > 0,3 m so với mặt đường, hoặc `points_drop` phát hiện số điểm LiDAR trong box giảm đột ngột > 70% giữa 2 frame liên tiếp) và báo P1 thêm tên 2 luật vào `rules_on` trong `thresholds.yaml`. *(Nếu còn dư thời gian trước phút 65, bổ sung thêm CUSUM và hồi quy độ lệch theo tốc độ cho Nhánh C!)*

### T3 · Chạy bộ kiểm tra, điền `checked/correct` & viết `check_report.md` (phút 40–80)
1. Nhận `ket-qua/thresholds.yaml` đã chốt từ P1, rồi chạy bộ kiểm tra trên cả 4 sequence:
   ```powershell
   foreach ($s in "01","02","03","04") {
     python scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
   }
   ```
2. Phân phát danh sách cờ cho 4 máy (`seq01` → P1, `seq02` → P2, `seq03` → P3, `seq04` → P4) sao cho **mỗi luật có ≥ 3 cờ được xem** (hoặc xem tất cả nếu luật đó báo < 3 cờ).
3. Nhận kết quả xác nhận từ các bạn (và từ máy bạn cho `seq02`) → điền chính xác `checked=yes` và `correct=yes` hoặc `no` vào đúng dòng trong `ket-qua/flags_01..04.csv` *(chỉ nhận `yes`, `no` hoặc rỗng!)*.
4. Hoàn thiện `ket-qua/check_report.md`:
   - Bảng precision từng luật ghi đúng dạng **`đúng/đã xem`** (ví dụ `3/4`, không viết `%` khi mẫu nhỏ).
   - Nhắc rõ **sequence sạch** (nếu có) và mọi điều chỉnh ngưỡng phát sinh từ nó (4đ Rubric).
   - **Bảng độ lệch trung vị (px) xe đỗ vs xe chạy theo từng camera × sequence** (tiêu chí Nhánh B + 8đ tách calibration vs đồng bộ!).
   - *(Nếu lên Nhánh C: ghi kết quả CUSUM, hệ số hồi quy và `recall = đúng / tổng lỗi xác nhận`.)*
5. Commit & push trước **phút 75** để P1 merge và gắn tag `lock-d27` lúc phút 80:
   ```powershell
   git add scripts/fusion_checks_l2.py ket-qua/track_health_01..04.csv ket-qua/flags_01..04.csv ket-qua/check_report.md
   git commit -m "feat(p2): run health/checks on seq01-04 and complete check_report.md"
   git push origin feat/p2-vinh-script-checks
   ```

### T4 · Chạy Hold-out `sequence_05` ĐÚNG MỘT LẦN (phút 80–95) → `ket-qua/flags_holdout.csv`
1. **Chỉ chạy sau khi P1 đã push tag `lock-d27`** và Coach phát `day27_holdout_seq05.zip` (giải nén vào `data/sequence_05`):
   ```powershell
   git fetch origin
   git merge origin/main
   python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
   python -m labkit --checkpoint holdout
   ```
2. **TUYỆT ĐỐI KHÔNG sửa `ket-qua/thresholds.yaml`** rồi chạy lại!
3. Nếu nhóm còn quỹ lượt mở ảnh (`< 30`), phối hợp P5/P3 mở ảnh xác nhận vài cờ trọng yếu của `sequence_05` và cập nhật `checked`/`correct` vào `flags_holdout.csv` (không đổi tập cờ!). Push ngay lên nhánh để P4 làm `qc6.csv`.
4. *(Tùy chọn +10đ bonus nếu xong sớm ở phút 105–130:)* Phối hợp P5 viết script tính năng CVAT nhỏ gọn (chạy ≤ 5 dòng lệnh trên `seq01..04`) đặt vào `ket-qua/tinh-nang/`.

---

## Quy tắc Git, Báo cáo cá nhân & Nộp LMS (phút 115–180)

1. **Chỉ sửa tệp bạn được giao trên nhánh `feat/p2-vinh-script-checks`**, commit và push trước mỗi mốc (`phút 40`, **`phút 75` trước `lock-d27`**, và **`phút 130` trước nộp cuối**):
   ```powershell
   git status --short
   git add <các-tệp-của-bạn>
   git commit -m "feat(p2): <mô tả ngắn>"
   git push origin feat/p2-vinh-script-checks
   ```
2. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/2A202603041_TranDinhQuangVinh.md`:
   - Điền đủ 4 mục (ngưỡng đề xuất, 1 cờ đã xem, 1 lần đổi ý, dấu hiệu tách calib vs đồng bộ) và trả lời sắc nét cả **3 câu Exit Ticket** (5đ Rubric).
   - **Xóa sạch mọi dấu `...`** (vì `python -m labkit --checkpoint submit` tự chặn nếu còn dòng kết thúc bằng `: ...`!).
3. **Nộp LMS cá nhân:** Sau khi P1 hoàn tất `python -m labkit --checkpoint submit` (`rc=0`) và push `main`, mở `https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` trong cửa sổ ẩn danh xác nhận public, rồi **tự nộp URL fork lên LMS** trước hạn (ca sáng: `23:59` cùng ngày; ca chiều/tối: `11:59` ngày hôm sau).

### Tra cứu nhanh mã nguyên nhân & dấu hiệu tách lỗi
- **Calibration (`calib_step`) vs Đồng bộ (`moving_only`):**
  - **Calibration (`SNS`):** cả **xe đỗ và xe chạy lệch giống nhau** (bước nhảy từ 1 frame rồi giữ; `0,5° ≈ 9 px`, `0,8° ≈ 14 px` ở tâm ảnh vì `fx = fy = 1000 px`).
  - **Đồng bộ (`SNS` hoặc `PRC`):** **xe đỗ khớp**, chỉ **xe chạy lệch** và độ lệch tăng theo tốc độ.
- **Mã nguyên nhân gốc (`main_root_cause`):** `LBL` (size drift, yaw flip, ID swap, ghost) · `MDL` (ghost không điểm LiDAR) · `SNS` (calibration xoay, đồng bộ) · `PRC` (đồng bộ, quy trình/guideline).

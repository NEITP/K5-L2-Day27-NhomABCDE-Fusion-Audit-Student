# Hướng dẫn hoàn thành Day 27 · P5 (Phùng Danh Khoa)

- **MSSV:** `2A202603206`
- **Bí danh ghi trong `audit_log.csv` (`reviewer`):** `P5`
- **Nhóm / Lớp / Nhánh:** `NhomABCDE` · `K5-L2` · Nhánh **B** *(lên C nếu kịp trước phút 80)*
- **Nhánh Git phụ trách:** `feat/p5-khoa-slide-report`
- **Sequence CVAT phụ trách:** `sequence_05`
- **Vai trò chính:** Điều phối & Báo cáo (canh giờ `timer-lab-27.html`, soát `labkit`, 5 slide `ket-qua/present.pdf`, `report/team/group_report.md`, tùy chọn +10đ bonus CVAT)
- **Tệp độc quyền trên nhánh (chống conflict):** `ket-qua/present.pdf`, `report/team/group_report.md`, `ket-qua/cvat_features.md` (nếu làm bonus), `report/team/2A202603206_PhungDanhKhoa.md`, `docs/huong-dan/P5_Khoa.md`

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
git checkout feat/p5-khoa-slide-report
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
```
*(Trong T1–T3, bạn hỗ trợ canh giờ theo `docs/lab/timer-lab-27.html` và sang máy P1–P4 khi cần mở ảnh xác nhận. Ở T4 sau tag `lock-d27`, khi Coach phát `day27_holdout_seq05.zip`, bạn có thể dựng task CVAT `seq05` để mở ảnh xác nhận cờ hold-out bằng quỹ lượt còn lại:)*
```powershell
python scripts/build_cvat_task.py --seq data/sequence_05 --out ../d27-cvat/seq05.zip
python scripts/push_cvat_labels.py create --seq data/sequence_05 --zip ../d27-cvat/seq05.zip --group NhomABCDE --host http://localhost:8080 --user <tai-khoan-cvat>
```
---

## Lộ trình thực hiện theo từng chặng (Vai trò P5 · Điều phối, Slide & Báo cáo nhóm)

### T1–T4 (phút 0–95) · Canh giờ, soát mốc `labkit` & ghi *Nhật ký chỗ đau*
1. Mở đồng hồ buổi lab tại `docs/lab/timer-lab-27.html` trên trình duyệt và nhắc nhóm trước mỗi mốc 5 phút:
   - **Phút 15 (T1):** `TEAM.md` đủ 5 MSSV + ghi nhận 3 nhân chứng → `python -m labkit --checkpoint team`
   - **Phút 40 (T2):** `track_health_01..04.csv` + `thresholds.yaml` đủ 6 `# lý do:` → `python -m labkit --checkpoint thresholds`
   - **Phút 80 (T3 — MỐC CỨNG):** `flags_01..04.csv`, `audit_log.csv` (≤ 30), `check_report.md` → `python -m labkit --checkpoint flags` → P1 đẩy **tag `lock-d27`**!
   - **Phút 95 (T4):** `flags_holdout.csv` chạy 1 lần trên `sequence_05` → `python -m labkit --checkpoint holdout`
   - **Phút 135 (T5 — MỐC CỨNG):** `qc6.csv`, `decision.md`, `present.pdf`, `group_report.md`, 5 báo cáo cá nhân → `python -m labkit --checkpoint submit`
2. Ở T3–T4: hỗ trợ dựng task `seq05` (nếu cần soi ảnh hold-out bằng quỹ lượt còn lại) và ghi nhanh *Nhật ký chỗ đau CVAT* (số click/giây mất công) nếu nhóm dự định làm phần điểm cộng `+10đ` (`templates/cvat_features.md`).

### T5–T6 · Làm 5 Slide `ket-qua/present.pdf` & Báo cáo nhóm `report/team/group_report.md` (phút 95–180)
1. Đồng bộ `main` sau `lock-d27` và thu thập số liệu từ P1 (`thresholds.yaml`), P2 (`check_report.md`, `flags_holdout.csv`), P3 (`audit_log.csv`), P4 (`qc6.csv`, `decision.md`).
2. **Thiết kế `ket-qua/present.pdf` đúng 5 slide** (trình bày 6 phút + chất vấn 3 phút; mỗi kết luận trỏ về 1 con số trong hồ sơ):
   - **Slide 1:** 6 ngưỡng đã khóa và lý do từ phân bố `track_health_01..04.csv` (nhấn mạnh `calib_deg = 0,5°`).
   - **Slide 2:** 1 cờ đúng + 1 cờ sai kèm con số cụ thể & bảng precision (`đúng/đã xem`) từ `check_report.md`.
   - **Slide 3:** Tách calibration (`SNS`) hay đồng bộ (`SNS`/`PRC`) bằng bảng so sánh **xe đỗ vs xe chạy** (số px, camera, khoảng frame).
   - **Slide 4:** Kết quả hold-out `sequence_05` (`flags_holdout.csv`, chạy đúng 1 lần sau `lock-d27`).
   - **Slide 5:** Quyết định bàn giao theo đơn vị nhỏ nhất (`Release`/`Hold`/`Rework`) và điều kiện mở lại (`qc6.csv`, `decision.md`).
   - *(Slide 6 tùy chọn nếu làm bonus `+10đ`: demo 2 phút tính năng CVAT trong `ket-qua/cvat_features.md` + `ket-qua/tinh-nang/`.)*
   > **CẤM TUYỆT ĐỐI:** Không dán ảnh camera, ảnh LiDAR hay ảnh chụp CVAT vào `present.pdf`! Chỉ dùng bảng, biểu đồ và sơ đồ (khi trình bày cần minh họa thì mở trực tiếp CVAT local).
3. **Hoàn thiện `report/team/group_report.md`** (xóa sạch mọi dấu `...`) và `report/team/2A202603206_PhungDanhKhoa.md`, rồi push trước phút 130:
   ```powershell
   git add ket-qua/present.pdf report/team/group_report.md report/team/2A202603206_PhungDanhKhoa.md
   git commit -m "feat(p5): finalize 5-slide present.pdf, group_report.md and P5 personal report"
   git push origin feat/p5-khoa-slide-report
   ```

---

## Quy tắc Git, Báo cáo cá nhân & Nộp LMS (phút 115–180)

1. **Chỉ sửa tệp bạn được giao trên nhánh `feat/p5-khoa-slide-report`**, commit và push trước mỗi mốc (`phút 40`, **`phút 75` trước `lock-d27`**, và **`phút 130` trước nộp cuối**):
   ```powershell
   git status --short
   git add <các-tệp-của-bạn>
   git commit -m "feat(p5): <mô tả ngắn>"
   git push origin feat/p5-khoa-slide-report
   ```
2. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/2A202603206_PhungDanhKhoa.md`:
   - Điền đủ 4 mục (ngưỡng đề xuất, 1 cờ đã xem, 1 lần đổi ý, dấu hiệu tách calib vs đồng bộ) và trả lời sắc nét cả **3 câu Exit Ticket** (5đ Rubric).
   - **Xóa sạch mọi dấu `...`** (vì `python -m labkit --checkpoint submit` tự chặn nếu còn dòng kết thúc bằng `: ...`!).
3. **Nộp LMS cá nhân:** Sau khi P1 hoàn tất `python -m labkit --checkpoint submit` (`rc=0`) và push `main`, mở `https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` trong cửa sổ ẩn danh xác nhận public, rồi **tự nộp URL fork lên LMS** trước hạn (ca sáng: `23:59` cùng ngày; ca chiều/tối: `11:59` ngày hôm sau).

### Tra cứu nhanh mã nguyên nhân & dấu hiệu tách lỗi
- **Calibration (`calib_step`) vs Đồng bộ (`moving_only`):**
  - **Calibration (`SNS`):** cả **xe đỗ và xe chạy lệch giống nhau** (bước nhảy từ 1 frame rồi giữ; `0,5° ≈ 9 px`, `0,8° ≈ 14 px` ở tâm ảnh vì `fx = fy = 1000 px`).
  - **Đồng bộ (`SNS` hoặc `PRC`):** **xe đỗ khớp**, chỉ **xe chạy lệch** và độ lệch tăng theo tốc độ.
- **Mã nguyên nhân gốc (`main_root_cause`):** `LBL` (size drift, yaw flip, ID swap, ghost) · `MDL` (ghost không điểm LiDAR) · `SNS` (calibration xoay, đồng bộ) · `PRC` (đồng bộ, quy trình/guideline).

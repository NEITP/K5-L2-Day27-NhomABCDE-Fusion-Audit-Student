# Hướng dẫn hoàn thành Day 27 · P4 (Nguyễn Công Quý)

- **MSSV:** `2A202603149`
- **Bí danh ghi trong `audit_log.csv` (`reviewer`):** `P4`
- **Nhóm / Lớp / Nhánh:** `NhomABCDE` · `K5-L2` · Nhánh **B** *(lên C nếu kịp trước phút 80)*
- **Nhánh Git phụ trách:** `feat/p4-quy-qc-decision`
- **Sequence CVAT phụ trách:** `sequence_04`
- **Vai trò chính:** Trưởng QC (sở hữu `ket-qua/qc6.csv` và `ket-qua/decision.md`, kiểm mỗi nhận định có một con số)
- **Tệp độc quyền trên nhánh (chống conflict):** `ket-qua/qc6.csv`, `ket-qua/decision.md`, `report/team/2A202603149_NguyenCongQuy.md`, `docs/huong-dan/P4_Quy.md`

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
git checkout feat/p4-quy-qc-decision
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
python scripts/build_cvat_task.py --seq data/sequence_04 --out ../d27-cvat/seq04.zip
python scripts/push_cvat_labels.py create --seq data/sequence_04 --zip ../d27-cvat/seq04.zip --group NhomABCDE --host http://localhost:8080 --user <tai-khoan-cvat>
```
*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến `CVAT_PASSWORD`; tuyệt đối không ghi mật khẩu vào tệp hay commit `../d27-cvat/`.)*
---

## Lộ trình thực hiện theo từng chặng (Vai trò P4 · Trưởng QC & Quyết định bàn giao)

### T1–T3 (phút 0–80)
- Dựng task CVAT `D27-NhomABCDE-seq04` trên máy bạn.
- Ở T3: trực tiếp mở ảnh trên máy bạn xác nhận các cờ thuộc `sequence_04`, gửi dòng log cho P3 (`audit_log.csv`, `reviewer=P4`) và báo `checked/correct` cho P2 (`flags_04.csv`).
- Đồng thời rà chéo kết quả `check_report.md` của P2: đảm bảo **mỗi nhận định lỗi đều có con số px/độ/frame cụ thể** và tách rõ **xe đỗ vs xe chạy**.

### T5 · Hoàn thiện Phiếu QC 6 (`qc6.csv`) & Quyết định (`decision.md`) (phút 95–135 · 15đ Rubric)
1. Sau khi P1 đẩy tag `lock-d27` và P2 có đủ `flags_01..04.csv`, `check_report.md`, `flags_holdout.csv` cùng `audit_log.csv` của P3, đồng bộ `main` vào nhánh bạn:
   ```powershell
   git fetch origin
   git merge origin/main
   ```
2. **Điền đầy đủ `ket-qua/qc6.csv` (15 dòng = `sequence_01..05 × cam01/cam03/cam05`):**
   Cột bắt buộc: `seq,cam,calib_step_frame,sync_signature,flags_confirmed,flags_false,main_root_cause,verdict,condition`
   - **Kiểm chặt quy tắc `labkit` (`check_qc6`) để không bị báo lỗi:**
     - `sync_signature`: **chỉ nhận** `co`, `khong`, hoặc `chua_kiem`.
     - `verdict`: **chỉ nhận** `Release`, `Hold`, hoặc `Rework`.
     - `main_root_cause`:
       - Nếu `verdict=Rework`, hoặc `verdict=Hold` mà `sync_signature != chua_kiem`: **BẮT BUỘC** chọn 1 trong 4 mã `LBL`, `MDL`, `SNS`, `PRC` (calib → `SNS`; đồng bộ → `SNS` hoặc `PRC`; ghost → `LBL` hoặc `MDL`; cuboid/ID → `LBL`).
       - Nếu `verdict=Hold` và `sync_signature=chua_kiem`: để trống hoặc ghi `chua_kiem`.
     - `condition`: **Mọi dòng `Hold` hoặc `Rework` BẮT BUỘC có điều kiện mở lại rõ ràng** (ví dụ: `"Hiệu chỉnh lại ngoại tham số cam03 từ frame 7 đến sai lệch < 0.5 deg (< 9 px) trên xe đỗ rồi kiểm lại"`).
3. **Điền hoàn chỉnh `ket-qua/decision.md`:**
   - Ra quyết định ở **đơn vị nhỏ nhất đúng** (ví dụ: *"Rework cam03 từ frame 7"* hoặc *"Rework track 14 frame 5–12"* tốt hơn hẳn *"Hold cả sequence_02"*!).
   - Mỗi dòng bắt buộc có **Con số làm bằng chứng** (dẫn từ `flags_*.csv`, `check_report.md`, `audit_log.csv`) và **Điều kiện** rõ ràng cho mọi `Hold`/`Rework`.
4. **Kiểm tra & push trước phút 130:**
   ```powershell
   git add ket-qua/qc6.csv ket-qua/decision.md report/team/2A202603149_NguyenCongQuy.md
   git commit -m "feat(p4): finalize qc6.csv, decision.md and P4 personal report"
   git push origin feat/p4-quy-qc-decision
   ```

---

## Quy tắc Git, Báo cáo cá nhân & Nộp LMS (phút 115–180)

1. **Chỉ sửa tệp bạn được giao trên nhánh `feat/p4-quy-qc-decision`**, commit và push trước mỗi mốc (`phút 40`, **`phút 75` trước `lock-d27`**, và **`phút 130` trước nộp cuối**):
   ```powershell
   git status --short
   git add <các-tệp-của-bạn>
   git commit -m "feat(p4): <mô tả ngắn>"
   git push origin feat/p4-quy-qc-decision
   ```
2. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/2A202603149_NguyenCongQuy.md`:
   - Điền đủ 4 mục (ngưỡng đề xuất, 1 cờ đã xem, 1 lần đổi ý, dấu hiệu tách calib vs đồng bộ) và trả lời sắc nét cả **3 câu Exit Ticket** (5đ Rubric).
   - **Xóa sạch mọi dấu `...`** (vì `python -m labkit --checkpoint submit` tự chặn nếu còn dòng kết thúc bằng `: ...`!).
3. **Nộp LMS cá nhân:** Sau khi P1 hoàn tất `python -m labkit --checkpoint submit` (`rc=0`) và push `main`, mở `https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` trong cửa sổ ẩn danh xác nhận public, rồi **tự nộp URL fork lên LMS** trước hạn (ca sáng: `23:59` cùng ngày; ca chiều/tối: `11:59` ngày hôm sau).

### Tra cứu nhanh mã nguyên nhân & dấu hiệu tách lỗi
- **Calibration (`calib_step`) vs Đồng bộ (`moving_only`):**
  - **Calibration (`SNS`):** cả **xe đỗ và xe chạy lệch giống nhau** (bước nhảy từ 1 frame rồi giữ; `0,5° ≈ 9 px`, `0,8° ≈ 14 px` ở tâm ảnh vì `fx = fy = 1000 px`).
  - **Đồng bộ (`SNS` hoặc `PRC`):** **xe đỗ khớp**, chỉ **xe chạy lệch** và độ lệch tăng theo tốc độ.
- **Mã nguyên nhân gốc (`main_root_cause`):** `LBL` (size drift, yaw flip, ID swap, ghost) · `MDL` (ghost không điểm LiDAR) · `SNS` (calibration xoay, đồng bộ) · `PRC` (đồng bộ, quy trình/guideline).

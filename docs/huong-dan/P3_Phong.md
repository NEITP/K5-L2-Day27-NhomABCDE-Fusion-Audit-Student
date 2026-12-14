# Hướng dẫn hoàn thành Day 27 · P3 (Trần Phạm Hoàng Phong)

- **MSSV:** `2A202603198`
- **Bí danh ghi trong `audit_log.csv` (`reviewer`):** `P3`
- **Nhóm / Lớp / Nhánh:** `NhomABCDE` · `K5-L2` · Nhánh **B** *(lên C nếu kịp trước phút 80)*
- **Nhánh Git phụ trách:** `feat/p3-phong-audit-log`
- **Sequence CVAT phụ trách:** `sequence_03`
- **Vai trò chính:** Trưởng nhật ký (sở hữu duy nhất `ket-qua/audit_log.csv`, giữ quỹ 30 lượt mở ảnh)
- **Tệp độc quyền trên nhánh (chống conflict):** `ket-qua/audit_log.csv`, `report/team/2A202603198_TranPhamHoangPhong.md`, `docs/huong-dan/P3_Phong.md`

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
git checkout feat/p3-phong-audit-log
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
python scripts/build_cvat_task.py --seq data/sequence_03 --out ../d27-cvat/seq03.zip
python scripts/push_cvat_labels.py create --seq data/sequence_03 --zip ../d27-cvat/seq03.zip --group NhomABCDE --host http://localhost:8080 --user <tai-khoan-cvat>
```
*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến `CVAT_PASSWORD`; tuyệt đối không ghi mật khẩu vào tệp hay commit `../d27-cvat/`.)*
---

## Lộ trình thực hiện theo từng chặng (Vai trò P3 · Trưởng nhật ký & Giữ quỹ 30 lượt)

### T1–T2 (phút 0–40)
- Dựng task CVAT `D27-NhomABCDE-seq03` trên máy bạn.
- Thiết lập kênh báo cáo lượt mở ảnh chung cho 5 người (mọi bạn **bắt buộc báo trước khi mở ảnh mới** để bạn duyệt quỹ và **chỉ một mình bạn sửa `ket-qua/audit_log.csv`** → 0 conflict!).
- Lưu ý: lượt mở frame 0 của `sequence_01` ở T1 là lượt làm quen, **không ghi vào `audit_log.csv`**; xem lại bộ `(seq, frame, camera)` đã mở rồi **không tốn thêm lượt**.

### T3 · Quản lý chặt `ket-qua/audit_log.csv` (phút 40–80 · 20đ Rubric)
1. **3 giới hạn cứng `labkit` kiểm tự động (vượt 1 dòng là FAIL!):**
   - Tổng số dòng `ket-qua/audit_log.csv` **≤ 30 lượt** (nên giữ khoảng **22–25 lượt** ở T3, chừa **5–8 lượt** dự phòng cho hold-out `sequence_05` ở T4!).
   - Mỗi cặp `(seq, track_id)` **≤ 3 lượt**.
   - Mỗi `seq` **≤ 10 lượt**.
2. **Định dạng 7 cột bắt buộc của `ket-qua/audit_log.csv`:**
   `seq,frame,track_id,cam,reviewer,reason,finding`
   - `reviewer`: ghi bí danh `P1`–`P5` (không ghi tên thật).
   - `track_id`, `reason`, `finding`: **không bao giờ để trống**!
   - Ví dụ 1 dòng đạt điểm tối đa:
     `sequence_02,8,12,cam01,P2,"calib_step bao 0.72 deg tu f6; kiem xe do track 12","xe do lech trai ~13 px cung huong voi xe chay -> xac nhan loi calibration SNS"`
3. **Phối hợp cùng P2 đảm bảo đủ mẫu xác nhận:**
   - Theo dõi bảng đếm để **mỗi luật có cờ** trong `flags_01..04.csv` đều được mở xem **≥ 3 cờ** (hoặc tất cả nếu luật đó có < 3 cờ).
   - Trên máy của bạn (`sequence_03`), trực tiếp mở CVAT xác nhận các cờ thuộc `seq03` rồi gửi `checked/correct` cho P2.
4. **Tự kiểm & push trước phút 75** để P1 merge trước `lock-d27`:
   ```powershell
   git add ket-qua/audit_log.csv
   git commit -m "feat(p3): log verified CVAT openings within 30-opening budget"
   git push origin feat/p3-phong-audit-log
   ```

### T4–T5 (phút 80–135)
- Nếu T4 nhóm mở thêm ảnh trên `sequence_05` bằng phần quỹ còn lại (tổng cả 5 sequence vẫn **≤ 30 lượt** và `sequence_05 ≤ 10 lượt`), cập nhật thêm vào `ket-qua/audit_log.csv` và push lại lên nhánh `feat/p3-phong-audit-log`.
- Gửi thống kê tổng số lượt đã dùng (theo sequence và theo reviewer) cho P5 đưa vào `report/team/group_report.md` và slide.

---

## Quy tắc Git, Báo cáo cá nhân & Nộp LMS (phút 115–180)

1. **Chỉ sửa tệp bạn được giao trên nhánh `feat/p3-phong-audit-log`**, commit và push trước mỗi mốc (`phút 40`, **`phút 75` trước `lock-d27`**, và **`phút 130` trước nộp cuối**):
   ```powershell
   git status --short
   git add <các-tệp-của-bạn>
   git commit -m "feat(p3): <mô tả ngắn>"
   git push origin feat/p3-phong-audit-log
   ```
2. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/2A202603198_TranPhamHoangPhong.md`:
   - Điền đủ 4 mục (ngưỡng đề xuất, 1 cờ đã xem, 1 lần đổi ý, dấu hiệu tách calib vs đồng bộ) và trả lời sắc nét cả **3 câu Exit Ticket** (5đ Rubric).
   - **Xóa sạch mọi dấu `...`** (vì `python -m labkit --checkpoint submit` tự chặn nếu còn dòng kết thúc bằng `: ...`!).
3. **Nộp LMS cá nhân:** Sau khi P1 hoàn tất `python -m labkit --checkpoint submit` (`rc=0`) và push `main`, mở `https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` trong cửa sổ ẩn danh xác nhận public, rồi **tự nộp URL fork lên LMS** trước hạn (ca sáng: `23:59` cùng ngày; ca chiều/tối: `11:59` ngày hôm sau).

### Tra cứu nhanh mã nguyên nhân & dấu hiệu tách lỗi
- **Calibration (`calib_step`) vs Đồng bộ (`moving_only`):**
  - **Calibration (`SNS`):** cả **xe đỗ và xe chạy lệch giống nhau** (bước nhảy từ 1 frame rồi giữ; `0,5° ≈ 9 px`, `0,8° ≈ 14 px` ở tâm ảnh vì `fx = fy = 1000 px`).
  - **Đồng bộ (`SNS` hoặc `PRC`):** **xe đỗ khớp**, chỉ **xe chạy lệch** và độ lệch tăng theo tốc độ.
- **Mã nguyên nhân gốc (`main_root_cause`):** `LBL` (size drift, yaw flip, ID swap, ghost) · `MDL` (ghost không điểm LiDAR) · `SNS` (calibration xoay, đồng bộ) · `PRC` (đồng bộ, quy trình/guideline).

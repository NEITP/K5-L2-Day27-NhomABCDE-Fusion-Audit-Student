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

---

## Trạng thái thực hiện & Bàn giao của P3 (`sequence_03`)

### 1. Đã hoàn tất cho phần việc P3 trên nhánh `feat/p3-phong-audit-log`
- Tạo môi trường `.venv` (`numpy 2.5.5`, `pyyaml 6.0.4`, `cvat-sdk 2.85.0`), giải nén `day27_practice.zip` vào `data/` (`check_setup.py --data data` đạt `Sẵn sàng`).
- Nâng cấp CVAT local lên `v2.84.0`, đóng gói `../d27-cvat/seq03.zip` và tạo task **`D27-NHOMABCDE-seq03`** (`Task 6 / Job 6`, `10` tracks / `200` cuboids với đủ thuộc tính `track_id` `1..10`) tại `http://localhost:8080/tasks/6/jobs/6`.
- Đã kiểm tra **7 lượt CVAT cho `sequence_03`** và hợp nhất **`3` lượt của `P1` (`sequence_01`)** từ `origin/feat/p1-tien-guideline-lead` vào `ket-qua/audit_log.csv` (tổng hiện dùng **`10/30` lượt**, còn dư **`20` lượt**):

| STT | `seq` | `frame` | `track_id` | `cam` | `reviewer` | Kết quả kiểm tra trên CVAT `v2.84.0` |
| --: | --- | ---: | ---: | --- | --- | --- |
| 1–3 | `sequence_01` | `8, 8, 10` | `4, 8, 3` | `cam03, cam01` | `P1` | `calib_step` (`18,97`/`18,30 px` vs `2,88`/`3,86 px`) & `size_drift` (`5,44 m` vs `4,35 m`) — P1 đã bàn giao |
| 4 | `sequence_03` | `0` | `7` | `cam05` | `P3` | `moving_only` đầu đoạn: `T07` tím lệch phải khỏi xe xanh (`18,36 px`), `T10` lệch mạnh (`58,33 px`); xe đỗ `1, 3, 5, 6` ôm khít (`0,84–3,86 px`) |
| 5 | `sequence_03` | `8` | `8` | `cam05` | `P3` | `moving_only` cuối đoạn cờ: `T08` xanh lá nhạt lệch phải đè sang xe tím cạnh bên (`33,20 px`); xe đỗ `5` (`2,20 px`), `6` (`1,83 px`) vẫn khớp |
| 6 | `sequence_03` | `0` | `7` | `cam01` | `P3` | Đối chứng `cam01`: `T07` (`1,78 px`) và các xe khác khớp khít → lỗi đồng bộ khu trú ở `cam05` |
| 7 | `sequence_03` | `5` | `2` | `cam01` | `P3` | Mốc trước `yaw_flip`: trong 3D CVAT, mũi đỏ `T02` (xe đỗ cam) chỉ `top-right` (`-180°`) |
| 8 | `sequence_03` | `6` | `2` | `cam01` | `P3` | `yaw_flip` tại `f6`: mũi đỏ `T02` lật ngược `180°` sang `bottom-left` (`0°`) dù xe đứng yên (`LBL`) |
| 9 | `sequence_03` | `11` | `4` | `cam01` | `P3` | Mốc trước `implied_speed`: `T04` gắn vào xe đỗ gần (`x=23,03 m`), `T06` ở xe đỗ xa (`x=31,54 m`) |
| 10 | `sequence_03` | `12` | `6` | `cam01` | `P3` | `implied_speed` (`84 m/s`): `T06` nhảy sang xe gần (`x=23,09 m`), `T04` nhảy sang xe xa (`x=31,48 m`) → tráo ID (`LBL`) |

### 2. Bảng bàn giao `sequence_03` cho P2 (`flags_03.csv`, `check_report.md`) & P4 (`qc6.csv`, `decision.md`)

| Luật | Phạm vi `sequence_03` | Giá trị | `checked` | `correct` | Mã gốc & Gợi ý quyết định cho P4 |
| --- | --- | --- | --- | --- | --- |
| `moving_only` | `cam05`, `frame 0–9` | `moving-static 9.7 px` (xe đỗ `1,93 px` vs xe chạy `12,48 px`) | `yes` | `yes` | `SNS` hoặc `PRC` · **Rework** riêng `cam05` (đồng bộ thời gian, đặc biệt `f0–9` và kiểm luôn đoạn `T08` còn lệch đến `f15`) |
| `yaw_flip` | `track 2`, `frame 6–9` | lật `180°` (`-180° → 0° → -180°`) | `yes` | `yes` | `LBL` · **Rework** riêng `track 2` đoạn `frame 6–9` |
| `implied_speed` | `track 4`, `frame 11–12` | `84 m/s` (`84,46 m/s`) | `yes` | `yes` | `LBL` · **Rework** cặp `track 4` & `track 6` từ `frame 12–19` (đổi lại đúng ID) |
| `implied_speed` | `track 6`, `frame 11–12` | `84 m/s` (`84,44 m/s`) | `yes` | `yes` | `LBL` · (cùng cặp tráo ID với `track 4`) |

*(Lưu ý cho P4: `cam01` và `cam03` của `sequence_03` không có lỗi calibration/đồng bộ (`median ~1,7–2,2 px`), có thể `Release` theo camera nếu tách riêng lỗi nhãn `track 2` & `track 4/6`.)*

### 3. Ghi chú phần các thành viên khác chưa push trên remote (tính tới lúc cập nhật nhánh `feat/p3-phong-audit-log`)
- **`P1` (`origin/feat/p1-tien-guideline-lead`):** Đã push xong `TEAM.md`, `thresholds.yaml`, `track_health_01..04.csv`, `3` lượt CVAT `sequence_01` (đã gộp vào `audit_log.csv`).
- **`P2` (`origin/feat/p2-vinh-script-checks`):** **Chưa push mới** (mới có commit scaffold `bb31736`). Còn chờ:
  - Luật Nhánh B trong `scripts/fusion_checks_l2.py`, bảng `ket-qua/flags_01..04.csv` (cập nhật `checked=yes, correct=yes` cho `4` cờ `seq03` theo bảng trên), `ket-qua/check_report.md` (kèm bảng xe đỗ/xe chạy theo camera), và các lượt mở ảnh `sequence_02` (nếu mở) để P3 ghi tiếp vào `audit_log.csv`.
  - Chạy `sequence_05` sau khi P1 gắn tag `lock-d27` (`ket-qua/flags_holdout.csv`).
- **`P4` (`origin/feat/p4-quy-qc-decision`):** **Chưa push mới** (mới có commit scaffold `f795611`). Còn chờ:
  - Các lượt mở ảnh CVAT xác nhận `sequence_04` (`size_plausible` `track 5` và `no_support` `track 90`, nên mở `cam05` hoặc `cam01`, tránh `cam03` vì `T90` ngoài khung hình) để P3 ghi bổ sung vào `audit_log.csv`.
  - Hoàn thiện `ket-qua/qc6.csv` và `ket-qua/decision.md` ở T5.
- **`P5` (`origin/feat/p5-khoa-slide-report`):** **Chưa push mới** (mới có commit scaffold `f6da2fe`). Còn chờ:
  - Tổng hợp `report/team/group_report.md` và `ket-qua/present.pdf` (dùng số liệu hiện tại của P3: **`10/30` lượt đã ghi**, còn **`20` lượt** dự phòng cho `P2`/`P4` và `sequence_05`).
- **Nhắc nhở theo `RULES.md` mục 10:** Anh Phong tự lướt kiểm tra lại bằng mắt trên CVAT local (`http://localhost:8080/tasks/6/jobs/6`) đúng 6 góc nhìn đã đánh dấu trước khi merge `main` và nộp bài cuối.

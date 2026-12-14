# Hướng dẫn hoàn thành Day 27 · P1 (Đinh Quốc Tiến (Lead))

- **MSSV:** `2A202603028`
- **Bí danh ghi trong `audit_log.csv` (`reviewer`):** `P1`
- **Nhóm / Lớp / Nhánh:** `NhomABCDE` · `K5-L2` · Nhánh **B** *(lên C nếu kịp trước phút 80)*
- **Nhánh Git phụ trách:** `feat/p1-tien-guideline-lead`
- **Sequence CVAT phụ trách:** `sequence_01`
- **Vai trò chính:** Trưởng guideline & Lead (chốt `thresholds.yaml`, tích hợp `main`, tag `lock-d27` & nộp cuối)
- **Tệp độc quyền trên nhánh (chống conflict):** `TEAM.md`, `ket-qua/thresholds.yaml`, `report/team/2A202603028_DinhQuocTien.md`, `docs/huong-dan/P1_Tien.md`

## Kết quả P1 trên gói luyện tập ngày 14/12/2026

Task `D27-NhomABCDE-seq01` trên CVAT 2.85 có 20 frame, 3 camera mỗi frame và 200 cuboid. Codex đối chiếu các ảnh dưới đây trên giao diện CVAT local theo phân công P1. Số đo lấy từ script. Frame 0 dùng cho T1 và được miễn. Chỉ tính một lượt cho mỗi ảnh đã mở, kể cả khi xem hai xe trong cùng ảnh.

### Ba lượt để P3 hợp nhất vào nhật ký

| seq | frame | track_id | cam | reviewer | reason | finding |
| --- | ---: | ---: | --- | --- | --- | --- |
| sequence_01 | 8 | 4 | cam03 | P1 | calib_step, so xe đỗ 4 với xe chạy 8 | Cả hai hình chiếu lệch trái. Sai lệch tâm của track 4 và 8 lần lượt 18,97 và 18,30 px. |
| sequence_01 | 8 | 8 | cam01 | P1 | Đối chiếu cùng thời điểm với cam03 và lấy mốc cho track 3 | Track 8 lệch 2,88 px, track 4 lệch 3,86 px. Hình chiếu track 3 còn bám biên xe. |
| sequence_01 | 10 | 3 | cam01 | P1 | size_drift, so với cam01 frame 8 | Đường chiếu vượt biên xe. Hộp dài 5,44 m so với 4,35 m ban đầu, trong khi cụm điểm vẫn dài khoảng 4,35 m. |

### Hai cờ để P2 cập nhật

| Luật | Phạm vi | checked | correct | Đúng/đã xem trên seq01 |
| --- | --- | --- | --- | --- |
| calib_step | cam03, frame 8–19 | yes | yes | 1/1 |
| size_drift | track 3, frame 10–19 | yes | yes | 1/1 |

Mỗi cờ được xác nhận tại frame bắt đầu. Khoảng kéo dài lấy từ bộ kiểm tra. Có thể kiểm lại bằng cách so frame 8 trên cam03 với cam01, sau đó so track 3 trên cam01 ở frame 8 và 10. Mở lại đúng các ảnh trên không tốn thêm lượt.

**Ghi chú cho check_report.md.** Trên seq02, đặt `moving_px = 4` và `calib_min_frames = 1` sinh hai cờ đơn lẻ cùng ở frame 1. Giữ 4 px và tăng lên 3 frame thì không còn cờ. Chọn 6 px và 3 frame để có khoảng cách với đỉnh 4,48 px ở seq02 mà vẫn phát hiện đủ 10 frame liên tiếp trên seq03 cam05 (thấp nhất 6,28 px). Sáu luật hiện có sinh lần lượt 2, 0, 4 và 2 cờ ở seq01–04. Cần chạy lại nếu P2 bổ sung luật nhánh B, trước khi khóa cấu hình.

---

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
git checkout feat/p1-tien-guideline-lead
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
python scripts/build_cvat_task.py --seq data/sequence_01 --out ../d27-cvat/seq01.zip
python scripts/push_cvat_labels.py create --seq data/sequence_01 --zip ../d27-cvat/seq01.zip --group NhomABCDE --host http://localhost:8080 --user <tai-khoan-cvat>
```
*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến `CVAT_PASSWORD`; tuyệt đối không ghi mật khẩu vào tệp hay commit `../d27-cvat/`.)*
---

## Lộ trình thực hiện theo từng chặng (Vai trò P1 · Trưởng guideline & Lead)

### T1 · Ba nhân chứng (phút 0–15) → `TEAM.md`
1. Mở job `D27-NhomABCDE-seq01` trên CVAT local (`http://localhost:8080`), bật ảnh 3 camera (`cam01`, `cam03`, `cam05`) tại **frame 0** *(lượt làm quen này KHÔNG tính vào quỹ 30 lượt)*.
2. Quan sát 1 xe đỗ và 1 xe chạy: ba nhân chứng (LiDAR, ảnh camera, cuboid chiếu lên ảnh) có đồng ý không?
3. Ghi rõ `track_id` xe đỗ, `track_id` xe chạy và nhận định bất đồng vào mục **Ghi nhận T1** trong `TEAM.md`, chạy `python -m labkit --checkpoint team`, commit & push.

### T2 · Chốt 6 ngưỡng có lý do từ dữ liệu (phút 15–40) → `ket-qua/thresholds.yaml` (15đ Rubric)
1. Nhận 4 bảng `ket-qua/track_health_01..04.csv` từ P2 (Vinh).
2. Phân tích **phân bố cả 4 sequence** (`speed_ms`, `l_mean`, `size_cv`, `max_yaw_jump_deg`, `median_residual_px`) để chọn ngưỡng tách được đuôi bất thường (không đặt sát trung vị!).
3. Cập nhật `ket-qua/thresholds.yaml`:
   - **GIỮ NGUYÊN `calib_deg: 0.5`** (tiêu chí lô bắt buộc, đổi là `labkit` báo lỗi ngay!).
   - Đủ 6 ngưỡng bắt buộc (`calib_min_frames`, `moving_px`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames`) — **MỖI DÒNG PHẢI CÓ `# lý do: <số liệu cụ thể từ track_health_01..04.csv>` trên CÙNG MỘT DÒNG**!
   - Nếu nhóm làm **Nhánh B**, thêm tên 2 luật mới của P2 vào danh sách `rules_on`.
4. Kiểm tra mốc T2 sau khi có `track_health_01..04.csv`:
   ```powershell
   python -m labkit --checkpoint thresholds
   ```

### T3 · Khóa ngưỡng bằng tag `lock-d27` đúng phút 80 (phút 40–80)
1. Tham gia mở ảnh trên máy mình (`sequence_01`) khi cờ của P2 chỉ vào `seq01`, gửi đủ `(seq, frame, track_id, cam, P1, reason, finding)` cho P3 ghi `audit_log.csv` và báo `checked=yes, correct=yes|no` cho P2 cập nhật `flags_01.csv`.
2. Nếu gặp sequence sạch khiến nhóm cần chỉnh lại ngưỡng trước phút 80, cập nhật `ket-qua/thresholds.yaml` và nhắc P2 ghi lại lý do chỉnh vào `ket-qua/check_report.md` (4đ Rubric!).
3. **Lúc phút 78–80 — Gộp nhánh T1–T3 vào `main` và ĐẨY TAG `lock-d27`:**
   ```powershell
   git checkout main
   git fetch origin
   git merge --no-edit feat/p1-tien-guideline-lead
   git merge --no-edit origin/feat/p2-vinh-script-checks
   git merge --no-edit origin/feat/p3-phong-audit-log
   git add TEAM.md ket-qua
   python -m labkit --checkpoint flags
   git commit -m "khoa nguong day 27"
   git tag lock-d27
   git push origin main
   git push origin lock-d27
   ```
   > **TUYỆT ĐỐI KHÔNG SỬA `ket-qua/thresholds.yaml` sau tag `lock-d27`!** Coach chấm hold-out tại đúng commit `lock-d27`.

### T4–T6 · Hợp nhất nộp cuối trước phút 135 (phút 80–180)
1. Sau khi P2 chạy xong `flags_holdout.csv` (T4), P4 xong `qc6.csv` & `decision.md`, P5 xong `present.pdf` & `group_report.md`, và cả 5 bạn xong `report/team/<MSSV>_<HoTen>.md`:
2. Merge cả 5 nhánh vào `main`, kiểm tra mốc cuối:
   ```powershell
   python -m labkit --checkpoint holdout
   python -m labkit --checkpoint submit
   git status --short
   ```
3. Đạt `0 lỗi` → commit & push `main` trước phút 135!

---

## Quy tắc Git, Báo cáo cá nhân & Nộp LMS (phút 115–180)

1. **Chỉ sửa tệp bạn được giao trên nhánh `feat/p1-tien-guideline-lead`**, commit và push trước mỗi mốc (`phút 40`, **`phút 75` trước `lock-d27`**, và **`phút 130` trước nộp cuối**):
   ```powershell
   git status --short
   git add <các-tệp-của-bạn>
   git commit -m "feat(p1): <mô tả ngắn>"
   git push origin feat/p1-tien-guideline-lead
   ```
2. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/2A202603028_DinhQuocTien.md`:
   - Điền đủ 4 mục (ngưỡng đề xuất, 1 cờ đã xem, 1 lần đổi ý, dấu hiệu tách calib vs đồng bộ) và trả lời sắc nét cả **3 câu Exit Ticket** (5đ Rubric).
   - **Xóa sạch mọi dấu `...`** (vì `python -m labkit --checkpoint submit` tự chặn nếu còn dòng kết thúc bằng `: ...`!).
3. **Nộp LMS cá nhân:** Sau khi P1 hoàn tất `python -m labkit --checkpoint submit` (`rc=0`) và push `main`, mở `https://github.com/NEITP/K5-L2-Day27-NhomABCDE-Fusion-Audit-Student` trong cửa sổ ẩn danh xác nhận public, rồi **tự nộp URL fork lên LMS** trước hạn (ca sáng: `23:59` cùng ngày; ca chiều/tối: `11:59` ngày hôm sau).

### Tra cứu nhanh mã nguyên nhân & dấu hiệu tách lỗi
- **Calibration (`calib_step`) vs Đồng bộ (`moving_only`):**
  - **Calibration (`SNS`):** cả **xe đỗ và xe chạy lệch giống nhau** (bước nhảy từ 1 frame rồi giữ; `0,5° ≈ 9 px`, `0,8° ≈ 14 px` ở tâm ảnh vì `fx = fy = 1000 px`).
  - **Đồng bộ (`SNS` hoặc `PRC`):** **xe đỗ khớp**, chỉ **xe chạy lệch** và độ lệch tăng theo tốc độ.
- **Mã nguyên nhân gốc (`main_root_cause`):** `LBL` (size drift, yaw flip, ID swap, ghost) · `MDL` (ghost không điểm LiDAR) · `SNS` (calibration xoay, đồng bộ) · `PRC` (đồng bộ, quy trình/guideline).

"""Build a self-contained CVAT review queue from existing practice and holdout CSVs, without images."""
import csv
from collections import Counter
from html import escape
from pathlib import Path

out = Path(__file__).resolve().parents[1]


def read(name):
    with (out / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


log = read("audit_log.csv")
seqs = Counter(r["seq"] for r in log)
tracks = Counter((r["seq"], r["track_id"]) for r in log)
remaining = 30 - len(log)
table = []
for i in range(1, 6):
    seq = f"sequence_{i:02d}"
    source = "flags_holdout.csv" if i == 5 else f"flags_{i:02d}.csv"
    if i == 5 and not (out / source).exists():
        continue
    flags = read(source)
    for r in flags:
        pending = r["checked"] != "yes"
        tid = r["track_id"]
        quota = min(remaining, 10 - seqs[seq], 3 - tracks[seq, tid] if tid else 3)
        status = "Chờ xem" if pending else ("Đúng" if r["correct"] == "yes" else "Sai" if r["correct"] == "no" else "Chờ kết luận")
        hint = ""
        if i == 5:
            if r["rule"] == "calib_step":
                hint = "So xe đỗ và xe chạy trước và sau mốc f" + r["frame_from"]
            elif r["rule"] == "implied_speed":
                hint = "So quỹ đạo hai ID với tâm cụm điểm"
        cells = [seq[-2:], r["rule"], r["cam"] or "Track " + tid,
                 r["frame_from"] + "–" + r["frame_to"], r["value"], status,
                 ("≤ " if not tid else "") + str(max(0, quota)), hint]
        table.append((not pending, "<tr class='" + ("pending" if pending else "done") + (" holdout" if i == 5 else " practice") +
                      "'>" + "".join("<td>" + escape(v) + "</td>" for v in cells) + "</tr>"))
table.sort(key=lambda x: x[0])
html = """<!doctype html><html lang="vi"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hàng đợi kiểm ảnh</title><style>
body{font:17px/1.5 system-ui;color:#163047;margin:5vw auto;max-width:1060px;padding:1rem}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:12px;border-bottom:1px solid #ced9df}
th{background:#163047;color:white}.pending{background:#fff2cf}div{overflow:auto}
label{display:block;margin:20px 0;color:#086659;font-weight:bold}
body:has(#pending:checked) .done,body:has(#holdout:checked) .practice{display:none}input{accent-color:#086659}
</style><h1>Hàng đợi kiểm ảnh CVAT</h1>"""
html += f"<p>Còn {remaining}/30 lượt toàn nhóm. Có {sum(not x[0] for x in table)}/{len(table)} cờ chưa xem.</p>"
html += """<label><input id="pending" type="checkbox" checked> Chỉ hiện cờ chưa xem</label>
<label><input id="holdout" type="checkbox"> Chỉ hiện sequence 05</label>
<div><table><thead><tr><th>Seq</th><th>Luật</th><th>Đối tượng</th><th>Frame</th>
<th>Số đo</th><th>Kết quả</th><th>Còn lượt</th><th>Gợi ý kiểm 05</th></tr></thead><tbody>"""
html += "".join(row for _, row in table)
html += """</tbody></table></div><p>Quỹ dùng chung. Với cờ camera, kiểm lại hạn mức của track trước khi mở ảnh.
Báo P3 ghi nhật ký sau mỗi lượt. Giữ nguyên kết quả lần chạy 05. Hai dòng tốc độ có thể cùng một sự kiện.</p></html>"""
(out / "tinh-nang" / "review.html").write_text(html, encoding="utf8")

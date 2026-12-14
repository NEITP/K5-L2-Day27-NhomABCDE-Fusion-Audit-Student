"""Build a self-contained CVAT review queue from practice CSVs, without images."""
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
for i in range(1, 5):
    seq = f"sequence_{i:02d}"
    flags = read(f"flags_{i:02d}.csv")
    for r in flags:
        pending = r["checked"] != "yes"
        tid = r["track_id"]
        quota = min(remaining, 10 - seqs[seq], 3 - tracks[seq, tid] if tid else 3)
        status = "Chờ xem" if pending else ("Đúng" if r["correct"] == "yes" else "Sai" if r["correct"] == "no" else "Chờ kết luận")
        cells = [seq[-2:], r["rule"], r["cam"] or "Track " + tid,
                 r["frame_from"] + "–" + r["frame_to"], r["value"], status,
                 ("≤ " if not tid else "") + str(max(0, quota))]
        table.append((not pending, "<tr class='" + ("pending" if pending else "done") +
                      "'>" + "".join("<td>" + escape(v) + "</td>" for v in cells) + "</tr>"))
table.sort(key=lambda x: x[0])
html = """<!doctype html><html lang="vi"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hàng đợi kiểm ảnh</title><style>
body{font:17px/1.5 system-ui;color:#163047;margin:5vw auto;max-width:1060px;padding:1rem}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:12px;border-bottom:1px solid #ced9df}
th{background:#163047;color:white}.pending{background:#fff2cf}div{overflow:auto}
label{display:block;margin:20px 0;color:#086659;font-weight:bold}
body:has(input:checked) .done{display:none}input{accent-color:#086659}
</style><h1>Hàng đợi kiểm ảnh CVAT</h1>"""
html += f"<p>Còn {remaining}/30 lượt toàn nhóm. Có {sum(not x[0] for x in table)}/{len(table)} cờ chưa xem.</p>"
html += """<label><input type="checkbox" checked> Chỉ hiện cờ chưa xem</label>
<div><table><thead><tr><th>Seq</th><th>Luật</th><th>Đối tượng</th><th>Frame</th>
<th>Số đo</th><th>Kết quả</th><th>Còn lượt</th></tr></thead><tbody>"""
html += "".join(row for _, row in table)
html += """</tbody></table></div><p>Quỹ dùng chung. Với cờ camera, kiểm lại hạn mức của track trước khi mở ảnh.
Sau mỗi lượt, cập nhật nhật ký và CSV cờ rồi tạo lại bảng.</p></html>"""
(out / "tinh-nang" / "review.html").write_text(html, encoding="utf8")

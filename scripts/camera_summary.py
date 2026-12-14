"""Recompute camera diagnostics for practice data only."""
from pathlib import Path
import csv
import numpy as np
import yaml
from fusion_checks_l2 import load_context


def summarize(ctx, cam, lo=0, hi=None):
    rows = [r for r in ctx["residuals"] if r["cam"] == cam and
            r["frame"] >= lo and (hi is None or r["frame"] <= hi)]
    groups = [[r["px"] for r in rows if r["moving"] == m] for m in (False, True)]
    med = [round(float(np.median(g)), 2) if g else "" for g in groups]
    speed = [ctx["speeds"][r["track_id"]] for r in rows]
    slope = intercept = ""
    if all(groups) and np.ptp(speed) > 0:
        slope, intercept = np.polyfit(speed, [r["px"] for r in rows], 1).round(3)
    # One-sided CUSUM of parked residuals above the angular tolerance.
    limit = ctx["calib"]["intrinsic"][cam][0][0] * np.tan(np.deg2rad(ctx["th"]["calib_deg"]))
    acc, start, onset = 0, None, ""
    for f in sorted({r["frame"] for r in rows}):
        parked = [r["px"] for r in rows if r["frame"] == f and not r["moving"]]
        if not parked or (start is not None and f != prev + 1):
            acc, start = 0, None
        prev = f
        if not parked:
            continue
        if acc == 0:
            start = f
        acc = max(0, acc + np.median(parked) - limit)
        if acc >= 2 * limit and f - start + 1 >= ctx["th"]["calib_min_frames"]:
            onset = start
            break
    return [ctx["seq"], cam, lo, hi if hi is not None else ctx["labels"][-1]["frame"],
            *map(len, groups), *med, slope, intercept, onset]


if __name__ == "__main__":
    out = Path("ket-qua")
    th = yaml.safe_load((out / "thresholds.yaml").read_text(encoding="utf8"))
    with (out / "camera_summary.csv").open("w", newline="", encoding="utf8") as fp:
        writer = csv.writer(fp, lineterminator="\n")
        writer.writerow("seq cam first last parked_n moving_n parked_px moving_px slope intercept cusum_start".split())
        for i in range(1, 5):
            ctx = load_context(f"data/sequence_0{i}", th)
            for cam in sorted(ctx["calib"]["intrinsic"]):
                writer.writerow(summarize(ctx, cam))
                if (i, cam) == (1, "cam03"):
                    writer.writerow(summarize(ctx, cam, 8, 19))
                if (i, cam) == (3, "cam05"):
                    writer.writerow(summarize(ctx, cam, 0, 9))

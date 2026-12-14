import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from fusion_checks_l2 import floating_box, points_drop
from camera_summary import summarize


def test_drop_needs_adjacent_frames_and_strict_threshold():
    ctx = dict(seq="test", th=dict(min_points=10, drop_fraction=.7),
               tracks={1: [dict(frame=i) for i in (0, 1, 2, 4)]},
               counts={(1, 0): 100, (1, 1): 30, (1, 2): 8, (1, 4): 0})
    assert [f["frame_from"] for f in points_drop(ctx)] == [1]


def test_floating_needs_two_frames():
    ctx = dict(seq="test", th=dict(bottom_gap_m=.3), labels=[
        dict(frame=i, objects=[dict(track_id=j, h=2, z=int(j == 1 and i in (0, 2, 3)))
                               for j in range(3)]) for i in range(4)])
    assert [(r["track_id"], r["frame_from"], r["frame_to"])
            for r in floating_box(ctx)] == [(1, 2, 3)]


def test_camera_step_and_empty_camera():
    ctx = dict(seq="test", th=dict(calib_deg=.5, calib_min_frames=3),
               calib=dict(intrinsic={"a": [[1000]], "b": [[1000]]}),
               labels=[dict(frame=6)], speeds={0: 0, 1: 10},
               residuals=[dict(cam="a", frame=f, track_id=t, moving=bool(t),
                               px=(20 if f >= 4 else 2) + 10*t)
                          for f in range(7) for t in (0, 1)])
    assert summarize(ctx, "a")[-1] == 4
    assert summarize(ctx, "a", 4, 6)[-3] == 1
    assert summarize(ctx, "b")[-3:] == ["", "", ""]

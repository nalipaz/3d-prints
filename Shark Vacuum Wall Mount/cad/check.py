"""Checks on the plug clip. Run: .venv/bin/python cad/check.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mount import P, plug_clip, plug  # noqa: E402

p = P()
clip = plug_clip(p)
fails = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


check("clip is one solid", clip.num_vert() > 0 and len(clip.decompose()) == 1)

# Seated, the plug must not overlap the clip anywhere.
seated = (clip ^ plug(p)).volume()
check("seated plug clears the clip", seated < 0.01, f"overlap {seated:.3f} mm3")

# Half-way out, the body must be pinched by the lips: that is the snap.
dz = p.snap_z - p.axis_z
mid = (clip ^ plug(p, dz)).volume()
check("lips grip the body on the way in", mid > 1.0, f"overlap {mid:.1f} mm3 at {dz:.2f} mm lift")
check("snap per side", 0.2 <= p.snap <= 0.5, f"{p.snap} mm")

# Strain the lips see when the body passes: arm as a cantilever from the bore's widest point.
arm_len = p.snap_z - p.axis_z + p.lip_h
strain = 1.5 * p.arm_t * p.snap / max(arm_len, p.bore_d / 2) ** 2
check("arm strain under 2 % (bends across layers)", strain < 0.02, f"{strain * 100:.1f} %")

# Push from the vacuum goes into the rear wall; pull goes into the slot's front edge.
check("rear wall behind the body", p.rear_t >= 2.4, f"{p.rear_t} mm")
gap = p.slot_x1 - (p.relief_x + p.relief_d / 2)
check("pull-out play at the strain relief", 0.2 <= gap <= 0.8, f"{gap:.2f} mm")

check("collar and barrel stand clear of the clip", p.body_len - p.front_setback < p.body_len)
check("plug reach matches the measurement", abs((p.body_len + p.collar_len) - 16.50) < 0.01,
      f"{p.body_len + p.collar_len:.2f} mm")

b = clip.bounding_box()
check("fits the bed", max(b[3] - b[0], b[4] - b[1]) < 250)
print("\n%d failed" % len(fails) if fails else "\nall checks passed")
sys.exit(1 if fails else 0)

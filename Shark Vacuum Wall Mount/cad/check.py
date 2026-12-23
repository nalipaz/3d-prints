"""Checks on the mount. Run: .venv/bin/python cad/check.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mount import box, P, mount, battery, plug, plug_seat_test, print_pose  # noqa: E402

p = P()
m = mount(p)
fails = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


check("mount is one solid", len(m.decompose()) == 1)
b = print_pose(m).bounding_box()
check("fits the bed with margin", max(b[3] - b[0], b[4] - b[1]) < 220,
      f"{b[3] - b[0]:.0f} x {b[4] - b[1]:.0f} mm footprint, {b[5] - b[2]:.0f} mm tall")

# --- the slide: battery moves left along the wall from clear of the arm to home ---
start = p.arm_len + 2.0
worst = max((m ^ battery(p, dx)).volume() for dx in np.linspace(0, start, 60))
check("battery clears the mount along the whole slide", worst < 0.01, f"worst overlap {worst:.3f} mm3")
check("battery cannot come straight off the wall when home",
      (m ^ battery(p).translate([0, 3.0, 0])).volume() > 50)
check("battery can reach the wall at the start of the slide",
      (m ^ battery(p, start).translate([0, 3.0, 0])).volume() < 0.01, f"start {start:.0f} mm right of home")

# --- the plug meets the port squarely ---
# The battery's port is at (port_y, port_z) from its back face and bottom edge; the seat's bore is
# cut at the same y and z in the mount's frame, whose y = 0 and z = 0 are where the slot holds those faces.
reach = p.collar_len + p.barrel_len                 # barrel tip, right of the battery's home end face
check("battery is guided before the barrel tip reaches the port",
      min(p.arm_len, p.ledge_len) - p.lead_in >= reach + 2,
      f"full guiding from {min(p.arm_len, p.ledge_len) - p.lead_in:.0f} mm out, tip at {reach:.1f} mm")
check("play between plate and arm is within what the barrel's tip can take up", p.clr <= 0.5, f"{p.clr} mm")
check("battery rests on the ledge at the port's height", (m ^ battery(p).translate([0, 0, -0.3])).volume() > 0.5)
lo, hi = p.arm_z0 - p.opening_bottom, p.neck_under - p.arm_z1
check("arm stays inside the handle opening over the whole height adjustment",
      min(lo, hi) - p.screw_adjust >= 1.0, f"{lo:.1f} mm under, {hi:.1f} mm over, adjustment +/-{p.screw_adjust} mm")
front_low = (m ^ box(-300, 300, p.low_y + 0.01, 300, p.zb - 1, p.arm_z0 - 0.01)).volume()
check("below the handle opening the mount stays within %.0f mm of the wall, clear of the dust cup" % p.low_y,
      front_low < 0.01)

# --- the plug seat ---
check("seated plug clears the mount", (m ^ plug(p, barrel=False)).volume() < 0.01)
ins = (m ^ plug(p, dx=p.collar_len + 0.5, barrel=False)).volume()
check("lip and pinch grip the plug on its way in", ins > 0.3, f"overlap {ins:.2f} mm3")
check("plug cannot be pushed back through the block", (m ^ plug(p, dx=-1.0, barrel=False)).volume() > 20)
check("collar stands proud of the block", p.face_gap > 0 and p.face_gap < p.collar_len)
wall = min(p.port_y, p.low_y - p.port_y, p.port_z - p.zb) - p.bore_d / 2
check("at least 2 mm of plastic around the bore", wall >= 2.0, f"{wall:.1f} mm")

# --- screws ---
for x, z in p.screws():
    behind_arm = -6 < x < p.arm_len + 6 and p.arm_z0 - 6 - p.screw_adjust < z < p.arm_z1 + 6 + p.screw_adjust
    check(f"screw at x={x:.0f}, z={z:.0f} can be reached with a driver", x > 6 and not behind_arm)

check("test piece is one solid", len(plug_seat_test(p).decompose()) == 1)
print("\n%d failed" % len(fails) if fails else "\nall checks passed")
sys.exit(1 if fails else 0)

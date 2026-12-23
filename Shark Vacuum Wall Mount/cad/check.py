"""Checks on the mount. Run: .venv/bin/python cad/check.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mount import P, mount, battery, plug, plug_seat_test  # noqa: E402

p = P()
m = mount(p)
fails = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


check("mount is one solid", len(m.decompose()) == 1)
b = m.bounding_box()
check("fits the bed with margin", max(b[3] - b[0], b[4] - b[1]) < 220, f"{b[3] - b[0]:.0f} x {b[4] - b[1]:.0f} mm footprint")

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
      min(p.arm_len, p.trough_len) - p.lead_in >= reach + 3,
      f"full guiding from {min(p.arm_len, p.trough_len) - p.lead_in:.0f} mm out, tip at {reach:.1f} mm")
check("sideways play in the slot is within what the barrel's tip can take up", p.clr <= 0.5, f"{p.clr} mm")
check("arm fits between the battery and the grip", p.y_front + 3 <= p.grip_to_back,
      f"arm front at {p.y_front:.1f} mm, grip at {p.grip_to_back} mm")
check("arm is lower than the handle opening is tall", p.arm_top - p.zb <= p.handle_opening_h - 3,
      f"{p.arm_top - p.zb:.1f} of {p.handle_opening_h} mm")

# --- the plug seat ---
check("seated plug clears the mount", (m ^ plug(p, barrel=False)).volume() < 0.01)
ins = (m ^ plug(p, dx=p.collar_len + 0.5, barrel=False)).volume()
check("lip and pinch grip the plug on its way in", ins > 0.3, f"overlap {ins:.2f} mm3")
check("plug cannot be pushed back through the block", (m ^ plug(p, dx=-1.0, barrel=False)).volume() > 20)
check("collar stands proud of the block", p.face_gap > 0 and p.face_gap < p.collar_len)
wall = min(p.port_y, p.y_front - p.port_y, p.port_z - p.zb) - p.bore_d / 2
check("at least 2 mm of plastic around the bore", wall >= 2.0, f"{wall:.1f} mm")

# --- screws ---
for x, z in p.screws():
    reachable = z > p.arm_top + p.screw_head_d / 2 or x < p.x_block_l - p.screw_head_d / 2
    check(f"screw at x={x:.0f}, z={z:.0f} can be reached with a driver", reachable)

check("test piece is one solid", len(plug_seat_test(p).decompose()) == 1)
print("\n%d failed" % len(fails) if fails else "\nall checks passed")
sys.exit(1 if fails else 0)

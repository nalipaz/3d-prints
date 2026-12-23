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
start = p.lip_len + 2.0
worst = max((m ^ battery(p, dx)).volume() for dx in np.linspace(0, start, 60))
check("battery clears the mount along the whole slide", worst < 0.01, f"worst overlap {worst:.3f} mm3")
check("battery cannot come straight off the wall when home",
      (m ^ battery(p).translate([0, 3.0, 0])).volume() > 50)
check("battery can reach the wall at the start of the slide",
      (m ^ battery(p, start).translate([0, 3.0, 0])).volume() < 0.01, f"start {start:.0f} mm right of home")

# --- the plug meets the port squarely ---
# The battery's port is at (port_y, port_z) from its back face and bottom edge; the seat's bore is
# cut at the same y and z in the mount's frame, whose y = 0 and z = 0 are where the slot holds those faces.
reach = p.reach                                     # barrel tip, right of the battery's home end face
check("battery is on the height wedge before the barrel tip reaches the port",
      p.ledge_len - 2 * p.lead_in >= reach + 2, f"on the wedge from {p.ledge_len - 2 * p.lead_in:.0f} mm out, tip at {reach:.1f} mm")
early = reach - p.lip_len
check("barrel is at most 3 mm into the port before the lip starts over the battery", early <= 3.0,
      f"{max(early, 0):.1f} mm; until then the wall plate and the wedge guide it")
check("play between plate and lip is within what the barrel's tip can take up", p.clr <= 0.5, f"{p.clr} mm")
check("battery rests on the wedges at the port's height", (m ^ battery(p).translate([0, 0, -0.3])).volume() > 0.5)
check("lip stops short of the housing", p.lip_len + 1.5 <= p.housing_x0, f"lip to {p.lip_len} mm, housing from {p.housing_x0:.2f} mm")
check("mount's top is below the handle's neck", p.top + p.screw_adjust < p.neck_under, f"{p.top} of {p.neck_under} mm")
check("mount's bottom is above the dust cup's rim", p.zb > 0, f"{p.zb} mm above the battery's bottom edge")

# --- the plug seat ---
V = lambda **kw: (m ^ plug(p, **kw)).volume()
check("seated plug clears the mount", V() < 0.01, f"{V():.3f} mm3")
check("fork holds the plug against the vacuum's push", V(dx=-0.5) > 5, f"overlap {V(dx=-0.5):.0f} mm3 if moved 0.5 mm")
check("fork holds the plug when the vacuum pulls away", V(dx=1.0) > 5, f"overlap {V(dx=1.0):.0f} mm3 if moved 1 mm")
check("fork fits the groove", p.fork_t + 0.3 <= 1.62, f"fork {p.fork_t} mm, groove 1.62 mm at the least the readings allow")
check("turned flange cannot come back out the front", V(dy=2.0) > 5, f"overlap {V(dy=2.0):.0f} mm3 if moved 2 mm")
check("turned flange cannot ride up or down out of the pocket", min(V(dz=1.5), V(dz=-1.5), V(dy=1.5, dz=1.5)) > 1)
worst = max(V(dy=t, turn=90) for t in np.linspace(26, 0, 50))
check("plug slides in level from the front, cable toward you, barrel and all", worst < 0.01, f"worst overlap {worst:.3f} mm3")
worst = max(V(turn=a) for a in np.linspace(90, 0, 31))
check("flange turns a quarter turn in its pocket", worst < 0.01, f"worst overlap {worst:.3f} mm3")
check("slot is wider than the flange's short side and narrower than its long side",
      p.flange_short < p.flange_short + p.slot_fit < p.body_d - 3, f"{p.flange_short + p.slot_fit:.1f} mm")
check("barrel's tip stops short of the port's end with the battery home", p.flange_gap > 0, f"{p.flange_gap} mm")

check("rear wall backs the plug's body", V(dx=-(p.rear_gap + 0.5)) > 30 and p.rear_t >= 3)
check("surround covers the body's whole length above, below and behind",
      (m ^ plug(p, barrel=False).translate([0, 0, 1.5])).volume() > 40 and (m ^ plug(p, barrel=False).translate([0, -1.5, 0])).volume() > 40)

# --- printing on its back (up is out from the wall) ---
mesh = m.to_mesh()
v, t = np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts)
tri = v[t]
n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
area = np.linalg.norm(n, axis=1) / 2
yc = tri[:, :, 1].mean(axis=1)
steep = (n[:, 1] / (2 * area + 1e-12) < -0.75) & (yc > -p.plate_t + 0.2) & (area > 1e-9)
under_lip = steep & (yc > p.y_lip - 3.1)   # lip, and the wedge under the battery's front corner at its foot
 & (yc < p.y_lip + p.lead_in * 0.6 + 0.1)   # flat underside and its lead-in ramp
check("the lip and the front wedge at its foot are the only overhangs that need supports", area[steep & ~under_lip].sum() < 25,
      f"lip {area[under_lip].sum():.0f} mm2, elsewhere {area[steep & ~under_lip].sum():.0f} mm2")

# --- screws ---
for x, z in p.screws():
    check(f"screw at x={x:.0f}, z={z:.0f} can be reached with a driver", x - p.screw_head_d / 2 > p.lip_len + 3)

check("test piece is one solid", len(plug_seat_test(p).decompose()) == 1)
print("\n%d failed" % len(fails) if fails else "\nall checks passed")
sys.exit(1 if fails else 0)

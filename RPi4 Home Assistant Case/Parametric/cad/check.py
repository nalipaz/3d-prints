#!/usr/bin/env python3
"""Checks for case.scad: every option combination renders as one closed solid, the lid and
base do not collide, the snap hooks hold, and a Pi 4 board and each fan size fit.

Needs OpenSCAD on the PATH and the packages in requirements.txt:

    python3 cad/check.py      (from the Parametric folder)
"""
import itertools
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

SCAD = Path(__file__).with_name("case.scad")
TMP = Path(tempfile.mkdtemp())
failures = []


def render(part, scad=SCAD, **opts):
    out = TMP / "part.stl"
    args = ["openscad", "--backend=manifold", "--export-format", "binstl", "-D", f'check="{part}"']
    for k, v in opts.items():
        quoted = isinstance(v, str) and v not in ("true", "false")
        args += ["-D", f'{k}="{v}"' if quoted else f"{k}={v}"]
    r = subprocess.run(args + ["-o", str(out), str(scad)], capture_output=True, text=True)
    if r.returncode or "WARNING" in r.stderr or "ERROR" in r.stderr:
        sys.exit(r.stderr)
    return trimesh.load(out)


def solid(mesh):
    mesh.merge_vertices()
    return Manifold(Mesh(vert_properties=np.asarray(mesh.vertices, dtype=np.float32),
                         tri_verts=np.asarray(mesh.faces, dtype=np.uint32)))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def expect(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok:
        failures.append(text)


def one_solid(label, mesh):
    expect(mesh.is_watertight and mesh.body_count == 1, f"{label}: one closed solid")


B = ("true", "false")
print("== every base")
for fast, feet, wall, vents in itertools.product(("snap", "screws"), B, B, B):
    one_solid(f"base {fast} feet={feet} wall_mount={wall} vents={vents}",
              render("base", lid_fastening=fast, feet=feet, wall_mount_holes=wall, base_vents=vents))

print("== every lid")
for fast, vents, logo in itertools.product(("snap", "screws"), B, B):
    one_solid(f"lid {fast} vents={vents} logo={logo}",
              render("lid", lid_fastening=fast, top_vents=vents, side_vents=vents, logo=logo))
for fan, mount, grill, thick in itertools.product((25, 30, 40, 50), ("clips", "screws"), ("logo", "rings"), (5, 7, 15)):
    one_solid(f"lid fan={fan} {mount} {grill} thickness={thick}",
              render("lid", fan=fan, fan_mount=mount, fan_grill=grill, fan_thickness=thick))

# Assembled fit. The lid is modelled as printed, so turn it over about Y and set its rim on the base.
print("== lid on base")
for fast, feet in itertools.product(("snap", "screws"), B):
    foot = 2.5 if feet == "true" else 0
    rim, floor_top, lid_h = foot + 1, foot + 2, 24.62
    base = solid(render("base", lid_fastening=fast, feet=feet))
    lid = solid(render("lid", lid_fastening=fast)).rotate([0, 180, 0]).translate([0, 0, rim + lid_h])
    name = f"{fast} feet={feet}"
    expect((base ^ lid).volume() < 0.01, f"{name}: lid and base do not collide ({(base ^ lid).volume():.3f} mm3)")
    if fast == "snap":
        held = (base ^ lid.translate([0, 0, 1])).volume()
        expect(held > 0.5, f"{name}: lid lifted 1 mm is caught by the hooks ({held:.2f} mm3 overlap)")
    # a bare Pi 4 board with its four 2.7 mm holes, resting on the pegs or standoffs
    seat = floor_top + (2.5 if fast == "snap" else 2.4)
    board = box(-41.4, 43.6, -29.55, 26.45, seat, seat + 1.5)
    for x, y in ((-37.9, 22.95), (20.1, 22.95), (-37.9, -26.05), (20.1, -26.05)):
        board -= Manifold.cylinder(3, 1.35, 1.35, 48).translate([x, y, seat - 1])
    expect((board ^ base).volume() < 0.01, f"{name}: board sits on the base without collision")
    expect((board ^ lid).volume() < 0.01, f"{name}: board clears the lid")
    gap = (rim + 5.2) - (seat + 1.5)
    expect(0 <= gap <= 0.5, f"{name}: lid posts stop {gap:.2f} mm above a 1.5 mm board")

print("== fans in the cradle (lid as printed)")
for fan, thick in itertools.product((25, 30, 40, 50), (5, 7, 10, 15)):
    lid_mesh = render("lid", fan=fan, fan_thickness=thick)
    lid = solid(lid_mesh)
    fx, fy = (8.9 if fan == 50 else 0), (-1.55 if fan >= 40 else 0)
    body = box(fx - fan / 2, fx + fan / 2, fy - fan / 2, fy + fan / 2, 1.42, 1.42 + thick)
    expect((body ^ lid).volume() < 0.01, f"fan {fan} x {thick}: body fits the cradle ({(body ^ lid).volume():.3f} mm3)")
    held = (body.translate([0, 0, 1]) ^ lid).volume()
    expect(held > 0.3, f"fan {fan} x {thick}: clips hold it ({held:.2f} mm3 overlap when pulled 1 mm)")
    # USB and Ethernet sockets stand 16 mm above the board at the lid's -X end
    board_top = 24.62 + thick - 5.2
    sockets = box(-46, -24, -28.5, 25, board_top - 16, board_top)
    cradle = lid ^ box(fx - fan / 2 - 3, fx + fan / 2 + 3, fy - fan / 2 - 3, fy + fan / 2 + 3, 1.43, 1.42 + thick + 1.4)
    expect((cradle ^ sockets).volume() < 0.01, f"fan {fan} x {thick}: cradle clears the USB and Ethernet sockets")

# The two files uploaded to MakerWorld are generated from case.scad; they must be current and
# must build the same parts as case.scad does with the same settings.
print("== upload files")
sys.path.insert(0, str(SCAD.parent))
from make_variants import OUT, build

for filename, text in build().items():
    path = OUT / filename
    expect(path.exists() and path.read_text() == text, f"{filename}: up to date with case.scad")
same = lambda a, b: abs(a.volume - b.volume) < 0.01 and np.allclose(a.bounds, b.bounds, atol=1e-4)
no_fan, with_fan = OUT / "RPi 4 Case without Fan.scad", OUT / "RPi 4 Case with Fan.scad"
for part in ("lid", "inlay", "base"):
    expect(same(render(part, no_fan), render(part)), f"no-fan file, defaults: {part} matches case.scad")
    if part != "inlay":
        expect(same(render(part, with_fan), render(part, fan=30)), f"with-fan file, defaults: {part} matches case.scad")
expect(same(render("lid", no_fan, lid_fastening="screws", logo="false", side_vents="false"),
            render("lid", lid_fastening="screws", logo="false", side_vents="false")), "no-fan file, screws and no logo: lid matches")
expect(same(render("lid", with_fan, fan=50, fan_thickness=10, fan_mount="screws"),
            render("lid", fan=50, fan_thickness=10, fan_mount="screws")), "with-fan file, 50 mm screwed fan: lid matches")

print("\n%d failed" % len(failures) if failures else "\nall checks passed")
sys.exit(1 if failures else 0)

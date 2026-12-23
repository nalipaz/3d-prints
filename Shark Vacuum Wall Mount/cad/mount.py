"""Shark UZ565HV5 wall mount: parts that hold the charger plug so the vacuum
slides onto it.

Run:  .venv/bin/python cad/mount.py     (writes out/test-fit/)

Frame used in this file (the print frame of the plug clip):
  x  along the plug's barrel; +x is the direction the barrel points (into the battery)
  y  across the clip; -y is the side the cable leaves on (down, on the wall)
  z  away from the wall; z = 0 is the clip's back face, which is also the bed
"""
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from manifold3d import Manifold, CrossSection


@dataclass
class P:
    # --- measured by the user with calipers, 2026-12-23 ---
    battery_w: float = 77.95        # battery width, left to right
    plugged_w: float = 94.45        # battery plus the plug pushed home
    body_d: float = 12.39           # plug's plastic body, a cylinder on the barrel's axis
    collar_d: float = 7.45          # small collar at the base of the barrel
    collar_len: float = 1.78
    barrel_d: float = 5.49
    grip_to_back: float = 45.73     # inside of the handle grip to the battery's back face
    handle_opening_h: float = 48.19

    # --- estimated from photos, not measured: the test piece checks these ---
    relief_d: float = 6.0           # cable strain relief where it leaves the body
    relief_x: float = 4.5           # its centre, from the body's rear face
    barrel_len: float = 9.5         # barrel past the collar

    # --- clip ---
    fit: float = 0.2                # bore is this much larger than the body
    snap: float = 0.25              # each lip closes over the body by this much
    arm_t: float = 2.0
    spine_t: float = 3.0            # under the body; sets the barrel's height off the back
    rear_t: float = 3.0             # wall behind the plug that takes the push
    lip_h: float = 1.1              # lead-in above the snap point
    relief_gap: float = 1.0         # slot is this much wider than the strain relief
    front_setback: float = 0.5      # clip stops this far short of the body's front face

    @property
    def stickout(self):             # plug's reach out of the battery's end face
        return self.plugged_w - self.battery_w

    @property
    def body_len(self):             # derived: assumes the collar's face seats on the battery
        return self.stickout - self.collar_len

    @property
    def bore_d(self):
        return self.body_d + self.fit

    @property
    def axis_z(self):               # barrel axis above the clip's back face
        return self.spine_t + self.bore_d / 2

    @property
    def clip_w(self):
        return self.bore_d + 2 * self.arm_t

    @property
    def mouth_w(self):
        return self.body_d - 2 * self.snap

    @property
    def snap_z(self):               # where the lips are narrowest
        r, h = self.bore_d / 2, self.mouth_w / 2
        return self.axis_z + (r * r - h * h) ** 0.5

    @property
    def clip_h(self):
        return self.snap_z + self.lip_h

    @property
    def slot_x1(self):              # front edge of the strain-relief slot
        return self.relief_x + (self.relief_d + self.relief_gap) / 2


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def along_x(cs, x0, x1):
    """Extrude a (y, z) cross-section from x0 to x1."""
    m = cs.extrude(x1 - x0)                      # section (u, v), extruded along w
    return m.transform(np.array([[0, 0, 1, x0],  # x = w
                                 [1, 0, 0, 0],   # y = u
                                 [0, 1, 0, 0.0]]))  # z = v


def cyl_x(d, x0, x1, y=0.0, z=0.0, n=96):
    return along_x(CrossSection.circle(d / 2, n).translate([y, z]), x0, x1)


def cyl_y(d, y0, y1, x, z, n=64):
    m = Manifold.cylinder(y1 - y0, d / 2, d / 2, n)       # along z
    return m.transform(np.array([[1, 0, 0, x],
                                 [0, 0, 1, y0],
                                 [0, -1, 0, z.real if isinstance(z, complex) else z]]))


def clip_profile(p: P):
    """(y, z) section of the clip: a C that opens away from the wall."""
    w, h = p.clip_w, p.clip_h
    body = CrossSection.square([w, h]).translate([-w / 2, 0])
    bore = CrossSection.circle(p.bore_d / 2, 128).translate([0, p.axis_z])
    m = p.mouth_w / 2
    mouth = CrossSection([[(-m, p.axis_z), (m, p.axis_z), (m, p.snap_z),
                           (m + p.lip_h, h + 0.01), (-m - p.lip_h, h + 0.01), (-m, p.snap_z)]])
    return body - bore - mouth


def plug_clip(p: P):
    """Clip for the plug alone. x = 0 is the body's rear face."""
    x_front = p.body_len - p.front_setback
    clip = along_x(clip_profile(p), 0.0, x_front)
    rear = box(-p.rear_t, 0.0, -p.clip_w / 2, p.clip_w / 2, 0.0, p.clip_h)
    # slot for the strain relief: the cable leaves toward -y, and the plug drops in from +z
    slot = box(0.0, p.slot_x1, -p.clip_w, 0.0,
               p.axis_z - (p.relief_d + p.relief_gap) / 2, p.clip_h + 1)
    return (clip + rear) - slot


def plug(p: P, dz=0.0):
    """The charger plug, seated in the clip (dz lifts it out toward +z)."""
    z = p.axis_z + dz
    body = cyl_x(p.body_d, 0.0, p.body_len, 0, z)
    collar = cyl_x(p.collar_d, p.body_len, p.body_len + p.collar_len, 0, z)
    barrel = cyl_x(p.barrel_d, p.body_len, p.body_len + p.collar_len + p.barrel_len, 0, z)
    relief = cyl_y(p.relief_d, -p.body_d / 2 - 12.0, 0.0, p.relief_x, z)
    return body + collar + barrel + relief


def save_stl(mf, path):
    import trimesh
    mesh = mf.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                         faces=np.asarray(mesh.tri_verts), process=False)
    path.parent.mkdir(parents=True, exist_ok=True)
    tm.export(path)
    return tm


def save_3mf(parts, path, bed=256.0):
    """One plate, parts centred on the bed, resting on z = 0."""
    import trimesh
    scene = trimesh.Scene()
    for name, mf in parts:
        lo, hi = np.array(mf.bounding_box()[:3]), np.array(mf.bounding_box()[3:])
        c = (lo + hi) / 2
        placed = mf.translate([bed / 2 - c[0], bed / 2 - c[1], -lo[2]])
        mesh = placed.to_mesh()
        scene.add_geometry(trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3],
                                           np.asarray(mesh.tri_verts), process=False), geom_name=name)
    path.parent.mkdir(parents=True, exist_ok=True)
    scene.export(path)


if __name__ == "__main__":
    p = P()
    out = Path(__file__).resolve().parent.parent / "out"
    clip = plug_clip(p)
    save_stl(clip, out / "test-fit" / "plug-clip-test.stl")
    save_3mf([("plug-clip-test", clip)], out / "test-fit" / "plug-clip-test.3mf")
    lo, hi = clip.bounding_box()[:3], clip.bounding_box()[3:]
    print("plug-clip-test size", [round(b - a, 2) for a, b in zip(lo, hi)], "mm,",
          round(clip.volume() / 1000, 2), "cm3")
    print("barrel axis above the clip's back face:", round(p.axis_z, 2), "mm")

"""Shark UZ565HV5 wall mount with the charger plug built in.

Run:  .venv/bin/python cad/mount.py     (writes out/)

One printed part, a channel that the battery's left end slides into. A plate screws
to the wall behind the battery. At its left end a block holds the charger plug,
barrel pointing right. A lip returns from the block across the front of the
battery's left edge, beside the narrower housing the battery slots onto, and keeps
the battery against the wall. Wedges under the battery's rounded bottom corners set
its height. The vacuum stands on the floor a little to the right of its final place
and moves left until the charge port in the battery's left end face is on the plug.

Frame used inside this file (as mounted):
  x  along the wall, measured from the battery's port end face when home; the plug is at
     negative x, the battery at positive x
  y  out from the wall. y = 0 is the plate's front face, where the battery's back rests
  z  up. z = 0 is the battery's bottom edge when home
Facing the wall, the port is on the battery's left, so +x is to the right. With y toward
you and z up that is a left-handed frame, so every solid is mirrored in x on its way out
(see HAND): in the files, the plug block is on the left as you face the wall.
The plug seat uses the plug's own flange as a quarter-turn lock. The flange is a disc with
two flats: as wide as the plug body one way (along the cable) and 7.4 mm the other. The
mount's left end wall is thinned to a fork around the plug, with a parallel-sided slot that
the groove behind the flange slides along from the front. In front of the fork a channel
8 mm high lets the flange through on its narrow side, cable pointing at you, and ends in a
round pocket. Turning the cable down a quarter turn there puts the flange's long side across
the channel, so the plug cannot come back out, and across the fork's slot, so it cannot move
along the barrel. Behind the fork the block surrounds the plug's body: a trough open at the
front, with a wall behind the body's rear end and a slot in its floor for the cable.

Two printed parts, so neither needs supports. The base (plate, block, wedge) prints lying on
its back, wall side down, so the trough and the fork's slot open upward. The lip is a flat
bar that prints front face down. A dovetail tongue on its back slides down a groove in the
block's front from the top, until it sits on the groove's closed end; a ridge near the top of
the tongue snaps into a notch in the groove over the last few millimetres. The battery pushes
the lip straight out from the wall, which the dovetail cannot give to. The lip runs the
mount's full height, so once it is on it covers the plug and closes the plug's way out.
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
    body_d: float = 12.40           # plug's plastic body, and the flange along the cable's direction (12.39, 12.41)
    flange_short: float = 7.43      # flange across the cable's direction, between its flats (7.45, 7.40)
    plug_len: float = 16.39         # body's rear end to the flange's front face
    plug_overall: float = 27.80     # body's rear end to the barrel's tip
    flange_t: float = 2.13          # flange at the base of the barrel (read as the flange; the other reading was 1.85)
    groove_w: float = 1.80          # groove between flange and body (1.78, 1.85)
    barrel_d: float = 5.49
    battery_t: float = 26.30        # battery alone, back face to front face, on the bare body
    battery_t_pad: float = 27.33    # same at the rubber pad on its back near the top edge, above the mount
    body_t: float = 45.08           # battery's back face to the front of the housing it slots onto
    housing_w: float = 51.43        # width of that housing, measured with the battery off
    rim_inset: float = 10.48        # dust cup's rim starts this far in front of the battery's back
    handle_opening_h: float = 48.19 # height of the opening inside the handle
    port_y: float = 12.98           # port centre from the battery's back face
    port_z: float = 14.39           # port centre above the battery's bottom edge
    neck_under: float = 122.79      # battery's bottom edge up to the underside of the handle's neck
    battery_h: float = 166.0        # tape measure, to a few mm; nothing in the mount depends on it

    # --- ESTIMATED or assumed, not measured ---
    relief_d: float = 6.0           # cable strain relief where it leaves the plug body
    relief_x: float = 4.5           # its centre, from the body's rear face
    neck_d: float = 7.0             # neck inside the groove: not measured, no wider than the flange's short side
    # Assumed: the flange's ends are arcs of the body's diameter, so it turns inside a round pocket.
    # Assumed: the housing is centred on the battery's width.

    # --- mount ---
    clr: float = 0.5                # play around the battery between the plate and the lip
    plate_t: float = 6.5            # thick enough to sink a pan head below the face the battery rests on
    plate_right: float = 46.0       # plate's reach to the right of the battery's port end
    top: float = 100.0              # top of the mount, above the battery's bottom edge
    lip_t: float = 5.0
    lip_len: float = 11.5           # lip's reach across the battery's front; the housing starts at 13.26
    ledge_len: float = 22.0
    lead_in: float = 3.0            # length of the ramps at the lip's tip and the ledge's end
    above_rim: float = 0.8          # mount's bottom edge, above the battery's bottom edge and so above the rim
    screw_d: float = 4.5
    screw_head_d: float = 10.0      # counterbore; the user's anchor screws have heads 8.7 mm across
    screw_head_depth: float = 3.8   # their heads are 3.3 mm tall (measured), thread 3.85 mm
    screw_adjust: float = 3.0       # screw holes are slots: the mount moves up or down this much

    # --- joint between the lip and the block ---
    lip_z0: float = 24.0            # bottom end of the tongue and its groove, above the plug's way in
    dove_root: float = 7.0          # tongue's width where it leaves the lip
    dove_d: float = 3.0             # its depth; the sides flare at 45 degrees
    dove_clr: float = 0.15          # gap between tongue and groove, each face
    ridge: float = 0.4              # height of the snap ridge; it squeezes by ridge - dove_clr on its way in
    ridge_z: float = 5.0            # ridge's distance below the top

    # --- plug seat ---
    fit: float = 0.5                # way in is this much wider than the body and flange (on diameter)
    slot_fit: float = 0.6           # slot and channel are this much wider than the flange's short side
    rear_gap: float = 0.5           # room behind the body: the fork takes the push, the rear wall is a backstop
    rear_t: float = 3.0
    relief_slot: float = 8.0        # width of the slot the cable swings down through
    pocket_fit: float = 0.8         # pocket the flange turns in is this much wider than its long side
    fork_t: float = 1.3             # fork that sits in the groove
    flange_gap: float = 0.15        # flange's front face stops this far short of the battery's end face
    @property
    def barrel_len(self):           # metal barrel past the flange (the user's "right around 11")
        return self.plug_overall - self.plug_len

    @property
    def reach(self):                # barrel's tip, right of the battery's home end face
        return self.barrel_len - self.flange_gap

    @property
    def x_fork_f(self):             # fork's face toward the battery; the flange's rear face sits on it
        return -self.flange_gap - self.flange_t

    @property
    def x_fork_r(self):
        return self.x_fork_f - self.fork_t

    @property
    def x_body_rear(self):
        return -self.flange_gap - self.plug_len

    @property
    def x_block_l(self):
        return self.x_body_rear - self.rear_gap - self.rear_t

    @property
    def x_relief(self):
        return self.x_body_rear + self.relief_x

    @property
    def cap_r(self):                # battery's end face is a stadium with full-round top and bottom
        return self.battery_t / 2

    @property
    def cap_t(self):
        return self.battery_t

    @property
    def housing_x0(self):           # housing's left edge, from the battery's port end
        return (self.battery_w - self.housing_w) / 2

    @property
    def zb(self):                   # bottom of the mount
        return self.above_rim

    @property
    def y_lip(self):                # lip's inner face
        return self.cap_t + self.clr

    @property
    def y_front(self):
        return self.y_lip + self.lip_t

    def screws(self):               # (x, z) of the four wall screws
        # The left pair sits in the plate beside the block, behind the lip: reached with the lip off.
        xl, xr = self.screw_head_d / 2 + 1.5, self.plate_right - 8.0
        return [(xl, 30.0), (xl, self.top - 14.0), (xr, 30.0), (xr, self.top - 14.0)]


# ---------- helpers ----------

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl_x(d, x0, x1, y, z, n=128):
    m = CrossSection.circle(d / 2, n).translate([y, z]).extrude(x1 - x0)
    return m.transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0.0]]))


def cone_y(d0, d1, y0, y1, x, z, n=64):
    """Round hole along y, d0 at y0 and d1 at y1."""
    m = Manifold.cylinder(y1 - y0, d0 / 2, d1 / 2, n)
    return m.transform(np.array([[1, 0, 0, x], [0, 0, 1, y0], [0, -1, 0, z]]))


def prism_xz(pts, y0, y1):
    """Polygon in (x, z), extruded from y0 to y1."""
    m = CrossSection([[(x, -z) for x, z in pts]]).extrude(y1 - y0)
    return m.transform(np.array([[1, 0, 0, 0], [0, 0, 1, y0], [0, -1, 0, 0.0]]))


def prism_xy(pts, z0, z1):
    return CrossSection([pts]).extrude(z1 - z0).translate([0, 0, z0])


# ---------- the vacuum's parts, for checks and previews ----------

def _battery(p: P, dx=0.0, grow=0.0):
    """Battery and, in front of it, the narrower housing it slots onto. The battery's end
    face is a stadium with full-round top and bottom."""
    r = p.cap_r
    x0, x1 = dx - grow, dx + p.battery_w + grow
    cap = (box(x0, x1, -grow, 2 * r + grow, r, p.battery_h - r)
           + cyl_x(2 * (r + grow), x0, x1, r, r) + cyl_x(2 * (r + grow), x0, x1, r, p.battery_h - r))
    housing = box(dx + p.housing_x0 - grow, dx + p.housing_x0 + p.housing_w + grow,
                  r, p.body_t + grow, -grow, p.battery_h)
    return cap + housing


def _plug(p: P, dx=0.0, dy=0.0, dz=0.0, turn=0.0, barrel=True):
    """Charger plug in its seat, moved by (dx, dy, dz). turn: 0 = cable down, 90 = cable toward you."""
    y, z = p.port_y, p.port_z
    x0, xf = p.x_body_rear, p.x_fork_f
    m = cyl_x(p.body_d, x0, xf - p.groove_w, y, z)
    m += cyl_x(p.neck_d, xf - p.groove_w - 0.01, xf + 0.01, y, z)
    if barrel:
        m += cyl_x(p.barrel_d, xf, x0 + p.plug_overall, y, z)
    h = p.flange_short / 2          # the turning parts, built about the axis with the cable down
    turning = cyl_x(p.body_d, xf, xf + p.flange_t, 0, 0) ^ box(xf - 1, xf + p.flange_t + 1, -h, h, -10, 10)
    relief = Manifold.cylinder(18.0, p.relief_d / 2, p.relief_d / 2, 48).translate([0, 0, -18.0 - p.body_d / 2 + 2])
    turning += relief.translate([p.x_relief, 0, 0])
    m += turning.rotate([turn, 0, 0]).translate([0, y, z])
    return m.translate([dx, dy, dz])


# ---------- the mount ----------

def prism_yz(cs, x0, x1):
    """Cross-section in (y, z), extruded from x0 to x1."""
    return cs.extrude(x1 - x0).transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0.0]]))


def way_in(p: P, w, x0, x1, pocket=0.0):
    """Level, parallel-sided slot of width w from the block's front to the plug's axis, with a
    round end, or a round pocket of the given diameter there."""
    y, z = p.port_y, p.port_z
    yf = p.y_front + 1
    cs = CrossSection.circle(max(w, pocket) / 2, 96).translate([y, z])
    cs += CrossSection([[(y, z - w / 2), (yf, z - w / 2), (yf, z + w / 2), (y, z + w / 2)]])
    return prism_yz(cs, x0, x1)


def plug_seat_cuts(p: P):
    w = p.flange_short + p.slot_fit
    cut = way_in(p, w, p.x_fork_r - 0.01, p.x_fork_f + 0.01)               # groove's neck, through the fork
    cut += way_in(p, p.body_d + p.fit, p.x_body_rear - p.rear_gap, p.x_fork_r)   # trough around the body
    h = p.relief_slot / 2                                                  # cable swings from front to down
    cut += box(p.x_relief - h, p.x_relief + h, p.port_y - p.relief_d / 2 - 0.6, p.y_front + 1, p.zb - 1, p.port_z)
    cut += way_in(p, w, p.x_fork_f, 0.0, pocket=p.body_d + p.pocket_fit)   # flange, narrow side up, then turned
    cut += way_in(p, p.barrel_d + 1.2, -0.01, p.reach + 1.0)               # barrel, through the lip
    return cut


def screw_slot(p: P, x, z):
    a = p.screw_adjust
    shank = cone_y(p.screw_d, p.screw_d, -p.plate_t - 1, 1, x, 0.0)
    head = cone_y(p.screw_head_d, p.screw_head_d, -p.screw_head_depth, 0.01, x, 0.0)   # flat-bottomed counterbore
    one = shank + head
    return (one.translate([0, 0, z - a]) + one.translate([0, 0, z + a])).hull()


def _dovetail(p: P, grow, z0, z1):
    xc = p.x_block_l / 2
    r, t = p.dove_root / 2 + grow * 1.41, p.dove_root / 2 + p.dove_d + grow * 1.41
    return prism_xy([(xc - r, p.y_lip + 0.01), (xc - t, p.y_lip - p.dove_d - grow),
                     (xc + t, p.y_lip - p.dove_d - grow), (xc + r, p.y_lip + 0.01)], z0, z1)


def _ridge(p: P, grow=0.0):
    """Snap ridge across the tongue's inner face, near its top; grow makes the notch it lands in."""
    xc, y, z, h = p.x_block_l / 2, p.y_lip - p.dove_d, p.top - p.ridge_z, p.ridge + grow
    cs = CrossSection([[(y + 0.01, z + 3 * h), (y - h, z), (y + 0.01, z - 3 * h)]])
    return prism_yz(cs, xc - 3 - grow, xc + 3 + grow)


def _base(p: P):
    zb, r = p.zb, p.cap_r
    x0 = p.x_block_l
    plate = box(x0, p.plate_right, -p.plate_t, 0, zb, p.top)
    block = box(x0, 0, 0, p.y_lip, zb, p.top)            # its face is the stop for the battery's end
    li = p.lead_in
    # wedge under the battery's rounded bottom-back corner, behind the dust cup's rim
    ledge = box(-1, p.ledge_len, 0, p.rim_inset - 1.0, zb, r)
    ledge -= prism_xz([(p.ledge_len - 2 * li, r + 1), (p.ledge_len + 1, r + 1), (p.ledge_len + 1, zb + 0.4)],
                      -1, p.rim_inset)
    body = plate + block + ledge
    body -= _battery(p)                                                   # battery rests on the wedge
    body -= plug_seat_cuts(p)
    body -= _dovetail(p, p.dove_clr, p.lip_z0, p.top + 1)                 # groove, closed at its bottom end
    body -= _ridge(p, p.dove_clr).translate([0, -p.dove_clr, 0])          # notch in the groove's floor
    for x, z in p.screws():
        body -= screw_slot(p, x, z)
    return body


def _lip(p: P):
    li = p.lead_in
    bar = prism_xy([(p.x_block_l, p.y_lip), (p.lip_len - li, p.y_lip), (p.lip_len, p.y_lip + li * 0.6),
                    (p.lip_len, p.y_front), (p.x_block_l, p.y_front)], p.zb, p.top)   # full height: it covers the plug
    return bar + _dovetail(p, 0.0, p.lip_z0, p.top) + _ridge(p)


def _mount(p: P):
    """Both parts, assembled."""
    return _base(p) + _lip(p)


def plug_seat_test(p: P):
    """The plug seat alone, cut out of the base, for a fit check."""
    return HAND(_base(p) ^ box(p.x_block_l, 0, 2.0, p.y_front, p.zb, 23.0))


def _joint_box(p: P):
    return box(p.x_block_l, p.lip_len + 1, 6.0, p.y_front + 1, p.top - 18.0, p.top + 1)


def joint_test(p: P):
    """Top 18 mm of the joint, both parts, for a fit check: (base piece, lip piece)."""
    return HAND(_base(p) ^ _joint_box(p)), HAND(_lip(p) ^ _joint_box(p))


def HAND(mf):
    """Design frame to the real, right-handed one: port and plug on the left as you face the wall."""
    return mf.mirror([1, 0, 0])


def print_pose(mf):
    """Real part, laid on its back: wall side on the bed, front facing up."""
    return mf.transform(np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0.0]]))


def mount(p: P):
    return HAND(_mount(p))


def base(p: P):
    return HAND(_base(p))


def lip(p: P):
    return HAND(_lip(p))


def lip_pose(mf):
    """Real lip, laid front face down, tongue up."""
    return mf.transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0.0]]))


def battery(p: P, dx=0.0, grow=0.0):
    return HAND(_battery(p, dx, grow))


def plug(p: P, **kw):
    return HAND(_plug(p, **kw))


# ---------- output ----------

def save_stl(mf, path):
    import trimesh
    mesh = mf.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                         faces=np.asarray(mesh.tri_verts), process=False)
    path.parent.mkdir(parents=True, exist_ok=True)
    tm.export(path)


def save_3mf(parts, path, bed=256.0, gap=8.0):
    """One plate, parts side by side about the bed's centre, resting on z = 0."""
    import trimesh
    scene = trimesh.Scene()
    boxes = [mf.bounding_box() for _, mf in parts]
    x = bed / 2 - (sum(b[3] - b[0] for b in boxes) + gap * (len(parts) - 1)) / 2
    for (name, mf), b in zip(parts, boxes):
        placed = mf.translate([x - b[0], bed / 2 - (b[1] + b[4]) / 2, -b[2]])
        x += b[3] - b[0] + gap
        mesh = placed.to_mesh()
        scene.add_geometry(trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3],
                                           np.asarray(mesh.tri_verts), process=False), geom_name=name)
    path.parent.mkdir(parents=True, exist_ok=True)
    scene.export(path)


def size(mf):
    b = mf.bounding_box()
    return [round(b[i + 3] - b[i], 1) for i in range(3)]


if __name__ == "__main__":
    p = P()
    out = Path(__file__).resolve().parent.parent / "out"
    jb, jl = joint_test(p)
    plates = (("plug-seat-test", "test-fit", [("plug-seat-test", print_pose(plug_seat_test(p)))]),
              ("joint-test", "test-fit", [("joint-test-base", print_pose(jb)), ("joint-test-lip", lip_pose(jl))]),
              ("shark-wall-mount", "", [("base", print_pose(base(p))), ("lip", lip_pose(lip(p)))]))
    import sys
    import zipfile
    for name, folder, parts in plates:
        target = out / folder / f"{name}.3mf"
        # A .3mf saved from Bambu Studio carries the print profile's settings; do not write over it
        # unless asked. After a change of shape: run with --3mf, open it in Bambu Studio, set the
        # profile again (see makerworld-listing.md) and save.
        saved = target.exists() and "Metadata/project_settings.config" in zipfile.ZipFile(target).namelist()
        if saved and "--3mf" not in sys.argv:
            print(f"kept {target.name}: saved from Bambu Studio with its settings (--3mf to rebuild it)")
        else:
            save_3mf(parts, target)
        for part, mf in parts:
            save_stl(mf, out / folder / (f"{name}.stl" if len(parts) == 1 else f"{name}-{part}.stl".replace("joint-test-joint-test", "joint-test")))
            print(part, "as printed", size(mf), "mm,", round(mf.volume() / 1000, 1), "cm3")

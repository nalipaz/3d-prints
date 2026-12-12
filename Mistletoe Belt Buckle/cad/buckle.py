"""Mistletoe belt buckle for a canvas / web belt: parametric model.

Printed parts, no hardware:
  body   box frame with a stem socket standing above the belt (print front face down, no supports)
  jaw x2 toothed "gator" cam levers (print handle down)
  pin x2 hinge pins: pushed down through a closed hole in the top rail, through the jaw and out
         through the bottom rail, where a split barbed tip snaps open in a recess. No open
         grooves, and the pin cannot back out.

Body coordinates:
  X  along the belt, 0 = left end as seen from the front
  Y  across the belt (up when worn), 0 = bottom edge of the buckle
  Z  0 = front face (on the print bed), +Z goes toward the wearer

Belt path: the fixed end comes in from the left behind the divider and is bitten by the left jaw.
The free end comes in from the right, is bitten by the right jaw against the front plate, then
runs on through the gap in front of the divider and out the left side, over the belt.

Run:  ../Filament Dry Bay/.venv/bin/python cad/buckle.py
"""
from dataclasses import dataclass
from pathlib import Path
import math

import numpy as np
import manifold3d as m3
from manifold3d import Manifold, CrossSection, JoinType

m3.set_circular_segments(64)


@dataclass
class P:
    # ---- the belt: measure yours
    belt_w: float = 39.0        # belt width
    belt_t: float = 2.4         # belt thickness, uncompressed

    # ---- fit
    side_play: float = 1.2      # channel is this much wider than the belt
    pass_play: float = 2.2      # pass-through gap is this much thicker than the belt
    grip_gap: float = 1.5       # tooth tip to clamping face with the jaw shut (smaller = harder bite)

    # ---- body
    length: float = 80.0
    rail_t: float = 3.2         # top and bottom rails
    front_t: float = 2.2        # front plate
    div_t: float = 2.2          # divider between the two belt layers
    div_len: float = 40.0       # divider runs from the left end this far
    corner_r: float = 2.5
    chamfer: float = 0.5        # front edge chamfer (also hides elephant foot)
    lip: float = 2.2            # rail material behind the pivot hole

    # ---- jaws
    pivot_in: float = 9.0       # pivot axis distance from each end of the body
    arm: float = 5.0            # pivot to tooth tip
    arm_deg: float = 30.0       # tooth arm lean (toward the middle) with the handle flat
    pin_d: float = 2.7          # hinge pin diameter
    pin_fit: float = 0.4        # top rail hole is this much over the pin (printed holes come out small)
    pin_bore: float = 3.5       # hole through the jaw (turns freely on the pin)
    pin_exit: float = 3.2       # hole through the bottom rail
    barb_d: float = 3.7         # barbed tip, snaps out past the bottom rail hole
    barb_len: float = 1.6       # of which the last 0.3 is the full-width land
    barb_recess_d: float = 4.8  # diameter of that recess
    barb_seat: float = 1.8      # recess in the bottom rail's outer edge that hides the barb
    slit_len: float = 10.0      # split in the pin tip that lets the barb squeeze through
    pin_slit: float = 1.1
    head_d: float = 5.0         # pin head, sunk flush into the top rail
    head_t: float = 1.0
    hub_r: float = 2.9          # jaw material round the pin
    jaw_play: float = 0.4       # jaw side clearance to each rail
    handle_len: float = 15.0
    handle_t: float = 2.2
    tooth_pitch: float = 2.6
    tooth_depth: float = 1.6

    # ---- snap latch: spring fingers on the handle click under ridges on the rails
    finger_len: float = 11.0
    finger_w: float = 1.3
    slit_w: float = 1.0
    nub: float = 0.3            # nub stands this far out from the jaw side
    nub_len: float = 3.0
    ridge: float = 0.6          # ridge height on the rail

    # ---- mistletoe socket
    tab_w: float = 16.0
    tab_h: float = 22.0         # how far the socket stands above the top of the buckle
    tab_t: float = 12.0
    bore_top: float = 8.4       # socket diameter at the mouth
    bore_bottom: float = 5.0    # socket diameter at the bottom (stem wedges in the taper)
    wire_d: float = 2.2         # cross hole for a wire or toothpick through the stem
    neck: float = 2.0           # ribbon notch depth each side

    # ---- notches in the outside of both rails that the clip-on frame's arms snap into
    clip_z: float = 8.5         # notch centre, measured back from the front face
    clip_depth: float = 0.7
    clip_w: float = 11.0        # frame arm width
    clip_tab_gap: float = 0.2   # top arms sit this far from the socket tab
    clip_margin: float = 0.4    # notch is this much longer than the arm at its free end

    # ---- lettering, inlaid flush in the front face as its own part (second colour)
    text: str = "Merry\nChristmas"
    font: str = "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf"
    text_w: float = 66.0        # width of the widest line
    text_depth: float = 0.6     # inlay depth (three 0.2 mm layers)
    line_pitch: float = 1.15    # line spacing, in font sizes

    # ---- derived
    @property
    def chan_w(self): return self.belt_w + self.side_play
    @property
    def height(self): return self.chan_w + 2 * self.rail_t
    @property
    def pass_gap(self): return self.belt_t + self.pass_play
    @property
    def z_div0(self): return self.front_t + self.pass_gap
    @property
    def z_div1(self): return self.z_div0 + self.div_t
    @property
    def tip_v(self): return self.arm * math.cos(math.radians(self.arm_deg))
    @property
    def tip_u(self): return self.arm * math.sin(math.radians(self.arm_deg))
    @property
    def z_pivot_l(self): return self.z_div1 + self.grip_gap + self.tip_v     # fixed-end jaw
    @property
    def z_pivot_r(self): return self.front_t + self.grip_gap + self.tip_v    # free-end jaw
    @property
    def z_max(self): return round(self.z_pivot_l + max((self.pin_d + self.pin_fit) / 2 + self.lip,
                                              self.hub_r + 0.65 + 0.7 + 0.3), 1)    # rails cover the latch ridges
    @property
    def x_pivot_l(self): return self.pivot_in
    @property
    def x_pivot_r(self): return self.length - self.pivot_in
    @property
    def v_bed(self): return -self.hub_r    # jaw face that sits on the print bed


# ------------------------------------------------------------------ helpers

def rrect(x0, x1, y0, y1, r):
    r = max(r, 0.01)
    cs = CrossSection.square([x1 - x0 - 2 * r, y1 - y0 - 2 * r]).translate([x0 + r, y0 + r])
    return cs.offset(r, JoinType.Round, 2.0, 64)


def _tf(mf, rows):
    return mf.transform(np.array(rows, dtype=float))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def prism_xz(cs, y0, y1):
    """Extrude an (X, Z) cross-section along Y from y0 to y1."""
    return _tf(Manifold.extrude(cs, y1 - y0), [[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]])


def poly(pts):
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if area > 0 else pts[::-1]])


def chamfered_slab(cs, z1, c):
    """Extrude cs from 0 to z1 with a c x c chamfer round the z = 0 edge (cs must be convex)."""
    lower = Manifold.extrude(cs.offset(-c, JoinType.Round, 2.0, 64), 0.01)
    upper = Manifold.extrude(cs, 0.01).translate([0, 0, c])
    return Manifold.batch_hull([lower, upper]) + Manifold.extrude(cs, z1 - c).translate([0, 0, c])


def slot_xz(x0, z0, x1, z1, w):
    """Round-ended slot outline in (X, Z) between two centres."""
    a = CrossSection.circle(w / 2).translate([x0, z0])
    b = CrossSection.circle(w / 2).translate([x1, z1])
    return CrossSection.batch_hull([a, b])


# ------------------------------------------------------------------ body

def cyl_y(d, ya, yb, x, z):
    return _tf(Manifold.cylinder(yb - ya, d / 2), [[1, 0, 0, x], [0, 0, -1, yb], [0, 1, 0, z]])


def pin_holes(p: P, xp, zp):
    """Closed pivot holes: through the top rail with a sunk head seat, through the bottom rail
    with a recess on the outside for the pin's barbed tip."""
    H = p.height
    top = cyl_y(p.pin_d + p.pin_fit, H - p.rail_t - 0.1, H + 0.1, xp, zp)
    seat = cyl_y(p.head_d + 0.4, H - p.head_t - 0.1, H + 0.1, xp, zp)
    exit_ = cyl_y(p.pin_exit, -0.1, p.rail_t + 0.1, xp, zp)
    recess = cyl_y(p.barb_recess_d, -0.1, p.barb_seat, xp, zp)
    return top + seat + exit_ + recess


def pin(p: P):
    """Hinge pin in place for a pivot at x = 0, z = 0 (axis along Y, head at the top rail)."""
    H = p.height
    y_head = H - p.head_t - 0.1
    y_sh = p.barb_seat - 0.15                  # barb shoulder, just past the recess floor
    y_tip = y_sh - p.barb_len
    lead = p.barb_len - 0.3
    cone = Manifold.cylinder(lead, p.pin_d / 2 - 0.25, p.barb_d / 2)           # narrow end first
    barb = _tf(cone, [[1, 0, 0, 0], [0, 0, 1, y_tip], [0, 1, 0, 0]]) + cyl_y(p.barb_d, y_tip + lead, y_sh, 0, 0)
    out = cyl_y(p.pin_d, y_tip, y_head, 0, 0) + cyl_y(p.head_d, y_head, H, 0, 0) + barb
    out -= box(-p.pin_slit / 2, p.pin_slit / 2, y_tip - 1, y_tip + p.slit_len, -10, 10)
    out -= cyl_y(p.pin_slit * 1.3, y_tip + p.slit_len - 0.01, y_tip + p.slit_len + 0.01, 0, 0).scale([1, 1, 1])
    flat = p.pin_d / 2 - 0.25                       # one flat along the pin so it prints lying down
    return out - box(-10, 10, -10, H + 10, -10 - flat, -flat)


def pin_print(p: P):
    b = pin(p).bounding_box()
    return pin(p).translate([0, -b[1], -b[2]])


def ridge(p: P, xp, zp, inboard, y_face, into):
    """Latch ridge on a rail's inside face, just behind where the handle nub sits when shut."""
    u0, u1 = p.handle_len - 0.5 - p.nub_len - 0.3, p.handle_len - 0.5 + 0.3
    xa, xb = sorted((xp + inboard * u0, xp + inboard * u1))
    zc = zp - p.v_bed + 0.65
    tri = [(y_face - into * 0.05, zc - 0.7), (y_face + into * p.ridge, zc), (y_face - into * 0.05, zc + 0.7)]
    return _tf(Manifold.extrude(poly(tri), xb - xa), [[0, 0, 1, xa], [1, 0, 0, 0], [0, 1, 0, 0]])


def clip_notches(p: P):
    """Shallow notches across the outside of the top and bottom rails, one per frame arm."""
    H, xc = p.height, p.length / 2
    zd, g = p.clip_z, p.clip_depth
    prof = [(-0.05, zd - 0.1), (g, zd - 0.1), (g, zd + 0.7), (-0.05, zd + 1.4)]   # square front wall
    half = p.tab_w / 2
    m, w = p.clip_margin, p.clip_w
    in_l = xc - half - p.clip_tab_gap - w
    in_r = xc + half + p.clip_tab_gap
    end_l = p.corner_r + 1.0
    end_r0 = in_r + w + 2 * m + 0.8
    end_r1 = p.x_pivot_r - p.head_d / 2 - 0.2 - m - 1.0
    arms = [(end_l, min(w, in_l - 2 * m - 0.8 - end_l)), (in_l, w), (in_r, w), (end_r0, end_r1 - end_r0)]
    spans = [(a - m, a + width + m) for a, width in arms]
    out = Manifold()
    for xa, xb in spans:
        for top in (False, True):
            pts = [((H - y) if top else y, z) for y, z in prof]
            out += _tf(Manifold.extrude(poly(pts), xb - xa), [[0, 0, 1, xa], [1, 0, 0, 0], [0, 1, 0, 0]])
    return out


def body(p: P):
    H, L = p.height, p.length
    y0, y1 = p.rail_t, p.rail_t + p.chan_w
    xc = L / 2

    shell = chamfered_slab(rrect(0, L, 0, H, p.corner_r), p.z_max, p.chamfer)
    shell -= box(-1, L + 1, y0, y1, p.front_t, p.z_max + 1)

    divider = box(0, p.div_len, y0 - 0.1, y1 + 0.1, p.z_div0, p.z_div1)
    # lead-in for threading the free end into the pass-through gap
    lead = prism_xz(poly([(p.div_len + 0.01, p.z_div0 - 0.01), (p.div_len - 1.2, p.z_div0 - 0.01),
                          (p.div_len + 0.01, p.z_div0 + 1.2)]), y0 - 0.2, y1 + 0.2)
    out = shell + (divider - lead)

    # socket tab above the top rail
    tab_cs = rrect(xc - p.tab_w / 2, xc + p.tab_w / 2, H - p.rail_t, H + p.tab_h, 4.0)
    tab = chamfered_slab(tab_cs, p.tab_t, p.chamfer)
    for s in (-1, 1):
        x_edge = xc + s * p.tab_w / 2
        tab -= box(min(x_edge, x_edge - s * p.neck), max(x_edge, x_edge - s * p.neck), H + 3, H + 8, -1, p.tab_t + 1)
    tab -= box(-1, L + 1, y0, y1, p.front_t, p.z_max + 1)      # never into the belt channel
    out += tab

    depth = p.tab_h + p.rail_t - 1.2
    cone = Manifold.cylinder(depth + 0.01, p.bore_bottom / 2, p.bore_top / 2)      # along +Z, wide end up
    bore = _tf(cone, [[1, 0, 0, xc], [0, 0, 1, H + p.tab_h - depth], [0, 1, 0, p.tab_t / 2]])
    out -= bore
    out -= Manifold.cylinder(p.tab_t + 2, p.wire_d / 2).translate([xc, H + 13, -1])

    # closed pivot holes in both rails
    for xp, zp, inboard in ((p.x_pivot_l, p.z_pivot_l, 1), (p.x_pivot_r, p.z_pivot_r, -1)):
        out -= pin_holes(p, xp, zp)
        out += ridge(p, xp, zp, inboard, y0, 1) + ridge(p, xp, zp, inboard, y1, -1)
    return out - clip_notches(p)


# ------------------------------------------------------------------ lettering

def text_cs(p: P):
    """Lettering outline in body (X, Y), centred on the front face and mirrored so it reads
    correctly from the front (the front is the underside of the model)."""
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    from manifold3d import FillRule
    fp = FontProperties(fname=p.font)
    big = 1000.0
    lines = p.text.split("\n")
    rings, widest = [], 0.0
    for i, line in enumerate(lines):
        path = TextPath((0, 0), line, size=big, prop=fp)
        polys = [np.asarray(q)[:-1] for q in path.to_polygons() if len(q) > 3]
        lo = min(q[:, 0].min() for q in polys); hi = max(q[:, 0].max() for q in polys)
        widest = max(widest, hi - lo)
        for q in polys:
            rings.append(np.column_stack([q[:, 0] - (lo + hi) / 2, q[:, 1] - i * p.line_pitch * big]))
    k = p.text_w / widest
    allp = np.concatenate(rings)
    cy = (allp[:, 1].min() + allp[:, 1].max()) / 2
    out = [np.column_stack([p.length / 2 - r[:, 0] * k, p.height / 2 + (r[:, 1] - cy) * k]).tolist() for r in rings]
    return CrossSection(out, FillRule.EvenOdd)


def lettering(p: P):
    return Manifold.extrude(text_cs(p), p.text_depth)


def body_with_pocket(p: P):
    return body(p) - lettering(p)


# ------------------------------------------------------------------ jaw

def jaw_profile(p: P):
    """Jaw outline in (u, v): pivot at the origin, u toward the middle of the buckle,
    v toward the face the teeth clamp against."""
    vb = p.v_bed
    handle = rrect(-p.hub_r, p.handle_len, vb, vb + p.handle_t, 0.5)
    hub = CrossSection.circle(p.hub_r)
    d = (p.tip_u / p.arm, p.tip_v / p.arm)
    n = (d[1], -d[0])
    blade = poly([(2.0 * n[0], 2.0 * n[1]),
                  (p.tip_u + 0.35 * n[0], p.tip_v + 0.35 * n[1]),
                  (p.tip_u - 0.35 * n[0], p.tip_v - 0.35 * n[1]),
                  (-2.0 * n[0], -2.0 * n[1])])
    web = poly([(1.2, vb + p.handle_t - 0.1), (8.0, vb + p.handle_t - 0.1), (2.2, 2.6)])
    cs = handle + hub + blade + web
    return cs - CrossSection.square([60, 10]).translate([-30, vb - 10])       # flat on the bed


def jaw(p: P):
    """Jaw in its own frame: X = u, Y across the belt (0 = channel edge), Z = v."""
    w0, w1 = p.jaw_play, p.chan_w - p.jaw_play
    out = prism_xz(jaw_profile(p), w0, w1)
    # teeth: V notches across the tip
    n = int((w1 - w0) // p.tooth_pitch)
    start = (w0 + w1) / 2 - (n - 1) * p.tooth_pitch / 2
    top = p.tip_v + 0.4
    for i in range(n + 1):
        yc = start + (i - 0.5) * p.tooth_pitch
        tri = [(yc - 1.1, top), (yc + 1.1, top), (yc, top - p.tooth_depth)]
        cs = poly(tri)                                       # in (Y, Z); extrude along X
        notch = _tf(Manifold.extrude(cs, 12), [[0, 0, 1, -4], [1, 0, 0, 0], [0, 1, 0, 0]])
        out -= notch
    # spring fingers along both sides of the handle, each with a nub at its free end
    hl = p.handle_len
    for side, y_edge in ((1, w0), (-1, w1)):
        ya = y_edge + side * p.finger_w
        out -= box(hl - p.finger_len, hl + 1, min(ya, ya + side * p.slit_w), max(ya, ya + side * p.slit_w), -10, 10)
        yb = y_edge - side * p.nub
        out += box(hl - 0.5 - p.nub_len, hl - 0.5, min(y_edge, yb), max(y_edge, yb), p.v_bed, p.v_bed + p.handle_t)
    out -= cyl_y(p.pin_bore, w0 - 1, w1 + 1, 0, 0)
    return out


def place_jaw(p: P, j, side, open_deg=0.0):
    """Put a jaw (own frame) into the body. side = 'l' (fixed end) or 'r' (free end)."""
    if open_deg:
        a = math.radians(open_deg)       # lifts the handle toward -v, tip swings inboard
        j = _tf(j, [[math.cos(a), 0, math.sin(a), 0], [0, 1, 0, 0], [-math.sin(a), 0, math.cos(a), 0]])
    # both placements are half turns (the jaw is symmetric across the belt), never reflections
    if side == "l":
        return _tf(j, [[1, 0, 0, p.x_pivot_l], [0, -1, 0, p.rail_t + p.chan_w], [0, 0, -1, p.z_pivot_l]])
    return _tf(j, [[-1, 0, 0, p.x_pivot_r], [0, 1, 0, p.rail_t], [0, 0, -1, p.z_pivot_r]])


def jaw_print(p: P):
    return jaw(p).translate([0, 0, -p.v_bed])


# ------------------------------------------------------------------ output

def size(mf):
    b = mf.bounding_box()
    return tuple(round(b[i + 3] - b[i], 1) for i in range(3))


def to_trimesh(mf):
    import trimesh
    mesh = mf.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts), process=False)


def save_stl(mf, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    to_trimesh(mf).export(path)


def plate(parts, path, gap=8.0):
    """Lay parts out front to back on one plate and save as 3MF."""
    import trimesh
    scene = trimesh.Scene()
    y = 0.0
    for name, mf in parts:
        b = mf.bounding_box()
        scene.add_geometry(to_trimesh(mf.translate([-(b[0] + b[3]) / 2, y - b[1], -b[2]])), geom_name=name)
        y += (b[4] - b[1]) + gap
    path.parent.mkdir(parents=True, exist_ok=True)
    scene.export(path)


if __name__ == "__main__":
    p = P()
    root = Path(__file__).resolve().parent.parent / "out"
    b, t, j = body_with_pocket(p), lettering(p), jaw_print(p)
    tag = f"{p.belt_w:g}mm"
    for old in root.glob("*.stl"):
        old.unlink()
    # body and lettering share coordinates: load both together as one object with two parts
    save_stl(b, root / f"mistletoe-buckle-{tag}-1-body.stl")
    save_stl(t, root / f"mistletoe-buckle-{tag}-2-lettering-red.stl")
    save_stl(j, root / f"mistletoe-buckle-{tag}-3-jaw-print-two.stl")
    save_stl(pin_print(p), root / f"mistletoe-buckle-{tag}-4-pin-print-two.stl")
    tb = t.bounding_box()
    print("body", size(b), "jaw", size(j), "pin", size(pin_print(p)), "thickness", p.z_max)
    print("lettering", size(t), "x %.1f..%.1f  y %.1f..%.1f" % (tb[0], tb[3], tb[1], tb[4]), "islands", len(t.decompose()))

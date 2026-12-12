"""SUPERSEDED: first clip-on frames, with long hooks over the back of the buckle.

The wearer's body can push those hooks off, so the current frames live in cad/buckle.scad:
short arms that snap into notches in the rails. This file is kept for reference only.

Clip-on festive frames for the mistletoe buckle: four designs, no glue.

Each frame is a flat plate that lies over the buckle's front face, with a window for the
lettering. Four spring arms run back along the outside of the top and bottom rails and hook
over the back of the buckle. The two top arms sit either side of the stem socket, which stops
the frame sliding sideways.

Frames print front face down, like the buckle body, so the arms stand straight up and nothing
needs supports. Colours are flush inlays in the front face, each its own STL in the same
coordinates as its frame (the same trick as the buckle lettering). All files share one plate
layout: load them all together as one object with multiple parts.

Coordinates here are the buckle body's: the frame plate occupies z = -plate_t .. 0.

Run:  ../Filament Dry Bay/.venv/bin/python cad/frames.py
"""
from dataclasses import dataclass
from pathlib import Path
import math
import sys

import numpy as np
from manifold3d import Manifold, CrossSection, JoinType

sys.path.insert(0, str(Path(__file__).resolve().parent))
from buckle import P, rrect, box, poly, _tf, body_with_pocket, text_cs, save_stl, size


@dataclass
class F:
    plate_t: float = 1.6        # frame plate thickness
    inlay: float = 0.6          # colour inlay depth (three 0.2 mm layers)
    over: float = 2.5           # plate overhangs the buckle outline by this much
    win_x: float = 5.0          # window starts this far in from the buckle's ends
    win_y: float = 7.0          # ... and from its top and bottom edges
    win_r: float = 3.0
    step: float = 0.3           # first layers pulled in this much (hides elephant foot)
    rim: float = 0.6            # plain rim kept round every inlay
    # clips
    arm_t: float = 1.2
    arm_w: float = 11.0
    arm_c: float = 0.15         # arm to rail clearance
    hook: float = 1.0           # hook height; it grips the rail by hook - arm_c
    hook_z: float = 0.15        # slack between hook and the back of the rail
    gusset: float = 1.0
    tab_gap: float = 0.25       # top arms to the stem socket


# ------------------------------------------------------------------ shared geometry

def outline(p: P, f: F):
    return rrect(-f.over, p.length + f.over, -f.over, p.height + f.over, p.corner_r + f.over)


def window(p: P, f: F):
    return rrect(f.win_x, p.length - f.win_x, f.win_y, p.height - f.win_y, f.win_r)


def arm_ranges(p: P, f: F):
    xc = p.length / 2
    a = xc - p.tab_w / 2 - f.tab_gap
    b = xc + p.tab_w / 2 + f.tab_gap
    return [(a - f.arm_w, a), (b, b + f.arm_w)]


def arms(p: P, f: F):
    """Four spring arms with hooks, in body coordinates."""
    yi, yo = -f.arm_c, -f.arm_c - f.arm_t
    zc = p.z_max + f.hook_z
    z_flat = zc + f.hook
    z_top = z_flat + 0.3 + 1.5 * f.hook
    prof = [(yi, -0.05), (yi, zc), (yi + f.hook, z_flat), (yi + f.hook, z_flat + 0.3), (yi, z_top),
            (yo, z_top), (yo, f.gusset), (yo - f.gusset, 0.0), (yo - f.gusset, -0.05)]
    out = Manifold()
    for xa, xb in arm_ranges(p, f):
        for top in (False, True):
            pts = [((p.height - y) if top else y, z) for y, z in prof]
            out += _tf(Manifold.extrude(poly(pts), xb - xa), [[0, 0, 1, xa], [1, 0, 0, 0], [0, 1, 0, 0]])
    return out


def plate(f: F, cs):
    low = Manifold.extrude(cs.offset(-f.step, JoinType.Round, 2.0, 64), f.step).translate([0, 0, -f.plate_t])
    return low + Manifold.extrude(cs, f.plate_t - f.step).translate([0, 0, -f.plate_t + f.step])


def build(p: P, f: F, base_cs, accents):
    """accents: [(name, cross-section)], earlier ones win where they overlap.
    Returns (frame, [(name, inlay solid)], [(name, clipped cross-section)])."""
    safe = base_cs.offset(-f.rim, JoinType.Round, 2.0, 64)
    taken, solids, flats = CrossSection(), [], []
    for name, cs in accents:
        cs = (cs ^ safe) - taken
        taken += cs
        flats.append((name, cs))
        solids.append((name, Manifold.extrude(cs, f.inlay).translate([0, 0, -f.plate_t])))
    frame = plate(f, base_cs) + arms(p, f)
    for _, s in solids:
        frame -= s
    return frame, solids, flats


def capsule(a, b, w):
    return CrossSection.batch_hull([CrossSection.circle(w / 2).translate(list(a)), CrossSection.circle(w / 2).translate(list(b))])


def union(items):
    out = CrossSection()
    for c in items:
        out += c
    return out


# ------------------------------------------------------------------ 1: candy cane

def candy_cane(p: P, f: F):
    base = outline(p, f) - window(p, f)
    lo, hi = -f.over - 1, p.height + f.over + 1
    dy = hi - lo
    stripes = []
    x = -f.over - dy - 8
    while x < p.length + f.over + 8:
        stripes.append(poly([(x, lo), (x + 4.0, lo), (x + 4.0 + dy, hi), (x + dy, hi)]))
        x += 8.0
    return base, [("red-stripes", union(stripes))]


# ------------------------------------------------------------------ 2: holly

def leaf(length, width, n=3):
    t = np.linspace(0, 1, 20 * n + 1)
    w = width / 2 * np.sin(np.pi * t) ** 0.5 * (1 - 0.40 * np.abs(np.sin(n * np.pi * t)))
    return np.concatenate([np.column_stack([t * length, w]), np.column_stack([t[::-1] * length, -w[::-1]])[1:-1]])


def placed(pts, deg, origin, sx=1, sy=1, centre=(0, 0)):
    a = math.radians(deg)
    r = pts @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + np.array(origin)
    r = np.column_stack([centre[0] + sx * (r[:, 0] - centre[0]), centre[1] + sy * (r[:, 1] - centre[1])])
    return poly(r.tolist())


def holly(p: P, f: F):
    mid = (p.length / 2, p.height / 2)
    leaves, berries = [], []
    for sx in (1, -1):
        for sy in (1, -1):
            c = (1.8, 2.6)
            leaves.append(placed(leaf(18.0, 7.6), 4, (c[0] + 1.2, c[1] - 0.2), sx, sy, mid))
            leaves.append(placed(leaf(min(13.5, (p.height - 9) / 2 - 3), 6.4), 88, (c[0] - 0.4, c[1] + 1.4), sx, sy, mid))
            for bx, by in ((-1.3, 0.2), (0.4, -1.5), (-1.6, -1.8)):
                q = (mid[0] + sx * (c[0] + bx - mid[0]), mid[1] + sy * (c[1] + by - mid[1]))
                berries.append(CrossSection.circle(1.55).translate(list(q)))
    leaves, berries = union(leaves), union(berries)
    grow = (leaves + berries).offset(0.9, JoinType.Round, 2.0, 64)
    base = (outline(p, f) + grow) - (window(p, f) - grow)
    return base, [("red-berries", berries), ("green-leaves", leaves)]


# ------------------------------------------------------------------ 3: snowflakes

def flake(c, R, w):
    parts = [CrossSection.circle(w * 0.9)]
    for k in range(6):
        a = math.radians(60 * k + 30)
        d = np.array([math.cos(a), math.sin(a)])
        parts.append(capsule((0, 0), d * R, w))
        for frac, ln in ((0.50, 0.34), (0.76, 0.22)):
            for s in (-1, 1):
                b = a + s * math.radians(55)
                parts.append(capsule(d * R * frac, d * R * frac + np.array([math.cos(b), math.sin(b)]) * R * ln, w))
    return union(parts).translate(list(c))


def snowflakes(p: P, f: F):
    L, H = p.length, p.height
    yb, yt, xl, xr = 2.25, H - 2.25, 1.25, L - 1.25
    corners = [(xl + 0.4, yb + 0.2), (xr - 0.4, yb + 0.2), (xl + 0.4, yt - 0.2), (xr - 0.4, yt - 0.2)]
    bulge = union([CrossSection.circle(6.4).translate(list(c)) for c in corners])
    flakes = [flake(c, 4.7, 0.95) for c in corners]
    for x in (22.0, 40.0, 58.0):
        flakes += [flake((x, yb), 3.5, 0.85), flake((x, yt), 3.5, 0.85)]
    flakes += [flake((xl, H / 2), 2.9, 0.8), flake((xr, H / 2), 2.9, 0.8)]
    dots = []
    for x in (12.5, 31.0, 49.0, 67.5):
        dots += [(x, yb + 1.2), (x, yt - 1.2), (x + 0.0, yb - 2.0), (x, yt + 2.0)]
    for y in (H / 2 - min(9, H / 2 - 10.5), H / 2 + min(9, H / 2 - 10.5)):
        dots += [(xl, y), (xr, y)]
    flakes += [CrossSection.circle(0.85).translate(list(d)) for d in dots]
    base = (outline(p, f) + bulge) - (window(p, f) - bulge)
    return base, [("white-snow", union(flakes))]


# ------------------------------------------------------------------ 4: string lights

def bulb(at, out):
    at, out = np.array(at, float), np.array(out, float)
    return CrossSection.batch_hull([CrossSection.circle(2.1).translate(list(at + out * 3.3)),
                                    CrossSection.circle(0.9).translate(list(at + out * 0.9))])


def string_lights(p: P, f: F):
    L, H = p.length, p.height
    yb, yt, xl, xr = 2.25, H - 2.25, 1.25, L - 1.25
    path = rrect(xl, xr, yb, yt, 4.0)
    wire = path.offset(0.45, JoinType.Round, 2.0, 64) - path.offset(-0.45, JoinType.Round, 2.0, 64)
    xc = L / 2
    ns = int((H - 16) // 7) + 1                       # bulbs up each side, 7 mm apart, centred
    ys = [H / 2 + (i - (ns - 1) / 2) * 7.0 for i in range(ns)]
    spots = [((x, yb), (0, -1)) for x in np.arange(8.0, 73.0, 8.0)]
    spots += [((xr, y), (1, 0)) for y in ys]
    spots += [((x, yt), (0, 1)) for x in np.arange(72.0, 7.0, -8.0) if abs(x - xc) > p.tab_w / 2 + 2]
    spots += [((xl, y), (-1, 0)) for y in ys[::-1]]
    a = union([bulb(*s) for s in spots[0::2]])
    b = union([bulb(*s) for s in spots[1::2]])
    grow = (a + b).offset(0.9, JoinType.Round, 2.0, 64)
    base = (outline(p, f) + grow) - window(p, f)
    return base, [("red-bulbs", a), ("gold-bulbs", b), ("white-wire", wire)]


DESIGNS = [("1-candy-cane", candy_cane, (0.96, 0.96, 0.94)),
           ("2-holly", holly, (0.96, 0.96, 0.94)),
           ("3-snowflakes", snowflakes, (0.78, 0.10, 0.12)),
           ("4-string-lights", string_lights, (0.10, 0.36, 0.18))]
COLOURS = {"red": (0.80, 0.10, 0.12), "green": (0.10, 0.45, 0.20), "white": (0.97, 0.97, 0.95), "gold": (0.93, 0.72, 0.15)}


# ------------------------------------------------------------------ checks and previews

def draw(ax, cs, colour, L, dx=0.0, dy=0.0, lw=0.3):
    from matplotlib.path import Path as MP
    from matplotlib.patches import PathPatch
    verts, codes = [], []
    for ring in cs.to_polygons():
        r = np.asarray(ring)
        r = np.column_stack([L - r[:, 0] + dx, r[:, 1] + dy])       # as seen from the front
        verts += r.tolist() + [r[0].tolist()]
        codes += [MP.MOVETO] + [MP.LINETO] * (len(r) - 1) + [MP.CLOSEPOLY]
    if verts:
        ax.add_patch(PathPatch(MP(verts, codes), facecolor=colour, edgecolor="black", linewidth=lw))


def buckle_face(p: P):
    H, xc = p.height, p.length / 2
    tab = rrect(xc - p.tab_w / 2, xc + p.tab_w / 2, H - p.rail_t, H + p.tab_h, 4.0)
    for s in (-1, 1):
        x = xc + s * p.tab_w / 2
        tab -= CrossSection.square([p.neck, 5]).translate([min(x, x - s * p.neck), H + 3])
    return rrect(0, p.length, 0, H, p.corner_r) + tab


if __name__ == "__main__":
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    p, f = P(), F()
    root = Path(__file__).resolve().parent.parent / "out" / "frames"
    root.mkdir(parents=True, exist_ok=True)
    for old in root.glob("*.stl"):
        old.unlink()
    bod, txt = body_with_pocket(p), text_cs(p)
    pitch = (93.0, 61.0)

    fig, axes = plt.subplots(2, 2, figsize=(13, 10.5), dpi=110)
    for i, (name, fn, base_col) in enumerate(DESIGNS):
        base_cs, accents = fn(p, f)
        frame, solids, flats = build(p, f, base_cs, accents)
        # checks, in body coordinates
        hit = (frame ^ bod).volume()
        locked = (frame.translate([0, 0, -0.6]) ^ bod).volume()
        slide = min((frame.translate([s * 0.5, 0, 0]) ^ bod).volume() for s in (-1, 1))
        covered = (base_cs ^ txt).area()
        print("%-16s size %s  pieces %d  overlap with buckle %.3f mm3 (want 0)  pulled off 0.6 mm: %.2f (want > 0)"
              "  slid 0.5 mm sideways: %.2f (want > 0)  lettering covered %.2f mm2 (want 0)"
              % (name, size(frame), len(frame.decompose()), hit, locked, slide, covered))
        for an, s in solids:
            thin = flats[[n for n, _ in flats].index(an)][1]
            print("    %-14s area %.0f mm2, islands %d" % (an, thin.area(), len(s.decompose())))
        # export in plate layout, front face on the bed
        off = [(i % 2) * pitch[0], -(i // 2) * pitch[1], f.plate_t]
        save_stl(frame.translate(off), root / f"buckle-frame-{name}-base.stl")
        for an, s in solids:
            save_stl(s.translate(off), root / f"buckle-frame-{name}-{an}.stl")
        # front view on the buckle
        ax = axes[i // 2][i % 2]
        draw(ax, buckle_face(p), (0.20, 0.70, 0.40), p.length)
        draw(ax, txt, COLOURS["red"], p.length, lw=0.0)
        draw(ax, base_cs, base_col, p.length)
        for an, cs in flats:
            draw(ax, cs, COLOURS[an.split("-")[0]], p.length, lw=0.15)
        ax.set_xlim(-8, p.length + 8); ax.set_ylim(-8, p.height + p.tab_h + 3)
        ax.set_aspect("equal"); ax.axis("off"); ax.set_title(name)
    fig.savefig(root / "frames-front.png", bbox_inches="tight"); plt.close(fig)

    # section through one pair of clips
    base_cs, accents = candy_cane(p, f)
    frame = build(p, f, base_cs, accents)[0]
    xs = sum(arm_ranges(p, f)[0]) / 2
    fig, ax = plt.subplots(figsize=(11, 6), dpi=110)
    from matplotlib.patches import Polygon
    for mf, col in ((bod, (0.20, 0.70, 0.40)), (frame, (0.90, 0.25, 0.25))):
        cs = _tf(mf, [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -xs]]).slice(0.0)
        for ring in cs.to_polygons():
            ax.add_patch(Polygon(np.asarray(ring), closed=True, facecolor=col, edgecolor="black", linewidth=0.6))
    ax.set_xlim(-6, p.height + 6); ax.set_ylim(-4, p.z_max + 6); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Section through a pair of clips (front of the buckle at the bottom, wearer at the top)")
    fig.savefig(root / "frames-clip-section.png", bbox_inches="tight"); plt.close(fig)

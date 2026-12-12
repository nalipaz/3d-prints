"""Fit checks and preview renders for the mistletoe buckle.

Run:  ../Filament Dry Bay/.venv/bin/python cad/check.py
"""
from pathlib import Path
import math
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from buckle import P, body_with_pocket as body, lettering, jaw, place_jaw, pin, box, _tf, size
from manifold3d import Manifold

p = P()
b, j = body(p), jaw(p)
root = Path(__file__).resolve().parent.parent / "out" / "previews"


def overlap(a, c):
    return (a ^ c).volume()


print("body", size(b), "volume %.1f cm3" % (b.volume() / 1000), "pieces", len(b.decompose()))
print("jaw ", size(j), "volume %.1f cm3" % (j.volume() / 1000), "pieces", len(j.decompose()))
for side in "lr":
    for deg in (0, 30, 60, 90, 110):
        print("jaw %s open %3d deg: overlap with body %.3f mm3" % (side, deg, overlap(place_jaw(p, j, side, deg), b)))
    # over-travel toward a thinner belt
    for deg in (-10, -20, -30):
        print("jaw %s past shut %3d deg: overlap with body %.3f mm3" % (side, deg, overlap(place_jaw(p, j, side, deg), b)))

# hinge pins
pl = pin(p).translate([p.x_pivot_l, 0, p.z_pivot_l]); pr = pin(p).translate([p.x_pivot_r, 0, p.z_pivot_r])
for side, pn in (("l", pl), ("r", pr)):
    print("pin %s: overlap with body %.3f, with jaw shut %.3f, jaw open 90 %.3f mm3 (want 0)"
          % (side, overlap(pn, b), overlap(pn, place_jaw(p, j, side)), overlap(pn, place_jaw(p, j, side, 90))))
    bb = pn.bounding_box()
    print("pin %s: spans y %.2f..%.2f (bottom rail outer face 0, top %.2f)" % (side, bb[1], bb[4], p.height))
    print("pin %s: pulled 1 mm back up, barb overlaps the rail by %.2f mm3 (want > 0, i.e. locked)"
          % (side, overlap(pn.translate([0, 1.0, 0]), b)))
    print("pin %s: barb %.1f squeezes to %.1f; must pass the %.1f top hole and %.1f bottom hole"
          % (side, p.barb_d, p.barb_d - p.pin_slit, p.pin_d + p.pin_fit, p.pin_exit))
    for deg in (4, 8, 14):
        print("jaw %s latch: handle lifted %2d deg, overlap with ridges %.3f mm3 (finger has to flex)" % (side, deg, overlap(place_jaw(p, j, side, deg), b)))

# belts for the pictures and for the bite check
y0, y1 = p.rail_t + (p.chan_w - p.belt_w) / 2, p.rail_t + (p.chan_w + p.belt_w) / 2
fixed = box(-45, 34, y0, y1, p.z_div1, p.z_div1 + p.belt_t)
free = box(-40, p.length + 45, y0, y1, p.front_t, p.front_t + p.belt_t)
for name, belt, side in (("fixed", fixed, "l"), ("free", free, "r")):
    bite = overlap(place_jaw(p, j, side), belt)
    print("%s belt: teeth sink %.1f mm into a %.1f mm belt (overlap %.0f mm3), belt/body overlap %.3f"
          % (name, p.belt_t - p.grip_gap, p.belt_t, bite, overlap(belt, b)))

# thinnest belt each jaw can still bite: tip reaches closest when the arm is square to the face
print("jaws still bite belts down to about %.1f mm (tip gap at full over-travel)" % (p.grip_gap - (p.arm - p.tip_v)))


# ---------------------------------------------------------------- previews
def render(parts, path, elev, azim, title, px=1000):
    """Orthographic z-buffer render."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    az, el = math.radians(azim), math.radians(elev)
    right = np.array([-math.sin(az), math.cos(az), 0.0])
    fwd = np.array([-math.cos(az) * math.cos(el), -math.sin(az) * math.cos(el), -math.sin(el)])
    up = np.cross(right, fwd)
    light = -fwd * 0.6 + up * 0.5 + right * 0.4
    light /= np.linalg.norm(light)

    tris, cols = [], []
    for mf, colour in parts:
        mesh = mf.to_mesh()
        v = np.asarray(mesh.vert_properties)[:, :3]
        t = v[np.asarray(mesh.tri_verts)]
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
        keep = n @ fwd < 0
        shade = 0.25 + 0.75 * np.clip(n @ light, 0, 1)
        tris.append(t[keep]); cols.append(np.outer(shade[keep], colour))
    t = np.concatenate(tris); c = np.concatenate(cols)
    sx, sy, sz = t @ right, t @ up, t @ fwd
    span = max(sx.max() - sx.min(), sy.max() - sy.min()) * 1.06
    cx, cy = (sx.max() + sx.min()) / 2, (sy.max() + sy.min()) / 2
    X = (sx - cx) / span * px + px / 2
    Y = px / 2 - (sy - cy) / span * px
    img = np.ones((px, px, 3)); zb = np.full((px, px), np.inf)
    for k in range(len(t)):
        x, y, z = X[k], Y[k], sz[k]
        x0, x1 = max(int(x.min()), 0), min(int(x.max()) + 1, px - 1)
        yy0, yy1 = max(int(y.min()), 0), min(int(y.max()) + 1, px - 1)
        if x1 < x0 or yy1 < yy0:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(yy0, yy1 + 1) + 0.5)
        den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(den) < 1e-9:
            continue
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
        bb = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
        g = 1 - a - bb
        zz = a * z[0] + bb * z[1] + g * z[2]
        sub = zb[yy0:yy1 + 1, x0:x1 + 1]
        hit = (a >= -1e-4) & (bb >= -1e-4) & (g >= -1e-4) & (zz < sub)
        sub[hit] = zz[hit]
        img[yy0:yy1 + 1, x0:x1 + 1][hit] = c[k]
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(8, 8), dpi=110)
    plt.imshow(img); plt.axis("off"); plt.title(title)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)


GREEN, RED, NAVY, STEM = (0.16, 0.50, 0.24), (0.80, 0.12, 0.12), (0.15, 0.17, 0.30), (0.55, 0.75, 0.30)
jl, jr = place_jaw(p, j, "l"), place_jaw(p, j, "r")
H = p.height
stem = _tf(Manifold.cylinder(60, 2.8), [[1, 0, 0, p.length / 2], [0, 0, 1, H + 4], [0, 1, 0, p.tab_t / 2]])

# the model's +Z is toward the wearer; turn it so pictures have the belt running left-right, up = up
def worn(mf):   # X stays, model Y -> picture Z (up), model Z -> picture -Y... camera looks along +Y
    return _tf(mf, [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]])

front = [(worn(b), GREEN), (worn(jl), RED), (worn(jr), RED), (worn(fixed), NAVY), (worn(free), NAVY), (worn(stem), STEM)]
render(front, root / "worn-front.png", 15, -70, "Worn, from the front")
bare = [(worn(b), GREEN), (worn(jl), RED), (worn(jr), RED), (worn(pl), (0.85, 0.70, 0.25)), (worn(pr), (0.85, 0.70, 0.25))]
render(bare, root / "back.png", 25, 110, "Back: both jaws shut")
opened = [(worn(b), GREEN), (worn(place_jaw(p, j, "l", 70)), RED), (worn(place_jaw(p, j, "r", 70)), RED)]
render(opened, root / "back-open.png", 25, 110, "Back: both jaws open")

# section through the middle of the belt width
cut = box(-100, 200, -100, H / 2, -50, 50)
sec = [(worn(m ^ cut), col) for m, col in ((b, GREEN), (jl, RED), (jr, RED), (fixed, NAVY), (free, (0.30, 0.34, 0.55)))]
render(sec, root / "section.png", 90, -90, "Section from above (wearer at the top, front at the bottom)", px=1400)
render([(j.translate([0, 0, -p.v_bed]), RED)], root / "jaw.png", 25, -60, "Jaw as printed")


# ---------------------------------------------------------------- true 2D section, mid belt width
def section_plot(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon

    fig, ax = plt.subplots(figsize=(12, 4.2), dpi=110)
    fixed_s = box(-22, 34, y0, y1, p.z_div1, p.z_div1 + p.belt_t)
    free_s = box(-22, p.length + 22, y0, y1, p.front_t, p.front_t + p.belt_t)
    for mf, col in ((fixed_s, NAVY), (free_s, (0.35, 0.40, 0.62)), (b, GREEN), (jl, RED), (jr, RED), (pl, (0.85, 0.70, 0.25)), (pr, (0.85, 0.70, 0.25))):
        cs = _tf(mf, [[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, H / 2]]).slice(0.0)   # plane Y = H/2 -> (X, Z)
        for ring in cs.to_polygons():
            ax.add_patch(Polygon(np.asarray(ring), closed=True, facecolor=col, edgecolor="black", linewidth=0.6))
    ax.annotate("fixed end", (-12, p.z_div1 + p.belt_t + 0.6), ha="center", fontsize=9)
    ax.annotate("free end in", (p.length + 12, p.front_t + p.belt_t + 0.6), ha="center", fontsize=9)
    ax.annotate("tail out, over the belt", (-12, p.front_t - 1.6), ha="center", fontsize=9)
    ax.annotate("FRONT (print bed side)", (p.length / 2, -3.2), ha="center", fontsize=9)
    ax.annotate("WEARER", (p.length / 2, p.z_max + 1.5), ha="center", fontsize=9)
    ax.set_xlim(-24, p.length + 24); ax.set_ylim(-5, p.z_max + 4); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Section through the middle of the belt, seen from above")
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)


section_plot(root / "section.png")


# true front view (a rotation, so left and right are as worn) with the red lettering
def front_view(mf):
    return _tf(mf, [[-1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]])

render([(front_view(m), col) for m, col in ((b, GREEN), (lettering(p), RED), (fixed, NAVY), (free, NAVY), (stem, STEM))],
       root / "front.png", 0, -90, "Front, as worn", px=1600)

ex = 14
render([(worn(b), GREEN), (worn(jl), RED), (worn(jr), RED), (worn(pl.translate([0, ex + 30, 0])), (0.85, 0.70, 0.25)), (worn(pr.translate([0, ex + 30, 0])), (0.85, 0.70, 0.25))],
       root / "pins.png", 30, 110, "Hinge pins drop in from the top rail")

from buckle import pin_print
render([(pin_print(p), (0.85, 0.70, 0.25))], root / "pin.png", 35, -35, "Hinge pin as printed: head at the back, split barbed tip at the front", px=1400)

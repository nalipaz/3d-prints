"""Render out/previews/. Run: .venv/bin/python cad/preview.py"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mount import P, mount, base, lip, battery, plug, plug_seat_test, print_pose  # noqa: E402

np.seterr(all="ignore")   # numpy on macOS warns spuriously in matmul
LIGHT = np.array([-0.55, 0.35, 0.75]) / np.linalg.norm([0.55, 0.35, 0.75])
GREY, DARK, BLUE = np.array((0.78, 0.8, 0.83)), np.array((0.25, 0.25, 0.27)), np.array((0.4, 0.55, 0.8))


def render(parts, elev, azim, px=4.0, pad=6):
    """Orthographic z-buffer render of [(manifold, rgb)], shaded by face normal."""
    e, a = np.radians(elev), np.radians(azim)
    right = np.array([-np.sin(a), np.cos(a), 0.0])
    fwd = np.array([-np.cos(e) * np.cos(a), -np.cos(e) * np.sin(a), -np.sin(e)])   # into the screen
    up = np.cross(right, fwd)
    tris = []
    for mf, rgb in parts:
        mesh = mf.to_mesh()
        v, t = np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts)
        tri = v[t]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        ln = np.linalg.norm(n, axis=1)
        keep = (ln > 1e-9) & ((n @ fwd) < 0)
        shade = 0.4 + 0.6 * np.clip((n[keep] / ln[keep][:, None]) @ LIGHT, 0, 1)
        tris.append((tri[keep], np.outer(shade, rgb)))
    allv = np.concatenate([t.reshape(-1, 3) for t, _ in tris])
    sx, sy = allv @ right, allv @ up
    x0, y1 = sx.min() - pad, sy.max() + pad
    w, h = int((sx.max() + pad - x0) * px), int((y1 - sy.min() + pad) * px)
    img, zbuf = np.ones((h, w, 3)), np.full((h, w), np.inf)
    for tri, col in tris:
        X, Y, Z = (tri @ right - x0) * px, (y1 - tri @ up) * px, tri @ fwd
        for i in range(len(tri)):
            xa, xb = int(max(X[i].min(), 0)), int(min(X[i].max() + 1, w - 1))
            ya, yb = int(max(Y[i].min(), 0)), int(min(Y[i].max() + 1, h - 1))
            if xb < xa or yb < ya:
                continue
            gx, gy = np.meshgrid(np.arange(xa, xb + 1) + 0.5, np.arange(ya, yb + 1) + 0.5)
            (x1, x2, x3), (y1_, y2, y3) = X[i], Y[i]
            det = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1_ - y3)
            if abs(det) < 1e-12:
                continue
            l1 = ((y2 - y3) * (gx - x3) + (x3 - x2) * (gy - y3)) / det
            l2 = ((y3 - y1_) * (gx - x3) + (x1 - x3) * (gy - y3)) / det
            l3 = 1 - l1 - l2
            z = l1 * Z[i][0] + l2 * Z[i][1] + l3 * Z[i][2]
            sub = zbuf[ya:yb + 1, xa:xb + 1]
            hit = (l1 >= -1e-6) & (l2 >= -1e-6) & (l3 >= -1e-6) & (z < sub)
            sub[hit] = z[hit]
            img[ya:yb + 1, xa:xb + 1][hit] = col[i]
    return img


def show(ax, parts, elev, azim, title, px=4.0):
    ax.imshow(render(parts, elev, azim, px)); ax.axis("off"); ax.set_title(title, fontsize=10)


def plan(ax, mf, z, color, alpha=1.0, label=None):
    for i, poly in enumerate(mf.slice(z).to_polygons()):
        ax.add_patch(Polygon(np.asarray(poly) * [-1, 1], closed=True, facecolor=color, edgecolor="black", lw=0.6, alpha=alpha,
                             label=label if i == 0 else None))


p = P()
m = mount(p)
out = Path(__file__).resolve().parent.parent / "out" / "previews"
out.mkdir(parents=True, exist_ok=True)

fig = plt.figure(figsize=(11, 17))
gs = fig.add_gridspec(5, 2, height_ratios=[3, 3, 1.5, 1.5, 1.5])
show(fig.add_subplot(gs[0, 0]), [(m, GREY), (plug(p), DARK)], 22, 58, "From the front left, plug in its seat")
show(fig.add_subplot(gs[0, 1]), [(base(p), GREY), (lip(p).translate([0, 0, 45]), np.array((0.85, 0.6, 0.3))), (plug(p), DARK)], 22, 122,
     "From the front right, lip part way down its dovetail")
show(fig.add_subplot(gs[1, 0]), [(m, GREY), (plug(p), DARK), (battery(p), BLUE)], 22, 58,
     "Battery home (battery and its housing only, cut off at the top)")
show(fig.add_subplot(gs[1, 1]), [(base(p), GREY), (plug(p, dy=24, turn=90), DARK)], 22, 58,
     "Lip off: plug on its way in from the front, cable toward you")

start = p.lip_len + 2
rows = ((p.port_z, start, "From above, cut at the port's height: battery against the wall, before the slide"),
        (p.port_z, 0.0, "Battery home: the port is on the plug"),
        (60.0, 0.0, "Battery home, cut higher up: the lip sits beside the housing"))
for k, (z, dx, title) in enumerate(rows):
    ax = fig.add_subplot(gs[2 + k, :])
    plan(ax, m, z, GREY, label="mount")
    plan(ax, battery(p, dx), z, BLUE, 0.55, "battery and housing")
    if z == p.port_z:
        plan(ax, plug(p), z, DARK, label="plug")
    ax.axhline(-p.plate_t, color="k", lw=2)
    ax.text(98, -p.plate_t - 0.5, "wall", va="top", fontsize=8)
    if dx:
        ax.annotate("", xy=(dx + p.battery_w - 2, p.body_t + 9), xytext=(dx + p.battery_w + 28, p.body_t + 9),
                    arrowprops=dict(arrowstyle="->", lw=1.5))
    ax.set_xlim(-30, 110); ax.set_ylim(p.y_front + 14, -p.plate_t - 6); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=10)
    if k == 0:
        ax.legend(loc="upper right", fontsize=8, frameon=False)
fig.savefig(out / "mount.png", dpi=110, bbox_inches="tight")

fig = plt.figure(figsize=(12, 4.8))
t = plug_seat_test(p)
show(fig.add_subplot(1, 3, 1), [(t, GREY)], 25, 100, "Plug seat test piece, as it sits on the wall", px=12.0)
show(fig.add_subplot(1, 3, 2), [(t, GREY), (plug(p, dy=12, turn=90), DARK)], 25, 100,
     "Going in: flange on its narrow side", px=12.0)
show(fig.add_subplot(1, 3, 3), [(t, GREY), (plug(p), DARK)], 25, 100, "Seated and turned: cable down, flange locked", px=12.0)
fig.savefig(out / "plug-seat-test.png", dpi=120, bbox_inches="tight")

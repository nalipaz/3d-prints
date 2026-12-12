"""A1 hygrometer mount: clips onto the bottom edge of the A1 touchscreen and hangs a
round mini hygrometer just below it.

Print frame (how it lies on the bed):
  X  width of the clip
  Y  "p": from the ring centre towards the clip (roughly "up" once fitted)
  Z  "q": up from the bed (roughly "back, under the screen" once fitted)
The hygrometer ring lies flat, its front face on the bed. The clip rises beside it at
(tilt + lean) degrees from vertical, so nothing needs support while that sum is <= 50.

Run:  .venv/bin/python cad/mount.py
Writes out/a1-hygrometer-mount.stl, .3mf and out/preview.png
"""
from dataclasses import dataclass
from pathlib import Path
import math

import numpy as np
import manifold3d as m3
from manifold3d import Manifold, CrossSection

OUT = Path(__file__).resolve().parent.parent / "out"


@dataclass
class P:
    # ---- screen. ALL ESTIMATED FROM A PHOTO until measured with calipers.
    screen_t: float = 12.0     # A: screen thickness at the bottom edge
    bezel: float = 7.0         # C: bottom edge up to where the lit display starts
    screen_w: float = 87.5     # MEASURED by the user: screen width
    screen_h: float = 70.5     # MEASURED by the user: screen height
    tilt: float = 30.0         # screen angle from horizontal, the way it is normally kept (0 = lying flat)
    # ---- hygrometer. Bore is the untested value from the dry bay project.
    bore: float = 42.4         # G: hole for the body, push fit
    hyg_bezel: float = 47.0    # H: bezel diameter (only drawn in the preview)
    hyg_depth: float = 14.0    # J: body depth behind the bezel (only drawn in the preview)
    # ---- clip
    lip_len: float = 5.0       # front lip on the glass; must stay below `bezel`
    lip_t: float = 2.0
    web_t: float = 2.4         # under the bottom edge
    leg_len: float = 24.0      # back leg, on the rear of the screen
    leg_t: float = 2.4
    slot_clear: float = 0.2    # slot is this much wider than the screen at its root
    pinch: float = 0.5         # ...and this much narrower than the screen at the tip of the back leg
    clip_w: float = 36.0       # width along the screen edge
    # ---- ring
    lean: float = 10.0         # hygrometer face leans back this much from vertical
    ring_wall: float = 2.4
    ring_h: float = 8.0        # ring depth (grip length on the body)
    neck: float = 2.0          # ring to clip


def cyl(h, r0, r1=None):
    return Manifold.cylinder(h, r0, r0 if r1 is None else r1, 144)


def _tf(mf, rows):
    return mf.transform(np.array(rows, dtype=float))


def prism_pq(poly, x0, x1):
    """Extrude a (p, q) = (Y, Z) polygon along X."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    if area < 0:
        poly = poly[::-1]
    return _tf(Manifold.extrude(CrossSection([poly]), x1 - x0), [[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def frame(p: P):
    """Screen axes in the print frame, and the glass-side bottom corner of the screen."""
    th = math.radians(p.tilt + p.lean)
    u = np.array([math.sin(th), math.cos(th)])     # up the screen, from its bottom edge
    n = np.array([math.cos(th), -math.sin(th)])    # out of the glass
    ro = p.bore / 2 + p.ring_wall
    slot = p.screen_t + p.slot_clear
    q0 = p.web_t * math.cos(th) + p.lip_t * math.sin(th)     # lowest clip corner sits on the bed
    p0 = ro + p.neck + p.web_t * math.sin(th) + (slot + p.leg_t) * math.cos(th)
    return u, n, np.array([p0, q0]), slot, ro


def mount(p: P):
    assert p.lip_len < p.bezel, "front lip would cover the display"
    u, n, g0, slot, ro = frame(p)
    L = lambda s, w: tuple(g0 + s * u + w * n)       # screen coords (along, out of glass) -> (p, q)
    clip = [
        L(-p.web_t, p.lip_t), L(p.lip_len - 0.8, p.lip_t), L(p.lip_len, p.lip_t - 0.8), L(p.lip_len, 0),
        L(0, 0), L(0, -slot),
        L(p.leg_len - 2, -p.screen_t + p.pinch),      # pinch point
        L(p.leg_len, -p.screen_t - 0.6),              # lead-in
        L(p.leg_len, -slot - p.leg_t), L(-p.web_t, -slot - p.leg_t),
    ]
    low, high = clip[0], clip[-1]
    foot = [(p.bore / 2 + 0.5, 0), (low[0], 0), high, (ro - 0.3, p.ring_h), (p.bore / 2 + 0.5, p.ring_h)]
    w = p.clip_w / 2
    body = prism_pq(clip, -w, w) + prism_pq(foot, -w, w)
    body = body.trim_by_plane([0, 0, 1], 0)          # nothing below the bed
    body += cyl(p.ring_h, ro)
    body -= cyl(60, p.bore / 2).translate([0, 0, -1])
    # lead-in chamfer at the back of the bore, where the body enters last
    body -= cyl(0.8, p.bore / 2, p.bore / 2 + 0.6).translate([0, 0, p.ring_h - 0.8])
    return body


def report(p: P):
    """Numbers worth checking against the printer."""
    u, n, g0, slot, ro = frame(p)
    lean = math.radians(p.lean)
    up = np.array([math.cos(lean), -math.sin(lean)])          # installed 'up' in (p, q)
    lowest_screen = g0 - p.screen_t * n                        # rear bottom corner of the screen
    # lowest point of the ring / hygrometer bezel once fitted
    r = max(ro, p.hyg_bezel / 2)
    low_ring = min(np.dot(np.array([-r, 0.0]), up), np.dot(np.array([-ro, p.ring_h]), up),
                   np.dot(np.array([-p.hyg_bezel / 2, -3.0]), up))
    need = np.dot(lowest_screen, up) - low_ring
    return {"overhang_deg": p.tilt + p.lean, "clearance_needed": round(float(need), 1)}


# ------------------------------------------------------------------ export
def to_trimesh(mf):
    import trimesh
    mesh = mf.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts), process=False)


def export(mf, bed=256.0):
    import trimesh
    OUT.mkdir(exist_ok=True)
    b = mf.bounding_box()
    placed = mf.translate([bed / 2 - (b[0] + b[3]) / 2, bed / 2 - (b[1] + b[4]) / 2, -b[2]])
    tm = to_trimesh(placed)
    tm.export(OUT / "a1-hygrometer-mount.stl")
    scene = trimesh.Scene()
    scene.add_geometry(tm, geom_name="a1-hygrometer-mount")
    scene.export(OUT / "a1-hygrometer-mount.3mf")
    return tm


# ------------------------------------------------------------------ preview
def installed(mf, p: P):
    """Print frame -> room frame (X width, Y back, Z up)."""
    c, s = math.cos(math.radians(p.lean)), math.sin(math.radians(p.lean))
    return _tf(mf, [[1, 0, 0, 0], [0, s, c, 0], [0, c, -s, 0]])


def preview(p: P, part):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    from matplotlib.patches import Polygon as Poly2

    u, n, g0, slot, ro = frame(p)
    L = lambda s, w: tuple(g0 + s * u + w * n)
    sw = p.screen_w
    screen = prism_pq([L(0, 0), L(p.screen_h, 0), L(p.screen_h, -p.screen_t), L(0, -p.screen_t)], -p.clip_w / 2 - 14, sw - p.clip_w / 2 - 14)
    hyg = cyl(p.hyg_depth, p.bore / 2 - 0.1) + cyl(3, p.hyg_bezel / 2).translate([0, 0, -3])

    def draw(ax, mf, color, alpha=1.0, edge=None):
        tm = to_trimesh(mf)
        tri = tm.vertices[tm.faces]
        nrm = tm.face_normals
        light = np.array([-0.35, -0.6, 0.72])
        with np.errstate(all='ignore'):
            d = np.nan_to_num(nrm @ light)
        shade = 0.55 + 0.45 * np.clip(d, 0, 1)
        base = np.array(matplotlib.colors.to_rgb(color))
        cols = np.concatenate([shade[:, None] * base[None, :], np.full((len(shade), 1), alpha)], axis=1)
        ax.add_collection3d(Poly3DCollection(tri, facecolors=cols, edgecolors=edge if edge else cols, linewidths=0.1))

    def fit(ax, mfs, elev, azim):
        bb = np.array([m.bounding_box() for m in mfs])
        lo, hi = bb[:, :3].min(0), bb[:, 3:].max(0)
        c, r = (lo + hi) / 2, (hi - lo).max() / 2
        ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
        ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=elev, azim=azim); ax.set_axis_off()

    fig = plt.figure(figsize=(16, 6.4), dpi=130)
    ORANGE, GREY, DARK = "#f97316", "#d1d5db", "#1f2937"

    ax = fig.add_subplot(1, 3, 1, projection="3d", computed_zorder=False)
    parts = [installed(part, p), installed(screen, p), installed(hyg, p)]
    draw(ax, parts[1], GREY, 0.55); draw(ax, parts[0], ORANGE); draw(ax, parts[2], DARK)
    fit(ax, parts, 14, -62)
    ax.set_title("Fitted: clip on the screen's bottom edge", fontsize=13)

    # side section, room frame
    ax = fig.add_subplot(1, 3, 2)
    c, s = math.cos(math.radians(p.lean)), math.sin(math.radians(p.lean))
    R = lambda pq: (pq[0] * s + pq[1] * c, pq[0] * c - pq[1] * s)          # (p, q) -> (back, up)
    clip = [L(-p.web_t, p.lip_t), L(p.lip_len - 0.8, p.lip_t), L(p.lip_len, p.lip_t - 0.8), L(p.lip_len, 0), L(0, 0),
            L(0, -slot), L(p.leg_len - 2, -p.screen_t + p.pinch), L(p.leg_len, -p.screen_t - 0.6),
            L(p.leg_len, -slot - p.leg_t), L(-p.web_t, -slot - p.leg_t)]
    foot = [(p.bore / 2 + 0.5, 0), (clip[0][0], 0), clip[-1], (ro - 0.3, p.ring_h), (p.bore / 2 + 0.5, p.ring_h)]
    ring = [(-ro, 0), (ro, 0), (ro, p.ring_h), (-ro, p.ring_h)]
    scr = [L(0, 0), L(p.screen_h, 0), L(p.screen_h, -p.screen_t), L(0, -p.screen_t)]
    hb = [(-p.bore / 2, 0), (p.bore / 2, 0), (p.bore / 2, p.hyg_depth), (-p.bore / 2, p.hyg_depth)]
    hz = [(-p.hyg_bezel / 2, -3), (p.hyg_bezel / 2, -3), (p.hyg_bezel / 2, 0), (-p.hyg_bezel / 2, 0)]
    for poly, fc, al, z in [(scr, GREY, 0.7, 1), (hb, "#6b7280", 0.5, 2), (hz, DARK, 1, 2),
                            (ring, ORANGE, 0.45, 3), (foot, ORANGE, 1, 4), (clip, ORANGE, 1, 4)]:
        ax.add_patch(Poly2([R(v) for v in poly], closed=True, fc=fc, ec="#111827", lw=0.8, alpha=al, zorder=z))
    a, b = R(L(p.bezel, 0)), R(L(p.screen_h - 7, 0))
    ax.plot([a[0], b[0]], [a[1], b[1]], color="#2563eb", lw=4, zorder=5)
    ax.text(*R(L(40, 7)), "display", color="#2563eb", fontsize=11, rotation=p.tilt, ha="center", va="center")
    rep = report(p)
    zlow = R(tuple(g0 - p.screen_t * n))[1]
    zbot = zlow - rep["clearance_needed"]
    ax.axhline(zbot - 2, color="#6b7280", lw=3)
    ax.text(-20, zbot - 7, "shelf needs to be at least this low", fontsize=10, color="#374151")
    xa = R(tuple(g0 - p.screen_t * n))[0] + 22
    ax.annotate("", (xa, zbot - 2), (xa, zlow), arrowprops=dict(arrowstyle="<->", color="#c2410c", lw=1.6))
    ax.plot([xa - 22, xa + 3], [zlow, zlow], color="#c2410c", lw=0.8, ls=":")
    ax.text(xa + 2, (zlow + zbot) / 2, f"F ≥ {rep['clearance_needed'] + 2:.0f} mm", color="#c2410c", fontsize=12, fontweight="bold", va="center")
    ax.text(-26, 12, "front", fontsize=10, color="#374151"); ax.text(52, 12, "back", fontsize=10, color="#374151")
    ax.set_aspect("equal"); ax.set_xlim(-30, 75); ax.set_ylim(zbot - 12, 80); ax.axis("off")
    ax.set_title("Side view, fitted", fontsize=13)

    ax = fig.add_subplot(1, 3, 3, projection="3d", computed_zorder=False)
    b = part.bounding_box()
    bedp = Manifold.cube([b[3] - b[0] + 24, b[4] - b[1] + 24, 0.4]).translate([b[0] - 12, b[1] - 12, -0.4])
    draw(ax, bedp, "#9ca3af", 0.6)
    draw(ax, part, ORANGE)
    fit(ax, [part], 26, -50)
    ax.set_title("As printed: ring face down, no supports", fontsize=13)

    fig.suptitle("A1 hygrometer mount, draft 1 (screen thickness, bezel and tilt still estimated from a photo)", fontsize=15)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(OUT / "preview.png", facecolor="white")


if __name__ == "__main__":
    p = P()
    part = mount(p)
    assert part.status() == m3.Error.NoError and part.genus() >= 1
    tm = export(part)
    b = part.bounding_box()
    print("size on bed (mm):", [round(b[i + 3] - b[i], 1) for i in range(3)])
    print("volume cm3:", round(part.volume() / 1000, 1), " watertight:", tm.is_watertight)
    print(report(p))
    preview(p, part)

"""A1 hygrometer mount, draft 2: a "chin" for the A1 touchscreen.

The part is as wide as the screen and continues its face downwards, so the round mini
hygrometer sits in a panel that looks like part of the screen. It slides up onto the
screen's bottom edge: a thin lip on the front bezel, a sprung leg on the back.

Screen frame used to build it:
  s  up the screen face, 0 = the screen's bottom edge
  w  out of the glass, 0 = the glass
  x  along the bottom edge, 0 = middle of the screen
Print frame: lying on its left side (X = s, Y = w, Z = x), so the clip's layers run
along the spring and nothing needs support except the top of the round bore.

Run:  .venv/bin/python cad/mount.py
Writes out/a1-hygrometer-mount.stl, .3mf and out/preview.png
"""
from dataclasses import dataclass
from pathlib import Path
import math

import numpy as np
import manifold3d as m3
from manifold3d import Manifold, CrossSection, JoinType

OUT = Path(__file__).resolve().parent.parent / "out"


@dataclass
class P:
    # ---- screen
    screen_w: float = 87.5     # MEASURED: screen width
    screen_h: float = 70.5     # MEASURED: screen height
    screen_t: float = 12.0     # A: thickness at the bottom edge           -- photo estimate
    bezel: float = 7.0         # C: bottom edge to the lit display          -- photo estimate
    tilt: float = 30.0         # screen angle from lying flat (preview only) -- photo estimate
    # ---- hygrometer
    hyg_body: float = 41.5     # MEASURED: body diameter
    bore: float = 42.2         # same hole as the DryBox V71 the user already uses with this hygrometer
    hyg_bezel: float = 47.0    # H: bezel diameter                           -- estimate
    hyg_depth: float = 14.0    # J: body depth behind the bezel (preview only) -- estimate
    hyg_x: float = 0.0         # bore centre along the edge; 0 = middle, negative = towards the left
    # ---- clip
    lip_len: float = 5.0       # front lip on the glass; must stay below `bezel`
    lip_t: float = 1.6         # the whole front face stands this far proud of the glass
    leg_len: float = 24.0      # back leg, on the rear of the screen
    leg_t: float = 2.4
    slot_clear: float = 0.2    # slot is this much wider than the screen at its root
    pinch: float = 0.5         # ...and this much narrower than the screen near the tip of the back leg
    # ---- chin
    margin: float = 4.5        # panel around the hygrometer bezel, above and below
    corner_r: float = 5.0      # rounded bottom corners, seen from the front
    edge_r: float = 1.2        # softened front edges


def cyl(h, r0, r1=None):
    return Manifold.cylinder(h, r0, r0 if r1 is None else r1, 144)


def _tf(mf, rows):
    return mf.transform(np.array(rows, dtype=float))


def prism(poly, x0, x1):
    """Extrude an (s, w) outline along x. Result is in the print frame (X=s, Y=w, Z=x)."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    if area < 0:
        poly = poly[::-1]
    return Manifold.extrude(CrossSection([poly]), x1 - x0).translate([0, 0, x0])


def dims(p: P):
    slot = p.screen_t + p.slot_clear
    chin_h = p.hyg_bezel + 2 * p.margin
    back = -(slot + p.leg_t)                 # w of the rear face
    return slot, chin_h, back


def outline(p: P):
    slot, H, back = dims(p)
    e = p.edge_r
    return [
        (-H + e, p.lip_t), (p.lip_len - 0.8, p.lip_t), (p.lip_len, p.lip_t - 0.8), (p.lip_len, 0),
        (0, 0), (0, -slot),
        (p.leg_len - 2, -p.screen_t + p.pinch),          # pinch point
        (p.leg_len, -p.screen_t - 0.6),                  # lead-in
        (p.leg_len, back), (-H + e, back), (-H, back + e), (-H, p.lip_t - e),
    ]


def mount(p: P):
    assert p.lip_len < p.bezel, "front lip would cover the display"
    slot, H, back = dims(p)
    w2 = p.screen_w / 2
    body = prism(outline(p), -w2, w2)
    # round the two bottom corners as seen from the front: trim with a rounded (x, s) outline
    r = p.corner_r
    cs = CrossSection.square([p.screen_w - 2 * r, H + p.leg_len + 20]).translate([-w2 + r, -H + r])
    cs = cs.offset(r, JoinType.Round, 2.0, 96)
    trim = Manifold.extrude(cs, 60).translate([0, 0, -40])                  # (x, s, w)
    body ^= _tf(trim, [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]])           # -> (s, w, x)
    # bore for the hygrometer body, pushed in from the front; open at the back so the sensor breathes
    hole = cyl(60, p.bore / 2).translate([0, 0, -40])
    hole += cyl(0.8, p.bore / 2 + 0.6, p.bore / 2).translate([0, 0, back - 0.01])   # lead-in at the back
    body -= _tf(hole, [[1, 0, 0, -H / 2], [0, 0, 1, 0], [0, 1, 0, p.hyg_x]])
    return body


def report(p: P):
    slot, H, back = dims(p)
    t = math.radians(p.tilt)
    low_part = -H * math.sin(t) + back * math.cos(t)
    low_screen = -p.screen_t * math.cos(t)
    return {"below_screen_mm": round(low_screen - low_part, 1), "forward_of_edge_mm": round(H * math.cos(t), 1),
            "panel_mm": (p.screen_w, round(H, 1), round(p.lip_t - back, 1))}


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
    """Print frame (s, w, x) -> room frame (X across, Y back, Z up)."""
    c, s = math.cos(math.radians(p.tilt)), math.sin(math.radians(p.tilt))
    return _tf(mf, [[0, 0, 1, 0], [c, -s, 0, 0], [s, c, 0, 0]])


def preview(p: P, part):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    from matplotlib.patches import Polygon as Poly2

    slot, H, back = dims(p)
    w2 = p.screen_w / 2
    WHITE, GLASS, DARK, LCD, BLUE = "#e7e7e4", "#17191c", "#1f2937", "#9fb3a0", "#2563eb"
    place = lambda mf: _tf(mf, [[1, 0, 0, -H / 2], [0, 0, 1, 0], [0, 1, 0, p.hyg_x]])
    housing = prism([(0, -0.6), (p.screen_h, -0.6), (p.screen_h, -p.screen_t), (0, -p.screen_t)], -w2, w2)
    glass = prism([(1.5, 0), (p.screen_h - 1.5, 0), (p.screen_h - 1.5, -0.6), (1.5, -0.6)], -w2 + 1.5, w2 - 1.5)
    lit = prism([(p.bezel, 0.05), (p.screen_h - p.bezel, 0.05), (p.screen_h - p.bezel, 0), (p.bezel, 0)], -w2 + 8, w2 - 8)
    hyg = place(cyl(p.hyg_depth, p.hyg_body / 2).translate([0, 0, p.lip_t - p.hyg_depth])
                + cyl(3, p.hyg_bezel / 2).translate([0, 0, p.lip_t]))
    lcd = place(cyl(0.1, p.hyg_bezel / 2 - 8).translate([0, 0, p.lip_t + 3]))

    def draw(ax, mf, color, alpha=1.0):
        tm = to_trimesh(mf)
        with np.errstate(all="ignore"):
            d = np.nan_to_num(tm.face_normals @ np.array([-0.35, -0.6, 0.72]))
        shade = 0.6 + 0.4 * np.clip(d, 0, 1)
        base = np.array(matplotlib.colors.to_rgb(color))
        cols = np.concatenate([shade[:, None] * base[None, :], np.full((len(shade), 1), alpha)], axis=1)
        ax.add_collection3d(Poly3DCollection(tm.vertices[tm.faces], facecolors=cols, edgecolors=cols, linewidths=0.1))

    def fit(ax, mfs, elev, azim, zoom=1.0):
        bb = np.array([m.bounding_box() for m in mfs])
        lo, hi = bb[:, :3].min(0), bb[:, 3:].max(0)
        c, r = (lo + hi) / 2, (hi - lo).max() / 2 / zoom
        ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
        ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=elev, azim=azim); ax.set_axis_off()

    fig = plt.figure(figsize=(17, 6.6), dpi=130)

    ax = fig.add_subplot(1, 3, 1, projection="3d", computed_zorder=False)
    I = lambda mf: installed(mf, p)
    front = part.trim_by_plane([0, 1, 0], 0.01)          # the face plate, drawn last so it sits over the glass
    for mf, col in [(part, WHITE), (housing, WHITE), (glass, GLASS), (lit, BLUE), (front, WHITE), (hyg, DARK), (lcd, LCD)]:
        draw(ax, I(mf), col)
    fit(ax, [I(part), I(housing)], 38, -68, 1.25)
    ax.set_title("Fitted, printed in white to match the screen", fontsize=13)

    # side section in the room frame
    ax = fig.add_subplot(1, 3, 2)
    c, s = math.cos(math.radians(p.tilt)), math.sin(math.radians(p.tilt))
    R = lambda v: (v[0] * c - v[1] * s, v[0] * s + v[1] * c)                 # (s, w) -> (back, up)
    scr = [(0, 0), (p.screen_h, 0), (p.screen_h, -p.screen_t), (0, -p.screen_t)]
    hb = [(-H / 2 - p.hyg_body / 2, p.lip_t), (-H / 2 + p.hyg_body / 2, p.lip_t),
          (-H / 2 + p.hyg_body / 2, p.lip_t - p.hyg_depth), (-H / 2 - p.hyg_body / 2, p.lip_t - p.hyg_depth)]
    hz = [(-H / 2 - p.hyg_bezel / 2, p.lip_t), (-H / 2 + p.hyg_bezel / 2, p.lip_t),
          (-H / 2 + p.hyg_bezel / 2, p.lip_t + 3), (-H / 2 - p.hyg_bezel / 2, p.lip_t + 3)]
    for poly, fc, al, z in [(scr, "#d1d5db", 0.8, 1), (outline(p), "#f97316", 1, 2), (hb, "#6b7280", 0.75, 3), (hz, DARK, 1, 3)]:
        ax.add_patch(Poly2([R(v) for v in poly], closed=True, fc=fc, ec="#111827", lw=0.8, alpha=al, zorder=z))
    a, b = R((p.bezel, 0)), R((p.screen_h - p.bezel, 0))
    ax.plot([a[0], b[0]], [a[1], b[1]], color=BLUE, lw=4, zorder=5)
    ax.text(*R((38, 8)), "display", color=BLUE, fontsize=11, rotation=p.tilt, ha="center", va="center")
    rep = report(p)
    zs = R((0, -p.screen_t))
    zlow = zs[1] - rep["below_screen_mm"]
    ax.axhline(zlow - 3, color="#6b7280", lw=3)
    ax.text(-52, zlow - 9, "shelf", fontsize=10, color="#374151")
    xa = zs[0] + 16
    ax.annotate("", (xa, zlow - 3), (xa, zs[1]), arrowprops=dict(arrowstyle="<->", color="#c2410c", lw=1.6))
    ax.plot([zs[0], xa + 3], [zs[1], zs[1]], color="#c2410c", lw=0.8, ls=":")
    ax.text(xa + 3, (zs[1] + zlow) / 2 - 1, f"needs ≥ {rep['below_screen_mm'] + 3:.0f} mm\nunder the screen", color="#c2410c",
            fontsize=11, fontweight="bold", va="center")
    ax.text(-55, 30, "front", fontsize=10, color="#374151"); ax.text(58, 6, "back", fontsize=10, color="#374151")
    ax.set_aspect("equal"); ax.set_xlim(-60, 78); ax.set_ylim(zlow - 14, 52); ax.axis("off")
    ax.set_title("Side view, fitted (mount in orange)", fontsize=13)

    ax = fig.add_subplot(1, 3, 3, projection="3d", computed_zorder=False)
    b = part.bounding_box()
    draw(ax, Manifold.cube([b[3] - b[0] + 30, b[4] - b[1] + 30, 0.4]).translate([b[0] - 15, b[1] - 15, b[2] - 0.4]), "#9ca3af", 0.6)
    draw(ax, part, "#f97316")
    fit(ax, [part], 22, -58, 1.1)
    ax.set_title("As printed: on its side, no supports", fontsize=13)

    fig.suptitle("A1 hygrometer mount, draft 2: a chin that continues the screen "
                 "(thickness, bezel and tilt still photo estimates)", fontsize=14)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(OUT / "preview.png", facecolor="white")


if __name__ == "__main__":
    p = P()
    part = mount(p)
    assert part.status() == m3.Error.NoError and not part.is_empty()
    tm = export(part)
    b = part.bounding_box()
    print("size on bed (mm):", [round(b[i + 3] - b[i], 1) for i in range(3)])
    print("volume cm3:", round(part.volume() / 1000, 1), " watertight:", tm.is_watertight, " genus:", part.genus())
    print(report(p))
    preview(p, part)

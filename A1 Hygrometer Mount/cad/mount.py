"""A1 hygrometer mount, draft 3: a frame for the A1 touchscreen with a hygrometer tab.

A thin frame covers the screen's bezel and a skirt wraps its four sides, so it presses on
from the front like a cap. A tab continues from the bottom edge, bent back so the round
mini hygrometer faces the room nearly upright while the screen itself leans back.

Build frame:
  x  across the screen, 0 = middle
  s  up the screen face, 0 = bottom edge of the screen
  w  out of the glass, 0 = the glass
Printed with the frame's front face down on the plate; the tab rises from the plate at
`bend` degrees, so nothing needs support.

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
    screen_w: float = 87.5     # MEASURED: width
    screen_h: float = 70.5     # MEASURED: height
    screen_r: float = 6.3      # corner radius of the housing: glass corner matches the 5.35 mm buckle phrase plate, plus ~1 mm rim
    screen_t: float = 8.35     # MEASURED: thickness of screen and housing
    bezel: float = 5.0         # USER'S ESTIMATE: ~1 mm housing rim + black border, same all round (preview only)
    shelf_gap: float = 58.0    # MEASURED (approx): shelf up to the screen's lowest corner
    tilt: float = 35.0         # MEASURED (phone level): screen angle from lying flat, as normally kept
    # ---- hygrometer
    hyg_body: float = 41.5     # MEASURED: body diameter
    bore: float = 42.2         # same hole as the DryBox V71 the user already uses with this hygrometer
    hyg_bezel: float = 45.25   # MEASURED: bezel diameter
    hyg_depth: float = 13.0    # MEASURED: body depth behind the bezel
    # ---- frame
    fit: float = 0.10          # gap between screen and skirt, each side: pocket 87.7 x 70.7, between two community A1 screen covers (87.4 x 70.4 and 87.8 x 70.7)
    wall: float = 2.0          # skirt wall
    face_t: float = 1.6        # frame thickness over the glass
    overlap: float = 2.0       # USER'S CHOICE: the frame reaches only this far in over the screen's edge
    skirt_d: float = 6.0       # how far the skirt reaches back along the screen sides (of 8.35)   -- sides assumed straight this far
    # ---- snap catches that hook behind the screen (top edge and both sides; the bottom edge carries the tab)
    # v3 after the second test ring: 45/45 teeth slipped off as easily as they went on. Teeth now have a flat
    # locking face (hard back edge) and a 45 degree lead-in only on the way on. The top catch is rigid and is
    # hooked on first; the side catches are thin spring fingers, cut free of the skirt by a slit each side.
    catch_top: float = 2.0     # how far the top catch reaches in behind the screen's back edge
    catch_top_len: float = 30.0
    catch_side: float = 1.2    # same for the two side catches
    catch_side_len: float = 14.0
    catch_side_s: float = 0.42 # side catches sit this fraction of the way up the screen
    catch_bottom_x: float = -20.9  # a third spring finger on the bottom edge, tight against the left of the hygrometer tab
    catch_bottom_len: float = 7.0  # kept narrow and close to the tab so it stays clear of the printer body further left
    catch_gap: float = 0.2     # play between the screen's back and the locking face (also allows for overhang sag)
    catch_tip: float = 0.5     # flat on the nose of each tooth
    finger_t: float = 1.2      # thickness of the side spring fingers
    finger_slit: float = 0.8   # slit either side of a spring finger
    # ---- tab
    lean: float = 10.0         # hygrometer face leans back this much from upright
    hyg_x: float = 10.0        # hygrometer centre, + = towards the right seen from the front
    tab_t: float = 8.0         # tab thickness = grip length on the hygrometer body
    tab_margin: float = 3.0    # tab material around the hygrometer bezel
    drop: float = 7.0          # extra distance from the frame down to the hygrometer bezel

    @property
    def bend(self):            # angle between the screen face and the tab face
        return 90.0 - self.lean - self.tilt


def cyl(h, r0, r1=None):
    return Manifold.cylinder(h, r0, r0 if r1 is None else r1, 144)


def _tf(mf, rows):
    return mf.transform(np.array(rows, dtype=float))


def rrect(x0, x1, y0, y1, r):
    r = max(r, 0.01)
    return CrossSection.square([x1 - x0 - 2 * r, y1 - y0 - 2 * r]).translate([x0 + r, y0 + r]).offset(r, JoinType.Round, 2.0, 96)


def tab_tf(p: P):
    """(x, d, t) -> (x, s, w): d runs down the tab from the frame's bottom front edge, t into its thickness."""
    b = math.radians(p.bend)
    c, s = math.cos(b), math.sin(b)
    off = p.fit + p.wall
    return [[1, 0, 0, 0], [0, -c, s, -off], [0, -s, -c, p.face_t]]


def tab_geom(p: P):
    R = p.hyg_bezel / 2 + p.tab_margin
    return R, R + p.drop          # outer radius round the hygrometer, and its centre distance down the tab


def mount(p: P, frame_only=False):
    W, H, off = p.screen_w / 2, p.screen_h, p.fit + p.wall
    screen = rrect(-W, W, 0, H, p.screen_r)
    pocket = screen.offset(p.fit, JoinType.Round, 2.0, 96)
    outer = screen.offset(off, JoinType.Round, 2.0, 96)
    window = screen.offset(-p.overlap, JoinType.Round, 2.0, 96)
    assert p.overlap < p.bezel, "frame would cover the display"
    face = Manifold.extrude(outer - window, p.face_t)                               # w 0..face_t
    skirt = Manifold.extrude(outer - pocket, p.skirt_d + 0.01).translate([0, 0, -p.skirt_d])
    body = face + skirt
    # snap catches: the wall is carried back past the screen at three spots and ends in a 45/45 hook,
    # so it prints without supports (face down) and snaps on and off by hand as the wall bows out
    t0 = p.screen_t + p.catch_gap

    def catch(e, length, th, w_root):          # local (u inward, w, l along the edge)
        D = t0 + p.catch_tip + e
        prof = CrossSection([[(-th, -D), (0, -D), (e, -(t0 + p.catch_tip)), (e, -t0), (0, -t0), (0, w_root), (-th, w_root)]])
        return Manifold.extrude(prof, length).translate([0, 0, -length / 2])

    body += _tf(catch(p.catch_top, p.catch_top_len, p.wall, -p.skirt_d + 0.02),
                [[0, 0, 1, 0], [-1, 0, 0, H + p.fit], [0, 1, 0, 0]])                     # top edge, centre: rigid hook
    sy = H * p.catch_side_s
    th = min(p.finger_t, p.wall)
    def notch(length):                                                                  # skirt only, not the face
        n = length + 2 * p.finger_slit
        return Manifold.cube([p.wall + 1.0, 30.0, n]).translate([-(p.wall + 0.5), -30.0, -n / 2])
    for length, rows in ((p.catch_side_len, [[1, 0, 0, -(W + p.fit)], [0, 0, 1, sy], [0, 1, 0, 0]]),      # left side
                         (p.catch_side_len, [[-1, 0, 0, W + p.fit], [0, 0, 1, sy], [0, 1, 0, 0]]),        # right side
                         (p.catch_bottom_len, [[0, 0, 1, p.catch_bottom_x], [1, 0, 0, -p.fit], [0, 1, 0, 0]])):  # bottom edge
        body -= _tf(notch(length), rows)
        body += _tf(catch(p.catch_side, length, th, 0.02), rows)                         # spring finger rooted in the face
    if frame_only:                 # fit-test piece: the frame and its wrap-around lip, no hygrometer tab
        return body

    # tab: outline in (x, d), following the user's sketch: straight on the left, sloped on the right
    R, dc = tab_geom(p)
    cx = p.hyg_x
    xr = W + off - p.screen_r
    circle = CrossSection.circle(R, 144).translate([cx, dc])
    top = CrossSection([[(cx - R, 0), (xr, 0), (xr, 0.5), (cx - R, 0.5)]])
    left = CrossSection([[(cx - R, 0), (cx - R + 1, 0), (cx - R + 1, dc), (cx - R, dc)]])
    shape = CrossSection.batch_hull([circle, top, left])
    tab = Manifold.extrude(shape, p.tab_t)
    hole = cyl(p.tab_t + 12, p.bore / 2).translate([0, 0, -6])
    hole += cyl(0.8, p.bore / 2, p.bore / 2 + 0.6).translate([0, 0, p.tab_t - 0.79])   # lead-in at the back
    tab -= hole.translate([cx, dc, 0])
    tab = _tf(tab, tab_tf(p))
    tab -= Manifold.extrude(pocket, 80).translate([0, 0, -80])                      # keep the screen's space clear
    tab = tab.trim_by_plane([0, 0, -1], -p.face_t)                                  # nothing in front of the face
    return body + tab


def to_print(mf, p: P):
    """Front face down on the plate."""
    return _tf(mf, [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, p.face_t]])


def installed(mf, p: P):
    """Build frame -> room frame (X across, Y back, Z up)."""
    c, s = math.cos(math.radians(p.tilt)), math.sin(math.radians(p.tilt))
    return _tf(mf, [[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0]])


def report(p: P, part):
    room = installed(part, p).bounding_box()
    low_screen = -p.screen_t * math.cos(math.radians(p.tilt))
    need = round(low_screen - room[2], 1)
    return {"bend_deg": p.bend, "needs_under_screen_mm": need, "spare_above_shelf_mm": round(p.shelf_gap - need, 1),
            "print_overhang_from_vertical_deg": round(90 - p.bend, 1)}


# ------------------------------------------------------------------ export
def to_trimesh(mf):
    import trimesh
    mesh = mf.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts), process=False)


def export(mf, bed=256.0, name="a1-hygrometer-mount"):
    import trimesh
    OUT.mkdir(exist_ok=True)
    b = mf.bounding_box()
    placed = mf.translate([bed / 2 - (b[0] + b[3]) / 2, bed / 2 - (b[1] + b[4]) / 2, -b[2]])
    tm = to_trimesh(placed)
    tm.export(OUT / f"{name}.stl")
    scene = trimesh.Scene()
    scene.add_geometry(tm, geom_name=name)
    scene.export(OUT / f"{name}.3mf")
    return tm


# ------------------------------------------------------------------ preview
def preview(p: P, part):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    W, H = p.screen_w / 2, p.screen_h
    WHITE, HOUSING, GLASS, DARK, LCD, BLUE = "#f1f1ee", "#d6d6d2", "#17191c", "#1f2937", "#9fb3a0", "#2563eb"
    scr = rrect(-W, W, 0, H, p.screen_r)
    housing = Manifold.extrude(scr, p.screen_t - 0.3).translate([0, 0, -p.screen_t])
    glass = Manifold.extrude(scr.offset(-1.2, JoinType.Round, 2.0, 96), 0.3).translate([0, 0, -0.3])
    lit = Manifold.extrude(rrect(-W + p.bezel, W - p.bezel, p.bezel, H - p.bezel, 0.5), 0.05)
    R, dc = tab_geom(p)
    at = lambda mf: _tf(mf.translate([p.hyg_x, dc, 0]), tab_tf(p))
    hyg = at(cyl(p.hyg_depth, p.hyg_body / 2) + cyl(3, p.hyg_bezel / 2).translate([0, 0, -3]))
    lcd = at(cyl(0.1, p.hyg_bezel / 2 - 8).translate([0, 0, -3.1]))
    I = lambda mf: installed(mf, p)

    def draw(ax, mf, color, alpha=1.0, light=(-0.35, -0.6, 0.72)):
        tm = to_trimesh(mf)
        with np.errstate(all="ignore"):
            d = np.nan_to_num(tm.face_normals @ np.array(light))
        shade = 0.62 + 0.38 * np.clip(d, 0, 1)
        base = np.array(matplotlib.colors.to_rgb(color))
        cols = np.concatenate([shade[:, None] * base[None, :], np.full((len(shade), 1), alpha)], axis=1)
        ax.add_collection3d(Poly3DCollection(tm.vertices[tm.faces], facecolors=cols, edgecolors=cols, linewidths=0.1))

    def fit(ax, mfs, elev, azim, zoom=1.0):
        bb = np.array([m.bounding_box() for m in mfs])
        lo, hi = bb[:, :3].min(0), bb[:, 3:].max(0)
        c, r = (lo + hi) / 2, (hi - lo).max() / 2 / zoom
        ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
        ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=elev, azim=azim); ax.set_axis_off()

    fig = plt.figure(figsize=(18, 6.8), dpi=130)
    scene = [(housing, HOUSING), (glass, GLASS), (lit, BLUE), (part, WHITE), (hyg, DARK), (lcd, LCD)]

    ax = fig.add_subplot(1, 4, 1, projection="3d", computed_zorder=False)
    ax.set_proj_type("ortho")
    for mf, col in scene:
        draw(ax, mf, col, light=(-0.3, 0.3, 0.9))
    fit(ax, [part], 90, -90, 1.15)
    ax.set_title("Straight on at the screen", fontsize=13)

    ax = fig.add_subplot(1, 4, 2, projection="3d", computed_zorder=False)
    for mf, col in scene:
        draw(ax, I(mf), col)
    fit(ax, [I(part)], 30, -65, 1.2)
    ax.set_title("Fitted, as you stand at the printer", fontsize=13)

    ax = fig.add_subplot(1, 4, 3, projection="3d", computed_zorder=False)
    ax.set_proj_type("ortho")
    rep = report(p, part)
    b = I(part).bounding_box()
    shelf = Manifold.cube([150, 150, 1]).translate([-75, b[1] - 20, -p.screen_t * math.cos(math.radians(p.tilt)) - p.shelf_gap - 1])
    for mf, col in [(shelf, "#9ca3af")] + [(I(m), c) for m, c in scene[:1]] + [(I(part), "#f97316"), (I(hyg), DARK)]:
        draw(ax, mf, col, light=(0.9, -0.2, 0.3))
    fit(ax, [I(part), I(housing)], 0, 0, 1.1)
    ax.set_title(f"From the side (front on the left)\n{rep['spare_above_shelf_mm']:.0f} mm spare above the shelf (58 mm gap)", fontsize=13)

    ax = fig.add_subplot(1, 4, 4, projection="3d", computed_zorder=False)
    pr = to_print(part, p)
    b = pr.bounding_box()
    draw(ax, Manifold.cube([b[3] - b[0] + 30, b[4] - b[1] + 30, 0.4]).translate([b[0] - 15, b[1] - 15, -0.4]), "#9ca3af", 0.6)
    draw(ax, pr, "#f97316")
    fit(ax, [pr], 28, -60, 1.15)
    ax.set_title("As printed: face down, no supports", fontsize=13)

    fig.suptitle("A1 hygrometer mount: screen frame with hygrometer tab "
                 "(all key sizes measured; first print is the fit test)", fontsize=14)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(OUT / "preview.png", facecolor="white")


if __name__ == "__main__":
    p = P()
    part = mount(p)
    assert part.status() == m3.Error.NoError and not part.is_empty()
    assert len(part.decompose()) == 1, "part is in more than one piece"
    pr = to_print(part, p)
    tm = export(pr)
    # fit-test ring: same pocket as the real frame, but thin walls and face so it prints fast
    import dataclasses
    tp = dataclasses.replace(p, wall=1.2, face_t=0.8, skirt_d=4.0)
    test = to_print(mount(tp, frame_only=True), tp)
    tt = export(test, name="test-screen-frame")
    tb = test.bounding_box()
    print("test frame on bed (mm):", [round(tb[i + 3] - tb[i], 1) for i in range(3)],
          " volume cm3:", round(test.volume() / 1000, 1), " watertight:", tt.is_watertight, " pieces:", len(test.decompose()))
    b = pr.bounding_box()
    print("size on bed (mm):", [round(b[i + 3] - b[i], 1) for i in range(3)], " min z:", round(b[2], 3))
    print("volume cm3:", round(part.volume() / 1000, 1), " watertight:", tm.is_watertight)
    print(report(p, part))
    R, dc = tab_geom(p)
    body = _tf(cyl(p.hyg_depth + 1, p.hyg_body / 2 + 0.5).translate([p.hyg_x, dc, 0]), tab_tf(p))
    scr = Manifold.extrude(rrect(-p.screen_w / 2, p.screen_w / 2, 0, p.screen_h, p.screen_r), p.screen_t + 30).translate([0, 0, -p.screen_t - 30])
    print("hygrometer body vs screen (and 30 mm behind it) overlap mm3:", round((body ^ scr).volume(), 2))
    preview(p, part)

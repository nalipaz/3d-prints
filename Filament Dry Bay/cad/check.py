"""Fit checks and preview renders for the dry bay model.

Run:  .venv/bin/python cad/check.py
"""
from pathlib import Path
import math
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drybay import (base, P, sleeve, door, gasket, swing, box, cyl_x, cyl_y, size, open_surface_drop,
                    arm, wedge, wedge_lid, yoke_at)

p = P()
ring = sleeve(p, 40.0)
d = door(p)
g = gasket(p)


def overlap(a, b):
    return (a ^ b).volume()


print("closed: door/sleeve overlap  %.3f mm3" % overlap(d, ring))
print("closed: gasket/door overlap  %.3f mm3 (gasket sits in the groove, expect 0)" % overlap(g, d))
squeezed = overlap(g, ring)
print("closed: gasket fin pressed into sealing face  %.1f mm3 (must be > 0 all round)" % squeezed)

# fin contact all the way round: sample the gasket ring in 24 windows
gap_free = 0
for i in range(24):
    a = 2 * math.pi * i / 24
    cx, cz = 60 * math.cos(a), p.inner_h / 2 + 130 * math.sin(a)
    win = box(cx - 25, cx + 25, -5, 5, cz - 25, cz + 25)
    gw = g ^ win
    if gw.volume() > 0 and overlap(gw, ring) == 0:
        gap_free += 1
print("gasket windows with no contact: %d" % gap_free)

# swing the door open and find where it first touches the sleeve
stop = None
for tenth in range(0, 1200):
    ang = tenth / 10
    v = overlap(swing(d, p, ang), ring)
    if v > 0.05:
        stop = ang
        break
print("door swings freely to %.1f degrees, then meets the heel stop under the hinge" % (stop if stop is not None else float("nan")))
heel_stop = stop
stop = min(stop, p.open_stop_deg)      # the wedge meets its stop bumps first; the heel stop is the backup
print("the wedge meets its stop bumps at %.1f degrees: that is where the open door rests" % stop)

if stop:
    opened = swing(d, p, stop)
    bb = opened.bounding_box()
    print("open door reaches %.0f mm in front of the mouth" % -bb[1])
    # height of the rolling surface (door inner face) just outside the hinge and at the far end
    for y in (-20.0, -60.0, -190.0):
        probe = opened ^ box(-5, 5, y - 0.5, y + 0.5, -60, 60)
        print("  rolling surface at Y=%.0f: Z=%.1f" % (y, probe.bounding_box()[5]))
    ramp_top = (opened ^ box(-30, 30, -20, -8, -60, 60)).bounding_box()[5]
    print("  top of ramp next to the sill: Z=%.1f (bay floor is 0)" % ramp_top)

# spool clearance with the door closed
R = p.spool_d_max / 2
spool = cyl_x(p.spool_d_max, -35, 35, R + 0.5, R)
# the hygrometer, its collar and the two centre rails stand proud inside the door, between the
# spool's flanges, so test them against a spool with real flanges and a full winding
def real_spool(yc, zc, w=67.0, recess=None):
    fl = cyl_x(p.spool_d_max, -w / 2, -w / 2 + p.spool_flange_t, yc, zc) + \
         cyl_x(p.spool_d_max, w / 2 - p.spool_flange_t, w / 2, yc, zc)
    return fl + cyl_x(p.spool_d_max - 2 * (p.spool_recess if recess is None else recess), -w / 2, w / 2, yc, zc)
yo_ = -p.door_gap - p.door_t
yp_ = -p.door_gap - p.panel_drop           # the panel the spool rolls on when the door is open
hyg = cyl_y(p.hygro_bore, yo_, yo_ + p.hygro_body, 0, p.hygro_z)
d_plain = d - box(-p.hygro_bore / 2 - 3, p.hygro_bore / 2 + 3, yp_ + 0.01, 50,
                  10.0, p.hygro_z + 26)
print("closed: solid spool vs door without the collar and rails  %.3f mm3" % overlap(spool, d_plain))
need = next(r for r in np.arange(0.0, 12.5, 0.5) if overlap(real_spool(R + 0.5, R, recess=float(r)), d + hyg) == 0)
print("closed: the rails and hygrometer clear any spool whose filament sits %.1f mm or more below the rims" % need)
print("closed: flanged full spool vs door + hygrometer  %.3f mm3" % overlap(real_spool(R + 0.5, R), d + hyg))
worst = 0.0
for xo in (-3.4, 0.0, 3.4):                       # spool anywhere between the door's pivot tabs
    # rolling along the open door, flanges on its panel, until the handle block stops it
    z_stop = p.pull_z0 - math.sqrt(R ** 2 - (R - p.stop_h) ** 2)
    for zc in list(np.arange(20.0, z_stop, 4.0)) + [z_stop - 0.05]:
        rs = real_spool(yp_ + R, float(zc)).translate([xo, 0, 0])
        worst = max(worst, overlap(rs, hyg + (d ^ box(-38.5, 38.5, yp_ + 0.01, 50,
                                                      p.ramp_len, min(p.hygro_z + 26, p.pull_z0 - 0.01)))))
print("rolling over the open door: worst spool vs hygrometer/collar/rails overlap  %.3f mm3" % worst)
import math as _m
_rw = R - p.spool_recess
_zs = [p.hygro_z + k * p.hygro_bore / 2 for k in (-1, 0, 1)]
print("closed: filament to hygrometer gap at its bottom/middle/top: " + ", ".join(
    "%.1f" % (R + 0.5 - _m.sqrt(_rw ** 2 - (z - R) ** 2) - (yo_ + p.hygro_body)) for z in _zs))
_h = p.stop_h
_zc = p.pull_z0 - _m.sqrt(R ** 2 - (R - _h) ** 2)
print("open: a spool resting against the handle touches the door at Z=%.0f; hygrometer spans Z=%.0f to %.0f"
      % (_zc, _zs[0], _zs[2]))
print("open: filament to hygrometer gap at its bottom/middle/top: " + ", ".join(
    "%.1f" % (R - _m.sqrt(_rw ** 2 - (z - _zc) ** 2) - (yo_ + p.hygro_body - yp_)) for z in _zs))
print("hygrometer stands %.1f mm above the door panel; a full spool's filament is %.1f mm off it"
      % (yo_ + p.hygro_body - yp_, p.spool_recess))
print("derived: hinge axis Y=%.1f Z=%.1f, open drop %.1f, row pitch %.1f, column pitch %.1f"
      % (p.hinge_y, p.hinge_z, open_surface_drop(p), p.pitch_z, p.pitch_x))



# ---------------------------------------------------------------- full bay with the yoke
full = sleeve(p)
wd, lid = wedge(p), wedge_lid(p)
print("\nfull sleeve: door/sleeve overlap closed %.3f" % overlap(d, full))
# magnets inside the bay: the door lands on the roof tabs, and a spool rolls under them
from drybay import mag_tabs, mag_z
tabs = mag_tabs(p)[0] + mag_tabs(p)[1]
print("magnet tabs: closed door vs sleeve %.3f; door pushed 0.2 mm further in collides %.3f (> 0 = the tabs stop it); "
      "magnet faces %.2f mm apart" % (overlap(d, full), overlap(d.translate([0, 0.2, 0]), full),
                                      (p.mag_y + p.mag_hair - p.mag_proud) - (p.mag_y - p.mag_depth + p.mag_t)))
for w_ in (50.0, 55.0, 60.0, 67.0, 72.0):
    side = max(0.0, p.arm_x0 - w_ / 2)                 # as far to one side as the yoke arms let it go
    worst = max(overlap(real_spool(float(yc_), R, w=w_).translate([xo, 0, 0]), tabs)
                for yc_ in np.arange(-60.0, R + 1.0, 4.0) for xo in (0.0, side))
    inner = w_ / 2 - p.spool_flange_t - side
    print("spool %.0f mm wide rolling in under the magnet tabs, centred and %.1f mm to one side: %.3f mm3 "
          "(nearer flange's inner face at %.1f mm, tab edge at %.1f)" % (w_, side, worst, inner, p.mag_x + p.mag_tab_w / 2))
print("magnet tabs hang %.1f mm; a full spool's filament is %.1f mm below the roof"
      % (p.mag_tab_h, p.inner_h - (p.spool_d_max - p.spool_recess)))
print("closed: 203 mm spool vs wedge %.3f, vs door %.3f" % (overlap(spool, wd + lid), overlap(real_spool(R + 0.5, R), d)))


# ---- roof bin: the second desiccant container on its ledges under the roof
from drybay import roof_bin, bin_profile, bin_lid, _tf
rbody, rlid = roof_bin(p), bin_lid(p)
print("roof bin lid seated: overlap with the bin %.4f mm3; lifted straight up 0.4 mm it collides %.2f mm3 (> 0 means the catches hold)"
      % (overlap(rbody, rlid), overlap(rbody, rlid.translate([0, 0, 0.4]))))
rbin = rbody + rlid
print("roof bin seated: overlap with the sleeve %.4f mm3, with the wedge and lid %.4f" % (overlap(rbin, full), overlap(rbin, wd + lid)))
# spools of every size, as far back as the wedge lets them go, and the largest against the door
worst_b, gap_min = 0.0, 1e9
(_, _), kb = bin_profile(p)[0][:2], bin_profile(p)[1]
from drybay import wedge_profile
kw = wedge_profile(p)[1]
for dia in (160, 180, 195, 200, 203):
    r = dia / 2
    for yc_ in (-p.door_gap + r, kw + r - _m.sqrt(2) * r):       # against the door, against the wedge's face
        worst_b = max(worst_b, overlap(cyl_x(dia, -34, 34, yc_, r), rbin))
        gap_min = min(gap_min, (kb - yc_ - r) / _m.sqrt(2) - r)
print("roof bin vs spools of 160 to 203 mm, against the door and against the wedge: worst overlap %.3f mm3, "
      "smallest gap to its sloped face %.1f mm" % (worst_b, gap_min))
# sliding it in along the ledges: it rides 0.5 mm high over the detents until it drops in at home
worst_in = max(overlap(rbin.translate([0, -dy, p.bin_detent + 0.05 if dy > 0.6 else 0.0]), full) for dy in
               [0.0] + [0.7 + i * 2.0 for i in range(40)])
print("roof bin sliding in from 80 mm out, lifted over the detents: worst overlap %.4f mm3" % worst_in)
print("roof bin pulled 1 mm forward without lifting: collides %.2f mm3 (> 0 means the detents hold it)"
      % overlap(rbin.translate([0, -1.0, 0]), full))
bb_ = rbin.bounding_box()
print("roof bin with its lid spans Y %.1f to %.1f, Z %.1f to %.1f; the lid is %.1f mm under the roof"
      % (bb_[1], bb_[4], bb_[2], bb_[5], p.inner_h - bb_[5]))


def yoke(deg):
    a, b, shift = yoke_at(p, deg)
    arms = arm(p, a, b, 1) + arm(p, a, b, -1)
    return arms, (wd + lid).translate([0, shift, 0]), shift


worst = {}
worst_biased = 0.0
end = stop - 0.1
steps = [end * i / 60 for i in range(61)]
min_sill = 1e9
for ang in steps:
    dr = swing(d, p, ang)
    arms, w_now, shift = yoke(ang)
    for name, v in (("arm/sleeve", overlap(arms, full)), ("arm/door", overlap(arms, dr)),
                    ("arm/wedge", overlap(arms, w_now)), ("wedge/sleeve", overlap(w_now, full)),
                    ("wedge/door", overlap(w_now, dr)), ("door/sleeve", overlap(dr, full)),
                    ("bin/arm", overlap(rbin, arms)), ("bin/wedge", overlap(rbin, w_now)), ("bin/door", overlap(rbin, dr))):
        worst[name] = max(worst.get(name, 0), v)
    if ang >= 2.0:   # with a snug pin the door sits hinge_bias deeper at the hinge
        worst_biased = max(worst_biased, overlap(dr.translate([0, p.hinge_bias, 0]), full))
print("door swinging on the sleeve's pin axis (%.1f mm deeper), 2 degrees to open: worst door/sleeve overlap %.3f mm3"
      % (p.hinge_bias, worst_biased))
for extra in (0.3, 1.0):
    _, w_past, _ = yoke(p.open_stop_deg + extra)
    print("door pushed %.1f degrees past the wedge stop: wedge collides with the bumps %.2f mm3 (> 0 means it is stopped)"
          % (extra, overlap(w_past, full)))
print("yoke swing 0 to %.1f degrees, worst overlaps (mm3):" % end, {k: round(v, 3) for k, v in worst.items()})
# the spool between wedge and door: the wedge must never push it into the door. While its centre is
# still behind the sill it stands on the floor; test it there, pressed against the wedge.
def spool200(yc, zc, w=67.0):
    t = p.spool_flange_t
    return (cyl_x(200.0, -w / 2, -w / 2 + t, yc, zc) + cyl_x(200.0, w / 2 - t, w / 2, yc, zc)
            + cyl_x(200.0 - 2 * p.spool_recess, -w / 2, w / 2, yc, zc))
home = next(float(y) for y in np.arange(112.0, 95.0, -0.25)
            if overlap(spool200(float(y), 100.0), wd + lid) == 0)     # rearmost centre, wedge home
worst_lift, worst_at = 0.0, 0.0
for ang in np.arange(0.0, end + 0.01, 2.5):
    ang = float(min(ang, end))
    yc = home + yoke(ang)[2]
    z0 = 100.0 if yc >= 0 else math.sqrt(100.0 ** 2 - yc ** 2)     # on the floor, or rocking over the sill
    dr = swing(d, p, ang)
    up = next((float(u) for u in np.arange(0.0, 8.0, 0.25) if overlap(spool200(yc, z0 + float(u)), dr) == 0), 99.0)
    if up > worst_lift:
        worst_lift, worst_at = up, ang
print("opening with a 200 mm spool pressed against the wedge: the door lifts it at most %.2f mm (at %.0f degrees); "
      "0 = the wedge never pushes it into the door, 99 = jammed" % (worst_lift, worst_at))
a0, b0, s0 = yoke_at(p, 0)
a1, b1, s1 = yoke_at(p, end)
print("wedge travel %.1f mm; wedge pin moves from Y=%.1f to Y=%.1f; door pin open at Y=%.1f Z=%.1f"
      % (-s1, b0[0], b1[0], a1[0], a1[1]))
R0 = 100.0
print("a 200 mm spool is pushed until its centre is at Y=%.0f (negative = out past the sill)"
      % (-p.door_gap + R0 + s1 + 2 * p.wedge_spool_clear))

# stacking: one bay below, one to the left, one to the right
unit = full + d
below = unit.translate([0, 0, -p.pitch_z])
left = unit.translate([-p.pitch_x, 0, 0])
right = unit.translate([p.pitch_x, 0, 0])
print("stacked: overlap with bay below %.3f, left %.3f, right %.3f"
      % (overlap(unit, below), overlap(unit, left), overlap(unit, right)))
w2 = 0
for ang in range(0, 92, 2):
    dr = swing(d, p, min(ang, end))
    w2 = max(w2, overlap(dr, below), overlap(dr.translate([0, 0, -p.pitch_z]), unit),
             overlap(dr, left), overlap(dr, right))
print("stacked: worst door-swing overlap with neighbours %.3f" % w2)
# fitting a bay: set it down lock_slide behind its place, beside its left neighbour and onto the
# bay below, then push it forward until the bump snaps into the foot
S = p.lock_slide
w3 = max(overlap(unit.translate([0, S, h]), below + left) for h in (0.0, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 10.0, 15.0))
print("setting down %.0f mm back: worst overlap on the way down %.3f" % (S, w3))
slide = [(sy, overlap(unit.translate([0, sy, 0]), below + left)) for sy in np.arange(S, 5.99, -1.0)]
print("sliding forward from %.0f to 6 mm: worst overlap %.3f" % (S, max(v for _, v in slide)))
snap = max(overlap(unit.translate([0, sy, 0]), below + left) for sy in np.arange(5.75, 0.2, -0.25))
print("last 6 mm: bump passes the ridge, overlap up to %.2f mm3 (this is the snap; ridge and bump are %.1f mm high, lugs have %.1f mm play)"
      % (snap, p.bump_h, p.lock_play))
print("locked: lifting a bay 1 mm off the one below collides %.2f mm3 (> 0 means it is held down)"
      % overlap(unit.translate([0, 0, 1.0]), below))
print("locked: pushing a bay 1 mm further forward collides %.2f mm3 (> 0 means it is stopped)"
      % overlap(unit.translate([0, -1.0, 0]), below))

# bottom row on a base
for nm, bs in (("free-standing base", base(p, p.base_reach)), ("fixed base", base(p))):
    wb = max(overlap(swing(d, p, min(a, end)), bs) for a in range(0, 92, 2))
    wfit = max([overlap(unit.translate([0, S, h]), bs) for h in (0.0, 1.0, 3.0, 6.0)] +
             [overlap(unit.translate([0, sy, 0]), bs) for sy in np.arange(S, 5.99, -1.0)])
    print("%s: seated overlap %.3f, door swing %.3f, fitting path %.3f, lift 1 mm collides %.2f"
          % (nm, overlap(unit, bs), wb, wfit, overlap(unit.translate([0, 0, 1.0]), bs)))

# on a Skadis board
from drybay import base_skadis, skadis_clip, skadis_board, sk_geom
sk = base_skadis(p)
wb = max(overlap(swing(d, p, min(a, end)), sk) for a in range(0, 92, 2))
wfit = max([overlap(unit.translate([0, S, h]), sk) for h in (0.0, 1.0, 3.0, 6.0, 10.0, 20.0)] +
           [overlap(unit.translate([0, sy, 0]), sk) for sy in np.arange(S, 5.99, -1.0)])
print("Skadis base: seated overlap %.3f, door swing %.3f, fitting path %.3f, lift 1 mm collides %.2f"
      % (overlap(unit, sk), wb, wfit, overlap(unit.translate([0, 0, 1.0]), sk)))
# the base is two pieces: the shelf's tongues go into the back plate's pockets and slide down into tapered slots
from drybay import skadis_shelf, skadis_back, sk_joint, to_print_sleeve
from manifold3d import JoinType
sk_sh, sk_bk = skadis_shelf(p), skadis_back(p)
_z0, _zb, _ztop, _ze = sk_joint(p)
_H = _ztop - _zb
_path = [overlap(sk_sh.translate([0, 0, float(h)]), sk_bk) for h in np.arange(0.0, _H + 1.01, 0.5)] + \
        [overlap(sk_sh.translate([0, -float(y), _H + 1.0]), sk_bk) for y in np.arange(0.0, 8.01, 0.5)]
print("Skadis base joint: at home overlap %.3f, assembly path (in 8 mm, down %.1f mm) worst %.3f; at home the shelf pulled 1 mm forward collides %.1f, "
      "1 mm sideways %.1f, 0.5 mm further down %.1f; pulled forward half way up %.1f"
      % (overlap(sk_sh, sk_bk), _H + 1.0, max(_path), overlap(sk_sh.translate([0, -1.0, 0]), sk_bk), overlap(sk_sh.translate([1.0, 0, 0]), sk_bk),
         overlap(sk_sh.translate([0, 0, -0.5]), sk_bk), overlap(sk_sh.translate([0, -1.0, _H / 2]), sk_bk)))
from drybay import skadis_key
sk_key = skadis_key(p)
_up = p.sk_key_short - 0.1
_both = sk_bk + sk_sh
print("  key %s mm, tapered: wedged %.1f mm below the plate's face, overlap with plate and shelf %.3f; 2 mm short of that %.3f; driven 0.5 mm deeper collides %.1f; "
      "0.1 mm of error each side moves where it wedges by %.2f mm, room behind it %.2f mm"
      % (size(sk_key), p.sk_key_sink, overlap(sk_key, _both), overlap(skadis_key(p, -2.0), _both), overlap(skadis_key(p, 0.5), _both),
         0.1 * p.sk_key_t / p.sk_key_taper, p.sk_key_pocket - p.sk_key_sink - p.sk_key_t))
print("  key and shelf: it still goes in with the shelf %.1f mm short of home (key at the top of the pocket) %.3f; with the key in, the shelf lifted %.1f mm collides %.1f"
      % (_up, overlap(sk_key.translate([0, 0, _up]), sk_sh.translate([0, 0, _up])), p.sk_key_short + 1.0,
         overlap(sk_key.translate([0, 0, p.sk_key_short]), sk_sh.translate([0, 0, p.sk_key_short + 1.0]))))
print("  taper: %.2f mm of room on each face with 10 mm still to go, %.2f with 2 mm to go, %.2f at home"
      % (p.sk_j_fit + p.sk_j_taper * 10.0 / (_ztop - _z0), p.sk_j_fit + p.sk_j_taper * 2.0 / (_ztop - _z0), p.sk_j_fit))


def overhang_reach(m, lh=0.2, tol=0.25):
    """Longest stretch of new material in any layer that lies more than `tol` outside the layer below, part as printed."""
    bb = m.bounding_box()
    m = m.translate([0, 0, -bb[2]])
    worst, z, prev = 0.0, lh * 1.5, m.slice(lh * 0.5)
    while z < bb[5] - bb[2]:
        cs = m.slice(z)
        un = cs - prev.offset(tol, JoinType.Round)
        if un.area() > 0.005:
            worst = max(worst, max(max(b[2] - b[0], b[3] - b[1]) for b in (c.bounds() for c in un.decompose())))
        prev = cs
        z += lh
    return worst


def _bend_i(m, y):
    """Second moment of area of a part's cross-section at Y = y, about its own horizontal axis (mm4)."""
    cs = m.rotate([-90.0, 0.0, 0.0]).slice(-y)          # (x, y, z) -> (x, z, -y)
    A = C = I = 0.0
    for poly in cs.to_polygons():
        q = np.array(poly); x, z = q[:, 0], q[:, 1]; x1, z1 = np.roll(x, -1), np.roll(z, -1); c = x * z1 - x1 * z
        A += c.sum() / 2; C += ((z + z1) * c).sum() / 6; I += ((z * z + z * z1 + z1 * z1) * c).sum() / 12
    return abs(I - C * C / A)
_bw = p.foot_x[0] - p.channel_clear - p.channel_t
_tw = (2 * _bw - (p.sk_core_n + 1) * p.sk_core_wall) / p.sk_core_n
print("  shelf's hollow box: %.1f mm wide, %.1f tall, %d tunnels %.1f wide with %.2f mm walls and %.1f mm skins, top skin bridges %.1f mm; "
      "bending stiffness of the section (mm4) at Y 10: %.0f, 30: %.0f, 60: %.0f, 100: %.0f, 190: %.0f"
      % (2 * _bw, sk_joint(p)[2] - sk_joint(p)[0], p.sk_core_n, _tw, p.sk_core_wall, p.sk_core_skin, _tw - 2 * p.sk_core_chamfer,
         *[_bend_i(sk_sh, y) for y in (10.0, 30.0, 60.0, 100.0, 190.0)]))
_bk_print = to_print_sleeve(sk_bk, sk_geom(p)[2])
print("  as printed: shelf %s mm, longest unsupported start %.1f mm; back plate %s mm, longest %.1f mm"
      % (size(sk_sh), overhang_reach(sk_sh), size(_bk_print), overhang_reach(_bk_print)))
# the same base screwed to a wall: four flat-head screws, two each side, heads below the plate's face
from drybay import sk_screw_z, sk_front_y, cyl_y
_top, _yb0, _yb1, _zt = sk_geom(p)
_sxy = [(sx * p.sk_screw_x, z) for z in sk_screw_z(p) for sx in (-1, 1)]
heads = [cyl_y(8.5, sk_front_y(p, z + p.sk_screw_head / 2) + p.sk_screw_sink, _yb1 + 30.0, x, z) for x, z in _sxy]
shanks = [cyl_y(4.2, _yb0, _yb1 + 30.0, x, z) for x, z in _sxy]
hfit = max(max(overlap(unit.translate([0, S, h]), hd) for h in (0.0, 1.0, 3.0, 6.0, 10.0, 20.0)) for hd in heads)
print("Skadis base on a wall: four screw holes, %.0f mm either side of centre at Z %.1f and %.1f (%.0f mm apart), 8.5 mm heads against the bay as it is fitted %.3f, "
      "shanks against the base %.3f, plastic under the heads %.1f and %.1f mm, clips in all five sockets against the holes %.3f"
      % (p.sk_screw_x, *sk_screw_z(p), sk_screw_z(p)[1] - sk_screw_z(p)[0], hfit, max(overlap(sh, sk) for sh in shanks),
         *[_yb1 - (sk_front_y(p, z + p.sk_screw_head / 2) + p.sk_screw_sink + (p.sk_screw_head - p.sk_screw_d) / 2) for z in sk_screw_z(p)],
         max(overlap(skadis_clip(p, x, grip=False), hd) for x in p.sk_x for hd in heads)))
# swatch tray: on a bay's roof, and on its own base on a Skadis board, with and without its lid
from drybay import swatch_tray, swatch_base, swatch_lid, swatch_clip, swatch_board, sw_geom, sw_slots, swb_geom, union
import trimesh
from manifold3d import Manifold, Mesh
tray, tbase, tlid = swatch_tray(p), swatch_base(p), swatch_lid(p)
_R, _sy0, _syb, _shw = sw_geom(p)
tl = tray + tlid
for _nm, _tgt in (("a roof", full), ("its base", tbase)):
    tfit = max([overlap(tl.translate([0, S, h]), _tgt) for h in (0.0, 1.0, 3.0, 6.0, 10.0, 30.0)] +
               [overlap(tl.translate([0, sy, 0]), _tgt) for sy in np.arange(S, 5.99, -1.0)])
    print("swatch tray with its lid on %s: locked overlap %.3f, fitting path %.3f, lift 1 mm collides %.2f, "
          "1 mm further forward %.2f, 1 mm back (the snap) %.2f"
          % (_nm, overlap(tl, _tgt), tfit, overlap(tray.translate([0, 0, 1.0]), _tgt),
             overlap(tray.translate([0, -1.0, 0]), _tgt), overlap(tray.translate([0, 1.0, 0]), _tgt)))
print("swatch tray: %d slots; trays with lids on neighbouring roofs 100 mm apart %.3f; bases side by side 100 mm apart %.3f"
      % (len(sw_slots(p)) - 1, overlap(tl, tl.translate([p.pitch_x, 0, 0])), overlap(tbase, tbase.translate([100.0, 0, 0]))))
_tm = trimesh.load(Path(__file__).resolve().parent.parent / "out" / "bay" / "filament-sample-plate.stl", process=True)
_pl = Manifold(Mesh(vert_properties=np.asarray(_tm.vertices, dtype=np.float32), tri_verts=np.asarray(_tm.faces, dtype=np.uint32)))
_pb = _pl.bounding_box()
# a plate standing in slot i: lettering to the front, lower edge on the floor
_stand = _tf(_pl, [[1, 0, 0, -(_pb[0] + _pb[3]) / 2], [0, 0, -1, _pb[5]], [0, 1, 0, -_pb[1]]])
def plate_in(i):
    return _stand.translate([0, sw_slots(p)[i] + p.sw_rib + (p.sw_pitch - p.sw_rib - (_pb[5] - _pb[2])) / 2, _R + p.sw_floor])
_ends = (0, (len(sw_slots(p)) - 1) // 2, len(sw_slots(p)) - 2)
assert abs((_pb[4] - _pb[1]) - p.sw_plate_h) < 0.3, "sw_plate_h no longer matches the sample plate"
print("swatch tray: a sample plate %.1f x %.1f x %.1f in the first, middle and last slot overlaps the tray %.3f and the lid %.3f; "
      "it stands %.1f mm above the walls; slot %.1f mm for a %.1f mm plate; ribs leave %.1f mm between them for a %.1f mm wide plate"
      % (_pb[3] - _pb[0], _pb[4] - _pb[1], _pb[5] - _pb[2], max(overlap(plate_in(i), tray) for i in _ends),
         max(overlap(plate_in(i), tlid) for i in _ends), (_pb[4] - _pb[1]) - p.sw_wall_h, p.sw_pitch - p.sw_rib, _pb[5] - _pb[2],
         2 * (30.0 + p.sw_side - p.sw_rib_in), _pb[3] - _pb[0]))
print("swatch lid: closed overlap %.3f; snap ridges stand %.1f mm into the wall line over %.0f mm each side; "
      "interference lifting it 1, 2, 4, 6 mm: %s"
      % (overlap(tlid, tray), p.sw_lid_catch - p.sw_lid_gap, p.sw_lid_catch_len,
         ", ".join("%.1f" % overlap(tlid.translate([0, 0, h]), tray) for h in (1.0, 2.0, 4.0, 6.0))))
# swatch housing: the tray is its drawer; it locks onto a roof or a base, and a bay stacks on it
from drybay import swatch_housing, swh_geom
hous = swatch_housing(p)
_half, _zb, _zi, _zt, _shift = swh_geom(p)
tl_in = tl.translate([0, _shift, _zi - _R])
print("swatch housing %s mm: tray with lid home %.3f, tray alone %.3f; pulled out 1, 3, 10, 60, 120, 200 mm: %s (the tray rides over the floor bumps until its pocket has passed them); "
      "pushed 1 mm further in (the snap) %.2f; room behind the lid %.1f mm, above it %.1f mm, beside the lugs %.1f mm"
      % (size(hous), overlap(tl_in, hous), overlap(tray.translate([0, _shift, _zi - _R]), hous),
         ", ".join("%.1f" % overlap(tl_in.translate([0, -q, 0]), hous) for q in (1.0, 3.0, 10.0, 60.0, 120.0, 200.0)),
         overlap(tl_in.translate([0, 1.0, 0]), hous), (p.inner_d + p.back - p.swh_wall) - (_syb + _shift + p.sw_lid_gap + p.sw_lid_t),
         p.swh_head, p.swh_side))
_dzb = _R + p.wall + p.foot_h
for _nm, _tgt in (("a roof", full), ("the fixed base", base(p).translate([0, 0, _dzb])),
                  ("the free-standing base", base(p, p.base_reach).translate([0, 0, _dzb])),
                  ("the Skadis base", base_skadis(p).translate([0, 0, _dzb])), ("another housing", hous.translate([0, 0, _R - _zt]))):
    hfit2 = max([overlap(hous.translate([0, S, h]), _tgt) for h in (0.0, 1.0, 3.0, 6.0, 10.0, 30.0)] +
                [overlap(hous.translate([0, sy, 0]), _tgt) for sy in np.arange(S, 5.99, -1.0)])
    print("swatch housing on %s: locked overlap %.3f, fitting path %.3f, lift 1 mm collides %.2f, 1 mm further forward %.2f"
          % (_nm, overlap(hous, _tgt), hfit2, overlap(hous.translate([0, 0, 1.0]), _tgt), overlap(hous.translate([0, -1.0, 0]), _tgt)))
print("swatch housings side by side 100 mm apart %.3f; a housing beside a bay, left and right %.3f %.3f"
      % (overlap(hous, hous.translate([p.pitch_x, 0, 0])), overlap(hous, full.translate([p.pitch_x, 0, 0])), overlap(hous, full.translate([-p.pitch_x, 0, 0]))))
_dz = _zt + p.wall + p.foot_h
unit_up = unit.translate([0, 0, _dz])
ufit = max([overlap(unit_up.translate([0, S, h]), hous) for h in (0.0, 1.0, 3.0, 6.0, 10.0, 20.0)] +
           [overlap(unit_up.translate([0, sy, 0]), hous) for sy in np.arange(S, 5.99, -1.0)])
print("a bay on the swatch housing: seated overlap %.3f, fitting path %.3f, lift 1 mm collides %.2f, 1 mm further forward %.2f; "
      "its door swinging against the housing %.3f and against the tray pulled out 60 and 200 mm %.3f; a bay then stands %.1f mm higher"
      % (overlap(unit_up, hous), ufit, overlap(unit_up.translate([0, 0, 1.0]), hous), overlap(unit_up.translate([0, -1.0, 0]), hous),
         max(overlap(swing(d, p, min(a, end)).translate([0, 0, _dz]), hous) for a in range(0, 92, 2)),
         max(overlap(swing(d, p, min(a, end)).translate([0, 0, _dz]), tl_in.translate([0, -q, 0])) for a in range(0, 92, 2) for q in (60.0, 200.0)),
         _zt - _R))
for pat, xs in ((1, (-20.0, 20.0)), (0, (-40.0, 0.0, 40.0))):
    tclips = union([swatch_clip(p, x) for x in xs])
    tb = swatch_board(p, pat)
    print("swatch base on a Skadis row with slots at %s mm: base on board %.3f, clips in board %.3f, clips in base %.3f, "
          "clip heads against the tray and lid as they are set down %.3f, offering up %.3f, pulled 1 mm off collides %.2f, 1 mm lower collides %.2f"
          % ("/".join("%+.0f" % x for x in xs), overlap(tbase, tb), overlap(tclips, tb), overlap(tclips, tbase),
             overlap(tclips, tl.translate([0, S, 0])), overlap((tbase + tclips).translate([0, 0, p.sk_tab + 1.0]), tb),
             overlap(tclips.translate([0, -1.0, 0]), tb), overlap(tclips.translate([0, 0, -1.0]), tb)))
lift = p.sk_tab + 1.0
for pat, xs in ((0, (-40.0, 0.0, 40.0)), (1, (-20.0, 20.0))):
    clips = sum((skadis_clip(p, x, grip=False) for x in xs[1:]), skadis_clip(p, xs[0], grip=False))
    board = skadis_board(p, pat)
    hung = sk + clips
    path = max(overlap(hung.translate([0, -dy, lift]), board) for dy in (14.0, 10.0, 6.0, 3.0, 1.0, 0.0))
    drop = max(overlap(hung.translate([0, 0, h]), board) for h in np.arange(lift, -0.01, -1.0))
    print("Skadis board, slots at %s mm: hung overlap %.3f, clips in sockets %.3f, offering up %.3f, lowering %.3f, "
          "pulled 1 mm off the board collides %.2f, 1 mm lower collides %.2f"
          % ("/".join("%+.0f" % x for x in xs), overlap(hung, board), overlap(sk, clips), path, drop,
             overlap(hung.translate([0, -1.0, 0]), board), overlap(hung.translate([0, 0, -1.0]), board)))
_g = skadis_clip(p, 0.0)
_sock = p.sk_clip_w + 2 * p.sk_fit
_yf = _yb1 - p.sk_t1
_home = p.sk_t1 * (1 - p.sk_fit * 2 / p.sk_grip)          # how far in the ramp first fills the socket
print("Skadis clip grip: stem %.2f mm wide at the tab and %.2f at the head in a %.2f mm socket, touches with %.1f mm still to go, "
      "%.2f mm tight at home (overlap %.2f mm3), ramp ends at the plate's rear face (past it %.3f)"
      % (p.sk_clip_w, p.sk_clip_w + p.sk_grip, _sock, p.sk_t1 - _home, p.sk_clip_w + p.sk_grip - _sock, overlap(_g, sk),
         (_g ^ box(-10, 10, _yb1 + 0.01, _yb1 + 5.4, -200, 200) ^ box(p.sk_clip_w / 2 + 0.001, 10, 0, 400, -200, 200)).volume()))
skunit = unit + sk
print("Skadis neighbours 100 mm apart: left %.3f, right %.3f; rows %.0f mm apart: bay above %.3f, bay below %.3f"
      % (overlap(skunit, skunit.translate([-p.pitch_x, 0, 0])), overlap(skunit, skunit.translate([p.pitch_x, 0, 0])),
         p.sk_row, overlap(skunit, skunit.translate([0, 0, p.sk_row])), overlap(skunit, skunit.translate([0, 0, -p.sk_row]))))
w4 = max(max(overlap(swing(d, p, min(a, end)), skunit.translate([0, 0, -p.sk_row])),
             overlap(swing(d, p, min(a, end)).translate([0, 0, -p.sk_row]), skunit)) for a in range(0, 92, 2))
left_sk = skunit.translate([-p.pitch_x, 0, 0])
w5 = max([overlap(unit.translate([0, S, h]), left_sk + sk) for h in (0.0, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 10.0, 15.0)] +
         [overlap(unit.translate([0, sy, 0]), left_sk + sk) for sy in np.arange(S, 5.99, -1.0)])
# a bay going onto its base when the row above is already up: in from the front, lifted, then down
above = skunit.translate([0, 0, p.sk_row])
for lift_in in (7.5, 8.5):
    w6 = max([overlap(unit.translate([0, sy, lift_in]), sk + above) for sy in np.arange(-240.0, S + 0.01, 8.0)] +
             [overlap(unit.translate([0, S, h]), sk + above) for h in np.arange(lift_in, -0.01, -1.5)])
    print("Skadis rows: sliding a bay in from the front %.1f mm up, under the row above, then setting it down: %.3f" % (lift_in, w6))
gap_rows = p.sk_row - (p.inner_h + p.land) - (p.wall + p.foot_h + p.base_t)
print("Skadis rows: door swing against the row above and below %.3f; fitting a bay beside its left neighbour %.3f; "
      "air between a bay's top flange and the base above %.1f mm" % (w4, w5, gap_rows))

# will it tip forward? moments about the front edge it would pivot on, door open, 1 kg spool
# rolled right out to the handle. Masses are rough: solid volume taken as grams.
kg = lambda m: m.volume() / 1e6
ycen = lambda m: (m.bounding_box()[1] + m.bounding_box()[4]) / 2
d_open = swing(d, p, end)
z_stop = p.pull_z0 - math.sqrt(R ** 2 - (R - p.stop_h) ** 2)
y_spool = -(z_stop - p.hinge_z)                      # spool centre in front of the mouth
def tip(pivot_y, extra=()):
    items = [(kg(full) + 0.03, ycen(full)), (kg(d), ycen(d_open)), (1.0, y_spool)] + list(extra)
    return sum(m * (y - pivot_y) for m, y in items) * 1000     # g.mm; negative tips forward
bf = base(p, p.base_reach)
print("spool at the handle sits %.0f mm in front of the mouth" % -y_spool)
print("tipping margin (g.mm, negative = tips): bay alone on its feet %.0f; on the free-standing base %.0f; "
      "same with one loaded bay locked on top %.0f"
      % (tip(p.foot_front), tip(-p.base_reach, [(kg(bf), ycen(bf))]),
         tip(-p.base_reach, [(kg(bf), ycen(bf)), (kg(full) + kg(d) + 0.03 + 1.0, ycen(full))])))
hooked = overlap(full.translate([0.6, 0, 0]), full.translate([-p.pitch_x, 0, 0]))
pulled = overlap(full.translate([1.5, 0, 0]), full.translate([-p.pitch_x, 0, 0]))
print("side hooks: pulling a bay 1.5 mm away from its neighbour collides (%.2f mm3 > 0 means it is held)" % pulled)

# ---------------------------------------------------------------- previews
def render(parts, path, elev, azim, title, px=1000):
    """Orthographic z-buffer render (matplotlib's 3D sorting garbles large flat faces)."""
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
        y0, y1 = max(int(y.min()), 0), min(int(y.max()) + 1, px - 1)
        if x1 < x0 or y1 < y0:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(den) < 1e-9:
            continue
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
        g = 1 - a - b
        zz = a * z[0] + b * z[1] + g * z[2]
        sub = zb[y0:y1 + 1, x0:x1 + 1]
        hit = (a >= -1e-4) & (b >= -1e-4) & (g >= -1e-4) & (zz < sub)
        sub[hit] = zz[hit]
        img[y0:y1 + 1, x0:x1 + 1][hit] = c[k]
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(8, 8), dpi=110)
    plt.imshow(img); plt.axis("off"); plt.title(title)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)


# ---- filament sample plate in its pocket (the plate comes from cad/filament-sample-plate.scad)
sample_stl = Path(__file__).resolve().parent.parent / "out" / "bay" / "filament-sample-plate.stl"
sample = None
if sample_stl.exists():
    from build_sample_plate import load
    from drybay import _tf
    yo_s = -(p.door_gap + p.door_t)
    # the script centres the plate on the bed: undo that, then stand it in the door, lettering outward
    flat = load(sample_stl).translate([0, p.sample_h / 2 - p.sample_t / 2, 0])
    def seated(back=0.0, up=0.0):
        return _tf(flat, [[1, 0, 0, 0], [0, 0, -1, yo_s + p.sample_t + back], [0, 1, 0, p.sample_z0 + up]])
    sample = seated()
    print("\nsample plate seated flush: overlap with the door %.4f mm3" % overlap(sample, d))
    print("sample plate pushed to the pocket floor (%.1f mm back): overlap %.4f mm3" % (p.sample_sag, overlap(seated(p.sample_sag), d)))
    for pull in (0.1, 0.2, 0.3, 0.5):
        print("  pulled straight out %.1f mm: overlap %.3f mm3 (above 0 = the catches and toe are holding)" % (pull, overlap(seated(-pull), d)))
    bb = sample.bounding_box()
    print("sample plate spans Z %.2f to %.2f in a pocket %.2f to %.2f; ramp behind it is %.1f mm thick at the top"
          % (bb[2], bb[5], p.sample_z0, p.sample_z0 + p.sample_h,
             (open_surface_drop(p) + p.panel_drop) * (p.ramp_len - p.sample_z0 - p.sample_h) / (p.ramp_len - 0.6)))
else:
    print("\nno out/bay/filament-sample-plate.stl: run cad/build_sample_plate.py to check the sample plate")

out = Path(__file__).resolve().parent.parent / "out" / "previews"
grey, teal, coral, amber, violet = (0.62, 0.64, 0.66), (0.25, 0.65, 0.55), (0.85, 0.42, 0.25), (0.9, 0.68, 0.2), (0.6, 0.55, 0.85)
render([(ring, grey), (d, teal)], out / "closed-front.png", 18, -60, "Closed, from the front")
render([(ring, grey), (swing(d, p, end), teal)], out / "open.png", 25, -55, "Open against the stop")
# one bottom corner of the mouth from below and behind: the ramp that grows out of the wall, corner and side under
# the end hinge lug, so that nothing starts over air when the sleeve prints mouth-up
render([(ring ^ box(-60, -15, -20, 45, -20, 22), grey)], out / "hinge-lug-ramp.png", -28, 62,
       "End hinge lug from below and behind: the ramp grows out of the wall and round the corner")
if sample is not None:
    low = box(-200, 200, -50, 50, -20, 62)
    render([(d ^ low, teal), (sample, amber)], out / "sample-plate.png", 12, -70, "Filament sample plate in the door, above the hinge")
    # true cross-sections, drawn flat: through the fingernail scoop, and through one catch
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(9, 8), dpi=110)
    for ax, x_cut, name in ((axes[0], 0.0, "through the fingernail scoop"), (axes[1], 17.0, "through a catch")):
        for part, colour in ((d, teal), (sample, amber)):
            turned = _tf(part, [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, -x_cut]])     # X becomes the slicing axis
            for poly in turned.slice(0.0).to_polygons():
                ax.fill(poly[:, 0], poly[:, 1], color=colour, lw=0)
        ax.set_xlim(-5.6, 1.0); ax.set_ylim(3.0, 44.0); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(name, fontsize=10)
    fig.suptitle("Sample plate in its pocket, cut front to back (door's outer face on the left)")
    fig.savefig(out / "sample-section.png", bbox_inches="tight"); plt.close(fig)
render([(d, teal), (g, coral)], out / "door-inside.png", 25, 50, "Door from the inside, gasket fitted")
render([(d ^ box(-200, 200, -50, 50, -50, 95), teal)], out / "door-section.png", 35, 60,
       "Door cut across the middle: thin panel, edge band, ribs and rails")
render([(full, grey)], out / "sleeve-full.png", 22, -125, "Full sleeve: feet, roof channels, side hook rails, side wall ribs")
render([(full, grey)], out / "sleeve-right.png", 22, -55, "Full sleeve from the right: rails with upturned lips, side wall ribs")

# cut-away side views of the mechanism: remove the +X half of the sleeve
cut = box(-200, 6, -300, 400, -200, 500)
for ang, name, title in ((0, "yoke-closed", "Door closed (near side wall removed)"),
                         (45, "yoke-half", "Door half open"),
                         (end, "yoke-open", "Door open, spool pushed out")):
    arms, w_now, shift = yoke(ang)
    R = 100.0
    sy = min(-p.door_gap + R, -p.door_gap + R + shift + 2 * p.wedge_spool_clear)
    spool_now = cyl_x(2 * R, -33.5, 33.5, sy, R) - cyl_x(2 * R - 8, -30.5, 30.5, sy, R) + cyl_x(60, -33.5, 33.5, sy, R)
    scene = [(full ^ cut, grey), (swing(d, p, ang), teal), (arms, coral), (w_now, amber), (rbin, amber)]
    if sy > 5:
        scene.append((spool_now, violet))
    render(scene, out / f"{name}.png", 8, 20, title)
clips0 = sum((skadis_clip(p, x, grip=False) for x in (0.0, 40.0)), skadis_clip(p, -40.0, grip=False))
render([(sk, grey), (clips0, coral)], out / "skadis-base.png", 28, -60, "Skadis base: five sockets in the back plate, hook clips in three of them")
render([(sk, grey)] + [(hd ^ sk.hull(), coral) for hd in heads], out / "skadis-base-wall.png", 20, -75,
       "The same base for a wall: four countersunk screw holes in the back plate")
render([(sk_sh, grey), (sk_bk.translate([0, 26.0, -(_H + 6.0)]), teal), (sk_key.translate([0, -14.0, 22.0]), coral)], out / "skadis-base-joint.png", 30, -125,
       "Skadis base apart: tongues go into the pocket and slide down the tapered slots; the key fills the pocket")
render([(sk_sh ^ box(-200, 200, sk_geom(p)[1] - 45, 400, -100, 200), grey), (sk_bk ^ box(-200, 200, 0, 400, -100, 30), teal), (sk_key, coral)],
       out / "skadis-base-key.png", 28, -118, "Assembled: the key is wedged in the pocket above the tongues, just below the plate's face")
render([(sk_sh ^ box(-200, 200, sk_geom(p)[1] - 40, 400, -100, 200), grey)], out / "skadis-base-tongues.png", 24, 118,
       "Rear end of the shelf: two dovetail tongues that slide down into the back plate")
render([(sk_sh ^ box(-200, 200, 110.0, 400, -100, 200), grey)], out / "skadis-base-core.png", 28, -62,
       "Skadis shelf cut across: the hollow box between the feet, low at the front under the mouth")
_shp = sk_sh.translate([70 - sk_sh.bounding_box()[0] + 8, 0, -_z0])
_bkp = _bk_print.translate([-50 - _bk_print.bounding_box()[0], 60 - _bk_print.bounding_box()[1], -_bk_print.bounding_box()[2]])
render([(box(-60, 196, -10, 246, -1.0, 0.0), amber), (_shp, grey), (_bkp, teal)], out / "skadis-base-on-bed.png", 38, -62,
       "Skadis base as printed: both pieces flat on the bed, the back plate on its rear face")
render([(sk, grey), (clips0, coral)], out / "skadis-base-back.png", 20, 120, "Skadis base from behind: the hooks that go through the board")
render([(skadis_board(p, 0, 140.0), amber), (sk, coral), (clips0, coral), (full, grey), (d, teal)], out / "skadis-hung.png", 12, -35,
       "A bay on its Skadis base, hung on a piece of board")
_some = [(plate_in(i), c) for i, c in ((1, teal), (4, coral), (5, amber), (9, violet), (10, teal), (16, coral))]
render([(tray, grey)] + _some, out / "swatch-tray.png", 30, -60, "Swatch tray: sample plates stand in slots")
render([(tray, grey), (tlid.translate([0, 0, 45]), teal)] + _some, out / "swatch-tray-lid.png", 22, -60, "Swatch tray and its optional snap-on lid")
render([(tray, grey)], out / "swatch-tray-below.png", -35, -60, "Swatch tray from below: runners with the same lugs and snap pocket as a bay's feet")
render([(full, grey), (d, teal), (tray, coral)] + _some, out / "swatch-tray-on-bay.png", 20, -50, "Swatch tray locked onto the roof of the top bay")
_in = lambda q: [(m.translate([0, _shift - q, _zi - _R]), c) for m, c in [(tray, teal)] + _some]
render([(hous, grey)] + _in(110.0), out / "swatch-housing.png", 25, -55, "Swatch housing: a low sleeve with the tray as its drawer; a bay's roof on top, a bay's feet below")
_fb = base(p).translate([0, 0, _dzb])
render([(_fb, amber), (hous, coral), (full.translate([0, 0, _dz]), grey), (d.translate([0, 0, _dz]), teal)] + _in(90.0),
       out / "swatch-housing-under-bay.png", 15, -50, "A bay stacked on a swatch housing on the fixed base, drawer part way out")
_skb = base_skadis(p).translate([0, 0, _dzb])
render([(skadis_board(p, 0, 140.0).translate([0, 0, _dzb]), amber), (_skb, coral), (clips0.translate([0, 0, _dzb]), coral), (hous, grey)] + _in(90.0),
       out / "swatch-housing-hung.png", 18, -40, "Swatch housing on the Skadis base on a board, drawer part way out")
render([(tbase, grey), (tclips, coral)], out / "swatch-base.png", 28, -60, "Swatch tray's base for a Skadis board or a wall: five hook sockets, two screw holes")
render([(swatch_board(p, 0), amber), (tbase, grey), (tclips, coral), (tray, teal)] + _some, out / "swatch-tray-hung.png", 18, -40,
       "Swatch tray locked onto its base on a Skadis board")
render([(rbody, amber), (rlid.translate([0, 0, 25]), coral)], out / "roof-bin.png", 25, -60, "Roof bin and its lid: flanges for the ledges, finger tab, lid catches front and back")
render([(rbin, amber)], out / "roof-bin-below.png", -30, -120, "Roof bin from below and behind the spool side")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(10, 4.2), dpi=110)
for part, colour in ((full, grey), (rbin, amber)):
    turned = _tf(part, [[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 180.0]])     # cut across the bay 180 mm back
    for poly in sorted(turned.slice(0.0).to_polygons(), key=lambda q: -abs(np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1]))):
        hole = np.sum(poly[:, 0] * np.roll(poly[:, 1], -1) - np.roll(poly[:, 0], -1) * poly[:, 1]) < 0
        ax.fill(poly[:, 0], poly[:, 1], color="white" if hole else colour, lw=0)
ax.set_xlim(-52, 52); ax.set_ylim(170, 214); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Cut across the back of the bay, looking in from the door: the roof bin's flanges on the two roof-corner ledges")
fig.savefig(out / "roof-ledges.png", bbox_inches="tight"); plt.close(fig)
render([(base(p, p.base_reach), amber), (full, grey), (swing(d, p, end), teal)], out / "base-freestanding.png", 18, -55,
       "Bottom bay locked on the free-standing base, door open")
render([(base(p, p.base_reach), amber)], out / "base-top.png", 40, -60, "Free-standing base")
render([(full ^ box(-200, 200, 0, 400, -40, 12), grey)], out / "feet-lock.png", -35, -125, "Feet from below: lock lugs, relief and pocket")
unit3 = [(unit, grey), (below, teal), (left, coral)]
render(unit3, out / "stacked.png", 20, -120, "Three bays: one below, one beside")
print("previews written to", out)

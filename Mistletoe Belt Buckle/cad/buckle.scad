// Mistletoe Belt Buckle, customizable version for MakerWorld's Parametric Model Maker.
// Type your own phrase, pick a font and colors, and set your belt size.
//
// This is a port of cad/buckle.py and must stay in step with it.
// Coordinates: X along the belt, Y across it (up when worn), Z = 0 is the front face, which
// sits on the print bed. The lettering is mirrored so it reads correctly from the front.

/* [Theme] */
// Sets the phrase, the colors and the frame in one step. The fields below keep showing the Christmas values, but anything you change there overrides the theme.
theme = "christmas"; // [christmas:Christmas, newyear:New Year's Eve]

/* [Phrase] */
// How the swappable plate gets its second color. Engraved prints the face in one color and the layer behind it in the other, so the printer changes filament once. Flush sets the letters level with the face, which suits very thin fonts but changes color on each of the first three layers.
phrase_style = "engraved"; // [engraved:Engraved (one color change), flush:Flush two-color]
// First line of the phrase
line_1 = "Merry";
// Second line (leave empty for a one-line phrase)
line_2 = "Christmas";
// Font for the phrase
font = "Lora:style=Bold Italic"; // font
// Largest letter height in mm (long phrases shrink to fit on their own)
max_text_size = 14; // [5:0.5:24]
// Space between the two lines
line_spacing = 1.0; // [0.8:0.05:1.6]

/* [Belt] */
// Belt width in mm
belt_width = 39; // [25:0.5:50]
// Belt thickness in mm
belt_thickness = 2.4; // [1.5:0.1:4]

/* [Colors] */
body_color = "#2EB872"; // color
text_color = "#D11A1A"; // color
// The swappable phrase plate
phrase_plate_color = "#2EB872"; // color
// Jaws and pins. Keep this the same as the body to avoid a color change on every layer.
jaw_color = "#2EB872"; // color

/* [Clip-on frame] */
// The frame clips onto the buckle and holds the phrase plate in place (no glue)
frame = "auto"; // [auto:Theme's frame (holly or fireworks), plain:Plain, candy:Candy cane, holly:Holly, snow:Snowflakes, lights:String lights, fireworks:Fireworks, stars:Stars]
frame_color = "#F5F5F0"; // color
// Candy stripes, holly berries, snowflakes, first set of bulbs, large fireworks and stars
frame_accent_1 = "#D11A1A"; // color
// Holly leaves, light string wire, small fireworks and stars
frame_accent_2 = "#1A7333"; // color
// Second set of bulbs
frame_accent_3 = "#EDB826"; // color

/* [Output] */
// What to put on the buckle plate (the frame always gets its own plate)
part = "all"; // [all:Everything, buckle:Buckle and lettering, jaws:Two jaws, pins:Two pins]

/* [Hidden] */
$fn = 64;
check_k = 0;
check = "";             // local checks only: plate1, plate2, plate3, assembly, frame_fitted, phrase_fitted, body, lettering

// ---- theme: New Year's Eve replaces every setting that is still at its Christmas default.
// A menu cannot change the other fields on screen, so anything the visitor edits wins.
ny = theme == "newyear";
function themed(v, christmas, new_year) = (ny && v == christmas) ? new_year : v;
phrase_untouched = line_1 == "Merry" && line_2 == "Christmas";
t_line_1 = (ny && phrase_untouched) ? "Kiss Me" : line_1;
t_line_2 = (ny && phrase_untouched) ? "at Midnight" : line_2;
c_body = themed(body_color, "#2EB872", "#1A1A1A");
c_text = themed(text_color, "#D11A1A", "#E8B923");
c_plate = themed(phrase_plate_color, "#2EB872", "#1A1A1A");
c_jaw = themed(jaw_color, "#2EB872", "#1A1A1A");
c_frame = themed(frame_color, "#F5F5F0", "#1A1A1A");
c_acc_1 = themed(frame_accent_1, "#D11A1A", "#E8B923");
c_acc_2 = themed(frame_accent_2, "#1A7333", "#F5F5F0");
c_acc_3 = themed(frame_accent_3, "#EDB826", "#E8B923");
frame_sel = frame == "auto" ? (ny ? "fireworks" : "holly") : frame;

belt_w = belt_width;
belt_t = belt_thickness;
side_play = 1.2;
pass_play = 2.2;
grip_gap = 1.5;

len_x = 80;
rail_t = 3.2;
front_t = 2.2;
div_t = 2.2;
div_len = 40;
corner_r = 2.5;
chamfer = 0.5;
lip = 2.2;

pivot_in = 9;
arm = 5;
arm_deg = 30;
pin_d = 2.7;
pin_fit = 0.4;
pin_bore = 3.5;
pin_exit = 3.2;
barb_d = 3.7;
barb_len = 1.6;
barb_recess_d = 4.8;
barb_seat = 1.8;
slit_len = 10;
pin_slit = 1.1;
head_d = 5.0;
head_t = 1.0;
hub_r = 2.9;
jaw_play = 0.4;
handle_len = 15;
handle_t = 2.2;
tooth_pitch = 2.6;
tooth_depth = 1.6;

finger_len = 11;
finger_w = 1.3;
slit_w = 1.0;
nub = 0.3;
nub_len = 3;
ridge_h = 0.6;

tab_w = 16;
tab_h = 22;
tab_t = 12;
bore_top = 8.4;
bore_bottom = 5.0;
wire_d = 2.2;
neck = 2.0;

// swappable phrase plate: sits on the buckle face in a pocket in the back of the frame
phrase_on = "plate";    // "buckle" inlays the phrase in the buckle face instead (not offered in the menu)
swap = phrase_on == "plate";
phrase_t = 1.2;         // plate thickness
phrase_lip = 2.5;       // how far the frame overlaps the plate all round
phrase_gap = 0.15;      // plate to pocket clearance, each side
phrase_slack = 0.1;     // pocket is this much deeper than the plate

// clip-on frame
plate_t = swap ? 2.6 : 1.6;
inlay = 0.6;
over = 2.5;             // frame overhang past the buckle, top and bottom
over_x = 1.0;           // overhang at the left and right ends, kept small so a hand has less to catch
win_x = 5.0;
win_y = 7.0;
win_r = 3.0;
step = 0.3;
rim = 0.6;
arm_t = 1.0;
arm_w = 11.0;
arm_c = 0.1;            // arm to rail clearance
gusset = 1.0;
tab_gap = 0.2;          // top arms to the socket tab
// The arms are short and snap into notches in the outside of the rails, about half way back.
// Nothing reaches the back of the buckle, so the wearer's body cannot push the clips off.
clip_z = 8.5;           // notch centre, measured back from the front face
clip_depth = 0.7;       // notch depth into the rail
clip_bump = 0.65;       // hook height on the arm (it sits arm_c short of the rail, so 0.55 engages)
clip_play = 0.1;        // gap between the hook and the square wall of the notch
clip_margin = 0.4;      // notch is this much longer than the arm at its free end

text_w = 66;            // widest the phrase may be
text_margin = 10.3;     // clear face kept above and below the phrase
text_depth = 0.6;

// derived
chan_w = belt_w + side_play;
H = chan_w + 2 * rail_t;
pass_gap = belt_t + pass_play;
z_div0 = front_t + pass_gap;
z_div1 = z_div0 + div_t;
tip_v = arm * cos(arm_deg);
tip_u = arm * sin(arm_deg);
z_pivot_l = z_div1 + grip_gap + tip_v;
z_pivot_r = front_t + grip_gap + tip_v;
z_max = round((z_pivot_l + max((pin_d + pin_fit) / 2 + lip, hub_r + 0.65 + 0.7 + 0.3)) * 10) / 10;
x_pivot_l = pivot_in;
x_pivot_r = len_x - pivot_in;
v_bed = -hub_r;
y0 = rail_t;
y1 = rail_t + chan_w;
xc = len_x / 2;

// Frame arms as [start x, width], the same on the top and bottom rails. Two flank the stem
// socket and two sit out toward the ends, so a knock on either end of the frame is held close
// to where it lands. The right-hand end arm stops short of the right hinge pin, which sits at
// the same depth as the notches.
arm_in_l = xc - tab_w / 2 - tab_gap - arm_w;
arm_in_r = xc + tab_w / 2 + tab_gap;
arm_end_l = corner_r + 1.0;
arm_end_r0 = arm_in_r + arm_w + 2 * clip_margin + 0.8;
arm_end_r1 = x_pivot_r - head_d / 2 - 0.2 - clip_margin - 1.0;
arm_spans = [[arm_end_l, min(arm_w, arm_in_l - 2 * clip_margin - 0.8 - arm_end_l)], [arm_in_l, arm_w], [arm_in_r, arm_w],
             [arm_end_r0, arm_end_r1 - arm_end_r0]];

// ------------------------------------------------------------------ helpers

module rrect(xa, xb, ya, yb, r) {
    translate([xa + r, ya + r]) offset(r = r) square([xb - xa - 2 * r, yb - ya - 2 * r]);
}

module box(xa, xb, ya, yb, za, zb) {
    translate([xa, ya, za]) cube([xb - xa, yb - ya, zb - za]);
}

// 2D child drawn in (X, Z), extruded along Y from ya to yb
module prism_xz(ya, yb) {
    translate([0, yb, 0]) rotate([90, 0, 0]) linear_extrude(yb - ya) children();
}

// 2D child drawn in (Y, Z), extruded along X from xa
module prism_yz(xa, length) {
    multmatrix([[0, 0, 1, xa], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]]) linear_extrude(length) children();
}

module cyl_y(d, ya, yb, x, z) {
    translate([x, yb, z]) rotate([90, 0, 0]) cylinder(h = yb - ya, d = d);
}

// convex 2D child extruded 0..z1 with a c x c chamfer round the z = 0 edge
module chamfered_slab(z1, c) {
    hull() {
        linear_extrude(0.01) offset(r = -c) children();
        translate([0, 0, c]) linear_extrude(0.01) children();
    }
    translate([0, 0, c]) linear_extrude(z1 - c) children();
}

// ------------------------------------------------------------------ body

module pin_holes(xp, zp) {
    cyl_y(pin_d + pin_fit, H - rail_t - 0.1, H + 0.1, xp, zp);
    cyl_y(head_d + 0.4, H - head_t - 0.1, H + 0.1, xp, zp);
    cyl_y(pin_exit, -0.1, rail_t + 0.1, xp, zp);
    cyl_y(barb_recess_d, -0.1, barb_seat, xp, zp);
}

module ridge(xp, zp, inboard, y_face, into) {
    u0 = handle_len - 0.5 - nub_len - 0.3;
    u1 = handle_len - 0.5 + 0.3;
    xa = min(xp + inboard * u0, xp + inboard * u1);
    zc = zp - v_bed + 0.65;
    prism_yz(xa, u1 - u0)
        polygon([[y_face - into * 0.05, zc - 0.7], [y_face + into * ridge_h, zc], [y_face - into * 0.05, zc + 0.7]]);
}

// notches across the outside of both rails, one per frame arm
module clip_notches() {
    // front wall square, so a pull on the frame cannot wedge the arms open; the back wall is sloped
    prof = [[-0.05, clip_z - clip_play], [clip_depth, clip_z - clip_play], [clip_depth, clip_z + 0.7], [-0.05, clip_z + 1.4]];
    for (sp = arm_spans) {
        xa = sp[0] - clip_margin;
        w = sp[1] + 2 * clip_margin;
        prism_yz(xa, w) polygon(prof);
        prism_yz(xa, w) polygon([for (q = prof) [H - q[0], q[1]]]);
    }
}

module tab() {
    difference() {
        chamfered_slab(tab_t, chamfer) rrect(xc - tab_w / 2, xc + tab_w / 2, H - rail_t, H + tab_h, 4.0);
        for (s = [-1, 1]) {
            xe = xc + s * tab_w / 2;
            box(min(xe, xe - s * neck), max(xe, xe - s * neck), H + 3, H + 8, -1, tab_t + 1);
        }
        box(-1, len_x + 1, y0, y1, front_t, z_max + 1);
    }
}

module body() {
    depth = tab_h + rail_t - 1.2;
    difference() {
        union() {
            difference() {
                chamfered_slab(z_max, chamfer) rrect(0, len_x, 0, H, corner_r);
                box(-1, len_x + 1, y0, y1, front_t, z_max + 1);
            }
            difference() {
                box(0, div_len, y0 - 0.1, y1 + 0.1, z_div0, z_div1);
                prism_xz(y0 - 0.2, y1 + 0.2)
                    polygon([[div_len + 0.01, z_div0 - 0.01], [div_len - 1.2, z_div0 - 0.01], [div_len + 0.01, z_div0 + 1.2]]);
            }
            tab();
        }
        translate([xc, H + tab_h - depth, tab_t / 2]) rotate([-90, 0, 0])
            cylinder(h = depth + 0.01, r1 = bore_bottom / 2, r2 = bore_top / 2);
        translate([xc, H + 13, -1]) cylinder(h = tab_t + 2, d = wire_d);
        pin_holes(x_pivot_l, z_pivot_l);
        pin_holes(x_pivot_r, z_pivot_r);
        clip_notches();
    }
    ridge(x_pivot_l, z_pivot_l, 1, y0, 1);
    ridge(x_pivot_l, z_pivot_l, 1, y1, -1);
    ridge(x_pivot_r, z_pivot_r, -1, y0, 1);
    ridge(x_pivot_r, z_pivot_r, -1, y1, -1);
}

// ------------------------------------------------------------------ lettering

function phrase_lines() = t_line_1 == "" ? [t_line_2] : (t_line_2 == "" ? [t_line_1] : [t_line_1, t_line_2]);

module phrase_raw(size) {
    lines = phrase_lines();
    n = len(lines);
    pitch = 1.43 * size * line_spacing;
    for (i = [0 : n - 1])
        translate([0, ((n - 1) / 2 - i) * pitch])
            text(lines[i], size = size, font = font, halign = "center", valign = "center");
}

// The phrase, centred on the origin, shrunk to fit text_w if it would be wider. A thin bar
// exactly text_w wide rides along far below the text so resize() never enlarges a short
// phrase; the bar is clipped away afterwards.
module phrase_2d() {
    lines = phrase_lines();
    n = len(lines);
    box_h = H - 2 * text_margin;
    size = min(max_text_size, box_h / (1.43 * line_spacing * (n - 1) + 1.15));
    if (len(str(t_line_1, t_line_2)) > 0)
        intersection() {
            resize([text_w, 0, 0], auto = [true, true, false]) {
                phrase_raw(size);
                translate([-text_w / 2, -3000]) square([text_w, 0.01]);
            }
            square([4 * text_w, 400], center = true);
        }
}

module lettering(extra = 0, z0 = 0) {
    translate([xc, H / 2, z0 - extra]) mirror([1, 0, 0]) linear_extrude(text_depth + extra) phrase_2d();
}

module body_with_pocket() {
    difference() {
        body();
        lettering(0.01);
    }
}

// ------------------------------------------------------------------ jaw

module jaw_profile() {
    vb = v_bed;
    d = [tip_u / arm, tip_v / arm];
    n = [d[1], -d[0]];
    difference() {
        union() {
            rrect(-hub_r, handle_len, vb, vb + handle_t, 0.5);
            circle(hub_r);
            polygon([[2.0 * n[0], 2.0 * n[1]],
                     [tip_u + 0.35 * n[0], tip_v + 0.35 * n[1]],
                     [tip_u - 0.35 * n[0], tip_v - 0.35 * n[1]],
                     [-2.0 * n[0], -2.0 * n[1]]]);
            polygon([[1.2, vb + handle_t - 0.1], [8.0, vb + handle_t - 0.1], [2.2, 2.6]]);
        }
        translate([-30, vb - 10]) square([60, 10]);
    }
}

module jaw() {
    w0 = jaw_play;
    w1 = chan_w - jaw_play;
    nt = floor((w1 - w0) / tooth_pitch);
    start = (w0 + w1) / 2 - (nt - 1) * tooth_pitch / 2;
    top = tip_v + 0.4;
    hl = handle_len;
    difference() {
        union() {
            difference() {
                prism_xz(w0, w1) jaw_profile();
                for (i = [0 : nt]) {
                    yc = start + (i - 0.5) * tooth_pitch;
                    prism_yz(-4, 12) polygon([[yc - 1.1, top], [yc + 1.1, top], [yc, top - tooth_depth]]);
                }
                for (e = [[1, w0], [-1, w1]]) {
                    ya = e[1] + e[0] * finger_w;
                    box(hl - finger_len, hl + 1, min(ya, ya + e[0] * slit_w), max(ya, ya + e[0] * slit_w), -10, 10);
                }
            }
            for (e = [[1, w0], [-1, w1]]) {
                yb = e[1] - e[0] * nub;
                box(hl - 0.5 - nub_len, hl - 0.5, min(e[1], yb), max(e[1], yb), v_bed, v_bed + handle_t);
            }
        }
        cyl_y(pin_bore, w0 - 1, w1 + 1, 0, 0);
    }
}

module jaw_print() {
    translate([0, 0, -v_bed]) jaw();
}

// ------------------------------------------------------------------ pin

pin_y_sh = barb_seat - 0.15;
pin_y_tip = pin_y_sh - barb_len;
pin_flat = pin_d / 2 - 0.25;

module pin() {
    y_head = H - head_t - 0.1;
    lead = barb_len - 0.3;
    difference() {
        union() {
            cyl_y(pin_d, pin_y_tip, y_head, 0, 0);
            cyl_y(head_d, y_head, H, 0, 0);
            translate([0, pin_y_tip, 0]) rotate([-90, 0, 0]) cylinder(h = lead, r1 = pin_d / 2 - 0.25, r2 = barb_d / 2);
            cyl_y(barb_d, pin_y_tip + lead, pin_y_sh, 0, 0);
        }
        box(-pin_slit / 2, pin_slit / 2, pin_y_tip - 1, pin_y_tip + slit_len, -10, 10);
        box(-10, 10, -10, H + 10, -10 - pin_flat, -pin_flat);
    }
}

module pin_print() {
    translate([0, -pin_y_tip, pin_flat]) pin();
}

// ------------------------------------------------------------------ plate

jaw_x = len_x + 12;         // first jaw sits here, to the right of the body
pin_x = jaw_x + 2 * 24;

module buckle_parts() {
    if (swap) {
        color(c_body) body();
    } else {
        color(c_body) body_with_pocket();
        color(c_text) lettering();
    }
}

module jaw_parts() {
    for (i = [0, 1]) color(c_jaw) translate([jaw_x + i * 24, 0, 0]) jaw_print();
}

module pin_parts() {
    for (i = [0, 1]) color(c_jaw) translate([pin_x + i * 9, 0, 0]) pin_print();
}

// ------------------------------------------------------------------ clip-on frame
// A port of cad/frames.py. The plate lies on the front face (z = -plate_t .. 0 when fitted);
// four spring arms run back along the rails and hook over the back of the buckle.

fd = frame_sel == "candy" ? 1 : frame_sel == "holly" ? 2 : frame_sel == "snow" ? 3 : frame_sel == "lights" ? 4
   : frame_sel == "fireworks" ? 6 : frame_sel == "stars" ? 7
   : (frame_sel == "plain" || swap) ? 5 : 0;
f_yb = 2.25;
f_yt = H - 2.25;
f_xl = (win_x - over_x) / 2;
f_xr = len_x - f_xl;

module f_outline() { rrect(-over_x, len_x + over_x, -over, H + over, corner_r + over_x); }
module f_window() { rrect(win_x, len_x - win_x, win_y, H - win_y, win_r); }

module capsule(a, b, w) {
    hull() {
        translate(a) circle(d = w);
        translate(b) circle(d = w);
    }
}

// --- candy cane
module candy_stripes() {
    lo = -over - 1;
    hi = H + over + 1;
    dy = hi - lo;
    x0 = -over - dy - 8;
    for (i = [0 : ceil((len_x + over + 8 - x0) / 8)]) {
        x = x0 + i * 8;
        polygon([[x, lo], [x + 4, lo], [x + 4 + dy, hi], [x + dy, hi]]);
    }
}

// --- holly
function leaf_w(t, width, n) = width / 2 * pow(max(0, sin(180 * t)), 0.5) * (1 - 0.40 * abs(sin(n * 180 * t)));
function leaf_pts(length, width, n = 3) = concat(
    [for (i = [0 : 20 * n]) [i / (20 * n) * length, leaf_w(i / (20 * n), width, n)]],
    [for (i = [20 * n - 1 : -1 : 1]) [i / (20 * n) * length, -leaf_w(i / (20 * n), width, n)]]);

module in_corners() {
    for (sx = [1, -1]) for (sy = [1, -1])
        translate([xc, H / 2]) scale([sx, sy]) translate([-xc, -H / 2]) children();
}

holly_c = [3.3, 2.6];      // far enough in that nothing passes the trimmed ends
module holly_leaves() {
    in_corners() {
        translate([holly_c[0] + 1.2, holly_c[1] - 0.2]) rotate(4) polygon(leaf_pts(18.0, 7.6));
        translate([holly_c[0] - 0.4, holly_c[1] + 1.4]) rotate(88) polygon(leaf_pts(min(13.5, (H - 9) / 2 - 3), 5.6));
    }
}
module holly_berries() {
    in_corners() for (b = [[-1.3, 0.2], [0.4, -1.5], [-1.6, -1.8]])
        translate([holly_c[0] + b[0], holly_c[1] + b[1]]) circle(1.55);
}

// --- snowflakes
module flake(c, R, w) {
    translate(c) {
        circle(w * 0.9);
        for (k = [0 : 5]) {
            a = 60 * k + 30;
            d = [cos(a), sin(a)];
            capsule([0, 0], d * R, w);
            for (fl = [[0.50, 0.34], [0.76, 0.22]]) for (s = [-1, 1]) {
                b = a + s * 55;
                capsule(d * R * fl[0], d * R * fl[0] + [cos(b), sin(b)] * R * fl[1], w);
            }
        }
    }
}
snow_corners = [[f_xl + 2.6, f_yb + 0.2], [f_xr - 2.6, f_yb + 0.2], [f_xl + 2.6, f_yt - 0.2], [f_xr - 2.6, f_yt - 0.2]];
module snow_bulge() { for (c = snow_corners) translate(c) circle(6.4); }
module snow_flakes() {
    for (c = snow_corners) flake(c, 4.7, 0.95);
    for (x = [22, 40, 58]) {
        flake([x, f_yb], 3.5, 0.85);
        flake([x, f_yt], 3.5, 0.85);
    }
    flake([f_xl, H / 2], 2.4, 0.75);
    flake([f_xr, H / 2], 2.4, 0.75);
    for (x = [12.5, 31, 49, 67.5]) for (y = [f_yb + 1.2, f_yt - 1.2, f_yb - 2.0, f_yt + 2.0])
        translate([x, y]) circle(0.85);
    dyo = min(9, H / 2 - 10.5);
    for (y = [H / 2 - dyo, H / 2 + dyo]) for (x = [f_xl, f_xr]) translate([x, y]) circle(0.85);
}

// --- string lights
light_ns = floor((H - 16) / 7) + 1;
light_ys = [for (i = [0 : light_ns - 1]) H / 2 + (i - (light_ns - 1) / 2) * 7];
light_spots = concat(
    [for (x = [8 : 8 : 72]) [[x, f_yb], [0, -1]]],
    [for (y = light_ys) [[f_xr, y - 2.1], [0, 1]]],      // side bulbs lie along the wire, inside the trimmed ends
    [for (x = [72 : -8 : 8]) if (abs(x - xc) > tab_w / 2 + 2) [[x, f_yt], [0, 1]]],
    [for (i = [light_ns - 1 : -1 : 0]) [[f_xl, light_ys[i] + 2.1], [0, -1]]]);
module bulb(s) {
    hull() {
        translate(s[0] + s[1] * 3.3) circle(2.1);
        translate(s[0] + s[1] * 0.9) circle(0.9);
    }
}
module bulbs(which) {
    for (i = [0 : len(light_spots) - 1]) if (i % 2 == which) bulb(light_spots[i]);
}
module light_wire() {
    difference() {
        offset(r = 0.45) rrect(f_xl, f_xr, f_yb, f_yt, 4.0);
        offset(r = -0.45) rrect(f_xl, f_xr, f_yb, f_yt, 4.0);
    }
}

// --- New Year's Eve: fireworks and stars (corners bulge out like the snowflake frame)
module burst(c, R, w, n = 8) {
    translate(c) for (k = [0 : n - 1]) {
        a = 360 / n * k + 90;
        capsule([cos(a), sin(a)] * R * 0.38, [cos(a), sin(a)] * R, w);
        b = a + 180 / n;
        capsule([cos(b), sin(b)] * R * 0.55, [cos(b), sin(b)] * R * 0.74, w);
    }
}
module star(c, R, rot = 0) {
    translate(c) rotate(rot)
        polygon([for (i = [0 : 9]) (i % 2 == 0 ? R : R * 0.45) * [cos(36 * i + 90), sin(36 * i + 90)]]);
}
ny_dots = concat(
    [for (x = [12.5, 31, 49, 67.5]) for (y = [f_yb + 1.4, f_yt - 1.4, f_yb - 2.0, f_yt + 2.0]) [x, y]],
    [for (y = [H / 2 - min(9, H / 2 - 10.5), H / 2 + min(9, H / 2 - 10.5)]) for (x = [f_xl, f_xr]) [x, y]]);
module fireworks_big() {
    for (c = snow_corners) burst(c, 5.0, 0.9);
    for (y = [f_yb, f_yt]) burst([xc, y], 3.6, 0.85);
    for (x = [f_xl, f_xr]) burst([x, H / 2], 2.4, 0.75, 6);
}
module fireworks_small() {
    for (x = [22, 58]) for (y = [f_yb, f_yt]) burst([x, y], 3.6, 0.85);
    for (d = ny_dots) translate(d) circle(0.85);
}
module stars_big() {
    for (i = [0 : 3]) star(snow_corners[i], 5.2, [12, -12, -12, 12][i]);
    for (x = [22, 58]) for (y = [f_yb, f_yt]) star([x, y], 3.5, x < xc ? -10 : 10);
}
module stars_small() {
    for (y = [f_yb, f_yt]) star([xc, y], 3.0);
    for (x = [f_xl, f_xr]) star([x, H / 2], 2.4);
    for (d = ny_dots) star(d, 1.5, 18);
}

// --- shared: base outline, colour inlays, plate and clips
module frame_grow() {
    if (fd == 2) offset(r = 0.9) { holly_leaves(); holly_berries(); }
    if (fd == 3 || fd == 6 || fd == 7) snow_bulge();
    if (fd == 4) offset(r = 0.9) { bulbs(0); bulbs(1); }
}

module frame_base_2d() {
    difference() {
        intersection() {
            union() {
                f_outline();
                frame_grow();
            }
            rrect(-over_x, len_x + over_x, -over - 10, H + over + 10, 1.0);   // nothing bulges past the ends
        }
        difference() {
            f_window();
            if (fd == 2 || fd == 3 || fd == 6 || fd == 7) frame_grow();
        }
    }
}

frame_accents = [0, 1, 2, 1, 3, 0, 2, 2][fd];      // how many colour inlays each design has

module accent_raw(k) {
    if (fd == 1) candy_stripes();
    if (fd == 2 && k == 0) holly_berries();
    if (fd == 2 && k == 1) holly_leaves();
    if (fd == 3) snow_flakes();
    if (fd == 4 && k == 0) bulbs(0);
    if (fd == 4 && k == 1) bulbs(1);
    if (fd == 4 && k == 2) light_wire();
    if (fd == 6 && k == 0) fireworks_big();
    if (fd == 6 && k == 1) fireworks_small();
    if (fd == 7 && k == 0) stars_big();
    if (fd == 7 && k == 1) stars_small();
}

// inlay k, kept inside a plain rim; earlier inlays win where two overlap
module accent_2d(k) {
    difference() {
        intersection() {
            accent_raw(k);
            offset(r = -rim) frame_base_2d();
        }
        for (j = [0 : 1 : k - 1]) accent_raw(j);
    }
}

module accent_solid(k, extra = 0) {
    translate([0, 0, -plate_t - extra]) linear_extrude(inlay + extra) accent_2d(k);
}

function accent_color(k) =
    fd == 4 ? [c_acc_1, c_acc_3, c_acc_2][k] : [c_acc_1, c_acc_2, c_acc_3][k];

module frame_arms() {
    yi = -arm_c;
    yo = -arm_c - arm_t;
    z_top = clip_z + 2.2;
    // the bump is a hook: square on the side facing the frame plate, sloped on the side that rides over the rail
    prof = [[yi, -0.05], [yi, clip_z], [yi + clip_bump, clip_z], [yi + clip_bump, clip_z + 0.5], [yi, clip_z + 1.2],
            [yi, z_top - 0.5], [yi - 0.4, z_top],
            [yo, z_top], [yo, gusset], [yo - gusset, 0], [yo - gusset, -0.05]];
    for (sp = arm_spans) {
        prism_yz(sp[0], sp[1]) polygon(prof);
        prism_yz(sp[0], sp[1]) polygon([for (q = prof) [H - q[0], q[1]]]);
    }
}

module frame_body() {
    difference() {
        union() {
            translate([0, 0, -plate_t]) linear_extrude(step) offset(r = -step) frame_base_2d();
            translate([0, 0, -plate_t + step]) linear_extrude(plate_t - step) frame_base_2d();
            frame_arms();
        }
        for (k = [0 : 1 : frame_accents - 1]) accent_solid(k, 0.01);
        if (swap) phrase_pocket();
    }
}

// --- swappable phrase plate (fitted position: front face at z = -phrase_t, back on the buckle face)
module phrase_pocket() {
    translate([0, 0, -phrase_t - phrase_slack]) linear_extrude(phrase_t + phrase_slack + 0.01) offset(r = phrase_lip) f_window();
}

module phrase_plate_body() {
    difference() {
        translate([0, 0, -phrase_t]) linear_extrude(phrase_t) offset(r = phrase_lip - phrase_gap) f_window();
        lettering(0.01, -phrase_t);
    }
}

// Engraved style: a face layer with the letters left open, and a solid back layer in the
// text colour that shows through them. The two never share a layer, so there is one colour
// change for the whole plate, and letter centres stay attached to the back layer.
module phrase_face() {
    difference() {
        translate([0, 0, -phrase_t]) linear_extrude(text_depth) offset(r = phrase_lip - phrase_gap) f_window();
        translate([xc, H / 2, -phrase_t - 0.01]) mirror([1, 0, 0]) linear_extrude(text_depth + 0.02) phrase_2d();
    }
}

module phrase_back() {
    translate([0, 0, -phrase_t + text_depth]) linear_extrude(phrase_t - text_depth) offset(r = phrase_lip - phrase_gap) f_window();
}

engraved = phrase_style == "engraved";

// the two single-colour pieces of the plate, whichever style is chosen
module phrase_piece_plate() { if (engraved) phrase_face(); else phrase_plate_body(); }
module phrase_piece_text() { if (engraved) phrase_back(); else lettering(0, -phrase_t); }

module phrase_plate_colored() {
    color(c_plate) phrase_piece_plate();
    color(c_text) phrase_piece_text();
}

module frame_colored() {
    color(c_frame) frame_body();
    for (k = [0 : 1 : frame_accents - 1]) color(accent_color(k)) accent_solid(k);
}

// ------------------------------------------------------------------ plates
// The customizer builds one plate per mw_plate_N() module and puts the origin at the middle
// of the build plate, so each plate is centred on the origin.
//   Plate 1: buckle, lettering, jaws and pins. With the jaws in the body colour, the only
//            colour changes are in the three lettering layers.
//   Plate 2: the clip-on frame, if one is chosen. It has its own base colour, so sharing a
//            plate with the buckle would mean a colour change on every layer.
//   Plate 3: the swappable phrase plate. Print this one again for each new phrase.
show_buckle = part == "all" || part == "buckle";
show_jaws = part == "all" || part == "jaws";
show_pins = part == "all" || part == "pins";
footprints = concat(                                   // [x0, y0, x1, y1] of each part shown
    show_buckle ? [[0, 0, len_x, H + tab_h]] : [],
    show_jaws ? [[jaw_x - hub_r, 0, jaw_x + 24 + handle_len, chan_w]] : [],
    show_pins ? [[pin_x - head_d / 2, 0, pin_x + 9 + head_d / 2, H]] : []);
plate_shift = len(footprints) == 0 ? [0, 0] :
    [-(min([for (b = footprints) b[0]]) + max([for (b = footprints) b[2]])) / 2,
     -(min([for (b = footprints) b[1]]) + max([for (b = footprints) b[3]])) / 2];

module buckle_plate() {
    translate(plate_shift) {
        if (show_buckle) buckle_parts();
        if (show_jaws) jaw_parts();
        if (show_pins) pin_parts();
    }
}

module frame_plate() {
    if (fd > 0) translate([-xc, -H / 2, plate_t]) frame_colored();
}

module phrase_plate() {
    if (swap) translate([-xc, -H / 2, phrase_t]) phrase_plate_colored();
}

// Preview only: the buckle seen from the front, with the phrase plate and frame clipped on.
module assembly() {
    translate([xc, -H / 2, 0]) rotate([0, 180, 0]) {
        buckle_parts();
        if (swap) phrase_plate_colored();
        if (fd > 0) frame_colored();
    }
}

module mw_plate_1() { buckle_plate(); }
module mw_plate_2() { frame_plate(); }
module mw_plate_3() { phrase_plate(); }
module mw_assembly_view() { assembly(); }

// Local checks only (the customizer uses the modules above; none of these are in the menu).
if (check == "plate1") buckle_plate();
if (check == "plate2") frame_plate();
if (check == "plate3") phrase_plate();
// single-colour pieces in plate position, for exporting STL sets (check_k picks the inlay)
if (check == "frame_base" && fd > 0) translate([-xc, -H / 2, plate_t]) frame_body();
if (check == "frame_accent" && check_k < frame_accents) translate([-xc, -H / 2, plate_t]) accent_solid(check_k);
if (check == "phrase_base" && swap) translate([-xc, -H / 2, phrase_t]) phrase_piece_plate();
if (check == "phrase_text" && swap) translate([-xc, -H / 2, phrase_t]) phrase_piece_text();
if (check == "phrase_fitted" && swap) { phrase_piece_plate(); phrase_piece_text(); }
if (check == "body") body();
if (check == "assembly") assembly();
if (check == "frame_fitted" && fd > 0) { frame_body(); for (k = [0 : 1 : frame_accents - 1]) accent_solid(k); }
if (check == "lettering") lettering();

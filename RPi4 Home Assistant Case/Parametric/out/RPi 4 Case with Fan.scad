// Raspberry Pi 4 case for Home Assistant, with a 25 to 50 mm fan in the lid. Customizable
// version for MakerWorld's Parametric Model Maker: snap-fit or screws, vents, feet,
// wall-mount holes. Without a fan, use RPi 4 Case without Fan.scad from the same listing.
//
// Generated from cad/case.scad by cad/make_variants.py; edit that file, not this one.
// A rebuild of the three fixed versions beside this folder, measured from their meshes. Based on
// "HomeAssistant RPi 4 case" by user_4235115671 on MakerWorld, CC BY-SA 4.0.
//
// Two coordinate frames are used:
//   Base: as assembled. X along the board (SD card at -X, USB and Ethernet at +X), Y across
//         it (USB-C, HDMI and audio at -Y), Z up from the table.
//   Lid:  as printed, top face down on the bed at Z = 0 and the opening facing up. This is
//         the assembled lid turned over about Y, so lid X = -base X.

/* [Case] */
// How the lid is held on. Snap-fit: the Pi sits on four pins and the lid clicks onto the base. Screws: four screws go up through the base and the Pi into the lid.
lid_fastening = "snap"; // [snap:Snap-fit, screws:Four screws]
// Raised feet lift the floor 2.5 mm so air can reach the floor vents
feet = true;
// Two countersunk holes in the floor, 40 mm apart, for screwing the base to a wall
wall_mount_holes = false;
// Extra room above the board in mm, for a heatsink or HAT (the fan's thickness is added on top of this)
extra_headroom = 0; // [0:0.5:25]

/* [Vents] */
// Slots in the top of the lid
top_vents = true;
// Slots in two walls of the lid
side_vents = true;
// Slots in the floor
base_vents = true;

/* [Fan] */
// Fan size. The lid gets taller by the fan's thickness. A 50 mm fan sits off-center, between the lid posts.
fan = 30; // [25:25 mm, 30:30 mm, 40:40 mm, 50:50 mm]
// Fan thickness in mm
fan_thickness = 7; // [4:0.5:16]
// Clips: the fan snaps into a cradle under the lid, no screws. Screws: four holes at the fan's standard spacing.
fan_mount = "clips"; // [clips:Clip-in cradle, screws:Screw holes]
// Opening over the fan. Screw mounting always uses rings.
fan_grill = "logo"; // [logo:Home Assistant logo, rings:Rings]

/* [Colors] */
lid_color = "#41BDF5"; // color
base_color = "#FFFFFF"; // color

/* [Screws] */
// Diameter of the screw holes in the lid posts and base. 2.9 is the original size.
screw_hole = 2.9; // [1.8:0.1:3.4]

/* [Hidden] */
logo = false;
logo_color = "#FFFFFF";
$fn = 64;
check = "";   // local checks only: lid, inlay, base, plate1, plate2, assembly

// ---- shell (all sizes in mm)
len_x = 93;  wid_y = 62.3;  corner_r = 3;
wall = 1.4;  deck = 1.42;  top_fillet = 1;
in_x = len_x - 2 * wall;  in_y = wid_y - 2 * wall;  in_r = corner_r - wall;
base_lid_h = 24.62;                           // lid height with no fan and no extra headroom
snap = lid_fastening == "snap";
fan_on = fan > 0;
fan_h = fan_on ? fan_thickness : 0;
lid_h = base_lid_h + extra_headroom + fan_h;
grown = lid_h - base_lid_h;
board_top = lid_h - 5.2;                      // lid Z of the board's top face; the posts end here

// ---- board mounting holes. Base frame; the lid uses the same points with X negated.
holes = [[-37.9, 22.95], [20.1, 22.95], [-37.9, -26.05], [20.1, -26.05]];
post_d = 6;
post_fillet = fan >= 40 ? 0.8 : 2;            // lid posts: a smaller foot leaves room for a large fan

// ---- base
foot_h = feet ? 2.5 : 0;
flange_t = 1;  plug_t = 1;
floor_top = foot_h + flange_t + plug_t;
rim_z = foot_h + flange_t;                    // the lid's rim rests here
plug_x = 89.8;  plug_y = 59.1;
peg_h = 2.5;  standoff_h = 2.4;
layer = 0.2;                                  // layer height the counterbore steps are cut for

// ---- fan (lid frame)
fan_x = fan == 50 ? 8.9 : 0;                  // 50 mm only fits between the posts
fan_y = fan >= 40 ? -1.55 : 0;                // 40 and 50 mm sit on the board's center line
fan_clips = fan_on && fan_mount == "clips";
fan_logo = fan_clips && fan_grill == "logo";
fan_half = fan / 2 + 0.2;
fan_hole_pitch = fan == 25 ? 20 : fan == 30 ? 24 : fan == 40 ? 32 : 40;
fan_hole_d = fan == 50 ? 4.3 : 3.2;
show_logo = logo && !fan_on;

logo_pts = [
    [3.93, -6], [4.39, -6.11], [9.14, -1.36], [-3.13, -1.36], [-3.4, -1.82], [-3.8, -2.26], [-4.37, -2.68], [-4.75, -2.87],
    [-5.36, -3.05], [-5.9, -3.09], [-6.39, -3.06], [-7.03, -2.88], [-7.46, -2.67], [-7.82, -2.42], [-8.29, -1.97], [-8.57, -1.56],
    [-8.76, -1.19], [-8.95, -0.55], [-8.99, 0.21], [-8.87, 0.88], [-8.57, 1.56], [-8.07, 2.21], [-7.46, 2.67], [-6.71, 2.99],
    [-5.9, 3.09], [-5.23, 3.02], [-4.75, 2.87], [-4.33, 2.66], [-3.8, 2.26], [-3.5, 1.94], [-3.13, 1.36], [14.36, 1.36],
    [9.59, 6.13], [8.93, 5.98], [8.48, 5.96], [7.97, 6.02], [7.46, 6.17], [7.02, 6.39], [6.56, 6.71], [6.2, 7.09],
    [5.91, 7.5], [5.6, 8.25], [5.49, 9.06], [5.58, 9.8], [5.7, 10.18], [5.91, 10.62], [6.42, 11.27], [7.02, 11.73],
    [7.77, 12.04], [8.58, 12.15], [9.2, 12.09], [9.71, 11.94], [10.14, 11.73], [10.5, 11.48], [10.88, 11.12], [11.26, 10.62],
    [11.44, 10.24], [11.6, 9.74], [11.68, 9.06], [11.66, 8.71], [11.51, 8.05], [17.64, 1.92], [17.63, 16.03], [17.52, 16.56],
    [17.33, 16.99], [16.95, 17.47], [16.52, 17.8], [15.9, 18.05], [15.38, 18.11], [1.68, 18.11], [1.12, 18.05], [0.43, 17.89],
    [-0.33, 17.62], [-0.96, 17.32], [-1.62, 16.9], [-2.07, 16.51], [-16.98, 1.6], [-17.29, 1.21], [-17.57, 0.57], [-17.64, -0.04],
    [-17.57, -0.58], [-17.31, -1.19], [-17.06, -1.52], [-2.07, -16.51], [-1.56, -16.94], [-0.95, -17.32], [-0.23, -17.66], [0.43, -17.89],
    [1.2, -18.06], [1.79, -18.11], [15.47, -18.11], [15.87, -18.06], [16.3, -17.91], [16.86, -17.56], [17.07, -17.35], [17.44, -16.78],
    [17.58, -16.37], [17.64, -15.96], [17.64, -1.36], [12.98, -1.36], [6.35, -7.99], [6.53, -8.69], [6.55, -9.16], [6.49, -9.67],
    [6.34, -10.18], [6.13, -10.62], [5.71, -11.17], [5.42, -11.44], [5.01, -11.73], [4.52, -11.96], [3.73, -12.14], [2.97, -12.11],
    [2.45, -11.98], [1.89, -11.73], [1.43, -11.4], [1.07, -11.03], [0.78, -10.62], [0.47, -9.87], [0.36, -9.2], [0.4, -8.57],
    [0.53, -8.05], [0.78, -7.5], [1.11, -7.04], [1.48, -6.67], [1.89, -6.39], [2.64, -6.07], [3.31, -5.97]
];
logo_depth = 0.98;

// ---------------------------------------------------------------- helpers
module rrect(l, w, r) {
    hull() for (sx = [-1, 1], sy = [-1, 1]) translate([sx * (l / 2 - r), sy * (w / 2 - r)]) circle(r);
}
module box(x0, x1, y0, y1, z0, z1) { translate([x0, y0, z0]) cube([x1 - x0, y1 - y0, z1 - z0]); }
// a round column with a fillet where it meets the surface it stands on
module column(d, h, fillet) {
    r = d / 2;
    rotate_extrude() difference() {
        polygon([[0, 0], [r + fillet, 0], [r + fillet, fillet], [r, fillet], [r, h], [0, h]]);
        translate([r + fillet, fillet]) circle(fillet);
    }
}
module logo_2d() { polygon(logo_pts); }

// ---------------------------------------------------------------- lid (lid frame)
module lid_outer() {
    n = 6;
    for (i = [0 : n - 1]) hull() for (k = [i, i + 1]) {
        a = 90 * k / n;
        inset = top_fillet * (1 - sin(a));
        translate([0, 0, top_fillet * (1 - cos(a))]) linear_extrude(0.001)
            rrect(len_x - 2 * inset, wid_y - 2 * inset, corner_r - inset);
    }
    translate([0, 0, top_fillet]) linear_extrude(lid_h - top_fillet) rrect(len_x, wid_y, corner_r);
}

// a slot with round ends through a wall; along is the wall's own axis
module wall_slot(z0, z1) {
    hull() for (z = [z0 + 1, z1 - 1]) translate([0, 0, z]) rotate([90, 0, 0]) cylinder(d = 2, h = wall + 1, center = true);
}
side_slot_z0 = board_top - 13.61 - 2.5 * min(1, grown / 7);
side_slot_z1 = board_top - 1.11;

module port_cuts() {
    c = wall + 0.3;      // how far a cut reaches in from the outside face
    // USB, USB and Ethernet, on the lid's -X wall
    box(-len_x / 2 - 1, -len_x / 2 + c, -28.1, -13.0, board_top - 16.1, board_top);
    box(-len_x / 2 - 1, -len_x / 2 + c, -10.1, 5.0, board_top - 16.1, board_top);
    box(-len_x / 2 - 1, -len_x / 2 + c, 7.9, 24.5, board_top - 13.9, board_top);
    // audio, HDMI, HDMI and USB-C, on the -Y wall
    translate([-12.6, -wid_y / 2 - 1, board_top - 3.1]) rotate([-90, 0, 0]) cylinder(d = 6.2, h = c + 1);
    box(-1.9, 5.7, -wid_y / 2 - 1, -wid_y / 2 + c, board_top - 3.5, board_top + 0.5);
    box(11.6, 19.2, -wid_y / 2 - 1, -wid_y / 2 + c, board_top - 3.5, board_top + 0.5);
    box(25.6, 34.8, -wid_y / 2 - 1, -wid_y / 2 + c, board_top - 3.4, board_top);
    // SD card, a notch in the rim of the +X wall
    box(len_x / 2 - c, len_x / 2 + 1, -9.5, 5.5, lid_h - 4.31, lid_h + 1);
}

module vent_cuts() {
    if (top_vents) for (x = [23, 27.5, 32, 36.5], s = [-1, 1])
        if (!fan_on || abs(s * x - fan_x) >= fan / 2 + 4)
            translate([s * x, 0, -1]) linear_extrude(deck + 2) hull() for (y = [-14, 14]) translate([0, y]) circle(d = 2);
    if (side_vents) {
        for (x = [-35 : 5 : 35]) translate([x, wid_y / 2 - wall / 2, 0]) wall_slot(side_slot_z0, side_slot_z1);
        for (y = [-20 : 5 : 20]) translate([len_x / 2 - wall / 2, y, 0]) rotate(90) wall_slot(side_slot_z0, side_slot_z1);
    }
}

module snap_windows() {
    for (sx = [-1, 1], sy = [-1, 1]) translate([sx * 22.5, sy * (wid_y / 2 - wall / 2), lid_h - 2.55])
        cube([6.6, wall + 1, 1.8], center = true);
}

module fan_grill_2d() {
    if (fan_logo) scale(0.8 * fan / 30) logo_2d();
    else difference() {
        circle(d = fan - 2);
        circle(d = fan * 0.34);
        for (a = [45, 135]) rotate(a) square([fan, 1.8], center = true);
        difference() { circle(d = fan * 0.68 + 1.8); circle(d = fan * 0.68 - 1.8); }
    }
}
module fan_cuts() {
    translate([fan_x, fan_y, -1]) linear_extrude(deck + 2) fan_grill_2d();
    if (!fan_clips) for (sx = [-1, 1], sy = [-1, 1])
        translate([fan_x + sx * fan_hole_pitch / 2, fan_y + sy * fan_hole_pitch / 2, -1]) cylinder(d = fan_hole_d, h = deck + 2);
}
// Cradle measured from the 30 mm fan lid: a fixed lip on one side, two springy barbs on the
// other, and a low stop at each end.
module fan_cradle() {
    t = fan_thickness + 0.25;
    cx = fan * 8 / 30;
    translate([fan_x, fan_y, deck]) {
        for (s = [-1, 1]) {
            box(s * cx - 3, s * cx + 3, -fan_half - 1.6, -fan_half, 0, t + 1.2);
            box(s * cx - 3, s * cx + 3, -fan_half - 0.01, -fan_half + 0.9, t, t + 1.2);
            box(s * cx - 3.5, s * cx + 3.5, fan_half + 0.05, fan_half + 0.85, 0, t + 1.3);
            translate([s * cx + 3.5, 0, 0]) rotate([0, -90, 0]) linear_extrude(7)
                polygon([[t, fan_half + 0.06], [t, fan_half - 0.55], [t + 1.3, fan_half + 0.06]]);
            box(s * fan_half + (s > 0 ? 0 : -1.6), s * fan_half + (s > 0 ? 1.6 : 0), -4, 4, 0, 3.5);
        }
    }
}

module lid() {
    difference() {
        union() {
            difference() {
                lid_outer();
                translate([0, 0, deck]) linear_extrude(lid_h) rrect(in_x, in_y, in_r);
            }
            for (h = holes) translate([-h[0], h[1], deck - 0.01]) column(post_d, board_top - deck + 0.01, post_fillet);
            if (fan_clips) fan_cradle();
        }
        for (h = holes) translate([-h[0], h[1], deck]) cylinder(d = screw_hole, h = lid_h);
        port_cuts();
        vent_cuts();
        if (snap) snap_windows();
        if (fan_on) fan_cuts();
        if (show_logo) translate([0, 0, -1]) linear_extrude(logo_depth + 1) logo_2d();
    }
}
module logo_inlay() { if (show_logo) linear_extrude(logo_depth) logo_2d(); }

// ---------------------------------------------------------------- base (base frame)
module sd_recess_2d() { translate([-len_x / 2 - 1, -9.5]) square([5.5, 15]); }

module feet_solid() {
    linear_extrude(foot_h) {
        intersection() {
            rrect(len_x, wid_y, corner_r);
            for (s = [-1, 1]) translate([-len_x / 2, s > 0 ? 24.15 : -wid_y / 2]) square([len_x, 7]);
        }
        // center rail, with a bracket around the SD card recess
        polygon([[46.5, -4.5], [46.5, 4.5], [-38, 4.5], [-38, 7.5], [-46.5, 7.5], [-46.5, 5.5], [-42, 5.5],
                 [-42, -9.5], [-46.5, -9.5], [-46.5, -11.5], [-38, -11.5], [-38, -4.5]]);
    }
}

module floor_solid() {
    difference() {
        union() {
            translate([0, 0, foot_h]) linear_extrude(flange_t) rrect(len_x, wid_y, corner_r);
            translate([0, 0, rim_z]) linear_extrude(plug_t) rrect(plug_x, plug_y, corner_r);
        }
        translate([0, 0, foot_h - 1]) linear_extrude(flange_t + plug_t + 2) sd_recess_2d();
        // a notch under the lid's rim to pry it off
        if (snap) box(-6, 6, wid_y / 2 - 1.2, wid_y / 2 + 1, foot_h + 0.3, rim_z + 1);
        if (base_vents) for (x = [-30, -25, -15, -10, -5, 0, 5, 10, 15, 25, 30, 35], s = [-1, 1])
            box(x - 1.25, x + 1.25, s > 0 ? 4 : -25.15, s > 0 ? 25.15 : -4, foot_h, floor_top + 1);
    }
}

module wall_mount_cuts() {
    for (s = [-1, 1]) translate([s * 20, 0, 0]) {
        translate([0, 0, -1]) cylinder(d = 4, h = floor_top + 2);
        translate([0, 0, floor_top - 2]) cylinder(d1 = 4, d2 = 8, h = 2.001);
    }
}

// snap-fit: a pin through each board hole, and four hooks that catch the lid's windows
module peg() {
    column(post_d, peg_h, 1);
    translate([0, 0, peg_h]) cylinder(d = 2.3, h = 0.95);
    translate([0, 0, peg_h + 0.95]) cylinder(d1 = 2.3, d2 = 1.5, h = 0.45);
}
module snap_tab() {
    rotate([90, 0, 90]) linear_extrude(6, center = true)
        polygon([[28.05, 0], [29.55, 0], [29.55, 0.75], [30.85, 1.86], [30.85, 2.05], [30.7, 2.2], [28.05, 2.2]]);
}

// screws: the head sits in a counterbore under each standoff. Straight above the counterbore
// the standoff would start in mid-air, so two layers step in first: a slot, then a square.
bore_d = 5.8;
module screw_cuts() {
    gap = max(3, screw_hole + 0.1);
    translate([0, 0, -1]) cylinder(d = bore_d, h = floor_top + 1);
    translate([0, 0, floor_top - 1]) linear_extrude(layer + 1) intersection() {
        circle(d = bore_d - 0.02);                    // a hair inside the counterbore and wider than
        square([bore_d + 1, gap + 0.02], center = true);   // the square, so no two cut faces coincide
    }
    translate([0, 0, floor_top - 1]) linear_extrude(2 * layer + 1) square(gap, center = true);
    cylinder(d = screw_hole, h = floor_top + standoff_h + 1);
}

module base() {
    difference() {
        union() {
            if (feet) feet_solid();
            floor_solid();
            // the column fillets are trimmed where they would hang over the edge of the floor
            intersection() {
                for (h = holes) translate([h[0], h[1], floor_top - 0.01])
                    if (snap) peg(); else column(post_d, standoff_h + 0.01, 1);
                linear_extrude(floor_top + 10) rrect(plug_x, plug_y, corner_r);
            }
            if (snap) for (sx = [-1, 1]) translate([sx * 22.5, 0, floor_top - 0.01]) {
                snap_tab();
                mirror([0, 1, 0]) snap_tab();
            }
        }
        if (!snap) for (h = holes) translate([h[0], h[1], 0]) screw_cuts();
        if (wall_mount_holes) wall_mount_cuts();
    }
}

// ---------------------------------------------------------------- plates
// The customizer builds one plate per mw_plate_N() module, with the origin at the middle of
// the build plate. The lid and base have their own colors, so each gets its own plate.
//   Plate 1: the lid, top face down, with the logo inlay in its first layers.
//   Plate 2: the base.
module lid_plate() {
    color(lid_color) lid();
    color(logo_color) logo_inlay();
}
module base_plate() { color(base_color) base(); }
module assembly() {
    base_plate();
    translate([0, 0, rim_z + lid_h]) rotate([0, 180, 0]) lid_plate();
}

module mw_plate_1() { lid_plate(); }
module mw_plate_2() { base_plate(); }
module mw_assembly_view() { assembly(); }

// Local checks only (the customizer uses the modules above; none of these are in the menu).
if (check == "lid") lid();
if (check == "inlay") logo_inlay();
if (check == "base") base();
if (check == "plate1") lid_plate();
if (check == "plate2") base_plate();
if (check == "assembly") assembly();

// Holder that stands on the round pan of a milligram scale and holds a small zip bag
// upright with its mouth open, so the bag can be tared and filled with both hands free.
// Made for an AWS Gemini Pro 100 g scale (35 mm pan) and 1.5 x 2, 2 x 2 and 2 x 3 inch bags.
//
// The way the bag is held follows "Adjustable Ziplock Bag Holder" by ProtoNovice on
// MakerWorld (https://makerworld.com/en/models/1278672): an arm outside each wall of the
// bag and a clip that pinches the wall to the arm. This model is drawn from scratch and
// shares no geometry with it.
//
// Parts, laid out for printing with no supports:
//   base    skirt on the bed, as it is used
//   rails   two, lying on their backs with the groove up
//   blades  two, lying on their wide face, each with its clip beside it on a thin strap
//
// How a bag is held: the bag stands between two posts, one outside the middle of each
// wall. The strip of each wall above the zipper is laid against the top of its post and
// a clip is pushed down over both. The zipper rib ends up just under the clip, so the
// wall cannot be pulled down through it. Each clip is tied to its blade by a thin strap
// printed flat on the bed, so it cannot be lost.
//
// How it adjusts: each post is a rail with a blade that slides up out of it and clicks
// into place every few millimeters, so the top of the post can be set to the height of
// the bag. Each rail plugs into one of a row of sockets in the base, so the two posts
// can be set closer together or further apart, which is how far the mouth is opened.

/* [Scale] */
// Diameter of the round weighing pan (mm)
pan_diameter = 35; // [20:0.1:80]
// Extra room between the pan and the skirt, on the diameter (mm)
pan_fit = 0.4; // [0.1:0.05:1.5]
// How far the skirt reaches down past the edge of the pan (mm). It must not touch the scale under the pan.
skirt_depth = 2.5; // [0.5:0.1:8]
// Height of the floor above the pan (mm)
floor_height = 5; // [3:0.5:40]

/* [Bags] */
// Height of the shortest bag (mm). A 2 inch bag is about 51. The posts end just below its top edge when pushed all the way down.
short_bag_height = 51; // [30:1:120]
// How far the posts pull up (mm). 25 reaches a 3 inch bag.
post_travel = 25; // [0:2.5:40]
// Distance between the height clicks (mm)
click_step = 2.5; // [2:0.5:5]
// Smallest distance between the two posts (mm). This is how far the mouth is held open at its middle.
smallest_opening = 8; // [4:0.5:20]
// Number of sockets on each side. Each one out adds twice the socket spacing to the opening; moving one post only adds half of that.
sockets_per_side = 3; // [1:1:3]
// Height of the strip of bag above the zipper (mm). The clip grips this strip.
lip_height = 5; // [2:0.5:12]

/* [Fits] */
// Room around the blade in the rail (mm)
slide_fit = 0.2; // [0.1:0.05:0.4]
// Room around the foot of the rail in its socket, on each dimension (mm)
socket_fit = 0.15; // [0:0.05:0.4]
// How far the click bump stands into the blade's notches (mm)
click_depth = 0.45; // [0.2:0.05:0.8]
// How much narrower the clip is than the blade it pinches (mm). More grips harder.
clip_grip = 0.2; // [0:0.05:0.5]
// Thickness of the clip's two legs (mm)
clip_leg = 1.0; // [0.8:0.05:1.6]
// Length of the strap that ties each clip to its blade (mm)
strap_length = 22; // [12:1:40]
// Thickness of the strap (mm). Two layers.
strap_thickness = 0.32; // [0.2:0.02:0.6]
// Loose spare clips to print as well
spare_clips = 0; // [0:1:4]

/* [Build] */
// Thickness of the tube (mm)
wall = 1.2; // [0.8:0.05:2.4]
// Thickness of the floor (mm)
floor_thickness = 1.2; // [0.8:0.1:3]

/* [Hidden] */
// "plate" lays the parts out for printing; "assembled" shows them as used, for pictures
show = "plate";
// For the assembled view: how far the blades are pulled up, and which socket each rail is in
extend = 0;
socket_a = 0;
socket_b = 0;
$fa = 2;
$fs = 0.3;
eps = 0.01;

r_in = (pan_diameter + pan_fit) / 2;
r_out = r_in + wall;
top = skirt_depth + floor_height;      // top face of the floor
seat = 1.5;                            // width of the cone the pan edge sits against

// Posts. Heights are measured from the deck, the top of the socket bar, where the bag stands.
socket_depth = 6;
deck = top + socket_depth;
blade_w = 10;                          // wide face of the blade
blade_t = 1.6;
rail_back = 1.2;                       // wall behind the blade, which carries the click tongue
rail_t = rail_back + blade_t + slide_fit;
rail_w = blade_w + 2 * slide_fit + 2.6;
foot_w = blade_w;                      // the foot of the rail that goes in a socket
groove_start = 2;                      // the blade stands on the end of the groove
blade_len = short_bag_height - 1 - groove_start;
min_overlap = 13;                      // blade left in the rail when pulled all the way up
rail_h = groove_start + post_travel + min_overlap;
bump_h = rail_h - 4;                   // height of the click bump
tongue_len = 12;
tongue_w = 4;
slit = 0.6;
socket_pitch = rail_t + socket_fit + 1.2;
bar_w = foot_w + socket_fit + 4;
bar_half = smallest_opening / 2 + sockets_per_side * socket_pitch + 0.3;

clip_len = 8;
clip_back = 1.2;
clip_gap = blade_t - clip_grip;
strap_w = 2.5;

module base() {
    rotate_extrude() {
        // tube
        translate([r_in, 0]) square([wall, top]);
        // seat: a 45 degree cone the edge of the pan sits against, which also centers it
        polygon([[r_in + eps, skirt_depth], [r_in - seat, skirt_depth + seat],
                 [r_in - seat, skirt_depth + seat + 1], [r_in + eps, skirt_depth + seat + 1]]);
        // floor
        translate([0, top - floor_thickness]) square([r_out, floor_thickness]);
    }
    // socket bar across the floor; the bag stands on it
    difference() {
        intersection() {
            translate([-bar_w / 2, -bar_half, top - eps]) cube([bar_w, 2 * bar_half, socket_depth + eps]);
            cylinder(r = r_out, h = deck + 1);
        }
        for (s = [-1, 1], i = [0 : sockets_per_side - 1])
            translate([-(foot_w + socket_fit) / 2,
                       s > 0 ? socket_y(i) : -socket_y(i) - rail_t - socket_fit, top])
                cube([foot_w + socket_fit, rail_t + socket_fit, socket_depth + 1]);
    }
}

// Inner face of socket i on +Y
function socket_y(i) = smallest_opening / 2 + i * socket_pitch;

// Rail in its own frame: back face at y = 0, the face toward the bag at y = rail_t,
// z = 0 at the deck. A dovetail groove holds the blade; a tongue cut in the back wall
// carries a bump that clicks into the blade's notches.
module rail() {
    gw = blade_w + 2 * slide_fit;
    gd = blade_t + slide_fit;
    difference() {
        union() {
            translate([-rail_w / 2, 0, 0]) cube([rail_w, rail_t, rail_h]);
            translate([-foot_w / 2, 0, -socket_depth + 0.2]) cube([foot_w, rail_t, socket_depth]);
        }
        translate([0, 0, groove_start]) linear_extrude(rail_h)
            polygon([[-gw / 2, rail_back], [gw / 2, rail_back],
                     [gw / 2 - gd, rail_t + eps], [-gw / 2 + gd, rail_t + eps]]);
        // slits around the tongue, fixed at the bottom, free at the top
        for (s = [-1, 1])
            translate([s * (tongue_w + slit) / 2 - slit / 2, -eps, bump_h + 1.5 - tongue_len])
                cube([slit, rail_back + 2 * eps, tongue_len]);
        translate([-tongue_w / 2 - slit, -eps, bump_h + 1.5 - slit])
            cube([tongue_w + 2 * slit, rail_back + 2 * eps, slit]);
    }
    translate([-tongue_w / 2, 0, 0]) rotate([90, 0, 90]) linear_extrude(tongue_w)
        polygon([[rail_back - eps, bump_h - 0.8], [rail_back - eps, bump_h + 0.8],
                 [rail_back + slide_fit / 2 + click_depth, bump_h]]);
}

// Blade in the rail's frame, pushed all the way down. A dovetail strip with a row of
// notches on its wide face. With tether, the clip stands beside the top of the blade, joined
// to it by a strap that lies in the plane of the wide face, which is the bed when printed.
module blade(tether = false) {
    y0 = rail_back + slide_fit / 2;
    if (tether) {
        zs = groove_start + blade_len - lip_height - 3.5;   // just under where the clip sits
        xc = blade_w / 2 + strap_length + clip_gap / 2 + clip_leg;
        translate([blade_w / 2 - 0.5, y0, zs]) cube([strap_length + 0.8, strap_thickness, strap_w]);
        translate([xc, y0, zs + 5]) rotate([-90, 0, 0]) clip();
    }
    difference() {
        translate([0, 0, groove_start]) linear_extrude(blade_len)
            polygon([[-blade_w / 2, y0], [blade_w / 2, y0],
                     [blade_w / 2 - blade_t, y0 + blade_t], [-blade_w / 2 + blade_t, y0 + blade_t]]);
        for (k = [0 : floor(post_travel / click_step)])
            translate([-blade_w / 2 - 1, 0, 0]) rotate([90, 0, 90]) linear_extrude(blade_w + 2)
                polygon([[y0 - eps, bump_h - k * click_step - 0.9], [y0 - eps, bump_h - k * click_step + 0.9],
                         [y0 + click_depth + 0.2, bump_h - k * click_step]]);
    }
}

// Clip profile: u across the blade, v down from the outside of the back. A fin on the back to hold it by.
module clip_profile() {
    hw = clip_gap / 2;
    tip = clip_back + lip_height;
    polygon([[-hw - clip_leg, 0], [hw + clip_leg, 0], [hw + clip_leg, tip], [hw + 0.5, tip],
             [hw, tip - 1], [hw, clip_back], [-hw, clip_back], [-hw, tip - 1],
             [-hw - 0.5, tip], [-hw - clip_leg, tip]]);
    translate([-0.6, -4]) square([1.2, 4 + eps]);
}

module clip() {
    linear_extrude(clip_len) clip_profile();
}

// A whole post in the rail's frame, with the blade pulled up by e and a clip on it
module post(e) {
    rail();
    translate([0, 0, e]) {
        blade();
        translate([0, rail_back + slide_fit / 2 + blade_t / 2, groove_start + blade_len + clip_back])
            multmatrix([[0, 0, -1, clip_len / 2], [1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 0, 1]]) clip();
    }
}

module assembled() {
    base();
    translate([0, socket_y(socket_a) + rail_t + socket_fit / 2, deck]) mirror([0, 1, 0]) post(extend);
    rotate(180) translate([0, socket_y(socket_b) + rail_t + socket_fit / 2, deck]) mirror([0, 1, 0]) post(extend);
}

module plate() {
    base();
    // rails on their backs, blades on their wide faces
    for (i = [0, 1]) {
        translate([r_out + 4 + rail_w / 2 + i * (rail_w + 4), rail_h / 2 - socket_depth / 2, 0])
            rotate([90, 0, 0]) rail();
    }
    // blades back to back, each with its clip and strap on the outer side
    for (m = [0, 1])
        translate([-r_out - 12 - strap_length - blade_w - 2, blade_len / 2 + groove_start, -rail_back - slide_fit / 2])
            mirror([m, 0, 0]) translate([blade_w / 2 + 2, 0, 0]) rotate([90, 0, 0]) blade(tether = true);
    if (spare_clips > 0)
        for (i = [0 : spare_clips - 1])
            translate([(i - (spare_clips - 1) / 2) * (clip_gap + 2 * clip_leg + 4), -r_out - 10, 0]) clip();
}

if (show == "assembled") assembled();
else plate();

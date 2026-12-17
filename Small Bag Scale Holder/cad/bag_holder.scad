// Holder that stands on the round pan of a milligram scale and holds a small zip bag
// upright with its mouth open, so the bag can be tared and filled with both hands free.
// Made for an AWS Gemini Pro 100 g scale (35 mm pan) and 1.5 x 2, 2 x 2 and 2 x 3 inch bags.
//
// The idea of an arm outside each wall of the bag that grips the wall near its top edge
// follows "Adjustable Ziplock Bag Holder" by ProtoNovice on MakerWorld
// (https://makerworld.com/en/models/1278672). This model is drawn from scratch and
// shares no geometry with it.
//
// Parts, laid out for printing with no supports:
//   base    skirt on the bed, as it is used
//   rails   two, lying on their backs, channel up
//   blades  two, lying on their side
//
// How a bag is held: the bag stands between two posts, one outside the middle of each
// wall. The top of each post is a hook: it turns over the top edge of the bag wall and
// comes back down inside the bag as a springy finger. A nib at the end of the finger
// closes the gap to the post to less than the thickness of the zipper rib. The top edge
// of the wall and its half of the zipper sit in the pocket above the nib, so the wall
// hangs by its zipper and cannot be pulled down or in. There are no loose parts.
//
// How it adjusts: each post is a rail with a blade that slides up out of it and clicks
// into place every few millimeters, so the hook can be set to the height of the bag.
// Each rail plugs into one of a row of sockets in the base, which lean outward, so the two posts can be set
// closer together or further apart, which is how far the mouth is opened.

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
// Height of the shortest bag (mm). A 2 inch bag is about 51. The hooks sit at its top edge when the posts are pushed all the way down.
short_bag_height = 51; // [30:1:120]
// How far the posts pull up (mm). 25 reaches a 3 inch bag.
post_travel = 25; // [0:2.5:40]
// Distance between the height clicks (mm)
click_step = 2.5; // [2:0.5:5]
// Smallest distance between the two walls of the bag at the hooks, with the posts pushed down (mm). This is how far the mouth is held open at its middle.
smallest_opening = 14; // [7:0.5:24]
// How far the posts lean outward from upright (degrees). The bag is closed at the bottom and open at the top, so the posts spread toward the top.
post_lean = 6; // [0:1:12]
// Number of sockets on each side. Moving both posts out one socket adds twice the socket spacing to the opening; moving one adds the spacing.
sockets_per_side = 2; // [1:1:2]

/* [Hook] */
// Height of the strip of bag above the zipper (mm)
lip_height = 5; // [2:0.5:12]
// Height of the zipper rib (mm)
zipper_height = 3; // [1.5:0.5:6]
// Gap between the nib and the post (mm). More than the bag film, less than one wall's half of the zipper.
nib_gap = 0.3; // [0.2:0.05:0.8]
// Depth of the pocket the top edge and the zipper sit in (mm)
pocket = 1.5; // [1:0.1:3]
// Thickness of the springy finger (mm)
finger = 0.8; // [0.6:0.05:1.2]

/* [Fits] */
// Room around the blade in the rail (mm)
slide_fit = 0.2; // [0.1:0.05:0.4]
// Room around the foot of the rail in its socket, on each dimension (mm)
socket_fit = 0.15; // [0:0.05:0.4]
// How far the click bump stands into the blade's notches (mm). More holds the blade up harder.
click_depth = 0.8; // [0.4:0.05:1.1]

/* [Build] */
// Thickness of the tube (mm)
wall = 1.2; // [0.8:0.05:2.4]
// Thickness of the floor (mm)
floor_thickness = 1.2; // [0.8:0.1:3]

/* [Hidden] */
// "plate" lays the parts out for printing; "assembled" shows them as used, for pictures
show = "plate";
// For the build script: "all", or one part of the plate: "base", "rail1", "rail2", "blade1", "blade2"
part = "all";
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
blade_w = 10;
blade_t = 2;
rail_back = 1.2;                       // wall behind the blade, which carries the click tongue
rail_lip = 0.8;                        // how far the rail stands in front of the blade
rail_t = rail_back + blade_t + slide_fit + rail_lip;
chan_half = blade_w / 2 + blade_t + slide_fit;   // half width of the channel at its floor
rail_w = 2 * chan_half + 2;
foot_w = blade_w;                      // the foot of the rail that goes in a socket
groove_start = 2;                      // the blade stands on the end of the groove
hook_top = short_bag_height - 1;       // inside of the top of the hook, blades down
hook_drop = lip_height + zipper_height + 1;   // from there down to the nib
min_overlap = 11;                      // blade left in the rail when pulled all the way up
rail_h = min(groove_start + post_travel + min_overlap, hook_top - hook_drop - 2.5);
bump_h = rail_h - 4;                   // height of the click bump
bump_out = slide_fit / 2 + click_depth;   // how far the bump stands out of the back wall
notch_depth = click_depth - 0.15;         // shallower than the bump, so the tongue always presses
bump_up = 0.9;                            // length of the gentle slope, which the blade rides when pulled up
bump_dn = 0.5;                            // length of the steep slope, which holds the blade up
tongue_len = 12;
tongue_w = 4;
slit = 0.6;
blade_front = rail_back + slide_fit / 2 + blade_t;   // in the rail's frame
socket_pitch = rail_t + socket_fit + 1.2;
bar_w = foot_w + socket_fit + 4;
bar_half = socket_y(sockets_per_side - 1) + rail_t + socket_fit + 1.5;

// Inner face of socket i on +Y, at the deck. The bag wall rests on the nib, nib_gap in front of the blade.
// The sockets lean with the posts, so at the deck they are closer in than the hooks are.
function socket_y(i) = smallest_opening / 2 - (rail_t - blade_front) - nib_gap
    - (hook_top - hook_drop) * tan(post_lean) + i * socket_pitch;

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
        // sockets, leaning outward about their inner edge at the deck
        for (s = [0, 1], i = [0 : sockets_per_side - 1])
            intersection() {
                mirror([0, s, 0]) translate([0, socket_y(i), deck]) rotate([-post_lean, 0, 0])
                    translate([-(foot_w + socket_fit) / 2, 0, -socket_depth - 2])
                        cube([foot_w + socket_fit, rail_t + socket_fit, socket_depth + 4]);
                translate([-50, -50, top]) cube([100, 100, 50]);
            }
    }
}

// Rail in its own frame: back face at y = 0, the face toward the bag at y = rail_t,
// z = 0 at the deck. The channel is a dovetail: its sides lean in at 45 degrees over the
// front corners of the blade, which holds the blade in and lets the rail print on its
// back with nothing hanging in the air. A tongue cut in the back wall carries a bump
// that clicks into the blade's notches.
module rail() {
    ch = rail_t - rail_back;
    difference() {
        union() {
            translate([-rail_w / 2, 0, 0]) cube([rail_w, rail_t, rail_h]);
            translate([-foot_w / 2, 0, -socket_depth + 0.2]) cube([foot_w, rail_t, socket_depth]);
        }
        // dovetail channel for the blade
        translate([0, 0, groove_start]) linear_extrude(rail_h)
            polygon([[-chan_half, rail_back], [chan_half, rail_back],
                     [chan_half - ch - eps, rail_t + eps], [-chan_half + ch + eps, rail_t + eps]]);
        // slits around the tongue, fixed at the bottom, free at the top
        for (s = [-1, 1])
            translate([s * (tongue_w + slit) / 2 - slit / 2, -eps, bump_h + 1.5 - tongue_len])
                cube([slit, rail_back + 2 * eps, tongue_len]);
        translate([-tongue_w / 2 - slit, -eps, bump_h + 1.5 - slit])
            cube([tongue_w + 2 * slit, rail_back + 2 * eps, slit]);
    }
    translate([-tongue_w / 2, 0, 0]) rotate([90, 0, 90]) linear_extrude(tongue_w)
        polygon([[rail_back - eps, bump_h - bump_up - 0.25], [rail_back + bump_out, bump_h - 0.25],
                 [rail_back + bump_out, bump_h + 0.25], [rail_back - eps, bump_h + 0.25 + bump_dn]]);
}

// Blade in the rail's frame, pushed all the way down: a flat strip with a row of notches
// on its back face and the hook at its top. Drawn as one outline, seen from the side.
module blade() {
    yb = rail_back + slide_fit / 2;    // back face
    yf = blade_front;                  // face toward the bag
    T = hook_top;
    N = T - hook_drop;                 // height of the nib's flat top face
    translate([-blade_w / 2, 0, 0]) rotate([90, 0, 90]) linear_extrude(blade_w) difference() {
        union() {
            // strip
            translate([yb, groove_start]) square([blade_t, T + 1 - groove_start]);
            // over the top edge of the bag
            translate([yb, T]) square([blade_t + pocket + finger, 1]);
            // finger, with the nib at its end: flat on top to stop the zipper, sloped
            // underneath so the zipper can be pushed up past it
            polygon([[yf + pocket, T + eps], [yf + pocket + finger, T + eps],
                     [yf + pocket + finger, N - 0.4], [yf + pocket + finger + 0.4, N - 0.4 - pocket],
                     [yf + pocket, N - 0.4 - pocket + 0.2], [yf + nib_gap, N - 0.4], [yf + nib_gap, N],
                     [yf + pocket, N]]);
        }
        // notches for the click bump
        for (k = [0 : floor(post_travel / click_step)])
            translate([0, bump_h - k * click_step])
                polygon([[yb - eps, -bump_up - 0.3], [yb + notch_depth, -0.35], [yb + notch_depth, 0.35],
                         [yb - eps, 0.3 + bump_dn]]);
    }
}

// A whole post in the rail's frame, with the blade pulled up by e
module post(e) {
    rail();
    translate([0, 0, e]) blade();
}

module assembled() {
    base();
    for (m = [0, 1]) mirror([0, m, 0])
        translate([0, socket_y(m == 0 ? socket_a : socket_b), deck]) rotate([-post_lean, 0, 0])
            translate([0, rail_t + socket_fit / 2, 0]) mirror([0, 1, 0]) post(extend);
}

// Lays a part that stands along Z on its side, along X, centered on the origin
module on_side(len, w) {
    translate([len / 2, 0, w / 2]) rotate([0, -90, 0]) children();
}

module plate() {
    if (part == "all" || part == "base") base();
    for (i = [0, 1]) {
        if (part == "all" || part == str("rail", i + 1))
        translate([socket_depth / 2 - rail_h / 2, r_out + 4 + rail_w / 2 + i * (rail_w + 4), 0])
            rotate([90, 0, 90]) rail();
        if (part == "all" || part == str("blade", i + 1))
        translate([0, -r_out - 6 - rail_t - i * (rail_t + pocket + finger + 5), 0])
            on_side(hook_top, blade_w) blade();
    }
}

if (show == "assembled") assembled();
else plate();

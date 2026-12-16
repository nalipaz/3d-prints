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
//   holder  skirt on the bed, posts up, as it is used
//   clips   lying on their side
//   riser   standing on end; it lies between the posts under bags shorter than the posts
//
// How a bag is held: the bag stands between two flat posts, one outside the middle of
// each wall. The strip of each wall above the zipper is laid against the top of its post
// and a clip is pushed down over both. The zipper rib ends up just under the clip, so
// the wall cannot be pulled down through it. The posts are a fixed distance apart, and
// that distance is how far the mouth is opened. The sides of the bag are left free, so
// the corners of the mouth are not forced.

/* [Scale] */
// Diameter of the round weighing pan (mm)
pan_diameter = 35; // [20:0.1:80]
// Extra room between the pan and the skirt, on the diameter (mm)
pan_fit = 0.4; // [0.1:0.05:1.5]
// How far the skirt reaches down past the edge of the pan (mm). It must not touch the scale under the pan.
skirt_depth = 2.5; // [0.5:0.1:8]
// Height of the bag floor above the pan (mm)
floor_height = 5; // [3:0.5:40]

/* [Bags] */
// How far apart the two walls of the bag are held at the middle of the mouth (mm). Keep it small: the corners of a small bag tear if the mouth is pulled wide.
mouth_opening = 12; // [6:0.5:30]
// Height of the tallest bag (mm). A 3 inch bag is about 76. The posts end just below its top edge.
tall_bag_height = 76; // [30:1:130]
// Height of the shorter bag (mm). A 2 inch bag is about 51. The riser lifts it to the top of the posts. 0 leaves the riser out.
short_bag_height = 51; // [0:1:120]
// Height of the strip of bag above the zipper (mm). The clip grips this strip.
lip_height = 5; // [2:0.5:12]

/* [Clips] */
// Number of clips to print. Two are used.
clip_count = 3; // [2:1:6]
// How much narrower the clip is than the post it pinches (mm). More grips harder.
clip_grip = 0.2; // [0:0.05:0.5]
// Thickness of the clip's two legs (mm)
clip_leg = 1.0; // [0.8:0.05:1.6]

/* [Build] */
// Width of the posts (mm)
post_width = 10; // [6:0.5:20]
// Thickness of the posts (mm)
post_thickness = 1.6; // [1.2:0.1:3]
// Thickness of the tube and the riser walls (mm)
wall = 1.2; // [0.8:0.05:2.4]
// Thickness of the floor (mm)
floor_thickness = 1.2; // [0.8:0.1:3]

/* [Hidden] */
// "plate" lays the parts out for printing; "assembled" shows them as used, for pictures
show = "plate";
$fa = 2;
$fs = 0.3;
eps = 0.01;

r_in = (pan_diameter + pan_fit) / 2;
r_out = r_in + wall;
top = skirt_depth + floor_height;      // top face of the floor
seat = 1.5;                            // width of the cone the pan edge sits against
post_h = tall_bag_height - 1;          // posts above the floor
y_in = mouth_opening / 2;              // inner face of a post
rib = 5;                               // depth of the stiffening rib at the floor
clip_len = post_width - 2;
clip_back = 1.2;
clip_gap = post_thickness - clip_grip;
riser_h = short_bag_height > 0 ? post_h + 1 - short_bag_height : 0;
riser_w = mouth_opening - 1;
riser_len = 2 * sqrt(r_out * r_out - riser_w * riser_w / 4) - 4;

module body() {
    rotate_extrude() {
        // tube
        translate([r_in, 0]) square([wall, top]);
        // seat: a 45 degree cone the edge of the pan sits against, which also centers it
        polygon([[r_in + eps, skirt_depth], [r_in - seat, skirt_depth + seat],
                 [r_in - seat, skirt_depth + seat + 1], [r_in + eps, skirt_depth + seat + 1]]);
        // floor
        translate([0, top - floor_thickness]) square([r_out, floor_thickness]);
    }
}

// One post on +Y: a flat blade with a rib up its outer face that stops short of the clip.
module post() {
    z0 = top - floor_thickness;
    z1 = top + post_h;
    t = post_thickness;
    // blade, thinned a little at the top edge so the clip starts easily
    translate([post_width / 2, 0, 0]) rotate([0, -90, 0]) linear_extrude(post_width)
        polygon([[z0, y_in], [z1 - 1, y_in], [z1, y_in + 0.3], [z1, y_in + t - 0.3],
                 [z1 - 1, y_in + t], [z0, y_in + t]]);
    // rib
    rib_top = z1 - lip_height - clip_back - 4;
    translate([wall / 2, 0, 0]) rotate([0, -90, 0]) linear_extrude(wall)
        polygon([[z0, y_in + t - eps], [rib_top, y_in + t - eps], [z0, y_in + t + rib]]);
}

// Clip profile: u across the post, v down from the outside of the back. A fin on the back to hold it by.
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

// A clip seated on the +Y post
module clip_on_post() {
    translate([0, y_in + post_thickness / 2, top + post_h + clip_back])
        multmatrix([[0, 0, -1, clip_len / 2], [1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 0, 1]]) clip();
}

// Riser: a rectangular tube. Printed on end, used lying on the floor between the posts.
module riser() {
    linear_extrude(riser_len) difference() {
        square([riser_w, riser_h], center = true);
        square([riser_w - 2 * wall, riser_h - 2 * wall], center = true);
    }
}

module holder() {
    body();
    for (a = [0, 180]) rotate(a) post();
}

module plate() {
    holder();
    for (i = [0 : clip_count - 1])
        translate([r_out + 6 + lip_height, (i - (clip_count - 1) / 2) * (clip_gap + 2 * clip_leg + 4), 0])
            rotate(90) clip();
    if (riser_h > 2 * wall + 1)
        translate([-r_out - 4 - riser_w / 2, 0, 0]) riser();
}

module assembled() {
    holder();
    for (a = [0, 180]) rotate(a) clip_on_post();
    if (riser_h > 2 * wall + 1)
        translate([-riser_len / 2, 0, top + riser_h / 2]) rotate([90, 0, 90]) riser();
}

if (show == "assembled") assembled();
else plate();

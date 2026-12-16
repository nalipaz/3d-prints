// Holder that stands on the round pan of a milligram scale and holds a small zip bag
// upright with its mouth open, so the bag can be tared and filled with both hands free.
// Made for an AWS Gemini Pro 100 g scale (35 mm pan) and 1.5 x 2, 2 x 2 and 2 x 3 inch bags.
//
// Modeled in print orientation, which is also how it is used: the skirt ring on the bed,
// posts up. No supports. The floor bridges across the inside of the tube.
//
// How a bag is held: each bag width has a pair of posts with a V groove facing the
// middle. At the floor the grooves are a little further apart than the bag is wide, so
// the bottom seam lies flat. The posts lean in, and at the top they are closer together
// than the bag is wide, which pushes the two sides of the bag toward each other and
// makes the mouth open into an eye shape. Nothing sits inside the bag.
//
// The two pairs of posts are at right angles: the wide bag goes in along X, the narrow
// one along Y.

/* [Scale] */
// Diameter of the round weighing pan (mm)
pan_diameter = 35; // [20:0.1:80]
// Extra room between the pan and the skirt, on the diameter (mm)
pan_fit = 0.4; // [0.1:0.05:1.5]
// How far the skirt reaches down past the edge of the pan (mm). It must not touch the scale under the pan.
skirt_depth = 2.5; // [0.5:0.1:8]
// Height of the bag floor above the pan (mm). Raise it if the wide parts have to clear something around the pan.
floor_height = 5; // [3:0.5:40]

/* [Bags] */
// Width of the wider bag, measured flat across the outside (mm). 2 inch bags are about 51.
bag_a_width = 51; // [20:0.5:90]
// Width of the narrower bag (mm). 1.5 inch bags are about 38. 0 leaves this pair of posts out.
bag_b_width = 38; // [0:0.5:70]
// Gap between the grooves at the top, as a share of the bag width. Lower opens the mouth wider.
squeeze = 0.82; // [0.6:0.01:0.98]
// Height of the posts above the floor (mm). A little less than the height of the shortest bag.
post_height = 46; // [15:1:90]
// Extra room between the grooves at the floor, over the bag width (mm)
edge_play = 1.0; // [0:0.1:3]

/* [Build] */
// Thickness of the tube and the post walls (mm). 1.2 is three lines from a 0.4 mm nozzle.
wall = 1.2; // [0.8:0.05:2.4]
// Thickness of the floor (mm)
floor_thickness = 1.2; // [0.8:0.1:3]
// Length of each side of the V groove (mm)
groove_arm = 4.0; // [2:0.1:8]
// Half angle of the V groove (degrees)
groove_angle = 40; // [20:1:60]

/* [Hidden] */
$fa = 2;
$fs = 0.3;
eps = 0.01;

r_in = (pan_diameter + pan_fit) / 2;
r_out = r_in + wall;
top = skirt_depth + floor_height;      // top face of the floor
seat = 1.5;                            // width of the cone the pan edge sits against
apex = wall / 2 / sin(groove_angle);   // from the arm centerlines' corner to the inside corner of the groove
tab_w = 2 * groove_arm * sin(groove_angle) + wall + 1;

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

module v_profile() {
    for (s = [-1, 1])
        hull() {
            circle(d = wall);
            rotate(180 + s * groove_angle) translate([groove_arm, 0]) circle(d = wall);
        }
}

// One post on +X, with the tab and gusset that carry it where it stands outside the tube.
module post(width) {
    half_bottom = (width + edge_play) / 2 + apex;
    half_top = squeeze * width / 2 + apex;
    k = (half_top - half_bottom) / post_height;
    z0 = top - floor_thickness;
    translate([half_bottom, 0, z0])
        multmatrix([[1, 0, k, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
            linear_extrude(post_height + floor_thickness) v_profile();

    x0 = sqrt(r_out * r_out - tab_w * tab_w / 4) - 0.2;
    x1 = half_bottom + wall / 2 + 0.6;
    if (x1 > x0) {
        translate([x0, -tab_w / 2, z0]) cube([x1 - x0, tab_w, floor_thickness]);
        intersection() {
            translate([0, tab_w / 2, 0]) rotate([90, 0, 0]) linear_extrude(tab_w)
                polygon([[x0, z0 + eps], [x1, z0 + eps], [x0, z0 - (x1 - x0)]]);
            translate([0, -tab_w, 0]) cube([x1 + 1, 2 * tab_w, top]);
        }
    }
}

module station(width) {
    for (a = [0, 180]) rotate(a) post(width);
}

module holder() {
    body();
    station(bag_a_width);
    if (bag_b_width > 0) rotate(90) station(bag_b_width);
}

holder();

// AA-sized organizer for LR44 / AG13 button cells, with a spring grip on every cell.
// A remix of "LR44 / AG13 Button Cell Battery Organizer-AA Sized" by j3Dh on MakerWorld
// (https://makerworld.com/en/models/1095005), CC BY-NC-SA. Same outside shape, pocket
// layout and print orientation, redrawn so the cells are held instead of resting loose.
//
// Modeled in print orientation: the holder lies on its side on a narrow flat, the
// pockets open to the front and back, and the length runs along X. No supports.
//
// How a cell is held: the rail on the bed has one spring tongue per pocket with a
// bump at its tip. The bump pushes the cell up into a shallow seat in the top rail.
// To go in or out, the cell has to push the tongue down far enough to clear the
// edges of the seat, so it clicks in and does not slide out on its own.

/* [Cells] */
// Number of cells the holder takes
cells = 6; // [1:1:6]
// Largest cell diameter that is gripped (mm). The cells this was made for measure 11.43; an LR44 can be up to 11.6, and 0.1 larger than this still goes in.
cell_diameter_max = 11.5; // [10:0.05:13]
// Smallest cell diameter that is still gripped (mm)
cell_diameter_min = 11.35; // [10:0.05:13]
// Gap between dividers (mm). The cells this was made for measure 5.3 high and were slightly loose in the original's 5.3; an LR44 can be up to 5.4.
pocket_height = 5.3; // [4:0.05:6.5]

/* [Grip] */
// Depth of the seat in the top rail (mm). Deeper holds harder and takes more force to load.
seat_depth = 0.2; // [0:0.02:0.4]
// How far the smallest cell pushes the spring down once seated (mm)
spring_preload = 0.15; // [0:0.05:0.5]
// Thickness of the spring tongue (mm). 0.68 is four layers at 0.16 mm with a 0.2 mm first layer. A first print at 0.52 held the cells too lightly.
tongue_thickness = 0.68; // [0.36:0.04:1]
// Width of the spring tongue (mm)
tongue_width = 2.6; // [2:0.1:3.4]
// Width of the slits around the tongue (mm)
slit = 0.45; // [0.4:0.05:0.8]

/* [Body] */
// Diameter of the holder (mm). An AA cell is 13.5 to 14.5.
body_diameter = 14.2; // [13.5:0.1:14.5]
// Length with the button on the end (mm). An AA cell is 49.2 to 50.5.
length = 49.95; // [40:0.05:51]
// Height of the button on the positive end (mm). 0 for none.
button_height = 1.0; // [0:0.1:1.5]
// Diameter of the button (mm)
button_diameter = 5.5; // [3:0.1:6]
// How much of the round side is cut flat to sit on the bed (mm). The flat has to be wider than the tongue and its slits.
bed_flat = 0.4; // [0.1:0.05:0.6]
// Thickness of the top rail above the seat (mm)
top_rail = 0.95; // [0.8:0.05:1.5]
// Thickness of the end caps (mm)
end_cap = 2.0; // [1.2:0.1:4]
// Thickness of the dividers between cells (mm)
divider = 2.0; // [2:0.1:4]
// Width of a divider at its narrowest (mm)
divider_waist = 2.0; // [1.2:0.1:6]

/* [Label] */
// Text raised on the button end. Empty for none.
label = "LR44";
// Height of the letters (mm)
label_size = 2.4; // [1.5:0.1:3]

/* [Hidden] */
// Diameter of a cell drawn in the first pocket for checking the fit; 0 for none.
show_cell = 0;
// Cut the model open along its length to see the springs.
cutaway = false;

$fa = 3;
$fs = 0.2;
eps = 0.01;

R = body_diameter / 2;
axis_z = R - bed_flat;                 // bed is z = 0
H = 2 * R - bed_flat;
body_len = length - button_height;

seat_r = cell_diameter_max / 2 + 0.05;
seat_top = H - top_rail;               // a seated cell touches here
seat_z = seat_top - seat_r;
lip_z = seat_top - seat_depth;         // underside of the top rail beside the seat
floor_z = lip_z - cell_diameter_max - 0.2;   // top of the rail on the bed; 0.2 spare for a sagging bridge
bump_top = seat_top - cell_diameter_min + spring_preload;
bump_h = bump_top - tongue_thickness;

pitch = pocket_height + divider;
pockets_len = cells * pocket_height + (cells - 1) * divider;
web = body_len - 2 * end_cap - pockets_len;   // spare length, left solid under the top cap

// spring tongue, measured along X from the start of its pocket
root_in = 1.1;                          // the tongue starts this far under the divider before its pocket
tip_x = pocket_height - 0.6;
bump_x = tip_x - 0.9;
bump_len = 1.6;
notch_h = 0.8;                          // air between the tongue and the divider above it
cut_w = tongue_width / 2 + slit;        // half width of everything cut for the tongue
flat_w = sqrt(R * R - axis_z * axis_z); // half width of the flat on the bed

// dividers narrow to a waist between the rails
pocket_mid = (floor_z + lip_z) / 2;
pocket_half = (lip_z - floor_z) / 2;
edge_y = sqrt(R * R - pow(lip_z - axis_z, 2)) - 0.2;
scallop_a = edge_y - divider_waist / 2;
scallop_r = (scallop_a * scallop_a + pocket_half * pocket_half) / (2 * scallop_a);
scallop_y = divider_waist / 2 + scallop_r;
lead_in = 0.5;                          // chamfer on the divider edges

assert(cell_diameter_min <= cell_diameter_max, "cell_diameter_min is larger than cell_diameter_max");
assert(web >= 0, "The cells do not fit in this length: use fewer cells, a thinner divider or a shorter pocket");
assert(floor_z >= 0.8, "No room for the rail on the bed: use a larger body_diameter or a thinner top_rail");
assert(floor_z - tongue_thickness >= 0.2, "tongue_thickness is too large for the rail it is cut from");
assert(flat_w - cut_w >= 0.5, "The flat on the bed is too narrow for the tongue: raise bed_flat or narrow tongue_width");
assert(bump_h > 0.2, "The spring bump has no height: raise spring_preload or lower cell_diameter_min");
assert(root_in + 0.8 <= min(divider, end_cap), "divider and end_cap must be at least 1.9 mm for the spring to anchor");

function pocket_x(i) = end_cap + i * pitch;

// cylinder along X from x0, length l, radius r1 at the start and r2 at the end
module xcyl(x0, l, r1, r2, y = 0, z = 0) {
    translate([x0, y, z]) rotate([0, 90, 0]) cylinder(h = l, r1 = r1, r2 = r2);
}

module blank() {
    c = 0.3;
    intersection() {
        translate([0, 0, axis_z]) rotate([0, 90, 0]) rotate_extrude()
            polygon([[0, 0], [R - c, 0], [R, c], [R, body_len - c], [R - c, body_len], [0, body_len]]);
        translate([-1, -R - 1, 0]) cube([body_len + 2, 2 * R + 2, H + 1]);
    }
}

module pocket(i) {
    x0 = pocket_x(i);
    translate([x0, -R - 1, floor_z]) cube([pocket_height, 2 * R + 2, lip_z - floor_z]);
    // the seat in the top rail
    intersection() {
        xcyl(x0, pocket_height, seat_r, seat_r, 0, seat_z);
        translate([x0, -R, pocket_mid]) cube([pocket_height, 2 * R, H]);
    }
}

// narrows the dividers and the web to a waist, with chamfered edges to lead a cell in
module scallops() {
    x0 = end_cap;
    x1 = body_len - end_cap;
    faces = [for (i = [0 : cells - 1]) each [[pocket_x(i), -1], [pocket_x(i) + pocket_height, 1]]];
    intersection() {
        translate([x0, -R - 1, floor_z]) cube([x1 - x0, 2 * R + 2, lip_z - floor_z]);
        for (s = [-1, 1]) {
            xcyl(x0, x1 - x0, scallop_r, scallop_r, s * scallop_y, pocket_mid);
            for (f = faces)
                if (f[0] < x0 + eps || f[0] > x1 - eps) { }  // an end cap has no waist to chamfer
                else if (f[1] > 0) xcyl(f[0], lead_in, scallop_r + lead_in, scallop_r, s * scallop_y, pocket_mid);
                else xcyl(f[0] - lead_in, lead_in, scallop_r, scallop_r + lead_in, s * scallop_y, pocket_mid);
        }
    }
}

// everything cut out of the rail on the bed to leave one spring tongue
module tongue_cut(i) {
    x0 = pocket_x(i);
    // thin the rail down to the tongue, in the pocket and under the divider before it
    translate([x0 - eps, -cut_w, tongue_thickness]) cube([tip_x + slit + eps, 2 * cut_w, floor_z - tongue_thickness + eps]);
    translate([x0 - root_in, -cut_w, tongue_thickness]) cube([root_in, 2 * cut_w, notch_h]);
    // slits down both sides and around the tip
    for (s = [-1, 1])
        translate([x0 - root_in, s > 0 ? tongue_width / 2 : -cut_w, -1]) cube([root_in + tip_x + slit, slit, 1 + tongue_thickness + eps]);
    translate([x0 + tip_x, -cut_w, -1]) cube([slit, 2 * cut_w, 1 + tongue_thickness + eps]);
    // round ends on the slits at the root, so the bending does not start at a sharp corner
    for (s = [-1, 1])
        translate([x0 - root_in, s * (tongue_width + slit) / 2, -1]) cylinder(h = 1 + tongue_thickness + eps, r = 0.8 * slit);
}

module bump(i) {
    intersection() {
        translate([pocket_x(i) + bump_x, 0, tongue_thickness - eps])
            scale([bump_len / 2, tongue_width / 2, bump_h + eps]) sphere(r = 1, $fn = 64);
        translate([0, -R, tongue_thickness - eps]) cube([body_len, 2 * R, H]);
    }
}

module button() {
    if (button_height > 0)
        xcyl(body_len - eps, button_height + eps, button_diameter / 2, button_diameter / 2 - 0.25, 0, axis_z);
}

// label on the button end, curved over the button
module end_label() {
    n = len(label);
    r = button_diameter / 2 + 0.5;
    step = 1.0 * label_size / (r + label_size / 2) * 180 / PI;
    h = button_height > 0 ? min(button_height, 0.6) : 0.6;
    if (n > 0)
        translate([body_len - eps, 0, axis_z]) rotate([90, 0, 90]) linear_extrude(h + eps)
            for (i = [0 : n - 1])
                rotate(-(i - (n - 1) / 2) * step) translate([0, r])
                    text(label[i], size = label_size, font = "Liberation Sans:style=Bold", halign = "center");
}

module holder() {
    difference() {
        blank();
        for (i = [0 : cells - 1]) { pocket(i); tongue_cut(i); }
        scallops();
    }
    for (i = [0 : cells - 1]) bump(i);
    button();
    end_label();
}

module organizer() {
    translate([-length / 2, 0, 0]) {
        difference() {
            holder();
            if (cutaway) translate([-1, -R - 2, -1]) cube([length + 2, R + 2, H + 2]);
        }
        if (show_cell > 0)
            color("silver") xcyl(pocket_x(0) + 0.05, pocket_height - 0.1, show_cell / 2, show_cell / 2, 0, seat_top - show_cell / 2);
    }
}

organizer();

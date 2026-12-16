// AA-sized organizer for LR44 / AG13 button cells that clips each cell in place.
// The size of an AA battery, so it stores wherever AA batteries do. Made after the
// cells sat loose in a print of "LR44 / AG13 Button Cell Battery Organizer-AA Sized"
// by j3Dh on MakerWorld (https://makerworld.com/en/models/1095005). This model is
// drawn from scratch and shares no geometry with it.
//
// Modeled in print orientation: the holder lies on a narrow flat with the pockets
// facing up, and the length runs along X. No supports.
//
// How a cell is held: each pocket is a trough with two springy side walls, like a
// broom clip. The walls are a little closer together than the cell is wide and they
// wrap slightly past its widest point, so a cell snaps in from above and is squeezed
// from both sides and pressed down into the trough. A slot in the back of each
// pocket lets a cell be pushed out again.

/* [Cells] */
// Number of cells the holder takes
cells = 6; // [1:1:6]
// Diameter of the cells (mm). Measure a few. An LR44 can be up to 11.6.
cell_diameter = 11.43; // [10:0.01:13]
// Gap between dividers (mm). The cells this was made for are 5.3 high and were loose in a 5.3 gap.
pocket_height = 5.25; // [4:0.05:6.5]

/* [Grip] */
// How much narrower the trough is than the cell (mm). The walls spring apart by this much to hold a seated cell.
squeeze = 0.13; // [0:0.01:0.4]
// How far the walls wrap past the widest point of the cell (degrees). More makes a harder snap.
wrap_angle = 12; // [4:1:20]
// Thickness of the springy walls (mm). 0.84 is two lines from a 0.4 mm nozzle.
wall = 0.84; // [0.6:0.02:1.4]
// Width of the cuts that let each pocket's walls move on their own (mm)
slit = 0.5; // [0.4:0.05:0.8]
// Length of the push-out slot in the back of each pocket, across the holder (mm). 0 for none.
slot_length = 5.0; // [0:0.5:7]
// Width of the push-out slot, along the holder (mm)
slot_width = 3.6; // [2:0.1:4.5]

/* [Body] */
// Diameter of the end caps (mm). An AA cell is 13.5 to 14.5.
body_diameter = 14.2; // [13.5:0.1:14.5]
// Length with the button on the end (mm). An AA cell is 49.2 to 50.5.
length = 49.95; // [40:0.05:51]
// Height of the button on the positive end (mm). 0 for none.
button_height = 1.0; // [0:0.1:1.5]
// Diameter of the button (mm)
button_diameter = 5.5; // [3:0.1:6]
// How much of the round side is cut flat to sit on the bed (mm)
bed_flat = 0.4; // [0.1:0.05:0.6]
// Thickness of the dividers between cells (mm)
divider = 2.0; // [1.6:0.1:4]

/* [Label] */
// Text raised on the button end. Empty for none.
label = "LR44";
// Height of the letters (mm)
label_size = 2.4; // [1.5:0.1:3]

/* [Hidden] */
// Draw a cell of the set diameter in the first pocket, for checking the fit.
show_cell = false;
// Cut the model open across the first pocket.
cutaway = false;

$fa = 3;
$fs = 0.2;
eps = 0.01;

R = body_diameter / 2;
axis_z = R - bed_flat;                  // bed is z = 0
H = 2 * R - bed_flat;
body_len = length - button_height;

cell_r = cell_diameter / 2;
trough_r = cell_r - squeeze / 2;        // inside radius of the trough at rest
arm_r = trough_r + wall;                // outside radius of the springy walls
root_z = axis_z - trough_r * cos(45);   // the walls are free above this height
lip_y = trough_r * cos(wrap_angle);     // half width of the mouth at rest
lip_z = axis_z + trough_r * sin(wrap_angle);
divider_r = trough_r - 0.5;             // dividers stand clear of the walls
lead_in = 0.4;

pitch = pocket_height + divider;
pockets_len = cells * pocket_height + (cells - 1) * divider;
end_cap = (body_len - pockets_len) / 2; // spare length is shared between the two caps

assert(end_cap >= 1.5, "The cells do not fit in this length: use fewer cells, a thinner divider or a shorter pocket");
assert(arm_r <= R, "The walls stick out past the body: use a thinner wall or a larger body_diameter");
assert(axis_z - trough_r >= 0.8, "The floor of the trough is too thin: use a larger body_diameter");
assert(divider >= slit + 1, "divider is too thin for the cut between pockets");

function pocket_x(i) = end_cap + i * pitch;

// cylinder along X from x0, length l, radius r1 at the start and r2 at the end
module xcyl(x0, l, r1, r2, y = 0, z = 0) {
    translate([x0, y, z]) rotate([0, 90, 0]) cylinder(h = l, r1 = r1, r2 = r2);
}

// extrude a 2D shape drawn in (y, z) along X
module along_x(x0, l) {
    translate([x0, 0, 0]) rotate([90, 0, 90]) linear_extrude(l) children();
}

// outline of an AA cell lying on its flat
module envelope_2d() {
    intersection() {
        translate([0, axis_z]) circle(r = R);
        translate([-R - 1, 0]) square([2 * R + 2, H + 1]);
    }
}

// everything of the envelope below the height where the walls come free
module root_2d() {
    intersection() {
        envelope_2d();
        translate([-R - 1, 0]) square([2 * R + 2, root_z]);
    }
}

// cross-section of a pocket: a solid root with two thin walls rising from it
module trough_2d() {
    difference() {
        union() {
            root_2d();
            intersection() {
                translate([0, axis_z]) circle(r = arm_r);
                translate([-R - 1, 0]) square([2 * R + 2, H + 1]);
            }
        }
        translate([0, axis_z]) circle(r = trough_r);
        // open top, with the wall tops sloped to lead a cell in
        polygon([[lip_y, lip_z], [lip_y + 20, lip_z + 20], [-lip_y - 20, lip_z + 20], [-lip_y, lip_z]]);
    }
}

module end_caps() {
    c = 0.3;
    intersection() {
        translate([0, 0, axis_z]) rotate([0, 90, 0]) rotate_extrude()
            polygon([[0, 0], [R - c, 0], [R, c], [R, body_len - c], [R - c, body_len], [0, body_len]]);
        translate([-1, -R - 1, 0]) cube([body_len + 2, 2 * R + 2, H + 1]);
        union() {
            translate([-1, -R - 1, -1]) cube([1 + end_cap, 2 * R + 2, H + 2]);
            translate([body_len - end_cap, -R - 1, -1]) cube([end_cap + 1, 2 * R + 2, H + 2]);
        }
    }
}

// a disc between two cells, joined to the holder only below the free part of the walls
module divider_disc(x0) {
    r = divider_r;
    c = lead_in;
    along_x(x0, divider) root_2d();
    translate([x0, 0, axis_z]) rotate([0, 90, 0]) rotate_extrude()
        polygon([[0, 0], [r - c, 0], [r, c], [r, divider - c], [r - c, divider], [0, divider]]);
}

// cuts that separate each pocket's walls from the next pocket's and from the end caps
module slits() {
    xs = concat([end_cap, body_len - end_cap - slit],
                [for (i = [0 : 1 : cells - 2]) pocket_x(i) + pocket_height + (divider - slit) / 2]);
    for (x = xs) translate([x, -R - 1, root_z]) cube([slit, 2 * R + 2, H]);
}

module push_slot(i) {
    r = slot_width / 2;
    d = max(slot_length / 2 - r, 0);
    if (slot_length > 0)
        translate([pocket_x(i) + pocket_height / 2, 0, -1]) hull()
            for (s = [-1, 1]) translate([0, s * d, 0]) cylinder(h = axis_z, r = r);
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
        along_x(end_cap - eps, body_len - 2 * end_cap + 2 * eps) trough_2d();
        slits();
        for (i = [0 : cells - 1]) push_slot(i);
    }
    for (i = [0 : 1 : cells - 2]) divider_disc(pocket_x(i) + pocket_height);
    end_caps();
    button();
    end_label();
}

module organizer() {
    translate([-length / 2, 0, 0]) {
        difference() {
            holder();
            if (cutaway) translate([-1, -R - 2, -1]) cube([1 + pocket_x(0) + pocket_height / 2, 2 * R + 4, H + 2]);
        }
        if (show_cell)
            color("silver") xcyl(pocket_x(0) + 0.05, pocket_height - 0.1, cell_r, cell_r, 0, axis_z - trough_r + cell_r);
    }
}

organizer();

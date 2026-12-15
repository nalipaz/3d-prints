// Expanding roll holder that mounts a roll of wrap on a dispenser's rod.
// Enter the core and rod diameters; the hub, arms and flange size themselves to match.
// The defaults fit a Kirkland (Costco) cling wrap roll on a 10 mm rod. Made for the Jonakee
// wrap dispenser, whose own end holders are too small for that roll's wide core.
// Curved spring arms press outward against the inside of the cardboard core.
// Modeled in print orientation: flange on the bed, hub pointing up. No supports needed.

/* [Roll] */
// Inside diameter of the cardboard core (mm). Kirkland cling wrap measured 35.28.
core_diameter = 35.28; // [25:0.01:60]
// How far each arm is squeezed in when the roll is on (mm). More grips harder.
squeeze = 1.3; // [0.4:0.1:2.5]

/* [Spring arms] */
// Number of arms
arm_count = 3; // [3:1:4]
// Arm thickness (mm). Thicker is stiffer. 0 sizes it from the roll: 1.4 for the Kirkland roll.
arm_thickness = 0; // [0:0.1:2.4]
// Arm height, from the flange face (mm)
arm_height = 24; // [10:0.5:40]

/* [Rod fit] */
// Diameter of the dispenser's rod (mm)
rod_diameter = 10; // [6:0.05:16]
// How much smaller than the rod the grip fingers close, on the diameter (mm). More holds the rod harder. 0 leaves a plain sliding fit.
rod_grip = 0.6; // [0:0.1:1.2]
// Length of the grip fingers inside the hub (mm)
grip_length = 12; // [6:0.5:20]
// Extra room in the hole at the flange end, on the diameter (mm)
rod_clearance = 0.3; // [0.1:0.05:0.8]
// Width of two key slots beside the hole (mm). The stock holder has them, 5.17 wide and 15.70 across; a plain round rod does not need them. 0 leaves them out.
key_width = 0; // [0:0.05:10]
// Distance across both key slots (mm)
key_span = 15.9; // [0:0.05:17]
// Thickness of the ring at the flange end that the rod passes through (mm)
key_ring_thickness = 3; // [1.5:0.5:10]
// Inside diameter of the hub beyond the ring (mm). 0 sizes it from the rod and core: 17.6 for a 10 mm rod in the Kirkland roll.
hub_inside = 0; // [0:0.1:34]

/* [Body] */
// Flange diameter (mm). 0 makes it 9.6 mm wider than the core: 44.87 for the Kirkland roll, the same as the Jonakee holder.
flange_diameter = 0; // [0:0.01:90]
// Flange thickness (mm)
flange_thickness = 2; // [1.2:0.2:4]
// Overall length (mm). Stock 28.36.
total_length = 28.36; // [15:0.01:50]

/* [Plate] */
// How many holders to make. The dispenser takes two, one for each end of the roll.
copies = 2; // [1:1:4]

/* [Color] */
// Preview color
holder_color = "#f1ecd9"; // color

/* [Hidden] */
$fn = 128;
eps = 0.01;

free_r = core_diameter / 2 + squeeze;    // arm tips before the roll goes on
rod_hole = rod_diameter + rod_clearance;
grip_wall = 1.2;
hub_wall = 1.4;
arm_room = 5;                            // least radial room the arms need between hub and core
// The hub has to clear the grip sleeve inside it and leave room for the arms outside it.
hub_in_min = rod_hole + 2 * grip_wall + 1.6;
hub_in_max = 2 * (free_r - arm_room - hub_wall);
hub_in_auto = max(hub_in_min, min(max(rod_diameter + 7.6, 0.45 * core_diameter), hub_in_max));
hub_in = hub_inside > 0 ? hub_inside : hub_in_auto;
hub_r = hub_in / 2 + hub_wall;           // hub outside radius
fits = hub_in >= hub_in_min - 0.001 && free_r - hub_r >= arm_room - 0.001;
// Arms get thicker as they get longer, so big and small holders grip about as hard.
arm_t = arm_thickness > 0 ? arm_thickness : min(2.4, max(1.0, round(14 * (hub_r + free_r) / 29.14) / 10));
flange_d = flange_diameter > 0 ? flange_diameter : core_diameter + 9.59;
gap_deg = 35;                            // angle left between arms for a spoke
span_deg = 360 / arm_count - gap_deg;    // angle each arm wraps around the hub
ring_in = free_r + 0.8;                  // flange rim clears the relaxed arms
ring_out = max(flange_d / 2, ring_in + 2.4);
spoke_w = min(4, max(2.4, 0.22 * free_r));
lead_h = min(5, arm_height / 3);         // tapered lead-in at the top of the arms
lead_r = core_diameter / 2 - 1.6;
arm_h = min(arm_height, total_length);
grip_top = min(key_ring_thickness + grip_length, total_length);   // top of the grip fingers
grip_r = (rod_diameter - rod_grip) / 2;                           // inside radius where the fingers pinch

dbg = false;
if (dbg) echo(hub_in = hub_in, hub_r = hub_r, free_r = free_r, arm_t = arm_t, flange = 2 * ring_out, spoke_w = spoke_w, fits = fits);
if (ring_out > flange_d / 2 + eps)
    echo(str("Note: flange widened to ", 2 * ring_out, " mm so the rim clears the arms."));

// One arm, as a 2D spiral strip with round ends.
module arm_2d() {
    steps = 48;
    r0 = hub_r - arm_t / 2;
    r1 = free_r - arm_t / 2;
    function p(t) = let (r = r0 + (r1 - r0) * pow(t, 0.75), a = span_deg * t) [r * cos(a), r * sin(a)];
    for (i = [0 : steps - 1])
        hull() {
            translate(p(i / steps)) circle(d = arm_t, $fn = 24);
            translate(p((i + 1) / steps)) circle(d = arm_t, $fn = 24);
        }
}

// Hub and arms, with the inside corners at the arm roots rounded.
module hub_arms_2d() {
    offset(r = -0.8) offset(r = 0.8) {
        circle(r = hub_r);
        for (i = [0 : arm_count - 1]) rotate(i * 360 / arm_count) arm_2d();
    }
}

module flange_2d() {
    difference() {
        circle(r = ring_out);
        circle(r = ring_in);
    }
    // spokes sit in the gaps between one arm's tip and the next arm's root
    for (i = [0 : arm_count - 1])
        rotate(i * 360 / arm_count - gap_deg / 2)
            translate([hub_r - 1, -spoke_w / 2]) square([ring_in - hub_r + 2, spoke_w]);
}

module rod_hole_2d() {
    circle(d = rod_hole);
    if (key_width > 0 && key_span > rod_hole) square([key_width, key_span], center = true);
}

// Split sleeve inside the hub. It narrows toward the top, so its four fingers spring
// open when the rod goes through and hold the holder in place on the rod.
module rod_grip_sleeve() {
    z0 = key_ring_thickness - eps;
    difference() {
        rotate_extrude()
            polygon([[rod_hole / 2, z0], [rod_hole / 2 + grip_wall, z0],
                     [grip_r + grip_wall, grip_top - 1], [grip_r + grip_wall, grip_top],
                     [grip_r + 0.6, grip_top], [grip_r, grip_top - 1]]);
        for (a = [45, 135])
            rotate(a) translate([-rod_hole, -0.5, key_ring_thickness + 1]) cube([2 * rod_hole, 1, total_length]);
    }
}

module holder() {
    difference() {
        union() {
            // arms, tapered at the top so the core slides on
            intersection() {
                linear_extrude(arm_h) hub_arms_2d();
                rotate_extrude()
                    polygon([[0, 0], [free_r + 1, 0], [free_r + 1, arm_h - lead_h], [lead_r, arm_h], [0, arm_h]]);
            }
            cylinder(r = hub_r, h = total_length);
            linear_extrude(flange_thickness) flange_2d();
        }
        translate([0, 0, -eps]) linear_extrude(key_ring_thickness + 2 * eps) rod_hole_2d();
        translate([0, 0, key_ring_thickness]) cylinder(d = hub_in, h = total_length);
    }
    if (rod_grip > 0) rod_grip_sleeve();
}

pitch = 2 * ring_out + 4;
if (fits)
    color(holder_color)
        for (i = [0 : copies - 1]) translate([(i - (copies - 1) / 2) * pitch, 0, 0]) holder();
else {
    // The core is too small to fit a hub and arms around this rod. Show that instead of a broken part.
    need = ceil(10 * (2 * (hub_in_min / 2 + hub_wall + arm_room - squeeze))) / 10;
    echo(str("Core too small for this rod. Smallest core at these settings: ", need, " mm."));
    color("red") linear_extrude(1) {
        text("Core too small for this rod", size = 6, halign = "center", valign = "bottom");
        translate([0, -4]) text(str("Smallest core: ", need, " mm"), size = 6, halign = "center", valign = "top");
    }
}

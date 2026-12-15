// Expanding roll holder that mounts a Kirkland (Costco) cling wrap roll on a 10 mm rod.
// Made for the Jonakee wrap dispenser, whose own end holders are too small for that roll's wide core.
// Curved spring arms press outward against the inside of the cardboard core.
// Modeled in print orientation: flange on the bed, hub pointing up. No supports needed.

/* [Roll] */
// Inside diameter of the cardboard core (mm). Costco stretch wrap measured 35.28.
core_diameter = 35.28; // [25:0.01:60]
// How far each arm is squeezed in when the roll is on (mm). More grips harder.
squeeze = 1.3; // [0.4:0.1:2.5]

/* [Spring arms] */
// Number of arms
arm_count = 3; // [3:1:4]
// Arm thickness (mm). Thicker is stiffer.
arm_thickness = 1.4; // [1.2:0.1:2.4]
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
// Inside diameter of the hub beyond the keyed ring (mm). Stock 17.53.
hub_inside = 17.6; // [10:0.1:22]

/* [Body] */
// Flange diameter (mm). Stock 44.87.
flange_diameter = 44.87; // [30:0.01:80]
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

hub_r = hub_inside / 2 + 1.4;            // hub outside radius
free_r = core_diameter / 2 + squeeze;    // arm tips before the roll goes on
gap_deg = 35;                            // angle left between arms for a spoke
span_deg = 360 / arm_count - gap_deg;    // angle each arm wraps around the hub
ring_in = free_r + 0.8;                  // flange rim clears the relaxed arms
ring_out = max(flange_diameter / 2, ring_in + 2.4);
spoke_w = 4;
lead_h = min(5, arm_height / 3);         // tapered lead-in at the top of the arms
lead_r = core_diameter / 2 - 1.6;
arm_h = min(arm_height, total_length);
rod_hole = rod_diameter + rod_clearance;
grip_wall = 1.2;
grip_top = min(key_ring_thickness + grip_length, total_length);   // top of the grip fingers
grip_r = (rod_diameter - rod_grip) / 2;                           // inside radius where the fingers pinch

if (ring_out > flange_diameter / 2 + eps)
    echo(str("Note: flange widened to ", 2 * ring_out, " mm so the rim clears the arms."));

// One arm, as a 2D spiral strip with round ends.
module arm_2d() {
    steps = 48;
    r0 = hub_r - arm_thickness / 2;
    r1 = free_r - arm_thickness / 2;
    function p(t) = let (r = r0 + (r1 - r0) * pow(t, 0.75), a = span_deg * t) [r * cos(a), r * sin(a)];
    for (i = [0 : steps - 1])
        hull() {
            translate(p(i / steps)) circle(d = arm_thickness, $fn = 24);
            translate(p((i + 1) / steps)) circle(d = arm_thickness, $fn = 24);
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
        translate([0, 0, key_ring_thickness]) cylinder(d = hub_inside, h = total_length);
    }
    if (rod_grip > 0) rod_grip_sleeve();
}

pitch = 2 * ring_out + 4;
color(holder_color)
    for (i = [0 : copies - 1]) translate([(i - (copies - 1) / 2) * pitch, 0, 0]) holder();

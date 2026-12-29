// Expanding roll holder that mounts a roll of wrap on a dispenser's rod.
// Enter the core and rod diameters; the hub, arms and flange size themselves to match.
// The defaults fit a Kirkland (Costco) cling wrap roll on a 10 mm rod. Made for the Jonakee
// wrap dispenser, whose own end holders are too small for that roll's wide core.
// Curved spring arms press outward against the inside of the cardboard core.
// Modeled in print orientation: flange on the bed, hub pointing up. No supports needed.
// It also makes rod stops: blocks that fill the box's rod channel so the rod cannot roll forward
// when the dispenser hangs on a wall. "What to make" puts the holders, the stops or both on the plate.

/* [Part] */
// What to put on the plate. Rod stops are optional: they fill the box's rod channel so the rod stays put when the dispenser hangs on a wall.
part = "both"; // [both:Roll holders and rod stops, holders:Roll holders only, stops:Rod stops only]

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

/* [Rod stop] */
// Gap in the channel from the rod up to the box's top edge, measured with the rod in place (mm). Jonakee measured 35.82.
rod_to_rim = 35.82; // [12:0.01:80]
// Depth of the notch in the lid that closes over the channel (mm). Jonakee measured 9.76. 0 if the lid has none.
lid_notch_depth = 9.76; // [0:0.01:30]
// Width of the channel (mm). It has to be wider than the rod. Jonakee measured 10.96.
channel_width = 10.96; // [6.2:0.01:20]
// Thickness of the stop, along the rod (mm). Match how far the channel is cut into the wall. Jonakee measured 4.5.
stop_thickness = 4.5; // [3:0.1:20]
// How far each sprung side is pressed in by the channel (mm). More holds the stop harder.
stop_squeeze = 0.8; // [0:0.1:1.2]
// Room left for the rod along the channel (mm)
stop_play = 0.3; // [0:0.05:1.5]
// How many stops to make. The box has a channel at each end.
stop_copies = 2; // [1:1:4]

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

// ---- Rod stop ----
// Lies flat on the bed. The curved end sits against the rod, the two bowed sides press on the
// channel walls, and the narrow tip reaches into the lid's notch so the closed lid holds it in.
stop_body_w = channel_width - 0.3;
stop_body_l = rod_to_rim - stop_play;                      // from the rod to the box's top edge
stop_tip_w = stop_body_w - 0.6;
stop_wall = 1.8;
stop_end = 3;                                             // solid length at each end of the sprung part
stop_horn = min(2, rod_diameter / 5);                     // how far the curved end wraps the rod
stop_fits = channel_width >= rod_diameter + 0.1 && stop_body_l >= 2 * stop_end + 8;

module stop_side_2d(sx) {
    steps = 32;
    y0 = stop_end - 1;
    y1 = stop_body_l - stop_end + 1;
    bulge = channel_width / 2 + stop_squeeze - stop_body_w / 2;
    function p(t) = [sx * (stop_body_w / 2 - stop_wall / 2 + bulge * 4 * t * (1 - t)), y0 + (y1 - y0) * t];
    for (i = [0 : steps - 1])
        hull() {
            translate(p(i / steps)) circle(d = stop_wall, $fn = 16);
            translate(p((i + 1) / steps)) circle(d = stop_wall, $fn = 16);
        }
}

module stop_2d() {
    // end against the rod, curved to the rod
    difference() {
        translate([-stop_body_w / 2, -stop_horn]) square([stop_body_w, stop_end + stop_horn]);
        translate([0, -rod_diameter / 2 - 0.05]) circle(d = rod_diameter + 0.1);
    }
    // end at the box's top edge
    translate([-stop_body_w / 2, stop_body_l - stop_end]) square([stop_body_w, stop_end]);
    for (sx = [-1, 1]) stop_side_2d(sx);
    // tip that goes into the lid's notch, with tapered corners so the lid closes over it
    if (lid_notch_depth > 0) {
        c = min(1.5, lid_notch_depth / 3);
        translate([0, stop_body_l - eps])
            polygon([[-stop_tip_w / 2, 0], [stop_tip_w / 2, 0], [stop_tip_w / 2, lid_notch_depth - c],
                     [stop_tip_w / 2 - c, lid_notch_depth], [-stop_tip_w / 2 + c, lid_notch_depth], [-stop_tip_w / 2, lid_notch_depth - c]]);
    }
}

module rod_stop() {
    linear_extrude(stop_thickness) stop_2d();
}

module message(a, b) {
    color("red") linear_extrude(1) {
        text(a, size = 6, halign = "center", valign = "bottom");
        translate([0, -4]) text(b, size = 6, halign = "center", valign = "top");
    }
}

// ---------------------------------------------------------------- plate
// One plate, with the origin at its middle. With both parts on it, the holders sit behind
// the stops with a gap between the two rows.
pitch = 2 * ring_out + 4;
stop_pitch = channel_width + 2 * stop_squeeze + 6;
holders_depth = 2 * ring_out;                             // front to back
stops_depth = stop_body_l + lid_notch_depth + 2;
row_gap = 6;

module holders_row() {
    if (fits)
        color(holder_color)
            for (i = [0 : copies - 1]) translate([(i - (copies - 1) / 2) * pitch, 0, 0]) holder();
    else {
        // The core is too small to fit a hub and arms around this rod. Show that instead of a broken part.
        need = ceil(10 * (2 * (hub_in_min / 2 + hub_wall + arm_room - squeeze))) / 10;
        echo(str("Core too small for this rod. Smallest core at these settings: ", need, " mm."));
        message("Core too small for this rod", str("Smallest core: ", need, " mm"));
    }
}

module stops_row() {
    if (stop_fits)
        color(holder_color)
            for (i = [0 : stop_copies - 1])
                translate([(i - (stop_copies - 1) / 2) * stop_pitch, -(stop_body_l + lid_notch_depth) / 2, 0]) rod_stop();
    else {
        echo("Channel too small for a rod stop.");
        message("Channel too small for a stop", str("Width over ", rod_diameter + 0.1, ", gap over ", stop_play + 2 * stop_end + 8, " mm"));
    }
}

if (part == "holders") holders_row();
else if (part == "stops") stops_row();
else {
    translate([0, (stops_depth + row_gap) / 2, 0]) holders_row();
    translate([0, -(holders_depth + row_gap) / 2, 0]) stops_row();
}

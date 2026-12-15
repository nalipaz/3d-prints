// Size 00 capsule filler with a round holder base, a steeper funnel and a size label.
// Remix of "Size 0 Capsule Filling Kit" (EDW_Blambu), itself a remix of
// "Capsule filler for cap sizes #2 and #3" (sammyb, makerworld.com/models/412022). The originals are CC BY-NC; this remix is CC BY-NC-SA.
//
// The original meshes (cad/original/*.stl) are in the #2/#3 kit's native units.
// The size 0 kit printed them at 1.17x. Size 00 is 8.18 mm body diameter against
// 7.34 mm for size 0, so 1.31x gives an 8.45 mm bore and the right depth for a 20.2 mm body.
//
// The funnel prints rim-down, so the surface the powder slides on is an overhang.
// The original cone sat 42 degrees from horizontal, which prints rough. The default here (54 degrees,
// 32 mm mouth) matches "Funnel 13mm", which printed clean in PETG in the same orientation.

/* [Fit] */
// Scale applied to the original meshes (1.17 = size 0, 1.31 = size 00)
capsule_scale = 1.31;
// Outside diameter of the round holder, mm (minimum about 21.5 at 1.31x)
base_diameter = 28;
// Radius of the rounded top edge of the holder, mm
top_edge_radius = 0.8;

/* [Funnel] */
// Cone angle measured up from horizontal, degrees (original was 42)
funnel_angle = 54;
// Inside diameter of the funnel mouth, mm
funnel_opening = 32;
// Cone wall thickness, mm (1.2 matches "Funnel 13mm": thin enough to print as walls only)
funnel_wall = 1.2;

/* [Label] */
// Size marking on the funnel cone, the top and bottom of the holder and the stuffer handle (leave empty for none)
label = "00";
// Letter height on the funnel, mm
funnel_label_size = 6;
// Letter height on the holder, mm
holder_label_size = 3.5;
// Letter height on the underside of the holder, mm
holder_bottom_label_size = 10;
// Letter height on the stuffer handle, mm
stuffer_label_size = 4.5;
// Raised height on the funnel, engraved depth on the holder and stuffer, mm
label_relief = 0.4;

/* [Output] */
part = "holder"; // [holder, filler, stuffer, plate, section, holder_raw, filler_raw, stuffer_raw]

/* [Hidden] */
$fn = 180;
src = "original/";
s = capsule_scale;
core_r = 7.7;        // native radius kept from the original block (inside its edge fillets)
h = 14 * s;          // holder height, mm

// funnel profile, native units, taken from the original mesh
throat_r = 2.14; throat_z = 1.64;      // where the bore meets the cone
tube_r = 5.0;                          // outside of the tube that drops into the holder groove
orig_tan = 8.23 / 9.14;                // original cone slope
mouth_r = funnel_opening / 2 / s;
wall = funnel_wall / sin(funnel_angle) / s;   // horizontal thickness, native units
funnel_top = throat_z + (mouth_r - throat_r) * tan(funnel_angle);
// the stuffer's handle (r 6.3) stops higher up in a steeper cone, so its rod grows by the difference
stuffer_extra = max(0, (6.3 - throat_r) * (tan(funnel_angle) - orig_tan));

label_font = "Liberation Sans:style=Bold";

// raised label on the outside of the cone, on the side away from the key tab
module funnel_label() {
    th = funnel_label_size / s;
    zc = funnel_top - 2.5 / s - th / 2;                    // sits just below the mouth
    function r_out(z) = mouth_r + wall - (funnel_top - z) / tan(funnel_angle);
    d = label_relief / sin(funnel_angle) / s;
    z1 = zc - th / 2 - 0.3; z2 = zc + th / 2 + 0.3;
    intersection() {
        rotate_extrude() polygon([[r_out(z1) - 0.05, z1], [r_out(z2) - 0.05, z2], [r_out(z2) + d, z2], [r_out(z1) + d, z1]]);
        translate([0, 0, zc]) rotate([90, 0, 0]) linear_extrude(40)
            text(label, size = th, font = label_font, halign = "center", valign = "center");
    }
}
// engraved label on the top face of the holder, on the side away from the notch
module holder_label() {
    r_mid = (5.15 * s + 0.6 + base_diameter / 2 - top_edge_radius) / 2 / s;
    translate([0, -r_mid, 7 - label_relief / s]) linear_extrude(1)
        text(label, size = holder_label_size / s, font = label_font, halign = "center", valign = "center");
}

// larger engraved label on the underside of the holder, mirrored so it reads from below
module holder_bottom_label() {
    translate([0, 0, -7 - 0.5]) mirror([1, 0, 0]) linear_extrude(0.5 + label_relief / s)
        text(label, size = holder_bottom_label_size / s, font = label_font, halign = "center", valign = "center");
}

// engraved label on the flat end of the stuffer handle (the face that prints on the bed)
module stuffer_label() {
    translate([0, 0, 12.35 - label_relief / s]) linear_extrude(1)
        text(label, size = stuffer_label_size / s, font = label_font, halign = "center", valign = "center");
}

// ---- native-unit parts, in the original meshes' coordinates ----
module holder_raw() { difference() { holder_body(); if (label != "") { holder_label(); holder_bottom_label(); } } }
module holder_body() {
    intersection() {   // original bore, post, groove and notch; square outside trimmed away
        import(str(src, "holder.stl"), convexity = 6);
        cylinder(r = core_r, h = 20, center = true);
    }
    r_in = core_r - 0.1; r_out = base_diameter / 2 / s; hh = 14;
    e = min(top_edge_radius / s, (r_out - r_in) / 2);
    translate([0, 0, -7]) rotate_extrude() union() {
        translate([r_in, 0]) square([r_out - r_in, hh - e]);
        translate([r_in, 0]) square([r_out - r_in - e, hh]);
        translate([r_out - e, hh - e]) circle(r = e, $fn = 48);
    }
}
module filler_raw() { filler_body(); if (label != "") funnel_label(); }
module filler_body() {
    intersection() {   // original tube, key tab, nozzle and capsule pocket; old cone removed
        import(str(src, "filler.stl"), convexity = 6);
        union() {
            translate([0, 0, -11]) cylinder(r = 8, h = 11.1);
            cylinder(r = tube_r, h = throat_z);
        }
    }
    zo = max(throat_z, throat_z + (tube_r - wall - throat_r) * tan(funnel_angle));
    rotate_extrude() polygon([
        [throat_r, throat_z - 0.05], [throat_r, throat_z], [mouth_r, funnel_top],
        [mouth_r + wall, funnel_top], [max(tube_r, throat_r + wall), zo], [tube_r, zo], [tube_r, throat_z - 0.05]]);
}
module stuffer_raw() { difference() { stuffer_body(); if (label != "") stuffer_label(); } }
module stuffer_body() {
    intersection() { import(str(src, "stuffer.stl"), convexity = 4); translate([0, 0, 50]) cube(100, center = true); }
    translate([0, 0, -stuffer_extra]) intersection() { import(str(src, "stuffer.stl"), convexity = 4); translate([0, 0, -50]) cube(100, center = true); }
    translate([0, 0, -stuffer_extra - 0.05]) cylinder(r = 1.3, h = stuffer_extra + 0.1, $fn = 90);
}

// ---- print-ready parts, mm, sitting on z = 0 ----
module holder()  { translate([0, 0, h / 2]) scale(s) holder_raw(); }
// filler and stuffer print flipped, wide end on the bed, as in the source project
module filler()  { translate([0, 0, funnel_top * s]) scale(s) rotate([180, 0, 0]) filler_raw(); }
module stuffer() { translate([0, 0, 12.35 * s]) scale(s) rotate([180, 0, 0]) stuffer_raw(); }

if (part == "holder") holder();
if (part == "filler") filler();
if (part == "stuffer") stuffer();
if (part == "holder_raw") holder_raw();
if (part == "filler_raw") filler_raw();
if (part == "stuffer_raw") stuffer_raw();
if (part == "plate") { translate([20, 0, 0]) filler(); translate([-18, 13, 0]) stuffer(); translate([-18, -13, 0]) holder(); }
if (part == "section") intersection() {   // assembled, cut in half, to check the fit
    fz = h / 2 + (1.0 + 10.4783) * s;     // funnel origin when its tube sits on the groove floor
    union() {
        holder();
        translate([0, 0, fz]) scale(s) filler_raw();
        // stuffer pushed in until its handle meets the cone
        color("green") translate([0, 0, fz + (throat_z + (6.3 - throat_r) * tan(funnel_angle) - 9.36) * s]) scale(s) stuffer_raw();
        // size 00 capsule body: 8.18 dia x 20.22 long, resting in the bore
        color("red") translate([0, 0, h / 2 - 2.72 * s]) difference() {
            hull() { translate([0, 0, 4.09]) sphere(d = 8.18); translate([0, 0, 20.21]) cylinder(d = 8.18, h = 0.01); }
            hull() { translate([0, 0, 4.09]) sphere(d = 7.96); translate([0, 0, 20.3]) cylinder(d = 7.96, h = 0.01); }
        }
    }
    translate([-50, 0, -50]) cube(100);
}

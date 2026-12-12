// Small funnel that seats in a round opening.
// Modeled in print orientation: wide mouth on the bed, spout pointing up.
// No supports needed.

/* [Fit] */
// Diameter of the opening the spout goes into (mm)
opening_diameter = 13; // [5:0.1:40]
// How far the spout reaches into a true-size opening before it wedges (mm)
spout_depth = 10; // [3:0.5:40]
// How much smaller than the opening the spout is at its tip, on the diameter (mm). Sets the taper.
tip_undersize = 1.0; // [0.2:0.1:3]
// Extra tapered length above the seat, so a slightly oversize opening still locks (mm)
neck_extra = 3; // [0:0.5:10]

/* [Funnel] */
// Outside width of the funnel mouth (mm)
top_diameter = 35; // [15:0.5:120]
// Height of the sloped section (mm)
cone_height = 16; // [5:0.5:80]
// Height of the straight rim at the mouth (mm)
rim_height = 2; // [0:0.5:10]
// Wall thickness (mm)
wall = 1.2; // [0.8:0.1:3]

/* [Air vent ribs] */
// Ribs carry the taper and leave a gap so air can escape while pouring. 0 gives a plain tapered spout.
rib_count = 3; // [0:1:6]
// Air gap between the spout and the opening, per side (mm)
vent_gap = 0.6; // [0.3:0.1:2]
// Rib width (mm)
rib_width = 1.4; // [0.8:0.1:3]

/* [Label] */
// Raised text on the outside of the cone. Leave empty to use the opening size, or type "none" to leave it off.
label = "";
// Letter height (mm)
label_size = 5; // [3:0.5:12]
// How far the letters stand out from the cone (mm)
label_height = 0.5; // [0.2:0.1:1]

/* [Hidden] */
$fn = 128;
eps = 0.01;

r_top     = top_diameter / 2;
taper     = (tip_undersize / 2) / spout_depth;          // radial change per mm of height
r_fit_tip = (opening_diameter - tip_undersize) / 2;     // fit surface at the tip
r_fit_top = opening_diameter / 2 + neck_extra * taper;  // fit surface where the neck meets the cone
gap       = rib_count > 0 ? vent_gap : 0;               // without ribs the tube is the fit surface
r_spout   = r_fit_top - gap;                            // tube, at the cone
r_tip     = r_fit_tip - gap;                            // tube, at the tip

z_cone  = rim_height;                // cone starts
z_joint = rim_height + cone_height;  // cone meets the tapered neck
z_tip   = z_joint + neck_extra + spout_depth;

// Horizontal wall thickness on the slope that gives a true thickness of `wall`.
slope   = atan2(cone_height, r_top - r_spout);
wall_h  = wall / sin(slope);

module shell() {
    rotate_extrude()
        polygon([
            [r_top,            0],
            [r_top,            z_cone],
            [r_spout,          z_joint],
            [r_tip,            z_tip],
            [r_tip - wall,     z_tip],
            [r_spout - wall,   z_joint - (wall_h - wall) * tan(slope)],
            [r_top - wall,     max(0, z_cone - (wall_h - wall) * tan(slope))],
            [r_top - wall,     0],
        ]);
}

// One rib: a fin along the neck whose outer edge follows the locking taper.
module rib() {
    lead   = min(1.5, spout_depth / 3);
    embed  = wall / 3;
    // Height on the cone where its outer surface reaches r_fit_top.
    z_low  = z_joint - gap * tan(slope);
    rotate([90, 0, 0])
        linear_extrude(height = rib_width, center = true)
            polygon([
                [r_fit_top,              z_low],
                [r_fit_top,              z_joint],
                [r_fit_tip + lead * taper, z_tip - lead],
                [r_tip,                  z_tip],
                [r_tip - embed,          z_tip],
                [r_spout - embed,        z_joint],
            ]);
}

// --- Label ---------------------------------------------------------------
label_text = label == "" ? str(opening_diameter, "mm") : (label == "none" ? "" : label);
label_font = "Liberation Sans:style=Bold";

// Approximate advance widths for Liberation Sans Bold, as a fraction of size.
function adv(c) = c == "m" || c == "M" || c == "W" || c == "w" ? 1.24
                : c == "." || c == "," || c == "i" || c == "l" || c == " " ? 0.39
                : 0.77;
function adv_sum(t, n) = n <= 0 ? 0 : adv(t[n - 1]) + adv_sum(t, n - 1);

// Wraps the text around the cone one letter at a time. It reads upright
// when the funnel is in use (mouth up), so it is upside down as printed.
module cone_label() {
    n_out  = [sin(slope), 0, cos(slope)];        // outward normal of the cone at angle 0
    // Sit the text midway between the neck and the rim.
    z_low  = max(z_cone, z_joint - 2 * tan(slope));
    z_mid  = (z_cone + z_low) / 2;
    r_mid  = r_spout + (z_joint - z_mid) / tan(slope);
    total  = adv_sum(label_text, len(label_text)) * label_size;
    start  = rib_count > 0 ? 180 / rib_count : 0;  // centered between two ribs
    sink   = wall / 4;

    intersection() {
        // Thin skin over the cone that the letters are trimmed to.
        rotate_extrude()
            polygon([
                [r_top   - sink * n_out[0],         z_cone  - sink * n_out[2]],
                [r_spout - sink * n_out[0],         z_joint - sink * n_out[2]],
                [r_spout + label_height * n_out[0], z_joint + label_height * n_out[2]],
                [r_top   + label_height * n_out[0], z_cone  + label_height * n_out[2]],
            ]);
        for (i = [0 : 1 : len(label_text) - 1]) {
            x = (adv_sum(label_text, i) + adv(label_text[i]) / 2) * label_size - total / 2;
            rotate([0, 0, start - x / r_mid * 180 / PI])
                translate([r_mid, 0, z_mid])
                    // local x -> -Y (along the cone), y -> toward the mouth, z -> outward
                    multmatrix([[ 0,  cos(slope), sin(slope), 0],
                                [-1,  0,          0,          0],
                                [ 0, -sin(slope), cos(slope), 0],
                                [ 0,  0,          0,          1]])
                        translate([0, 0, -2])
                            linear_extrude(height = 4)
                                text(label_text[i], size = label_size, font = label_font,
                                     halign = "center", valign = "center");
        }
    }
}

module funnel() {
    color("#2f7fd1") {
        shell();
        if (len(label_text) > 0) cone_label();
        for (i = [0 : 1 : rib_count - 1])
            rotate([0, 0, i * 360 / rib_count]) rib();
    }
}

funnel();

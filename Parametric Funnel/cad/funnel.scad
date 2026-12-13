// Small funnel that seats in a round opening.
// Modeled in print orientation: wide mouth on the bed, spout pointing up.
// No supports needed.

/* [Fit] */
// Diameter of the opening the spout goes into (mm). This is the only number you need to set.
opening_diameter = 13; // [6:0.1:60]

/* [Funnel] */
// Outside width of the funnel mouth (mm). 0 sizes it from the opening.
top_diameter = 0; // [0:0.5:200]
// Steepness of the cone, measured from flat (degrees). The inside of the cone prints as an overhang, so below about 50 it comes out rough.
cone_angle = 54; // [50:1:75]
// Height of the straight rim at the mouth (mm)
rim_height = 2; // [0:0.5:10]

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
// Letter height (mm). 0 sizes it from the cone.
label_size = 0; // [0:0.5:12]
// How far the letters stand out from the cone (mm)
label_height = 0.5; // [0.2:0.1:1]

/* [Color] */
// Preview color
funnel_color = "#2f7fd1"; // color

/* [Advanced, 0 means automatic] */
// How far the spout reaches into the opening before it wedges (mm). 0 sizes it from the opening.
spout_depth = 0; // [0:0.5:40]
// How much smaller than the opening the spout is at its tip, on the diameter (mm). 0 keeps the tested wedge angle.
tip_undersize = 0; // [0:0.1:4]
// Extra tapered length above the seat, so a slightly oversize opening still locks (mm). 0 sizes it from the spout depth.
neck_extra = 0; // [0:0.5:12]
// Wall thickness (mm). 0 sizes it from the mouth width.
wall = 0; // [0:0.1:3]

/* [Hidden] */
$fn = 128;
eps = 0.01;

// --- Limits ----------------------------------------------------------------
// Values that would not make a printable funnel are pulled back to ones that
// do, so every combination of settings renders.
min_bore = 2;   // smallest hole through the tip, on the diameter (mm)
min_wall = 0.8; // two 0.4 mm lines

// --- Automatic sizes -------------------------------------------------------
// Tuned so a 13 mm opening gives the funnel that was printed and tested:
// 10 mm spout, tip 1 mm under, 3 mm of extra neck, 35 mm mouth, 1.2 mm wall.
fit_taper = 0.05;                                       // radial change per mm of height, about 2.9 degrees a side
depth     = spout_depth > 0 ? spout_depth
          : max(6, min(30, opening_diameter * 0.5 + 3.5));
under_req = tip_undersize > 0 ? tip_undersize : 2 * fit_taper * depth;
neck      = neck_extra > 0 ? neck_extra : 0.3 * depth;
top_auto  = opening_diameter * 1.5 + 15.5;
top_req   = top_diameter > 0 ? top_diameter : top_auto;
wall_req  = wall > 0 ? wall : max(1.2, min(2, top_req / 50));

// The tip may be at most 15% smaller than the opening.
tip_under = min(under_req, opening_diameter * 0.15);
taper     = (tip_under / 2) / depth;                    // radial change per mm of height
r_fit_tip = (opening_diameter - tip_under) / 2;         // fit surface at the tip
r_fit_top = opening_diameter / 2 + neck * taper;        // fit surface where the neck meets the cone
// Without ribs the tube is the fit surface. With them, the air gap may not
// take more of the tip than leaves room for the wall and the bore.
gap       = rib_count > 0
          ? max(0, min(vent_gap, r_fit_tip - min_wall - min_bore / 2))
          : 0;
r_spout   = r_fit_top - gap;                            // tube, at the cone
r_tip     = r_fit_tip - gap;                            // tube, at the tip
wall_t    = max(min_wall, min(wall_req, r_tip - min_bore / 2));
// Ribs fill at most half the way around the tip.
rib_w     = rib_count > 0 ? min(rib_width, PI * r_fit_tip / rib_count) : 0;

// Mouth: sized from the opening unless set, and always wider than the neck.
r_top     = max(top_req / 2, r_fit_top + wall_t + 3);
slope     = max(50, min(75, cone_angle));
cone_height = (r_top - r_spout) * tan(slope);

z_cone  = rim_height;                // cone starts
z_joint = rim_height + cone_height;  // cone meets the tapered neck
z_tip   = z_joint + neck + depth;

// Horizontal wall thickness on the slope that gives a true thickness of `wall_t`.
wall_h  = wall_t / sin(slope);

if (tip_under != under_req) echo(str("Note: tip undersize limited to ", tip_under, " mm"));
if (rib_count > 0 && gap != vent_gap) echo(str("Note: vent gap limited to ", gap, " mm"));
if (wall_t != wall_req)         echo(str("Note: wall set to ", wall_t, " mm so the spout stays open"));
if (rib_w != rib_width && rib_count > 0) echo(str("Note: rib width limited to ", rib_w, " mm"));
if (top_diameter > 0 && r_top * 2 != top_diameter) echo(str("Note: mouth widened to ", r_top * 2, " mm"));

module shell() {
    rotate_extrude()
        polygon([
            [r_top,            0],
            [r_top,            z_cone],
            [r_spout,          z_joint],
            [r_tip,            z_tip],
            [r_tip - wall_t,     z_tip],
            [r_spout - wall_t,   z_joint - (wall_h - wall_t) * tan(slope)],
            [r_top - wall_t,     max(0, z_cone - (wall_h - wall_t) * tan(slope))],
            [r_top - wall_t,     0],
        ]);
}

// One rib: a fin along the neck whose outer edge follows the locking taper.
module rib() {
    lead   = min(1.5, depth / 3);
    embed  = wall_t / 3;
    // Height on the cone where its outer surface reaches r_fit_top.
    z_low  = z_joint - gap * tan(slope);
    rotate([90, 0, 0])
        linear_extrude(height = rib_w, center = true)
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
    // Shrink the letters to fit the height of the cone and, for long text,
    // three quarters of the way around it.
    slant  = (z_low - z_cone) / sin(slope);
    units  = adv_sum(label_text, len(label_text));
    want   = label_size > 0 ? label_size : max(3, min(12, round(slant * 0.62) / 2));
    size   = min(want, slant * 0.6, 1.5 * PI * r_mid / units);
    total  = units * size;
    start  = rib_count > 0 ? 180 / rib_count : 0;  // centered between two ribs
    sink   = wall_t / 4;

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
            x = (adv_sum(label_text, i) + adv(label_text[i]) / 2) * size - total / 2;
            rotate([0, 0, start - x / r_mid * 180 / PI])
                translate([r_mid, 0, z_mid])
                    // local x -> -Y (along the cone), y -> toward the mouth, z -> outward
                    multmatrix([[ 0,  cos(slope), sin(slope), 0],
                                [-1,  0,          0,          0],
                                [ 0, -sin(slope), cos(slope), 0],
                                [ 0,  0,          0,          1]])
                        translate([0, 0, -2])
                            linear_extrude(height = 4)
                                text(label_text[i], size = size, font = label_font,
                                     halign = "center", valign = "center");
        }
    }
}

module funnel() {
    color(funnel_color) {
        shell();
        if (len(label_text) > 0) cone_label();
        for (i = [0 : 1 : rib_count - 1])
            rotate([0, 0, i * 360 / rib_count]) rib();
    }
}

funnel();

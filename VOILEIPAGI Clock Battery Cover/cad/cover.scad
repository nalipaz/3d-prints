// Battery cover for the VOILEIPAGI 363 LCD alarm clock, which has a 3 x AAA compartment.
// Modeled in print orientation: the inside face is flat on the bed, the outside
// face (raised panel) points up. No supports needed.
//
// The cover is a thin plate with a raised panel on the outside. The thin strip at
// one short end slides under the edge of the clock's opening, and the tab at the
// other short end goes into a slot.
//
// Sizes were taken with calipers from an original cover. See the README for the
// readings and for the one place where they do not add up.

/* [Plate] */
// Length of the plate without the tab (mm). Lip 4 + panel 46 + strip 5; a first print at 54.0 came out 1 mm short.
plate_length = 55.0; // [30:0.1:90]
// Width of the plate (mm). A first print at 36.1 came out 1 mm narrower than the original.
plate_width = 37.1; // [20:0.1:70]
// Thickness of the thin plate (mm). Measured 0.95 to 0.99.
plate_thickness = 1.0; // [0.6:0.1:2]
// Taken off each edge of the plate so the print drops into the opening (mm)
fit_clearance = 0.1; // [0:0.05:0.4]

/* [Raised panel] */
// Thickness of the cover at the raised panel (mm). Measured 1.93; 2.0 is a whole number of 0.2 mm layers.
total_thickness = 2.0; // [1:0.1:4]
// Thin lip between the tab end of the plate and the panel (mm). Measured 4.
lip_tab_end = 4.0; // [0:0.1:10]
// Thin strip at the end opposite the tab (mm). Measured 5, twice.
strip_far_end = 5.0; // [0:0.1:15]
// Thin lip along one long edge (mm). The original has none: the panel runs the full width.
lip_side_a = 0; // [0:0.1:5]
// Thin lip along the other long edge (mm). The original has none.
lip_side_b = 0; // [0:0.1:5]

/* [Tab] */
// Width of the tab (mm). Measured 9.2.
tab_width = 9.2; // [4:0.1:20]
// How far the tab sticks out from the plate (mm). Measured 3: lip and tab together 7, less the 4 mm lip.
tab_length = 3.0; // [1:0.1:8]
// Thickness of the tab at the high edge of its clip (mm). Measured 1.4.
tab_tip_thickness = 1.4; // [0.6:0.1:3]
// Length of the clip, a wedge on the outside face of the tab (mm). Measured 2. 0 makes the whole tab flat.
tab_tip_length = 2.0; // [0:0.1:8]
// Thickness of the tab at the very tip, where the wedge starts (mm). The original is almost a point; 0.4 is two layers.
tab_edge_thickness = 0.4; // [0.2:0.1:2]
// Which end of the wedge is the high one: the tip of the tab, or the end nearer the plate
clip_high_end = "plate"; // [tip, plate]
// Sideways shift of the tab from the middle of the plate (mm)
tab_offset = 0; // [-10:0.1:10]

/* [Arrow] */
// Engrave an arrow on the panel that points the way the cover slides open
arrow = true;
// Arrow size (mm)
arrow_size = 6; // [3:0.5:12]
// Engraving depth (mm)
arrow_depth = 0.4; // [0.2:0.1:0.8]

/* [Color] */
// Preview color
cover_color = "#f2f2ee"; // color

/* [Hidden] */
eps = 0.01;

L = plate_length - 2 * fit_clearance;
W = plate_width - 2 * fit_clearance;
panel_x0 = max(0, lip_tab_end - fit_clearance);
panel_x1 = L - max(0, strip_far_end - fit_clearance);
panel_y0 = max(0, lip_side_b - fit_clearance);
panel_y1 = W - max(0, lip_side_a - fit_clearance);
tab_w = tab_width - 2 * fit_clearance;
tip_len = min(tab_tip_length, tab_length);

module plate() {
    cube([L, W, plate_thickness]);
}

module panel() {
    translate([panel_x0, panel_y0, plate_thickness - eps])
        cube([panel_x1 - panel_x0, panel_y1 - panel_y0, total_thickness - plate_thickness + eps]);
}

// The tab, as one side profile pushed across its width. The inside face is flat and level with
// the plate. With the high end toward the plate, the outer part is a wedge that starts thin at the
// tip and rises to the clip height, then drops to the plate thickness for the rest of the tab.
module tab() {
    t = plate_thickness;
    h = max(tab_tip_thickness, t);
    e = min(tab_edge_thickness, h);
    profile = tip_len <= 0 ? [[0, 0], [tab_length + eps, 0], [tab_length + eps, t], [0, t]]
        : clip_high_end == "tip"
            ? [[0, 0], [tab_length + eps, 0], [tab_length + eps, t], [tip_len, t], [0, h]]
            : [[0, 0], [tab_length + eps, 0], [tab_length + eps, t], [tip_len, t], [tip_len, h], [0, e]];
    translate([-tab_length, W / 2 + tab_offset - tab_w / 2 + tab_w, 0])
        rotate([90, 0, 0])
            linear_extrude(tab_w)
                polygon(profile);
}

// Solid triangle pointing away from the tab, the direction the cover slides to open.
module arrow_cut() {
    x = panel_x0 + 3;
    y = (panel_y0 + panel_y1) / 2;
    translate([x, y, total_thickness - arrow_depth])
        linear_extrude(arrow_depth + eps)
            polygon([[0, -arrow_size / 2], [arrow_size * 0.75, 0], [0, arrow_size / 2]]);
}

module cover() {
    color(cover_color)
        difference() {
            union() {
                plate();
                panel();
                tab();
            }
            if (arrow) arrow_cut();
        }
}

// Centered on the origin, which is the middle of the plate in Parametric Model Maker.
translate([-(L - tab_length) / 2, -W / 2, 0]) cover();

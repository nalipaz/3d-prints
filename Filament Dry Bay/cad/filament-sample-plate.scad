// Filament sample plate for the Filament Dry Bay.
// Snaps into the pocket on the front of the bay's door. Print one in the filament that is in the
// bay, with the material details on it. Modeled in print position: back on the bed, lettering up.
// No supports needed.

/* [Text] */
// Top line, for example the material
line_1 = "PETG";
// Middle line, for example the brand and color. Leave empty to drop the line.
line_2 = "SUNLU Gray";
// Bottom line, for example nozzle and bed temperature. Leave empty to drop the line.
line_3 = "240 / 70";
// Letter height of the top line (mm)
size_1 = 7; // [3:0.5:12]
// Letter height of the middle line (mm)
size_2 = 4.5; // [3:0.5:10]
// Letter height of the bottom line (mm)
size_3 = 4; // [3:0.5:10]
font = "Liberation Sans:style=Bold"; // font
// Engraved letters are cut into the face. Raised letters stand out from it and can be given a second color with a filament change at their first layer.
text_style = "Engraved"; // [Engraved, Raised, None]
// Depth of engraved letters, or height of raised ones (mm)
text_depth = 0.6; // [0.2:0.1:1]

/* [Color] */
// Preview color
plate_color = "#8a8f94"; // color

/* [Fit] */
// Makes the plate smaller (positive) or larger (negative) all round, if it is too tight or too loose in the door (mm)
fit_adjust = 0; // [-0.2:0.05:0.3]
// How far the two spring fingers catch behind the door's lip (mm). More holds harder.
catch = 0.3; // [0.15:0.05:0.4]

/* [Hidden] */
// These match the pocket in the door (cad/drybay.py: sample_w, sample_h, sample_t, sample_lip, sample_nail).
pocket_w = 60;
pocket_h = 28;
t = 1.6;            // plate thickness
lip = 0.45;         // the door's lip along the pocket's upper edge
nail_w = 12;        // fingernail scoop in the door, above the middle of the plate
side_gap = 0.2;
edge_gap = 0.15;
finger_x = 17;      // centre of each spring finger
finger_len = 21;    // length of the slit behind it
finger_t = 1.0;     // width of the springy strip between slit and edge
slit = 0.8;
bump_len = 7;
eps = 0.01;

gap = edge_gap + fit_adjust;
half_w = pocket_w / 2 - side_gap - fit_adjust;
top = pocket_h - lip - edge_gap - fit_adjust;   // upper edge, clear of the door's lip
bump = min(catch + gap, lip + gap - 0.05);      // how far the catches stand out past that edge
text_top = top - finger_t - slit - 1.2;
text_bottom = 2.2;

module body() {
    difference() {
        // lower edge bevelled at 45 degrees: the toe that tucks under the pocket's undercut
        hull() {
            translate([-half_w, gap - t, 0]) cube([2 * half_w, eps, eps]);
            translate([-half_w, gap, t - eps]) cube([2 * half_w, eps, eps]);
            translate([-half_w, top - eps, 0]) cube([2 * half_w, eps, t]);
        }
        // slits that turn two strips of the upper edge into springs
        for (sx = [-1, 1])
            translate([sx * finger_x - finger_len / 2, top - finger_t - slit, -1])
                cube([finger_len, slit, t + 2]);
        // bevel on the back of the upper edge, under the door's scoop, for a fingernail to catch
        translate([0, top, 0]) rotate([45, 0, 0]) cube([nail_w, 1.2, 1.2], center = true);
    }
    // catches: ramped both ways, so the plate clicks in and can be pried out
    for (sx = [-1, 1])
        translate([sx * finger_x - bump_len / 2, top, 0])
            rotate([90, 0, 90])
                linear_extrude(bump_len)
                    polygon([[-eps, 0], [bump - 0.4, 0], [bump, 0.4], [bump, 0.85],
                             [0, 0.85 + bump], [-eps, 0.85 + bump]]);
}

function used() = [for (l = [[line_1, size_1], [line_2, size_2], [line_3, size_3]]) if (len(l[0]) > 0) l];

module lettering() {
    rows = used();
    n = len(rows);
    total = n == 0 ? 0 : [for (i = 0, s = 0; i < n; s = s + rows[i][1], i = i + 1) s + rows[i][1]][n - 1];
    space = n > 1 ? max(0.8, min(2.5, (text_top - text_bottom - total) / (n - 1))) : 0;
    block = total + space * (n - 1);
    y0 = (text_top + text_bottom) / 2 + block / 2;
    // keep the letters inside the plate whatever is typed
    intersection() {
        translate([-half_w + 1.5, text_bottom - 0.5]) square([2 * half_w - 3, text_top - text_bottom + 1]);
        for (i = [0 : 1 : n - 1]) {
            above = i == 0 ? 0 : [for (j = 0, s = 0; j < i; s = s + rows[j][1] + space, j = j + 1) s + rows[j][1] + space][i - 1];
            translate([0, y0 - above - rows[i][1] / 2])
                text(rows[i][0], size = rows[i][1], font = font, halign = "center", valign = "center", $fn = 48);
        }
    }
}

module sample_plate() {
    color(plate_color) {
        if (text_style == "Engraved" && len(used()) > 0)
            difference() {
                body();
                translate([0, 0, t - text_depth]) linear_extrude(text_depth + 1) lettering();
            }
        else
            body();
        if (text_style == "Raised" && len(used()) > 0)
            translate([0, 0, t - eps]) linear_extrude(text_depth + eps) lettering();
    }
}

// centred on the build plate
translate([0, -pocket_h / 2 + t / 2, 0]) sample_plate();

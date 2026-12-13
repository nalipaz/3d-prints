# MakerWorld listing: Parametric Funnel

Live listing: https://makerworld.com/en/models/3814014-parametric-vented-funnel-for-any-opening-size

Published 2026-12-13, checked against the live page the same day. `cad/funnel.scad` is attached as the customizer file (Parametric Model Maker) and `out/funnel-13mm.3mf` is the print profile. On MakerWorld the summary is the first paragraph of the description. The live page shows the tag "for" where this file has "pour", and rounds the profile to 39 min and 4 g.

**Not on the live page yet (changed 2026-12-13, after publishing):** the script now sizes the spout, taper, wall and label from the opening, so `cad/funnel.scad` needs uploading again, and the "How it fits", "What you can change" and "Printing" parts of the description below were rewritten to match.

## Title (45 characters, limit is 50)

Parametric Vented Funnel for Any Opening Size

## Summary

A small funnel that locks into a round opening. Type in the diameter of your opening and the customizer sizes the funnel to match. Ribs on the spout let air out while you pour.

## Description

I measured the opening on the thing I wanted to fill, got 13 mm, and made a funnel for exactly that. Your opening is probably a different size, so the model is parametric: measure yours, enter the diameter in the customizer, and download a funnel that fits.

**How it fits**

The spout is tapered. Its tip is a little smaller than the opening (1 mm on the 13 mm funnel), so it drops in easily, and it widens until it wedges. Because of the taper it still seats if your opening is a little over or under the number you entered.

Three thin ribs run down the spout. They do the wedging, and they hold the spout 0.6 mm off the wall of the opening. Air leaves through that gap while liquid or powder goes in, so the funnel does not burp or back up.

**What you can change**

The only number you have to enter is the opening diameter, from 6 to 60 mm. The mouth, spout length, taper, wall and label all size themselves from it. Anything set to 0 is automatic, and you can override it:

- Mouth width
- Cone angle, 50 to 75 degrees
- Spout depth, taper and wall thickness, under Advanced
- Number of ribs, rib width and vent gap. Set ribs to 0 for a plain tapered spout that seals.
- The raised label on the cone. It shows the opening size unless you type your own text, or "none" to leave it off.

**Printing**

The funnel prints mouth down with no supports. That makes the inside of the cone an overhang, and on my first versions a shallow cone came out rough inside. The default angle is 54 degrees and the customizer will not go below 50, so the inside stays clean.

If you pick settings that would not print, such as a thick wall on a very small spout, the model adjusts them so the spout stays open.

The default 13 mm funnel is 35 mm across and 31 mm tall. That is the size I printed and use. The other sizes are scaled from it and I have not printed them, so if you make one, a comment saying how it fit would help.

**Source**

The OpenSCAD file is on GitHub: https://github.com/nalipaz/3d-prints/tree/main/Parametric%20Funnel

## Print profile

**Profile name**

0.2mm layer, 2 walls, 15% infill, PETG, no supports

**Profile description**

The 13 mm funnel, mouth down on the plate. Standard 0.20 mm settings for the A1 with a 0.4 mm nozzle on a textured PEI plate, 2 walls, 15% infill. No supports are needed. Printed in Sunlu PETG, gray. PLA should work with the same settings.

## Print settings

- Printer: Bambu Lab A1, 0.4 mm nozzle
- Plate: Textured PEI
- Filament: Sunlu PETG, gray, 3.04 g
- Print time: 39 min 20 s
- Layer height: 0.2 mm
- Walls: 2
- Infill: 15%
- Supports: none
- Orientation: mouth down

Layer height, walls and infill are the A1's standard 0.20 mm profile, unchanged. Time and weight are from slicing `out/funnel-13mm.3mf` with Bambu Studio 2.9.2.

## Tags

funnel, parametric, customizable, customizer, openscad, vented funnel, small funnel, refill, bottle, pour, no supports

## Category

Tools > Other Tools

Not checked against MakerWorld's category list. The Capsule Filler is under Tools > Measure Tools, which fits a part that sits on a scale but not a plain funnel.

## License

CC BY-NC-SA 4.0

## Model files

- `out/funnel-13mm.3mf` the print profile
- `cad/funnel.scad` for the Parametric Model Maker
- `out/funnel-13mm.stl`

## Photos

In `pictures/`, all of the 13 mm funnel in gray:

1. `Parametric Funnel-1.jpeg` (side view, mouth up, "13mm" label reading upright). Cover image.
2. `Parametric Funnel-2.jpeg` (as printed, mouth down, looking into the spout)
3. `Parametric Funnel-3.jpeg` (as printed, mouth down, a rib visible on the spout)
4. `Parametric Funnel-4.jpeg` (looking into the mouth, the smooth inside of the cone)

Still worth adding: the funnel seated in an opening, and a close-up of the ribs.

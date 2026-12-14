# MakerWorld listing: Filament Dry Bay

Draft, not published. Written 2026-12-14 while the first full sleeve was printing. Items marked TO FILL IN wait on the finished bay: the humidity result, the photos, and whether the stacking parts have been tried.

## Title (44 characters, limit is 50)

Filament Dry Bay: Stackable Sealed Spool Box

## Summary

A sealed dry box for one 1 kg spool. The door folds down into a ramp and pushes the spool out to you as it opens. One gasket, one seam, and bays stack and lock side by side.

## Description

I wanted filament storage that stays dry without bins, bags or screw lids, and that hands me the spool when I open it. Each bay holds one spool up to 203 mm across and 67 mm wide. The body is a single printed tub, so the only seam is the door.

**How it works**

The door is hinged along the bottom and folds down flat in front of the bay. Two arms link it to a wedge sitting behind the spool. As the door opens, the wedge slides forward and rolls the spool out onto the door, where a stop on the handle catches it. Closing the door slides the wedge back.

The wedge is also the desiccant container. It holds about 110 cm³, which is about 75 g of silica gel, behind vent slots that face the spool. Its lid clicks on, and the arms lift off its pins, so the wedge comes out for a refill without tools.

A round 42 mm hygrometer presses into the door, so the humidity reads from outside.

**The seal**

A TPU gasket sits in a groove in the door. It has a thin lip that leans outward and folds against the mouth of the bay. Two pairs of small magnets hold the door shut, and that is enough force to close the lip all the way round. With a light inside and the door closed, no light shows at the seam, and a strip of paper is gripped at every point around it.

TO FILL IN: the humidity the finished bay reaches with a spool inside, and how long it took.

By my estimate, moisture creeping through the PETG walls uses up the silica gel in roughly three to four months at 10% humidity inside. That number comes from published figures for PETG and not from a measurement of this box. The bay keeps a dry spool dry. It is not a dryer, and a damp spool should be dried first.

**Stacking**

Bays stack in rows and columns. Each one is set down a little behind its place and pushed forward, and lugs on its feet slide under lips on the bay below and click. Hooks on the sides hold neighbors together. The bottom row sits on a base. There are two: a short one for bays that back up to a wall, and a longer free-standing one that keeps a loaded bay from tipping forward when its door is open with a spool on it.

TO FILL IN: whether two bays have been stacked and locked in print. Until then this section should say the stacking is designed and checked in CAD but not yet tested.

**What you need**

- PETG for the sleeve, door and base
- TPU 95A for the gasket
- PLA or PETG for the arms, wedge and lid. Clear filament on the wedge shows the desiccant color.
- 4 magnets, 6 x 2 mm discs
- 1 round mini hygrometer, 42 mm body
- 1.75 mm filament for the pins: one hinge pin about 97 mm long, two door pivot pins about 5 mm, two wedge pins about 14 mm
- Silica gel beads, 2 mm or larger
- A drop of superglue for the magnets

**Printing**

Everything prints without supports on a 256 mm bed.

- The sleeve prints standing on its back wall with the mouth up. It is 216 mm tall and takes about 10 hours.
- The door prints flat with its outer face on the plate.
- The two arms are mirror images, marked left and right.
- The gasket prints flat in TPU. On the A1 that means feeding from the external spool, because the AMS lite does not take TPU.

Check that the slicer shows the thin walls of the sleeve as solid lines with no gap down the middle. They are 1.26 mm, three lines of a 0.4 mm nozzle.

**Assembly**

1. Press the gasket into the door's groove, lip facing out.
2. Glue two magnets into the door and two into the ears above the sleeve's mouth. Check the polarity before the glue sets.
3. Press the hygrometer into the door.
4. Line up the door's hinge knuckles with the sleeve's and slide the long pin through.
5. Push a short pin through each side rib of the door into the tab beside it.
6. Push a pin through each keeper wall on the wedge into the wedge body.
7. Clip the arms onto the door pins and the wedge pins. The thinned end of each arm goes at the door, step facing the spool.
8. Fill the wedge, click the lid on, and set it at the back of the bay.

**Limits**

- Spools up to 203 mm across fit, but 200 mm spools open most smoothly.
- A spool rolls out with some speed. The stop on the door catches it, but open the door with a hand ready the first few times.
- I have built one bay. Fit may need small changes on other printers and filaments, and the source is there for that.

**Credit**

The vented desiccant container and its clip-on lid follow ideas from the Ultimate Filament Spool Enclosure project on MakerWorld. No files from that project are used here. TO FILL IN: link to that project's page.

**Source**

The model is a parametric Python script: https://github.com/nalipaz/3d-prints/tree/main/Filament%20Dry%20Bay

## Print profile

**Profile name**

0.2mm layer, 2 walls, 15% infill, PETG sleeve, no supports

**Profile description**

Plate 1 is the sleeve, standing on its back wall with the mouth up. Standard 0.20 mm settings for the A1 with a 0.4 mm nozzle on a textured PEI plate, 2 walls, 15% infill, no supports. Printed in Sunlu PETG, gray, with the bed at 80 °C and the nozzle at 250 °C for the first layer and 245 °C after. About 258 g and 9 h 48 min. The other plates hold the door, arms, wedge, lid and base with the same settings. The gasket is a separate TPU 95A print at 220 °C nozzle and 50 °C bed.

## Print settings

- Printer: Bambu Lab A1, 0.4 mm nozzle
- Plate: Textured PEI
- Layer height: 0.2 mm
- Walls: 2
- Infill: 15%
- Supports: none

| Part | Filament | Weight | Time |
|---|---|---|---|
| Sleeve | Sunlu PETG, gray | 257.78 g | 9 h 48 min |
| Door | Sunlu PETG, gray | TO FILL IN | TO FILL IN |
| Free-standing base | Sunlu PETG, gray | TO FILL IN | TO FILL IN |
| Arms, left and right | Bambu PLA, green | TO FILL IN | TO FILL IN |
| Wedge and lid | clear PLA | TO FILL IN | TO FILL IN |
| Gasket | TPU 95A, green | TO FILL IN | TO FILL IN |

The sleeve figures are from the slice that was printed on 2026-12-14. The PETG temperatures are from the filament profile "SUNLU PETG @BBL A1 - Proper Temps".

## Tags

filament storage, dry box, filament dry box, spool holder, stackable, desiccant, hygrometer, airtight, gasket, TPU gasket, no supports, A1

## Category

TO FILL IN. Not checked against MakerWorld's category list. Likely under 3D Printer > Filament storage or similar.

## License

CC BY-NC-SA 4.0

## Model files

All in `out/bay/`:

- `plate-1-sleeve.3mf` the print profile
- `plate-2-door-and-yoke.3mf` door, both arms, wedge and lid
- `plate-3-base-freestanding.3mf` and `plate-3-base-fixed.3mf`
- `sleeve.stl`, `door.stl`, `yoke-arm-left.stl`, `yoke-arm-right.stl`, `wedge.stl`, `wedge-lid.stl`, `gasket-tpu.stl`, `base-freestanding.stl`, `base-fixed.stl`

Plate 2 mixes the PETG door with PLA parts. Before publishing, either split it into a PETG plate and a PLA plate or say in the profile that the parts are meant to be printed separately. The gasket has no plate file in `out/bay/` yet.

## Photos

None yet; `pictures/` does not exist. Shots worth taking once the bay is assembled:

1. Closed bay from the front, hygrometer reading visible. Cover image.
2. Door open with a spool rolled out against the stop.
3. Half open from the side, showing the arms and wedge.
4. The wedge out of the bay, filled, lid on.
5. Close-up of the gasket lip in the door.
6. Close-up of an arm clipped onto its pin.
7. The sleeve on the print bed, mouth up.
8. Two bays stacked, if a second one is printed.

Remove GPS data before committing them: `python3 tools/strip_gps.py <photos>`.

Renders in `out/previews/` can fill gaps: `closed-front.png`, `open.png`, `half-open.png`, `stacked.png`, `gasket-section.png`.

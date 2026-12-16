# MakerWorld listing: LR44 AA Organizer

Not published yet. When it is, add the link to the listing here and a `MakerWorld:` link to `README.md`.

Post it as a new model, not a remix: it shares no geometry with any other model. The description names j3Dh's organizer as the one printed first, not as the source of the idea.

`cad/lr44_organizer.scad` is the customizer file (Parametric Model Maker) and `out/lr44-aa-organizer.3mf` is the print profile. On MakerWorld the summary is the first paragraph of the description.

## Title (48 characters, limit is 50)

LR44 / AG13 Button Cell Holder, AA Size, Clip-In

## Summary

A holder the size of an AA battery that takes six LR44 / AG13 button cells and clips each one in place. It stores wherever AA batteries do: a battery case, an organizer tray, a drawer insert. The cells snap in and stay in when the holder is tipped, shaken or dropped in a bag.

## Description

Button cells are small enough to get lost and to end up loose in a drawer. This holder is the size and shape of an AA battery, so six LR44 cells take up one AA slot in whatever you already keep batteries in.

**How it holds the cells**

Each cell has its own pocket, and each pocket is a clip. Two thin walls curve around the cell and reach a little past its widest point, the way a broom clip holds a handle. Push a cell in from the open side and the walls spring apart, then close over it. The pocket is slightly narrower than the cell, so the walls keep squeezing it after it is seated.

The pockets are cut apart from each other, so each pair of walls moves on its own and an empty pocket does not loosen the ones next to it.

**Getting a cell out**

There is a slot in the back of each pocket. Push through it with a fingernail, a pen tip or a key and the cell pops out the front. It will not come out with a fingertip alone.

**Fit**

It is sized for cells that measure 11.43 mm across and 5.3 mm thick, which is what my LR44s measure. LR44, AG13, A76 and 357 cells share this size, but brands vary by a few hundredths of a millimeter. If yours are loose or will not go in, measure one with calipers and enter the diameter in the customizer.

**What you can change**

Open the customizer to change:

- Cell diameter and the gap between dividers, to match your cells.
- Squeeze, how far the walls wrap, and wall thickness, to make the grip firmer or lighter.
- The number of cells, from 1 to 6.
- The label on the end cap. It says LR44 by default.
- The size of the push-out slot.

I have only printed the default settings.

**Printing**

Print it as it sits in the profile, lying down with the pockets facing up. It needs no supports and no brim. I printed mine in PLA at 0.16 mm layers; each one takes about half an hour and 3.4 g of filament. The fit does not depend on the layer height, so 0.20 mm should work too, though I have not tried it.

**Safety**

Button cells are dangerous to small children if swallowed. The holder keeps the cells together. It is not childproof. Keep it out of reach.

**Why I made it**

Holders for button cells in the shape of a larger battery are not new, and there are several on MakerWorld. I printed one of them first, j3Dh's "LR44 / AG13 Button Cell Battery Organizer-AA Sized" (https://makerworld.com/en/models/1095005-lr44-ag13-button-cell-battery-organizer-aa-sized), and my cells sat loose in it. I designed this one from scratch around a clip for each cell.

**Source**

The OpenSCAD file is on GitHub: https://github.com/nalipaz/3d-prints/tree/main/LR44%20AA%20Organizer

## Print profile

**Profile name**

0.16mm layer, 3 walls, 15% infill, no supports

**Profile description**

One holder lying on its flat with the pockets facing up, as modeled. Do not turn it. 0.16 mm High Quality settings for the A1 with a 0.4 mm nozzle on a textured PEI plate, 3 walls, 15% gyroid infill, no brim. No supports are needed. Settings are for PLA.

## Print settings

- Printer: Bambu Lab A1, 0.4 mm nozzle
- Plate: Textured PEI
- Filament: PLA (Generic PLA preset), 3.42 g
- Print time: 29 min 8 s
- Layer height: 0.16 mm
- Walls: 3
- Infill: 15% gyroid
- Brim: none
- Supports: none
- Orientation: lying on its flat, pockets up

These are the settings of the Bambu Studio project the holders were printed from: the A1's 0.16 mm High Quality profile with 3 walls and no brim. Time and weight are from slicing `out/lr44-aa-organizer.3mf` with Bambu Studio 2.9.2. The holders in the photos are red PLA.

## Tags

lr44, ag13, a76, 357, button cell, coin cell, battery holder, battery organizer, aa size, battery storage, clip, parametric, customizable, customizer, openscad, no supports

## Category

Household > Organizers

Not checked against MakerWorld's category list.

## License

CC BY-NC-SA 4.0

## Model files

- `out/lr44-aa-organizer.3mf` the print profile
- `cad/lr44_organizer.scad` for the Parametric Model Maker
- `out/lr44-aa-organizer.stl`

## Covers and pictures

Both covers are cut from `pictures/IMG_2403.jpeg` and are in `pictures/`:

- `cover-4x3.jpeg` the 4:3 cover, 2000 x 1500
- `cover-3x4.jpeg` the 3:4 cover, 1500 x 2000

Photos in `pictures/`, in upload order after the cover. The holders are red PLA.

1. `IMG_2407.jpeg` four loaded holders standing in a battery case beside AA batteries
2. `IMG_2403.jpeg` a holder standing on end with six cells clipped in, seen from the open side
3. `IMG_2404.jpeg` the same holder from the side, showing the walls wrapped around the cells
4. `IMG_2405.jpeg` the back, with the six push-out slots
5. `IMG_2406.jpeg` the end cap with the LR44 label, seen from above. It is out of focus; leave it out if a sharper one is taken.

Upload `out/previews/clip-cutaway.png` after the photos. It is a render of one cell clipped into the first pocket with the end cap cut away. The other renders in `out/previews/` are `organizer.png` and `underside.png`.

The photos are stored sideways with a rotation tag, the way the phone saved them. If MakerWorld shows one on its side, rotate it there. The covers have the rotation applied.

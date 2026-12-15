# MakerWorld listing: Battery Cover for VOILEIPAGI 363 Alarm Clock

Not published yet. Do not publish until the current version has been printed and fits the clock: the first print was 1 mm short each way and had the wrong clip, the model was corrected three times after it, and the corrected model has not been printed. The description below is written as if it fits, and says the sizes were checked against a print; make that true first.

`cad/cover.scad` is the customizer file (Parametric Model Maker) and `out/battery-cover.3mf` is the print profile. On MakerWorld the summary is the first paragraph of the description.

## Title (44 characters, limit is 50)

Battery Cover for VOILEIPAGI 363 Alarm Clock

## Summary

A replacement battery cover for the VOILEIPAGI square digital alarm clock with temperature and humidity (model 363, 3 AAA batteries). Prints flat in about 15 minutes with no supports.

## Description

We lost the battery cover from one of our two VOILEIPAGI alarm clocks, so I measured the cover from the other one with calipers and modeled a replacement.

**Which clock**

The VOILEIPAGI digital travel alarm clock: square, about 118 mm (4.64 in) across, white, with an LCD that shows the time, indoor temperature and humidity. It takes 3 AAA batteries. Amazon lists it as model 363, ASIN B0C5XBT57B. The original cover has "PRC REG. NO. 201830524492.3" molded into it, so if yours says the same, this should be the right part. The same clock may be sold under other brand names.

**The part**

The cover is 55 x 37.1 mm, or 58 mm long with the tab. The plate is 1 mm thick and a raised panel on the outside brings it to 2 mm. The thin strip at one end slides under the edge of the battery opening, and the small tab at the other end clicks into its slot. The tab has a wedge-shaped clip like the original. An engraved arrow shows which way the cover slides to open.

**Printing**

Print it as it comes, inside face down. It needs no supports and uses about 4 g of filament. The clip is only two layers thick at its tip, so let the plate cool before you take the part off.

**If it does not fit**

Every size is a setting in the customizer: plate length and width, the lips at each end, the tab and its clip, and the clearance. If your cover is tight, raise the fit clearance from 0.1 mm. If it is a slightly different clock, measure the opening and enter your own sizes.

**Source**

The OpenSCAD file and the measurements are on GitHub: https://github.com/nalipaz/3d-prints/tree/main/VOILEIPAGI%20Clock%20Battery%20Cover

## Print profile

**Profile name**

0.2mm layer, 2 walls, PETG, no supports

**Profile description**

The cover with its inside face down on the plate. Standard 0.20 mm settings for the A1 with a 0.4 mm nozzle on a textured PEI plate, 2 walls. No supports are needed. Settings are for PETG. PLA should work with the same settings.

## Print settings

- Printer: Bambu Lab A1, 0.4 mm nozzle
- Plate: Textured PEI
- Filament: Sunlu PETG, 4.09 g
- Print time: 15 min 17 s
- Layer height: 0.2 mm
- Walls: 2
- Supports: none
- Orientation: inside face down

Layer height and walls are the A1's standard 0.20 mm profile, unchanged. Time and weight are from slicing `out/battery-cover.3mf` with Bambu Studio's command line. The filament and color actually used for the prints are not recorded here; the profile's filament is the Sunlu PETG setting copied from the Parametric Funnel.

## Tags

battery cover, battery door, alarm clock, VOILEIPAGI, replacement part, spare part, AAA, digital clock, travel clock, parametric, customizable, openscad, no supports

## Category

Household > Other House Models

Not checked against MakerWorld's category list.

## License

CC BY-NC-SA 4.0

## Model files

- `out/battery-cover.3mf` the print profile
- `cad/cover.scad` for the Parametric Model Maker
- `out/battery-cover.stl`

## Covers and pictures

Both covers are computer renders, in `out/previews/`:

- `cover-4x3.png` the 4:3 cover, 1600 x 1200, the outside face with the tab at the left
- `cover-3x4.png` the 3:4 cover, 1200 x 1600, the outside face with the tab at the top

Other renders in `out/previews/`: `cover-outside.png` and `clip-side.png`, the wedge clip from the side.

There are no photos in the repo yet, so there is no `pictures/` folder. Worth adding before publishing: the printed cover next to the original, the cover fitted on the clock, and the clock from the front so people can recognize it. A photo of the cover on the clock would make a better cover image than the render. Strip GPS data from photos before committing them.

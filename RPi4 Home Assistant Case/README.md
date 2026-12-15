# RPi4 Home Assistant Case

Raspberry Pi 4 case variants for a Home Assistant box:

- `out/Vented 2-Plate/` vented case on two plates
- `out/Vented Snapfit/` vented case with a snap-fit lid
- `out/Fan Snapfit/` snap-fit case with a fan
- `pictures/` photos of the printed cases
- `cad/case.scad` the customizable version for MakerWorld's Parametric Model Maker, with `cad/check.py`
- `out/Parametric/` preview of the customizable version
- `cad/bridge_counterbores.py` reshapes the base's screw counterbores so they print without supports

The base prints outer face down, and each screw counterbore has the standoff sitting on top of it, so the standoff's first layer used to print over air. In the Vented 2-Plate base the two layers above each counterbore are now a slot and then a square, which the printer can bridge with straight lines. The screw holes and head recesses are otherwise unchanged.

## Customizable version

`cad/case.scad` rebuilds the case in OpenSCAD so each option can be chosen on its own:

- lid held by snap-fit or by four screws
- vents in the lid top, the lid walls and the floor, each on or off
- a 25, 30, 40 or 50 mm fan of any thickness, clipped into a cradle or screwed on, behind a logo or ring grill
- raised feet, wall-mount holes, extra headroom for a heatsink or HAT
- the Home Assistant logo inlay and the three colors

It was measured from the files in `out/`. With matching options it reproduces the snap-fit lid and base, the screw lid and base, and the 30 mm fan lid to within a few cubic millimeters, apart from three deliberate changes: the screw version also gets the SD card notch, the logo sits in a pocket instead of overlapping the lid, and the fan grill is the plain logo outline.

`python3 cad/check.py` renders every option combination and checks that each is one closed solid, that the lid and base do not collide, that the snap hooks and fan clips hold, and that a Pi 4 board and each fan size fit. It needs OpenSCAD and the packages in `cad/requirements.txt`.

Only the three fixed versions have been printed. The script has not yet been tried inside MakerWorld's customizer.

## Credit and license

Based on "HomeAssistant RPi 4 case" on MakerWorld (designer user_4235115671).

Licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), the license of the original.

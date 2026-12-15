# RPi4 Home Assistant Case

Raspberry Pi 4 case variants for a Home Assistant box.

Each version has its own folder, with `cad/`, `out/` and `pictures/` inside it and its MakerWorld listing text in `makerworld-listing.md`:

- `Vented 2-Plate/` vented case on two plates ([MakerWorld](https://makerworld.com/en/models/3769991-homeassistant-rpi-4-case-vented-remix))
  - `cad/bridge_counterbores.py` reshapes the base's screw counterbores so they print without supports
- `Vented Snapfit/` vented case with a snap-fit lid ([MakerWorld](https://makerworld.com/en/models/3775437-homeassistant-rpi-4-case-vented-snap-fit-remix)). Its listing uses the Vented 2-Plate photos.
- `Fan Snapfit/` snap-fit case with a fan ([MakerWorld](https://makerworld.com/en/models/3774527-homeassistant-rpi-4-case-fan-and-snap-fit-remix))
- `Parametric/` the customizable version for MakerWorld's Parametric Model Maker ([MakerWorld](https://makerworld.com/en/models/3822435-homeassistant-rpi-4-case-customizable-remix))
  - `cad/case.scad` the model, with `cad/check.py`
  - `cad/make_variants.py` writes the two files that go on MakerWorld from `cad/case.scad`
  - `cad/build_3mf.py` builds the print profile, a `.3mf` of `cad/case.scad` at its default settings
  - `cad/make_cover.py` makes the two MakerWorld covers (4:3 and 3:4) from a photo of the printed vented case
  - `out/` the two MakerWorld files and the print profile, with a rendered preview in `out/previews/`
  - `pictures/` the two covers

The base prints outer face down, and each screw counterbore has the standoff sitting on top of it, so the standoff's first layer used to print over air. In the Vented 2-Plate base the two layers above each counterbore are now a slot and then a square, which the printer can bridge with straight lines. The screw holes and head recesses are otherwise unchanged.

## Customizable version

`Parametric/cad/case.scad` rebuilds the case in OpenSCAD so each option can be chosen on its own:

- lid held by snap-fit or by four screws
- vents in the lid top, the lid walls and the floor, each on or off
- a 25, 30, 40 or 50 mm fan of any thickness, clipped into a cradle or screwed on, behind a logo or ring grill
- raised feet, wall-mount holes, extra headroom for a heatsink or HAT
- the Home Assistant logo inlay and the three colors

MakerWorld's customizer cannot hide a field that does not apply, but a listing can hold several `.scad` files and the visitor picks one. So `python3 cad/make_variants.py`, run from the `Parametric/` folder, splits the menu into two files, and those are what get uploaded:

- `Parametric/out/RPi 4 Case without Fan.scad` has no fan fields
- `Parametric/out/RPi 4 Case with Fan.scad` has the fan fields and no logo inlay

Edit `cad/case.scad` and regenerate; do not edit the two files by hand.

It was measured from the printable files of the three fixed versions. With matching options it reproduces the snap-fit lid and base, the screw lid and base, and the 30 mm fan lid to within a few cubic millimeters, apart from three deliberate changes: the screw version also gets the SD card notch, the logo sits in a pocket instead of overlapping the lid, and the fan grill is the plain logo outline.

`python3 cad/check.py`, also run from `Parametric/`, renders every option combination and checks that each is one closed solid, that the lid and base do not collide, that the snap hooks and fan clips hold, that a Pi 4 board and each fan size fit, and that the two MakerWorld files are current and build the same parts. It needs OpenSCAD and the packages in `cad/requirements.txt`.

Only the three fixed versions have been printed. Both files were tried in MakerWorld's customizer on 2026-12-14, one configuration each: the no-fan file with four screws, no feet, wall-mount holes and 5 mm of extra headroom, and the fan file with a 40 mm fan, 10 mm thick, on screw holes. The lid and base MakerWorld generated matched a local OpenSCAD render of the same settings in size, volume and surface area. The `.3mf` files the customizer exported for those two configurations hold the same parts on two plates and slice in Bambu Studio without errors. In the export the logo is not a separate part: the inlay is fused into the lid and the logo's faces are painted with the second filament.

## Credit and license

Based on ["HomeAssistant RPi 4 case"](https://makerworld.com/en/models/2156673-homeassistant-rpi-4-case) on MakerWorld (designer user_4235115671).

Licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), the license of the original.

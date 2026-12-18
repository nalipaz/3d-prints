# Ult Enclosure TPU Bands

TPU bands that hold down the lid clips on a filament spool enclosure, in place of rubber bands. The clips are in [Ult Enclosure Clips](../Ult%20Enclosure%20Clips/). The model is ["TPU bands for GreenHaro's Ult enclosure clips"](https://makerworld.com/en/models/3367659-tpu-bands-for-greenharo-s-ult-enclosure-clips) by MattT on MakerWorld. Each band is a 165 x 12 mm loop of 2 mm round cord with a thicker bar at one end.

![Two bands crossed over the lid of a spool enclosure](pictures/IMG_2417.jpeg)

![Four bands printed flat on the plate](pictures/IMG_2411.jpeg)

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License – Community Use (SDFL-C), which allows derivatives to be published only on MakerWorld, so they are kept in a private repo, linked here as the git submodule `private/`. `cad/original` and `out` in this folder are links into it, and lead nowhere for anyone without access to that repo. Only this README, the build script, the listing text and the photos are in this repository.

MakerWorld: https://makerworld.com/en/models/3367659-tpu-bands-for-greenharo-s-ult-enclosure-clips#profileId-4442269

The flat version is shared as a print profile under the original model, "Flat bottom, sticks to the plate - 0.2mm TPU 95A". It is not a remix and has no page of its own.

## What the script changes

As downloaded, the bands do not sit on the plate. The cords run from 0.49 mm to 2.49 mm above it, and only a strip about 2 x 10 mm under the thick end touches. The first two layers print that strip alone, and the cords start on layer 3 in the air, so they drop onto the plate without being pressed into it and do not stick.

`cad/trim_flat.py` cuts 0.7 mm off the bottom of every band and sets them back on the plate:

- each band has about 417 mm² on the plate, up from under 4 mm²
- the cords are 1.8 mm tall with a flat 1.2 mm wide underneath, instead of 2.0 mm round
- the thick end is 2.29 mm tall instead of 2.99 mm
- the support setting that one of the four bands carried is removed

Print settings are not changed. The file was sliced with Bambu Studio 2.9.2 (11 layers, about 30 minutes for four bands) and printed in Sunlu TPU 95A on an A1 with the textured PEI plate.

## Private files

- `cad/original/Lid_strap_1.3mf` the designer's print profile ("0.2mm layer, 2 walls, 15% infill") with four bands on the plate, saved from Bambu Studio 2.9.2 on 2026-12-17 with a Sunlu TPU filament preset.
- `out/lid-strap-flat.3mf` the same project after `trim_flat.py`.

To get the original again, download the print profile's 3MF from the model page ("Download 3MF").

## Build

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python cad/trim_flat.py
```

## Credit and license

Design by MattT, under MakerWorld's Standard Digital File License – Community Use (SDFL-C). The script is © Nicholas Alipaz, CC BY-NC-SA 4.0.

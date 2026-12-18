# Interchangeable Scraper

A plastic bed scraper for Bambu Lab printers with a blade that slides out and can be replaced. The model is ["Interchangeable Scraper - Bambu Lab v3"](https://makerworld.com/en/models/2178066-interchangeable-scraper-bambu-lab-v3) by MXDesign on MakerWorld. A side lock with a printed spring holds the blade, and the handle has an 8 mm hole at the back for hanging it or for an 8 x 3 mm round magnet.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow redistribution, so they are kept in a private repo, linked here as the git submodule `private/`. `out` in this folder is a link into it, and leads nowhere for anyone without access to that repo. Nothing in the model is changed, and only this README is in this repository.

## The two files

| File | Print profile | What it prints |
|---|---|---|
| `out/SCRAPER_V3_LOGO+BLADE_COLOR+(A1).3mf` | [With AMS - Logo / Spring Color + Blade (A1)](https://makerworld.com/en/models/2178066-interchangeable-scraper-bambu-lab-v3#profileId-2402003) | the scraper (handle, spring, two lock pieces and logo) and one blade |
| `out/SCRAPER_V3_3X_BLADES-2.3mf` | [3 X Blades](https://makerworld.com/en/models/2178066-interchangeable-scraper-bambu-lab-v3#profileId-2363465) | three spare blades |

## Print settings

Both files are the designer's profiles for an A1 with a 0.4 mm nozzle:

- 0.20mm Standard process changed to 0.16 mm layers, 4 walls and 25% gyroid infill
- no supports
- textured PEI plate

The scraper file uses two filaments. Filament 1 (Bambu PLA Matte, gray) prints the handle, spring and lock, and filament 2 (Bambu PLA Basic, green) prints the logo and the blade. The scraper body is set to 0.12 mm layers, and the plate prints one object at a time. The model page gives about 2 hours for it.

The blades file prints all three blades in filament 1, Bambu PLA Basic. The other four filaments in the file are not used and can be deleted. The model page gives about 30 minutes for the three.

The blade tip is 0.25 mm thick on purpose, so that it wears slowly. The designer also has a "Sharp Blades" profile on the model page, which is not saved here.

## Private files

- `out/SCRAPER_V3_LOGO+BLADE_COLOR+(A1).3mf` the scraper and one blade, as downloaded on 2026-12-17.
- `out/SCRAPER_V3_3X_BLADES-2.3mf` three spare blades, as downloaded on 2026-12-17.

To get them again, open each print profile from the table above on the model page and download its 3MF ("Download 3MF").

## Credit and license

Design by MXDesign, under MakerWorld's Standard Digital File License.

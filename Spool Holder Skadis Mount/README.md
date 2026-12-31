# Spool Holder Skadis Mount

A bracket that hangs Bambu Lab's own single spool holder, the one that comes with the A1, on an IKEA Skadis pegboard. The model is ["Skadis A1 spool holder - for original bambu holder"](https://makerworld.com/en/models/624119-skadis-a1-spool-holder-for-original-bambu-holder) by c4b2fire on MakerWorld. The bracket clips into the pegboard and the spool holder presses onto it. The designer says to mount it pointing down, so that the spool can turn freely.

The spool holder used to sit on the printer's upper arm. The [A1 X-Axis Cable Chain](../A1%20X-Axis%20Cable%20Chain/) runs where it was, so it moves to the pegboard behind the printer.

The model files are not in this repository. The original is under MakerWorld's Standard Digital File License, which does not allow redistribution, so they are kept in a private repo, linked here as the git submodule `private/`. `out` in this folder is a link into it, and leads nowhere for anyone without access to that repo. Nothing in the model is changed, and only this README is in this repository.

MakerWorld remix page: none. This has not been shared as a remix.

## Which version

Bambu changed the spool holder around 2025, and the designer has a print profile for each kind:

- a holder screwed together from several parts takes the older version, the profile "A1 - 0.2mm layer, 5 walls, 20% infill"
- a holder molded in one piece is slightly wider and takes the newer version

The file here is the newer one, the designer's profile ["For new Bambu spool holder (from approx. 2025)"](https://makerworld.com/en/models/624119-skadis-a1-spool-holder-for-original-bambu-holder#profileId-1568833). It is one part, `skadis spool holder ab 2025 v2`, on one plate.

The printer here was bought in November 2026, so its holder is the newer kind.

The fit is tight on purpose, and the breakages in the reviews (253 read on 2026-12-31) are nearly all about fit, not filament: the bracket was too narrow for the holder and cracked when the holder was pressed on. Few reviewers name what they printed in. Of those who do, PETG broke on fitting for two and was fine for three, PLA+ was fine for three and lost its hooks after two weeks for one, and the one who names plain PLA had it break from the snug fit. One reviewer with a holder from early 2026 found the bracket 2 to 3 mm too tight, and another with a 2026 holder had a perfect fit.

Measured from the mesh in this file, the bracket is a core between two flanges, like a cable reel. The holder's clamp was measured with calipers on 2026-12-31:

| | Bracket | Holder's clamp | Clearance |
|---|---|---|---|
| Gap between the flanges, which the clamp sits in | 37.0 mm | 36.19 mm wide | 0.81 mm |
| Core, long side | 40.1 mm | 40.50 mm opening | 0.40 mm |
| Core, short side | 20.1 mm | 20.97 mm opening | 0.87 mm |

One face of the gap prints on supports, so it may come out a little under 37 mm, but there is room for that. The tightest fit is the long side of the core, with 0.2 mm a side. Each flange is 3.75 mm thick and the bracket is 44.5 mm wide overall.

Printed on 2026-12-31 from this file as downloaded, lying flat, in the PLA that came with the printer. The holder fits well.

If the holder does not go on with gentle pressure, do not force it.

## maramao's wider profile

There is a third profile under the same model, ["1mm Wider internal groove"](https://makerworld.com/en/models/624119-skadis-a1-spool-holder-for-original-bambu-holder) by maramao. Measured the same way, it is no wider than the designer's newer version: the gap between the flanges is 37.0 mm and the core is 40.1 x 20.1 mm in both. Its extra millimetre is over the designer's older version. The differences are these:

| | Designer's newer version | maramao's |
|---|---|---|
| Flange thickness | 3.75 mm | 4.0 mm |
| Width overall | 44.5 mm | 45.0 mm |
| Orientation on the plate | lying on one flange | upright, on the hooked edge, both flanges vertical |
| Faces of the gap | one prints on supports | both are plain walls |
| Saved settings | PLA, 5 walls, 5 top and bottom layers, 20% gyroid | ABS, 5 walls, 4 top and bottom layers, 10% gyroid, first layer at the default 50 mm/s |

Printed upright, the gap should come out closer to 37.0 mm, because neither face rests on supports. The layers then run across the hooks, though, where the designer's orientation keeps each hook's whole outline within its layers.

## Print settings

The file is set up for an A1 with a 0.4 mm nozzle:

- 0.20mm Strength process with 5 walls, 5 top and 5 bottom layers, and 20% gyroid infill
- supports on, tree (auto); the designer says the print needs them
- brim on auto
- first layer speed 25 mm/s and first layer infill 50 mm/s
- textured PEI plate

The file is as downloaded, with Bambu PLA Basic: nozzle 220 °C, plate at 65 °C. The designer printed it in PLA+, says plain PLA may not be strong enough, and suggests PETG for a more reliable part. The model page gives 1.8 hours for this profile.

## Private files

- `out/skadis_spool_holder_ab_2025.3mf` the designer's print profile for the newer holder, downloaded and saved from Bambu Studio 2.9.2 on 2026-12-31.

- `out/WiderSpoolHolder.3mf` maramao's print profile, as downloaded on 2026-12-31 and not saved again.

To get either again, pick the print profile on the model page and download its 3MF ("Download 3MF").

## Credit and license

Design and print profile by c4b2fire, under MakerWorld's Standard Digital File License. The second print profile is by maramao.

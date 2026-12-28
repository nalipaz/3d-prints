# MakerWorld listing: Ult Enclosure TPU Bands

Published 2026-12-17: https://makerworld.com/en/models/3367659-tpu-bands-for-greenharo-s-ult-enclosure-clips#profileId-4442269

This listing is a print profile uploaded under someone else's model, ["TPU bands for GreenHaro's Ult enclosure clips"](https://makerworld.com/en/models/3367659-tpu-bands-for-greenharo-s-ult-enclosure-clips) by MattT. It is not a new model or a remix: the bands are his, with 0.7 mm trimmed off the bottom so they print flat on the plate. The title, summary, description, tags and category are the ones on his page and are not ours to set. What we write is the print profile and a comment on the model page.

`out/lid-strap-flat.3mf` is the print profile, built by `cad/trim_flat.py`.

## Print profile

**Profile name**

Flat bottom, sticks to the plate - 0.2mm TPU 95A

**Profile description**

Same bands, trimmed so they sit flat on the build plate.

In the original profile the 2 mm cords start 0.5 mm above the plate and only a small strip under the thick end touches it. The cords begin printing in the air on layer 3 and drop onto the plate, so they don't stick well. Here 0.7 mm is cut off the bottom of each band. The cords now print from the first layer with a 1.2 mm wide flat underneath, and each band has about 417 mm² on the plate.

What changed in size: the cords are 1.8 mm tall instead of 2.0 mm, and the thick end is 2.3 mm instead of 3.0 mm. Length and width are the same, and the bands fit the clips the same way.

Settings: 0.2 mm layers, 2 walls, 15% infill, no supports, no brim. Four bands on the plate, 11 layers, about 5 g and 30 minutes.

Printed on an A1 with the textured PEI plate in Sunlu TPU 95A at 220 °C nozzle and 50 °C bed, fed from the external spool holder. If you use another TPU, switch to your own filament preset and keep the speed limit low (this one is 3.2 mm³/s).

## Print settings

- Printer: Bambu Lab A1, 0.4 mm nozzle
- Plate: Textured PEI, 50 °C
- Filament: Sunlu TPU 95A, 5.22 g. The preset is the Generic TPU one for the A1 with the temperatures from the spool's packaging: 220 °C nozzle, 50 °C bed. Flow limit 3.2 mm³/s.
- Print time: 30 min 22 s for four bands
- Layer height: 0.20 mm, 11 layers
- Walls: 2
- Infill: 15% grid
- Brim: none (set to auto, which adds none)
- Supports: none
- Orientation: lying flat, as in the original profile

These are the settings of the designer's profile, the A1's 0.20 mm Standard, with the filament preset swapped. Time and weight are from slicing `out/lid-strap-flat.3mf` with Bambu Studio 2.9.2.

On upload MakerWorld warns that the machine G-code was changed and that it will strip the change. That is expected. The project's start G-code has the vibration check at the start of the print commented out and is otherwise the stock A1 one, so the uploaded profile runs the stock start sequence.

## Comment on the model page

Posted 2026-12-18 as a comment, not a rating, so the original profile's score is left alone. The text is as below, with three photos attached in this order: `IMG_2417.jpeg`, `IMG_2411.jpeg`, `IMG_2418.jpeg`.

Thanks for these, they work well on my enclosure. On my first try they didn't stick to the plate, and it turned out the cords sit about 0.5 mm above the bed in the profile, so only the thick end touches. I uploaded a print profile with 0.7 mm trimmed off the bottom so the bands print flat from the first layer. It printed cleanly for me in TPU 95A on an A1, no supports or brim.

## Tags and category

None of our own. A print profile uses the model's.

## License

Standard Digital File License – Community Use (SDFL-C), the model's license. It allows derivatives to be published only on MakerWorld and only under the same license.

## Model files

- `out/lid-strap-flat.3mf` the print profile. It is kept in the private submodule, like the original in `cad/original/Lid_strap_1.3mf`.

## Pictures

No covers. A print profile under someone else's model does not take its own.

Photos in `pictures/`:

1. `IMG_2411.jpeg` the four bands as printed, still on the textured PEI plate. They are green Sunlu TPU 95A.
2. `IMG_2417.jpeg` two bands crossed over the lid of a spool enclosure, hooked into the green lid clips. Two hygrometers and a pegboard are in the frame. Cropped at the top to 4284 x 4462 to leave out framed pictures on the wall, and saved upright.
3. `IMG_2418.jpeg` the same lid from closer and lower, showing a band looped through a clip's ear.

`IMG_2411.jpeg` and `IMG_2418.jpeg` are stored sideways with a rotation tag, the way the phone saved them. If MakerWorld shows one on its side, rotate it there.

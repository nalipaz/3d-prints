# Kirkland Wrap Roll Holder

End holders that mount a roll of wrap on a dispenser's rod. The model is parametric: give it the core and rod diameters and the hub, arms and flange size themselves. The defaults fit a Kirkland (Costco) cling wrap roll, which has a wider core than most rolls at 35.28 mm inside, on a 10 mm rod. These were made for a Jonakee bamboo wrap dispenser, whose listing gives 28 mm as the largest core it takes and whose own holders are too small to grip the Kirkland core. They grip the 10 mm rod with a split sleeve so they stay put, and hold the core with three curved spring arms. The dispenser is the Jonakee 15 inch model (Amazon ASIN B0F1KCL5MY): a bamboo box 17 x 3.5 x 3.5 inches with a stainless steel rod along its length and a plastic holder at each end of the roll. It was listed as unavailable on Amazon on 2026-12-15; the holders should work in any dispenser that carries the roll on a 10 mm rod, but the Jonakee is the only one tried. Prints flange down with no supports.

MakerWorld: https://makerworld.com/en/models/3829467-parametric-wrap-roll-holder-for-any-core-and-rod

- `cad/roll_holder.scad` the model, written for OpenSCAD and for MakerWorld's Parametric Model Maker
- `out/roll-holder-35mm.3mf` Bambu Studio project with a pair of holders (A1, 0.20 mm, PETG)
- `out/roll-holder-35mm.stl` the same pair as a bare mesh
- `out/rod-stop.stl` a pair of rod stops. `out/roll-holder-35mm.3mf` has the holders and the stops on one plate as two objects, so either can be deleted in the slicer. In the script, "What to make" (`part`) puts both, the holders only or the stops only on the plate
- `out/previews/` renders, `rod-stop.png` among them, and `how-it-works.png`, a drawing of the roll and holders in the box
- `pictures/` photos of the printed holders in the dispenser and of the rod stops in place (`IMG_2527.jpeg` to `IMG_2529.jpeg`), and the two MakerWorld covers cut from one of the holder photos
- `cad/how-it-works.svg` the source of that drawing. To make the picture, open it in Chrome at 1664 x 1248 and take a screenshot.
- `makerworld-listing.md` the text of the MakerWorld listing
- `cad/build_3mf.py` rebuilds every `.3mf` and `.stl` in `out/` from the `.scad`, and writes the repo's PETG print settings into each `.3mf` (needs OpenSCAD)
- `cad/project_settings.config` the print settings the build puts in the `.3mf`

![A printed holder on the rod, pushed into the end of the roll](pictures/cover-4x3.jpeg)

## How it works

![The roll on the rod in the box, with one end enlarged](out/previews/how-it-works.png)

The arms are spirals in the flat plane, so each layer runs the full length of an arm and the arm bends without splitting along layer lines. Relaxed, the tips sit on a 37.88 mm circle; the core squeezes each one in by 1.3 mm. The top 5 mm of the arms taper so the core slides on.

Inside the hub a split sleeve grips the rod. The hole at the flange end is 10.3 mm, a sliding fit on the 10 mm rod. The sleeve narrows to 9.4 mm at its top, 12 mm further in, so its four fingers spring open by 0.3 mm each when the rod goes through. Push the rod in from the flange side. `out/previews/section.png` shows the sleeve in a cutaway.

Print it in PETG. The arms stay squeezed for as long as a roll is on, and PLA relaxes under a steady load.

## Rod stop

The rod rests in a channel cut into each end of the box, open toward the lid. With the box flat on a counter the rod sits at the bottom of the channel. Hung on a wall, the channel points forward and the rod can roll along it toward the lid. A rod stop fills the channel between the rod and the lid. It is optional and the holders work without it.

The stop lies flat when printed. One end is curved to the rod, two bowed sides press on the channel walls, and a narrower tip reaches into the notch in the lid, so the closed lid keeps the stop in. Its length is the gap from the rod to the box's top edge, plus the lid notch, less 0.3 mm of play: 45.28 mm at the defaults.

| | |
|---|---|
| Gap from the rod to the box's top edge, rod in place | 35.82 mm, measured |
| Lid notch depth | 9.76 mm, measured |
| Channel width | 10.96 mm, measured. It varies a little along the channel, since it is cut in wood. The sprung sides are 12.56 mm across when relaxed and the solid ends are 10.66 mm. |
| How far the channel is cut into the wall | 4.5 mm, measured. The stop is that thick. |

The first print, on 2026-12-29, was made before the width and the cut depth were measured, at guesses of 10.4 mm and 8 mm, and was wrong in two ways. It took 35.82 mm as the depth of the whole channel and subtracted the rod, so it ended level with the box's top edge and never reached the lid notch. And its sides, 1.1 mm thick and bowed 0.4 mm past the channel, were too weak to hold it in: at 11.2 mm across they were only 0.24 mm wider than the channel. The current version is 10 mm longer, with sides 1.8 mm thick bowed 0.8 mm past the channel on each side. It was printed the same day and fits tight in the channel.

![A rod stop in the channel, curved end on the rod, tip above the rim](pictures/IMG_2528.jpeg)

Sliced on their own with Bambu Studio 2.9.2, the pair of stops took 13 min 46 s and 2.36 g. `out/roll-holder-35mm.3mf`, holders and stops together, slices to 1 h 3 min 18 s and 17.07 g, no supports.

## Measurements

Taken from the Jonakee holder with calipers:

| What | Stock | Model |
|---|---|---|
| Flange diameter | 44.87 | 44.87 |
| Overall length | 28.36 | 28.36 |
| Rod hole | 10.38 | 10.3, closing to 9.4 at the grip fingers |
| Key slot width | 5.17 | left out |
| Across both key slots | 15.70 | left out |
| Hub inside diameter, beyond the keyed ring | 17.53 | 17.6 |
| Hub outside diameter | 19.93 | 20.4 |
| Across the stock spring fingers | 27.70 | not used |

The rod is 10 mm. The stock holder's two key slots are left out because a round rod has nothing to fit them; set `key_width` to bring them back. The ring the rod passes through at the flange end is 3 mm thick, which is a guess: its thickness on the stock part was not measured.

## Parameters

- **Core diameter**, 25 to 60 mm. The inside of the cardboard core.
- **Rod diameter**, 6 to 16 mm.
- **Squeeze**, 1.3 mm by default. Raise it if the roll slips, lower it if the roll is hard to push on.
- **Rod grip**, 0.6 mm by default. Raise it if the holder slides on the rod, lower it if the rod is hard to push through.
- Arm count and height.
- Grip finger length, hole clearance, key slots and ring thickness.
- Flange thickness, overall length, number of copies, color.

Three settings are automatic when left at 0:

- **Hub inside diameter**: the rod plus 7.6 mm, or 45% of the core if that is larger, and never so large that the arms have less than 5 mm of room between hub and core.
- **Arm thickness**: 1.4 mm at the default size, scaled with the length of the arm between 1.0 and 2.4 mm, so the arms of large and small holders are about as stiff.
- **Flange diameter**: the core plus 9.59 mm, which gives the Jonakee holder's 44.87 mm at the default size.

When the core is too small to fit a hub and arms around the rod, the script draws a message giving the smallest core that works, in place of the part. A 16 mm rod needs a core of at least 30.5 mm.

Twelve combinations across those ranges were built on 2026-12-15 and all came out as closed, printable meshes: cores of 25, 28, 30, 32, 35.28, 45, 50 and 60 mm with rods of 6, 8, 10, 12 and 16 mm, with 3 and 4 arms. The default model is the same shape as before the automatic sizing was added. Only the default size has been printed.

Printed in PETG with a squeeze of 1 mm: the holders gripped the rod and held the roll, with the roll a little looser than wanted. The default squeeze is now 1.3 mm, and that setting has not been printed yet.

## Rebuild

```bash
python3 cad/build_3mf.py
```

License: CC BY-NC-SA 4.0, see [LICENSE.md](../LICENSE.md).

# MakerWorld listing: Kirkland Wrap Roll Holder

Live listing: https://makerworld.com/en/models/3829467-parametric-wrap-roll-holder-for-any-core-and-rod

Published 2026-12-16. Checked against the live page the same day: the title, description, profile name, profile description, license and model files match this file, and the tags, category and photo order below are copied from the page. The page has both covers and the customizer. The drawing `out/previews/how-it-works.png` is not on the page.

`cad/roll_holder.scad` is the customizer file (Parametric Model Maker) and `out/roll-holder-35mm.3mf` is the print profile. On MakerWorld the summary is the first paragraph of the description.

The rod stop was added to the repo on 2026-12-28 and to the page on 2026-12-29, in two steps. The first edit went live within the hour: the customizer script with an either-or "What to make" menu, `out/rod-stop.stl` in the model files, the "Rod stop" paragraph, and a second print profile, "0.2mm layer, 2 walls, PETG, rod stops, pair". The second edit, submitted the same day, replaces that with what this file describes: the script whose "What to make" offers both parts on one plate (the default), the holders only or the stops only; one print profile, `out/roll-holder-35mm.3mf`, with both parts on one plate, under the profile name and description below; the reworded "Rod stop" paragraph; and no separate rod stop profile. MakerWorld reviews an edit before it goes live, usually within 24 hours; when checked right after submitting, the page still showed the first edit. Check the page against this file once the review is done.

A first version of the stop was printed on 2026-12-29: it was too short to reach the lid notch and its sides were too weak. The current, longer and stiffer version was printed the same day and fits tight in the channel. Its width (10.96 mm) and thickness (4.5 mm) are measured.

## Title (48 characters, limit is 50)

Parametric Wrap Roll Holder for Any Core and Rod

## Summary

End holders that mount a roll of wrap on a dispenser's rod. Enter the inside diameter of your roll's core and the diameter of your rod, and the customizer sizes the holder to match. The default fits a Kirkland (Costco) cling wrap roll, which has a wider core than most at 35.28 mm, on a 10 mm rod.

## Description

Kirkland cling wrap from Costco comes on a wider tube than most rolls: the core measures 35.28 mm inside. Wrap dispensers that carry the roll on a rod are usually made for smaller cores. Mine is a Jonakee bamboo dispenser for 15 inch rolls: a box 17 x 3.5 x 3.5 inches with a stainless steel rod, 10 mm across, running its length. The roll sits on the rod between two plastic end holders. Its listing gives 28 mm as the largest core it takes. Its holders sit loose in the Kirkland core, so the roll wobbles and does not turn with the rod.

These holders replace them, and they need no other parts. Spring arms press against the inside of the core, and a split sleeve grips the rod. The model is parametric, so it is not limited to this roll and this rod: measure yours and enter the two numbers.

**How it holds the roll**

Three curved arms spring outward from the hub. Relaxed, their tips sit 2.6 mm wider than the core, so pushing the roll on squeezes each arm in by 1.3 mm and the arms push back. The top of each arm is tapered so the core slides on.

The arms are printed lying in the layer plane. Every layer runs the whole length of an arm, so the arm bends without splitting.

**How it holds the rod**

Inside the hub is a sleeve split into four fingers. The hole is 0.3 mm larger than the rod at the flange and narrows to 0.6 mm smaller than the rod at the fingers, so they spring open around the rod and keep the holder from sliding. For a 10 mm rod that is 10.3 mm narrowing to 9.4 mm. Push the rod in from the flange side.

**What you can change**

The two numbers you have to enter:

- Core diameter, 25 to 60 mm. Measure the inside of your roll's cardboard core.
- Rod diameter, 6 to 16 mm.

The hub, arm thickness and flange size themselves from those two. A bigger roll gets a wider hub and thicker arms, so large and small holders grip about as hard. Anything set to 0 is automatic, and you can override it:

- Squeeze. Raise it if the roll slips, lower it if the roll is hard to push on.
- Rod grip. Raise it if the holder slides on the rod.
- Number of arms, arm thickness and arm height.
- Hub diameter, flange diameter, overall length and how many holders are on the plate.

A thick rod leaves no room for the arms in a small core. If that happens the customizer shows a message with the smallest core that works, in place of the part. A 16 mm rod needs a core of at least 30.5 mm.

The Jonakee holder has two key slots beside the rod hole. They are left out here because a round rod does not use them. Set the key slot width to 5.2 to bring them back.

**Rod stop (optional)**

In the Jonakee box the rod rests in a channel at each end, open toward the lid. If you hang the box on a wall, the channel points forward and the rod can roll along it. A rod stop is a block that fills the channel between the rod and the lid. One end is curved to the rod, two bowed sides press on the channel walls, and a tip reaches into the notch in the lid so the closed lid holds it in. In the customizer, "What to make" puts the holders and the stops on one plate, or either on its own. The print profile has both; the stops are a separate object, so delete it in the slicer if you do not need them. Enter the gap from the rod to the box's top edge, the channel's width, the depth of the lid notch and how thick the stop should be. I printed a pair at the default size and they fit tight in my box.

**Printing**

Print flange down with no supports. Use PETG. The arms stay squeezed for as long as a roll is on, and PLA slowly relaxes under a steady load.

I printed a pair at the default size with a squeeze of 1 mm, for the Kirkland roll on a 10 mm rod. They held the rod well and held the roll, but I wanted the roll a little tighter, so the default is now 1.3 mm. I have not printed that setting yet. If your roll is too tight or too loose, change the squeeze by 0.2 or 0.3 mm and print again.

The other sizes are scaled from that one and I have not printed them, so if you make one, a comment saying how it fit would help.

**Source**

The OpenSCAD file is on GitHub: https://github.com/nalipaz/3d-prints/tree/main/Kirkland%20Wrap%20Roll%20Holder

## Print profile

**Profile name**

0.2mm layer, 2 walls, PETG, no supports

**Profile description**

Two holders at the default size, for a Kirkland roll (35.28 mm core) on a 10 mm rod, flange down, and two rod stops for the Jonakee dispenser's rod channel (35.82 mm from the rod to the rim, lid notch 9.76 mm, 10.96 mm wide, cut 4.5 mm into the wall), lying flat. The stops keep the rod from rolling forward when the dispenser hangs on a wall. They are a separate object: delete it in the slicer if you do not need them. Standard 0.20 mm settings for the A1 with a 0.4 mm nozzle on a textured PEI plate, 2 walls, 15% infill. No supports are needed. Use PETG: the spring arms stay squeezed while a roll is on, and PLA relaxes over time.

## Print settings

- Printer: Bambu Lab A1, 0.4 mm nozzle
- Plate: Textured PEI, 80 °C
- Nozzle: 250 °C first layer, 245 °C after
- First layer speed: 30 mm/s, infill 50 mm/s
- Filament: Sunlu PETG, 17.07 g for the two holders and two rod stops
- Print time: 1 h 3 min 18 s
- Layer height: 0.2 mm
- Walls: 2
- Infill: 15%
- Supports: none
- Orientation: flange down

Layer height, walls and infill are the A1's standard 0.20 mm profile, unchanged. The temperatures are those of the filament preset "SUNLU PETG @BBL A1 - Proper Temps". The first layer is slowed from the profile's 50 mm/s (105 mm/s for its infill); `cad/build_3mf.py` writes these settings into the profile. Time and weight are from slicing `out/roll-holder-35mm.3mf` with Bambu Studio 2.9.2. The test pair was printed on the A1 in gray Sunlu PETG with the squeeze at 1 mm, before the first layer was slowed.

## Tags

kirkland, costco, cling wrap, plastic wrap, wrap dispenser, roll holder, jonakee, kitchen, parametric, customizable

MakerWorld's upload flow allows 10 tags. On 2026-12-29 these five were removed to get under the limit: stretch wrap, 10mm rod, replacement part, openscad, no supports.

## Category

Household > Other House Models

## License

CC BY-NC-SA 4.0

## Model files

- `out/roll-holder-35mm.3mf` the print profile, holders and rod stops on one plate
- `cad/roll_holder.scad` for the Parametric Model Maker
- `out/roll-holder-35mm.stl`
- `out/rod-stop.stl`

## Covers and pictures

Both covers are cut from `pictures/IMG_2397.jpeg` and are in `pictures/`:

- `cover-4x3.jpeg` the 4:3 cover, 2000 x 1500
- `cover-3x4.jpeg` the 3:4 cover, 1500 x 2000

Photos in `pictures/`, in the order they are on the page, after the cover. The printed holders are gray PETG, printed with the squeeze at 1 mm.

1. `IMG_2397.jpeg` a holder on the rod, pushed into the end of the Kirkland roll, in the open box
2. `IMG_2396.jpeg` the printed holder next to the dispenser's own holder
3. `IMG_2394.jpeg` a holder on the rod before the roll is pushed over it
4. `IMG_2395.jpeg` the roll on the rod with a holder seated in its end, seen from the flange side
5. `IMG_2392.jpeg` the closed dispenser from the front
6. `IMG_2391.jpeg` the closed dispenser with the roll inside, seen from the cutter side

Photos of the rod stops in place, taken 2026-12-29. They are in `pictures/` and **not on the page yet**; add them after the six above, in this order:

7. `IMG_2528.jpeg` close view of a rod stop in the channel, its curved end on the rod and its tip above the box's top edge
8. `IMG_2529.jpeg` the lid coming down, with the stop's tip standing above the rim under the notch in the lid
9. `IMG_2527.jpeg` the open box from above with a stop in the channel at the end of the roll

`out/previews/how-it-works.png` has not been uploaded. It would go after the first photo. It is a drawing, 1664 x 1248, of the roll on the rod in the box with a holder at each end, and an enlarged view of one end with the spring arm, split sleeve, core and rod labeled. The roll's 52 mm outside diameter and the box wall thickness in it are estimates. The rod is drawn resting in the box ends, which the photos confirm.

Other renders in `out/previews/`: `rod-stop.png` (the pair of rod stops), `both.png` (holders and stops as the default plate), `top.png`, `iso.png`, `underside.png`, and `section.png`, a cutaway that shows the rod grip sleeve.

The photos are stored sideways with a rotation tag, the way the phone saved them. If MakerWorld shows one on its side, rotate it there. The covers have the rotation applied.

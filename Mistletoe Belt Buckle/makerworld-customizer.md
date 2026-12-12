# MakerWorld customizer: Mistletoe Belt Buckle

The customizer script is `cad/buckle.scad`. MakerWorld's Parametric Model Maker runs it, so visitors can type their own phrase and download a buckle made for them.

## What visitors can change

- **Theme:** Christmas or New Year's Eve. New Year's Eve replaces every setting that is still at its Christmas default: the phrase becomes "Kiss Me at Midnight," the buckle, jaws, phrase plate, and frame turn black, the lettering and first accent turn gold, the second accent turns white, and the frame becomes fireworks. A customizer menu cannot change the other fields on screen, so the fields keep showing the Christmas values. Any field the visitor edits wins over the theme. One side effect: under New Year's Eve, a visitor cannot pick the exact Christmas default for a single color, because the script reads that as "untouched." A slightly different shade works.
- **Phrase plate style:** engraved (the default) or flush two-color.
- **Phrase:** two lines of text. Leave the second line empty for a one-line phrase. Long phrases shrink to fit the face.
- **Font:** a picker with MakerWorld's fonts. The default is Lora Bold Italic, the closest match I found to the Georgia Bold Italic on the printed buckle.
- **Largest letter height and line spacing.**
- **Belt width and thickness:** the buckle resizes around the belt.
- **Colors:** body, lettering, phrase plate, and jaws with pins. The jaws default to the body color so the printer only changes color in the three lettering layers.
- **Clip-on frame:** "Theme's frame" (holly or fireworks), plain, candy cane, holly, snowflakes, string lights, fireworks, or stars, with its own colors. There is no "no frame" option, because the frame is what holds the phrase plate on. The frame resizes with the belt, so it fits whatever buckle the visitor generates.
- **Buckle plate contents:** everything, or only the buckle, the jaws, or the pins.

## Plates

- **Plate 1:** buckle, lettering, jaws, and pins.
- **Plate 3:** the swappable phrase plate. To change the phrase later, a visitor only prints this plate again.
- **Plate 2:** the clip-on frame, when one is chosen. The frame has its own base color, so sharing a plate with the buckle would mean a color change on every layer.
- **Assembly view:** a preview of the buckle from the front with the frame clipped on. It is not part of the download.

Because the script uses plates, MakerWorld only offers a 3MF download from the customizer, not STL. The STL files in the listing cover that.

## How to add it to the listing

1. Open the listing's edit page and add `cad/buckle.scad` as a model file. MakerWorld sees the `.scad` file and adds a Customize button.
2. Open the Parametric Model Maker from that page and let it render.
3. Open the profile configuration (top right) and turn off Auto Arrangement. The lettering is a separate colored part that sits inside the body, and auto-arrange may pull the two apart.
4. Click Upload inside the Parametric Model Maker. Changes are only saved after that click.

## What to test in the Parametric Model Maker

I checked the script on this Mac with OpenSCAD 2026.10.11. The body, jaws, and pins match the printed model to within 0.04 cubic mm, and all four frames match the Python frames exactly at 39 mm and 30 mm belts. I could not run it inside MakerWorld, so these need a look there:

- The default font shows as Lora Bold Italic and the font picker works.
- The 3MF download has the lettering as its own color, still seated in the body.
- A short phrase ("Kiss Me"), a long one-line phrase, and a different belt width all generate.
- Each frame generates on plate 2 and keeps its inlay colors.
- Parts sit in the middle of each plate. The script assumes the customizer puts the origin at the plate center.
- Generation finishes without a timeout.

## How the frame clips on

The frame has eight short arms, four on the top rail and four on the bottom. On each rail, two flank the stem socket and two sit out toward the ends, so a knock on either end of the frame is held close to where it lands. The right-hand end arm is narrower (6.1 mm against 11 mm) and stops 13 mm short of the end, because the right hinge pin sits at the same depth as the notches. Each arm ends 10.7 mm behind the front face, a little over half the buckle's depth, and has a hook that drops into a notch cut into the outside of the rail. Nothing reaches the back of the buckle, so the wearer's body cannot push the clips off. The top arms sit against the stem socket, which stops the frame from sliding sideways.

The hook and the notch are square on the side that faces the front and sloped on the other. The slope lets the arm ride over the rail when the frame goes on. The square side means a pull on the frame cannot wedge the arms open. To take the frame off, lift the four bottom arms away from the rail one at a time, starting at one end, and tilt the frame forward.

The frame overhangs the buckle by 2.5 mm at the top and bottom but only 1.0 mm at the left and right ends (`over_x`), so a hand brushing past has less to catch. The decorations near the ends sit farther in to suit, and the string-light bulbs on the two sides lie along the wire.

An earlier version had a bump that sloped on both sides. It let go as easily as it snapped on, it had clips only in the middle, and a frame got knocked off during use. Those files are in `out/archive/v2-sloped-clips`.

Fits are tight on purpose: 0.1 mm between arm and rail, and the hook sits 0.55 mm into a 0.7 mm notch with 0.1 mm of play front to back. Loosen `arm_c` or lower `clip_bump` in the script if a printer makes the frame too hard to push on.

Buckles printed before this change have no notches or sloped ones, so these frames do not lock on them. The earlier frames with long hooks are in `out/archive/frames-v1-long-hooks`.

## How the swappable plate works

The phrase plate is 1.2 mm thick and lies on the buckle face. The frame has a matching pocket in its back and overlaps the plate by 2.5 mm all the way around, so clipping the frame on traps the plate. To swap phrases, unclip the frame, change plates, and clip it back on. With a swappable plate the buckle face is blank and the frame is 2.6 mm thick instead of 1.6 mm.

STL files for the standard 39 mm belt are in `out/swappable`, exported from the script. Each frame's files are centered on the same spot, so load one frame at a time (its base and color files together, as one object with multiple parts).

## Engraved or flush

- **Engraved:** the plate is two stacked layers. The 0.6 mm face prints first in the plate color with the letters left open. The 0.6 mm layer behind it prints in the text color and shows through the letters. The two colors never share a layer, so the printer changes filament once for the whole plate. Without an AMS, a single manual filament change at 0.6 mm does the same job. The letters end up sunk 0.6 mm into the face.
- **Flush two-color:** the letters are level with the face. The printer changes color on each of the first three layers, which wastes more filament than the lettering uses. It is worth it for very thin fonts, where a narrow engraved groove would hide the color at the bottom.

## Limits to know about

- MakerWorld only renders its own fonts. Georgia is not one of them, so the customizer lettering looks slightly different from the original files.
- A phrase with only spaces, or with characters the chosen font lacks, gives a blank face.
- Belt widths other than 39 mm have not been printed.

## Keeping the two models in step

`cad/buckle.py` is still the source for the STL files in the listing. `cad/frames.py` is the source for the frame STL files. `cad/buckle.scad` is a port of both, and it is the only source for the swappable phrase plate and the pocketed frames. A change to one needs the same change in the other.

## Sources

- Unofficial Parametric Model Maker docs: https://nelsonjchen.github.io/unofficial-makerworld-parametric-model-maker-openscad-docs/
- Multi-color support (v0.9.0): https://forum.bambulab.com/t/paramatric-model-maker-v0-9-0-support-multi-color-modeling/100160
- Multi-plate and fonts (v0.10.0): https://forum.bambulab.com/t/parametric-model-maker-v0-10-0-multi-plate-3mf-generation/144618

# RPi4 Home Assistant Case

Raspberry Pi 4 case variants for a Home Assistant box:

- `out/Vented 2-Plate/` vented case on two plates ([MakerWorld](https://makerworld.com/en/models/3769991-homeassistant-rpi-4-case-vented-remix))
- `out/Vented Snapfit/` vented case with a snap-fit lid ([MakerWorld](https://makerworld.com/en/models/3775437-homeassistant-rpi-4-case-vented-snap-fit-remix))
- `out/Fan Snapfit/` snap-fit case with a fan ([MakerWorld](https://makerworld.com/en/models/3774527-homeassistant-rpi-4-case-fan-and-snap-fit-remix))
- `pictures/` photos of the printed cases
- `makerworld-listing-vented-2-plate.md`, `makerworld-listing-vented-snapfit.md`, `makerworld-listing-fan-snapfit.md` listing text as published on MakerWorld, one file per listing
- `cad/bridge_counterbores.py` reshapes the base's screw counterbores so they print without supports

The base prints outer face down, and each screw counterbore has the standoff sitting on top of it, so the standoff's first layer used to print over air. In the Vented 2-Plate base the two layers above each counterbore are now a slot and then a square, which the printer can bridge with straight lines. The screw holes and head recesses are otherwise unchanged.

## Credit and license

Based on ["HomeAssistant RPi 4 case"](https://makerworld.com/en/models/2156673-homeassistant-rpi-4-case) on MakerWorld (designer user_4235115671).

Licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), the license of the original.

# 3D prints

Models I've designed or remixed for printing, mostly on a Bambu Lab printer.

| Project | What it is |
|---|---|
| [A1 Hygrometer Mount](A1%20Hygrometer%20Mount/) | Press-on frame for the Bambu A1 touchscreen with a tab that holds a round mini hygrometer |
| [A1 Side Drag Chain](A1%20Side%20Drag%20Chain/) | Drag chain for the cable on the side of a Bambu Lab A1, by Kar Fai on MakerWorld (model files not included) |
| [A1 X-Axis Cable Chain](A1%20X-Axis%20Cable%20Chain/) | Cable chain for the print head cable of a Bambu Lab A1, by Victory on MakerWorld (model files not included) |
| [A1 Y-Axis Cable Chain](A1%20Y-Axis%20Cable%20Chain/) | Cable chain for the heated bed cable of a Bambu Lab A1, by MingtaoYe on MakerWorld (model files not included) |
| Barber Pole | Private project, kept in its own repo and linked here as a git submodule (files not included) |
| [AMS Lite Skadis Mount](AMS%20Lite%20Skadis%20Mount/) | Bracket that hangs an AMS Lite on an IKEA Skadis pegboard, by Westeros Designs on MakerWorld (model files not included) |
| [Caliper Battery Cover](Caliper%20Battery%20Cover/) | Replacement battery door for a Vinca DCLA-0605 digital caliper (by IanB on Printables, CC BY) |
| [Capsule Filler](Capsule%20Filler/) | Funnel, pusher and round holder for filling size 00 capsules (remix, CC BY-NC-SA) |
| [Filament Dry Bay](Filament%20Dry%20Bay/) | Sealed, stackable dry storage bay for filament |
| [Parametric Funnel](Parametric%20Funnel/) | Vented funnel that seats in a round opening of any size, 6 to 60 mm |
| [Head Trip Oval Stencil](Head%20Trip%20Oval%20Stencil/) | Nail guide for string art of the Head Trip stage design (330 x 65 mm oval) |
| [Kirkland Wrap Roll Holder](Kirkland%20Wrap%20Roll%20Holder/) | Parametric spring-arm end holders that mount a roll of wrap on a dispenser rod; the default fits a Kirkland cling wrap roll (35.28 mm core) on a 10 mm rod |
| [VOILEIPAGI Clock Battery Cover](VOILEIPAGI%20Clock%20Battery%20Cover/) | Replacement battery cover for the VOILEIPAGI 363 digital alarm clock (3 AAA) |
| [Interchangeable Scraper](Interchangeable%20Scraper/) | Bed scraper with a replaceable printed blade, by MXDesign on MakerWorld (model files not included) |
| [LG Drain Tray](LG%20Drain%20Tray/) | Catch tray with a chute for cleaning the drain pump filter on an LG front-load washer |
| [LR44 AA Organizer](LR44%20AA%20Organizer/) | AA-sized holder for six LR44 / AG13 button cells that clips each cell in place |
| [Mistletoe Belt Buckle](Mistletoe%20Belt%20Buckle/) | Working belt buckle with a mistletoe holder and swappable phrase plates |
| [RPi4 Home Assistant Case](RPi4%20Home%20Assistant%20Case/) | Raspberry Pi 4 case variants (remix, CC BY-SA) |
| [Sentinel Action Figure](Sentinel%20Action%20Figure/) | Build script that eases the elbow sleeves on ELANTRA's Sentinel figure from MakerWorld (model files not included) |
| [Scale Mount 22mm](Scale%20Mount%2022mm/) | Rails with a 22 mm opening that a flat kitchen scale slides into under a cabinet shelf |
| [Spool Holder Skadis Mount](Spool%20Holder%20Skadis%20Mount/) | Bracket that hangs Bambu Lab's single spool holder on an IKEA Skadis pegboard, by c4b2fire on MakerWorld (model files not included) |
| [Ult Enclosure Clips](Ult%20Enclosure%20Clips/) | Clips that close the gaps between the clamps of a filament spool enclosure, by GreenHaro on MakerWorld (model files not included) |
| [Ult Enclosure TPU Bands](Ult%20Enclosure%20TPU%20Bands/) | Build script that trims MattT's TPU lid-clip bands from MakerWorld so they print flat on the plate (model files not included) |
| [Ult Enclosure TPU Gaskets](Ult%20Enclosure%20TPU%20Gaskets/) | TPU gaskets that seal the joint between the halves of a filament spool enclosure, by Gaske3d on MakerWorld (model files not included) |
| Shark Vacuum Wall Mount | Private project, kept in its own repo and linked here as a git submodule (files not included) |

## Layout

Each project folder uses the same structure:

- `cad/` source files: OpenSCAD or Python scripts, and any original meshes a remix starts from
- `out/` files ready to print or slice (`.3mf`, `.stl`) and rendered previews
- `pictures/` photos of the printed part

`private/`, `Barber Pole/` and `Shark Vacuum Wall Mount/` are git submodules that point to private repositories. Models that may not
be redistributed are kept there, and the `out` and `cad/original` links in those projects lead into
`private/`. Without access to those repositories the links lead nowhere; each project's README says
where to download the model.

Python projects list their dependencies in `requirements.txt`; create a virtual environment in
the project folder (`python3 -m venv .venv`) and install from it.

## License

CC BY-NC-SA 4.0 unless a project says otherwise. See [LICENSE.md](LICENSE.md).

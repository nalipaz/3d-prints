# Working in this repo

- Commit and push every change. One commit per change, with a short message saying what changed. Commits are authored from nicholas@alipaz.net (set as this repo's `user.email`).
- The repo is public. Before committing photos, remove GPS location data from them with `python3 tools/strip_gps.py <photos>` (edits in place, no re-encoding). Do not commit other people's models without their license and credit in the project README and in `LICENSE.md`.
- A model we may not redistribute still gets a project folder: keep its files there and list them in `.gitignore`, and commit only our own scripts and README. If the result is shared as a MakerWorld remix, add the link to the remix page to the project README.
- Every project based on someone else's model links the original's page in its README and in `LICENSE.md`. Every project published on MakerWorld has a `MakerWorld:` link to its own page in its README. Check a source's license on its page before committing its files.
- Every project published on MakerWorld keeps its listing text in `makerworld-listing.md` in the project folder (`makerworld-listing-<variant>.md` when a project has more than one listing): title, summary, description, print profile name and description, tags, category, license, model files and photos. Update the file whenever the listing changes.
- MakerWorld takes two covers: a 4:3 one, which is required and used on the web and in the app, and a 3:4 one, which the app shows larger. Make both whenever a cover is made, and name both in the listing file.
- Every MakerWorld listing needs a print profile, customizable ones included. A project with a customizer `.scad` also keeps a `.3mf` of that script at its default settings in `out/`, built by a script in `cad/` and sliced once in Bambu Studio to check it. Build it in the same piece of work as the `.scad`, and name it in the listing file; a customizer version without one is not ready to publish.
- Everything belongs in a project folder. Loose files in the top folder are git-ignored, apart from `README.md`, `LICENSE.md`, `CLAUDE.md` and `.gitignore`.
- Each project folder uses `cad/` (sources), `out/` (printable files and previews) and `pictures/` (photos). Variants of a project are subfolders of `out/` and `pictures/`.
- Photos, and images made from photos such as MakerWorld covers, go in `pictures/`. Computer renders go in `out/previews/`, not loose in `out/` or beside the printable files.
- Do not keep old versions of generated files in the tree. Folders named `archive/` are ignored; git history is the archive.
- Files saved from Bambu Studio can overwrite generated `.3mf` files in `out/`. Where a project has a build script, rebuild from `cad/` instead of editing the `.3mf` by hand.
- `.venv/` folders are ignored. Keep `requirements.txt` current when a project's Python dependencies change.

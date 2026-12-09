# Automation

## Available now

- `shotlist.py`: lists every screenshot placeholder (`!!! screenshot` admonitions) with its setup, framing and target file. `--missing` shows only those not yet captured; `--json` feeds a capture script.

- `place_shot.py`: replaces a placeholder with its captured image (`python scripts/place_shot.py 05-02 "alt text"`). Panel crops display at half their pixel width; pass `--full` for whole-window shots.

- `check_checkpoints.py`: opens every checkpoint in `project/`, validates it, and checks the facts each chapter promises (`EXPECT`). Known issues are recorded by count, so a release that changes them fails. `--rules` adds the EXPRESS rules (about a minute). Exits non-zero on failure.

- `capture/`: the screenshot tools. `launch-capture-blender.ps1` starts the clean capture Blender; `cap_helpers.py` drives its interface (screenshots, tabs, closed panels, a wide Properties editor); `crop.py` turns a raw capture into a book image. See Chapter 47.

## Capture setup

Screenshots are taken in a clean Blender profile so personal add-ons and themes never appear:

- **Blender 5.2.5** portable zip and **Bonsai 0.9.0post1** (`add-on-bonsai-v0.9.0-post1-windows-x64.zip`, Python 3.13), both checked against their published SHA-256.
- Started with `BLENDER_USER_CONFIG`, `BLENDER_USER_SCRIPTS`, `BLENDER_USER_EXTENSIONS` and `BLENDER_USER_DATAFILES` pointing at an empty folder, so only Bonsai (and the capture-automation add-on) is enabled, with the default theme.
- Interface scale 2.0 on a 4K display: the same layout as 1920×1080 at scale 1.0, captured at double resolution.
- Raw captures go to `.capture/` (git-ignored). Crops are saved under `docs/<part>/images/`; whole-window shots are resized to 1920 px wide. All are reduced to a 256-colour palette, which UI screenshots survive without visible loss.

## Planned

Bonsai ships a stable release about every two months. Retaking hundreds of screenshots by hand each time doesn't scale, so the plan is to make the book reproducible:

1. **Build scripts per chapter.** Blender Python scripts that rebuild the chapter's model state from the previous checkpoint, using the same IfcOpenShell API calls the UI uses.
2. **Screenshot capture.** Run Blender with a fixed window size and theme, open the checkpoint, set up the panels, and save each screenshot named in the chapter.
3. **Step tests.** Assert that each checkpoint contains what the chapter says it should (classes, counts, property values, quantities), so a release that changes behavior fails loudly. Started: `check_checkpoints.py`.

Licence: GPL-3.0-or-later (see `../LICENSE-CODE`).

## Reference

`reference/inventory.py` reads a Bonsai source tree with `ast` (nothing is run) and writes `inventory-0.9.0post1.json`: every panel, tool, menu, operator and property group, with labels and tooltips. `tabs-0.9.0post1.json` holds the Properties editor's tab, sub-tab and panel order. `build_reference.py --docs docs` turns both into `docs/reference/`, linking each panel to the chapters that describe it. Rerun both after a Bonsai upgrade.

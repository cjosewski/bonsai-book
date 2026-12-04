# Automation

## Available now

- `shotlist.py`: lists every screenshot placeholder (`!!! screenshot` admonitions) with its setup, framing and target file. `--missing` shows only those not yet captured; `--json` feeds a capture script.

## Planned

Bonsai ships a stable release about every two months. Retaking hundreds of screenshots by hand each time doesn't scale, so the plan is to make the book reproducible:

1. **Build scripts per chapter.** Blender Python scripts that rebuild the chapter's model state from the previous checkpoint, using the same IfcOpenShell API calls the UI uses.
2. **Screenshot capture.** Run Blender with a fixed window size and theme, open the checkpoint, set up the panels, and save each screenshot named in the chapter.
3. **Step tests.** Assert that each checkpoint contains what the chapter says it should (classes, counts, property values, quantities), so a release that changes behavior fails loudly.

Licence: GPL-3.0-or-later (see `../LICENSE-CODE`).

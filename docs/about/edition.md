# This edition

## Versions

| Component | Version |
| --- | --- |
| Bonsai | 0.9.0post1 (current stable at the time of writing; 0.9.1 exists only as daily alpha builds) |
| Blender | 5.2 (Bonsai 0.9.0post1 supports Blender 5.1 or 5.2 with Python 3.13) |
| Upstream documentation checked against | IfcOpenShell tag `bonsai-0.9.0post1`, commit `2744f842` |
| Last full check | 2026-12-04 |

Bonsai publishes a stable release roughly every two months, and each one carries hundreds of changes. The book tracks stable releases only, never the daily builds. When a new stable release ships, every written chapter is re-tested and its "Tested on" banner updated.

## Progress

| Part | Status |
| --- | --- |
| 1 · Foundations | Written, first draft |
| 2 · Project setup | Written, first draft |
| 3 · Building elements | Written, first draft |
| 4 · Data | Written, first draft |
| 5 · Documentation | Written, first draft |
| 6 · Analysis and management | Written, first draft |
| 7 · Coordination | Written, first draft |
| 8 · Extending Bonsai | Written, first draft |

"First draft" means the steps match the upstream documentation and source at the pinned version. It does **not** yet mean every step has been clicked through by a second person on all three operating systems. Chapters move to "Reviewed" when that has happened.

## Privacy

The site counts visits with Cloudflare Web Analytics, which is anonymous and sets no cookies.

## Changelog

### 2026-12-07: Screenshot 02-05, moving stairs, OSArch Wiki

- Screenshot 02-05, Bonsai's **Update** button, captured. 0.9.0post1 is still the newest stable release, so it shows Get Extensions offering the update from an older one (0.8.5), installed in a throwaway profile. Part 1 now has 32 of its 33 screenshots; 06-05 is still to come.
- Chapter 16: a tip on moving a parametric stair with Blender's ++g++ and ++r++ ++z++ and snapping, and why editing its vertices doesn't last.
- Further resources: the OSArch Wiki and its Bonsai pages. The link to the AEC Open Data directory, broken when the wiki moved, is fixed.

### 2026-12-04: Part 8 · Extending Bonsai

- Chapters 43–47 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 5 screenshots, a Cycles render and two reference-project checkpoints, `43-scripted.ifc` and `46-render.ifc`. All eight parts are now written.
- New files in `project/`: the Chapter 43 scripts (a CSV report, a geometry check, the daylight script), the `DaylightCheck` IfcPatch recipe, and the render material library and scene script.
- New book tools in `scripts/`: `check_checkpoints.py`, which validates every checkpoint and checks what each chapter promises, and the screenshot capture helpers.
- New [errata](../appendices/upstream-errata.md) E-21 to E-23: SplitByBuildingStorey failing on Windows, window materials assigned to an occurrence instead of its type, and hidden spaces and types appearing in renders.
- Noted along the way: script changes bypass Bonsai's undo and panel caches; IfcPatch's command line overwrites the input without `-o`, and `IFCPATCH_RECIPE_DIR` hides the built-in recipes; IFC4 has no *PHYSICAL* reflectance method; External styles apply only in Material Preview and Rendered shading. The chapters cover them.
- The new checkpoint tests show that checkpoints 13 to 16 aren't schema-valid, because types exist there before their materials are complete; the counts are recorded as known.

### 2026-12-04: Part 7 · Coordination

- Chapters 37–42 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 9 screenshots and two reference-project checkpoints, `37-federated.ifc` and `38-validated.ifc`.
- New files in `project/`: the services consultant's model `disciplines/kmu-mep.ifc` and the script that made it, the clash sets, a BCF file with two coordination topics, and the tower generator `scripts/make_tower.py` for Chapter 42.
- New [errata](../appendices/upstream-errata.md) E-15 to E-20: the link georeferencing indicator with relative paths, **Load from Memory** changing the open model, Optimise producing invalid files, smart clash grouping needing scikit-learn, BCF viewpoints failing on grid axes and links, and **IFC (Geometry Only)** import stripping the open project.
- Fixed: checkpoints `34-structural.ifc` to `36-handover.ifc` defined the linear moment unit incorrectly (25 validation errors). They now use N·m/m. Chapter 38 starts from a model that validates without errors.
- Noted along the way: clash BCF export writes one file per clash set and leaves a clash camera and a reduced render resolution behind; migrating the reference model to IFC2X3 fails on 87 entities; turning off **Load Geometry** barely speeds up loading. The chapters cover them.

### 2026-12-04: Part 6 · Analysis and management

- Chapters 31–36 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 12 screenshots, a structural diagram and six reference-project checkpoints, from `31-quantities.ifc` to `36-handover.ifc`.
- New files in `project/`: the quantity summary, the cost CSV and XLSX export, the construction programme as Microsoft Project XML, the structural frame script `scripts/frame_b.py`, and the COBie export.
- New [errata](../appendices/upstream-errata.md) E-10 to E-14: the ODS cost export's summary formula, three faults in the structural tools, and the COBie 2.4 engine failing on models with spaces.
- Noted along the way: cost quantities assigned while a drawing is active miss the hidden elements; structural members can't be edited in Edit Mode, so Chapter 34 places them by script; Bonsai links no load case to an analysis model; Reset Animation leaves its date counter behind; COBie keys components by name. The chapters cover all of them.

### 2026-12-04: Part 5 · Documentation

- Chapters 26–30 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 21 screenshots and five reference-project checkpoints, from `26-drawings.ifc` to `30-schedules.ifc`. Drawing and sheet screenshots are the generated SVGs, rendered in Chrome.
- New files in `project/`: the office stylesheet `drawings/assets/kmu.css`, sheet layouts, and the schedule spreadsheets with their export settings.
- New [erratum](../appendices/upstream-errata.md) E-9: **Bulk Tag** with a stair arrow stops with an error.
- Noted along the way: floor coverings hide door swings in plans, so the reference plans exclude coverings; a white `.cut` fill in a stylesheet covers cut spaces unless they're styled separately; DXF export contains linework only. Chapters 26, 28 and 29 cover them.

### 2026-12-04: Part 4 · Data

- Chapters 20–25 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 20 screenshots and six reference-project checkpoints, from `20-types.ifc` to `25-validated.ifc`.
- New files in `project/`: a property set template, `templates/kmu-psets.ifc`, and the reference project's IDS, `ids/kmu-requirements.ids`, with the script that generates it. The final checkpoint passes every specification in it.
- Chapter 23 adds DIN 277-2 room-use codes live from the bSDD, so that section needs an internet connection.
- Noted along the way: the Bulk Property Editor defaults each new row's measure type to `IfcAbsorbedDoseMeasure` and includes the active element even when it isn't selected; a bSDD search with the IFC class filter on finds nothing in dictionaries that don't link their classes to IFC. Chapters 23–25 cover all three.

### 2026-12-04: Part 3 · Building elements

- Chapters 12–19 written and tested on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 25 screenshots and eight reference-project checkpoints, from `12-walls.ifc` to `19-custom-elements.ifc`.
- Checkpoints 13–15 were rebuilt after testing found the Level 2 walls flipped outside the grid. The cause was editing a slab's materials while the traced walls were still selected: **Object Materials** applies edits to every selected element. Chapter 13 now warns about this.
- New [errata](../appendices/upstream-errata.md) E-7 and E-8: moving doors and the Door tool's placement differ from the official guide.
- A `V2-CANDIDATES.md` list in the repository collects material held back for a second, longer edition.

### 2026-12-04: Part 2 · Project setup

- Chapters 7–11 written and every step clicked through on Blender 5.2.5 and Bonsai 0.9.0post1 (Windows), with 8 screenshots.
- Five reference-project checkpoints added to `project/`, from `07-project-setup.ifc` to `11-libraries.ifc`, each checked with IfcOpenShell.
- Noted along the way: typing a storey elevation in Spatial Decomposition moves the storey but leaves the `Elevation` attribute empty, and the georeferencing panel starts with `EPSG:3857`. Chapters 8 and 10 cover both.

### 2026-12-04: Part 1 screenshots

- 31 of 33 Part 1 screenshots captured on Blender 5.2.5 and Bonsai 0.9.0post1 in a clean profile. Still to come: the Bonsai update button (02-05, needs a newer release to exist) and the first project in a web viewer (06-05).
- Capturing exposed places where the text, following the official docs, no longer matched the UI. Chapters 2–6 now describe what's actually on screen: the Object panel and its sub-panels, the `IfcTypeProduct` collection, the grouped toolbar, the Bookmark tab, the error panel, the `Products` default, and Bonsai's own handling of ++g++. See errata E-5 and E-6.

### 2026-12-04: screenshot placeholders

- 33 screenshot placeholders added across Part 1, each with a setup and framing brief. They show as dashed boxes until the images are captured.

### 2026-12-04: first edition begins

- Book structure, style guide and the full eight-part outline.
- Part 1 · Foundations written.
- [Upstream errata](../appendices/upstream-errata.md) started. These are places where the official documentation contradicts itself or is out of date.

# Upstream errata

Places where the official Bonsai documentation contradicts itself, contradicts the software, or is out of date. This book follows what the software does at the pinned version. Each entry is a candidate for a fix upstream: see the official guide to [writing documentation](https://docs.bonsaibim.org/studio/guides/development/writing_docs.html).

Checked against IfcOpenShell tag `bonsai-0.9.0post1` (commit `2744f842`), on 2026-12-04.

| # | Where | Issue | This book uses |
| --- | --- | --- | --- |
| E-1 | *Reference › General › Topbar* | Lists **Save IFC Project** as ++shift+s++ and **New IFC Project** as both ++ctrl+n++ and ++shift+n++. The *Hotkeys* page lists ++ctrl+s++ for saving and ++ctrl+n++ for new. ++shift+s++ is Blender's snap menu. | ++ctrl+s++ and ++ctrl+n++, per the Hotkeys page |
| E-2 | *Guides › Troubleshooting › Installation issues* | Says to use **Blender 4.5**. The developer installation page at the same version says Blender **5.1 or 5.2** with Python 3.13. | Blender 5.2 |
| E-3 | *Guides › Authoring › Starting a New IFC Project* vs. *Guides › Troubleshooting* | The first suggests saving a `.blend` alongside the IFC to keep Blender-specific setup. The second says to only open and save IFCs, and warns that `.blend` files can get out of step with the IFC. | IFC only. A `.blend` only for Blender-side extras such as render scenes ([Chapter 6](../part-1-foundations/06-first-project.md#saving-ifc-vs-blend)) |
| E-4 | 44 pages across *Guides*, *Reference* and *Tutorials* | Marked "Work in Progress / incomplete", including the drawings, coordination, costing, services, structural and facility-management guides, tutorial projects 1–5, and the Outliner, 3D Viewport and Status Bar references. | These are the areas this book prioritises |

| E-5 | *Quickstart › Exploring an IFC model* | Refers to an *Object Metadata* panel and an *Attributes* panel. In 0.9.0post1 the class and predefined type are in the **Object** panel (shown as `IfcSlab[ROOF]`), with **Object Attributes**, **Type** and **Spatial Container** as sub-panels. The types collection in the Outliner is named `IfcTypeProduct`. | The labels on screen ([Chapter 5](../part-1-foundations/05-exploring-a-model.md)) |
| E-6 | *Quickstart › Exploring an IFC model* | Says the Materials panel has a select icon next to each material. In 0.9.0post1 the list must first be loaded, and the select icon appears in a toolbar above the list once a material is highlighted. | The behavior on screen |
| E-7 | *Guides › Authoring › Basic modeling › Door* | Says that after moving a door, selecting the wall and pressing ++shift+g++ (**Regen**) moves the opening to match. In 0.9.0post1, Regen left the opening where it was. Selecting the door and the wall and pressing ++shift+o++ (**Apply Void**) did move it. The same page advises avoiding ++shift+o++. | Move the door, then ++shift+o++ with door and wall selected ([Chapter 15](../part-3-building-elements/15-openings-doors-windows.md#move-a-door-or-window)) |
| E-8 | *Guides › Authoring › Basic modeling › Door* | Describes setting the 3D cursor and pressing **Add** or ++shift+a++ to place the door at the cursor on the selected wall. In 0.9.0post1, ++shift+a++ with the Door Tool starts an interactive placement, and the door goes where you click, not at the 3D cursor. | Click to place, then adjust ([Chapter 15](../part-3-building-elements/15-openings-doors-windows.md#place-the-shop-door)) |
| E-9 | *Software: Annotation tool, Bulk Tag* (not the documentation) | **Bulk Tag** (++shift+t++) with **Stair Arrow** and a stair flight selected stops with an `AssertionError`: the code expects the new arrow to be a mesh, but stair arrows are curves. An unplaced arrow is left behind in the drawing. | Add the arrow with **Add**, move its points, and assign the stair in *Product Assignments* ([Chapter 27](../part-5-documentation/27-annotation.md#add-the-stair-arrow)) |
| E-10 | *Software: Cost schedules, Export spreadsheet* (not the documentation) | The **ODS** export writes the summary item's total as `=SUM(E3,E4,…)` with commas. LibreOffice reads ODS formulas with semicolons and shows `Err:508`. The XLSX export of the same schedule calculates correctly. | Export as XLSX ([Chapter 32](../part-6-analysis/32-cost-schedules.md#export-to-a-spreadsheet)) |

## Notes on other guides

Other Bonsai guides have circulated online. These points disagree with the software or the official documentation at this edition:

- **"Node Wrangler gives one-click parametric windows, doors and stairs."** Node Wrangler is a Blender utility for editing shader node trees. It has nothing to do with BIM elements. Bonsai's own Door, Window and Stair tools create parametric elements (Part 3).
- **"Always start new projects in IFC4X3."** Bonsai's presets create IFC4 projects, and IFC4 has the widest support among other BIM tools for buildings. IFC4X3 is the right choice for infrastructure ([Chapter 1](../part-1-foundations/01-bim-and-ifc.md#which-ifc-version)).
- **"Turn on Auto-Save so you never lose work."** Blender's Auto Save writes `.blend` files, which don't contain IFC data ([Chapter 2](../part-1-foundations/02-installation.md#recommended-preferences)).

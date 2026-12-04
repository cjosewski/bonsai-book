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

## Notes on other guides

Other Bonsai guides have circulated online. These points disagree with the software or the official documentation at this edition:

- **"Node Wrangler gives one-click parametric windows, doors and stairs."** Node Wrangler is a Blender utility for editing shader node trees. It has nothing to do with BIM elements. Bonsai's own Door, Window and Stair tools create parametric elements (Part 3).
- **"Always start new projects in IFC4X3."** Bonsai's presets create IFC4 projects, and IFC4 has the widest support among other BIM tools for buildings. IFC4X3 is the right choice for infrastructure ([Chapter 1](../part-1-foundations/01-bim-and-ifc.md#which-ifc-version)).
- **"Turn on Auto-Save so you never lose work."** Blender's Auto Save writes `.blend` files, which don't contain IFC data ([Chapter 2](../part-1-foundations/02-installation.md#recommended-preferences)).

# Reference

This part lists every panel, button, setting and tool Bonsai 0.9.0post1 has, in the order you meet them on screen. The chapters teach; the Reference is where you look something up.

## How it's organised

- One page per tab of the Properties editor. Each page follows Bonsai's own order: sub-tab, then panel, then any panels nested inside it.
- [Toolbar tools](toolbar-tools.md): every tool in the 3D Viewport's toolbar, with the commands and hotkeys its header offers.
- [Viewport panels and menus](viewport-panels-and-menus.md): Bonsai's panels outside the Properties editor, and its menus.
- [Operator index](operator-index.md): every command, with the identifier scripts use.

[Studio in full](../studio/index.md) covers the same ground with a screenshot of every panel, tool and menu, and adds Bonsai's preferences.

**Tabs:** [Project Overview](project-overview.md) · [Object Information](object-information.md) · [Geometry and Materials](geometry-and-materials.md) · [Drawings and Documents](drawings-and-documents.md) · [Services and Systems](services-and-systems.md) · [Structural Analysis](structural-analysis.md) · [Costing and Scheduling](costing-and-scheduling.md) · [Facility Management](facility-management.md) · [Quality and Coordination](quality-and-coordination.md)

## Reading an entry

Each panel starts with its path, as in *Project Overview › Spatial › Spatial Decomposition*, and says whether the panel starts closed. *Described in* links to the chapters that teach it, usually to a section called "… in full", which explains what each control is for.

Then come up to three lists:

| List | Holds |
| --- | --- |
| **Buttons** | Every command the panel can show: its label (*(icon)* when the button shows only an icon), Bonsai's tooltip, and the operator behind it |
| **Settings** | Every field, tick box and drop-down, with its tooltip and its choices or default |
| **Labels and messages** | The text the panel shows in different states, such as *No Materials Available*. A … stands for a value filled in at run time |

A panel shows only the controls that apply at the moment: some appear only while you edit, or only for certain elements. The Reference lists them all, so not everything in an entry is on screen at once.

## Where it comes from

The Reference is generated from the source code of the Bonsai 0.9.0post1 release by `scripts/reference/inventory.py` and `scripts/reference/build_reference.py`, so it can't drift from the software, and it's rebuilt for each new release. Labels and tooltips are Bonsai's own, in Bonsai's spelling. Because they're quoted from Bonsai's source, these pages are licensed GPL-3.0-or-later, like Bonsai, rather than under the book's own licence.

A static reading of the source can't see everything: a few controls are built at run time from data, and a few tooltips are written by code rather than as text. Those entries say less, and the chapter it links to says more.

# Bonsai Safe: a Blender layout for IFC work

--8<-- "tested-on.md"

[Chapter 4](../part-1-foundations/04-blender-for-cad-users.md#blender-features-to-avoid-in-a-bonsai-model) lists the Blender features that don't belong in a Bonsai model, and Bonsai replaces some of their hotkeys. Blender's menus and toolbar still offer the rest. **Bonsai Safe** is a Blender *application template*, written by the author of this book, that hides or guards those tools while you work on an IFC model.

An application template is a separate start-up setup for Blender. Your normal Blender setup isn't touched: you choose Bonsai Safe when you want it, and **File › New › General** takes you back to ordinary Blender.

[Download bonsai_safe.zip](../downloads/bonsai_safe.zip){ .md-button }

Tested with Blender 5.1 and 5.2 and Bonsai 0.9.x.

## Install it

1. In Blender, click the **Blender logo** at the left end of the Topbar and choose **Install Application Template…**.
2. Pick `bonsai_safe.zip`.
3. Start it with **File › New › Bonsai Safe**, or from the splash screen.

To start Blender straight into it, run `blender --app-template bonsai_safe` from a command line or a desktop shortcut.

The template has no preferences of its own. It uses your normal Blender preferences, so Bonsai stays installed and enabled.

## What it changes

Every guard acts only when an **IFC element** is selected or active. Plain Blender objects, such as a context model or a render prop, behave exactly as usual.

### Replaced menu items

| Blender's item | Becomes |
| --- | --- |
| *Object › Join*, and Join in the right-click menu | **IFC Join**, the same as ++ctrl+j++ |
| *Object › Duplicate Linked* | **IFC Duplicate Linked**, the same as ++alt+d++ |

### Hidden menu items

| Menu | Items hidden | Why |
| --- | --- | --- |
| **Object** | Set Origin, Mirror, Apply, Duplicate, Paste, Parent, Modifiers, Link/Transfer Data, Animation, Rigid Body, Quick Effects, Convert, Delete | Bonsai already adds IFC versions of Duplicate, Delete, Paste and Set Origin at the bottom of the menu. The rest have no IFC equivalent |
| Right-click menu in the Viewport | Convert, Set Origin, Paste, Duplicate, Mirror, Parent, Insert Keyframe, Delete | As above |
| **Mesh** menu in Edit Mode | Blender's Separate | **IFC Separate** stays |

### Hidden tools and guarded keys

- **Toolbar:** in Object Mode, **Scale**, **Scale Cage** and **Transform** are removed. They're still there in Edit Mode, where scaling a shape is safe.
- **Hotkeys:** in Object Mode, ++s++ (scale), ++ctrl+a++ (apply), ++ctrl+p++ (parent) and ++ctrl+0++ to ++ctrl+5++ (add a Subdivision modifier) show a message explaining why, instead of running. With no IFC element selected, they work as normal.

### A trimmed layout

- **Workspaces:** Sculpting, UV Editing, Texture Paint, Animation and Geometry Nodes are left out. Layout, Modeling, Shading, Rendering, Compositing and Scripting stay.
- **Properties:** the Modifiers, Particles, Physics, Constraints and Effects tabs of Blender's own properties are hidden. Right-click the column of tab icons to bring one back.
- **Viewport clipping:** the view draws from 1 cm to 2 km, which suits buildings better than Blender's default.

### Warnings in the Viewport header

Some things are too deep in Blender to remove, so Bonsai Safe warns about them in red in the 3D Viewport header:

| Warning | What it means | What to do |
| --- | --- | --- |
| **Native Edit Mode on IFC: changes may be lost. Use Tab.** | You went into Edit Mode with Blender's mode drop-down rather than Bonsai's IFC mode | Leave Edit Mode, and use ++tab++ or the IFC mode drop-down instead ([Chapter 3](../part-1-foundations/03-interface.md)) |
| ***N* IFC object(s) with modifiers** | Some IFC elements have Blender modifiers, which aren't saved to IFC | Click the warning to select them, then remove the modifiers |

## Changing it

All the behaviour is driven by four tables at the top of the template's `__init__.py`:

| Table | Holds |
| --- | --- |
| `MENU_HIDE` | The menu items hidden, per menu |
| `MENU_SUBSTITUTE` | The items swapped for Bonsai's versions |
| `TOOLBAR_REMOVE` | The toolbar tools removed |
| `GUARDED_KEYS` | The hotkeys guarded, and the message each one shows |

The workspaces and hidden tabs are stored in the template's `startup.blend`. To change them, set the layout up in Blender while the template is active and choose **File › Defaults › Save Startup File**. The template's `tools/build_and_test.py` rebuilds the file from scratch and checks the template against Blender without opening a window.

The template doesn't rewrite Blender's menus. It runs Blender's own menu code and leaves out or swaps the named items as they're drawn, so anything it doesn't name still appears. That keeps it working across Blender releases, as long as the names of the hidden items don't change.

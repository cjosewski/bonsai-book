# How to read this book

## One building, start to finish

Most of the book follows one reference project: a small, three-storey, mixed-use building. Its brief is in [Part 2](../part-2-project-setup/index.md#the-reference-building). Each chapter that changes the model ends with a **checkpoint**, an IFC file saved at that point. You can download a checkpoint and start any chapter without doing the earlier ones. Checkpoints live in the [`project/` folder of the repository](https://github.com/cjosewski/bonsai-book/tree/main/project).

The building is deliberately generic. It uses metric units, with imperial values in brackets where it matters. It isn't tied to any one country's codes. Where a step depends on local practice, such as concrete grades, brick sizes or classification systems, the book says so and shows how to swap in your own.

## Conventions

| You'll see | It means |
| --- | --- |
| **Open IFC Project** | A button, menu item or field label, exactly as it appears on screen |
| *Properties › Object Information › Attributes* | A path through panels, from the outside in |
| ++ctrl+s++ | A key or key combination |
| ++middle-button++ | The middle mouse button, usually the scroll wheel |
| `IfcWall`, `Pset_WallCommon` | IFC names. Type them exactly, including capitals |

Blender's hotkeys depend on where the mouse pointer is. A key pressed over the 3D Viewport does something different from the same key pressed over the Outliner. Unless a step says otherwise, **hotkeys assume the pointer is over the 3D Viewport.**

## Admonitions

!!! tip
    A faster or better way to do something.

!!! warning
    Something that can damage your model or lose work.

!!! note "Why it works this way"
    Background on IFC or Bonsai design. Safe to skip on a first read.

## The "Tested on" banner

Every written chapter opens with a banner naming the Bonsai version, Blender version and the date its steps were last checked. If your version is newer, the concepts almost certainly still hold, but button names and panel locations may have moved. [This edition](edition.md) lists what has changed.

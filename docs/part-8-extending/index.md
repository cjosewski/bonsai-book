# Part 8 · Extending Bonsai

Automate and extend Bonsai with code, version control and rendering. Chapters 43 and 44 are about Python; Chapter 45 puts the model under version control; Chapter 46 renders it; Chapter 47 shows how the book itself is built with the same tools.

## Chapters

- [43. IfcOpenShell in Python](43-ifcopenshell-python.md)
- [44. IfcPatch recipes](44-ifcpatch-recipes.md)
- [45. Git and revision tracking](45-git-and-revisions.md)
- [46. Visualisation in Cycles](46-visualization-in-cycles/index.md)
- [47. How this book is automated](47-automating-the-book.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 43 | [`43-scripted.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/43-scripted.ifc), with the [scripts](https://github.com/cjosewski/bonsai-book/tree/main/project/scripts) |
| 44 | The [`DaylightCheck` recipe](https://github.com/cjosewski/bonsai-book/blob/main/project/recipes/DaylightCheck.py); no model changes |
| 45 | No model changes |
| 46 | [`46-render.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/46-render.ifc), with [`render/kmu-materials.blend`](https://github.com/cjosewski/bonsai-book/raw/main/project/render/kmu-materials.blend) beside it |
| 47 | No model changes |

## What you need

- Part 7 finished, or [`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc).
- Some Python: variables, loops, functions and imports. The chapters explain the IFC parts, not the language.
- A Python 3 outside Blender for Chapters 43 and 44, with IfcOpenShell (`pip install ifcopenshell ifcpatch`), or Blender's own Python as Chapter 43 describes.
- Git for Chapter 45, from [git-scm.com](https://git-scm.com/downloads).
- About five hours for the whole part, plus render time.

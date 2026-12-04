# 38. Merging and patching

--8<-- "tested-on.md"

Sometimes you need to change a whole IFC file rather than elements in it: split part of it out for a subcontractor, combine models into one deliverable, shrink a bloated file, or fix a systematic fault in a model someone sent you. IfcOpenShell's **IfcPatch** does these jobs with *recipes*, and Bonsai runs them from a panel. In this chapter you'll validate and clean the reference model, extract its ground floor, merge it with the services model, see why that merge needs care, and optimise the result.

## Concepts

A recipe takes an input IFC and some arguments, and writes an output IFC. It's a batch job: there's no undo inside it, but the input file is never touched unless you overwrite it yourself. Some of the recipes at this version:

| Recipe | Does | Typical use |
| --- | --- | --- |
| **ExtractElements** | Copies the elements matching a query, with everything they need, into a new file | A package for one trade; a lighter model for review |
| **MergeProjects** | Combines several models into one project | A single file for a viewer, an authority or an archive |
| **SplitByBuildingStorey** | One file per storey | Very large buildings |
| **Optimise** | Removes duplicate geometry, styles and other repeated data | Files that have grown through editing |
| **OffsetObjectPlacements**, **SetFalseOrigin**, **ResetAbsoluteCoordinates** | Move a model's coordinates | Models delivered in the wrong place, or with huge coordinates |
| **MergeDuplicateTypes**, **PurgeData** | Clean up types and unused data | Models from other software |
| **Migrate** | Convert between IFC versions | Delivering IFC2X3 ([Chapter 41](41-interoperability.md)) |
| **Fix…** recipes | Repair known faults from specific software | Revit and Archicad exports |

The full list, with each recipe's arguments, is in the recipe dropdown and the [IfcPatch documentation](https://docs.ifcopenshell.org/ifcpatch.html).

## Check your own model first

Before you send a model anywhere, or combine it with others, make sure it's valid. If you're starting here, open [`37-federated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/37-federated.ifc).

1. Open **Quality and Coordination › Debug** and click the tick icon (**Validate IFC File**).
2. Bonsai checks the model against the IFC schema and its rules, and reports *Check validation results in the system console*. Open it with **Window › Toggle System Console**.

The reference model has 25 errors:

| Errors | Rule broken | Cause |
| --- | --- | --- |
| 24 | A shape representation must belong to exactly one product or type | Annotation geometry left behind when the grid and level marks were trimmed in [Chapter 27](../part-5-documentation/27-annotation.md) |
| 1 | A `USERDEFINED` railing type needs an `ElementType` | The stair balustrade type RL01 from [Chapter 16](../part-3-building-elements/16-stairs-and-railings.md) |

Both are easy to fix inside Bonsai:

1. In **Quality and Coordination › Purge Data**, click **Purge Unused Representations**. Bonsai reports *24 representations were purged*.
2. Select the type `IfcRailingType/RL01` in the Outliner's `IfcTypeProduct` collection. In *Object Information › Object › Attributes*, set **ElementType** to `Balustrade`.
3. Validate again: *No validation issues found*.

Save as `38-validated.ifc`. Patching starts from here.

## The Patch panel

Open **Quality and Coordination › Patch**:

![Screenshot 38-01 · The Patch panel, set up to merge the services model into the architectural one](images/38-01-patch-merge.png)

| Field | Meaning |
| --- | --- |
| **Recipes** | The recipe to run |
| **Load from Memory** | Use the model open in Bonsai as the input, instead of a file |
| **IFC Patch Input IFC** | The input file, when not loading from memory |
| **IFC Patch Output IFC** | Where to write the result |
| **Preset** | Save and reuse a recipe's settings |
| Recipe arguments | Below the preset: one field per argument |

Every result in this chapter goes to a new file in a `patches/` folder.

!!! danger "Load from Memory can change your open model"
    With **Load from Memory**, the recipe works on the model you have open. Recipes that build a new file, such as ExtractElements, leave it alone. Recipes that edit their input, such as MergeProjects, change your open model too, but Bonsai doesn't show the change in the Viewport, and saving would write it. Run those on files, not from memory. If it happens, reopen the model without saving. Listed as [E-16](../appendices/upstream-errata.md).

## Extract the ground floor

The shop fitter only needs the ground floor.

1. Choose **ExtractElements**, and tick **Load from Memory**: this recipe is safe from memory.
2. Set **Query** to `IfcElement, location = "Ground Floor"`. It's the query syntax from [Chapter 24](../part-4-data/24-bulk-editing.md); the eyedropper next to the field fills it from the selected elements instead.
3. Set the output to `patches/kmu-ground-floor.ifc` and click **Execute IFCPatch**.

The new file has the four ground floor walls, two columns, the beam, the ground floor slab and floor finish, two windows, the door, the stair flight and the counter, with their openings, types, materials and property sets, and only the **Ground Floor** storey. It's 122 KB, against 279 KB for the whole model, and it validates without errors.

## Merge the services model

Some recipients want one file. Merge the consultant's model into yours:

1. Choose **MergeProjects**, and untick **Load from Memory**.
2. Set the input to `38-validated.ifc`, **Filepaths** to `disciplines/kmu-mep.ifc`, and the output to `patches/kmu-merged.ifc`.
3. Click **Execute IFCPatch**.

The result has everything from both models in one project. Now validate it, as above. Both inputs were valid, but the merge has six errors:

- **Four duplicate GlobalIds**: the site, the building and two storeys exist twice. The consultant's model was made from the architect's, so it reused their GlobalIds, and MergeProjects merges *projects* but not their spatial structures. The merged file has two sites, two buildings and six storeys.
- **Two duplicate applications**: both models were written by Bonsai, and IFC allows each application to appear once.

Duplicate GlobalIds break software that relies on them to identify elements, which is most of it. So merging is something to plan, not a quick fix:

- Agree up front whether models will be merged. If they will, each discipline should use its own GlobalIds for its spatial elements, or the merge should be followed by moving the elements into one spatial structure.
- For coordination, link ([Chapter 37](37-federation.md)). Linking never creates duplicates.

## Optimise

Run **Optimise** on the merged file, with input `patches/kmu-merged.ifc` and output `patches/kmu-merged-optimised.ifc`:

| | Before | After |
| --- | --- | --- |
| File size | 300 KB | 196 KB |
| IFC entities | 4,563 | 2,513 |
| Validation errors | 6 | 8 |

Optimise finds repeated points, directions, colours, styles and representations, and keeps one of each. That merged the two identical application records, removing two errors. But it also made four shape representations shared by several elements, which IFC's rules don't allow: four new errors. Most viewers won't mind; strict checkers will.

Use Optimise for files that only need to be viewed, such as an archive copy or a model for a web viewer, and validate the result. Don't optimise a model you'll keep editing or hand over for data. Listed as [E-17](../appendices/upstream-errata.md).

## Common problems

**Execute IFCPatch is greyed out.**
: Choose a recipe, and an input file or **Load from Memory**.

**The output is empty.**
: For ExtractElements, test the query first with Bonsai's search ([Chapter 24](../part-4-data/24-bulk-editing.md)). A query that selects nothing extracts nothing.

**The merged model has two of everything spatial.**
: That's what MergeProjects does. See above.

## Checkpoint

[`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc): Chapter 37's model with the unused representations purged and the railing type completed. It validates without errors and still links `disciplines/kmu-mep.ifc`. The patched files in `patches/` aren't in the repository: they're quick to make again.

## Next

[Chapter 39](39-clash-detection.md) finds where the services model and the building collide.

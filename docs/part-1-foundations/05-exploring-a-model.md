# 5. Exploring an IFC model

--8<-- "tested-on.md"

Before you build a model, learn to read one. This is also the skill you'll use most if you coordinate or check other people's work. In this chapter you'll open a real IFC model, find out what schema it uses, move around its spatial structure, and look up any element's class, attributes, properties, quantities, location, type and material.

## Get the sample model

We'll use **AC20-FZK-Haus**, a small two-storey house published by the Karlsruhe Institute of Technology and widely used as an IFC test file. Its names and properties are in German, which is good practice, because real projects often arrive in languages you don't read.

[Download AC20-FZK-Haus.ifc](../downloads/AC20-FZK-Haus.ifc){ .md-button .md-button--primary download="AC20-FZK-Haus.ifc" }

The button downloads the file (about 2.5 MB) straight from this book. Save it somewhere you'll find it again, such as a `Bonsai samples` folder in your Documents. The model is published by KIT on the IFC Wiki, where you can also [get the original](https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc).

For more sample files, see the [OSArch AEC Open Data directory](https://wiki.osarch.org/aec-open-data-directory/).

## Open the model

1. Start Blender with Bonsai installed.
2. Choose **File › Open IFC Project**.
3. Browse to `AC20-FZK-Haus.ifc` and click **Open IFC Project**.

The house appears in the 3D Viewport. If it's off-screen, hover over the Viewport and press ++home++.

![Screenshot 05-01 · AC20-FZK-Haus just opened in Bonsai](images/05-01-fzk-haus-opened.png)

## Check the schema first

Open *Properties › Project Overview › Project Info*. It shows the file name and the **IFC Schema**.

![Screenshot 05-02 · Project Info showing the IFC4 schema](images/05-02-project-info.png){ width="607" }

Always check this first. The schema decides what the model *can* contain. An IFC2X3 model can't be georeferenced and lacks many IFC4 features, so if something seems to be missing, the schema may be why. Note which schema FZK-Haus uses. You'll need it for the exercise at the end of this chapter.

## The spatial structure

Open *Project Overview › Spatial Decomposition*. The top list shows the spatial tree, the hierarchy of places from [Chapter 1](01-bim-and-ifc.md#the-spatial-structure): project, site, building, storeys. Click a storey to make it the active container.

Below the tree, a line such as *IfcBuildingStorey > 38 Elements* tells you how many elements the active container holds. The list under it groups them as **Class › Type › Occurrence** (the drop-down above the list sets this): expand a class such as `IfcDoor` to see its types, and a type to see the individual elements. The number on each row is a count.

Try this:

1. Click the ground-floor storey ("Erdgeschoss") in the tree.
2. Click the **isolate** icon (two inward-pointing corners) on the storey's row to show only that storey's contents. The eye icons beside it show and hide containers instead. Hover over any icon to see what it does.
3. In the element list, find the doors and note how many there are.
4. Use the search fields at the bottom of each list to filter by name.

![Screenshot 05-03 · Spatial Decomposition with the ground floor active and isolated](images/05-03-spatial-decomposition-with-a-storey-active.png)

!!! tip
    The **select** (arrow) icon in the row above the element list selects every element in the highlighted class, type or occurrence. Combine it with ++shift+h++ (hide everything else) to see all the doors on a storey at once.

## Look up an element

Click any wall in the Viewport. Its name shows at the top left of the Viewport, and the Properties panel now describes it.

### Class and predefined type

Go to the *Object Information* tab. The first panel, **Object**, shows the **class**, for example `IfcWallStandardCase`, followed in square brackets by the **predefined type** if one is set. Click a roof and you'll see `IfcSlab[ROOF]`: a slab classified as a roof.

![Screenshot 05-04 · The roof's Object panel showing IfcSlab[ROOF]](images/05-04-class-and-predefined-type-of-the-roof.png){ width="607" }

Ask yourself whether the class is right. In a well-made model, a chair is `IfcFurniture`, not `IfcWall`, and there are very few `IfcBuildingElementProxy` elements. A quick class check tells you a lot about a model's quality.

### Attributes

Just below the class is the **Object Attributes** sub-panel. These are the fixed IFC fields: `GlobalId`, `Name`, `Description`, `Tag` and so on, plus a few that depend on the class, such as `OverallHeight` and `OverallWidth` for a window. Only attributes that have a value are listed; click **Edit** to see and fill in the rest. Check that `Name` holds something a person would use. A window's name should match the window mark on the drawings. If every window is called "Window", the data isn't much use.

![Screenshot 05-05 · A window's Object Attributes](images/05-05-attributes.png){ width="607" }

### Properties and quantities

Scroll down the *Object Information* tab to **Property Sets**. Under *Occurrence Properties*, each set is a collapsible box with its name and properties; click the triangle to expand or collapse it.

- Sets starting `Pset_` are **standard** sets defined by IFC. Look for `Pset_WallCommon` on a wall. The standard defines properties such as `IsExternal` and `LoadBearing` for it, but a model only contains what its author filled in. On this wall in FZK-Haus, `Pset_WallCommon` holds just `ThermalTransmittance`.
- Any other name means a **custom** set defined by whoever made the model. FZK-Haus was exported from Archicad, so you'll also see sets like `ArchiCADProperties`.

![Screenshot 05-06 · Property sets of an external wall, with Pset_WallCommon expanded](images/05-06-property-sets-of-an-external-wall.png){ width="607" }

Below that is **Quantity Sets**, which works the same way for measurements. In current IFC4 models the standard sets start with `Qto_`, such as `Qto_WallBaseQuantities`. Older exports, including this one, use the earlier name `BaseQuantities`, so recognise both. Whether a model has quantities, and whether they're current, depends on the software and person who made it. The **Perform Quantity Take-off** button at the bottom recalculates them with IfcOpenShell; Part 6 covers it.

![Screenshot 05-07 · Quantity sets, with BaseQuantities expanded](images/05-07-quantity-sets.png){ width="607" }

### Location

Further down the Object panel, the **Spatial Container** sub-panel shows which storey (or space) the element belongs to. Click its **select** (arrow) icon to select everything in the same container.

![Screenshot 05-08 · The wall's spatial container](images/05-08-spatial-container.png){ width="607" }

### Type

The **Type** sub-panel, just below Object Attributes, shows the element's construction type, such as `IfcWallType/Leichtbeton 102890359 300`. Its **select** (arrow) icon selects every occurrence of that type.

Types are kept in a collection called **`IfcTypeProduct`** in the Outliner, which is hidden in the Viewport by default. To look at a type on its own:

1. In the Outliner, click the eye icon on the **`IfcTypeProduct`** collection to show it.
2. Click a type in the Outliner.
3. Press ++numpad-slash++ for local view. Press it again to go back.

![Screenshot 05-09 · The entrance-door type in local view, with the IfcTypeProduct collection in the Outliner](images/05-09-a-type-in-local-view.png)

Types whose occurrences vary in size, like most wall and slab types, usually have no geometry of their own (see [Chapter 1](01-bim-and-ifc.md#types-and-occurrences)), so there may be nothing to see.

### Material

Open the *Geometry and Materials* tab and scroll to the **Materials** panel. It starts as a summary (for example *6 IfcMaterials*); click the load icon beside it to list them. Expand a category to see the materials, each with the number of elements that use it. Click a material, and a row of tools appears above the list; its **select** (arrow) icon selects every element made of that material.

Just above, the **Object Materials** panel shows how the selected element uses materials. The FZK-Haus wall uses a material layer set: one 300 mm layer of *Leichtbeton* (lightweight concrete). Part 4 covers layer sets in depth.

![Screenshot 05-10 · Materials list with one material selected](images/05-10-materials-list.png){ width="607" }

## Counting and measuring

- **Counting:** right-click the Status Bar and enable **Scene Statistics**. Select by class or type, and the Status Bar shows *Objects selected/total*.
- **Overall size:** in *Geometry and Materials › Placement*, expand the **Derived Coordinates** sub-panel (it starts collapsed). **XYZ Dimensions** shows the selected element's overall size; the FZK-Haus wall reads 10 m × 0.3 m × 2.7 m.
- **Point to point:** use the **Measure** tool with snapping on ([Chapter 4](04-blender-for-cad-users.md#measuring)).

![Screenshot 05-11 · Derived Coordinates showing the wall's XYZ dimensions](images/05-11-derived-coordinates.png){ width="607" }

## Exercise: audit the house

Answer these questions using only the techniques in this chapter. Answers are at the end.

1. Which IFC schema is the model?
2. How many storeys does the building have?
3. How many doors are on the ground floor?
4. What class and predefined type is the roof?
5. Which standard property set does the external wall have, and what does it contain?
6. How many different wall types are there?

!!! tip "Don't save over the sample"
    You haven't changed anything, but if you do experiment, use **File › Revert IFC Project** to discard your changes. Or just close Blender without saving.

??? success "Answers"
    Checked against AC20-FZK-Haus.ifc in Bonsai 0.9.0post1.

    1. **IFC4**, shown in *Project Overview › Project Info*.
    2. **Two**: *Erdgeschoss* (ground floor) and *Dachgeschoss* (attic), under the building in *Spatial Decomposition*. The numbered entries beneath them are spaces (rooms), not storeys.
    3. **Five.** Activate *Erdgeschoss* and read the count on the `IfcDoor` row of the element list.
    4. **`IfcSlab` with predefined type `ROOF`**, shown as `IfcSlab[ROOF]` at the top of the Object panel.
    5. **`Pset_WallCommon`**, containing only `ThermalTransmittance` (0.4). The rest of the wall's data is in Archicad's custom sets.
    6. **Two**: show the `IfcTypeProduct` collection in the Outliner and count the `IfcWallType` entries (*Leichtbeton … 240* and *Leichtbeton … 300*).

## Summary

You can now open any IFC model and, for any element, answer *what is it, where is it, what type is it, what is it made of, and what data does it carry*. That's the core of model checking, and everything in Parts 4 and 7 builds on it.

Next: [Your first native IFC project](06-first-project.md).

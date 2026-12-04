# 5. Exploring an IFC model

--8<-- "tested-on.md"

Before you build a model, learn to read one. This is also the skill you'll use most if you coordinate or check other people's work. In this chapter you'll open a real IFC model, find out what schema it uses, move around its spatial structure, and look up any element's class, attributes, properties, quantities, location, type and material.

## Get the sample model

We'll use **AC20-FZK-Haus**, a small two-storey house published by the Karlsruhe Institute of Technology and widely used as an IFC test file. Its names and properties are in German, which is good practice, because real projects often arrive in languages you don't read.

[Download AC20-FZK-Haus.ifc](https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc){ .md-button }

For more sample files, see the [OSArch AEC Open Data directory](https://wiki.osarch.org/index.php?title=AEC_Open_Data_directory).

## Open the model

1. Start Blender with Bonsai installed.
2. Choose **File › Open IFC Project**.
3. Browse to `AC20-FZK-Haus.ifc` and click **Open IFC Project**.

The house appears in the 3D Viewport. If it's off-screen, hover over the Viewport and press ++home++.

!!! screenshot "Screenshot 05-01 · FZK-Haus opened"
    **File:** `images/05-01-fzk-haus-opened.png`  
    **Setup:** AC20-FZK-Haus.ifc just opened, Home pressed, solid shading.  
    **Frame:** Whole window.

## Check the schema first

Open *Properties › Project Overview › Project Info*. It shows the file name and the **IFC Schema**.

!!! screenshot "Screenshot 05-02 · Project Info"
    **File:** `images/05-02-project-info.png`  
    **Setup:** FZK-Haus open, Project Overview tab, Project Info panel expanded.  
    **Frame:** Project Info panel, with the file name and IFC Schema readable.

Always check this first. The schema decides what the model *can* contain. An IFC2X3 model can't be georeferenced and lacks many IFC4 features, so if something seems to be missing, the schema may be why. Note which schema FZK-Haus uses. You'll need it for the exercise at the end of this chapter.

## The spatial structure

Open *Project Overview › Spatial Decomposition*. The top list shows the spatial tree, the hierarchy of places from [Chapter 1](01-bim-and-ifc.md#the-spatial-structure): project, site, building, storeys. Click a storey to make it the active container.

The list below shows every element contained in the active container, grouped first by **class** (Wall, Slab, Door…) and then by **type**, with a count for each.

Try this:

1. Click the ground-floor storey ("Erdgeschoss") in the tree.
2. Click **Isolate** to show only that storey's contents. Use the eye icons to show and hide containers instead.
3. In the element list, find the doors and note how many there are.
4. Use the search fields at the bottom of each list to filter by name.

!!! screenshot "Screenshot 05-03 · Spatial Decomposition with a storey active"
    **File:** `images/05-03-spatial-decomposition-with-a-storey-active.png`  
    **Setup:** Ground floor (Erdgeschoss) active and isolated; element list showing classes and types with counts.  
    **Frame:** Spatial Decomposition panel. Viewport inset optional.

!!! tip
    The ⊙ **Select** icon next to a class or type selects every matching element in the Viewport. Combine it with ++shift+h++ (hide everything else) to see all the doors on a storey at once.

## Look up an element

Click any wall in the Viewport. Its name shows at the top left of the Viewport, and the Properties panel now describes it.

### Class and predefined type

Go to *Object Information › Object Metadata*. You'll see the **class**, for example `IfcWall`, and, where one is set, the **predefined type**. Click a roof and you'll find `IfcSlab` with the predefined type `ROOF`: a slab classified as a roof.

!!! screenshot "Screenshot 05-04 · Class and predefined type of the roof"
    **File:** `images/05-04-class-and-predefined-type-of-the-roof.png`  
    **Setup:** Roof selected, Object Information › Object Metadata.  
    **Frame:** Object Metadata panel showing IfcSlab and ROOF.

Ask yourself whether the class is right. In a well-made model, a chair is `IfcFurniture`, not `IfcWall`, and there are very few `IfcBuildingElementProxy` elements. A quick class check tells you a lot about a model's quality.

### Attributes

Scroll down to *Attributes*. These are the fixed IFC fields: `GlobalId`, `Name`, `Description`, `Tag` and so on. Check that `Name` holds something a person would use. A window's name should match the window mark on the drawings. If every window is called "Window", the data isn't much use.

!!! screenshot "Screenshot 05-05 · Attributes"
    **File:** `images/05-05-attributes.png`  
    **Setup:** A window selected, Attributes panel expanded.  
    **Frame:** Attributes panel with GlobalId, Name, Description, Tag readable.

### Properties and quantities

Open *Object Information › Property Sets*. Each set has a name and a list of properties:

- Sets starting `Pset_` are **standard** sets defined by IFC. Look for `Pset_WallCommon` on a wall, with properties like `IsExternal` and `LoadBearing`.
- Any other name means a **custom** set defined by whoever made the model.

!!! screenshot "Screenshot 05-06 · Property sets of an external wall"
    **File:** `images/05-06-property-sets-of-an-external-wall.png`  
    **Setup:** An external wall selected, Property Sets panel with Pset_WallCommon expanded.  
    **Frame:** Property Sets panel.

Open *Object Information › Quantity Sets* to see measurements. Standard quantity sets start with `Qto_`. Whether a model has quantities, and whether they're current, depends on the software and person who made it. Part 6 shows how to calculate your own.

!!! screenshot "Screenshot 05-07 · Quantity sets"
    **File:** `images/05-07-quantity-sets.png`  
    **Setup:** Same wall, Quantity Sets panel expanded.  
    **Frame:** Quantity Sets panel.

### Location

Open *Object Information › Spatial Container* to see which storey (or space) the element belongs to. Click the **Select** icon there to select everything in the same container.

!!! screenshot "Screenshot 05-08 · Spatial container"
    **File:** `images/05-08-spatial-container.png`  
    **Setup:** Same wall, Spatial Container panel.  
    **Frame:** Spatial Container panel with its Select icon.

### Type

Open *Object Information › Type* to see the element's construction type. Click **Select** to select every occurrence of that type.

Types are kept in the **Types** collection in the Outliner, which is hidden by default. To look at a type on its own:

1. In the Outliner, click the eye icon on the **Types** collection to show it.
2. Click a type in the Outliner.
3. Press ++numpad-slash++ for local view. Press it again to go back.

!!! screenshot "Screenshot 05-09 · A type in local view"
    **File:** `images/05-09-a-type-in-local-view.png`  
    **Setup:** Types collection visible, a door or window type selected, local view on.  
    **Frame:** Viewport with the isolated type plus the Outliner showing the Types collection.

Types whose occurrences vary in size, like most wall and slab types, usually have no geometry of their own (see [Chapter 1](01-bim-and-ifc.md#types-and-occurrences)), so there may be nothing to see.

### Material

Open *Geometry and Materials › Materials* to see every material in the project. The **Select** icon next to a material selects every element made of it.

!!! screenshot "Screenshot 05-10 · Materials list"
    **File:** `images/05-10-materials-list.png`  
    **Setup:** FZK-Haus open, Geometry and Materials tab, Materials panel.  
    **Frame:** Materials panel with the Select icons.

## Counting and measuring

- **Counting:** right-click the Status Bar and enable **Scene Statistics**. Select by class or type, and the Status Bar shows *Objects selected/total*.
- **Overall size:** *Geometry and Materials › Placement › Derived Coordinates* shows the selected element's X, Y and Z extents.
- **Point to point:** use the **Measure** tool with snapping on ([Chapter 4](04-blender-for-cad-users.md#measuring)).

!!! screenshot "Screenshot 05-11 · Derived coordinates"
    **File:** `images/05-11-derived-coordinates.png`  
    **Setup:** A wall selected, Placement panel with Derived Coordinates expanded.  
    **Frame:** Derived Coordinates sub-panel.

## Exercise: audit the house

Answer these questions using only the techniques in this chapter. Answers are at the end.

1. Which IFC schema is the model?
2. How many storeys does the building have?
3. How many doors are on the ground floor?
4. What class and predefined type is the roof?
5. Does the external wall you clicked have `IsExternal` set, and to what?
6. How many different wall types are there?

!!! tip "Don't save over the sample"
    You haven't changed anything, but if you do experiment, use **File › Revert IFC Project** to discard your changes. Or just close Blender without saving.

??? success "Answers"
    Your answers come from the file itself, so they're the authority. Use these to check your method rather than your numbers.

    1. Shown in *Project Overview › Project Info*.
    2. Count the storey entries under the building in *Spatial Decomposition*. A house like this usually has a ground floor and an upper floor or roof level.
    3. Activate the ground-floor storey and read the count next to the door class or type in the element list.
    4. Click the roof and read *Object Metadata*. Expect `IfcSlab` with predefined type `ROOF`.
    5. Look in `Pset_WallCommon` under *Property Sets*.
    6. Show the **Types** collection in the Outliner and count the `IfcWallType` entries, or read the wall types grouped under each storey in *Spatial Decomposition*.

## Summary

You can now open any IFC model and, for any element, answer *what is it, where is it, what type is it, what is it made of, and what data does it carry*. That's the core of model checking, and everything in Parts 4 and 7 builds on it.

Next: [Your first native IFC project](06-first-project.md).

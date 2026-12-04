# 6. Your first native IFC project

--8<-- "tested-on.md"

In this chapter you'll create a new IFC project, turn a plain Blender shape into an IFC element, save it, and confirm that another program reads it correctly. You'll also learn the most important habit in Bonsai: **save the IFC, not the `.blend`.**

The model you make here is a throwaway. The book's reference project starts properly in Part 2, once you've made deliberate choices about schema, units and structure.

## Start from a fresh session

Close Blender and start it again before creating a new project. A fresh session means nothing from a previous file is still loaded.

## Create the project

Choose **File › New IFC Project** (++ctrl+n++). The submenu offers:

| Option | Creates |
| --- | --- |
| **New Metric (m) Project** | A blank IFC4 project in metres |
| **New Metric (mm) Project** | A blank IFC4 project in millimetres |
| **New Imperial (ft) Project** | A blank IFC4 project in feet |
| **New Demo Project** | An IFC4 project with ready-made demo types and content, good for experimenting |
| **New Project Wizard** | Opens *Project Overview › Project Info* so you can choose the schema, units and template yourself |

![Screenshot 06-01 · The New IFC Project submenu](images/06-01-new-ifc-project-submenu.png){ width="550" }

Choose **New Metric (m) Project**.

!!! note "Ctrl+N and the File menu"
    The File menu prints *Ctrl N* next to Blender's own **New**, not next to **New IFC Project**. With Bonsai installed, the key is reassigned: ++ctrl+n++ opens the New IFC Project menu and ++ctrl+s++ saves the IFC.

!!! note "Metres or millimetres?"
    Both are valid IFC, and other software converts between them. Many architectural offices work in millimetres. This book uses metres because the numbers are easier to read in Blender's interface. [Chapter 7](../part-2-project-setup/07-schemas-units-templates.md) covers the choice properly.

Bonsai creates the project and a starting spatial structure. Open *Project Overview › Spatial Decomposition* to see it:

```text
IfcProject
└── IfcSite
    └── IfcBuilding
        └── IfcBuildingStorey
```

If Blender's default cube, camera and light were in the scene, Bonsai clears them away.

!!! screenshot "Screenshot 06-02 · The starting spatial tree"
    **File:** `images/06-02-the-starting-spatial-tree.png`  
    **Setup:** Immediately after New Metric (m) Project.  
    **Frame:** Spatial Decomposition panel and Outliner side by side.

## Make an IFC element

Any Blender object becomes part of the IFC model once you give it an **IFC class**. Usually you'd create elements from a type library with the Wall, Slab or Column tools, and Part 3 does exactly that. Here we'll do it by hand once, so you can see what happens underneath.

1. Hover over the Viewport and choose **Add › Mesh › Cube**. It's just a Blender object for now, not part of the IFC.
2. Make sure only the cube is selected (outlined in orange).
3. Open *Properties › Object Information*.
4. Set the **Products** drop-down to `IfcElement`, the **Class** drop-down to `IfcColumn`, and click **Assign IFC Class**.

!!! screenshot "Screenshot 06-03 · Assigning an IFC class"
    **File:** `images/06-03-assigning-an-ifc-class.png`  
    **Setup:** Cube selected, Object Information, Products = IfcElement, Class = IfcColumn, before clicking Assign IFC Class.  
    **Frame:** Class assignment panel with the **Assign IFC Class** button.

The cube is now an `IfcColumn`. Look at *Object Information › Spatial Container*: Bonsai has already placed it in the storey, because every IFC element needs a location.

!!! tip
    IFC doesn't care what an element looks like. You can make a cube-shaped door or a sphere-shaped wall, and the class still decides how other software treats it. Choosing the right class is your responsibility. The [IFC class search tool](https://bonsaibim.org/search-ifc-class.html) helps.

Fill in a little data to make it real:

1. In *Object Information › Attributes*, click **Edit** (the pencil icon), set **Name** to `C-01`, and click **Save Attributes** (the check mark).
2. Move the column up so it sits on the storey: hover over the Viewport and type ++g++ ++z++ `1` ++enter++ (the cube is 2 m tall and centred on its origin).

!!! screenshot "Screenshot 06-04 · Editing the Name attribute"
    **File:** `images/06-04-editing-the-name-attribute.png`  
    **Setup:** Column selected, Attributes in edit mode, Name = C-01, before Save Attributes.  
    **Frame:** Attributes panel with the Save Attributes check mark.

## Save the IFC

Choose **File › Save IFC Project** (++ctrl+s++). The first time, Bonsai asks where to save. Call the file `first-project.ifc`.

That's it. You've authored a native IFC file.

## Saving: IFC vs .blend { #saving-ifc-vs-blend }

This is the habit that catches out almost every new Bonsai user.

| File | Contains | Save with | Open with |
| --- | --- | --- | --- |
| `.ifc` | **Your model.** All BIM data, the spatial structure, types, properties and geometry definitions. | **File › Save IFC Project** (++ctrl+s++) | **File › Open IFC Project** |
| `.blend` | Blender's own scene: how things are displayed, extra non-IFC objects such as render cameras, workspace layout. **Not your model.** | Blender's **File › Save** / **Save As** | Blender's **File › Open** |

Rules to work by:

1. **Open with *Open IFC Project*. Save with *Save IFC Project*.** The IFC is the single source of truth.
2. **Don't use a `.blend` as your model.** If you open a `.blend` from last week, you're looking at Blender's copy of how the model *looked* then. The IFC may have changed since, and editing that stale copy can lead to errors (such as messages that an IFC instance "was not found") and lost work.
3. **If you need a `.blend` at all**, use it only for Blender-side setup, such as a rendering scene, and treat it as disposable.

!!! note "Mixed messages in the official docs"
    One official Bonsai page suggests saving a `.blend` alongside the IFC to keep visual settings. The troubleshooting page warns against opening and saving `.blend` files at all. Both agree the IFC is what matters. Until you know exactly why you need a `.blend`, leave it out. See [upstream errata](../appendices/upstream-errata.md).

The undo history is also lost when you close Blender. If you want to be able to go back to earlier versions of your model, keep copies or use Git, which works well with IFC files ([Chapter 45](../part-8-extending/45-git-and-revisions.md)).

## Check it in another program

The point of IFC is that anyone can read it. Check your file:

1. Open one of these free browser-based viewers:
    - [IfcOpenShell viewer](https://view.ifcopenshell.org)
    - [That Open Engine platform](https://platform.thatopen.com/app)
    - [3D Viewer](https://3dviewer.net/)
2. Load `first-project.ifc`.
3. Click the cube. It should be identified as a column named `C-01`, inside your storey.

!!! screenshot "Screenshot 06-05 · The column in another viewer"
    **File:** `images/06-05-the-column-in-another-viewer.png`  
    **Setup:** first-project.ifc loaded in the IfcOpenShell web viewer (or another listed viewer), cube selected.  
    **Frame:** Browser window showing the element's class IfcColumn and name C-01.

If it shows up correctly, your data has survived the trip into another program unchanged. That's what native IFC means.

## Reopen it

1. Close Blender (don't save the `.blend` if asked).
2. Start Blender, choose **File › Open IFC Project**, and open `first-project.ifc`.
3. Select the column and confirm its class, name and container are as you left them.

## What can go wrong

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Changes vanished after reopening | You saved the `.blend`, not the IFC | Save with **Save IFC Project** (++ctrl+s++) |
| Object isn't in the IFC file at all | You never assigned an IFC class, so it's still a plain Blender object | *Object Information* › assign a class |
| "Instance not found" errors | A `.blend` that's out of step with the IFC | Close it. Reopen the `.ifc` with **Open IFC Project** |
| A wall or column looks squashed after editing | It was scaled with ++s++ | Undo, and change its parameters instead (Part 3) |

## Part 1 complete

You can now install and update Bonsai, find your way around the interface, navigate and select in Blender, read any IFC model, and create and save a native IFC project. Part 2 starts the reference building with deliberate choices of schema, units, spatial structure, grids and location.

Next: [Part 2 · Project setup](../part-2-project-setup/index.md).

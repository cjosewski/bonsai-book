# 3. The Bonsai interface

--8<-- "tested-on.md"

This chapter is a map. You'll learn what each part of the screen is for and where Bonsai keeps its tools, so that later instructions like *Properties › Object Information › Property Sets* make sense straight away. You don't need to memorise it. Come back when you're lost.

## Five areas

With Bonsai installed, Blender's screen has five main areas:

| # | Area | What it's for |
| --- | --- | --- |
| 1 | **Topbar** (very top) | Menus for opening, saving and importing IFC files, and the workspace tabs |
| 2 | **Outliner** | A list of the objects loaded into the scene, grouped into collections |
| 3 | **3D Viewport** (centre) | The model in 3D. You select, view and edit here |
| 4 | **Properties** | All the IFC data: about the project, and about whatever is selected |
| 5 | **Status Bar** (very bottom) | Hints for the active tool, scene statistics and version numbers |

![Screenshot 03-01 · The five areas of the Bonsai interface, numbered as in the table](images/03-01-the-five-areas-of-the-bonsai-interface.png)

Bonsai's default layout is stored in the **BIM** workspace tab in the Topbar. Blender's other workspace tabs, such as Layout, Modeling and Shading, are still there. If your panels ever end up in a mess, click **BIM** to get the standard arrangement back.

!!! tip
    If your screen is narrow, the workspace tabs may not all fit. Scroll the mouse wheel over them, or drag with the middle mouse button, to see the rest.

## The Topbar's File menu

Bonsai adds its own items to **File**. These are the ones you'll use for IFC work:

| Item | What it does |
| --- | --- |
| **New IFC Project** | Creates a new IFC project from a preset (metric metres, metric millimetres, imperial feet, a demo project) or opens the project wizard |
| **Open IFC Project** | Opens a `.ifc` file for viewing and editing |
| **Open Recent IFC Project** | Lists recently opened IFC files |
| **Save IFC Project** / **Save IFC Project As** | Writes the `.ifc` file |
| **Revert IFC Project** | Throws away unsaved changes and reloads the file from disk |
| **Import** | Brings data in from other formats: cost and work schedules (CSV, P6, Microsoft Project, Powerproject), alignments, and IFC geometry only |

![Screenshot 03-02 · File › New IFC Project submenu](images/03-02-file-new-ifc-project-submenu.png){ width="550" }

!!! warning "Blender's own File items work on .blend files, not IFC"
    The same menu still contains Blender's **New**, **Open…**, **Save** and **Save As…**. They create, open and save `.blend` files. They don't touch your IFC model, and using them in the middle of IFC work can leave Blender out of step with the IFC. Stick to the items with **IFC** in their name. [Chapter 6](06-first-project.md#saving-ifc-vs-blend) explains why.

One trap: **File › Import › IFC (Geometry Only)** loads shapes without the IFC data behind them. It's meant for visualisation artists. You can't edit the result as BIM, so to work on a model, use **Open IFC Project**.

## The Properties panel and its tabs

The Properties panel is where Bonsai keeps nearly all BIM data. A row of icons along its top (or a drop-down list, if the panel is narrow) switches between tabs:

| Tab | Holds |
| --- | --- |
| **Project Overview** | Project-wide information: schema, units, spatial structure, property set templates, georeferencing, classification, links to other models, grouping and filtering |
| **Object Information** | The selected element: class, attributes, type, spatial container, property sets, quantity sets |
| **Geometry and Materials** | Placement, representations, materials, profiles, surface styles, openings and Booleans |
| **Drawings and Documents** | Drawings, sheets, schedules and other documents |
| **Services and Systems** | Mechanical, electrical, plumbing and fire systems, and building physics |
| **Structural Analysis** | Structural analytical models, loads and analysis |
| **Costing and Scheduling** | Project phasing, quantity take-off, cost schedules, work schedules and 4D animation, resources |
| **Facility Management** | Asset and maintenance data, Brickschema integration |
| **Quality and Coordination** | Model checking and fixing, clash detection, BCF issues, patches and debugging |
| **Bookmark** (star) | Panels you've starred in Bonsai's panel-visibility settings, gathered on one tab |
| **Switch Tab** (arrows) | Not a tab: jumps back to the tab you used before |

![Screenshot 03-03 · The Properties tab icons, numbered left to right in table order](images/03-03-properties-tab-bar.png){ width="327" }

The drop-down also has a **Blender Properties** entry at the bottom, which shows Blender's standard properties panels. You'll rarely need it.

!!! tip
    ++ctrl+tab++ with the pointer over the Properties panel switches between the two tabs you used last. It saves a lot of clicking when you move between *Object Information* and *Geometry and Materials*.

Within each tab, data is grouped into collapsible **panels** (*Attributes*, *Property Sets*, *Spatial Container*…). Panel paths in this book read from the tab inwards. *Object Information › Spatial Container* means: open the *Object Information* tab, then find the *Spatial Container* panel.

## The Outliner

The Outliner lists the objects in Blender's scene as a tree of collections. When you open an IFC, Bonsai organises it by the spatial structure: under the project, each site, building, storey and the spaces get a collection of their own, holding the elements contained there. The collections sit side by side under the project rather than nested the way the spatial tree is, and the number beside each one counts its objects. A collection called **`IfcTypeProduct`** holds the construction types, and it's hidden in the Viewport by default.

Use the Outliner to:

- click an object to select it,
- toggle visibility with the eye icon,
- expand and collapse parts of the tree. ++alt++-click a triangle to expand or collapse all its children at once.

![Screenshot 03-04 · The Outliner after opening FZK-Haus](images/03-04-outliner-after-opening-an-ifc.png){ width="584" }

The Outliner shows Blender's view of the model. For the authoritative IFC hierarchy, with search and isolate tools, use *Project Overview › Spatial Decomposition* (see [Chapter 5](05-exploring-a-model.md)).

## The 3D Viewport and its toolbar

The 3D Viewport shows the model. Along its left edge is a vertical **toolbar** (++t++ shows or hides it). With Bonsai installed, it holds BIM tools as well as Blender's own:

- **Explore**: select and inspect elements without risk of moving them
- **Wall**, **Slab**, **Door**, **Column**, **Furniture** and **Duct**: create elements from types. Each is a group: a small triangle in the icon's corner means you can hold the mouse button on it (or drag) to pick a related tool. Wall also holds **Railing** and **Covering**; Slab holds **Roof**, **Stair Flight** and **Ramp Flight**; Door holds **Window**; Column holds **Beam**, **Member**, **Plate**, **Footing** and **Pile**; Furniture holds **Sanitary Terminal**, **Light Fixture**, **Electric Appliance** and **Geographic Element**; Duct holds **Pipe**, **Cable Carrier** and **Cable**.
- **Multi Object**: create and edit an element of any IFC class
- **Annotation**: dimensions, text and other drawing annotation
- **Spatial**: spaces and other spatial elements
- **Structural**: structural analysis elements

Below these are Blender's own **Annotate** and **Measure** tools and the **Add** primitives. At UI scales above 1.0 the toolbar can be taller than the Viewport: scroll it with the mouse wheel to reach the bottom.

![Screenshot 03-05 · Bonsai's tools in the Viewport toolbar](images/03-05-bonsai-tools-in-the-viewport-toolbar.png){ width="464" }

When a tool is active, its options appear in the strip across the top of the Viewport, and its hotkeys appear in the Status Bar. Parts 2 and 3 cover the creation tools one by one.

At the top right of the Viewport are the **navigation gizmo**, the viewport shading buttons (wireframe, solid, material preview, rendered) and the **X-Ray** toggle. [Chapter 4](04-blender-for-cad-users.md) covers navigation.

## The Status Bar

The Status Bar along the bottom shows:

- **On the left:** what the mouse buttons and keys will do right now, which changes with the active tool. Glance at it whenever you're unsure.
- **On the right:** version numbers and, if enabled, **Scene Statistics** (right-click the bar to turn it on). Statistics such as *Objects 4/120* tell you how many objects are selected out of how many visible, which is a quick way to count doors or toilets.

![Screenshot 03-06 · Scene Statistics showing 5 of 96 objects selected](images/03-06-status-bar-with-scene-statistics.png){ width="1140" }

## Customising the layout

Every panel can be resized, split or changed:

- Drag the border between two areas to resize them.
- Right-click a border for options to split or join areas.
- Click the editor-type icon at the top left of any area to turn it into a different kind of panel. For example, you can turn the Outliner into a second Properties panel so you can see two tabs at once.

The Topbar and Status Bar can't be customised. If a layout works well for you, keep it in a workspace tab of its own.

## Hotkeys depend on where the pointer is

!!! warning
    Blender's hotkeys are **context-sensitive**. A key does different things depending on which area the mouse pointer is over. ++numpad-7++ over the 3D Viewport switches to top view. Over a text field it types 7. Over the Outliner it does something else entirely. Before pressing a hotkey, check where your pointer is. Unless this book says otherwise, hotkeys assume the pointer is over the 3D Viewport.

Bonsai replaces several of Blender's standard hotkeys with IFC-aware versions, so that duplicating or deleting an element also updates the IFC data properly. The full list is in the [hotkeys appendix](../appendices/hotkeys.md), and [Chapter 4](04-blender-for-cad-users.md) explains why it matters.

Next: [Blender essentials for CAD users](04-blender-for-cad-users.md).

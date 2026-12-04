# 26. Drawings and views

--8<-- "tested-on.md"

Up to now the reference building has existed only as a 3D model. Contractors still build from drawings. In this chapter you'll set up the building's first drawings: two floor plans, a reflected ceiling plan, an elevation and a section. You'll generate each one as a scale drawing, and learn what to do when the model changes.

## Concepts

### A drawing is part of the model

In Bonsai, a drawing isn't a separate file you draw on. It's a **view of the model**, stored in the IFC file itself:

- Each drawing is an `IfcAnnotation` with the object type `DRAWING`. In Blender it appears as a **camera**, placed and pointed where the drawing looks.
- Its settings (target view, scale, stylesheet, filters) are in the property set `EPset_Drawing` on that annotation.
- Annotations you add to it later, such as dimensions and tags ([Chapter 27](27-annotation.md)), are also `IfcAnnotation` elements, grouped with the drawing.

Because drawings are in the IFC file, anyone who opens your model gets your drawing setup with it.

### Target views

| Target view | Looks | Cut | Typical use |
| --- | --- | --- | --- |
| **Plan** | Down | Horizontally, 1.6 m above the storey | Floor plans |
| **Reflected Plan** (RCP) | Up | Horizontally | Ceiling plans |
| **Elevation** | Sideways, from outside | Not at all | Facades |
| **Section** | Sideways | Vertically, where the camera is | Sections |

Everything in front of the camera, up to its **depth**, is drawn. What the camera plane cuts through is drawn as *cut* (heavy, filled); what's beyond it is drawn as *projection* (thin lines).

### SVG: the drawing as a file

When you **create** a drawing, Bonsai computes the linework from the model and writes it as an **SVG** file, a standard vector format that any web browser can open. The SVG goes in a `drawings` folder next to your IFC file. It's generated, not edited: whenever the model changes, you create it again.

An SVG drawing has three optional layers, switched on per drawing:

| Layer | What it is | Default |
| --- | --- | --- |
| **Linework** | Vector lines from the model geometry | On |
| **Annotation** | Grids, levels, section marks, and anything you add in Chapter 27 | On |
| **Underlay** | A rendered image behind the lines, for colour or shading | Off |

Because every line in the SVG carries the IFC class, material and GlobalId of the element it came from, a stylesheet can style lines by what they *are*. That's what Chapter 28 is about.

## Before you start

Drawings need a saved IFC file, because the SVGs are written next to it. If you're starting here, open [`25-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/25-validated.ifc), save it to its own folder, and keep that folder for the rest of Part 5.

## Add the ground floor plan

1. Put the 3D cursor in the middle of the building: ++shift+s++ › **Cursor to Selected** with the whole building selected, or type the cursor location in the sidebar's **View** tab. The reference building's centre is X 9 m, Y 6 m. New plan cameras are placed at the cursor.
2. Open the **Drawings and Documents** tab of the Properties editor. Under **Drawings**, click the **import** icon to load the drawing list.
3. Set the first drop-down to **Plan** and the second to **Ground Floor**, and click **+**.

Bonsai creates `GROUND FLOOR PLAN`, activates it, and switches the Viewport to look through its camera.

![Screenshot 26-01 · The Drawings panel: drawings grouped by target view](images/26-01-drawings-panel.png){ width="610" }

Drawings are grouped by target view. The **camera** icon on a row activates that drawing. The tick boxes select drawings for batch operations.

### Set the extents and scale

Scroll down to **Active Drawing**:

![Screenshot 26-02 · Active Drawing settings for the ground floor plan](images/26-02-active-drawing.png){ width="610" }

| Setting | Reference value | What it does |
| --- | --- | --- |
| **Width**, **Height** | 28 m, 22 m | The area the drawing covers, in model units. At 1:100 that's 280 × 220 mm on paper |
| **Depth** | 10 m | How far the camera sees past its cut plane |
| **Scale** | 1:100 | The drawing scale. The list follows your project's unit system, metric or imperial, and has a **Custom** option |
| **Generate Material Layers** | Ticked | Draws each material layer of a cut wall or slab separately, so Chapter 28 can style them |

To move the drawing, select its camera like any object and move it in X and Y (++g++, then ++x++ or ++y++), or type its **Location** in the sidebar's **Item** tab. Don't change its Z: for a plan, the camera height *is* the cut height, 1.6 m above the storey's elevation.

![Screenshot 26-03 · The ground floor plan in the Viewport, seen through the drawing's camera](images/26-03-plan-in-viewport.png){ width="550" }

The Viewport shows the drawing area as the camera frame, with the grid bubbles and the door swings already in place. Click the **3D Viewport** icon in the Drawings panel (**Activate Model**) to get back to the normal view.

### Create the drawing

In the Drawings panel, click **Create Drawing** (the printer icon). Bonsai writes `drawings/GROUND FLOOR PLAN.svg` next to your IFC file and opens it in your system's SVG viewer, usually a web browser. Creation takes under a second for the reference building.

![Screenshot 26-04 · GROUND FLOOR PLAN.svg as generated, at 1:100](images/26-04-ground-floor-plan.png){ width="560" }

The first time, Bonsai also creates `drawings/assets/` with the default stylesheet, markers, symbols and hatch patterns, copied from its own installation. You'll customise those in Chapter 28.

You get a lot for free: cut walls filled black, the grid with bubbles at both ends, the columns, the door and its swing, the windows, the counter, and the stair in projection.

!!! warning "Floor finishes hide door swings"
    The first time you create this plan, the door swing is missing. The swing is a 2D line on the floor, at the storey's elevation. The floor covering from [Chapter 17](../part-3-building-elements/17-coverings-and-finishes.md) sits 80 mm above it, and hides it, as it should hide anything beneath. Most offices draw finishes separately anyway, so exclude coverings from general plans:

    1. Open **Active Drawing › Element Filters**, and click **+** next to *No Exclude Filter Found*.
    2. Click **Add Search Group**, then **Add Filter** with **Class** selected, and type `IfcCovering`.
    3. Click **Save Exclude Filter**, then **Create Drawing** again.

    The filter uses the search syntax from [Chapter 24](../part-4-data/24-bulk-editing.md#selector-queries), so it can exclude anything a search can find.

## Add the other views

### Level 1 plan and reflected ceiling plan

Repeat the steps for **Plan › Level 1**, with the same width, height and exclude filter. Then add **RCP › Level 1**. A reflected ceiling plan looks up from the cut plane, drawn as if reflected in a mirror on the floor, so it lines up with the plan below it. The reference building has no suspended ceilings yet, so its RCP shows only the walls and the slab soffit above.

### South elevation

1. Set the drop-downs to **Elevation** and **South**, and click **+**. The camera looks north at the south facade.
2. Move the camera outside the building: the reference project uses X 9 m, Y −4 m, Z 5.2 m.
3. Set **Width** 28 m, **Height** 20 m and **Depth** 20 m, so the camera sees right through the building.
4. Click **Create Drawing**.

![Screenshot 26-05 · SOUTH ELEVATION.svg: facade, storey levels and grid lines](images/26-05-south-elevation.png){ width="560" }

### Section through the stair

1. Set the drop-downs to **Section** and **East**, and click **+**. A section camera cuts where it stands and looks in the direction you chose.
2. Place it to cut through the stair: X 16.4 m, Y 6 m, Z 5.2 m.
3. Set **Width** 26 m, **Height** 20 m and **Depth** 4 m. The short depth keeps the drawing to what's just behind the cut.
4. Click **Create Drawing**.

![Screenshot 26-06 · EAST SECTION.svg: slabs, walls, the beam and the stair opening, cut](images/26-06-east-section.png){ width="520" }

Look back at the plans and the elevation: Bonsai has added section and elevation marks to them automatically, pointing the way each view looks. Their labels read `-` until the drawings are placed on sheets ([Chapter 29](29-sheets-and-titleblocks.md)), which gives them drawing and sheet numbers.

!!! note "Half bubbles at the edges"
    In elevations and sections, the grid lines and level lines run the full height and width of the view, so their bubbles and labels sit on the edge and get cut in half. [Chapter 27](27-annotation.md) shows how to trim them.

## Update drawings after model changes

Drawings don't update themselves. After any change to the model, create the affected drawings again:

- **One drawing:** activate it and click **Create Drawing**.
- **Several:** tick them in the list and ++shift++-click **Create Drawing**. Bonsai creates every ticked drawing without opening them.

The SVGs are overwritten each time, so don't edit them by hand: anything you change in an SVG is lost at the next update. Change the model, the drawing settings or the stylesheet instead.

!!! tip "Keep the drawings folder with the model"
    The `drawings` folder belongs with the IFC file. If you move the IFC file, move `drawings` too, or Bonsai will copy fresh default assets and lose your customisations from Chapter 28.

## Common problems

**The Drawings panel says the project must be saved.**
: Save the IFC file first. Drawings are written next to it.

**The plan is empty, or shows the wrong storey.**
: Check the camera's Z. A plan camera must sit 1.6 m (or your chosen cut height) above the storey's elevation. If you moved it in Z by accident, set it back in the sidebar.

**The elevation is empty.**
: The camera is probably inside the building, with too little depth to see the facade. Move it outside and increase **Depth**.

**The drawing opens in the wrong program.**
: Bonsai uses your system's default program for `.svg` files. Change that in your operating system, or set an SVG viewer command in Bonsai's preferences.

## Checkpoint

[`26-drawings.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/26-drawings.ifc): everything from Chapter 25 plus five drawings: the ground floor and Level 1 plans (both excluding coverings), the Level 1 RCP, the south elevation and the east section through the stair. Open it, save it to its own folder, and create the drawings to get the SVGs.

## Next

[Chapter 27](27-annotation.md) adds what a drawing needs beyond linework: dimensions, room labels, door and window tags, and tidy grid and level marks.

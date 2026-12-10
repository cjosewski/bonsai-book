# 10. Georeferencing

--8<-- "tested-on.md"

So far the reference building sits at the origin of an empty world. Georeferencing tells IFC where that origin is on the earth's surface, so the model lines up with survey data, site plans, GIS layers and other consultants' models. In this chapter you'll give the reference building a coordinate reference system and a map position.

## Concepts

### Three sets of coordinates

| Coordinates | Origin | Typical values |
| --- | --- | --- |
| **Local** (project) | A point you choose on or near the building, usually a grid intersection | Small: tens of metres |
| **Map** | The origin of a map projection, such as a UTM zone | Large: hundreds of thousands of metres east, millions north |
| **Blender** | Blender's scene origin | Normally the same as local. Bonsai can offset them when a model arrives in map coordinates. |

You model in local coordinates, because small numbers keep the geometry precise and the numbers readable. Georeferencing stores the link between local and map coordinates.

### How IFC4 stores it

Two entities do the work:

- **`IfcProjectedCRS`** names the coordinate reference system (CRS). Its `Name` is an EPSG code, the standard identifier for coordinate systems. `EPSG:25832` is *ETRS89 / UTM zone 32N*, used across much of Germany.
- **`IfcMapConversion`** says where the local origin lands in that CRS. It holds:
    - **Eastings** and **Northings**: the map coordinates of the local origin.
    - **OrthogonalHeight**: its height above the vertical datum.
    - **XAxisAbscissa** and **XAxisOrdinate**: the direction of the local X axis on the map. Leave them empty when the building's grid is aligned with grid north.
    - **Scale**: the conversion factor between local and map units. Leave it at 1 when both use metres.

### True north and grid north

*Grid north* is the Y direction of the map grid. *True north* points to the geographic pole. In a UTM zone they differ by up to a few degrees, depending on where you are in the zone. The map conversion records the angle between your model and grid north. The **True North** sub-panel records true north separately, for sun studies. The reference building is drawn square to grid north, so this chapter leaves both angles at their defaults.

## Add georeferencing

If you're starting here, open [`09-grids.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/09-grids.ifc).

1. Open *Project Overview › Geometry › Georeferencing*. It reads **Not Georeferenced**.
2. Leave the drop-down on `IfcMapConversion` and click **+**.
3. Click the **edit** icon (pencil) on the **Projected CRS** row.
4. Under **Projected CRS**, set:
    - **Name**: `EPSG:25832`
    - **Description**: `ETRS89 / UTM zone 32N`
    - **GeodeticDatum**: `ETRS89`
    - **MapProjection**: `UTM`
    - **MapZone**: `32N`
    - **MapUnit**: METRE
5. Under **Coordinate Operation**, set:
    - **Eastings**: `456500`
    - **Northings**: `5428500`
    - **OrthogonalHeight**: `115`
6. Leave **Angle**, **XAxis Abscissa** and **XAxis Ordinate** empty and **Scale** at 1.
7. Click the **tick** on the **Projected CRS** row.

![Screenshot 10-01 · Georeferencing the reference building](images/10-01-georeferencing-panel.png){ width="612" }

The panel now shows the values read-only. The grid intersection A/01, which is the local origin, is at 456 500 E, 5 428 500 N, 115 m above the datum.

!!! warning "Don't keep the default CRS"
    Bonsai fills in `EPSG:3857` as a starting value. That's *Web Mercator*, the projection used by online maps. It distorts distances a great deal away from the equator: around 50 % in Germany. Never use it for a building model. Replace it with the CRS your surveyor or local authority uses.

!!! note "Where do the real numbers come from?"
    The numbers above are illustrative. On a real project they come from the site survey: the surveyor gives you the map coordinates and height of a reference point you can find in the model, usually a grid intersection or a corner of the plot. Don't take them from an online map: online maps use a different CRS and are only accurate to a few metres.

## The Georeferencing panel in full

*Project Overview › Geometry › Georeferencing* has the main panel and four sub-panels, which start collapsed.

### Georeferencing

| Control | What it does |
| --- | --- |
| Eye, in the header (with **Size**) | Draws the model's coordinate axes and the north directions at the origin in the Viewport. **Size** scales the drawing. The same as *Georeference* in Bonsai Decorators ([Chapter 3](../part-1-foundations/03-interface/index.md#the-viewport-header)) |
| Drop-down and **+** | Shown while the model isn't georeferenced. Choose how to georeference and click **+**. In IFC4 the only choice is **IfcMapConversion**. IFC4X3 adds others, such as **IfcRigidOperation**, a plain shift with no scale |
| Pencil, on the **Projected CRS** row | Edits the CRS and the coordinate operation. The tick saves and the cross cancels |
| **X**, on the **Projected CRS** row | Removes the georeferencing |
| **Angle**, **XAxis Abscissa**, **XAxis Ordinate** | Three ways of entering the same thing, the direction of the model's X axis on the map. Type an angle and Bonsai fills in the other two. The round button beside them empties all three, which means "aligned with grid north" |
| ***Angle to Grid North** | Read-only. The angle Bonsai works out from the values stored |

Below the editing fields, every attribute of the CRS and the coordinate operation is listed with its unit.

### Blender Coordinates

Read-only. Where Blender's scene origin sits in the project's coordinates: its **Eastings**, **Northings** and **OrthogonalHeight**, and the **Angle to Grid North**. They're zero unless Bonsai moved the model near Blender's origin when it opened (see *False Origin Mode* in [Chapter 5](../part-1-foundations/05-exploring-a-model/index.md#advanced-load-settings)). Then the panel also says **Temporary Offset Is Active**. The offset is only for display, and isn't saved to the IFC.

### World Coordinate System

The project's own coordinate system. Normally it reads **No WCS Transformation**, which is what you want. If a file arrives with **Unrecommended Transformation Found**, its world coordinate system is shifted or rotated, which some software mishandles. The pencil lets you edit its **X**, **Y**, **Z** and **Rotation**. Leave it alone unless you know why it was set.

### True North

The direction of true north, for sun studies. It reads **No True North Found** until you set it. The pencil edits it as an **Angle** or as **Abscissa** and **Ordinate**, the **X** removes it, and ***Angle to True North** shows the angle Bonsai works out.

### Georeferencing Calculator

Converts single points between coordinate systems. Type **Local** coordinates and the **Map** coordinates update, or the other way round. The target button beside **Local** fills it in from the 3D cursor. If Blender's display is offset, a **Blender** row appears as well. Use it to check a point against the survey: put the 3D cursor on a grid intersection, click the target button, and compare the map coordinates with the surveyor's.

## Georeferencing in IFC2X3

IFC2X3 has no `IfcMapConversion` or `IfcProjectedCRS`. Bonsai can store the same information in property sets instead, a workaround published by buildingSMART, and shows **IFC2X3 Fallback In Use** when it does. Not every program reads that workaround. If georeferencing matters, use IFC4.

## Check a model you've received

When a model arrives from someone else, look at this panel before you link it to your own:

- **Not Georeferenced** means you have to agree a shared local origin with the sender instead.
- Check that the CRS is the one your project uses, not `EPSG:3857` or a different zone.
- Check the Eastings and Northings against your own. Two models of the same site should be within metres of each other, not kilometres.

## Common problems

**There's no edit icon, only +.**
: The project isn't georeferenced yet. Click **+** first.

**My edits disappeared.**
: Click the **tick** to save. The **×** next to it discards your changes.

## Checkpoint

[`10-georeferenced.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/10-georeferenced.ifc): everything from Chapter 9 plus `IfcProjectedCRS` EPSG:25832 and an `IfcMapConversion` placing the local origin at 456 500 E, 5 428 500 N, 115 m.

## Next

[Chapter 11](11-libraries.md) brings in the first element types from a library.

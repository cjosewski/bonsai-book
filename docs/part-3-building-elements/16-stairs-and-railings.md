# 16. Stairs and railings

--8<-- "tested-on.md"

The shop needs a way up to the offices. In this chapter you'll add a parametric concrete stair from the ground floor to Level 1, cut a stairwell in the Level 1 slab, and guard its open edge with a railing.

## Concepts

### Stairs in IFC

A stair in IFC can be one element or several:

| Entity | What it is |
| --- | --- |
| `IfcStair` | The whole stair, as an assembly |
| `IfcStairFlight` | One straight run of steps between landings |
| `IfcSlab` with predefined type `LANDING` | A landing |
| `IfcRailing` | A handrail, balustrade or guardrail |

Bonsai's parametric stair tool makes an `IfcStairFlight`. The reference building's stair is a single straight flight, so that's all it needs. A stair with landings would be several flights and landing slabs, aggregated into an `IfcStair`.

### Risers, treads and goings

Bonsai describes a flight by:

- **Height**: the total rise, floor to floor.
- **Number of Treads**: the steps you stand on. A straight flight has one more riser than it has treads, because the last riser arrives at the upper floor.
- **Tread Run**: the going, which is the horizontal depth of each step, measured nosing to nosing.

From these it works out the **Number of Risers**, the **Tread Rise** and the total **Length**.

## Make the stair type

If you're starting here, open [`15-openings.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/15-openings.ifc).

1. Click the **Stair Flight Tool** in the toolbar.
2. Launch the Type Manager and click **Create New IfcStairFlightType**.
3. Set **Name** to `ST01`, **Description** to `Concrete stair, ground floor to Level 1`, and **Representation** to **Stair**. Click **OK**.

## Place the stair

The stair runs along the inside of the north wall, between grids 03 and 04. It starts at the east end and climbs westwards, so people arrive on Level 1 facing the open floor, not a wall.

1. Check that the default container is **Ground Floor**, and that **ST01** is the active type.
2. Press ++shift+a++ over the Viewport and click on the ground-floor slab, anywhere near grid C/04. Bonsai places a short default flight.
3. With the flight selected, open *Geometry and Materials › Placement* and set **X** `17.6`, **Y** `11.66`, **Z** `0`, and **Rotation Z** `180`.

The flight's origin is at its bottom corner, and it runs along its own X axis. Rotating it 180° turns it to run westwards, with the inside of the north wall along its side.

### Set the parameters

1. Open *Parametric Geometry › Stair* and click the **edit** icon.
2. Leave **Stair Type** as **Concrete**. Set **Width** `1.2` m, **Height** `4` m, **Number of Treads** `22` and **Tread Run** `0.28` m.
3. Check the results at the bottom of the panel: **Number of Risers** 23, **Tread Rise** 0.174 m, **Length** 6.44 m.
4. Click **Finish Editing**.

![Screenshot 16-01 · ST01's parameters, with the calculated risers and length](images/16-01-stair-parameters.png){ width="612" }

The flight now runs from x = 17.6 m down to x ≈ 11.1 m, with its top tread at +4.000.

!!! note "Checking against your code (a worked example, not a rule)"
    Stair rules vary by country and by building use. Check the stair against the code that applies to your project. As an example of the kind of check you'd do, many codes use some version of the *step formula*, which says that twice the riser plus the going should fall in a comfortable range of about 590–650 mm:

    2 × 174 mm + 280 mm = 628 mm

    Codes also set limits on the riser, the going, the clear width, the headroom and the number of risers in a single flight. Twenty-three risers in one flight is more than many codes allow for some building uses, which would mean adding a landing. Your code decides.

!!! tip "Moving the stair with Blender's own tools"
    The stair is still an ordinary Blender object. ++g++ moves it and ++r++ ++z++ turns it in plan, and with snapping on ([Chapter 4](../part-1-foundations/04-blender-for-cad-users.md#snapping)) you can put one of its corners exactly on a corner of the slab or a wall. Bonsai records the new position in the IFC, as it does when you type it into *Placement*. What doesn't last is editing its shape directly: if you press ++tab++ and move its vertices, the stair is rebuilt from its parameters the next time you click **Finish Editing**, and the change is lost. Change the parameters instead. The same goes for Bonsai's other parametric elements, such as doors and windows.

## Cut the stairwell

The Level 1 slab still covers the stair. Cut an opening through it with an ordinary Blender mesh.

1. In Object Mode, choose **Add › Mesh › Cube** from the Viewport header. Bonsai replaces ++shift+a++ in its own tools, so use the menu.
2. Press ++f2++ and rename the cube `Stairwell`. The opening takes its name from the mesh.
3. In the sidebar's **Item** tab, set **Location** to `14.33`, `11.06`, `3.89` and **Dimensions** to `6.66`, `1.2`, `0.6`. That's the stairwell from x = 11.0 m to the inside face of the east wall, the full width of the stair, and deeper than the slab.
4. Press ++ctrl+a++ and choose **Scale**, so the dimensions are stored in the mesh and not in the object's scale.
5. Select the Level 1 slab, then ++shift++-click the cube.
6. With the **Slab Tool** active, press ++shift+o++ (**Apply Void**).

The cube becomes an `IfcOpeningElement` that voids the slab. Unlike the door openings in [Chapter 15](15-openings-doors-windows.md), it has no filling.

## Add the railing

The stairwell's south edge is open on Level 1. Guard it.

1. Set the default container to **Level 1**.
2. Click the **Railing Tool**. In the Type Manager, create `RL01` (description `Stairwell balustrade`) with **Representation** set to **Railing**. It starts as a 1.0 m high frameless glass panel railing.
3. Press ++shift+a++ and click on the Level 1 slab next to the stairwell. Then set **Placement** to X `12.0`, Y `10.41`, Z `4.0`.
4. The default railing runs along a path 2 m long. To stretch it, open *Parametric Geometry › Railing* and click the **Edit Railing** path button. The railing goes into Edit Mode, showing the path's three points.
5. Click the right-hand point, press ++g++, ++x++, type `4.66` and press ++enter++. Then click **Finish Editing Railing Path**.

The railing now runs from x = 11.0 m to the east wall, 1.0 m high, just south of the stairwell.

![Screenshot 16-02 · The stair seen through the stairwell, with the railing on Level 1 (north walls hidden)](images/16-02-stair-and-stairwell.png){ width="705" }

!!! tip "Handrails on the flight"
    The railing tool can also run along a stair: draw its path along the flight, and use the **Wall Mounted Handrail** type for the wall side. This edition doesn't cover it yet.

## Common problems

**The stair climbs the wrong way, or sits outside the building.**
: Check **Rotation Z** in *Placement*. The flight runs along its own X axis from its origin.

**The cube was added as a Bonsai element, not a mesh.**
: You used ++shift+a++ with a Bonsai tool active. Use **Add › Mesh** from the header, or switch to the **Select Box** tool first.

**Apply Void cut the wrong thing.**
: The opening is cut in the element that isn't a plain mesh. Make sure only the slab and the cube are selected.

## Checkpoint

[`16-stair.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/16-stair.ifc): everything from Chapter 15 plus stair flight ST01 (23 risers of 174 mm, 280 mm going, 1.2 m wide) from the ground floor to Level 1, a stairwell opening in the Level 1 slab, and railing RL01 along its edge.

The stair from Level 1 to Level 2 is left for you to add the same way: its height is 3.2 m.

## Next

[Chapter 17](17-coverings-and-finishes.md) adds floor finishes and the roof build-up.

# 35. Services and systems (MEP)

--8<-- "tested-on.md"

Mechanical, electrical and plumbing services are modelled in IFC much like the building: as typed elements in storeys. What's different is that they **connect**. A duct knows which bend it runs into, the bend knows the next duct, and together they belong to a **system** that carries something, here supply air. In this chapter you'll draw a supply air duct on Level 1, join it with a bend, put it in a system, and set its flow direction.

Services design is usually done by consultants in their own software, and arrives in your model as a reference ([Chapter 37](../part-7-coordination/37-federation.md)). Modelling a run yourself is still the best way to learn what their files contain, and it's how you'd sketch a coordination zone or a riser early in design.

## Concepts

| IFC concept | What it is | In this chapter |
| --- | --- | --- |
| Flow segment | A straight run: `IfcDuctSegment`, `IfcPipeSegment`, `IfcCableCarrierSegment` | Two 400 × 200 mm ducts |
| Flow fitting | A bend, tee, transition or cap between segments: `IfcDuctFitting`, `IfcPipeFitting` | One 90° bend |
| `IfcDistributionPort` | A connection point on an element, with a flow direction | Two ports on each segment and on the bend |
| `IfcDistributionSystem` | A named system the elements belong to, with a type such as `VENTILATION` or `DOMESTICCOLDWATER` | SA-01 Supply air |

Two connected ports say *these two elements are joined here*. A port's **flow direction** says which way the medium moves: `SOURCE` where it leaves an element, `SINK` where it enters. Connectivity and direction are what let other software trace a system, size it, or check that nothing is left open.

## Create a duct type

1. In *Spatial Decomposition*, set **Level 1** as the default container, so the duct is placed on that storey.
2. In the toolbar, choose the **Duct Tool**.
3. With no duct type in the project yet, the tool header shows **Quick Create IfcDuctSegmentType**. Click it.

Bonsai creates a rectangular duct type with a 400 × 200 mm profile. As with other types ([Chapter 20](../part-4-data/20-types-and-occurrences.md)), rename it `DU-400x200`, and name its profile `Duct 400x200`. Pipe and cable carrier types are made the same way with the **Pipe Tool** and **Cable Carrier Tool**; a pipe's default profile is round.

## Draw the run

The duct runs east along the north of the office floor, 3 m from the north wall, then turns south:

| Point | x | y |
| --- | --- | --- |
| Start | 2.00 | 9.00 |
| Corner | 15.00 | 9.00 |
| End | 15.00 | 3.00 |

1. Hover over the Viewport and press ++shift+a++. The polyline tool starts, as it did for walls in [Chapter 12](../part-3-building-elements/12-walls.md).
2. Type the first point by coordinates: press ++tab++ twice to reach **X**, type `2`, press ++tab++, type `9`, and press ++enter++.
3. Type `13`, press ++tab++, type `0`, and press ++enter++: 13 m east.
4. Type `6`, press ++tab++, type `90`, and press ++enter++: a right turn, 6 m south.
5. Press ++enter++ again to create the ducts.

Bonsai creates two duct segments at Level 1's floor level, mitred at the corner, with their ports **connected**. Lift them into the ceiling void: select both, press ++g++ ++z++, type `2.8`, and press ++enter++. Their centre line is now at +6.800, the top 80 mm below the Level 2 slab.

### Replace the mitre with a bend

Real ducts don't mitre. Select both segments and press ++shift+y++ (**Add Fitting**). Bonsai shortens the segments, inserts a 90° bend, and connects the bend's ports to both of them. It also creates a fitting type, *Bend*, that later bends reuse.

![Screenshot 35-01 · The supply air run on Level 1: two segments and a bend, selected](images/35-01-duct-run.png){ width="560" }

| Element | Length |
| --- | --- |
| East run | 12.50 m |
| Bend | 90°, 400 × 200 |
| South run | 5.50 m |

The Duct Tool has more for editing a run: **Extend** (++shift+e++) to the 3D cursor, **Add Transition** between two sizes, **Add Bend**, and **Add Obstruction** for a cap.

## Put the run in a system

1. Open the **Services and Systems** tab and expand **Services › Systems**.
2. Choose `IfcDistributionSystem` in the class list and click the **+**.
3. Click the new system's pencil. Set **Name** to `SA-01 Supply air` and **PredefinedType** to `VENTILATION`, and confirm.
4. Select the two segments and the bend, and click the filled diamond (**Assign System**) on the system's row.

![Screenshot 35-02 · The SA-01 system, and the ports of the east run](images/35-02-systems-ports.png){ width="610" }

The list also shows the two tenancy zones from [Chapter 18](../part-3-building-elements/18-spaces-and-zones.md): an `IfcZone` is a kind of system too. The select icon on a system's row selects everything in it, which is a quick check that nothing was left out.

## Ports and flow direction

Select the east run and expand **Ports**. It has two ports: the west end, *disconnected*, and the east end, connected to the bend. Both show a question mark: their flow direction isn't set.

1. Click the eye icon (**Show Ports**) to show the ports as small objects in the Viewport.
2. Select the east run's port at the bend. The **Port** panel opens.
3. Click its flow direction icon until it reads **SOURCE**. The bend's port, connected to it, becomes **SINK** at the same time: air leaves the duct and enters the bend.
4. Click **Establish Path Direction** (the path icon at the end of the row). Bonsai follows the connections onwards and sets every port downstream, through the bend and the south run.

| Port | Flow direction |
| --- | --- |
| East run, at the bend | SOURCE |
| Bend, from the east run | SINK |
| Bend, to the south run | SOURCE |
| South run, from the bend | SINK |
| South run, open end | SOURCE |

The east run's west end, where a riser or air handling unit would connect, stays undefined. Click **Hide Ports** when you're done.

## Common problems

**The ducts aren't connected.**
: Check *Ports*: a connected port names the element on the other side. To connect two segments that were drawn separately, select both and click the plug icon (**Connect Elements**) in *Ports*.

**Add Fitting does nothing, or the bend is in the wrong place.**
: Both segments must be selected, and they must meet at a corner. Bonsai reports the angle it found.

**The duct is at floor level.**
: The polyline tool draws at the default container's elevation. Move the run up afterwards.

## Checkpoint

[`35-services.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/35-services.ifc): everything from Chapter 34, with the DU-400x200 duct type, two duct segments and a bend on Level 1, the SA-01 Supply air system, and flow directions from the east run onwards.

## Next

[Chapter 36](36-facility-management.md) hands the building over to its operators: asset data, COBie, and maintenance.

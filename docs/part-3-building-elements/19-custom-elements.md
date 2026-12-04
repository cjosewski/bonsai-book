# 19. Custom and freeform elements

--8<-- "tested-on.md"

Bonsai has tools for walls, slabs, doors and the other elements of Part 3, but buildings contain plenty of things no tool knows about: a shop counter, a reception desk, a sculpture, a piece of plant. For those, you model the shape with ordinary Blender tools and tell IFC what it is. In this chapter you'll add the shop counter, and look at when to use a proxy and when not to.

## Concepts

### Class first, shape second

As [Chapter 6](../part-1-foundations/06-first-project.md#make-an-ifc-element) showed, any Blender object becomes part of the IFC model once you assign it a class. The class is what matters downstream: other software sorts, filters, schedules and checks elements by class, not by shape. A counter modelled as a cube but classed as `IfcFurniture` is more useful than a beautifully detailed counter classed as nothing in particular.

### Predefined types and user-defined types

Each class has a list of predefined types. `IfcFurniture` offers `CHAIR`, `DESK`, `TABLE`, `SHELF` and others. When none fits, choose `USERDEFINED` and type your own in **ObjectType** (Bonsai labels it as the user-defined type). The counter is `USERDEFINED` with the object type `COUNTER`.

### Representation: what shape gets written

When you assign a class to a mesh, Bonsai writes the mesh as an IFC body representation:

| Representation | When Bonsai uses it | Good for |
| --- | --- | --- |
| **Tessellation** (`IfcPolygonalFaceSet`) | A mesh you modelled freely | Furniture, equipment, sculptural shapes |
| **Extrusion** (`IfcExtrudedAreaSolid`) | Elements made by Bonsai's tools, or a profile you extrude | Walls, slabs, columns, anything prismatic |

Tessellated shapes are exact copies of your mesh, faces and all. That's fine for furniture, but a 50,000-face mesh makes a heavy IFC file. Keep custom elements simple.

## Add the shop counter

If you're starting here, open [`18-spaces.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/18-spaces.ifc).

1. Check that the default container is **Ground Floor**.
2. Switch to the **Select Box** tool (top of the toolbar), so ++shift+a++ isn't taken over by a Bonsai tool. Then choose **Add › Mesh › Cube**.
3. Press ++f2++ and rename it `Shop counter`. The name carries over to the IFC element.
4. In the sidebar's **Item** tab, set **Location** to `4`, `8.5`, `0.58` and **Dimensions** to `2.4`, `0.6`, `1.0`. The counter sits on the floor finish (+0.080) and is 1.0 m high.
5. Press ++ctrl+a++ and choose **Scale**.
6. In *Object Information › Object*, set **Products** to `IfcElement`, **Class** to `IfcFurniture`, **Predefined Type** to `USERDEFINED`, and type `COUNTER` in the user-defined field.
7. Click **Assign IFC Class**.

The Outliner shows **IfcFurniture/Shop counter**, contained in the Ground Floor, with a tessellated body.

![Screenshot 19-01 · The shop counter on the ground floor, with the south wall hidden](images/19-01-shop-counter.png){ width="785" }

!!! warning "Apply the scale before you assign the class"
    Bonsai writes the mesh as it is in the object's own coordinates. Scale left on the object isn't part of the IFC shape, so other software would see a 1 m cube. Apply it first with ++ctrl+a++ › **Scale**. If you forgot, apply it now and then update the representation in *Geometry and Materials › Representations* with the refresh icon on the **Body** row.

## Furniture from a library

For standard items, don't model at all. Bonsai's *IFC4 Furniture Library* has beds, wardrobes, kitchen appliances, sanitaryware and more, as types with geometry. Load it in the Project Library ([Chapter 11](../part-2-project-setup/11-libraries.md)), append what you need, and place it with the **Furniture Tool**, or the **Sanitary Terminal Tool** for WCs and basins.

## When to use IfcBuildingElementProxy

`IfcBuildingElementProxy` is IFC's catch-all for "a building element that doesn't fit any other class". Some programs export everything they don't understand as proxies, and models full of proxies are hard to check, schedule or cost.

Use a proxy only when:

- the element really has no matching class (check the [IFC class search](https://bonsaibim.org/search-ifc-class.html) first), and
- you give it a meaningful **Name** and **ObjectType**, so people can still tell what it is.

Don't use a proxy for something that has a class you just haven't found yet. Counters are furniture, kerbs are `IfcKerb` (IFC4X3) or `IfcCivilElement`, and a lift is an `IfcTransportElement`.

## Common problems

**The element is in the wrong storey.**
: Like every element, it goes in the default container. Move it with *Object Information › Spatial Container*, or set the default first.

**The Object panel shows a class instead of Assign IFC Class.**
: The object is already an IFC element. To change its class, use the edit icon on the **Object** panel.

**The IFC file got very large.**
: A detailed mesh became a large tessellation. Simplify the mesh (for example with Blender's **Decimate** modifier, applied) before assigning the class.

## Checkpoint

[`19-custom-elements.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/19-custom-elements.ifc): everything from Chapter 18 plus the shop counter, an `IfcFurniture` (`USERDEFINED`, `COUNTER`) on the ground floor.

That completes the building's elements for this edition: walls, slabs, columns and beams, doors and windows, a stair and railing, finishes, spaces and zones, and a piece of furniture. Part 4 puts data on them.

## Next

Part 4 · Data. Until it's written, see the [glossary](../appendices/glossary.md) and [further resources](../appendices/further-resources.md).

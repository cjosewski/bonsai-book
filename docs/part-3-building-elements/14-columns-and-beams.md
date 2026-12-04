# 14. Columns and beams

--8<-- "tested-on.md"

The shop floor is 12 m deep. That's too far for a 220 mm slab to span in one go, so it gets a downstand beam along grid B, carried by two columns. In this chapter you'll make the concrete profiles, a column type and a beam type, and place them without double-counting any concrete.

## Concepts

### Profiles instead of layers

Walls and slabs are layered. Columns and beams are *profiled*: a 2D cross-section swept along the element's axis. Their types hold an `IfcMaterialProfileSet`, in which each `IfcMaterialProfile` pairs a material with a profile definition, such as `IfcRectangleProfileDef` (a rectangle with an X and a Y dimension), `IfcIShapeProfileDef` for steel I-sections, and so on.

Profiles with a name, such as `RC 300x300`, are *named profiles*. They're shared: several types can use the same one, and changing it changes them all.

### The cardinal point

A profile is drawn around a point on the element's axis. The **cardinal point** says which point: IFC numbers them 1 to 19. The two you'll use most:

| Cardinal point | Bonsai's label | Use |
| --- | --- | --- |
| 5 | mid-depth centre | Columns, centred on the grid intersection |
| 8 | top centre | Beams, hung from the level you draw them at |

### Who gets the concrete

Where a beam meets a column, or a column meets a slab, the same block of concrete could belong to either element. IFC doesn't stop you modelling it twice, and if you do, quantities count it twice. The usual rule for concrete frames is that slabs are continuous, beams stop at the slab, and columns stop at the beam. The reference building follows it:

| Element | From | To |
| --- | --- | --- |
| Level 1 slab | +3.780 | +4.000 |
| Beam, 500 mm deep, hung from the slab's underside | +3.280 | +3.780 |
| Columns | ±0.000 | +3.280 |

## Make the profiles

If you're starting here, open [`13-slabs.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/13-slabs.ifc).

1. In *Geometry and Materials › Profiles*, click the **load** icon. The list shows the project's named profiles: *500x600*, which came with the C1 column type.
2. Click **500x600**, then the **duplicate** icon above the list. A copy called *500x600_copy* appears.
3. Click the copy, then the **edit** icon (pencil). Set **ProfileName** to `RC 300x300`, **XDim** to `0.3` and **YDim** to `0.3`, and save.
4. Repeat to make `RC 300x500`: **XDim** `0.3` (the width), **YDim** `0.5` (the depth).

![Screenshot 14-01 · The Profiles panel with the three named profiles](images/14-01-profiles-panel.png){ width="612" }

## Make the types

**Column.** Click the **Column Tool** in the toolbar. In the sidebar's **Tool** tab, launch the Type Manager, duplicate **C1** and rename the copy `CO-300`.

**Beam.** The project has no beam type yet. Append **B1** from the IFC4 Demo Library, as in [Chapter 11](../part-2-project-setup/11-libraries.md#append-types-from-the-demo-library). Then click the **Beam Tool**, duplicate **B1** in the Type Manager, and rename the copy `BE-300x500`.

## Place the columns

The columns go at grid intersections B/02 and B/03.

1. Check that the default container is **Ground Floor**.
2. Press ++7++ on the numeric keypad for the top view.
3. With the **Column Tool** active and **CO-300** selected, set **Axis** to `mid-depth centre` and **Height** to `3.28` m.
4. Hover over the Viewport and press ++shift+a++.
5. Hover over B/02. When the snap marker sits on the intersection, click. A column appears.
6. Hover over B/03 and click again.
7. Press ++esc++ to stop placing columns.

!!! warning "Check where it snapped"
    Snapping picks the nearest thing under the mouse, and with slabs and walls nearby that might be a face rather than the grid line. Select each column and check *Geometry and Materials › Placement*: **X** and **Y** should be exactly 6 and 6, or 12 and 6. If not, type the right values. Zooming in before you click also helps.

!!! note "Height shows as 3.3 m"
    Blender rounds lengths in the sidebar to a few significant figures, so 3.28 m is displayed as *3.3 m*. The value is still 3.28. Hover over the field, or click it, to see the exact number.

### Give the column type its profile and material

1. Select one of the columns.
2. In *Geometry and Materials › Object Materials*, click the **edit** icon (pencil). Set **Name** to `CO-300`.
3. Under **Material Profiles**, click the **edit** icon on the single profile. Set **Material** to *Reinforced concrete* and **Profile** to *RC 300x300*, and name it `RC 300x300`.
4. Click **Save Changes**, then the **tick** at the top of the panel.

![Screenshot 14-02 · Editing CO-300's material profile](images/14-02-column-profile.png){ width="612" }

Both columns become 300 × 300 mm, because they share the type.

## Place the beam

Bonsai draws beams with the same polyline tool as walls. Snapping can catch the walls and slabs of the storeys above, which would put the beam at the wrong height, so hide them first.

1. In *Spatial Decomposition*, highlight **Ground Floor** and click the **isolate** icon on the **Set Default** row.
2. Click the **Beam Tool**, select **BE-300x500**, and set **Axis** to `top centre`.
3. Hover over the Viewport and press ++shift+a++.
4. Click on grid intersection B/01.
5. Type `18`, press ++tab++, type `0`, and press ++enter++.
6. Press ++enter++ again to create the beam.

The beam is drawn at the height of the point you clicked, ±0.000. Lift it:

1. With the beam selected, open *Geometry and Materials › Placement*.
2. Set **Z** to `3.78`.

Then give BE-300x500 its profile, as you did for the column: name `BE-300x500`, material *Reinforced concrete*, profile *RC 300x500*. The beam now runs from +3.280 to +3.780, along grid B from wall to wall, with its top against the underside of the Level 1 slab.

Click the **isolate** icon again, or click the **eye** icon on each storey, to show the rest of the building.

![Screenshot 14-04 · The shop floor's frame, with the south and west walls hidden](images/14-04-shop-floor-frame.png){ width="650" }

## Column Edit Tools

With a column selected and the **Column Tool** active, the sidebar shows **Column Edit Tools**:

![Screenshot 14-03 · Column Edit Tools](images/14-03-column-edit-tools.png){ width="365" }

- **Axis** and **Height**, with a refresh icon to apply each to the selected columns.
- **Extend** (++shift+e++) extends the column to the 3D cursor. **Butt** (++shift+t++) and **Mitre** (++shift+y++) join two profiled members at a corner, which is useful for steel frames.
- **Rotate 90** (++shift+r++) turns the profile, for rectangular columns that need to face the other way.

Beams get the same set, with **Length** in place of **Height**.

## Steel sections

The steel libraries that come with Bonsai (*IFC4 EU Steel*, *IFC4 US Steel* and *IFC4 AU Steel*) contain standard sections as named profiles. Load one in the Project Library and append the profile types you need. The reference building is concrete, so this edition stops there.

## Common problems

**The column is 500 × 600, not 300 × 300.**
: The type still uses the profile it was copied from. Edit the material profile as described above.

**The beam is at floor level, or at +7.200.**
: The beam takes its height from the point you click. Set **Z** in *Placement*. Isolating the storey before you draw prevents the +7.200 case.

**++shift+a++ starts a polyline when I wanted one column.**
: Check the tool. The Beam Tool draws polylines, the Column Tool places columns one click at a time.

## Checkpoint

[`14-structure.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/14-structure.ifc): everything from Chapter 13 plus named profiles RC 300x300 and RC 300x500, column type CO-300 with columns at B/02 and B/03 (±0.000 to +3.280), and beam type BE-300x500 with one beam along grid B (+3.280 to +3.780).

## Next

[Chapter 15](15-openings-doors-windows.md) puts doors and windows into the walls.

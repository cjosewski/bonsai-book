# 8. The spatial structure

--8<-- "tested-on.md"

Every element in an IFC model lives somewhere: on a storey, in a building, on a site. In this chapter you'll turn the default *My Site / My Building / My Storey* into the reference building's real structure: one site, one building and four storeys at the right elevations.

## Concepts

### Site, building, storey, space

[Chapter 1](../part-1-foundations/01-bim-and-ifc.md#the-spatial-structure) introduced the spatial tree. For a building it usually has four levels:

| Class | What it is | How many |
| --- | --- | --- |
| `IfcSite` | The plot of land | Usually one. More if the project covers separate plots. |
| `IfcBuilding` | A building on the site | One per building. A campus has several. |
| `IfcBuildingStorey` | A level of a building | One per level, including roof and basement levels. |
| `IfcSpace` | A room or zone | Many. Covered in Part 3. |

The tree is built by *aggregation*: the project aggregates the site, the site aggregates the building, and the building aggregates its storeys. Elements such as walls and doors don't join the tree that way. They're *contained* in one spatial element, normally a storey.

!!! note "Containment and reference"
    Each element is contained in exactly one place. A column that runs through three storeys is still contained in one of them, usually the storey where it starts. IFC can additionally *reference* an element from other storeys, so that it shows up in their schedules without being moved. Part 3 covers when to use that.

### What a storey's elevation means

Bonsai shows each container's height in the **Spatial Decomposition** list. Change it there and Bonsai moves the storey's placement up or down. The storey's object, and anything placed relative to it, moves with it.

IFC also has a separate `Elevation` attribute on `IfcBuildingStorey`, which other software reads in place of the placement. Typing a height into the list doesn't fill in that attribute (checked on Bonsai 0.9.0post1), so this chapter sets both.

## Rename the starting structure

Open *Properties › Project Overview › Spatial Decomposition*. If you're starting here, open [`07-project-setup.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/07-project-setup.ifc) first.

Names and long names in the list are editable in place: double-click one, type, and press ++enter++.

1. Double-click **My Site** and rename it `Site`.
2. Double-click **My Building** and rename it `Building A`.
3. Rename **My Storey** to `Ground Floor`.

Renaming in the list writes straight to the IFC. The Outliner updates to match, so the building becomes **IfcBuilding/Building A**.

To give the building a long name, select it in the Outliner and edit **LongName** in *Object Information › Object Attributes*, as you did for the project in [Chapter 7](07-schemas-units-templates.md#name-the-project). The reference building uses `Karlsruhe mixed-use building`, the same as the project.

## Add three storeys

New containers are added *under* the one that's highlighted in the list.

1. Click **Building A** in the list to highlight it.
2. In the drop-down above the list, choose `IfcBuildingStorey`. It lists the classes allowed under the highlighted container. Under a building it starts on `IfcBuilding`, so check it every time.
3. Click **+** beside the drop-down. A new storey appears under Building A.
4. Click **+** twice more, so the building has four storeys.

Rename the three new storeys `Level 1`, `Level 2` and `Roof`.

## Set the elevations

Double-click each storey's elevation in the right-hand column and type the height:

| Storey | Elevation |
| --- | --- |
| Ground Floor | 0 |
| Level 1 | 4 |
| Level 2 | 7.2 |
| Roof | 10.4 |

You can type units, such as `4m` or `4000mm`. Bonsai converts them to the project's length unit.

![Screenshot 08-01 · Spatial Decomposition with the reference building's four storeys](images/08-01-spatial-decomposition.png){ width="612" }

### Fill in the Elevation attribute

Repeat this for each storey:

1. Click the storey in the Outliner, for example **IfcBuildingStorey/Level 1**.
2. In *Object Information › Object Attributes*, click the **edit** icon (pencil).
3. Click the circle beside **Elevation** so the field takes a value, then type the same height as in the list.
4. Click **Save Attributes**.

![Screenshot 08-02 · Setting the Elevation attribute of Level 1](images/08-02-storey-elevation-attribute.png){ width="612" }

!!! tip "Storey heights"
    The floor-to-floor heights follow from the elevations: 4.0 m for the shop floor, 3.2 m for each office floor. Write your storeys down as elevations, not heights. Elevations are what IFC stores and what other software reads.

## The default container

The line above the class drop-down reads **Default: Ground Floor**. New elements go into the default container, so when you draw a wall it lands on that storey.

To change it, highlight a storey in the list and click **Set Default**. Get into the habit of checking this line before you model: elements on the wrong storey are one of the most common errors in IFC models.

The buttons on the **Set Default** row act on the highlighted container. They isolate it, so that only its contents show, and delete it. Hover over any button to see its name.

## Common problems

**The new storey appeared under the wrong container.**
: The **+** button adds under the *highlighted* row, not the selected object. Delete the stray storey with the **×** button on the **Set Default** row, highlight Building A and add it again.

**The drop-down doesn't offer `IfcBuildingStorey`.**
: The highlighted row isn't a building. Storeys can only go under buildings (or under other storeys).

**Another tool shows a storey at 0 m, but Bonsai shows the right height.**
: That tool reads the `Elevation` attribute. Fill it in as described above.

**The Elevation attribute reads 7.199999809 in other tools.**
: The attribute field stores single precision, so 7.2 becomes 7.199999809 in the file. The difference is a fraction of a micrometre. You can ignore it.

## Checkpoint

[`08-spatial-structure.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/08-spatial-structure.ifc): site *Site*, building *Building A*, storeys *Ground Floor*, *Level 1*, *Level 2* and *Roof* at 0, 4.0, 7.2 and 10.4 m, with placements and `Elevation` attributes agreeing.

## Next

[Chapter 9](09-grids-and-levels.md) adds the structural grid.

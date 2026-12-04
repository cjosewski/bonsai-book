# 21. Materials, layers and profiles

--8<-- "tested-on.md"

Part 3 gave the reference building ten materials, but so far they're only names. In this chapter you'll give each one a colour that other software can show, and the physical properties an energy or structural engineer would ask for. Along the way you'll see how IFC materials differ from the Blender materials you may already know.

## Concepts

### IFC materials and Blender materials

| | IFC material (`IfcMaterial`) | Blender material |
| --- | --- | --- |
| What it describes | What something is made of: concrete, mineral wool | How a surface looks when drawn or rendered |
| Saved in | The IFC file | The `.blend` file |
| Seen by other software | Yes | No |

Bonsai links the two. An IFC material can have a *surface style* (`IfcSurfaceStyle`), which records its colour and, optionally, how it renders. Bonsai shows that style in the Viewport by creating a matching Blender material. Edit the IFC style and the Blender material follows. If you edit the Blender material directly, nothing reaches the IFC.

### Material sets

You've used all three kinds of material set:

| Set | Used for | In the reference building |
| --- | --- | --- |
| `IfcMaterialLayerSet` | Elements built up in layers: walls, slabs, coverings | EW-340, SL-220, FL-80, RF-260 |
| `IfcMaterialProfileSet` | Elements swept along an axis: columns, beams, members | CO-300, BE-300x500 |
| `IfcMaterialConstituentSet` | Elements made of named parts: a window's frame and glazing | Not used yet |

Each layer, profile or constituent points to an `IfcMaterial`. The colour and the properties belong to that material, so they're shared by everything made of it.

## Add surface styles

If you're starting here, open [`20-types.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/20-types.ifc).

1. Open *Geometry and Materials › Styles* and click the **load** icon. The style type drop-down should read `IfcSurfaceStyle`.
2. Click **+**. Enter a **Name**, pick a **Colour**, and click **Save New Style**.
3. Repeat until you have one style per material:

| Style | Colour (RGB) | For material |
| --- | --- | --- |
| Render | 0.93, 0.90, 0.84 | Render |
| Mineral wool | 0.90, 0.80, 0.45 | Mineral wool |
| Masonry | 0.86, 0.84, 0.78 | Calcium silicate masonry |
| Plaster | 0.96, 0.96, 0.94 | Gypsum plaster |
| Concrete | 0.62, 0.62, 0.60 | Reinforced concrete |
| Screed | 0.70, 0.69, 0.66 | Cement screed |
| Tiles | 0.78, 0.72, 0.62 | Ceramic tiles |
| EPS | 0.95, 0.95, 0.97 | EPS insulation |
| Membrane | 0.20, 0.20, 0.22 | Bituminous membrane |
| Gravel | 0.55, 0.54, 0.50 | Gravel |

The colours are a matter of taste. Many offices have a standard palette, so drawings from different projects look alike. Use yours.

## Assign the styles to the materials

1. In *Geometry and Materials › Materials*, click the **load** icon to show the materials, grouped by category. Expand the categories.
2. Click a material, for example **Reinforced concrete**, and click the **style** icon (the shaded sphere) in the toolbar above the list.
3. Choose the **Concrete** style and click **Assign Style**.
4. Repeat for the other nine materials.

The style appears under the list as a row reading *Model · Body · MODEL_VIEW · Concrete*. That's the representation context the style applies to. The number on the right of each material in the list is how many elements use it.

The Viewport updates to show the new colours.

![Screenshot 21-02 · The reference building with styled materials](images/21-02-coloured-model.png){ width="490" }

## Add physical properties

Energy, acoustic and structural calculations need to know more than a material's name. IFC has standard property sets for materials. The two most often asked for:

| Property set | Property | Unit (SI) |
| --- | --- | --- |
| `Pset_MaterialCommon` | **MassDensity** | kg/m³ |
| `Pset_MaterialThermal` | **ThermalConductivity** | W/(m·K) |

1. With a material highlighted in the list, click the **edit** icon (pencil). The **Material Property Sets** panel appears below the list.
2. Choose `Pset_MaterialCommon` in its drop-down and click **+**. Enter **MassDensity** and save.
3. Add `Pset_MaterialThermal` the same way and enter **ThermalConductivity**.

![Screenshot 21-01 · Reinforced concrete: its style and its two material property sets](images/21-01-material-style-and-psets.png){ width="612" }

The reference project uses these typical design values:

| Material | MassDensity (kg/m³) | ThermalConductivity (W/(m·K)) |
| --- | --- | --- |
| Render | 1800 | 0.87 |
| Mineral wool | 30 | 0.035 |
| Calcium silicate masonry | 1800 | 0.99 |
| Gypsum plaster | 1200 | 0.51 |
| Reinforced concrete | 2400 | 2.3 |
| Cement screed | 2000 | 1.4 |
| Ceramic tiles | 2300 | 1.3 |
| EPS insulation | 20 | 0.035 |
| Bituminous membrane | 1100 | 0.23 |
| Gravel | 1700 | 2.0 |

!!! warning "Use real values on real projects"
    These are generic textbook values, chosen to be plausible. Thermal conductivity in particular varies a lot between products and is usually set by national standards and declared values. Take real values from the product's declaration of performance or your national tables.

!!! note "Units"
    The values above are in SI units. The reference project has no mass unit, because [Chapter 7](../part-2-project-setup/07-schemas-units-templates.md) left **Mass Unit** at *None*. If another program misreads the densities, add kilograms in *Project Overview › Geometry › Units*.

## Properties on layers and profiles

Sometimes a property belongs to one *use* of a material, not to the material in general: the thickness tolerance of one particular screed layer, say. Bonsai lets you add property sets to individual layers, profiles and constituents in *Object Materials › Material Set Item Property Sets*. For the reference building, material-level properties are enough.

## Common problems

**The colour changed in Blender but not in other software.**
: You edited the Blender material, not the IFC style. Edit the style in *Styles* (pencil icon), and use **Shade** to change its colour.

**The Material Property Sets panel doesn't appear.**
: Click the material, then its **edit** icon. The panel only appears while you're editing a material.

## Checkpoint

[`21-materials.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/21-materials.ifc): everything from Chapter 20 plus ten surface styles, one per material, and `Pset_MaterialCommon` and `Pset_MaterialThermal` on every material.

## Next

[Chapter 22](22-property-sets.md) adds properties to the elements and types themselves.

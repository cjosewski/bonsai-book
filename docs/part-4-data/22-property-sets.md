# 22. Property sets and templates

--8<-- "tested-on.md"

The reference building now has types, materials and colours, but ask it whether a wall is external or what fire rating it needs and it has no answer. Those facts live in property sets. In this chapter you'll fill in the standard sets on every type, override one value on a single wall, add a custom set for the office's own data, and turn that custom set into a template so it's entered the same way every time.

## Concepts

[Chapter 1](../part-1-foundations/01-bim-and-ifc.md) introduced property sets: named groups of name–value pairs attached to an element. Three ideas matter when you start writing them yourself.

### Standard and custom sets

| | Standard | Custom |
| --- | --- | --- |
| Name starts with | `Pset_` (properties) or `Qto_` (quantities) | Anything else, for example `KMU_Handover` |
| Defined by | buildingSMART, as part of IFC | You, your office or your client |
| Bonsai knows the properties | Yes: it offers the right fields with the right data types | Only if you give it a template |

Always look for a standard property first. A receiving program knows to look for `Pset_WallCommon.FireRating`. Your own `KMU_Handover.FireRating` is invisible to it.

### Type properties and occurrence properties

A property set can belong to a type or to a single occurrence.

- **On the type**, it applies to every occurrence of that type. You enter it once and all twelve EW-340 walls have it.
- **On the occurrence**, it applies to that element only.

If both carry a set with the same name, the occurrence wins, property by property. A wall can inherit four properties from its type and override the fifth.

Put shared facts on types. Use occurrences for what's genuinely different about one element.

### Templates

A property set template (`IfcPropertySetTemplate`) describes a set: its name, the classes it applies to, and each property's name, description and data type. Bonsai ships templates for every standard `Pset_` and `Qto_` set. That's why choosing `Pset_WallCommon` gives you a tick box for **IsExternal** and a text box for **FireRating**. For a custom set you can write your own template, and Bonsai treats it just like a standard one.

## Add a standard set to a type

If you're starting here, open [`21-materials.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/21-materials.ifc).

1. Select any external wall and click **Select Type** in its **Type** sub-panel. The Properties editor now shows `IfcWallType/EW-340`.
2. Scroll down to **Property Sets**. In the drop-down choose `Pset_WallCommon` and click **+**.
3. The set opens for editing with every property the standard defines. Fill in:

    | Property | Value |
    | --- | --- |
    | **FireRating** | REI 90 |
    | **IsExternal** | ticked |
    | **LoadBearing** | ticked |
    | **Reference** | EW-340 |
    | **ThermalTransmittance** | 0.21 |

4. Click the **tick** at the top of the set to save it.

![Screenshot 22-01 · Pset_WallCommon on the EW-340 type, being edited](images/22-01-pset-on-type.png){ width="610" }

The round button at the right of each property controls whether it has a value. Properties you leave untouched stay empty (null) and aren't written to the file, so the saved set only holds the five you filled in. Leave a property empty rather than guess. An empty value says "not known yet"; a wrong value says something false.

!!! note "FireRating is text"
    IFC doesn't define fire rating codes, so **FireRating** is free text. The reference project uses the European classification (REI 90 means 90 minutes of load-bearing capacity, integrity and insulation). Use whatever your local code uses, and write it the same way every time.

### Check an occurrence

Select one of the external walls. In its **Property Sets** sub-panel, `Pset_WallCommon` appears under **Inherited Type Properties**. Its **cross** is disabled: the set belongs to the type, so you can't remove it from one wall. To change it, change the type.

![Screenshot 22-02 · A wall occurrence: its own sets, then the set inherited from EW-340](images/22-02-inherited-pset.png){ width="610" }

The sets above it, under **Occurrence Properties**, belong to the wall. `BBIM_Boolean` and `EPset_Parametric` are Bonsai's own bookkeeping, recording the wall's openings and how its geometry is generated. Leave them alone.

## Fill in the other types

Repeat for the other types. The reference project uses these values:

| Type | Property set | Values |
| --- | --- | --- |
| SL-220 | `Pset_SlabCommon` | Reference SL-220, LoadBearing ticked, IsExternal unticked, FireRating REI 90 |
| CO-300 | `Pset_ColumnCommon` | Reference CO-300, LoadBearing ticked, IsExternal unticked, FireRating R 90 |
| BE-300x500 | `Pset_BeamCommon` | Reference BE-300x500, LoadBearing ticked, IsExternal unticked, FireRating R 90 |
| D01 | `Pset_DoorCommon` | Reference D01, IsExternal ticked, FireRating EI 30, ThermalTransmittance 1.3 |
| W01, W02 | `Pset_WindowCommon` | Reference (W01 or W02), IsExternal ticked, ThermalTransmittance 1.1 |

The stair and railing types already have `Pset_StairFlightCommon` and `Pset_RailingCommon`, which Bonsai's tools created with them. Look at what they hold before adding values.

!!! tip "Units"
    **ThermalTransmittance** is the U-value, in W/(m²·K) in an SI project. Bonsai shows the number only. The unit comes from the project's units ([Chapter 7](../part-2-project-setup/07-schemas-units-templates.md)), so a receiving program reads it correctly.

## Override a value on one occurrence

Say the fire engineer asks for REI 120 on one external wall, the one nearest the neighbouring building, instead of the type's REI 90. For this exercise the reference project uses `EW-340.003`.

1. Select that wall. In its **Property Sets** sub-panel, choose `Pset_WallCommon` and click **+**.
2. Fill in **FireRating** only: REI 120. Leave everything else empty.
3. Save.

The wall now shows `Pset_WallCommon` twice: its own copy under **Occurrence Properties**, with one value, and the type's under **Inherited Type Properties**, with five. Any program reading the wall gets REI 120 for **FireRating** and the type's values for the rest.

![Screenshot 22-03 · EW-340.003 overrides FireRating and keeps the type's other values](images/22-03-occurrence-override.png){ width="610" }

!!! warning "Only fill in what's different"
    If you fill in all five properties on the occurrence, they'll stay fixed even when someone later updates the type. Copy only the values that genuinely differ.

## Add a custom property set

The office wants handover data that no standard set covers: a cost group, a supplier and a warranty period. That's a custom set.

1. Select `EW-340.003` again. In the **Property Sets** drop-down choose **Custom Pset** and click **+**.
2. An empty set called `My_Data` opens for editing. Rename it `KMU_Handover` in the box in its header.
3. At the bottom of the set are a name box and a value box. Type **CostGroup** and **331**, then click **+** to add the property. Add **Supplier** with **TBC** and **Warranty** with **5** the same way.
4. Save.

![Screenshot 22-04 · Building KMU_Handover by hand: two properties added, Warranty about to be](images/22-04-custom-pset.png){ width="610" }

Bonsai guesses each property's data type from what you type: whole numbers become integers, decimals become real numbers, `true` and `false` become booleans, and everything else becomes text. So **Warranty** is saved as an integer, which is reasonable, but so is **CostGroup**, though `331` is a code, not a quantity. The next wall someone does by hand may get `0331` as text, or `WarrantyYears` instead of `Warranty`. A template prevents both.

!!! tip "Name custom sets with a prefix"
    Start custom sets with a prefix that says who owns them, like the office's initials. Never start them with `Pset_`: that prefix is reserved for buildingSMART, and a validator will flag a `Pset_` set it doesn't recognise.

## Turn the custom set into a template

Typing property names by hand on every element invites `Warranty`, `warranty` and `WarrantyYears` in the same model. A template fixes the names and data types once.

1. Open *Project Overview › Project Setup › Property Set Templates*.
2. Click **+** next to the file drop-down to create a template file, and call it `kmu-psets`. Bonsai saves it in your user data folder: the **folder** icon opens it. Files there are available in every project you open on this computer.
3. The new file holds one template, `New_Pset`, already open for editing. Set:
    - **Name**: `KMU_Handover`
    - **Description**: Handover data required by the KMU office
    - **Applicable Entity**: `IfcElement`
4. Under **Property Templates** there's one property, `NewProperty`. Click its **pencil**, set its name, description and measure type, and click its **tick**. Click **+** for each further property:

    | Name | Description | Measure type |
    | --- | --- | --- |
    | CostGroup | DIN 276 cost group | `IfcLabel` |
    | Supplier | Supplier or manufacturer | `IfcLabel` |
    | Warranty | Warranty period in years | `IfcCountMeasure` |

5. Click the **tick** next to the template's name to save it.

**Applicable Entity** decides where the set is offered. `IfcElement` covers walls, slabs, doors and every other physical element, but not spaces or types.

The reference template is in the repository as [`project/templates/kmu-psets.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/templates/kmu-psets.ifc). Copy it into the folder the **folder** icon opens to skip the steps above.

### Use the template

Select another external wall. Its **Property Sets** drop-down now lists `KMU_Handover` alongside the standard sets. Choose it, click **+**, and the set opens with its three properties already there, each with the right kind of field.

![Screenshot 22-05 · KMU_Handover added from the template: named fields, Warranty as a number](images/22-05-pset-from-template.png){ width="610" }

Fill in 331, TBC and 5, and save. **CostGroup** is now text, whatever you type.

Now fix the first wall. Select `EW-340.003`, remove its hand-built `KMU_Handover` with the **cross** in the set's header, and add it again from the template. Every `KMU_Handover` in the model now has the same names and data types, which is what [Chapter 25](25-ids-validation.md) will check automatically.

!!! tip "Save an existing set as a template"
    A set with no template shows a **Save Pset As Template** icon in its header. Once a template file exists, that's a quicker way to start: it copies the set's properties into the file, and you only have to correct the data types.

## Other ways to fill in properties

- **Copy to selected.** While editing a set, the **copy** icon at the right of a property copies that property's value to every other selected element. Select several walls, make the active one editable, and click it.
- **Shared sets.** When one set is reused by several elements, a number appears in its header. Click it to give the active element its own copy before you edit it.
- **Bulk editing.** For more than a handful of elements, use the **Bulk Property Editor**, covered in [Chapter 24](24-bulk-editing.md).

## Quantity sets

`Qto_` sets work the same way, but you'll rarely type into them. They hold measured quantities, such as a wall's length, side area and volume, and [Chapter 18](../part-3-building-elements/18-spaces-and-zones.md) showed how **Perform Quantity Take-off** fills them from the geometry. Re-run it after geometry changes, because quantities don't update themselves.

## Common problems

**The property set I want isn't in the drop-down.**
: Bonsai only lists the standard sets whose applicable classes include the selected element. `Pset_WallCommon` won't appear for a slab. Check you've selected the right element, or the type rather than the occurrence.

**My custom template doesn't appear.**
: Check that the template was saved and that its **Applicable Entity** covers the selected element. `IfcElement` covers occurrences, not types; to offer a set on types as well, use a type class such as `IfcWallType`.

**I edited a value but it reverted.**
: Edits only reach the file when you click the **tick**. Clicking the **cross** throws them away.

**An inherited set can't be removed from a wall.**
: That's by design: it belongs to the type. Click **Select Type** and edit or remove it there, or add the same set to the wall to override individual values.

## Checkpoint

[`22-psets.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/22-psets.ifc): everything from Chapter 21 plus standard property sets on every wall, slab, column, beam, door and window type; the REI 120 override on `EW-340.003`; and and `KMU_Handover`, from the template, on two walls. The template file is [`project/templates/kmu-psets.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/templates/kmu-psets.ifc).

## Next

[Chapter 23](23-classification-and-bsdd.md) adds classification codes, and shows how the buildingSMART Data Dictionary can supply property definitions for you.

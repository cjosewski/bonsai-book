# 24. Editing data in bulk

--8<-- "tested-on.md"

So far you've filled in data one element or one type at a time. That's fine for twelve walls, and hopeless for a real building with twelve hundred. In this chapter you'll learn the three tools that work on many elements at once: **Search** to select elements by what they are and what they hold, **Colour By Property** to see the data at a glance, and the **Bulk Property Editor** to change many elements in one go.

## Concepts

### Selector queries

Behind Bonsai's search is a small text language from IfcOpenShell, the *selector syntax*. A query is a list of filters separated by commas. The first is usually a class; each one after it narrows the result:

```text
IfcWall, Pset_WallCommon.FireRating="REI 120"
```

reads as "walls, whose `Pset_WallCommon.FireRating` is `REI 120`". You don't have to type queries: the Search panel builds them for you. But reading them helps, and the same syntax turns up again in Colour By Property and in drawings later in the book.

### Bulk editing writes to occurrences

The Bulk Property Editor changes every *selected element*. Types are hidden in the Viewport, so they're never part of a Viewport selection. That means bulk edits land on occurrences, and an occurrence value overrides its type ([Chapter 22](22-property-sets.md#override-a-value-on-one-occurrence)). Keep that in mind before you bulk-edit a standard set that's already on the type.

## Search for elements

If you're starting here, open [`23-classification.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/23-classification.ifc).

Find the one wall with REI 120:

1. Open *Project Overview › Grouping and Filtering › Search* and click **Add Search Group**.
2. The group's drop-down reads **Class**. Click **Add Filter**, and type `IfcWall` in the new row.
3. Change the drop-down to **Property** and click **Add Filter** again. In the new row enter `Pset_WallCommon`, `FireRating`, *equal to* and `REI 120`. The **magnifying glass** next to each box suggests values found in the model.
4. Click **Search**.

![Screenshot 24-01 · A search group: walls whose FireRating is REI 120](images/24-01-search.png){ width="610" }

One wall, `EW-340.003`, is selected. Search *adds* to the current selection, so deselect everything first (++alt+a++ in the Viewport) when you want only the results.

The **funnel** icon next to **Add Search Group** shows the query the group builds, in selector syntax, and lets you edit it as text. Each extra search group is an alternative: elements matching *any* group are selected.

### Selector syntax

These queries were all tested on the reference building. The number is how many elements each finds.

| Query | Finds | Count |
| --- | --- | --- |
| `IfcWall` | All walls | 12 |
| `IfcWindow + IfcDoor` | Windows and doors (`+` means "or") | 9 |
| `IfcElement, !IfcWall` | Every element except walls (`!` means "not") | 34 |
| `IfcElement, type="EW-340"` | Occurrences of a type | 12 |
| `IfcElement, material="Reinforced concrete"` | Elements using a material, directly or in a set | 7 |
| `IfcElement, classification="EF_25_10"` | Elements with a classification code, including through their type | 12 |
| `IfcElement, location="Level 1"` | Elements contained in a storey | 15 |
| `IfcWall, Pset_WallCommon.IsExternal=TRUE` | Walls with a property value, including inherited ones | 12 |
| `IfcElement, Pset_WallCommon.FireRating=/REI.*/` | Values matching a pattern (a regular expression between slashes) | 12 |
| `IfcElement, KMU_Handover.Warranty>=5` | Number comparisons: `>`, `>=`, `<`, `<=` | 2 |
| `IfcWall, KMU_Handover.CostGroup!=NULL` | Elements where a property has a value | 2 |

!!! warning "NULL also matches missing sets"
    `IfcElement, Pset_WallCommon.FireRating=NULL` finds 34 elements, not zero: every element *without* `Pset_WallCommon`, such as slabs and windows, counts as having no value. Start a NULL query with the class you mean.

### Save a search

The **export** icon at the top of the panel saves the current search as an IFC group, with the query stored in the group's description. Saved searches travel with the model, so a colleague can run the same check.

## Colour the model by a property

A query tells you *which* elements match; colour shows you the whole picture at once.

1. Select any wall, so Bonsai can suggest keys from its data.
2. Open *Grouping and Filtering › Colour By Property*.
3. In **Colour By**, choose `/.*Common/."FireRating"`. That key reads **FireRating** from whichever `…Common` set an element has, so walls, slabs, columns, beams and doors are compared in one go.
4. Leave **Palette** at *Default (Qualitative)* and click **Colour by Property**.

![Screenshot 24-02 · The colour scheme: five values and how many elements have each](images/24-02-colour-by-property.png){ width="610" }

The list shows each value with its element count and colour. You can change a colour by clicking its swatch. The **arrow** icon above the list selects every element with the highlighted value.

![Screenshot 24-03 · The reference building coloured by fire rating: the REI 120 wall stands out on the ground floor](images/24-03-colour-by-fire-rating.png){ width="550" }

**None (22)** is worth a look. It covers elements with no fire rating at all: windows, coverings, the railing, the stair and the furniture. Some of those may need one. Colour checks like this are the quickest way to find gaps.

Click **Reset Colours** when you're done. Colouring only changes how Blender draws the objects; nothing is written to the IFC.

!!! tip "Numbers get gradients"
    For numeric keys, such as a quantity, switch **Palette** to a sequential one, like *Rocket*. Bonsai colours from the lowest value to the highest, and you can fix the range with **Min Value** and **Max Value**.

## Edit properties in bulk

Every external wall should carry the office's handover data. Two walls already have `KMU_Handover` from [Chapter 22](22-property-sets.md); the other ten don't.

1. Select all twelve external walls. A search for `IfcWall` with `Pset_WallCommon` `IsExternal` *equal to* `True` does it.
2. In *Object Information*, scroll to the bottom and open *Misc › Bulk Property Editor › Bulk Add / Edit Custom Properties*.
3. Click **Add Property to Edit**. Fill in the row: property set `KMU_Handover`, property `CostGroup`, value `331`.
4. Set the measure type, the fourth box, to `IfcLabel`. Leave the last box at *IfcPropertySingleValue*.
5. Add a second row for `Supplier`, `Muster Bau GmbH`, `IfcLabel`.
6. Click **Apply Changes**.

![Screenshot 24-04 · Two properties ready to apply to the twelve selected walls](images/24-04-bulk-edit.png){ width="610" }

Bonsai reports *12 elements changed*. Where a wall already had `KMU_Handover`, the two properties are updated and its other properties, such as **Warranty**, are kept. Where it didn't, the set is created.

!!! warning "Set the measure type every time"
    A new row's measure type defaults to the first in the alphabetical list, `IfcAbsorbedDoseMeasure`, a radiation dose. The bulk editor doesn't use your property set templates to choose it, so check it on every row before you click **Apply Changes**.

!!! warning "Don't bulk-edit type data on occurrences"
    If you use the bulk editor to set `Pset_WallCommon.FireRating` on twelve walls, you create twelve occurrence overrides. They'll silently keep the old value when someone later changes the type. Change type data on the type.

The other two sub-panels work the same way: **Bulk Rename Properties** renames a property in a set across the selection, and **Bulk Remove Psets** removes a whole set from it.

## Select Similar

For a quick selection without building a search, select one element and open *Grouping and Filtering › Select Similar*. Choose a key, such as one of its attributes (its **Name**, say) or any property it has, and click the **arrow** to select everything that shares that value.

## Common problems

**The search finds elements but selects fewer.**
: Search only selects what can be selected in the Viewport. Hidden elements, such as spaces and types, are found but not selected. The report at the bottom of the window says how many of each.

**Colour By offers no property keys.**
: The keys come from the active element. Select an element that has the property you want and look again, or choose **Custom Query** and type the key yourself.

**Bulk-edited values have the wrong data type.**
: Check the measure type on each row (see the warning above). To fix it, remove the set with **Bulk Remove Psets** and apply again.

## Checkpoint

[`24-bulk.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/24-bulk.ifc): everything from Chapter 23 plus `KMU_Handover` with **CostGroup** and **Supplier** on all twelve external walls.

## Next

You've been checking data by eye: a colour here, a search there. [Chapter 25](25-ids-validation.md) writes the checks down as an IDS file and runs them automatically.

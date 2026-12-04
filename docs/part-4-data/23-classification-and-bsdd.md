# 23. Classification and the bSDD

--8<-- "tested-on.md"

An IFC class tells you what an element *is* in IFC's terms: `IfcWall`, `IfcSpace`. Cost planners, facility managers and clients usually sort the same things by their own system: a cost group, a work section, a room-use code. That's classification. In this chapter you'll classify every type in the reference building with Uniclass, which ships with Bonsai, and the three spaces with the German DIN 277 room-use codes, taken live from the buildingSMART Data Dictionary.

## Concepts

### Classification systems and references

A **classification system** (`IfcClassification`) is a published table of codes: Uniclass, OmniClass, MasterFormat, NL-SfB, DIN 276 and many more. It's recorded once in the project, with its name, edition and publisher.

A **classification reference** (`IfcClassificationReference`) is one code from that system, such as `EF_25_10 Walls`, linked to the elements it applies to. One reference can be used by any number of elements, and an element can carry references from several systems at once.

| | Classification system | Classification reference |
| --- | --- | --- |
| IFC entity | `IfcClassification` | `IfcClassificationReference` |
| Example | Uniclass, July 2023 | `EF_25_10` Walls |
| Stored | Once per project | Once per code used, linked to elements |

As with property sets, a reference on a type applies to all its occurrences.

### Which system?

Use whatever your client or national standard asks for. Projects often need more than one: one system for elements, another for rooms. The reference building uses two:

- **Uniclass** for elements and spaces. It's a UK system, but it's free, in English, covers everything from rooms to products, and a copy is bundled with Bonsai, which makes it a good one to learn on.
- **DIN 277-2** room-use codes for spaces, because the building is in Germany and German area calculations sort rooms by those codes.

### The bSDD

The **buildingSMART Data Dictionary** (bSDD) is an online service where standards bodies, manufacturers and others publish classification systems and property definitions, each with a permanent web address (URI). Bonsai can search it directly. A reference taken from the bSDD carries its URI, so any program can look up exactly what the code means.

## Add Uniclass to the project

If you're starting here, open [`22-psets.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/22-psets.ifc).

1. Open *Project Overview › Project Setup › Classifications*. Leave **Source** at *IFC File*.
2. Click the **import** icon and, in the file browser, go to Bonsai's classification folder, which holds over thirty systems. Choose **`Uniclass July 2023.ifc`**.

    The folder is inside Bonsai's installation. On Windows with a standard install it's `%APPDATA%\Blender Foundation\Blender\5.2\extensions\.local\lib\python3.13\site-packages\bonsai\bim\data\classifications`. On any system, you can ask Blender: open a **Python Console** editor and enter `import bonsai; print(bonsai.__path__[0])`. The classification folder is `bim/data/classifications` inside the folder it prints.
3. The drop-down now reads *Uniclass*. Click **+** to add it to the project.

![Screenshot 23-01 · Uniclass loaded from the library and added to the project](images/23-01-classifications-panel.png){ width="610" }

The row below, *Uniclass*, is the classification now in your model. Its **pencil** shows what was copied: the publisher, the edition (July 2023) and a web address.

!!! note "Library and project"
    The file you loaded is a *library*: Bonsai reads codes from it but doesn't copy it into your model. Only the system's name and the codes you actually use are added. Uniclass has about 18,000 codes; the reference building uses ten.

## Classify the wall type

1. Select an external wall and click **Select Type**.
2. At the bottom of *Object Information*, open **Classification References**. It shows *Active Classification Library: Uniclass*. Click its **pencil** to browse the library.
3. The list shows Uniclass's tables. Click the **triangle** next to a code to go one level down, and the **back** icon above the list to go up. Go to **EF** (Elements / Functions), then **EF_25** (Wall and barrier elements).
4. Click **EF_25_10 Walls** to highlight it, and click **+** above the list.

![Screenshot 23-02 · Browsing Uniclass: EF_25_10 Walls highlighted on the EW-340 type](images/23-02-reference-browser.png){ width="610" }

The reference appears below the list: *Uniclass · EF_25_10 · Walls*. Close the browser with the **cross** next to **+**.

Now select any wall. It shows the same reference, inherited from its type.

![Screenshot 23-03 · A wall occurrence with EF_25_10, inherited from EW-340](images/23-03-inherited-reference.png){ width="610" }

!!! tip "Classify several at once"
    **+** adds the reference to every selected element, not just the active one. Select all the windows in the Viewport and you classify them in one click. Types are hidden in the Viewport, though, so classify those one at a time.

## Classify the other types and the spaces

Classify the remaining types the same way:

| Type | Uniclass code | Name |
| --- | --- | --- |
| SL-220 | `EF_30_20` | Floors |
| CO-300, BE-300x500 | `EF_20_10_30` | Framed structures |
| D01 | `EF_25_30_25` | Doors |
| W01, W02 | `EF_25_30_97` | Windows |
| ST01 | `EF_35_10_40` | Internal stairs |
| RL01 | `EF_25_55` | Barriers |
| FL-80 | `EF_30_20` | Floors |
| RF-260 | `EF_30_10_30` | Flat roofs |

The three spaces have their own table, **SL** (Spaces / Locations). Classify the spaces themselves rather than their type, because the shop and the offices are used differently:

| Space | Uniclass code | Name |
| --- | --- | --- |
| 0.01 Shop | `SL_20_50` | Commercial spaces |
| 1.01, 2.01 Office | `SL_20_15_59` | Offices |

Spaces are hidden, so turn them on first, as in [Chapter 18](../part-3-building-elements/18-spaces-and-zones.md).

!!! note "Choosing a level"
    Classify as precisely as you honestly can, but no more. `EF_20_10_30` *Framed structures* says more than `EF_20` *Structural elements*. For the shop, though, none of Uniclass's detailed retail codes fits a small shop unit, so the reference project stops at `SL_20_50`.

## Add codes from the bSDD

Next, the German room-use codes. They're not in Bonsai's library folder, but they're published in the bSDD by CAFM Ring as *Raumnutzungsarten nach DIN 277-2*.

### Choose the dictionary

1. Open *Project Overview › Project Setup › buildingSMART Data Dictionary* and click **Load bSDD Dictionaries**. Bonsai downloads the list of published dictionaries. You need an internet connection.
2. In the list, tick **Raumnutzungsarten nach DIN 277-2** (the newest version). Ticked dictionaries are the ones Bonsai searches.

### Search and add

1. Select space **1.01**. In its **Classification References**, set **Source** to *Raumnutzungsarten nach DIN 2…*, the dictionary you ticked.
2. Click the **filter** icon to turn it *off*. When it's on, Bonsai only shows codes the dictionary links to the selected element's IFC class, and this dictionary doesn't link its codes to `IfcSpace`.
3. Type `Büro` (office) in the search box and click the **magnifying glass**.
4. Highlight **2.1 Büroräume** (offices) and click **Add Classification Reference**.

![Screenshot 23-04 · Searching DIN 277-2 in the bSDD from space 1.01](images/23-04-bsdd-search.png){ width="610" }

Do the same for **2.01** (`2.1` Büroräume) and **0.01**, searching `Verkauf` for **4.5 Verkaufsräume** (sales rooms).

The first time you add a code, Bonsai also adds the dictionary to the project as a second classification system. Each reference keeps its bSDD URI in its **Location**: the **globe** icon next to a reference opens its definition in your browser.

!!! tip "Search terms are in the dictionary's language"
    The bSDD searches names as published. This dictionary is in German, so `Büro` finds offices and `office` finds nothing. Type the umlaut: `Buero` finds nothing either.

## Common problems

**The Classification References panel says *No Active Classification Library*.**
: The library isn't loaded in this Blender session. Click the **import** icon there and load the same file again. Bonsai doesn't remember the library between sessions; the references already in your model are safe.

**A bSDD search finds nothing.**
: Check the **filter** icon (try it off), the spelling and language of your search term, and that the dictionary is ticked in the bSDD panel. If the panel's list is empty, Bonsai couldn't reach the bSDD.

**I classified a type, but a schedule says the occurrences aren't classified.**
: Some programs only read references on the element itself and ignore the type's. IFC says type references apply to occurrences, and Bonsai and IfcTester read them that way. If a recipient's software doesn't, ask them to fix it before you duplicate the references onto every occurrence.

## Checkpoint

[`23-classification.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/23-classification.ifc): everything from Chapter 22 plus Uniclass references on every type and space, and DIN 277-2 references from the bSDD on the three spaces.

## Next

You've now filled in a lot of data one element at a time. [Chapter 24](24-bulk-editing.md) shows how to find, check and change data across the whole model at once.

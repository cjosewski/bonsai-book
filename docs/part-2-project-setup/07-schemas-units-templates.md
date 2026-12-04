# 7. Schemas, units and templates

--8<-- "tested-on.md"

In [Chapter 6](../part-1-foundations/06-first-project.md) you took the quick route: one click, a metric project, done. This chapter takes the deliberate route for the reference building. You'll choose the schema and units in the New Project Wizard, fill in who wrote the file, and give the project a proper name.

## Choosing a schema

The schema is the version of IFC the file follows. It decides which classes and attributes exist, so it limits what the model can say. Bonsai offers three:

| Schema | Use it for |
| --- | --- |
| **IFC4** | Buildings. This is the default and the one this book uses. Current software reads it well, and it supports georeferencing, the newer element classes and a cleaner geometry model. |
| **IFC2X3** | Only when someone downstream can't read anything newer. It's older and smaller: for example, it can only store a map location through a property-set workaround (see [Chapter 10](10-georeferencing.md#georeferencing-in-ifc2x3)). |
| **IFC4X3** | Infrastructure: roads, railways, bridges, ports, and alignments. It's IFC4 extended for civil works. The wizard lists it as **IFC4X3**; the file says `IFC4X3_ADD2`. |

!!! note "Why the schema is hard to change later"
    A schema isn't a file format setting like a PDF version. Classes and attributes differ between schemas, so converting a model means mapping one set onto another, and anything without a match is lost or approximated. IfcOpenShell can migrate files between schemas (see Part 8), but treat it as a repair, not a workflow. Pick the schema at the start.

If you're unsure, choose IFC4. Ask the people receiving your model before you choose anything else, and write their answer into the project's BIM execution plan if it has one.

## Units

IFC stores a unit for each kind of quantity: length, area, volume, and so on. Every number in the file is read in those units, so a wall 3.5 long is 3.5 m in a metric file and 3.5 ft in an imperial one.

The reference building uses metres for length, square metres for area and cubic metres for volume. Many architects model in millimetres instead. Both are fine. What matters is that you choose once, before you model, and that you tell your collaborators.

This edition doesn't test changing units after modelling has started. Set them now.

## Create the project with the wizard

1. Close Blender and start it again, so nothing from an earlier file is loaded.
2. Choose **File › New IFC Project › New Project Wizard**.
3. Open *Properties › Project Overview*. The **New Project Wizard** panel is at the top.
4. Set the fields as in the screenshot:
    - **IFC Schema**: IFC4
    - **Unit System**: Metric
    - **Length Unit**: Meters
    - **Area Unit**: Square Metre
    - **Volume Unit**: Cubic Metre
    - **Mass Unit** and **Time Unit**: None
    - **Template**: Blank Project
5. Click **Create Project**.

![Screenshot 07-01 · The New Project Wizard set up for the reference building](images/07-01-new-project-wizard.png){ width="612" }

Bonsai creates the same starting structure you saw in Chapter 6: a project, a site, a building and one storey, called *My Project*, *My Site*, *My Building* and *My Storey*. You'll rename them in [Chapter 8](08-spatial-structure.md).

### Blank project or template?

The **Template** list has two entries for each schema: **Blank Project** and a demo template (**IFC4 Demo Template** for IFC4). The demo template starts the project with ready-made element types and materials, which is handy for experimenting.

For real work, start blank and bring in exactly the types you want from a library ([Chapter 11](11-libraries.md)). Types you didn't choose tend to end up in models and schedules by accident.

## Fill in the file header

Every IFC file starts with a header that records who made it, with which software, and for what purpose. Bonsai fills in the software. You fill in the people.

1. In *Project Overview › Project Info*, click the **edit** icon (pencil) on the right of the first row.
2. Fill in the fields:
    - **MVD**: leave as *DesignTransferView*. (The model view definition says which subset of IFC the file is meant to satisfy. Design Transfer View is the usual choice for IFC4 design models.)
    - **Author** and **Author Email**: you.
    - **Organisation** and **Organisation Email**: your practice.
    - **Authoriser**: the person who signs off the file. On a small project that's often you again.
3. Click the **tick** to save.

![Screenshot 07-02 · Editing the file header in Project Info](images/07-02-editing-the-file-header.png){ width="612" }

The screenshot uses placeholder names. Use real ones: when a model comes back to you months later with a question in it, the header is how people find you.

## Name the project

The project's default name, *My Project*, will appear in every file you export and every viewer that opens the model. Change it now.

1. In the Outliner, click **IfcProject/My Project**.
2. Open *Properties › Object Information*. The **Object** panel shows `IfcProject`.
3. In **Object Attributes**, click the **edit** icon (pencil).
4. Set:
    - **Name**: `KMU`. A short code works best here, because many tools show only this field.
    - **LongName**: `Karlsruhe mixed-use building`.
    - **Phase**: `Design`.
5. Click **Save Attributes**.

![Screenshot 07-03 · Naming the project in Object Attributes](images/07-03-naming-the-project.png){ width="612" }

The circle beside each attribute shows whether it has a value. A filled circle means it's set. A highlighted, empty circle means it's empty (*null* in IFC terms). Clicking the circle switches between the two.

## Save the file

Choose **File › Save IFC Project** (++ctrl+s++) and save as `07-project-setup.ifc`.

!!! tip "Look inside"
    IFC is a text file. Open `07-project-setup.ifc` in any text editor. Near the top you'll find your names in the `FILE_NAME` line, and further down an `IFCPROJECT` line with `'KMU'` and `'Karlsruhe mixed-use building'`. It's worth doing once, so the file stops being a black box.

## Common problems

**The New Project Wizard panel isn't there.**
: It only shows when no IFC project is loaded. If you already created or opened a project in this session, restart Blender and choose **New Project Wizard** again.

**Project Info has no edit icon.**
: You're still in the wizard; click **Create Project** first.

**The project name didn't change in the Outliner.**
: Click **Save Attributes**. Until you do, edits in the attribute fields aren't written to the IFC.

## Checkpoint

[`07-project-setup.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/07-project-setup.ifc): IFC4, metric units, file header filled in, project named *KMU*. The storey is still the default *My Storey*.

## Next

[Chapter 8](08-spatial-structure.md) builds the spatial structure: the site, the building and four storeys.

# Glossary

Aggregate
:   An element made of other elements, such as a stair made of flights and landings, or a curtain wall made of panels and mullions.

Attribute
:   One of the small, fixed set of fields that IFC defines for every element of a class, such as `GlobalId`, `Name`, `Description`, `Tag` and `PredefinedType`.

BCF
:   BIM Collaboration Format. An open format for issues (comments, viewpoints, screenshots) attached to elements in a model.

bSDD
:   The buildingSMART Data Dictionary, an online service of classification systems and property definitions.

Class
:   The IFC category of an element, such as `IfcWall` or `IfcDoor`. Defined by the IFC standard. It decides which data and relationships the element can have.

Context
:   What a representation is for, such as 3D *Body*, 2D *Plan* or *Axis*.

Federation
:   Viewing several separate IFC models together without combining them into one file.

GlobalId
:   A unique identifier that stays with an element for its whole life.

IDS
:   Information Delivery Specification. A machine-readable list of the data a model must contain, used to check models automatically.

IFC
:   Industry Foundation Classes. The open international standard (ISO 16739) for BIM data.

IfcOpenShell
:   The open-source software library that Bonsai is built on. It reads, writes and edits IFC.

Native IFC
:   Working with IFC as the model's own format, not as an export. Bonsai is a native IFC tool.

Occurrence
:   An individual element in the model, as opposed to its type.

Predefined type
:   An optional second level of classification under a class, such as `ROOF` for an `IfcSlab`.

Property set (Pset)
:   A named group of properties attached to an element or type. Standard sets start with `Pset_`.

Proxy
:   `IfcBuildingElementProxy`, the class used when no proper class was chosen. Many proxies usually mean a poor-quality model.

Quantity set (Qto)
:   A named group of measurements, such as length, area and volume. Standard sets start with `Qto_`.

Representation
:   One geometry of an element, in a given context. An element can have none, one or several.

Schema
:   The version of IFC a file uses: IFC2X3, IFC4 or IFC4X3.

Spatial container
:   The one place an element primarily belongs, usually a storey or space.

Spatial structure
:   The hierarchy of places in a model: project, site, building, storey, space.

Type
:   A construction type (wall type, door type) that occurrences share. Properties, materials and sometimes geometry defined on a type apply to every occurrence.

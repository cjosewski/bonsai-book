# v2 candidates

Material that would make the book better but doesn't fit v1's scope. v1 stays tight. When v1 is complete, this list becomes the starting outline for v2. See the edition notes in `docs/about/edition.md`.

Add an entry whenever you cut something, or catch yourself wanting to expand a section. Note the chapter it came from.

## Part 2 · Project setup

- **Ch 7:** Changing units and schema on an existing project, tested end to end (IFC2X3 → IFC4 migration with ifcpatch, unit conversion).
- **Ch 8:** Multiple buildings on one site, `IfcExternalSpatialElement`, and spaces as spatial containers. Reorganising a received model's spatial tree.
- **Ch 9:** Renaming grid axis tags, non-orthogonal and radial grids, grids that span several storeys, snapping to grid intersections.
- **Ch 10:** A real survey-based georeferencing exercise with a rotated grid, true north for sun studies, the georeferencing calculator, Blender coordinate offsets for models received in map coordinates.
- **Ch 11:** Building and versioning an office library: declaring elements into `IfcProjectLibrary`, sharing libraries across projects, library-driven property sets.

## Part 3 · Building elements

- **Ch 12:** Interior wall types and partitions; curtain walls; sloped and clipped wall tops; walls extended to the underside of slabs and roofs; wall naming and numbering conventions; the BBIM custom offset property set; the in-viewport parametric edit mode; layer-based quantities.

# Part 2 · Project setup

Part 2 sets up the reference project properly before any walls go in. You'll choose the schema and units, build a clean spatial structure, lay out a structural grid, place the building in real-world coordinates, and bring in the first reusable element types.

None of this is glamorous, and all of it is hard to fix later. A storey at the wrong elevation, a model in the wrong units or a site in the wrong place will follow the project into every drawing, schedule and coordination meeting.

## Chapters

- [7. Schemas, units and templates](07-schemas-units-templates/index.md)
- [8. The spatial structure](08-spatial-structure/index.md)
- [9. Grids and levels](09-grids-and-levels.md)
- [10. Georeferencing](10-georeferencing.md)
- [11. Libraries and reusable types](11-libraries.md)

## The reference building

From here on, the book follows one building from an empty file to coordinated documentation.

| | |
| --- | --- |
| Use | Shops on the ground floor, offices above |
| Footprint | 18 m × 12 m |
| Grid | 01–04 at 6 m centres along X; A–C at 6 m centres along Y |
| Storeys | Ground Floor ±0.000 · Level 1 +4.000 · Level 2 +7.200 · Roof +10.400 |
| Schema and units | IFC4; metres, square metres, cubic metres |
| Location (illustrative) | Karlsruhe, Germany · ETRS89 / UTM zone 32N (EPSG:25832) |

The location and coordinates are made up for teaching. They are not survey data.

### Checkpoints

Each chapter in this part ends by saving a checkpoint. If you want to skip a chapter, download the checkpoint from the chapter before it and open it with **File › Open IFC Project**.

| After chapter | Checkpoint |
| --- | --- |
| 7 | [`07-project-setup.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/07-project-setup.ifc) |
| 8 | [`08-spatial-structure.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/08-spatial-structure.ifc) |
| 9 | [`09-grids.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/09-grids.ifc) |
| 10 | [`10-georeferenced.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/10-georeferenced.ifc) |
| 11 | [`11-libraries.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/11-libraries.ifc) |

## What you need

- Bonsai installed and working ([Chapter 2](../part-1-foundations/02-installation/index.md)).
- Comfort with the Properties editor and the Project Overview tab ([Chapter 3](../part-1-foundations/03-interface/index.md)).
- About two hours for the whole part.

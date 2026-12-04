# v2 candidates

Material that would make the book better but doesn't fit v1's scope. v1 stays tight. When v1 is complete, this list becomes the starting outline for v2. See the edition notes in `docs/about/edition.md`.

The plan for v2, which draws on this list, is in [`V2-PLAN.md`](V2-PLAN.md).

Add an entry whenever you cut something, or catch yourself wanting to expand a section. Note the chapter it came from.

## Part 2 · Project setup

- **Ch 7:** Changing units and schema on an existing project, tested end to end (IFC2X3 → IFC4 migration with ifcpatch, unit conversion).
- **Ch 8:** Multiple buildings on one site, `IfcExternalSpatialElement`, and spaces as spatial containers. Reorganising a received model's spatial tree.
- **Ch 9:** Renaming grid axis tags, non-orthogonal and radial grids, grids that span several storeys, snapping to grid intersections.
- **Ch 10:** A real survey-based georeferencing exercise with a rotated grid, true north for sun studies, the georeferencing calculator, Blender coordinate offsets for models received in map coordinates.
- **Ch 11:** Building and versioning an office library: declaring elements into `IfcProjectLibrary`, sharing libraries across projects, library-driven property sets.

## Part 3 · Building elements

- **Ch 12:** Interior wall types and partitions; curtain walls; sloped and clipped wall tops; walls extended to the underside of slabs and roofs; wall naming and numbering conventions; the BBIM custom offset property set; the in-viewport parametric edit mode; layer-based quantities.
- **Ch 13:** Pitched, hipped and gable roofs with the roof tool; slabs stopping at the structure with continuous insulation past the slab edge; slab edge details and the custom slab reference offset; sloped slabs and ramps; lightened slabs and their quantities.
- **Ch 14:** Steel frames from the steel libraries, with Butt and Mitre connections; beams modelled as downstands only; structural analysis models (Part 6); precise placement by typed coordinates instead of snapping; arrays of columns along a grid.
- **Ch 15:** Doors and windows on all facades; internal doors; precise placement by typed coordinates; openings without fillings (service penetrations); window sills and lintels; door and window schedules (Part 5); custom (non-parametric) door and window types from meshes.
- **Ch 16:** Stairs with landings aggregated into `IfcStair`; the Level 1 to Level 2 stair; handrails along the flight with the wall-mounted handrail type; ramps; code-compliance checking with IfcTester (Part 7).
- **Ch 17:** Ceilings and ceiling grids; external cladding as coverings; skirting and wall tiling; flat-roof falls, upstands and outlets; coverings driven by space boundaries; finishes schedules.
- **Ch 18:** Subdividing floors into rooms with partitions; space heights to soffit and accurate volumes; space boundaries for energy analysis; fire compartments and other zone types; area measurement standards (gross, net, usable) and their differences between countries.
- **Ch 19:** Furniture layouts from the furniture library; equipment with ports (Part 6); custom extruded profiles from sketches; representation choices and file size; converting proxies from other software into proper classes.

## Part 4 · Data

- **Ch 20:** Custom occurrence naming functions; type geometry with representation maps; converting untyped elements into typed ones in bulk; type libraries with property sets.
- **Ch 21:** Constituent sets for windows and doors; textures and render styles; material property sets for acoustics and fire; material layer property sets; external styles from Blender materials.
- **Ch 22:** Property sets on the project, site and storeys; enumerated, bounded, list and table properties; project-level template folders shared through version control; complex properties; property sets on material set items and profiles.
- **Ch 23:** bSDD properties (adding a class's property sets from the bSDD); Uniclass Ss and Pr tables on types; manual classifications for office-specific systems; classifying materials, cost items and zones; DIN 276 cost groups; building a classification library file.
- **Ch 24:** Set operations in search (the chain-filter preference); saved searches as groups and their use in drawings; spreadsheet export and import of properties (IfcCSV) for editing in Excel; colour schemes saved and shared; enumerated properties in bulk; scripted bulk edits with IfcOpenShell.
- **Ch 25:** Writing IDS files in the IfcTester webapp; PartOf and enumeration facets; optional and prohibited cardinality; IDS for clients' EIRs; running IfcTester from the command line and in CI; BCF round-trips of IDS failures; checking IFC2X3 deliveries.

## Part 5 · Documentation

- **Ch 26:** Underlays and shading styles; Freestyle linework; perspective model views; interior elevations; drawing linked models; view templates by duplicating drawings; cut heights for split-level plans; site plans with georeferenced coordinates.
- **Ch 27:** Annotation types (presets) and the Annotation Type Manager; leaders and notes; fill areas and hatches by hand; revision clouds; plan level marks and spot heights; tagging every room and door on all storeys; rotation modes for tags; falls on flat roofs.
- **Ch 28:** Custom hatch patterns in `patterns.svg`; custom markers and symbols; shading styles and underlays; drawing styles per scale (1:50 vs 1:200); demolition and existing/new styling via phase properties; printing and PDF line weight checks.
- **Ch 29:** Building a title block in Inkscape from scratch; revision registers and issue sheets; drawing lists; batch PDF export with Inkscape on all platforms; DWG via the ODA converter; references and images on sheets; sheet sets for tender packages.
- **Ch 30:** Grouped schedules with counts (one row per type); finish schedules from coverings; schedules from XLSX with merged headers; round-tripping edits back into the model with Import to IFC; the Web UI spreadsheet view; schedule styles in `schedule.css`.

## Part 6 · Analysis and management

- **Ch 31:** Writing custom quantity rule sets; layer-by-layer quantities via material layer sets; national measurement standards (DIN 277, NRM, CESMM) mapped to IFC quantities; formwork and side-formwork calculators; quantity checks with IDS; target units for imperial projects.
- **Ch 32:** Schedules of rates and assigning rates to items; cost value formulas and categories; cost items linked to types (*Cost Item Types*); quantity formulas (`Pset.Property * NetVolume`); resources and productivity-based rates; classifying cost items (DIN 276, NRM, Uniformat); PDF and web-browser exports; comparing estimates across design stages; cost item quantities by layer.
- **Ch 33:** Start-to-start and finish-to-finish links with lags; holidays and exception times; resources and resource-driven durations; baselines and comparing programmes; actual dates and progress (ACTUAL schedules); importing real P6 and MSP programmes and mapping their activities to elements; task inputs for demolition and temporary works; task bars in the viewport; colour schemes; rendering the 4D animation to video; work plans holding several schedules; linking tasks to cost items (5D).
- **Ch 34:** Surface members for slabs and walls; the whole building's analytical model; deriving analytical members from physical ones automatically; releases and eccentric connections; load combinations; imposed, wind and snow loads; materials and profiles on analytical members; round-trips with specific analysis software; importing results; drawing members by hand once Edit Mode saves topology edits.
- **Ch 35:** Air terminals and equipment with ports (fans, AHUs, radiators); tees and branches; transitions between sizes; pipe systems with fall; cable carriers and electrical circuits; distribution circuits and subsystems; insulation and lining; flow controls (dampers, valves); sizing data in property sets; MEP types from manufacturers' libraries; connectivity checks with IDS; services coordination zones.
- **Ch 36:** Brickschema: linking the model to a Brick graph of equipment and points; maintenance jobs and resources as COBie Job and Resource; spares; contractor-completed data (serial numbers, installation dates); COBie requirements as IDS; COBie QC tools; merging COBie from several models; asset tagging with barcodes; occurrence naming conventions applied automatically.

## Part 7 · Coordination

- **Ch 37:** A structural engineer's model linked alongside services; linking with manual false origins and project north; models in different coordinate systems; linking IFC from Revit and Archicad exports; link queries (loading only some classes); appending linked elements; moving a link; federating many models in a common environment.
- **Ch 38:** Every IfcPatch recipe with an example; writing your own recipe; patching from the command line and in CI; moving elements of a merged model into one spatial structure; SplitByBuildingStorey; fixing Revit and Archicad exports with the Fix recipes; SetFalseOrigin and ResetAbsoluteCoordinates for large coordinates; MergeDuplicateTypes after merges; reading the validation log.
- **Ch 39:** Smart grouping with scikit-learn installed; clash snapshots; clashing within one model (check all); collision mode for coordination of finishes; clash rules per discipline pair; clashing from the command line in CI; a structural model as a third discipline; clash matrices and reporting dashboards.
- **Ch 40:** BCF 3.0 projects and their extensions file; BCF API servers (OpenCDE) and connecting from Bonsai; labels, related topics, document references and BIM snippets; round trips tested with specific tools; status workflows; clipping planes in viewpoints; IDS failures as BCF topics.
- **Ch 41:** Round trips tested with Revit, Archicad, Tekla, Vectorworks and Allplan, with what each keeps and loses; export settings in each tool for clean IFC; IFC4 Reference View versus Design Transfer View; IFC4X3 for infrastructure; converting proxies to proper classes in bulk; rebuilding imported walls as native Bonsai walls; mapping custom property sets on export; IFC to and from glTF, OBJ and DWG.
- **Ch 42:** A real large model (a hospital or campus) rather than a generated tower; memory use alongside timings; timings on modest hardware and on all three operating systems; loading by storey as a daily workflow; unloading and reloading parts of a model; SplitByBuildingStorey worked through; the IfcOpenShell geometry iterator from Python for batch work; profiling a slow file; drawings from large models.

## Part 8 · Extending Bonsai

- **Ch 43:** Writing geometry from scripts (walls, openings, extrusions) and reloading it in Bonsai; Bonsai's own operators from Python (`bpy.ops.bim.*`) versus the API; making script changes undoable by wrapping them in an operator; the IfcOpenShell geometry iterator for whole models; units and conversions; a test suite for an office's scripts; Jupyter notebooks against IFC files.
- **Ch 44:** A worked example for each recipe group; recipes that write several files or reports; sharing an office recipe folder; recipe arguments with file pickers and drop-downs; testing recipes with pytest; contributing a recipe upstream.
- **Ch 45:** A team workflow with a shared remote and branches per task; reviewing IFC changes in pull requests; IfcDiff reports in CI; resolving real IfcMerge conflicts; tags for issue stages tied to drawing revisions; linked models each in their own repository; Git LFS trade-offs measured.
- **Ch 46:** Textures and UV mapping on IFC styles; interior renders with artificial light from IFC light fixtures; EEVEE for fast previews; animation and walkthroughs along a camera path; renders for each design option; batch rendering of views from the command line; placing people and trees as non-IFC assets.
- **Ch 47:** Scripted chapter steps that rebuild each checkpoint; screenshots generated end to end from a shot list; CI that builds the site, tests the checkpoints and compares screenshots on every pull request; testing against Bonsai daily builds; a contributor's guide to the capture setup.


"""Check every reference-project checkpoint.

Usage:
    python scripts/check_checkpoints.py            # schema validation and expectations
    python scripts/check_checkpoints.py --rules    # also check EXPRESS rules (slower)

For each project/NN-*.ifc file, in chapter order:

1. Opens it with IfcOpenShell and validates it against the schema
   (and, with --rules, the EXPRESS where-rules and functions).
2. Runs the chapter's expectations from EXPECT below: facts the chapter says
   the checkpoint contains. A new Bonsai release that changes behaviour shows
   up here as a failed expectation.

Exits with status 1 if any checkpoint fails, so it can run in CI.

Licence: GPL-3.0-or-later.
"""
import pathlib
import sys

import ifcopenshell
import ifcopenshell.util.element as E
import ifcopenshell.validate

PROJECT = pathlib.Path(__file__).resolve().parent.parent / "project"


def count(model, ifc_class):
    return len(model.by_type(ifc_class))


def pset_on_all(model, ifc_class, pset):
    elements = model.by_type(ifc_class)
    return bool(elements) and all(E.get_pset(e, pset) for e in elements)


# Chapter number -> list of (description, test). Add to these as chapters change.
EXPECT = {
    8: [("three storeys and a roof", lambda m: count(m, "IfcBuildingStorey") == 4)],
    9: [("a grid with seven axes", lambda m: count(m, "IfcGridAxis") == 7)],
    10: [("a map conversion", lambda m: count(m, "IfcMapConversion") == 1)],
    12: [("twelve walls", lambda m: count(m, "IfcWall") == 12)],
    15: [("eight windows and a door", lambda m: count(m, "IfcWindow") == 8 and count(m, "IfcDoor") == 1)],
    18: [("three spaces", lambda m: count(m, "IfcSpace") == 3)],
    20: [("windows typed", lambda m: all(E.get_type(w) for w in m.by_type("IfcWindow")))],
    22: [("Pset_WallCommon on every wall", lambda m: pset_on_all(m, "IfcWall", "Pset_WallCommon"))],
    31: [("base quantities on every wall", lambda m: pset_on_all(m, "IfcWall", "Qto_WallBaseQuantities"))],
    33: [("a work schedule", lambda m: count(m, "IfcWorkSchedule") == 1)],
    34: [("a structural analysis model", lambda m: count(m, "IfcStructuralAnalysisModel") == 1)],
    37: [("no ducts in the architect's model", lambda m: count(m, "IfcDuctSegment") == 0)],
    43: [("KMU_Daylight on every space", lambda m: pset_on_all(m, "IfcSpace", "KMU_Daylight"))],
    46: [
        ("three external styles", lambda m: count(m, "IfcExternallyDefinedSurfaceStyle") == 3),
        ("every window has a material", lambda m: all(E.get_material(w) for w in m.by_type("IfcWindow"))),
    ],
}


# Issues the book knows about, by chapter: (schema issues, schema + rule issues).
# These checkpoints record the model as the chapters leave it, including Bonsai's
# intermediate states. A count that changes, up or down, is reported as a failure.
#   13-16: types created before their materials (an empty layer set; profiles without a profile).
#   16-25: the railing type is USERDEFINED without an ElementType (fixed in Chapter 38).
#   26-37: 25 rule issues, cleaned up in Chapter 38 (linear moment unit fixed separately).
KNOWN = {13: (4, 4), 14: (1, 1), 15: (1, 1), 16: (1, 2)}
KNOWN.update({chapter: (0, 1) for chapter in range(17, 26)})
KNOWN.update({chapter: (0, 25) for chapter in range(26, 38)})


def main():
    rules = "--rules" in sys.argv
    failures = 0
    for path in sorted(PROJECT.glob("[0-9][0-9]-*.ifc")):
        chapter = int(path.name[:2])
        model = ifcopenshell.open(str(path))
        logger = ifcopenshell.validate.json_logger()
        ifcopenshell.validate.validate(model, logger, express_rules=rules)
        issues = len(logger.statements)
        known = KNOWN.get(chapter, (0, 0))[1 if rules else 0]
        problems = [f"{issues} validation issue(s), {known} known"] if issues != known else []
        for description, test in EXPECT.get(chapter, []):
            try:
                ok = test(model)
            except Exception as error:  # an expectation that crashes is a failure too
                ok = False
                description += f" ({error})"
            if not ok:
                problems.append(f"expected {description}")
        status = "FAIL" if problems else ("known" if known else "ok")
        elements = count(model, "IfcElement")
        print(f"{status:5}  {path.name:<28} {model.schema:<5} {elements:>4} elements  {'; '.join(problems)}")
        failures += bool(problems)
    print(f"\n{failures} checkpoint(s) failed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()

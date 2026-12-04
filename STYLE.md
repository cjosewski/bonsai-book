# Style guide

These rules keep a long book written by several people consistent and trustworthy.

## Accuracy

1. **Pin the version.** Every written chapter starts with the "Tested on" banner (`--8<-- "tested-on.md"`). Don't describe behavior from a different version without saying so.
2. **Test every step** on the pinned versions before merging. If you couldn't test something, say so in the text.
3. **Check facts against the source.** That means the Bonsai documentation and add-on source at the pinned tag, the IfcOpenShell docs, the buildingSMART specification, and the Blender Manual. When the official docs contradict themselves or are out of date, follow what the software actually does and add an entry to `docs/appendices/upstream-errata.md`.
4. **No invented behavior.** If you don't know what a setting does, find out or leave it out.

## Licensing

- Text is CC BY-SA 4.0. **Don't paste text from the Bonsai documentation**, which is GPL-3.0-or-later. Write in your own words and link to it.
- Short quotations from other sources need quotation marks and a credit.
- Screenshots of Bonsai and Blender are fine. Don't include third-party logos, or models you don't have the rights to share.

## Writing

- Write for a working professional who is new to the tool, not new to buildings.
- Explain *why* once, then give the steps. Keep background in `!!! note "Why it works this way"` boxes so readers can skip it.
- Use numbered lists for procedures, with one action per step.
- Name UI elements in **bold**, exactly as they appear on screen. Write panel paths as *Properties › Object Information › Attributes*.
- Write keys with `++ctrl+s++` syntax.
- Write IFC names in code style with their exact capitals: `IfcWall`, `Pset_WallCommon`.
- Use metric units, with imperial values in brackets where a reader would need them.
- Stay neutral on countries: when a value depends on local codes or practice, say so.

## Structure of a chapter

1. "Tested on" banner
2. One or two sentences: what you'll be able to do by the end
3. Concepts, short
4. Procedures
5. Common problems
6. Checkpoint (if the chapter changes the reference model)
7. Where to go next

## Screenshots

- Use the default Blender theme and interface scale, with the window at 1920×1080.
- Crop to the part that matters, and use the same crop for the same panel throughout the book.
- Save as PNG in an `images/` folder next to the chapter, named `NN-short-description.png`.
- The long-term plan is to generate screenshots from a script (see `scripts/README.md`) so that a version bump means re-running the script, not retaking them by hand.

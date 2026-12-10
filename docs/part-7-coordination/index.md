# Part 7 · Coordination

Work with models from other people and other software: link them, merge and patch them, find clashes, track issues with BCF, and cope with files bigger than the reference building.

Chapters 37 to 40 follow one coordination round with a mechanical consultant. Chapters 41 and 42 stand alone.

Alongside Studio, coordination has its own Bonsai application: **Bonsai Viewer** ([Chapter 2.1](../part-1-foundations/02-installation/1-bonsai-viewer.md)), a fast desktop viewer for opening every consultant's models together. Chapter 37 ends with a review of the federated set in it. In Bonsai 0.9.0post1, clash checks and BCF issues are still run in Studio, as Chapters 39 and 40 show, until the Viewer's own Clash and Issues panels arrive.

## Chapters

- [37. Federating models](37-federation.md)
- [38. Merging and patching](38-merging-and-patching.md)
- [39. Clash detection](39-clash-detection/index.md)
- [40. BCF issue management](40-bcf.md)
- [41. Interoperability](41-interoperability/index.md)
- [42. Working with large models](42-large-models.md)

## Checkpoints

| After chapter | Checkpoint |
| --- | --- |
| 37 | [`37-federated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/37-federated.ifc), linking the consultant's [`disciplines/kmu-mep.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/disciplines/kmu-mep.ifc). Download both and keep the folder structure |
| 38 | [`38-validated.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/38-validated.ifc) |
| 39 | The [clash sets](https://github.com/cjosewski/bonsai-book/blob/main/project/clash/kmu-clash-sets.json); no model changes |
| 40 | The [BCF file](https://github.com/cjosewski/bonsai-book/raw/main/project/bcf/kmu-coordination.bcf); no model changes |
| 41, 42 | No model changes |

## What you need

- Part 6 finished, or [`36-handover.ifc`](https://github.com/cjosewski/bonsai-book/raw/main/project/36-handover.ifc).
- A web browser, for buildingSMART's sample files in Chapter 41.
- Comfort running a Python script from the command line, for the test tower in Chapter 42.
- About four hours for the whole part.

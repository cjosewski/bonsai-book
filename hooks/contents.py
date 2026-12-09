"""Fill the Contents page with every chapter, by part, from the nav.

docs/contents.md holds the marker <!-- contents --> where the list goes. It's built at build
time from mkdocs.yml's nav and each page's own H1, so it can't drift from the book: one
collapsible section per part (pymdownx.details), headed with its chapter numbers, holding a
row per chapter in reading order, then the Reference and the appendices.

Licence: GPL-3.0-or-later.
"""
import pathlib
import posixpath
import re

MARKER = "<!-- contents -->"
H1 = re.compile(r"^# (.+)$", re.M)
# "12. Walls", and decimal sub-pages such as "2.1 Bonsai Viewer" (CONTRIBUTING.md).
CHAPTER = re.compile(r"^([0-9]+(?:\.[0-9]+)?)\.? (.+)$")


def _title(docs_dir, path):
    text = (pathlib.Path(docs_dir) / path).read_text(encoding="utf-8")
    match = H1.search(text)
    return match.group(1).strip() if match else path


def _sections(nav, docs_dir):
    parts, appendices, reference = [], [], []
    for section in nav:
        if not isinstance(section, dict):
            continue
        (name, items), = section.items()
        if not isinstance(items, list):
            continue
        pages = [i if isinstance(i, str) else next(iter(i.values())) for i in items]
        if name == "Appendices":
            appendices = [(p, _title(docs_dir, p)) for p in pages if not p.endswith("index.md")]
            continue
        if name == "Reference":
            reference = [(p, _title(docs_dir, p)) for p in pages]
            continue
        part_page = next((p for p in pages if p.endswith("index.md") and p.startswith("part-")), None)
        if not part_page:
            continue
        chapters = []
        for page in pages:
            match = CHAPTER.match(_title(docs_dir, page))
            if match:
                key = tuple(int(n) for n in match.group(1).split("."))
                chapters.append((key, match.group(2), page))
        if chapters:
            parts.append((_title(docs_dir, part_page).replace("Part ", "", 1), part_page, sorted(chapters)))
    return parts, appendices, reference


def on_page_markdown(markdown, page, config, files):
    if MARKER not in markdown:
        return markdown
    here = posixpath.dirname(page.file.src_uri)
    rel = lambda target: posixpath.relpath(target, here or ".")
    parts, appendices, reference = _sections(config["nav"], config["docs_dir"])
    sections = []
    for part, part_page, chapters in parts:
        numbers = [".".join(map(str, key)) for key, _, _ in chapters if len(key) == 1]
        span = f"chapter {numbers[0]}" if len(numbers) == 1 else f"chapters {numbers[0]}–{numbers[-1]}"
        lines = [f'??? abstract "{part} · {span}"',
                 f"    [About this part]({rel(part_page)})",
                 "",
                 "    | Chapter | Title |",
                 "    | ---: | --- |"]
        lines += [f"    | {'.'.join(map(str, key))} | [{title}]({rel(path)}) |" for key, title, path in chapters]
        sections.append("\n".join(lines))
    if reference:
        sections.append('??? abstract "Reference"\n' + "\n".join(f"    - [{t}]({rel(p)})" for p, t in reference))
    if appendices:
        sections.append('??? abstract "Appendices"\n' + "\n".join(f"    - [{t}]({rel(p)})" for p, t in appendices))
    return markdown.replace(MARKER, "\n\n".join(sections))

"""List every screenshot placeholder in the book.

Usage:
    python scripts/shotlist.py              # Markdown table of all placeholders
    python scripts/shotlist.py --missing    # only those whose image file doesn't exist yet
    python scripts/shotlist.py --json       # machine-readable, for the capture script

A placeholder is an admonition of the form:

    !!! screenshot "Screenshot 05-03 · Title"
        **File:** `images/05-03-title.png`
        **Setup:** what must be on screen
        **Frame:** what to crop to

Licence: GPL-3.0-or-later.
"""
import json
import pathlib
import re
import sys

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
HEAD = re.compile(r'^!!! screenshot "Screenshot (?P<id>[\w-]+) · (?P<title>[^"]+)"\s*$')
FIELD = re.compile(r"^\s{4}\*\*(?P<key>File|Setup|Frame):\*\*\s*(?P<val>.*?)\s*$")


def placeholders():
    for md in sorted(DOCS.rglob("*.md")):
        lines = md.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            m = HEAD.match(line)
            if not m:
                continue
            item = {"id": m["id"], "title": m["title"], "page": str(md.relative_to(DOCS)), "line": i + 1}
            for follow in lines[i + 1 : i + 4]:
                f = FIELD.match(follow)
                if f:
                    item[f["key"].lower()] = f["val"].strip("`")
            image = md.parent / item.get("file", "")
            item["captured"] = image.is_file()
            yield item


def main(argv):
    items = list(placeholders())
    if "--missing" in argv:
        items = [i for i in items if not i["captured"]]
    if "--json" in argv:
        print(json.dumps(items, indent=2))
        return
    print("| ID | Page | Title | Captured | Setup | Frame |")
    print("| --- | --- | --- | --- | --- | --- |")
    for i in items:
        print(f"| {i['id']} | {i['page']}:{i['line']} | {i['title']} | {'yes' if i['captured'] else 'no'} "
              f"| {i.get('setup', '')} | {i.get('frame', '')} |")
    print(f"\n{sum(i['captured'] for i in items)} of {len(items)} captured.")


if __name__ == "__main__":
    main(sys.argv[1:])

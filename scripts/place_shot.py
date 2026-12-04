"""Replace a screenshot placeholder with its captured image.

Usage: python scripts/place_shot.py 05-02 [--full] [alt text]

Captures are taken at Blender UI scale 2.0, so a panel crop is shown at half its
pixel width, which is its real on-screen size and stays sharp on high-density
displays. Pass --full for whole-window shots, which fill the content width.

Finds the '!!! screenshot "Screenshot <ID> · <title>"' block, checks that the
image named in its **File:** line exists, and replaces the block with
![Screenshot <ID> · <alt or title>](<file>).

Licence: GPL-3.0-or-later.
"""
import pathlib, re, struct, sys

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"


def png_width(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    return struct.unpack(">I", head[16:20])[0]


def place(shot_id, alt=None, full=False):
    head = re.compile(r'^!!! screenshot "Screenshot ' + re.escape(shot_id) + r' · (?P<title>[^"]+)"\s*$')
    for md in DOCS.rglob("*.md"):
        lines = md.read_text(encoding="utf-8").split("\n")
        for i, line in enumerate(lines):
            m = head.match(line)
            if not m:
                continue
            j = i + 1
            body = []
            while j < len(lines) and lines[j].startswith("    "):
                body.append(lines[j]); j += 1
            f = re.search(r"\*\*File:\*\*\s*`([^`]+)`", "\n".join(body))
            if not f:
                sys.exit(f"{shot_id}: no File line")
            image = md.parent / f.group(1)
            if not image.is_file():
                sys.exit(f"{shot_id}: {image} does not exist")
            size = "" if full else f'{{ width="{png_width(image) // 2}" }}'
            lines[i:j] = [f"![Screenshot {shot_id} · {alt or m['title']}]({f.group(1)}){size}"]
            md.write_text("\n".join(lines), encoding="utf-8")
            return f"{md.relative_to(DOCS)}: placed {f.group(1)}"
    sys.exit(f"{shot_id}: placeholder not found")


if __name__ == "__main__":
    args = sys.argv[1:]
    full = "--full" in args
    args = [a for a in args if a != "--full"]
    print(place(args[0], " ".join(args[1:]) or None, full))

"""Crop a raw capture into a book image.

Usage: python scripts/capture/crop.py NAME OUT x0 y0 x1 y1 [width]

Reads .capture/NAME.png (a full-window screenshot from cap_helpers.shot),
crops it to the box x0, y0, x1, y1 in pixels, optionally resizes it to WIDTH
pixels wide, reduces it to a 256-colour palette and writes docs/OUT.

    python scripts/capture/crop.py t43-d part-8-extending/images/43-01-script-and-pset.png 683 40 3840 1600 1600

Renders are photographs, not UI: save them as JPEG instead, which keeps the sky
free of palette banding.

Licence: GPL-3.0-or-later.
"""
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]


def main():
    name, out = sys.argv[1], sys.argv[2]
    box = tuple(int(v) for v in sys.argv[3:7])
    image = Image.open(ROOT / ".capture" / f"{name}.png").convert("RGB").crop(box)
    if len(sys.argv) > 7:
        width = int(sys.argv[7])
        image = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
    image = image.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    image.save(ROOT / "docs" / out, optimize=True)
    print(out, image.size)


if __name__ == "__main__":
    main()

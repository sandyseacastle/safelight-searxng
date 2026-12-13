#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Rebuild fonts/ from the variable fonts in the google/fonts repository.

    git clone --depth 1 --filter=blob:none --sparse https://github.com/google/fonts gfonts
    git -C gfonts sparse-checkout set ofl/atkinsonhyperlegiblenext ofl/newsreader
    pip install fonttools brotli
    python3 scripts/fonts.py gfonts

Both fonts are limited to the weights the theme uses and subset to the Latin
ranges listed in src/fonts.css, which keeps them at about 145 KB together.
Other scripts fall back to the system font.
"""
import io
import shutil
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "fonts"

# keep in step with unicode-range in src/fonts.css
UNICODES = "U+0000-024F,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212,U+2215,U+FEFF,U+FFFD"

FONTS = [
    # source, output, axis limits
    ("ofl/atkinsonhyperlegiblenext/AtkinsonHyperlegibleNext[wght].ttf", "atkinson-hyperlegible-next.woff2",
     {"wght": (400, 700)}),
    ("ofl/newsreader/Newsreader[opsz,wght].ttf", "newsreader.woff2",
     {"wght": (400, 600), "opsz": (6, 72)}),
]
LICENCES = [
    ("ofl/atkinsonhyperlegiblenext/OFL.txt", "OFL-AtkinsonHyperlegibleNext.txt"),
    ("ofl/newsreader/OFL.txt", "OFL-Newsreader.txt"),
]


def build(src: Path, out: Path, limits: dict) -> None:
    font = instancer.instantiateVariableFont(TTFont(src), limits)
    # reload before subsetting: instancing leaves glyph tables that the subsetter trips over
    buf = io.BytesIO()
    font.save(buf)
    buf.seek(0)
    font = TTFont(buf)
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.notdef_outline = True
    unicodes = subset.parse_unicodes(UNICODES)
    sub = subset.Subsetter(options)
    sub.populate(unicodes=unicodes)
    sub.subset(font)
    font.flavor = "woff2"
    font.save(out)
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    gfonts = Path(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    for src, name, limits in FONTS:
        build(gfonts / src, OUT / name, limits)
    for src, name in LICENCES:
        shutil.copyfile(gfonts / src, OUT / name)
    return 0


if __name__ == "__main__":
    sys.exit(main())

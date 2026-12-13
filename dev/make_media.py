#!/usr/bin/env python3
"""Write the sample pictures the test engine serves (simple drawings, no photos)."""
from pathlib import Path

OUT = Path(__file__).parent / "media"

MOTIFS = {
    "boule": '<ellipse cx="50" cy="86" rx="33" ry="4" fill="#00000040"/><circle cx="50" cy="54" r="31" fill="#B98A55"/>'
             '<path d="M35 42 65 66M65 42 35 66" stroke="#E9D9B8" stroke-width="3" stroke-linecap="round"/>',
    "batard": '<ellipse cx="50" cy="78" rx="40" ry="4" fill="#00000040"/><ellipse cx="50" cy="55" rx="40" ry="21" fill="#A97A47"/>'
              '<path d="M29 52l10-10M43 58l12-14M58 62l12-14" stroke="#E2CFA8" stroke-width="3" stroke-linecap="round"/>',
    "jar": '<rect x="30" y="18" width="40" height="8" rx="2" fill="#6E5A44"/><rect x="32" y="25" width="36" height="60" rx="8" fill="#C9D4CC" fill-opacity=".18" stroke="#C9D4CC" stroke-width="2"/>'
           '<rect x="34" y="44" width="32" height="39" rx="6" fill="#E9D9B8"/><circle cx="44" cy="58" r="3" fill="#C8B48F"/>'
           '<circle cx="56" cy="66" r="2.5" fill="#C8B48F"/><circle cx="47" cy="74" r="2" fill="#C8B48F"/><circle cx="58" cy="52" r="1.8" fill="#C8B48F"/>',
    "slice": '<path d="M25 82V46a25 21 0 0 1 50 0v36z" fill="#E9D9B8" stroke="#A97A47" stroke-width="5" stroke-linejoin="round"/>'
             '<circle cx="40" cy="54" r="3" fill="#CDB892"/><circle cx="56" cy="62" r="4" fill="#CDB892"/><circle cx="46" cy="72" r="2.5" fill="#CDB892"/>'
             '<circle cx="61" cy="49" r="2" fill="#CDB892"/><circle cx="37" cy="68" r="1.8" fill="#CDB892"/>',
}

# file name: (motif, width, height, background)
PICTURES = {
    "boule-wide": ("boule", 600, 400, "#2E2A26"), "jar-tall": ("jar", 480, 600, "#3A3129"), "slice-wide": ("slice", 600, 450, "#2F332E"),
    "batard-square": ("batard", 500, 500, "#41392F"), "batard-wide": ("batard", 640, 400, "#35302C"), "jar-tall2": ("jar", 450, 600, "#2B2F33"),
    "boule-basket": ("boule", 600, 480, "#3B342C"), "slice-square": ("slice", 500, 500, "#30302B"), "boule-dark": ("boule", 600, 450, "#2E2A26"),
    "jar-tall3": ("jar", 480, 600, "#3A3129"), "batard-shelf": ("batard", 600, 400, "#2F332E"), "boule-square": ("boule", 500, 500, "#41392F"),
    "slice-wide2": ("slice", 630, 450, "#35302C"), "batard-wide2": ("batard", 600, 450, "#2B2F33"),
    "v-jar": ("jar", 640, 360, "#2F332E"), "v-boule": ("boule", 640, 360, "#3A3129"), "v-slice": ("slice", 640, 360, "#35302C"),
    "v-batard": ("batard", 640, 360, "#2E2A26"), "v-jar2": ("jar", 640, 360, "#41392F"),
    "n-jar": ("jar", 360, 240, "#2F332E"), "n-slice": ("slice", 360, 240, "#35302C"), "n-boule": ("boule", 360, 240, "#3A3129"),
    "n-jar2": ("jar", 360, 240, "#2B2F33"), "n-batard": ("batard", 360, 240, "#41392F"),
    "m-boule": ("boule", 300, 300, "#3A3129"), "m-jar": ("jar", 300, 300, "#2F332E"), "m-batard": ("batard", 300, 300, "#35302C"),
    "m-slice": ("slice", 300, 300, "#41392F"), "m-jar2": ("jar", 300, 300, "#2B2F33"),
    "infobox-boule": ("boule", 600, 400, "#2E2A26"),
}

PLAYER = """<!doctype html><html lang="en"><meta charset="utf-8"><title>Sample player</title>
<style>html,body{margin:0;height:100%;background:#1B1A18;color:#D8D2C6;font:14px system-ui,sans-serif}
body{display:flex;align-items:center;justify-content:center}</style>
<body><p>Sample player for theme testing</p></body></html>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for name, (motif, w, h, bg) in PICTURES.items():
        side = min(w, h) * 0.8
        x, y = (w - side) / 2, (h - side) / 2
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
               f'<rect width="{w}" height="{h}" fill="{bg}"/>'
               f'<svg x="{x:.1f}" y="{y:.1f}" width="{side:.1f}" height="{side:.1f}" viewBox="0 0 100 100">{MOTIFS[motif]}</svg></svg>\n')
        (OUT / f"{name}.svg").write_text(svg)
    (OUT / "player.html").write_text(PLAYER)
    print(f"wrote {len(PICTURES)} pictures to {OUT}")


if __name__ == "__main__":
    main()

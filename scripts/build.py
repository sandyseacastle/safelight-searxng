#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Build dist/ from src/.

    python3 scripts/build.py

Outputs:
  dist/safelight.css               the theme, appended to SearXNG's stylesheet by install/apply.sh
  dist/safelight-sidebar.css       optional left-bar layout, added after safelight.css
  dist/safelight-fonts/            the two typefaces, served next to SearXNG's stylesheet
  dist/safelight.user.css          browser userstyle (Stylus) for any SearXNG instance
  dist/safelight-sidebar.user.css  userstyle add-on for the left-bar layout

The userstyles carry the fonts inline and only switch on for pages whose
<meta name="generator"> says "searxng", so they are safe to apply to every site.
"""
import base64
import re
import shutil
from pathlib import Path

import tinycss2

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DIST = ROOT / "dist"
VERSION = (ROOT / "VERSION").read_text().strip()
# GitHub owner/name of this repository; used in file headers and userstyle update links
REPO = "sandyseacastle/safelight-searxng"

# order matters: later files override earlier ones
THEME_FILES = ["fonts.css", "tokens.css", "base.css", "header.css", "results.css",
               "sidebar-panels.css", "categories.css", "preferences.css", "pages.css"]
SIDEBAR_FILES = ["layout-sidebar.css"]

HEADER = """/*! Safelight {version} for SearXNG | AGPL-3.0-or-later | https://github.com/{repo}
 *  Fonts: Atkinson Hyperlegible Next and Newsreader, SIL Open Font License 1.1 */
"""

SCOPE = 'html:has(> head > meta[name="generator"][content^="searxng"])'
ROOT_SELECTOR = re.compile(r"^(:root|html)(?![\w-])")


def read(files):
    return "\n".join(f"/* ---- {f} ---- */\n" + (SRC / f).read_text().strip() + "\n" for f in files)


def scope_selector(sel: str) -> str:
    sel = sel.strip()
    if ROOT_SELECTOR.match(sel):
        return ROOT_SELECTOR.sub(SCOPE, sel, count=1)
    return f"{SCOPE} {sel}"


def split_selectors(prelude: str):
    """Split a selector list on top-level commas (not inside parentheses)."""
    parts, depth, cur = [], 0, ""
    for ch in prelude:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return [p for p in (s.strip() for s in parts) if p]


def scope_rules(css: str) -> str:
    """Prefix every selector so the rules only apply on SearXNG pages."""
    out = []
    for node in tinycss2.parse_stylesheet(css, skip_comments=True, skip_whitespace=True):
        if node.type == "qualified-rule":
            prelude = tinycss2.serialize(node.prelude)
            sels = ", ".join(scope_selector(s) for s in split_selectors(prelude))
            out.append(f"{sels} {{{tinycss2.serialize(node.content)}}}")
        elif node.type == "at-rule" and node.lower_at_keyword in ("media", "supports", "container", "layer") and node.content is not None:
            inner = scope_rules(tinycss2.serialize(node.content))
            out.append(f"@{node.at_keyword} {tinycss2.serialize(node.prelude).strip()} {{\n{inner}\n}}")
        elif node.type == "at-rule":
            out.append(tinycss2.serialize([node]))
        elif node.type == "error":
            raise SystemExit(f"CSS parse error: {node.message}")
    return "\n".join(out)


def inline_fonts(css: str) -> str:
    def repl(m):
        data = (DIST / "safelight-fonts" / m.group(1)).read_bytes()
        return 'url("data:font/woff2;base64,' + base64.b64encode(data).decode() + '")'
    return re.sub(r'url\("safelight-fonts/([^"]+)"\)', repl, css)


def usercss_header(name: str, description: str, filename: str) -> str:
    return f"""/* ==UserStyle==
@name           {name}
@namespace      github.com/{REPO}
@version        {VERSION}
@description    {description}
@author         Safelight contributors
@license        AGPL-3.0-or-later
@homepageURL    https://github.com/{REPO}
@supportURL     https://github.com/{REPO}/issues
@updateURL      https://raw.githubusercontent.com/{REPO}/main/dist/{filename}
==/UserStyle== */
"""


def main():
    DIST.mkdir(exist_ok=True)
    fonts_out = DIST / "safelight-fonts"
    shutil.rmtree(fonts_out, ignore_errors=True)
    fonts_out.mkdir()
    for f in (ROOT / "fonts").iterdir():
        shutil.copy(f, fonts_out / f.name)

    theme = HEADER.format(version=VERSION, repo=REPO) + read(THEME_FILES)
    sidebar = HEADER.format(version=VERSION, repo=REPO) + read(SIDEBAR_FILES)
    (DIST / "safelight.css").write_text(theme)
    (DIST / "safelight-sidebar.css").write_text(sidebar)

    fonts_css = (SRC / "fonts.css").read_text()
    theme_body = read([f for f in THEME_FILES if f != "fonts.css"])
    user = (usercss_header("Safelight for SearXNG", "A warm, dark-first theme for any SearXNG instance. Only applies on SearXNG pages.",
                           "safelight.user.css")
            + inline_fonts(fonts_css) + "\n" + scope_rules(theme_body) + "\n")
    (DIST / "safelight.user.css").write_text(user)
    side_user = (usercss_header("Safelight for SearXNG: left bar", "Optional left-bar layout. Install Safelight for SearXNG first.",
                                "safelight-sidebar.user.css")
                 + scope_rules(read(SIDEBAR_FILES)) + "\n")
    (DIST / "safelight-sidebar.user.css").write_text(side_user)

    for p in sorted(DIST.rglob("*")):
        if p.is_file():
            print(f"{p.relative_to(ROOT)}  {p.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make the README screenshots from running test instances (see dev/up.sh).

    python3 dev/readme_shots.py --themed http://127.0.0.1:8888 --sidebar http://127.0.0.1:8889

Writes screenshots/*.png at twice the pixel density, so they stay sharp on
high-resolution screens.
"""
import argparse
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "screenshots"
Q = "sourdough+starter"


def grab(browser, base, path, out, style="dark", size=(1280, 800), scale=2, actions=(), mobile=False, full=False, clip=None):
    ctx = browser.new_context(viewport={"width": size[0], "height": size[1]}, device_scale_factor=scale,
                              is_mobile=mobile, has_touch=mobile)
    host = base.split("//")[1].split(":")[0]
    ctx.add_cookies([{"name": "simple_style", "value": style, "domain": host, "path": "/"}])
    page = ctx.new_page()
    page.goto(base + path, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    for kind, value in actions:
        if kind == "hover":
            page.hover(value)
        elif kind == "click":
            page.click(value)
        elif kind == "focus":
            page.focus(value)
        elif kind == "blur":
            page.evaluate("document.activeElement && document.activeElement.blur()")
        elif kind == "mouse":
            page.mouse.move(*value)
        elif kind == "wait":
            page.wait_for_timeout(value)
    page.wait_for_timeout(300)
    page.screenshot(path=str(out), full_page=full, clip=clip)
    ctx.close()
    return Image.open(out)


def side_by_side(images, gap, background):
    h = max(i.height for i in images)
    w = sum(i.width for i in images) + gap * (len(images) - 1)
    sheet = Image.new("RGB", (w, h), background)
    x = 0
    for im in images:
        sheet.paste(im, (x, 0))
        x += im.width + gap
    return sheet


def save(im, name):
    path = OUT / name
    im.convert("RGB").save(path, optimize=True)
    print(f"{path.relative_to(ROOT)}  {im.size[0]}x{im.size[1]}  {path.stat().st_size // 1024} KB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--themed", default="http://127.0.0.1:8888")
    ap.add_argument("--sidebar", default="http://127.0.0.1:8889")
    ap.add_argument("--chrome", default="/usr/bin/google-chrome")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    tmp = ROOT / "build" / "readme"
    tmp.mkdir(parents=True, exist_ok=True)
    t, s = args.themed, args.sidebar

    with sync_playwright() as pw:
        launch = {"executable_path": args.chrome} if Path(args.chrome).exists() else {}
        b = pw.chromium.launch(**launch)

        save(grab(b, t, f"/search?q={Q}", tmp / "a.png"), "results-dark.png")
        save(grab(b, t, f"/search?q={Q}", tmp / "b.png", style="light"), "results-light.png")
        save(grab(b, t, "/", tmp / "c.png", actions=[("blur", None)]), "home-dark.png")
        save(grab(b, t, f"/search?q={Q}&categories=images", tmp / "d.png",
                  actions=[("click", "#urls article:nth-of-type(2) a"), ("wait", 600), ("mouse", (10, 790))]), "images.png")
        save(grab(b, t, "/preferences", tmp / "e.png", actions=[("click", "label[for=tab-ui]")]), "preferences.png")

        # the engine indicator: closed, opened by hovering, and the filters folded into the search box
        closed = grab(b, t, f"/search?q={Q}", tmp / "f1.png", clip={"x": 200, "y": 128, "width": 640, "height": 150})
        opened = grab(b, t, f"/search?q={Q}", tmp / "f2.png", actions=[("hover", "#urls article:nth-of-type(1) .engines")],
                      clip={"x": 200, "y": 128, "width": 640, "height": 150})
        filters = grab(b, t, f"/search?q={Q}&time_range=month", tmp / "f3.png", actions=[("focus", "#time_range")],
                       clip={"x": 200, "y": 8, "width": 640, "height": 230})
        save(side_by_side([closed, opened], 24, (22, 21, 19)), "indicators.png")
        save(filters, "filters.png")

        # four categories, shown smaller
        tiles = []
        for path in (f"/search?q={Q}&categories=videos", f"/search?q={Q}&categories=news",
                     "/search?q=sourdough+starter+microbiome&categories=science",
                     "/search?q=sourdough+hydration+calculator&categories=it"):
            im = grab(b, t, path, tmp / "g.png", scale=1, size=(1280, 800))
            tiles.append(im.copy())
        top = side_by_side(tiles[:2], 16, (12, 11, 10))
        bottom = side_by_side(tiles[2:], 16, (12, 11, 10))
        grid = Image.new("RGB", (top.width, top.height * 2 + 16), (12, 11, 10))
        grid.paste(top, (0, 0))
        grid.paste(bottom, (0, top.height + 16))
        save(grid, "categories.png")

        # phones: results in the dark, home in the light
        p1 = grab(b, t, f"/search?q={Q}", tmp / "h1.png", size=(390, 844), scale=2, mobile=True)
        p2 = grab(b, t, "/", tmp / "h2.png", style="light", size=(390, 844), scale=2, mobile=True, actions=[("blur", None)])
        p3 = grab(b, t, f"/search?q={Q}&categories=images", tmp / "h3.png", size=(390, 844), scale=2, mobile=True)
        save(side_by_side([p1, p2, p3], 48, (40, 38, 35)), "phones.png")

        # the left-bar layout
        save(grab(b, s, f"/search?q={Q}", tmp / "i.png"), "left-bar.png")
        save(grab(b, s, "/preferences", tmp / "j.png", actions=[("click", "label[for=tab-ui]")]), "left-bar-preferences.png")
        save(grab(b, s, f"/search?q={Q}", tmp / "k.png", size=(2560, 1440), scale=1), "left-bar-2560.png")
        b.close()


if __name__ == "__main__":
    main()

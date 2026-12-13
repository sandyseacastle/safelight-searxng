#!/usr/bin/env python3
"""Check the browser userstyle against the installed theme.

Loads pages from a stock SearXNG with dist/safelight.user.css injected the way
Stylus does it (a <style> element added after the page's own stylesheet),
loads the same pages from a SearXNG with Safelight installed, and compares the
two screenshots pixel by pixel. Also confirms that the userstyle changes
nothing on a page that is not SearXNG.

dev/run.py gives the sample engines fixed weights and a fixed hash seed, so both
instances return the same results in the same order and the screenshots can be
compared pixel for pixel. Differences are saved as *-diff.png.

    python3 dev/check_userstyle.py --stock http://127.0.0.1:8887 --themed http://127.0.0.1:8888
    python3 dev/check_userstyle.py ... --sidebar --themed http://127.0.0.1:8889
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "results": "/search?q=sourdough+starter",
    "images": "/search?q=sourdough+starter&categories=images",
    "it": "/search?q=sourdough+hydration+calculator&categories=it",
    "preferences": "/preferences",
    "home": "/",
    "about": "/info/en/about",
}
OTHER_SITE = """<!DOCTYPE html><html class="theme-dark"><head><meta name="generator" content="hugo">
<title>Not SearXNG</title></head><body><main id="main_results"><div id="results"><article class="result">
<h3><a href="#">A page that is not SearXNG</a></h3><p class="content">Plain text.</p></article></div></main></body></html>"""


def shot(page, path):
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(300)
    page.screenshot(path=str(path), full_page=True)
    return Image.open(path).convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stock", default="http://127.0.0.1:8887")
    ap.add_argument("--themed", default="http://127.0.0.1:8888")
    ap.add_argument("--sidebar", action="store_true", help="add the left-bar userstyle too")
    ap.add_argument("--out", type=Path, default=ROOT / "build" / "userstyle-check")
    ap.add_argument("--chrome", default="/usr/bin/google-chrome")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    css = (ROOT / "dist" / "safelight.user.css").read_text()
    if args.sidebar:
        css += "\n" + (ROOT / "dist" / "safelight-sidebar.user.css").read_text()
    failed = False
    with sync_playwright() as pw:
        launch = {"executable_path": args.chrome} if Path(args.chrome).exists() else {}
        browser = pw.chromium.launch(**launch)
        for style in ("dark", "light"):
            for name, path in PAGES.items():
                images = []
                for label, base, inject in (("userstyle", args.stock, True), ("installed", args.themed, False)):
                    ctx = browser.new_context(viewport={"width": 1280, "height": 860})
                    host = base.split("//")[1].split(":")[0]
                    ctx.add_cookies([{"name": "simple_style", "value": style, "domain": host, "path": "/"}])
                    page = ctx.new_page()
                    page.goto(base + path, wait_until="networkidle")
                    if inject:
                        page.add_style_tag(content=css)
                    images.append(shot(page, args.out / f"{name}-{style}-{label}.png"))
                    ctx.close()
                a, b = images
                if a.size != b.size:
                    print(f"{name:12} {style:5}  DIFFERENT SIZE {a.size} vs {b.size}")
                    failed = True
                    continue
                diff = ImageChops.difference(a, b)
                box = diff.getbbox()
                changed = sum(1 for px in diff.convert("L").getdata() if px > 24)
                share = changed / (a.size[0] * a.size[1])
                verdict = "same" if share < 0.001 else "DIFFERS"
                failed |= verdict != "same"
                print(f"{name:12} {style:5}  {verdict:8} {share:.4%} of pixels differ  {box or ''}")
                if box:
                    diff.point(lambda v: 255 if v > 24 else 0).save(args.out / f"{name}-{style}-diff.png")

        # a page that is not SearXNG must look exactly the same with the userstyle
        page = browser.new_page(viewport={"width": 800, "height": 400})
        page.set_content(OTHER_SITE)
        before = shot(page, args.out / "other-before.png")
        page.add_style_tag(content=css)
        after = shot(page, args.out / "other-after.png")
        untouched = ImageChops.difference(before, after).getbbox() is None
        print(f"{'other site':12} {'':5}  {'untouched' if untouched else 'CHANGED'}")
        failed |= not untouched
        browser.close()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

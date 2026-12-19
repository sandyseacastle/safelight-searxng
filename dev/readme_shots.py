#!/usr/bin/env python3
"""Make the README screenshot from a running test instance (see dev/up.sh).

    python3 dev/readme_shots.py --themed http://127.0.0.1:8888

Writes screenshots/results-dark.png at twice the pixel density, so it stays sharp
on high-resolution screens.
"""
import argparse
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "screenshots" / "results-dark.png"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--themed", default="http://127.0.0.1:8888")
    ap.add_argument("--chrome", default="/usr/bin/google-chrome")
    args = ap.parse_args()
    tmp = ROOT / "build" / "readme.png"
    tmp.parent.mkdir(exist_ok=True)
    OUT.parent.mkdir(exist_ok=True)

    with sync_playwright() as pw:
        launch = {"executable_path": args.chrome} if Path(args.chrome).exists() else {}
        browser = pw.chromium.launch(**launch)
        ctx = browser.new_context(viewport={"width": 1280, "height": 800}, device_scale_factor=2)
        host = args.themed.split("//")[1].split(":")[0]
        ctx.add_cookies([{"name": "simple_style", "value": "dark", "domain": host, "path": "/"}])
        page = ctx.new_page()
        page.goto(args.themed + "/search?q=sourdough+starter", wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        page.screenshot(path=str(tmp))
        browser.close()

    Image.open(tmp).convert("RGB").save(OUT, optimize=True)
    print(f"{OUT.relative_to(ROOT)}  {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()

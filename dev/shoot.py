#!/usr/bin/env python3
"""Take screenshots of a running SearXNG (see dev/run.py).

    python3 dev/shoot.py --url http://127.0.0.1:8888 --out build/shots
    python3 dev/shoot.py --url http://127.0.0.1:8888 --out build/shots --only results-dark images

Needs Playwright for Python and a Chromium-based browser
(pip install playwright; playwright install chromium, or pass --chrome /path/to/chrome).
"""
import argparse
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

Q = "sourdough+starter"

# name: dict(path, size, style, actions, full)
# actions: list of ("hover"|"focus"|"click"|"wait"|"js", value)
SHOTS = {
    "home-dark": dict(path="/", style="dark"),
    "home-light": dict(path="/", style="light"),
    "home-suggestions": dict(path="/", style="dark", actions=[("js", "suggestions")]),
    "results-dark": dict(path=f"/search?q={Q}", style="dark", full=True),
    "results-light": dict(path=f"/search?q={Q}", style="light", full=True),
    "results-black": dict(path=f"/search?q={Q}", style="black"),
    "results-filters": dict(path=f"/search?q={Q}", style="dark", actions=[("focus", "#time_range")]),
    "results-engines": dict(path=f"/search?q={Q}", style="dark", actions=[("hover", "#urls article:nth-of-type(1) .engines")]),
    "results-focus": dict(path=f"/search?q={Q}", style="dark", actions=[("focus", "#urls article:nth-of-type(2) .cache_link")]),
    "images": dict(path=f"/search?q={Q}&categories=images", style="dark"),
    "images-detail": dict(path=f"/search?q={Q}&categories=images", style="dark", actions=[("click", "#urls article:nth-of-type(2) a"), ("wait", 600)]),
    "videos": dict(path=f"/search?q={Q}&categories=videos", style="dark", full=True),
    "news": dict(path=f"/search?q={Q}&categories=news&time_range=week", style="dark", full=True),
    "map": dict(path="/search?q=sourdough+bakery&categories=map", style="dark", full=True),
    "music": dict(path="/search?q=sourdough&categories=music", style="dark", full=True),
    "it": dict(path="/search?q=sourdough+hydration+calculator&categories=it", style="dark", full=True),
    "science": dict(path="/search?q=sourdough+starter+microbiome&categories=science", style="dark", full=True),
    "files": dict(path="/search?q=sourdough&categories=files", style="dark", full=True),
    "social": dict(path="/search?q=sourdough&categories=social+media", style="dark", full=True),
    "no-results": dict(path="/search?q=sourdough+strater", style="dark"),
    "preferences": dict(path="/preferences", style="dark", actions=[("click", "label[for=tab-ui]")], full=True),
    "preferences-engines": dict(path="/preferences", style="dark", actions=[("click", "label[for=tab-engines]")]),
    "phone": dict(path=f"/search?q={Q}", style="dark", size=(390, 844), mobile=True),
    "phone-home": dict(path="/", style="dark", size=(390, 844), mobile=True),
    "wide": dict(path=f"/search?q={Q}", style="dark", size=(2560, 1440)),
    "laptop": dict(path=f"/search?q={Q}", style="dark", size=(1366, 768)),
    "rtl": dict(path=f"/search?q={Q}", style="dark", locale="ar"),
    "rtl-preferences": dict(path="/preferences", style="dark", locale="ar"),
    "center": dict(path=f"/search?q={Q}", style="dark", size=(1920, 1080), cookies={"center_alignment": "1"}),
    "scrolled": dict(path=f"/search?q={Q}", style="dark", actions=[("scroll", 900), ("wait", 700)]),
    "results-light-engines": dict(path=f"/search?q={Q}", style="light", actions=[("hover", "#urls article:nth-of-type(1) .engines")]),
    "images-light": dict(path=f"/search?q={Q}&categories=images", style="light", actions=[("click", "#urls article:nth-of-type(5) a"), ("wait", 600)]),
    "preferences-light": dict(path="/preferences", style="light"),
    "about": dict(path="/info/en/about", style="dark", full=True),
    "stats": dict(path="/stats", style="dark"),
    "tablet": dict(path=f"/search?q={Q}", style="dark", size=(1024, 900)),
}

SUGGESTIONS_JS = """
() => {
  const q = document.querySelector('#q');
  q.value = 'sourdough st';
  q.focus();
  const box = document.querySelector('.autocomplete');
  const ul = box.querySelector('ul');
  ul.innerHTML = '';
  ['sourdough starter', 'sourdough starter recipe', 'sourdough starter ratio', 'sourdough starter not rising']
    .forEach((t, i) => { const li = document.createElement('li'); li.textContent = t; if (i === 1) li.classList.add('active'); ul.appendChild(li); });
  box.classList.add('open');
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:8888")
    ap.add_argument("--out", type=Path, default=Path("build/shots"))
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--chrome", default="/usr/bin/google-chrome",
                    help="browser to use; Playwright's own Chromium if this path does not exist")
    ap.add_argument("--prefix", default="")
    ap.add_argument("--strict", action="store_true",
                    help="exit with status 1 if any page logs an error, overflows the window or shows an inner scrollbar")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    names = args.only or list(SHOTS)
    report = {}
    with sync_playwright() as pw:
        launch = dict(headless=True)
        if args.chrome and Path(args.chrome).exists():
            launch["executable_path"] = args.chrome
        browser = pw.chromium.launch(**launch)
        for name in names:
            spec = SHOTS[name]
            w, h = spec.get("size", (1280, 860))
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                      is_mobile=spec.get("mobile", False), has_touch=spec.get("mobile", False),
                                      color_scheme="dark" if spec.get("style") in ("dark", "black") else "light")
            host = args.url.split("//")[1].split(":")[0]
            cookies = [{"name": "simple_style", "value": spec.get("style", "dark"), "domain": host, "path": "/"}]
            if spec.get("locale"):
                cookies.append({"name": "locale", "value": spec["locale"], "domain": host, "path": "/"})
            for k, v in spec.get("cookies", {}).items():
                cookies.append({"name": k, "value": v, "domain": host, "path": "/"})
            ctx.add_cookies(cookies)
            page = ctx.new_page()
            errors = []
            page.on("console", lambda m, errors=errors: m.type == "error" and errors.append(m.text))
            page.on("pageerror", lambda e, errors=errors: errors.append(str(e)))
            page.goto(args.url + spec["path"], wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            for kind, value in spec.get("actions", []):
                if kind == "hover":
                    page.hover(value)
                elif kind == "focus":
                    page.focus(value)
                elif kind == "click":
                    page.click(value)
                elif kind == "scroll":
                    page.mouse.wheel(0, value)
                elif kind == "wait":
                    page.wait_for_timeout(value)
                elif kind == "js" and value == "suggestions":
                    page.evaluate(SUGGESTIONS_JS)
            page.wait_for_timeout(250)
            out = args.out / f"{args.prefix}{name}.png"
            page.screenshot(path=str(out), full_page=spec.get("full", False))
            # simple layout checks: anything wider than the window, and scrollbars other than the page's own
            checks = page.evaluate("""() => {
              const vw = document.documentElement.clientWidth;
              const clipped = e => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) {
                const s = getComputedStyle(a); if (s.overflowX !== 'visible' || s.position === 'fixed') return true; } return false; };
              const wide = [...document.querySelectorAll('body *')].filter(e => {
                const r = e.getBoundingClientRect(); return r.width > 0 && r.right > vw + 1 && getComputedStyle(e).position !== 'fixed' && !clipped(e);
              }).slice(0, 5).map(e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ').join('.') : ''));
              const scrollers = [...document.querySelectorAll('body *')].filter(e => {
                const s = getComputedStyle(e);
                const bx = parseFloat(s.borderLeftWidth) + parseFloat(s.borderRightWidth);
                const by = parseFloat(s.borderTopWidth) + parseFloat(s.borderBottomWidth);
                const y = /(auto|scroll)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 1 && e.offsetWidth - e.clientWidth - bx > 0.5;
                const x = /(auto|scroll)/.test(s.overflowX) && e.scrollWidth > e.clientWidth + 1 && e.offsetHeight - e.clientHeight - by > 0.5;
                return y || x;
              }).slice(0, 5).map(e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + '.' + String(e.className).split(' ').join('.'));
              return {overflowing: wide, visibleScrollbars: scrollers};
            }""")
            report[name] = dict(file=str(out), errors=errors[:5], **checks)
            ctx.close()
        browser.close()
    print(json.dumps(report, indent=1))
    problems = [name for name, r in report.items() if r["errors"] or r["overflowing"] or r["visibleScrollbars"]]
    if problems:
        print("problems on: " + ", ".join(problems), file=sys.stderr)
    return 1 if args.strict and problems else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Run a local SearXNG with offline sample results, with or without Safelight.

    python3 dev/run.py --searxng ../searxng                  # Safelight
    python3 dev/run.py --searxng ../searxng --sidebar        # Safelight with the left bar
    python3 dev/run.py --searxng ../searxng --stock          # SearXNG's own theme

What it does, all inside ./build/ and the SearXNG checkout you point it at:

1. copies dev/engine/safelight_fixtures.py into searx/engines/
2. copies searx/static to build/static-<variant>/ and, unless --stock, builds the
   theme (skipped with --no-build) and runs install/apply.sh on that copy (the
   same script users run)
3. writes build/settings-<variant>.yml with one sample engine per real engine name
4. serves dev/media on 127.0.0.1:8901 and starts SearXNG on 127.0.0.1:<port>

Needs a SearXNG checkout with its Python requirements installed.
"""
import argparse
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / "dev"
BUILD = ROOT / "build"
MEDIA_PORT = 8901


def write_atomic(path: Path, text: str) -> None:
    """Write a file in one step. dev/up.sh starts several instances at once, and a plain
    write empties the file first, so another instance could read or import it empty."""
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def wait_for(url: str, seconds: float = 60) -> bool:
    end = time.time() + seconds
    while time.time() < end:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return True
        except Exception:  # pylint: disable=broad-except
            time.sleep(0.5)
    return False


def settings_yaml(static: Path, port: int, style: str) -> str:
    sys.path.insert(0, str(DEV / "engine"))
    import importlib
    fixtures = importlib.import_module("safelight_fixtures_spec")
    lines = [
        "use_default_settings:",
        "  engines:",
        "    keep_only: []",
        "general:",
        "  instance_name: \"SearXNG\"",
        "  enable_metrics: true",
        "search:",
        "  autocomplete: \"\"",
        "  default_lang: \"all\"",
        "  formats: [html]",
        "server:",
        f"  port: {port}",
        "  bind_address: \"127.0.0.1\"",
        "  secret_key: \"safelight-dev-only-not-a-secret\"",
        "  limiter: false",
        "  public_instance: false",
        "  image_proxy: false",
        "ui:",
        f"  static_path: \"{static}\"",
        "  static_use_hash: false",
        "  default_theme: simple",
        "  theme_args:",
        f"    simple_style: {style}",
        "  url_formatting: pretty",
        "engines:",
    ]
    for i, (name, (category, shortcut, fail_with)) in enumerate(fixtures.ENGINES.items()):
        lines += [
            f"  - name: {name}",
            "    engine: safelight_fixtures",
            f"    shortcut: {shortcut}",
            f"    categories: [{category}]",
            # slightly different weights, so results with otherwise equal scores always come in the same order
            f"    weight: {1 + (len(fixtures.ENGINES) - i) / 1000:.3f}",
            f"    media_url: \"http://127.0.0.1:{MEDIA_PORT}\"",
            f"    fail_with: \"{fail_with}\"",
            "    disabled: false",
        ]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--searxng", required=True, type=Path, help="path to a SearXNG checkout")
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--stock", action="store_true", help="run SearXNG's own theme, unchanged")
    group.add_argument("--sidebar", action="store_true", help="add the left-bar layout")
    ap.add_argument("--port", type=int, default=8888)
    ap.add_argument("--style", default="dark", choices=["auto", "light", "dark", "black"], help="default theme style")
    ap.add_argument("--no-build", action="store_true",
                    help="use dist/ as it is; dev/up.sh builds it once, since builds running side by side clash")
    args = ap.parse_args()

    sxng = args.searxng.resolve()
    if not (sxng / "searx" / "webapp.py").exists():
        sys.exit(f"{sxng} does not look like a SearXNG checkout")

    variant = "stock" if args.stock else ("sidebar" if args.sidebar else "safelight")
    BUILD.mkdir(exist_ok=True)

    # 1. the sample engine
    write_atomic(sxng / "searx" / "engines" / "safelight_fixtures.py", (DEV / "engine" / "safelight_fixtures.py").read_text())
    # the settings writer only needs the engine list; give it an importable copy without SearXNG imports
    spec = (DEV / "engine" / "safelight_fixtures.py").read_text()
    start = spec.index("# engine name -> (category, shortcut, fail_with)")
    end = spec.index("\n\n\n", start)
    write_atomic(DEV / "engine" / "safelight_fixtures_spec.py", spec[start:end] + "\n")

    # 2. static files, with the theme applied by the real install script
    static = BUILD / f"static-{variant}"
    shutil.rmtree(static, ignore_errors=True)
    shutil.copytree(sxng / "searx" / "static", static)
    if not args.stock:
        if not args.no_build:
            subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py")], check=True)
        cmd = ["sh", str(ROOT / "install" / "apply.sh"), str(static)] + (["--sidebar"] if args.sidebar else [])
        subprocess.run(cmd, check=True)

    # 3. settings
    settings = BUILD / f"settings-{variant}.yml"
    settings.write_text(settings_yaml(static, args.port, args.style))

    # 4. media server and SearXNG
    if not (DEV / "media" / "player.html").exists():
        subprocess.run([sys.executable, str(DEV / "make_media.py")], check=True)
    media = None  # one media server is shared by every instance; start it if none is running
    if not wait_for(f"http://127.0.0.1:{MEDIA_PORT}/player.html", 0.5):
        media = subprocess.Popen([sys.executable, "-m", "http.server", str(MEDIA_PORT), "--bind", "127.0.0.1",
                                  "--directory", str(DEV / "media")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # stop SearXNG too when this script is stopped with SIGTERM (pkill, dev/up.sh)
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    # a fixed hash seed keeps the order of suggestions (a set) the same on every instance
    env = dict(os.environ, SEARXNG_SETTINGS_PATH=str(settings), PYTHONHASHSEED="0")
    server = subprocess.Popen([sys.executable, "-m", "searx.webapp"], cwd=sxng, env=env)
    url = f"http://127.0.0.1:{args.port}/"
    if wait_for(url):
        print(f"SearXNG ({variant}) is running at {url}  (Ctrl+C to stop)", flush=True)
    else:
        print("SearXNG did not start; see the messages above", flush=True)
    try:
        server.wait()
    except KeyboardInterrupt:
        pass
    finally:
        server.terminate()
        if media:
            media.terminate()


if __name__ == "__main__":
    main()

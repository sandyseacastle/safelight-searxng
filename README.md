# Safelight for SearXNG

A warm, dark-first theme for [SearXNG](https://github.com/searxng/searxng), built for reading.

![Safelight results page in the dark style](screenshots/results-dark.png)

Safelight is a stylesheet laid over SearXNG's *simple* theme. It doesn't touch SearXNG's templates or scripts, so every feature, shortcut and preference keeps working. The **Theme style** preference picks between its dark, light and black styles.

- Warm colours with comfortable contrast, and text set in [Atkinson Hyperlegible Next](https://www.brailleinstitute.org/freefont/). The fonts are bundled, so no page calls a font service.
- Engine details stay out of the way: hover the small bars on a result to see which engines found it.
- Language, time range and SafeSearch fold into one button in the search box.
- Layouts for every category: images, videos, news, maps, music, IT, science, files and social media.
- Works on phones, in right-to-left languages, and on large screens.
- Optional left-bar layout, with categories and links in a bar down the side.

## Install

### Docker

With SearXNG's own [`docker-compose.yml`](https://github.com/searxng/searxng/tree/master/container):

```sh
cd /path/to/your/searxng          # the folder with docker-compose.yml
git clone https://github.com/sandyseacastle/safelight-searxng safelight
cp safelight/docker/docker-compose.override.yml .
docker compose up -d --build
```

For the left bar, set `SAFELIGHT_LAYOUT: sidebar` in `docker-compose.override.yml`. Rebuild whenever you update SearXNG:

```sh
docker compose build --pull && docker compose up -d
```

### Installed from source

Point `install/apply.sh` at SearXNG's static folder (the one with `themes/simple/sxng-ltr.min.css`), then restart SearXNG:

```sh
git clone https://github.com/sandyseacastle/safelight-searxng
cd safelight-searxng
sudo -H -u searxng sh install/apply.sh /usr/local/searxng/searxng-src/searx/static
sudo -H service uwsgi restart searxng
```

Add `--sidebar` for the left bar, or `--remove` to take Safelight out. Run it again after each SearXNG update.

### Browser userstyle

To use Safelight on any SearXNG instance, just for you: install [Stylus](https://github.com/openstyles/stylus), then open [`dist/safelight.user.css`](https://raw.githubusercontent.com/sandyseacastle/safelight-searxng/main/dist/safelight.user.css) (and [`dist/safelight-sidebar.user.css`](https://raw.githubusercontent.com/sandyseacastle/safelight-searxng/main/dist/safelight-sidebar.user.css) for the left bar). It only applies on SearXNG pages.

## Browser support

Current Firefox, Chrome, Edge and Safari. Tested against SearXNG 2026.12.12. If a newer SearXNG breaks something, please open an issue with a screenshot.

## Development

The stylesheet is in `src/`. Rebuild `dist/` after changing it:

```sh
pip install -r dev/requirements.txt
python3 scripts/build.py
```

`dev/up.sh` runs local SearXNG instances with offline sample results (search for `sourdough starter`):

```sh
git clone https://github.com/searxng/searxng ../searxng
pip install -r ../searxng/requirements.txt
sh dev/up.sh ../searxng   # stock on :8887, Safelight on :8888, left bar on :8889
python3 dev/shoot.py --url http://127.0.0.1:8888 --strict   # screenshot checks, as in CI
```

## Licence

[AGPL-3.0-or-later](LICENSE), like SearXNG. The fonts are under the SIL Open Font License 1.1.

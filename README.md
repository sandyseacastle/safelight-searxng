# Safelight for SearXNG

A warm, dark-first theme for [SearXNG](https://github.com/searxng/searxng), built for reading. Engine details stay out of the way until you want them, rarely used filters fold into one button, and results start right under the search box.

![Safelight results page in the dark style](screenshots/results-dark.png)

Safelight is a stylesheet laid over SearXNG's own *simple* theme. It does not touch SearXNG's templates or scripts, so every feature, keyboard shortcut and preference keeps working, and SearXNG's **Theme style** preference (auto, light, dark, black) picks between Safelight's styles.

## What's different

**A dark style that's easy on the eyes.** The dark style uses warm graphite instead of blue-black, with amber links and no pure white text. Brightness matters more than colour temperature at night, so the contrast is kept comfortable rather than maximal. Body text sits at 12:1, secondary text at 6.6:1. The light style uses a warm off-white page with classic blue links (15.5:1 and 7.5:1).

<details>
<summary>The light style, and the home page</summary>

![Safelight results page in the light style](screenshots/results-light.png)

![The home page in the dark style](screenshots/home-dark.png)

</details>

**Type chosen for reading.** Results, titles included, are set in [Atkinson Hyperlegible Next](https://www.brailleinstitute.org/freefont/), a typeface designed for low-vision readers, so they are quick to take in at a glance. [Newsreader](https://github.com/productiontype/Newsreader) is kept for the wordmark and page headings. Both fonts ship with the theme (145 KB together), so no page ever calls a font service.

**Quiet engine details.** Four small bars at the end of each address line show how many engines returned the result. The archive icon next to them opens the cached copy. Hover over the bars, or tab to the icon, to see the engine names.

![The engine bars, closed and opened](screenshots/indicators.png)

**Filters folded away.** Language, time range and SafeSearch sit behind one button in the search box. A dot on the button tells you when the time range isn't "Anytime".

<img src="screenshots/filters.png" alt="The filters panel opened from the search box" width="640">

**More of the page goes to results.** There are no favicons and no footer on results pages. "Engines cannot retrieve results" messages are small and kept to the sidebar. Addresses are shown the way SearXNG's *URL formatting: Pretty* preference writes them (`host › path › page`).

**Every category.** Images open in a side panel. Videos, news, maps, music, IT (packages and code), science papers, files and social media each have a layout for the information they carry.

![Video, news, science and IT results](screenshots/categories.png)

![An image with its details panel open](screenshots/images.png)

**Preferences you can scan.** Each setting is one row: its name and description on the left, the control on the right.

![The preferences page](screenshots/preferences.png)

**Phones, right-to-left languages, and large screens.** On phones the header stacks and the category row scrolls sideways. Arabic, Hebrew and Persian mirror the layout while addresses stay left to right. SearXNG's *Center alignment* preference is supported. From 2200 px wide, the text column and type grow.

![Safelight on phones: results, the home page in the light style, and images](screenshots/phones.png)

## The left-bar layout (optional)

The left-bar layout moves the categories, About and Preferences into a bar on the left. That frees the row the category tabs used, so results start about 40 px higher. Below 780 px of window height the bar shows icons only. From 1600 px wide it opens out, with labels beside the icons. On phones and on the home page the layout stays the same as the main one.

![The left-bar layout](screenshots/left-bar.png)

<details>
<summary>The left bar at 2560 × 1440, and the preferences page</summary>

![The left bar opened out at 2560 by 1440](screenshots/left-bar-2560.png)

![Preferences with the left bar, sections listed down the side](screenshots/left-bar-preferences.png)

</details>

## Install

There are three ways to use Safelight. On a SearXNG you run, add it to the instance (Docker or installed from source) so every visitor gets it. On any SearXNG, including public instances, you can also use it as a browser userstyle that only you see.

### Docker (official SearXNG image)

The image below is SearXNG's official image with Safelight added. With SearXNG's own [`docker-compose.yml`](https://github.com/searxng/searxng/tree/master/container):

```sh
cd /path/to/your/searxng          # the folder with docker-compose.yml
git clone https://github.com/sandyseacastle/safelight-searxng safelight
cp safelight/docker/docker-compose.override.yml .
docker compose up -d --build
```

For the left bar, set `SAFELIGHT_LAYOUT: sidebar` in `docker-compose.override.yml`.

The theme is added to the stylesheet of the SearXNG version the image is built from, so rebuild whenever you update SearXNG:

```sh
docker compose build --pull && docker compose up -d
```

Without Compose:

```sh
docker build -f docker/Dockerfile -t searxng-safelight .
docker build -f docker/Dockerfile --build-arg SAFELIGHT_LAYOUT=sidebar --build-arg SEARXNG_VERSION=latest -t searxng-safelight .
```

### Installed from source (`searxng.sh`, or any other install)

Point `install/apply.sh` at SearXNG's static folder, the one that contains `themes/simple/sxng-ltr.min.css`, then restart SearXNG. SearXNG reads its static files when it starts.

```sh
git clone https://github.com/sandyseacastle/safelight-searxng
cd safelight-searxng
sudo -H -u searxng sh install/apply.sh /usr/local/searxng/searxng-src/searx/static
sudo -H service uwsgi restart searxng
```

The script:

- appends Safelight to the end of `sxng-ltr.min.css` and `sxng-rtl.min.css`, after a `/* safelight:start */` marker, so running it again replaces the old copy instead of adding a second one
- copies the two fonts into `themes/simple/safelight-fonts/`
- deletes stale pre-compressed copies (`.gz`, `.br`) of those two stylesheets, which would otherwise still be served without the theme

Options:

```sh
sh install/apply.sh STATIC_DIR --sidebar   # with the left bar
sh install/apply.sh STATIC_DIR             # switch back to the main layout
sh install/apply.sh STATIC_DIR --remove    # take Safelight out; the stylesheets go back to exactly what they were
```

`searxng.sh instance update` resets SearXNG's files to the new version, which removes Safelight. Run `apply.sh` again after each update, then restart.

The script only needs `sh`, `sed`, `head`, `wc`, `grep`, `cat`, `cp` and `rm`. It has been tested with dash, bash and BusyBox.

### Browser userstyle (any instance, only for you)

1. Install [Stylus](https://github.com/openstyles/stylus) for Firefox, Chrome or Edge.
2. Open [`dist/safelight.user.css`](https://raw.githubusercontent.com/sandyseacastle/safelight-searxng/main/dist/safelight.user.css). Stylus offers to install it.
3. For the left bar, also install [`dist/safelight-sidebar.user.css`](https://raw.githubusercontent.com/sandyseacastle/safelight-searxng/main/dist/safelight-sidebar.user.css).

The userstyle checks for SearXNG's `<meta name="generator">` tag and changes nothing on other sites. It carries both fonts inline, so it is larger (about 310 KB). To keep it off other sites entirely, wrap its contents in `@-moz-document domain("search.example.org") { … }` with your instance's domain.

## Browser support

Safelight is written for current Firefox, Chrome, Edge and Safari. A few details use CSS `:has()` (Firefox 121+, Chrome and Edge 105+, Safari 15.4+): the dot on the filters button, the engine count in the engine card and the wordmark on the preferences page. Older browsers get the rest of the theme without them. The userstyle needs `:has()` to recognise SearXNG pages, so in older browsers it does nothing.

It has been tested against SearXNG 2026.12.12 (commit `24d2ed5`). SearXNG changes its markup from time to time; if a new version breaks something, please open an issue with a screenshot.

## Development

```text
src/              the stylesheet, in parts (build order is in scripts/build.py)
  tokens.css        colours and sizes for the light, dark and black styles
  layout-sidebar.css  the optional left bar
fonts/            the two fonts, subset (scripts/fonts.py rebuilds them)
dist/             built files: what users install (committed, checked by CI)
install/apply.sh  adds the theme to a SearXNG static folder
docker/           Dockerfile and Compose override
dev/              a local SearXNG with offline sample results, and checks
```

Build `dist/` after changing anything in `src/`:

```sh
pip install -r dev/requirements.txt
python3 scripts/build.py
```

### A local SearXNG to work against

Everything in `dev/` runs a real SearXNG with an offline sample engine (`dev/engine/safelight_fixtures.py`). The engine answers in every category, plus a no-results case with engine errors, so the whole theme can be checked without network access.

```sh
git clone https://github.com/searxng/searxng ../searxng
pip install -r ../searxng/requirements.txt
playwright install chromium

sh dev/up.sh ../searxng
#   http://127.0.0.1:8887  stock SearXNG, for comparison
#   http://127.0.0.1:8888  Safelight
#   http://127.0.0.1:8889  Safelight with the left bar
```

`dev/up.sh` rebuilds the theme and restarts the instances; run it again after each change. Search for `sourdough starter`, or `sourdough strater` for the no-results page.

Checks:

```sh
# screenshots of every page, style and screen size, into build/shots;
# fails on console errors, content wider than the window, or inner scrollbars
python3 dev/shoot.py --url http://127.0.0.1:8888 --strict
python3 dev/shoot.py --url http://127.0.0.1:8889 --out build/shots-sidebar --strict

# the userstyle on stock SearXNG must look the same as the installed theme
python3 dev/check_userstyle.py

# which rules set a property on an element (handy against SearXNG's own specificity)
python3 dev/who_sets.py "http://127.0.0.1:8888/search?q=sourdough" ".result .engines" display

# README screenshots
python3 dev/readme_shots.py
```

## Licence

Safelight is free software under the [GNU Affero General Public License v3.0 or later](LICENSE), the same licence as SearXNG. The fonts are under the SIL Open Font License 1.1 ([Atkinson Hyperlegible Next](fonts/OFL-AtkinsonHyperlegibleNext.txt), [Newsreader](fonts/OFL-Newsreader.txt)).

The sample results used in development and in these screenshots are made up, apart from three real science papers, which are summarised in our own words.

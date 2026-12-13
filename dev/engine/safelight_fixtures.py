# SPDX-License-Identifier: AGPL-3.0-or-later
"""Offline engine that returns fixed sample results.

It exists so a theme can be developed, tested and screenshotted against a real
SearXNG instance without network access. Several copies of this engine are
configured by ``dev/run.py`` under the names of real engines (wikipedia,
duckduckgo, ...). Each sample result lists the engines that "found" it, so the
merged results show realistic engine counts.

The query ``sourdough strater`` (note the typo) returns no results: one engine
offers a correction and three engines report errors, which exercises the
"no results" page and the engine messages.

Everything here is sample content. Places, tracks, posts, packages and
repositories are made up; the three science papers are real publications,
summarised in our own words.
"""

from datetime import datetime
import time

from searx.exceptions import (
    SearxEngineAccessDeniedException,
    SearxEngineCaptchaException,
    SearxEngineTooManyRequestsException,
)
from searx.result_types import EngineResults
from searx.weather import DateTime

engine_type = "offline"
categories = ["general"]
paging = True
timeout = 2.0
# some sample engines reuse names of real engines that SearXNG has language data for
language_support = True
time_range_support = True
safesearch = True

# Set per engine in settings.yml
media_url = "http://127.0.0.1:8901"
fail_with = ""  # "", "access denied", "captcha", "too many requests", "timeout"

TYPO = "sourdough strater"


def _m(name: str) -> str:
    return f"{media_url}/{name}"


# --------------------------------------------------------------------------
# general
# --------------------------------------------------------------------------
GENERAL = [
    dict(url="https://en.wikipedia.org/wiki/Sourdough", title="Sourdough - Wikipedia",
         content="Sourdough is bread made by the fermentation of dough using wild lactobacillaceae and yeast. "
                 "A sourdough starter is the culture of flour and water used to leaven the bread, kept alive by regular feeding.",
         engines=["wikipedia", "duckduckgo", "brave", "startpage"]),
    dict(url="https://www.kingarthurbaking.com/recipes/sourdough-starter-recipe", title="Sourdough Starter Recipe | King Arthur Baking",
         content="Create your own sourdough starter from flour and water, then feed it daily until it's bubbly and ready to bake with.",
         engines=["duckduckgo", "brave", "startpage"]),
    dict(url="https://www.theperfectloaf.com/guides/how-to-make-a-sourdough-starter/", title="How to Make a Sourdough Starter From Scratch",
         content="A step-by-step guide to making a sourdough starter with just flour and water, including what to look for each day and how to keep it healthy.",
         engines=["brave", "duckduckgo"]),
    dict(url="https://en.wikipedia.org/wiki/Pre-ferment", title="Pre-ferment - Wikipedia",
         content="A pre-ferment is a fermentation starter used in indirect methods of bread making. It may also be called mother dough.",
         engines=["wikipedia", "duckduckgo"]),
    dict(url="https://www.reddit.com/r/Sourdough/", title="r/Sourdough - Reddit",
         content="A community for bakers to share loaves, swap tips and troubleshoot a sluggish starter.",
         engines=["brave"]),
    dict(url="https://en.wikibooks.org/wiki/Cookbook:Sourdough_Starter", title="Cookbook:Sourdough Starter - Wikibooks, open books for an open world",
         content="A basic sourdough starter made from flour and water, with notes on feeding and storage.",
         engines=["duckduckgo"]),
    dict(url="https://en.wikipedia.org/wiki/Fructilactobacillus_sanfranciscensis", title="Fructilactobacillus sanfranciscensis - Wikipedia",
         content="A species of lactic acid bacteria commonly found in sourdough starter cultures, named after the city known for its sourdough bread.",
         engines=["wikipedia", "brave"]),
    dict(url="https://en.wiktionary.org/wiki/sourdough", title="sourdough - Wiktionary, the free dictionary",
         content="Dough containing active yeast and bacteria, kept to start fermentation in a new batch of bread; bread made this way.",
         engines=["duckduckgo", "brave"]),
    dict(url="https://www.reddit.com/r/Breadit/", title="r/Breadit - Reddit",
         content="Home bakers share every kind of bread, from sandwich loaves to long-fermented sourdough.",
         engines=["startpage"]),
]
SUGGESTIONS = ["sourdough starter ratio", "sourdough discard recipes", "rye sourdough starter", "sourdough starter not rising"]

# --------------------------------------------------------------------------
# images
# --------------------------------------------------------------------------
IMAGES = [
    ("boule-wide", "Round sourdough loaf on a wooden board", "commons.wikimedia.org", "1600 x 1067", "312.4 KB", ["wikicommons.images", "bing images"]),
    ("jar-tall", "Sourdough starter in a glass jar", "commons.wikimedia.org", "1600 x 2000", "412.7 KB", ["wikicommons.images", "bing images"]),
    ("slice-wide", "Open crumb of a sourdough slice", "www.flickr.com", "2048 x 1536", "1.1 MB", ["flickr"]),
    ("batard-square", "Scored loaf before baking", "unsplash.com", "1800 x 1800", "640.2 KB", ["unsplash", "bing images"]),
    ("batard-wide", "Two oval loaves cooling", "www.pexels.com", "2400 x 1500", "880.0 KB", ["bing images"]),
    ("jar-tall2", "Bubbly starter after feeding", "www.flickr.com", "1200 x 1600", "356.9 KB", ["flickr", "bing images"]),
    ("boule-basket", "Loaf in a proofing basket", "pixabay.com", "1920 x 1536", "702.3 KB", ["bing images"]),
    ("slice-square", "Toasted sourdough slice", "unsplash.com", "1600 x 1600", "498.1 KB", ["unsplash"]),
    ("boule-dark", "Dark crust boule", "commons.wikimedia.org", "1024 x 768", "188.6 KB", ["wikicommons.images"]),
    ("jar-tall3", "Starter jar with a rubber band mark", "www.pexels.com", "1080 x 1350", "250.4 KB", ["bing images"]),
    ("batard-shelf", "Bakery shelf of sourdough", "www.flickr.com", "1500 x 1000", "410.0 KB", ["flickr"]),
    ("boule-square", "Small rye boule", "pixabay.com", "1200 x 1200", "300.7 KB", ["bing images"]),
    ("slice-wide2", "Sourdough crumb close-up", "commons.wikimedia.org", "2100 x 1500", "960.3 KB", ["wikicommons.images"]),
    ("batard-wide2", "Loaf with wheat-ear scoring", "unsplash.com", "1600 x 1200", "540.8 KB", ["unsplash", "bing images"]),
]

# --------------------------------------------------------------------------
# videos
# --------------------------------------------------------------------------
VIDEOS = [
    dict(url="https://www.youtube.com/watch?v=sXk7Qm2pL0e", title="Sourdough starter from scratch, day by day", author="Crumb & Crust",
         publishedDate=datetime(2026, 11, 2), length="12:04", thumb="v-jar", views="41,200",
         content="Follow one starter from the first mix of flour and water to its first loaf, with what to look for on each day.",
         engines=["youtube", "dailymotion", "peertube"]),
    dict(url="https://vimeo.com/902114387", title="Feeding schedules for a healthy starter", author="Flour Notes",
         publishedDate=datetime(2026, 10, 18), length="7:31", thumb="v-boule", views="8,950",
         content="Comparing once-a-day and twice-a-day feeds, and how temperature changes the timing.",
         engines=["vimeo", "youtube"]),
    dict(url="https://www.youtube.com/watch?v=Hc3d9wQe1Zt", title="Why isn't my sourdough starter rising?", author="The Weekend Baker",
         publishedDate=datetime(2026, 9, 9), length="9:48", thumb="v-slice", views="126,000",
         content="Five common reasons a starter stays flat, from cold kitchens to chlorinated water.",
         engines=["youtube", "dailymotion", "vimeo", "peertube"]),
    dict(url="https://tilvids.com/w/3hFq9TzR2bY", title="Rye or wheat? Two starters side by side", author="Proof Kitchen",
         publishedDate=datetime(2026, 8, 27), length="15:20", thumb="v-batard", views="2,310",
         content="Two jars, two flours, one week: how fast each rises and how the bread tastes.",
         engines=["peertube"]),
    dict(url="https://www.dailymotion.com/video/x9k2t7a", title="Keeping a starter in the fridge between bakes", author="Hearth Club",
         publishedDate=datetime(2026, 7, 3), length="4:12", thumb="v-jar2", views="5,640",
         content="How to slow a starter down for the week and wake it up before baking day.",
         engines=["dailymotion"]),
]

# --------------------------------------------------------------------------
# news (made-up outlets)
# --------------------------------------------------------------------------
NEWS = [
    dict(url="https://www.bakeweekly.com/news/winter-starter-swaps", title="Winter starter swaps are filling community fridges",
         publishedDate=datetime(2026, 12, 13, 8, 40), thumb="n-jar",
         content="Neighbours are leaving jars of sourdough starter in shared fridges for anyone to take, with feeding notes taped to the lids.",
         engines=["bing news", "duckduckgo news", "qwant news"]),
    dict(url="https://www.thefooddesk.com/2026/12/what-lives-in-your-starter", title="What lives in a sourdough starter? Bakers send their jars to the lab",
         publishedDate=datetime(2026, 12, 12, 17, 5), thumb="n-slice",
         content="A citizen-science project asks home bakers to mail in a spoonful of starter so researchers can map the microbes in it.",
         engines=["bing news", "yahoo news"]),
    dict(url="https://northsidegazette.com/community/library-starter-shelf", title="Local library adds a sourdough starter to its lending shelf",
         publishedDate=datetime(2026, 12, 10, 11, 20), thumb="n-boule",
         content="Borrowers can take home a small portion of the library's starter, along with a printed guide to keeping it alive.",
         engines=["qwant news"]),
    dict(url="https://www.kitchenlab.org/blog/starter-hydration-experiment", title="Wetter starters rose faster in a home-baker experiment",
         publishedDate=datetime(2026, 12, 8, 9, 0), thumb="n-jar2",
         content="Volunteers kept two starters at different hydrations for a month and logged how quickly each one doubled.",
         engines=["duckduckgo news", "bing news"]),
    dict(url="https://www.homecookreview.com/features/family-starter-turns-100", title="A family starter turns 100, and still bakes every Sunday",
         publishedDate=datetime(2026, 12, 5, 7, 30), thumb="n-batard",
         content="Four generations have fed the same starter, which has moved house six times in a coffee tin.",
         engines=["yahoo news"]),
]

# --------------------------------------------------------------------------
# map (made-up places)
# --------------------------------------------------------------------------
PLACES = [
    ("Mill Lane Bakery", 4821937710, "14", "Mill Lane", "41020", "Tu-Sa 07:00-15:00", "https://www.millanebakery.com", 51.5072, -0.1276),
    ("The Starter Shop", 7730241185, "3", "Harbour Row", "41012", "Mo-Fr 08:00-18:00", "https://www.thestartershop.com", 51.5101, -0.1340),
    ("Riverside Loaf Co.", 9915602437, "88", "Quay Street", "41007", "Sa-Su 08:00-13:00", "https://www.riversideloaf.com", 51.5033, -0.1195),
]

# --------------------------------------------------------------------------
# music (made-up artists)
# --------------------------------------------------------------------------
MUSIC = [
    dict(url="https://theproofingdrawer.bandcamp.com/track/sourdough", title="Sourdough", author="The Proofing Drawer", length="3:42", thumb="m-boule",
         content="A folk song about a starter handed down through three kitchens.", engines=["bandcamp", "soundcloud"]),
    dict(url="https://soundcloud.com/hearth-radio/starter-live", title="Starter (Live at Hearth Hall)", author="Hearth Radio", length="5:18", thumb="m-jar",
         content="Recorded at a bakery open night, with the mixer running in the background.", engines=["soundcloud"]),
    dict(url="https://www.mixcloud.com/kitchentapes/rise-and-fold/", title="Rise & Fold, a slow morning mix", author="Kitchen Tapes", length="58:10", thumb="m-batard",
         content="An hour of quiet music for a long bake day.", engines=["mixcloud"]),
    dict(url="https://www.youtube.com/watch?v=Lb8cRu2mQ4w", title="Sourdough Bread", author="Loafers Club", length="2:57", thumb="m-slice",
         content="Official audio for the opening track from the album Crumb.", engines=["bandcamp", "mixcloud"]),
    dict(url="https://weekendbakers.bandcamp.com/track/feed-me-at-nine", title="Feed Me at Nine", author="The Weekend Bakers", length="4:05", thumb="m-jar2",
         content="A sourdough starter asks politely, then less politely, to be fed.", engines=["bandcamp"]),
]

# --------------------------------------------------------------------------
# it (made-up packages and repository)
# --------------------------------------------------------------------------
CODE_LINES = [
    (12, "def dough_hydration(flour_g, water_g, starter_g, starter_hydration=1.0):"),
    (13, '    """Total hydration, counting the flour and water in the starter."""'),
    (14, "    starter_flour = starter_g / (1 + starter_hydration)"),
    (15, "    starter_water = starter_g - starter_flour"),
    (16, "    total_flour = flour_g + starter_flour"),
    (17, "    total_water = water_g + starter_water"),
    (18, "    return total_water / total_flour"),
]

# --------------------------------------------------------------------------
# science (real papers, our own summaries)
# --------------------------------------------------------------------------
PAPERS = [
    dict(url="https://elifesciences.org/articles/61644", title="The diversity and function of sourdough starter microbiomes",
         authors=["Landis EA", "Oliverio AM", "McKenney EA", "et al."], journal="eLife", volume="10", year=2021, doi="10.7554/eLife.61644",
         content="Surveys hundreds of home sourdough starters from around the world and links the bacteria and yeasts in them to how each starter smells and rises.",
         pdf=True, engines=["semantic scholar", "crossref", "pubmed"]),
    dict(url="https://www.sciencedirect.com/science/article/abs/pii/S0924224404001372", title="The sourdough microflora: biodiversity and metabolic interactions",
         authors=["De Vuyst L", "Neysens P"], journal="Trends in Food Science & Technology", volume="16", year=2005, doi="",
         content="Reviews which lactic acid bacteria and yeasts turn up in sourdoughs and how they interact while the dough ferments.",
         pdf=False, engines=["google scholar", "crossref"]),
    dict(url="https://www.sciencedirect.com/science/article/abs/pii/S0168160518305701", title="Lifestyles of sourdough lactobacilli: do they matter for microbial ecology and bread quality?",
         authors=["Gänzle MG", "Zheng J"], journal="International Journal of Food Microbiology", volume="302", year=2019, doi="",
         content="Looks at where sourdough lactobacilli come from and how their way of life decides which strains take over a starter, and what that means for the bread.",
         pdf=False, engines=["semantic scholar", "pubmed"]),
]

# --------------------------------------------------------------------------
# social media (made-up posts and accounts)
# --------------------------------------------------------------------------
SOCIAL = [
    dict(url="https://lemmy.world/c/sourdough", title="Sourdough", metadata="12,480 subscribers | 3,102 posts | 640 active users",
         content="A community for sourdough bakers: starters, loaves, crumb shots and troubleshooting.", engines=["lemmy communities", "mastodon hashtags"]),
    dict(url="https://lemmy.world/post/21839940", title="My 10-year-old starter after a week in the fridge", metadata="c/sourdough | 214 upvotes | 37 comments",
         content="Fed it twice at room temperature and it doubled in five hours. Photos of the jar and the first loaf in the post.", engines=["lemmy posts"]),
    dict(url="https://mastodon.social/@crumbcrust", title="Crumb & Crust (@crumbcrust@mastodon.social)", metadata="4,210 followers",
         content="Home baker posting a loaf most weekends, plus the occasional starter rescue.", engines=["mastodon users"]),
    dict(url="https://mastodon.social/tags/sourdough", title="#sourdough", metadata="1,284 posts this week | 412 people",
         content="Recent posts tagged #sourdough across the fediverse.", engines=["mastodon hashtags", "lemmy communities"]),
    dict(url="https://programming.dev/post/9927315", title="Rye starter smells like nail polish. Is it ruined?", metadata="c/breadit | 88 upvotes | 19 comments",
         content="Most replies say it is just hungry: feed it more often and keep it a little warmer.", engines=["lemmy posts"]),
]

# engine name -> (category, shortcut, fail_with)
ENGINES = {
    "wikipedia": ("general", "wp", ""), "duckduckgo": ("general", "ddg", ""), "brave": ("general", "br", ""),
    "startpage": ("general", "sp", ""), "google": ("general", "go", "access denied"), "qwant": ("general", "qw", "timeout"),
    "mojeek": ("general", "mjk", "captcha"),
    "bing images": ("images", "bii", ""), "wikicommons.images": ("images", "wci", ""), "flickr": ("images", "fl", ""), "unsplash": ("images", "us", ""),
    "youtube": ("videos", "yt", ""), "vimeo": ("videos", "vm", ""), "dailymotion": ("videos", "dm", ""), "peertube": ("videos", "ptb", ""),
    "bing news": ("news", "bin", ""), "duckduckgo news": ("news", "ddn", ""), "qwant news": ("news", "qwn", ""), "yahoo news": ("news", "yhn", ""),
    "openstreetmap": ("map", "osm", ""), "photon": ("map", "ph", ""),
    "bandcamp": ("music", "bc", ""), "soundcloud": ("music", "sc", ""), "mixcloud": ("music", "mc", ""),
    "npm": ("it", "npm", ""), "pypi": ("it", "pypi", ""), "github code": ("it", "ghc", ""), "stackoverflow": ("it", "st", ""),
    "semantic scholar": ("science", "se", ""), "crossref": ("science", "cr", ""), "pubmed": ("science", "pub", ""), "google scholar": ("science", "gos", ""),
    "wikicommons.files": ("files", "wcf", ""), "solidtorrents": ("files", "solid", ""), "bt4g": ("files", "bt4g", ""),
    "lemmy communities": ("social media", "lec", ""), "lemmy posts": ("social media", "lep", ""),
    "mastodon users": ("social media", "mau", ""), "mastodon hashtags": ("social media", "mah", ""),
}


def _general(res, me):
    for r in GENERAL:
        if me in r["engines"]:
            res.append({k: v for k, v in r.items() if k != "engines"})
    if me == "wikipedia":
        res.append({
            "infobox": "Sourdough",
            "id": "https://en.wikipedia.org/wiki/Sourdough",
            "content": "Bread made by fermenting dough with wild lactic acid bacteria and yeast, which gives it a tangy flavour and a chewy crumb.",
            "img_src": _m("infobox-boule.svg"),
            "attributes": [{"label": "Type", "value": "Bread"}, {"label": "Main ingredients", "value": "Flour, water"}],
            "urls": [{"title": "Wikipedia", "url": "https://en.wikipedia.org/wiki/Sourdough"},
                     {"title": "Wikidata", "url": "https://www.wikidata.org/wiki/Q1025010"}],
        })
        for s in SUGGESTIONS:
            res.append({"suggestion": s})


def _images(res, me):
    for slug, title, source, resolution, size, engines in IMAGES:
        if me in engines:
            res.append({
                "template": "images.html", "url": f"https://{source}/photo/{slug}", "title": title,
                "content": f"{title}. Sample image for theme testing.", "img_src": _m(f"{slug}.svg"),
                "thumbnail_src": _m(f"{slug}.svg"), "resolution": resolution, "img_format": "svg", "filesize": size,
                "source": source,
            })


def _videos(res, me):
    for v in VIDEOS:
        if me in v["engines"]:
            res.append({"template": "videos.html", "url": v["url"], "title": v["title"], "content": v["content"],
                        "thumbnail": _m(f"{v['thumb']}.svg"), "length": v["length"], "publishedDate": v["publishedDate"],
                        "author": v["author"], "views": v["views"], "iframe_src": _m("player.html")})


def _news(res, me):
    for n in NEWS:
        if me in n["engines"]:
            res.append({"url": n["url"], "title": n["title"], "content": n["content"],
                        "publishedDate": n["publishedDate"], "thumbnail": _m(f"{n['thumb']}.svg")})


def _map(res, me):
    for name, osm_id, number, road, postcode, hours, site, lat, lon in PLACES:
        res.append({
            "template": "map.html", "title": name, "url": f"https://www.openstreetmap.org/node/{osm_id}", "content": "",
            "address": {"name": name, "house_number": number, "road": road, "locality": "Easton", "postcode": postcode},
            "address_label": "Address",
            "links": [{"label": "Website", "url": site, "url_label": site.replace("https://", "")}],
            "data": [{"label": "Opening hours", "value": hours, "key": "opening_hours"}],
            "latitude": lat, "longitude": lon,
            "boundingbox": [str(lat - 0.001), str(lat + 0.001), str(lon - 0.001), str(lon + 0.001)],
        })


def _music(res, me):
    for t in MUSIC:
        if me in t["engines"]:
            res.append({"url": t["url"], "title": t["title"], "content": t["content"], "author": t["author"],
                        "length": t["length"], "thumbnail": _m(f"{t['thumb']}.svg"), "iframe_src": _m("player.html")})


def _it(res, me):
    if me == "npm":
        res.append({"template": "packages.html", "url": "https://www.npmjs.com/package/levain-calc", "title": "levain-calc",
                    "content": "Works out flour, water and starter amounts for a target dough hydration.",
                    "package_name": "levain-calc", "version": "2.4.1", "maintainer": "crumbworks",
                    "publishedDate": datetime(2026, 10, 2), "tags": ["baking", "sourdough", "calculator"],
                    "license_name": "MIT", "homepage": "https://crumbworks.example.org/levain-calc",
                    "source_code_url": "https://github.com/crumbworks/levain-calc"})
    if me == "github code":
        res.add(res.types.Code(url="https://github.com/crumbworks/starter-tools/blob/main/hydration.py", title="hydration.py",
                               repository="https://github.com/crumbworks/starter-tools", codelines=CODE_LINES,
                               code_language="python", filename="hydration.py"))
    if me in ("stackoverflow", "npm"):
        res.append({"url": "https://stackoverflow.com/questions/79214406/rounding-bakers-percentages-in-a-recipe-scaler",
                    "title": "Rounding baker's percentages in a recipe scaler",
                    "content": "When I scale a sourdough recipe, rounding each ingredient to the gram changes the final hydration. "
                               "Should I round flour first and derive the rest?"})
    if me == "pypi":
        res.append({"template": "packages.html", "url": "https://pypi.org/project/starter-feed/", "title": "starter-feed",
                    "content": "Command-line reminders for starter feeds, with a hydration calculator built in.",
                    "package_name": "starter-feed", "version": "0.9.3", "maintainer": "hearthlab",
                    "publishedDate": datetime(2026, 8, 19), "tags": ["cli", "baking"], "license_name": "Apache-2.0",
                    "source_code_url": "https://codeberg.org/hearthlab/starter-feed"})


def _science(res, me):
    for p in PAPERS:
        if me in p["engines"]:
            res.add(res.types.Paper(
                url=p["url"], title=p["title"], content=p["content"], authors=p["authors"], journal=p["journal"],
                volume=p["volume"], doi=p["doi"], date_of_publication=DateTime(datetime(p["year"], 1, 1)),
                pdf_url=(p["url"] + "/pdf") if p["pdf"] else "", html_url=p["url"]))


def _files(res, me):
    if me == "wikicommons.files":
        res.add(res.types.File(url="https://commons.wikimedia.org/wiki/File:Sourdough_starter_time-lapse.webm",
                               title="File:Sourdough starter time-lapse.webm",
                               content="A starter doubling over eight hours, filmed every five minutes.",
                               author="Breadlab", filename="Sourdough_starter_time-lapse.webm", size="18.2 MB",
                               time="2024-03-12", mimetype="video/webm"))
        res.add(res.types.File(url="https://commons.wikimedia.org/wiki/File:Sourdough_feeding_log.pdf",
                               title="File:Sourdough feeding log.pdf",
                               content="A printable two-week log for recording feeds, temperature and rise.",
                               author="Hearthkeeper", filename="Sourdough_feeding_log.pdf", size="240 KB",
                               time="2023-11-02", mimetype="application/pdf"))
    if me in ("solidtorrents", "bt4g"):
        res.append({"template": "torrent.html", "url": "https://archive.org/details/homebreadbaking1912",
                    "title": "Home Bread Baking (1912), public domain scan",
                    "content": "A scanned household guide to bread, including an early method for keeping a sourdough starter.",
                    "seed": 42, "leech": 3, "filesize": "48.6 MB", "files": 6,
                    "magnetlink": "magnet:?xt=urn:btih:0000000000000000000000000000000000000000",
                    "torrentfile": "https://archive.org/download/homebreadbaking1912/homebreadbaking1912_archive.torrent"})
    if me == "solidtorrents":
        res.append({"template": "torrent.html", "url": "https://archive.org/details/breadpastrycollection",
                    "title": "Bread and Pastry Recipe Collection (CC BY-SA)",
                    "content": "Community-written recipes, with a long chapter on sourdough.",
                    "seed": 18, "leech": 1, "filesize": "1.2 GB", "files": 214,
                    "magnetlink": "magnet:?xt=urn:btih:1111111111111111111111111111111111111111",
                    "torrentfile": "https://archive.org/download/breadpastrycollection/breadpastrycollection_archive.torrent"})


def _social(res, me):
    for s in SOCIAL:
        if me in s["engines"]:
            res.append({k: v for k, v in s.items() if k != "engines"})


HANDLERS = {"general": _general, "images": _images, "videos": _videos, "news": _news, "map": _map,
            "music": _music, "it": _it, "science": _science, "files": _files, "social media": _social}


def search(query, params):  # pylint: disable=unused-argument
    me = globals().get("name", "")
    res = EngineResults()
    if params.get("pageno", 1) > 1:
        return res
    if query.strip().lower() == TYPO:
        if fail_with == "access denied":
            raise SearxEngineAccessDeniedException(suspended_time=0)
        if fail_with == "captcha":
            raise SearxEngineCaptchaException(suspended_time=0)
        if fail_with == "too many requests":
            raise SearxEngineTooManyRequestsException(suspended_time=0)
        if fail_with == "timeout":
            time.sleep(timeout + 0.5)
        if me == "duckduckgo":
            res.append({"correction": "sourdough starter"})
        return res
    if fail_with:
        return res
    category = (globals().get("categories") or ["general"])[0]
    HANDLERS.get(category, _general)(res, me)
    return res

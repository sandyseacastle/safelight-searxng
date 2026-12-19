# Changelog

## Unreleased

- Result titles use Atkinson Hyperlegible Next instead of Newsreader, so they read more easily at a glance
- The dark styles' accent (links, buttons, engine bars) moves from yellow amber to a warmer, slightly redder copper (`#f4a672`, 9.2:1 on the page)
- The highlight on a selected result no longer covers the top of the next result, and keeps its rounded corners on videos, news, map, music, social media and files
- Engine details on the preferences page open beside the engine's name (below it in narrow windows) and are no longer cut off
- The footer is no longer cut off at the bottom of long pages
- The empty suggestions box no longer shows under the search box before there are suggestions
- The preferences URLs and hash on the Cookies tab show as single fields, and their headings match the other settings
- The preferences page no longer grows wider than the window on the Engines and Cookies tabs
- Science results show at most two lines of authors (and of any other detail), so papers by large collaborations stay readable
- In the left-bar layout, results are centred in the space beside the bar at every width, not only from 1600 px
- The engines table fits its columns: the response-time bar loses SearXNG's 4rem of left padding (which also put the bars off their scale), headings wrap when space is short, and in the left-bar layout the preferences page is wider on large windows
- On windows 1100 px and wider the engines table no longer scrolls, so error and timing details on the last rows and columns are not cut off
- Every row of the engines table now highlights on hover, not only every other one
- In the left-bar layout, the preferences, about and stats titles have more room above them

## 1.0.0 (2026-12-13)

First release.

- Dark, light and black styles that follow SearXNG's *Theme style* preference
- Atkinson Hyperlegible Next and Newsreader, bundled (no font service)
- Engine bars and cached-copy icon on each result, with engine names on hover or focus
- Language, time range and SafeSearch folded into one button in the search box
- Layouts for images (with the details panel), videos, news, map, music, IT, science, files and social media
- Preferences laid out one setting per row
- Phones, right-to-left languages, SearXNG's *Center alignment* preference, and larger type from 2200 px wide
- Optional left-bar layout
- Install script for any SearXNG static folder, a Dockerfile and Compose override for the official image, and Stylus userstyles

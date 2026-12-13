#!/bin/sh
# SPDX-License-Identifier: AGPL-3.0-or-later
#
# Add Safelight to a SearXNG installation, or take it out again.
#
#   sh install/apply.sh STATIC_DIR [--sidebar | --remove]
#
# STATIC_DIR is SearXNG's static folder, the one that contains
# themes/simple/sxng-ltr.min.css. In the official container it is
# /usr/local/searxng/searx/static.
#
# The script:
#   - copies safelight.css, safelight-sidebar.css and the fonts next to
#     SearXNG's own stylesheet (themes/simple/)
#   - appends Safelight to the end of sxng-ltr.min.css and sxng-rtl.min.css,
#     between marker comments, so running it again replaces the old copy
#   - deletes the pre-compressed .gz/.br copies of those two files, which
#     would otherwise still be served without Safelight
#
# Restart SearXNG afterwards: it indexes its static files at start-up.

set -eu

usage() {
    echo "usage: sh $0 STATIC_DIR [--sidebar | --remove]" >&2
    exit 2
}

[ $# -ge 1 ] || usage
STATIC=$1
shift
MODE=base
if [ $# -ge 1 ]; then
    case "$1" in
        --sidebar) MODE=sidebar ;;
        --remove) MODE=remove ;;
        *) usage ;;
    esac
fi

HERE=$(cd "$(dirname "$0")/.." && pwd)
SIMPLE="$STATIC/themes/simple"
START='/* safelight:start */'
END_RE='safelight:start'

if [ ! -f "$SIMPLE/sxng-ltr.min.css" ]; then
    echo "error: $SIMPLE/sxng-ltr.min.css not found; is $STATIC SearXNG's static folder?" >&2
    exit 1
fi
if [ "$MODE" != remove ] && [ ! -f "$HERE/dist/safelight.css" ]; then
    echo "error: $HERE/dist/safelight.css not found" >&2
    exit 1
fi

for name in sxng-ltr.min.css sxng-rtl.min.css; do
    css="$SIMPLE/$name"
    [ -f "$css" ] || continue
    tmp="$css.safelight-tmp"
    # keep the stock stylesheet: everything before the newline that precedes our marker,
    # so taking Safelight out leaves the file exactly as it was
    if grep -q "$END_RE" "$css"; then
        sed "/$END_RE/,\$d" "$css" > "$tmp.part"
        size=$(wc -c < "$tmp.part")
        head -c "$((size - 1))" "$tmp.part" > "$tmp"
        rm -f "$tmp.part"
    else
        cat "$css" > "$tmp"
    fi
    if [ "$MODE" != remove ]; then
        {
            printf '\n%s\n' "$START"
            cat "$HERE/dist/safelight.css"
            if [ "$MODE" = sidebar ]; then
                cat "$HERE/dist/safelight-sidebar.css"
            fi
        } >> "$tmp"
    fi
    # replace in place so ownership and permissions stay as they were
    cat "$tmp" > "$css"
    rm -f "$tmp" "$css.gz" "$css.br"
done

if [ "$MODE" = remove ]; then
    rm -rf "$SIMPLE/safelight-fonts" "$SIMPLE/safelight.css" "$SIMPLE/safelight-sidebar.css"
    echo "Safelight removed from $SIMPLE. Restart SearXNG."
else
    rm -rf "$SIMPLE/safelight-fonts"
    cp -R "$HERE/dist/safelight-fonts" "$SIMPLE/safelight-fonts"
    cp "$HERE/dist/safelight.css" "$HERE/dist/safelight-sidebar.css" "$SIMPLE/"
    echo "Safelight ($MODE) added to $SIMPLE. Restart SearXNG."
fi

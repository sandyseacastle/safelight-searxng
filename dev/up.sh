#!/bin/sh
# Rebuild Safelight and (re)start three local test instances:
#   http://127.0.0.1:8887  stock SearXNG, for comparison
#   http://127.0.0.1:8888  Safelight
#   http://127.0.0.1:8889  Safelight with the left bar
#
#   sh dev/up.sh /path/to/searxng-checkout [stock|safelight|sidebar ...]
#
# SearXNG reads its static files once at start-up, so every CSS change
# needs a restart; this script does that. Logs go to build/logs/.
set -eu
SX=${1:?usage: sh dev/up.sh /path/to/searxng [variants]}
shift
VARIANTS=${*:-stock safelight sidebar}
HERE=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$HERE/build/logs"

port_of() {
    case "$1" in stock) echo 8887 ;; safelight) echo 8888 ;; sidebar) echo 8889 ;; esac
}
flag_of() {
    case "$1" in stock) echo --stock ;; safelight) echo "" ;; sidebar) echo --sidebar ;; esac
}

for v in $VARIANTS; do
    port=$(port_of "$v")
    pkill -f "dev/run.py --searxng .* --port $port" 2>/dev/null || true
done
sleep 1
# Build the theme and the sample media once, here. The instances start side by side, and
# two builds at once clash: each empties dist/safelight-fonts/ while the other reads it.
python3 "$HERE/scripts/build.py" > "$HERE/build/logs/build.log"
[ -f "$HERE/dev/media/player.html" ] || python3 "$HERE/dev/make_media.py" > "$HERE/build/logs/media.log"
for v in $VARIANTS; do
    port=$(port_of "$v")
    # shellcheck disable=SC2046
    nohup python3 "$HERE/dev/run.py" --searxng "$SX" $(flag_of "$v") --no-build --port "$port" \
        > "$HERE/build/logs/$v.log" 2>&1 &
done
for v in $VARIANTS; do
    port=$(port_of "$v")
    i=0
    until curl -s -o /dev/null "http://127.0.0.1:$port/healthz" || [ $i -ge 60 ]; do
        sleep 1
        i=$((i + 1))
    done
    code=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$port/" || true)
    printf '%-10s http://127.0.0.1:%s/ %s\n' "$v" "$port" "$code"
    if [ "$code" != 200 ]; then
        echo "$v did not start; the end of build/logs/$v.log:" >&2
        tail -n 20 "$HERE/build/logs/$v.log" >&2
        failed=1
    fi
done
exit "${failed:-0}"

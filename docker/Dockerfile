# SearXNG's official image with Safelight added.
#
# From the root of this repository:
#   docker build -f docker/Dockerfile -t searxng-safelight .
#   docker build -f docker/Dockerfile --build-arg SAFELIGHT_LAYOUT=sidebar -t searxng-safelight .
#
# Rebuild whenever you update SearXNG: the theme is added to the stylesheet
# of the SearXNG version this image is built from.
#   docker build --pull -f docker/Dockerfile -t searxng-safelight .

ARG SEARXNG_VERSION=latest
FROM docker.io/searxng/searxng:${SEARXNG_VERSION}

# "top" (category tabs under the search box) or "sidebar" (the left bar)
ARG SAFELIGHT_LAYOUT=top

COPY --chown=977:977 dist/ /usr/local/safelight/dist/
COPY --chown=977:977 install/apply.sh /usr/local/safelight/install/apply.sh

RUN set -eu; \
    if [ "$SAFELIGHT_LAYOUT" = sidebar ]; then layout=--sidebar; else layout=; fi; \
    sh /usr/local/safelight/install/apply.sh /usr/local/searxng/searx/static $layout

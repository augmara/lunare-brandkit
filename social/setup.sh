#!/bin/bash
# One-time setup on a Mac: installs what make_posts.py needs, then checks it.
# Python packages go in .venv/ inside the repo, so the system Python is left alone.
set -e
cd "$(dirname "$0")/.."
command -v brew >/dev/null || { echo "Install Homebrew first: https://brew.sh"; exit 1; }
brew list librsvg >/dev/null 2>&1 || brew install librsvg
brew list imagemagick >/dev/null 2>&1 || brew install imagemagick
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/python -m pip install --quiet --upgrade fonttools brotli
command -v rsvg-convert >/dev/null && command -v magick >/dev/null && .venv/bin/python -c "import fontTools, brotli" \
  && echo "Ready. Try: python3 -I social/make_posts.py social/campaigns/example.json"

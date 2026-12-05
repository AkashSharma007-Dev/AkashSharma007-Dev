#!/bin/sh
# Download the brand fonts (Baloo 2 and Mukta, Fontsource 5.3.0) from the npm
# registry into a folder that tools/render.py reads with --fonts.
# Usage: sh tools/get_fonts.sh [folder]   (default /tmp/rkt-fonts); prints the folder.
set -eu
ROOT="${1:-/tmp/rkt-fonts}"
mkdir -p "$ROOT/baloo" "$ROOT/mukta"
cd "$ROOT"
if [ ! -f baloo/package/800.css ] || [ ! -f mukta/package/700.css ]; then
  npm pack --silent @fontsource/baloo-2@5.3.0 @fontsource/mukta@5.3.0 >/dev/null
  tar -xzf fontsource-baloo-2-5.3.0.tgz -C baloo
  tar -xzf fontsource-mukta-5.3.0.tgz -C mukta
fi
test -f baloo/package/800.css
test -f mukta/package/700.css
echo "$ROOT"

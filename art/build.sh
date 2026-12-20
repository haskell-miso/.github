#!/usr/bin/env bash
# Regenerates the README art. From the root of this repository:
#
#   nix develop ./art -c ./art/build.sh [org | site [HASKELL_MISO_ORG] | social]
#
#   org     the organization README's hero, icons and app gallery, into
#           profile/assets/ (the gallery re-screenshots the live apps)
#   site    the haskell-miso.org README's hero, pipeline diagram, icons and
#           product shot, into HASKELL_MISO_ORG/.github/readme/ (a checkout of
#           haskell-miso/haskell-miso.org), or art/out/site/ without one
#   social  the social preview cards for dmjio/miso and haskell-miso.org,
#           into art/out/social/ (upload them in each repository's
#           Settings > Social preview)
#
# Without an argument it does org. Scratch files go to art/out/.
set -euo pipefail

art=$(cd "$(dirname "$0")" && pwd)
repo=$(dirname "$art")
out=$art/out
# A host LD_LIBRARY_PATH can point Chromium at the wrong glibc.
unset LD_LIBRARY_PATH

(cd "$art/capture" && bun install --frozen-lockfile --silent)

# Shrinks a screenshot: SRC DEST.
optimize() {
  pngquant --quality=80-95 --speed 1 --strip --force --output "$2" "$1"
  oxipng -q -o 4 --strip safe "$2"
}

org() {
  local assets=$repo/profile/assets
  python3 "$art/gen/gen_org.py" "$assets"
  mkdir -p "$out/apps"
  bun "$art/capture/apps.ts" "$out/apps"
  bun "$art/capture/gallery.ts" "$out/apps" "$out"
  for t in light dark; do optimize "$out/gallery-$t.png" "$assets/gallery-$t.png"; done
}

site() {
  local dest=${1:+$1/.github/readme}
  dest=${dest:-$out/site}
  mkdir -p "$dest" "$out/shots"
  python3 "$art/gen/gen.py" "$dest"
  bun "$art/capture/site.ts" "$out/shots"
  bun "$art/capture/composite.ts" "$out/shots" "$out/shots"
  for t in light dark; do optimize "$out/shots/screenshot-$t.png" "$dest/screenshot-$t.png"; done
}

social() {
  mkdir -p "$out/social"
  python3 "$art/gen/gen_social.py" "$out/social"
  bun "$art/capture/raster.ts" 1280 640 "$out/social"/*.svg
  oxipng -q -o 4 --strip safe "$out/social"/*.png
  ls "$out/social"/*.png
}

case ${1:-org} in
  org) org ;;
  site) site "${2:-}" ;;
  social) social ;;
  *) echo "usage: $0 [org | site [HASKELL_MISO_ORG] | social]" >&2; exit 2 ;;
esac

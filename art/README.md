# README art

The scripts that draw the images in the organization README
([`profile/README.md`](../profile/README.md)), the
[haskell-miso.org](https://github.com/haskell-miso/haskell-miso.org) README and
the repositories' social preview cards. The [dmjio/miso](https://github.com/dmjio/miso)
README shows the organization's hero straight from `profile/assets/`.

## Running it

With [Nix](https://nixos.org) (flakes enabled), from the root of this repository:

```bash
nix develop ./art -c ./art/build.sh            # org: hero, icons and app gallery -> profile/assets/
nix develop ./art -c ./art/build.sh site ../haskell-miso.org
                                               # site: that checkout's .github/readme/
nix develop ./art -c ./art/build.sh social     # social preview cards -> art/out/social/
```

`org` screenshots the live apps at `https://NAME.haskell-miso.org/` again, so
run it to refresh the gallery after the apps change. `site` without a path
writes to `art/out/site/`. Upload the social cards in each repository's
**Settings → General → Social preview**; GitHub has no API for them.

The dev shell brings Python with fontTools, Bun, Chromium, pngquant, oxipng and
the fonts (Inter, JetBrains Mono). nixpkgs has no Chromium for macOS, so there
it uses Google Chrome, or the browser `$CHROME` names.

## How it works

- `gen/` (Python) writes the SVGs: `gen.py` has the shared themes, fonts and
  lambda, and the haskell-miso.org art; `gen_org.py` the organization's hero
  and icons; `gen_social.py` the social cards. GitHub shows README images in a
  sandbox that can't load web fonts, so each SVG embeds a subset of the fonts it
  uses. The fonts are pinned in `flake.lock`, and the shell fixes
  `SOURCE_DATE_EPOCH`, so the same inputs give the same bytes.
- `capture/` (Bun + puppeteer) drives headless Chromium: `apps.ts` plays each
  app a little and screenshots it, `gallery.ts` lays the screenshots out,
  `site.ts` and `composite.ts` make the haskell-miso.org product shot, and
  `raster.ts` turns the social cards into PNGs.

To change the gallery, edit `tiles` in `capture/gallery.ts` (and add the app to
`jobs` in `capture/apps.ts`). The cards' text is in `CARDS` in `gen/gen_social.py`.

## Things GitHub does to READMEs

- Don't wrap a `<picture>` in a link: GitHub moves the `<img>` out of it and the
  light/dark switch stops working.
- The organization README's images use absolute `raw.githubusercontent.com` URLs
  on `master`, so they work on the organization page. A pull request that adds
  an image shows it broken until it's merged.

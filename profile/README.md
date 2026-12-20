<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/hero-dark.svg">
  <img alt="miso: the React framework for Haskell. A fast, composable Haskell library for building web and native user interfaces, for WebAssembly, JavaScript, iOS, Android and HarmonyOS." src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/hero-light.svg">
</picture>

<br>
<br>

[![GitHub stars](https://img.shields.io/github/stars/dmjio/miso?style=flat-square&labelColor=16140f&color=e8890c&logo=github&label=stars)](https://github.com/dmjio/miso)
[![Hackage](https://img.shields.io/hackage/v/miso?style=flat-square&labelColor=16140f&color=e8890c&label=hackage&logo=haskell&logoColor=white)](https://hackage.haskell.org/package/miso)
[![Miso CI](https://img.shields.io/github/actions/workflow/status/dmjio/miso/main.yml?branch=master&style=flat-square&labelColor=16140f&label=CI&logo=githubactions&logoColor=white)](https://github.com/dmjio/miso/actions/workflows/main.yml)
[![Discord](https://img.shields.io/badge/chat-Discord-e8890c?style=flat-square&labelColor=16140f&logo=discord&logoColor=white)](https://discord.gg/QVDtfYNSxq)
[![Matrix](https://img.shields.io/badge/chat-Matrix-e8890c?style=flat-square&labelColor=16140f&logo=matrix&logoColor=white)](https://matrix.to/#/#haskell-miso:matrix.org)

**[Website](https://haskell-miso.org)** &nbsp;·&nbsp;
**[Docs](https://haskell-miso.org/docs/)** &nbsp;·&nbsp;
**[Examples](https://haskell-miso.org/examples/)** &nbsp;·&nbsp;
**[Try miso](https://try.haskell-miso.org)** &nbsp;·&nbsp;
**[Haddocks](https://haddocks.haskell-miso.org)** &nbsp;·&nbsp;
**[Blog](https://haskell-miso.org/blog/)**

</div>

<br>

**miso** brings a first-class frontend experience to Haskell, in the spirit of
[React](https://react.dev) and [React Native](https://reactnative.dev). It pairs
a *simple Haskell* philosophy with industry-standard techniques: a
[virtual DOM](https://en.wikipedia.org/wiki/Virtual_DOM), components, event
delegation, [server-side rendering](https://developer.mozilla.org/en-US/docs/Glossary/SSR),
a [TypeScript](https://www.typescriptlang.org) runtime and extensive browser API
integration. Apps compile to [WebAssembly](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/wasm.html)
with the [GHC WASM backend](https://github.com/haskell-wasm), to JavaScript with
the [GHC JS backend](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/javascript.html),
or with [MicroHs](https://github.com/augustss/MicroHs) through
[emscripten](https://emscripten.org), and run natively on [iOS](https://www.apple.com/ios),
[Android](https://www.android.com) and [HarmonyOS](https://device.harmonyos.com/en/)
through [LynxJS](https://lynxjs.org). miso also works well with
[Claude Code](https://claude.com/product/claude-code) and other LLMs for
generating applications (see the [chess](https://github.com/haskell-miso/miso-chess) example).

## One codebase, every platform

<table>
<tr>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/web.svg" width="30" height="30" alt=""><br>
<b>Web</b><br>
Compile to WebAssembly or JavaScript. Virtual DOM, event delegation, hydration and server-side rendering out of the box.<br>
<sub><a href="https://haskell-miso.org/docs/">Docs</a> · <a href="https://haskell-miso.org/examples/">Examples</a></sub>
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/mobile.svg" width="30" height="30" alt=""><br>
<b>Mobile</b><br>
Ship native iOS, Android and HarmonyOS apps via <a href="https://lynxjs.org">LynxJS</a>, from the same components.<br>
<sub><a href="https://github.com/haskell-miso/miso-lynx">miso-lynx</a> · <a href="https://github.com/haskell-miso/miso-lynx-gallery">Gallery</a> · <a href="https://github.com/haskell-miso/misogram">Misogram</a> · <a href="https://haddocks.haskell-miso.org/miso/Miso-Native.html">Docs</a></sub>
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/desktop.svg" width="30" height="30" alt=""><br>
<b>Desktop</b> &nbsp;<sub><code>coming soon</code></sub><br>
<a href="https://lynxjs.org/next/lynxtron/">Lynxtron</a> brings Lynx to the desktop, Electron-style. The same miso components will run there unchanged.
</td>
</tr>
</table>

## Quick start

**MicroHs**: the miso CLI, one binary with MicroHs inside, no GHC required.

```bash
curl -fsSL https://haskell-miso.org/download | sh
miso new my-app && cd my-app
miso dev        # build, serve, and rebuild and reload on every change
```

Browser builds need [emscripten](https://emscripten.org); `miso doctor` checks your setup.

**GHC**: the GHC WebAssembly backend, through [Nix](https://nixos.org).

```bash
# Install nix
curl -L https://nixos.org/nix/install | sh

# Enable flakes
echo 'experimental-features = nix-command flakes' >> ~/.config/nix/nix.conf

# Clone, build and host
git clone https://github.com/haskell-miso/sampler && cd sampler
nix develop .#wasm --command bash -c 'make && make serve'
```

## Built with miso

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/gallery-dark.png">
  <img alt="Nine apps built with miso: a three.js scene of a Tokyo street corner, Mahjong, Texas Hold 'em, Sudoku, Chess, Solitaire, Mario, 2048 and Tetris" src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/gallery-light.png">
</picture>

<p align="center">Every tile is a live app. <a href="https://haskell-miso.org/examples/"><b>Play them all →</b></a></p>

## Start here

<table>
<tr>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/miso.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/dmjio/miso"><b>miso</b></a><br>
The framework: virtual DOM, components, SSR and hydration, typed HTML, SVG and CSS.
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/web.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/haskell-miso/haskell-miso.org"><b>haskell-miso.org</b></a><br>
The website, docs and blog, written in miso.
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/play.svg" width="26" height="26" alt=""><br>
<a href="https://try.haskell-miso.org"><b>Try miso</b></a><br>
Try miso in the browser.
</td>
</tr>
<tr>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/mobile.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/haskell-miso/miso-lynx"><b>miso-lynx</b></a><br>
Native iOS, Android and HarmonyOS apps with LynxJS.
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/terminal.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/haskell-miso/cli"><b>cli</b></a><br>
The <code>miso</code> command: scaffold, build, serve and hot reload, with MicroHs built in.
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/layers.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/haskell-miso/miso.ui"><b>miso.ui</b></a><br>
A component library based on shadcn/ui and Tailwind CSS, built with Basecoat CSS.
</td>
</tr>
<tr>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/package.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/haskell-miso/sampler"><b>sampler</b></a><br>
A sample application for getting started quickly.
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/book.svg" width="26" height="26" alt=""><br>
<a href="https://haddocks.haskell-miso.org"><b>Haddocks</b></a><br>
API documentation for miso.
</td>
<td width="33%" valign="top">
<img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/sparkle.svg" width="26" height="26" alt=""><br>
<a href="https://github.com/haskell-miso/awesome-miso"><b>awesome-miso</b></a><br>
A collection of awesome things in the miso ecosystem.
</td>
</tr>
</table>

## Index

| 📚 Learn | 🎮 Games | 📦 Libs / Utils ⚙️ | 💫 Apps | 🔌 APIs | 📱 Native | 💅 UI | ⚡ 3rd-party |
| ----------- | ------- | -------- | ------- | ------- | ------ | ------ | ------ |
|[Blog](https://haskell-miso.org/blog)|[2048](https://github.com/haskell-miso/miso-2048)|[miso-from-html](https://github.com/haskell-miso/miso-from-html)|[TodoMVC](https://github.com/haskell-miso/miso-todomvc)|[Audio](https://github.com/haskell-miso/miso-audio)|[miso-lynx](https://github.com/haskell-miso/miso-lynx)|[miso.ui](https://github.com/haskell-miso/miso-ui)|[three.js](https://github.com/three-hs/three-miso-example)|
|[README.md](https://github.com/dmjio/miso/blob/master/README.md)|[Sudoku](https://github.com/haskell-miso/sudoku)|[servant-miso-html](https://github.com/haskell-miso/servant-miso-html)|[Haskell-Miso.org](https://github.com/haskell-miso/haskell-miso.org)|[Video](https://github.com/haskell-miso/miso-video)|[Sphynx](https://github.com/dmjio/sphynx)|[Dashi](https://github.com/ners/dashi)|[AFrame.io](https://github.com/haskell-miso/miso-aframe)|
|[Presentation](https://github.com/haskell-miso/miso-presentation)|[Tetris](https://github.com/haskell-miso/miso-tetris)|[servant-miso-router](https://github.com/haskell-miso/servant-miso-router)|[Router](https://github.com/haskell-miso/miso-router)|[Camera](https://github.com/haskell-miso/miso-camera)|[miso-lynx haddocks](https://haddocks.haskell-miso.org/miso/Miso-Native.html)|[miso-css](https://github.com/yaitskov/miso-css)|[c3.js](https://github.com/haskell-miso/miso-c3js)|
|[Haddocks](https://haddocks.haskell-miso.org)|[Snake](https://github.com/haskell-miso/miso-snake)|[servant-miso-client](https://github.com/haskell-miso/servant-miso-client)|[SVG](https://github.com/haskell-miso/miso-svg)|[Canvas 2D](https://github.com/haskell-miso/miso-canvas2d)|[Gallery](https://github.com/haskell-miso/miso-lynx-gallery)||[Supabase](https://github.com/haskell-miso/supabase-miso)|
|[Awesome miso](https://github.com/haskell-miso/awesome-miso)|[Flappy Bird](https://github.com/haskell-miso/miso-plane)|[servant-miso-json](https://github.com/haskell-miso/servant-miso-json)|[Props](https://github.com/haskell-miso/miso-props)|[WebSocket](https://github.com/haskell-miso/miso-websocket)|[Misogram](https://github.com/haskell-miso/misogram)||[TipTap](https://github.com/haskell-miso/miso-tiptap)|
|[Coverage](https://coverage.haskell-miso.org)|[Mario](https://github.com/haskell-miso/miso-mario)|[Markdown](https://github.com/juliendehos/misodoc2)|[File Upload](https://github.com/haskell-miso/miso-fileupload)|[MathML](https://github.com/haskell-miso/miso-mathml)|||[highlight.js](https://github.com/haskell-miso/miso-highlightjs)|
||[Minesweeper](https://github.com/haskell-miso/miso-minesweeper)|[bun-wasm](https://github.com/haskell-miso/bun-wasm)|[VPN Router](https://github.com/yaitskov/vpn-router)|[SSE](https://github.com/haskell-miso/miso-sse)|||[chart.js](https://github.com/haskell-miso/miso-chartjs)|
||[Texas Hold Em'](https://github.com/haskell-miso/texasholdem)|[miso-tagsoup](https://github.com/haskell-miso/miso-tagsoup)|[Finch](https://github.com/Reijix/finch)|[Fetch](https://github.com/haskell-miso/miso-fetch)|||[MathJAX](https://github.com/haskell-miso/miso-mathjax)|
||[Mahjong](https://github.com/haskell-miso/mahjong)||[Rzk](https://github.com/rzk-lang/rzk-game)|[Drag and Drop](https://github.com/haskell-miso/miso-drag-and-drop)|||[XYFlow](https://github.com/haskell-miso/miso-flow)|
||[Numeron](https://github.com/kiwamizamurai/miso-numeron)||[Taflhouse](https://github.com/taflhouse/game)|[Geolocation](https://github.com/haskell-miso/miso-geolocation)|||[Cesium](https://github.com/haskell-miso/cesium-hs)|
||[Solitaire](https://github.com/haskell-miso/miso-solitaire)||[Context](https://github.com/haskell-miso/context)|[File Reader](https://github.com/haskell-miso/miso-filereader)||||
||[Chess](https://github.com/haskell-miso/miso-chess)||[HTC](https://gitlab.haskell.org/Ei30metry/haskell/-/tree/wip/pat-con-check-givens)|[Storage](https://github.com/haskell-miso/miso-storage)||||
||[Blockout](https://github.com/jhrcek/miso-blockout)|||[CookieStore](https://github.com/haskell-miso/cookies)||||

## Compilers

[![MicroHs](https://img.shields.io/badge/MicroHs-16140f?style=flat-square&logo=haskell&logoColor=ffb84a)](https://github.com/augustss/MicroHs)
[![WebAssembly](https://img.shields.io/badge/WebAssembly-16140f?style=flat-square&logo=webassembly&logoColor=ffb84a)](https://github.com/haskell-wasm)
[![GHCJS](https://img.shields.io/badge/GHCJS-16140f?style=flat-square&logo=javascript&logoColor=ffb84a)](https://github.com/ghcjs)
[![GHC](https://img.shields.io/badge/GHC-16140f?style=flat-square&logo=haskell&logoColor=ffb84a)](https://www.github.com/ghc/)

## Community

[![Discord](https://img.shields.io/badge/Discord-16140f?style=flat-square&logo=discord&logoColor=ffb84a)](https://discord.gg/QVDtfYNSxq)
[![Matrix](https://img.shields.io/badge/Matrix-16140f?style=flat-square&logo=matrix&logoColor=ffb84a)](https://matrix.to/#/#haskell-miso:matrix.org)
[![X](https://img.shields.io/badge/@haskell__miso-16140f?style=flat-square&logo=x&logoColor=ffb84a)](https://x.com/haskell_miso)
[![Open Collective](https://img.shields.io/badge/Open%20Collective-16140f?style=flat-square&logo=opencollective&logoColor=ffb84a)](https://opencollective.com/miso)
[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-16140f?style=flat-square&logo=githubsponsors&logoColor=ffb84a)](https://github.com/sponsors/dmjio)

<br>

<div align="center">
  <a href="https://haskell-miso.org"><img src="https://raw.githubusercontent.com/haskell-miso/.github/master/profile/assets/icons/miso.svg" width="40" height="40" alt="miso"></a>
  <br>
  <sub>A tasty Haskell UI framework 🍜</sub>
</div>

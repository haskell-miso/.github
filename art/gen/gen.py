#!/usr/bin/env python3
"""Shared helpers (themes, fonts, the lambda), and the README art for
haskell-miso/haskell-miso.org: hero banner, pipeline diagram (light + dark)
and feature icons. Fonts are subset and embedded so the SVGs render with the
site's typography inside GitHub's <img> sandbox.

    python3 gen.py OUT_DIR

INTER_TTF and MONO_TTF name the font files (the flake's dev shell sets them)."""
import base64, os, subprocess, sys, tempfile
from fontTools.ttLib import TTFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
INTER = os.environ["INTER_TTF"]  # Inter's variable font (InterVariable.ttf)
MONO = os.environ["MONO_TTF"]    # JetBrains Mono Medium
TMP = tempfile.mkdtemp()

# ---------------------------------------------------------------- themes ----
LIGHT = dict(name="light", bg="#fbfaf7", elev="#ffffff", sunk="#f4f1ea", ink="#16140f",
             ink2="#4b463e", muted="#7b756b", line="#e7e2d9", line2="#d3cdc1",
             accent="#e8890c", accent2="#e2531f", accentInk="#8a4a05",
             soft="#e8890c", softOp=0.12, glow=0.30, lamGlow=0.50, shadow=0.10)
DARK = dict(name="dark", bg="#0e0d0b", elev="#161412", sunk="#1c1a16", ink="#f3efe7",
            ink2="#cfc8bc", muted="#958d81", line="#29251f", line2="#3b352d",
            accent="#ffb84a", accent2="#f08a24", accentInk="#ffcf7d",
            soft="#ffb84a", softOp=0.14, glow=0.24, lamGlow=0.55, shadow=0.0)
GRAD = ("#ffb84a", "#f08a24", "#e2531f")  # the logo gradient (both themes)

# ----------------------------------------------------------------- fonts ----
_inst = {}
def inter(wght, opsz):
    key = (wght, opsz)
    if key not in _inst:
        out = f"{TMP}/inter-{wght}-{opsz}.ttf"
        subprocess.run(["fonttools", "varLib.instancer", "-q", INTER,
                        f"wght={wght}", f"opsz={opsz}", "-o", out], check=True)
        _inst[key] = out
    return _inst[key]

_tt = {}
def advance(path, text, size, ls=0.0):
    if path not in _tt:
        _tt[path] = TTFont(path)
    f = _tt[path]
    cmap, hmtx, upem = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    w = sum(hmtx[cmap[ord(c)]][0] for c in text) * size / upem
    return w + ls * len(text)

def face(family, path, text):
    out = f"{TMP}/{family}.woff2"
    chars = "".join(sorted(set(text)))
    subprocess.run(["pyftsubset", path, f"--text={chars}", "--flavor=woff2",
                    "--layout-features=kern,liga,calt", "--no-hinting",
                    f"--output-file={out}"], check=True)
    data = base64.b64encode(open(out, "rb").read()).decode()
    return f'@font-face{{font-family:"{family}";src:url(data:font/woff2;base64,{data}) format("woff2")}}'

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def logo_grad(id_, x1=0, y1=0, x2=1, y2=1, units=""):
    u = f' gradientUnits="{units}"' if units else ""
    return (f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>'
            f'<stop offset="0" stop-color="{GRAD[0]}"/><stop offset="0.55" stop-color="{GRAD[1]}"/>'
            f'<stop offset="1" stop-color="{GRAD[2]}"/></linearGradient>')

LAMBDA_HOLLOW = "0.93,21.65 6.37,21.65 12.25,13.6 9.3,10.1"
LAMBDA_SOLID = "1.5,2 7.8,2 22.5,22 16.2,22"

def write(name, svg):
    path = os.path.join(OUT, name)
    open(path, "w").write(svg)
    print(f"{path}: {len(svg.encode())//1024} KB")

# ------------------------------------------------------------------ hero ----
def hero(t):
    W, H = 1280, 540
    cx = W / 2
    eyebrow, head1, head2 = "THE OFFICIAL MISO WEBSITE", "haskell-miso", ".org"
    sub = "Written in miso. Prerendered by GHC, hydrated by WebAssembly."

    f_head, f_sub = inter(800, 32), inter(500, 22)
    hs, hls = 86, -3.4
    eb_s, eb_ls = 14.5, 4.4
    css_fonts = (face("H", f_head, head1 + head2) + face("S", f_sub, sub) + face("M", MONO, eyebrow))

    # headline geometry (for the ".org" gradient)
    w1, w2 = advance(f_head, head1, hs, hls), advance(f_head, head2, hs, hls)
    x0 = cx - (w1 + w2 - hls) / 2
    org_x1, org_x2 = x0 + w1, x0 + w1 + w2
    # eyebrow geometry (for the flanking hairlines)
    ew = advance(MONO, eyebrow, eb_s, eb_ls) - eb_ls

    s = 8.4
    lcy = 186
    lx, ly = cx - 11.7 * s, lcy - 12 * s
    ox, oy, rx, ry = cx, 206, 160, 50

    def streak(x, y, w, h, cls):
        g = "sh" if w > h else "sv"
        return f'<rect class="streak {cls}" x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{g})"/>'

    lam = (f'<polygon points="{LAMBDA_HOLLOW}" fill="none" stroke="url(#lg)" stroke-width="0.7" stroke-linejoin="miter"/>'
           f'<polygon points="{LAMBDA_SOLID}" fill="url(#lg)"/>')
    lam_glow = (f'<polygon points="{LAMBDA_SOLID}" fill="{t["accent2"]}"/>'
                f'<polygon points="{LAMBDA_HOLLOW}" fill="none" stroke="{t["accent2"]}" stroke-width="0.7"/>')

    back = f'M{ox-rx},{oy} A{rx},{ry} 0 0 1 {ox+rx},{oy}'
    front = f'M{ox+rx},{oy} A{rx},{ry} 0 0 1 {ox-rx},{oy}'
    rx2, ry2 = rx - 10, ry - 4
    back2 = f'M{ox-rx2},{oy} A{rx2},{ry2} 0 0 1 {ox+rx2},{oy}'
    front2 = f'M{ox+rx2},{oy} A{rx2},{ry2} 0 0 1 {ox-rx2},{oy}'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="haskell-miso.org: the official miso website">
<title>haskell-miso.org</title>
<style>{css_fonts}
.h{{font-family:H,Inter,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
.s{{font-family:S,Inter,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
.m{{font-family:M,"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace}}
.spin{{transform-origin:0 0}}
.float,.glow,.streak{{transform-box:fill-box;transform-origin:center}}
@media (prefers-reduced-motion:no-preference){{
.spin{{animation:spin 16s linear infinite}}
.float{{animation:float 7s ease-in-out infinite}}
.glow{{animation:breathe 7s ease-in-out infinite}}
.streak{{animation:drift 9s ease-in-out infinite}}
.st2{{animation-duration:11s;animation-delay:-3s}}
.st3{{animation-duration:13s;animation-delay:-6s}}
.st4{{animation-duration:10s;animation-delay:-8s}}
.sv{{animation-name:driftv}}
}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes float{{0%,100%{{transform:translateY(-3px)}}50%{{transform:translateY(4px)}}}}
@keyframes breathe{{0%,100%{{opacity:.75}}50%{{opacity:1}}}}
@keyframes drift{{0%,100%{{opacity:.25;transform:translateX(-22px)}}50%{{opacity:1;transform:translateX(22px)}}}}
@keyframes driftv{{0%,100%{{opacity:.25;transform:translateY(-18px)}}50%{{opacity:1;transform:translateY(18px)}}}}
</style>
<defs>
{logo_grad("lg")}
{logo_grad("og", org_x1, 0, org_x2, 0, "userSpaceOnUse")}
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient>
<linearGradient id="sv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="{t["glow"]*0.5:.3f}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g3"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="{t["glow"]*0.4:.3f}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="fade" cx=".5" cy=".4" r=".62"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".6" stop-color="#fff" stop-opacity=".4"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="gm"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse" x="{cx%40}" y="6"><path d="M40 0H0V40" fill="none" stroke="{t["line"]}" stroke-width="1"/></pattern>
<filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="dotblur" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="2.5"/></filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gm)"/>
<circle cx="340" cy="100" r="320" fill="url(#g2)"/>
<circle cx="1000" cy="340" r="330" fill="url(#g3)"/>
<circle class="glow" cx="{cx}" cy="{lcy}" r="250" fill="url(#g1)"/>
{streak(440, 88, 170, 1.2, "")}
{streak(214, 96, 1.2, 140, "st2")}
{streak(1010, 236, 180, 1.2, "st3")}
{streak(1004, 64, 1.2, 130, "st4")}
{streak(900, 312, 150, 1.2, "st2")}
{streak(236, 300, 1.2, 120, "st3")}
<path d="{back}" fill="none" stroke="{t["accent"]}" stroke-opacity=".55" stroke-width="1.3"/>
<path d="{back2}" fill="none" stroke="{t["accent"]}" stroke-opacity=".28" stroke-width="1"/>
<g class="float">
<g transform="translate({lx:.2f} {ly:.2f}) scale({s})" opacity="{t["lamGlow"]}" filter="url(#blur)">{lam_glow}</g>
<g transform="translate({lx:.2f} {ly:.2f}) scale({s})">{lam}</g>
</g>
<path d="{front}" fill="none" stroke="{t["accent"]}" stroke-opacity=".7" stroke-width="1.3"/>
<path d="{front2}" fill="none" stroke="{t["accent"]}" stroke-opacity=".35" stroke-width="1"/>
<g transform="translate({ox} {oy}) scale(1 {ry/rx:.4f})"><g class="spin">
<circle cx="{rx}" cy="0" r="9" fill="{t["accent"]}" opacity=".7" filter="url(#dotblur)"/>
<circle cx="{rx}" cy="0" r="5.5" fill="{t["accent2"]}"/>
</g></g>
<rect x="{cx - ew/2 - 18 - 56:.1f}" y="329" width="56" height="1.2" fill="url(#sh)"/>
<rect x="{cx + ew/2 + 18:.1f}" y="329" width="56" height="1.2" fill="url(#sh)"/>
<text class="m" x="{cx + eb_ls/2:.1f}" y="334" text-anchor="middle" font-size="{eb_s}" font-weight="500" letter-spacing="{eb_ls}" fill="{t["accentInk"]}">{eyebrow}</text>
<text class="h" x="{cx - hls/2:.1f}" y="432" text-anchor="middle" font-size="{hs}" font-weight="800" letter-spacing="{hls}" fill="{t["ink"]}">{head1}<tspan fill="url(#og)">{head2}</tspan></text>
<text class="s" x="{cx}" y="486" text-anchor="middle" font-size="23" font-weight="500" fill="{t["ink2"]}">{sub}</text>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="23.5" fill="none" stroke="{t["line"]}"/>
</svg>
'''

# -------------------------------------------------------------- pipeline ----
def pipeline(t):
    W, H = 1000, 524
    f_t, f_b = inter(700, 20), inter(500, 16)
    mono_s = 13

    eyebrow = "ONE CODEBASE · TWO BUILDS"
    A = dict(x=28, y=163, w=210, h=250)
    B1 = dict(x=298, y=84, w=380, h=190)
    B2 = dict(x=298, y=296, w=380, h=196)
    D = dict(x=740, y=138, w=232, h=300)

    a_items = ["Pages and docs", "Live demos", "Router and search", "Syntax highlighter"]
    b1_chips = ["**/index.html", "sitemap.xml", "robots.txt", "llms.txt", "*.md", "blog/feed.xml"]
    b2_chips = ["app.wasm", "ghc_wasm_jsffi.js"]
    b2_note = "or the GHC JavaScript backend, or MicroHs"
    d_steps = [("Static HTML paints", "before any code loads"),
               ("app.wasm hydrates", "the page in place"),
               ("Miso.Router", "takes over navigation")]

    titles = "One codebase" + "prerender" + "client" + "In the browser" + "".join(a for a, _ in d_steps)
    body = "".join(a_items) + b2_note + "".join(b for _, b in d_steps)
    monos = (eyebrow + "shared/" + "GHC + miso -fssr" + "wasm32-wasi-ghc" + "server/Main.hs"
             + "client/Main.hs" + "GitHub Pages" + "".join(b1_chips + b2_chips) + "123")
    css_fonts = face("T", f_t, titles) + face("B", f_b, body) + face("M", MONO, monos)

    def fits(path, text, size, maxw, what):
        w = advance(path, text, size)
        if w > maxw:
            print(f"WARNING: {what!r} is {w:.0f}px, max {maxw}px", file=sys.stderr)

    out = []
    def card(c):
        out.append(f'<rect x="{c["x"]}" y="{c["y"]}" width="{c["w"]}" height="{c["h"]}" rx="14" fill="{t["elev"]}" stroke="{t["line"]}" filter="url(#sh)"/>')

    def pill(x, y, text):
        w = advance(MONO, text, mono_s) + 24
        out.append(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{t["soft"]}" fill-opacity="{t["softOp"]}"/>')
        out.append(f'<text class="m" x="{x+12}" y="{y+17.5}" font-size="{mono_s}" fill="{t["accentInk"]}">{esc(text)}</text>')

    def chips(x, y, maxw, items):
        cx, cy = x, y
        for it in items:
            w = advance(MONO, it, mono_s) + 16
            if cx + w > x + maxw:
                cx, cy = x, cy + 38
            out.append(f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="28" rx="7" fill="{t["sunk"]}" stroke="{t["line"]}"/>')
            out.append(f'<text class="m" x="{cx+8:.1f}" y="{cy+18.5}" font-size="{mono_s}" fill="{t["ink2"]}">{esc(it)}</text>')
            cx += w + 8
        return cy + 28

    # connectors (drawn first, under the cards)
    def port(x, y):
        out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="1.6"/>')

    def link(x1, y1, x2, y2):
        mx = (x1 + x2) / 2
        d = f"M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}"
        out.append(f'<path d="{d}" fill="none" stroke="{t["accent"]}" stroke-opacity=".28" stroke-width="1.6"/>')
        out.append(f'<path class="flow" d="{d}" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="2 9"/>')

    amid = A["y"] + A["h"] / 2
    b1m, b2m = B1["y"] + 104, B2["y"] + 98
    step_y = [D["y"] + 124 + i * 64 for i in range(3)]
    links = [(A["x"] + A["w"], amid - 34, B1["x"], b1m),
             (A["x"] + A["w"], amid + 34, B2["x"], b2m),
             (B1["x"] + B1["w"], b1m, D["x"], step_y[0] - 6),
             (B2["x"] + B2["w"], b2m, D["x"], step_y[1] - 6)]
    for l in links:
        link(*l)

    # A: shared/
    card(A)
    x, y = A["x"] + 22, A["y"]
    out.append(f'<text class="m" x="{x}" y="{y+38}" font-size="14" fill="{t["accentInk"]}">shared/</text>')
    out.append(f'<text class="t" x="{x}" y="{y+72}" font-size="21" font-weight="700" fill="{t["ink"]}">One codebase</text>')
    for i, it in enumerate(a_items):
        yy = y + 112 + i * 32
        fits(f_b, it, 15.5, A["w"] - 44 - 16, it)
        out.append(f'<rect x="{x}" y="{yy-9}" width="7" height="7" rx="1.5" transform="rotate(45 {x+3.5} {yy-5.5})" fill="url(#lg)"/>')
        out.append(f'<text class="b" x="{x+18}" y="{yy}" font-size="15.5" fill="{t["ink2"]}">{esc(it)}</text>')

    # B1: prerender
    card(B1)
    x, y = B1["x"] + 22, B1["y"]
    pill(x, y + 20, "GHC + miso -fssr")
    out.append(f'<text class="t" x="{x}" y="{y+82}" font-size="21" font-weight="700" fill="{t["ink"]}">prerender</text>')
    out.append(f'<text class="m" x="{B1["x"]+B1["w"]-22}" y="{y+82}" text-anchor="end" font-size="{mono_s}" fill="{t["muted"]}">server/Main.hs</text>')
    end = chips(x, y + 104, B1["w"] - 44, b1_chips)
    assert end <= B1["y"] + B1["h"] - 16, f"B1 chips overflow: {end}"

    # B2: client
    card(B2)
    x, y = B2["x"] + 22, B2["y"]
    pill(x, y + 20, "wasm32-wasi-ghc")
    out.append(f'<text class="t" x="{x}" y="{y+82}" font-size="21" font-weight="700" fill="{t["ink"]}">client</text>')
    out.append(f'<text class="m" x="{B2["x"]+B2["w"]-22}" y="{y+82}" text-anchor="end" font-size="{mono_s}" fill="{t["muted"]}">client/Main.hs</text>')
    end = chips(x, y + 104, B2["w"] - 44, b2_chips)
    fits(f_b, b2_note, 14, B2["w"] - 44, b2_note)
    out.append(f'<text class="b" x="{x}" y="{end+30}" font-size="14" fill="{t["muted"]}">{esc(b2_note)}</text>')
    assert end + 30 <= B2["y"] + B2["h"] - 14, "B2 overflow"

    # D: browser
    card(D)
    x, y = D["x"] + 22, D["y"]
    pill(x, y + 20, "GitHub Pages")
    out.append(f'<text class="t" x="{x}" y="{y+82}" font-size="21" font-weight="700" fill="{t["ink"]}">In the browser</text>')
    for i, (a, b) in enumerate(d_steps):
        yy = step_y[i]
        fits(f_t, a, 15.5, D["w"] - 22 - 40 - 12, a)
        fits(f_b, b, 13.5, D["w"] - 22 - 40 - 12, b)
        out.append(f'<circle cx="{x+13}" cy="{yy-6}" r="13" fill="{t["soft"]}" fill-opacity="{t["softOp"]}" stroke="{t["accent"]}" stroke-opacity=".6"/>')
        out.append(f'<text class="m" x="{x+13}" y="{yy-1.5}" text-anchor="middle" font-size="13" fill="{t["accentInk"]}">{i+1}</text>')
        out.append(f'<text class="t" x="{x+38}" y="{yy-8}" font-size="15.5" font-weight="700" fill="{t["ink"]}">{esc(a)}</text>')
        out.append(f'<text class="b" x="{x+38}" y="{yy+12}" font-size="13.5" fill="{t["muted"]}">{esc(b)}</text>')

    for (x1, y1, x2, y2) in links:
        port(x1, y1); port(x2, y2)

    shadow = (f'<feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#141210" flood-opacity="{t["shadow"]}"/>'
              if t["shadow"] else '<feOffset dx="0" dy="0"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="How the site is built: shared/ compiles twice. GHC with miso -fssr prerenders every route to static HTML; wasm32-wasi-ghc builds app.wasm. The browser paints the HTML, app.wasm hydrates it, and Miso.Router takes over navigation.">
<title>One codebase, two builds</title>
<style>{css_fonts}
.t{{font-family:T,Inter,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
.b{{font-family:B,Inter,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
.m{{font-family:M,"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace}}
@media (prefers-reduced-motion:no-preference){{.flow{{animation:flow 1.1s linear infinite}}}}
@keyframes flow{{to{{stroke-dashoffset:-11}}}}
</style>
<defs>
{logo_grad("lg")}
<radialGradient id="fade" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="gm"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t["line"]}" stroke-width="1"/></pattern>
<radialGradient id="g1"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="{t["glow"]*0.5:.3f}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%">{shadow}</filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gm)"/>
<circle cx="{W/2}" cy="{H/2}" r="420" fill="url(#g1)"/>
<rect x="28" y="40" width="40" height="1.2" fill="url(#lg)"/>
<text class="m" x="80" y="45" font-size="13" letter-spacing="3" fill="{t["accentInk"]}">{eyebrow}</text>
{chr(10).join(out)}
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="19.5" fill="none" stroke="{t["line"]}"/>
</svg>
'''

# ----------------------------------------------------------------- icons ----
ICONS = {
    "static": ['<path d="M9 3h6.5L20 7.5V17a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/>',
               '<path d="M15 3v5h5"/>', '<path d="M4 7v12a2 2 0 0 0 2 2h9"/>'],
    "package": ['<path d="M12 2.8 20 7.2v9.6l-8 4.4-8-4.4V7.2z"/>', '<path d="m4 7.2 8 4.4 8-4.4"/>',
                '<path d="M12 11.6v9.6"/>'],
    "layers": ['<path d="M12 3 3 7.5 12 12l9-4.5z"/>', '<path d="m3 12 9 4.5 9-4.5"/>',
               '<path d="m3 16.5 9 4.5 9-4.5"/>'],
    "sparkle": ['<path d="M11 4c.7 4.6 3.4 7.3 8 8-4.6.7-7.3 3.4-8 8-.7-4.6-3.4-7.3-8-8 4.6-.7 7.3-3.4 8-8z"/>',
                '<path d="M19 2v4M17 4h4"/>'],
    "live": ['<path d="m8 7-5 5 5 5"/>', '<path d="m16 7 5 5-5 5"/>', '<path d="M10.5 9v6l4.5-3z"/>'],
    "shield": ['<path d="M12 2.8 19.5 6v5.6c0 4.6-3.1 8.2-7.5 9.6-4.4-1.4-7.5-5-7.5-9.6V6z"/>',
               '<path d="m8.8 12 2.3 2.3 4.3-4.4"/>'],
}

def icon(paths):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="48" height="48" fill="none" '
            'stroke="url(#g)" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
            f'<defs>{logo_grad("g", 0, 0, 24, 24, "userSpaceOnUse")}</defs>' + "".join(paths) + "</svg>\n")

if __name__ == "__main__":
  os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)
  for t in (LIGHT, DARK):
    write(f"hero-{t['name']}.svg", hero(t))
    write(f"pipeline-{t['name']}.svg", pipeline(t))
  for name, paths in ICONS.items():
    write(f"icons/{name}.svg", icon(paths))

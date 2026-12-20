#!/usr/bin/env python3
"""README art for the organization profile (profile/README.md): the hero
banner (light + dark) and icons.

    python3 gen_org.py OUT_DIR"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import (LIGHT, DARK, MONO, inter, advance, face, esc, logo_grad, write as _write,
                 LAMBDA_HOLLOW, LAMBDA_SOLID, icon)
import gen

OUT = sys.argv[1]
gen.OUT = OUT

def write(name, svg):
    _write(name, svg)

def hero(t):
    W, H = 1280, 660
    cx = W / 2
    eyebrow = "A TASTY HASKELL UI FRAMEWORK"
    l1, l2a, l2b = "The React framework", "for ", "Haskell."
    sub = "A fast, composable Haskell library for building web and native user interfaces."
    chips = ["WebAssembly", "JavaScript", "iOS", "Android", "HarmonyOS"]

    f_head, f_sub = inter(800, 32), inter(500, 22)
    hs, hls = 84, -3.6
    eb_s, eb_ls = 14.5, 4.4
    ch_s = 14
    css_fonts = (face("H", f_head, l1 + l2a + l2b) + face("S", f_sub, sub)
                 + face("M", MONO, eyebrow + "".join(chips)))

    wa, wb = advance(f_head, l2a, hs, hls), advance(f_head, l2b, hs, hls)
    x0 = cx - (wa + wb - hls) / 2
    g_x1, g_x2 = x0 + wa, x0 + wa + wb
    ew = advance(MONO, eyebrow, eb_s, eb_ls) - eb_ls

    s = 7.8
    lcy = 160
    lx, ly = cx - 11.7 * s, lcy - 12 * s
    ox, oy, rx, ry = cx, 178, 150, 47

    # platform chips, centred as a row
    pad, gap = 14, 10
    cws = [advance(MONO, c, ch_s) + 2 * pad + 14 for c in chips]
    total = sum(cws) + gap * (len(chips) - 1)
    chip_svg, x = [], cx - total / 2
    cy = 596
    for c, w in zip(chips, cws):
        chip_svg.append(f'<rect x="{x:.1f}" y="{cy}" width="{w:.1f}" height="32" rx="16" fill="{t["elev"]}" stroke="{t["line"]}"/>')
        chip_svg.append(f'<circle cx="{x+pad+3:.1f}" cy="{cy+16}" r="3.2" fill="url(#lg)"/>')
        chip_svg.append(f'<text class="m" x="{x+pad+14:.1f}" y="{cy+20.8}" font-size="{ch_s}" fill="{t["ink2"]}">{esc(c)}</text>')
        x += w + gap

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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="miso: the React framework for Haskell">
<title>miso: the React framework for Haskell</title>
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
{logo_grad("hg", g_x1, 0, g_x2, 0, "userSpaceOnUse")}
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient>
<linearGradient id="sv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["accent"]}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="{t["accent"]}" stop-opacity="{t["glow"]*0.5:.3f}"/><stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g3"><stop offset="0" stop-color="{t["accent2"]}" stop-opacity="{t["glow"]*0.4:.3f}"/><stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="fade" cx=".5" cy=".38" r=".62"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".6" stop-color="#fff" stop-opacity=".4"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="gm"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse" x="{cx%40}" y="6"><path d="M40 0H0V40" fill="none" stroke="{t["line"]}" stroke-width="1"/></pattern>
<filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="dotblur" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="2.5"/></filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gm)"/>
<circle cx="330" cy="110" r="330" fill="url(#g2)"/>
<circle cx="1010" cy="420" r="340" fill="url(#g3)"/>
<circle class="glow" cx="{cx}" cy="{lcy}" r="240" fill="url(#g1)"/>
{streak(440, 70, 170, 1.2, "")}
{streak(206, 90, 1.2, 140, "st2")}
{streak(1010, 212, 180, 1.2, "st3")}
{streak(1046, 52, 1.2, 130, "st4")}
{streak(150, 300, 150, 1.2, "st2")}
{streak(1110, 330, 1.2, 140, "st3")}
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
<rect x="{cx - ew/2 - 18 - 56:.1f}" y="295" width="56" height="1.2" fill="url(#sh)"/>
<rect x="{cx + ew/2 + 18:.1f}" y="295" width="56" height="1.2" fill="url(#sh)"/>
<text class="m" x="{cx + eb_ls/2:.1f}" y="300" text-anchor="middle" font-size="{eb_s}" font-weight="500" letter-spacing="{eb_ls}" fill="{t["accentInk"]}">{eyebrow}</text>
<text class="h" x="{cx - hls/2:.1f}" y="392" text-anchor="middle" font-size="{hs}" font-weight="800" letter-spacing="{hls}" fill="{t["ink"]}">{l1}</text>
<text class="h" x="{cx - hls/2:.1f}" y="478" text-anchor="middle" font-size="{hs}" font-weight="800" letter-spacing="{hls}" fill="{t["ink"]}">{l2a}<tspan fill="url(#hg)">{l2b}</tspan></text>
<text class="s" x="{cx}" y="548" text-anchor="middle" font-size="22" font-weight="500" fill="{t["ink2"]}">{esc(sub)}</text>
{chr(10).join(chip_svg)}
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="23.5" fill="none" stroke="{t["line"]}"/>
</svg>
'''

ORG_ICONS = {
    "web": ['<circle cx="12" cy="12" r="9"/>', '<path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'],
    "mobile": ['<path d="M10.2 1.8h3.6a2 2 0 0 1 2 2v16.4a2 2 0 0 1-2 2h-3.6a2 2 0 0 1-2-2V3.8a2 2 0 0 1 2-2z"/>', '<path d="M11.2 19.1h1.6"/>'],
    "desktop": ['<path d="M5 4h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>', '<path d="M8 20h8M12 16v4"/>'],
}

LAMBDA_ICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="48" height="48">'
               f'<defs>{logo_grad("g")}</defs>'
               f'<polygon points="{LAMBDA_HOLLOW}" fill="none" stroke="url(#g)" stroke-width="0.9"/>'
               f'<polygon points="{LAMBDA_SOLID}" fill="url(#g)"/></svg>\n')

os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)
for t in (LIGHT, DARK):
    write(f"hero-{t['name']}.svg", hero(t))
for name, paths in ORG_ICONS.items():
    write(f"icons/{name}.svg", icon(paths))
write("icons/miso.svg", LAMBDA_ICON)

#!/usr/bin/env python3
"""GitHub social preview cards (1280x640) in the hero's style, as SVG; the
build rasterizes them to PNG for each repository's Settings > Social preview.

    python3 gen_social.py OUT_DIR"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import LIGHT, DARK, MONO, inter, advance, face, esc, logo_grad, LAMBDA_HOLLOW, LAMBDA_SOLID

CARDS = {
    "miso": dict(
        corner_l="dmjio/miso", corner_r="haskell-miso.org",
        eyebrow="A TASTY HASKELL UI FRAMEWORK",
        l1="The React framework", l2a="for ", l2b="Haskell.",
        sub="A fast, composable Haskell library for building web and native user interfaces.",
        chips=["WebAssembly", "JavaScript", "iOS", "Android", "HarmonyOS"]),
    "haskell-miso.org": dict(
        corner_l="haskell-miso/haskell-miso.org", corner_r="haskell-miso.org",
        eyebrow="THE OFFICIAL MISO WEBSITE",
        l1="Docs, examples and blog,", l2a="written in ", l2b="miso.",
        sub="Prerendered to static HTML, then hydrated with WebAssembly.",
        chips=["Static prerender", "WASM hydration", "MicroHs", "GitHub Pages"]),
}

def card(t, c):
    W, H = 1280, 640
    cx = W / 2
    f_head, f_sub = inter(800, 32), inter(500, 22)
    hs, hls = 80, -3.4
    eb_s, eb_ls = 14.5, 4.4
    ch_s, co_s = 14, 15
    mono_text = c["eyebrow"] + "".join(c["chips"]) + c["corner_l"] + c["corner_r"]
    css_fonts = (face("H", f_head, c["l1"] + c["l2a"] + c["l2b"]) + face("S", f_sub, c["sub"])
                 + face("M", MONO, mono_text))

    wa, wb = advance(f_head, c["l2a"], hs, hls), advance(f_head, c["l2b"], hs, hls)
    x0 = cx - (wa + wb - hls) / 2
    g_x1, g_x2 = x0 + wa, x0 + wa + wb
    ew = advance(MONO, c["eyebrow"], eb_s, eb_ls) - eb_ls
    assert advance(f_head, c["l1"], hs, hls) < W - 160, "headline too wide"
    assert advance(f_sub, c["sub"], 22) < W - 120, "sub too wide"

    s, lcy = 7.8, 146
    lx, ly = cx - 11.7 * s, lcy - 12 * s
    ox, oy, rx, ry = cx, 164, 150, 47
    y_eb, y_l1, y_l2, y_sub, y_ch = 280, 366, 448, 510, 548

    pad, gap = 14, 10
    cws = [advance(MONO, ch, ch_s) + 2 * pad + 14 for ch in c["chips"]]
    total = sum(cws) + gap * (len(c["chips"]) - 1)
    chip_svg, x = [], cx - total / 2
    for ch, w in zip(c["chips"], cws):
        chip_svg.append(f'<rect x="{x:.1f}" y="{y_ch}" width="{w:.1f}" height="32" rx="16" fill="{t["elev"]}" stroke="{t["line"]}"/>')
        chip_svg.append(f'<circle cx="{x+pad+3:.1f}" cy="{y_ch+16}" r="3.2" fill="url(#lg)"/>')
        chip_svg.append(f'<text class="m" x="{x+pad+14:.1f}" y="{y_ch+20.8}" font-size="{ch_s}" fill="{t["ink2"]}">{esc(ch)}</text>')
        x += w + gap

    def streak(x, y, w, h):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{"sh" if w > h else "sv"})" opacity=".8"/>'

    lam = (f'<polygon points="{LAMBDA_HOLLOW}" fill="none" stroke="url(#lg)" stroke-width="0.7" stroke-linejoin="miter"/>'
           f'<polygon points="{LAMBDA_SOLID}" fill="url(#lg)"/>')
    lam_glow = (f'<polygon points="{LAMBDA_SOLID}" fill="{t["accent2"]}"/>'
                f'<polygon points="{LAMBDA_HOLLOW}" fill="none" stroke="{t["accent2"]}" stroke-width="0.7"/>')
    arc = lambda a, b, r1, r2: f'M{a},{oy} A{r1},{r2} 0 0 1 {b},{oy}'
    rx2, ry2 = rx - 10, ry - 4
    # orbit dot at ~35deg on the front arc
    import math
    th = math.radians(35)
    dx, dy = ox + rx * math.cos(th), oy + ry * math.sin(th)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<style>{css_fonts}
.h{{font-family:H,sans-serif}}.s{{font-family:S,sans-serif}}.m{{font-family:M,monospace}}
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
</defs>
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gm)"/>
<circle cx="330" cy="100" r="330" fill="url(#g2)"/>
<circle cx="1010" cy="410" r="340" fill="url(#g3)"/>
<circle cx="{cx}" cy="{lcy}" r="240" fill="url(#g1)"/>
{streak(390, 38, 140, 1.2)}
{streak(206, 110, 1.2, 140)}
{streak(1010, 200, 180, 1.2)}
{streak(1046, 70, 1.2, 130)}
{streak(100, 246, 150, 1.2)}
{streak(1110, 320, 1.2, 140)}
<text class="m" x="48" y="60" font-size="{co_s}" fill="{t["ink2"]}">{esc(c["corner_l"])}</text>
<text class="m" x="{W-48}" y="60" text-anchor="end" font-size="{co_s}" fill="{t["ink2"]}">{esc(c["corner_r"])}</text>
<path d="{arc(ox-rx, ox+rx, rx, ry)}" fill="none" stroke="{t["accent"]}" stroke-opacity=".55" stroke-width="1.3"/>
<path d="{arc(ox-rx2, ox+rx2, rx2, ry2)}" fill="none" stroke="{t["accent"]}" stroke-opacity=".28" stroke-width="1"/>
<g transform="translate({lx:.2f} {ly:.2f}) scale({s})" opacity="{t["lamGlow"]}" filter="url(#blur)">{lam_glow}</g>
<g transform="translate({lx:.2f} {ly:.2f}) scale({s})">{lam}</g>
<path d="{arc(ox+rx, ox-rx, rx, ry)}" fill="none" stroke="{t["accent"]}" stroke-opacity=".7" stroke-width="1.3"/>
<path d="{arc(ox+rx2, ox-rx2, rx2, ry2)}" fill="none" stroke="{t["accent"]}" stroke-opacity=".35" stroke-width="1"/>
<circle cx="{dx:.1f}" cy="{dy:.1f}" r="9" fill="{t["accent"]}" opacity=".7" filter="url(#dotblur)"/>
<circle cx="{dx:.1f}" cy="{dy:.1f}" r="5.5" fill="{t["accent2"]}"/>
<rect x="{cx - ew/2 - 18 - 56:.1f}" y="{y_eb-5}" width="56" height="1.2" fill="url(#sh)"/>
<rect x="{cx + ew/2 + 18:.1f}" y="{y_eb-5}" width="56" height="1.2" fill="url(#sh)"/>
<text class="m" x="{cx + eb_ls/2:.1f}" y="{y_eb}" text-anchor="middle" font-size="{eb_s}" font-weight="500" letter-spacing="{eb_ls}" fill="{t["accentInk"]}">{esc(c["eyebrow"])}</text>
<text class="h" x="{cx - hls/2:.1f}" y="{y_l1}" text-anchor="middle" font-size="{hs}" font-weight="800" letter-spacing="{hls}" fill="{t["ink"]}">{esc(c["l1"])}</text>
<text class="h" x="{cx - hls/2:.1f}" y="{y_l2}" text-anchor="middle" font-size="{hs}" font-weight="800" letter-spacing="{hls}" fill="{t["ink"]}">{esc(c["l2a"])}<tspan fill="url(#hg)">{esc(c["l2b"])}</tspan></text>
<text class="s" x="{cx}" y="{y_sub}" text-anchor="middle" font-size="22" font-weight="500" fill="{t["ink2"]}">{esc(c["sub"])}</text>
{chr(10).join(chip_svg)}
</svg>
'''

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, c in CARDS.items():
        for t in (DARK, LIGHT):
            with open(os.path.join(out, f"social-{name}-{t['name']}.svg"), "w") as f:
                f.write(card(t, c))
    print("ok")

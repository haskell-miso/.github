// Composites the product shot for the haskell-miso.org README: the site in a
// browser window with the counter example over it.
//   bun composite.ts SHOTS_DIR OUT_DIR
// reads SHOTS_DIR/{site,code}-{light,dark}.png (from site.ts), writes
// OUT_DIR/screenshot-{light,dark}.png.
import { writeFileSync } from "fs";
import { launch, inter } from "./browser.ts";
const [shots, out] = process.argv.slice(2);
if (!shots || !out) throw new Error("usage: bun composite.ts SHOTS_DIR OUT_DIR");
const INTER = inter();
const T = {
  light: { bg: "#fbfaf7", bar: "#f4f1ea", line: "#e2ddd3", ink: "#4b463e", url: "#ffffff",
           shadow: "0 1px 2px rgba(20,18,16,.06), 0 28px 60px -22px rgba(20,18,16,.38)", glow: "rgba(240,138,36,.22)" },
  dark:  { bg: "#0e0d0b", bar: "#1a1815", line: "#2e2a24", ink: "#cfc8bc", url: "#0e0d0b",
           shadow: "0 1px 2px rgba(0,0,0,.5), 0 30px 70px -18px rgba(0,0,0,.85)", glow: "rgba(255,184,74,.16)" },
};
const b = await launch();
for (const scheme of ["light", "dark"] as const) {
  const t = T[scheme];
  const html = `<!doctype html><html><head><style>
@font-face{font-family:Inter;src:url(file://${INTER})}
html,body{margin:0;background:transparent}
.stage{position:relative;width:1340px;height:870px;font-family:Inter,sans-serif}
.glow{position:absolute;inset:60px 120px 40px 120px;background:radial-gradient(closest-side,${t.glow},transparent);filter:blur(10px)}
.win{position:absolute;left:52px;top:36px;width:1000px;border-radius:14px;overflow:hidden;background:${t.bg};box-shadow:0 0 0 1px ${t.line},${t.shadow}}
.bar{height:42px;background:${t.bar};border-bottom:1px solid ${t.line};display:flex;align-items:center;position:relative}
.dots{display:flex;gap:8px;padding-left:16px}.dots i{width:12px;height:12px;border-radius:50%;display:block}
.url{position:absolute;left:50%;transform:translateX(-50%);height:26px;padding:0 14px;border-radius:8px;background:${t.url};border:1px solid ${t.line};
     display:flex;align-items:center;gap:7px;font-size:13px;font-weight:500;color:${t.ink};letter-spacing:-.01em}
.win img{display:block;width:1000px}
.panel{position:absolute;right:48px;bottom:78px;width:468px;padding:10px;border-radius:18px;background:${t.bg};box-shadow:0 0 0 1px ${t.line},${t.shadow}}
.panel img{display:block;width:100%;border-radius:10px}
</style></head><body><div class="stage">
<div class="win"><div class="bar"><div class="dots"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>
<div class="url"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>haskell-miso.org</div></div>
<img src="file://${shots}/site-${scheme}.png"></div>
<div class="panel"><img src="file://${shots}/code-${scheme}.png"></div>
</div></body></html>`;
  const file = `${shots}/composite-${scheme}.html`;
  writeFileSync(file, html);
  const p = await b.newPage();
  await p.setViewport({ width: 1340, height: 870, deviceScaleFactor: 1.5 });
  await p.goto(`file://${file}`, { waitUntil: "load" });
  await new Promise(r => setTimeout(r, 500));
  await p.screenshot({ path: `${out}/screenshot-${scheme}.png`, omitBackground: true, clip: { x: 0, y: 0, width: 1340, height: 870 } });
  await p.close();
}
await b.close();

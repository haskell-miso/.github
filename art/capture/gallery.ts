// Composites the app screenshots into the bento gallery:
//   bun gallery.ts APPS_DIR OUT_DIR
// reads APPS_DIR/app-NAME.png (from apps.ts), writes OUT_DIR/gallery-{light,dark}.png.
import { writeFileSync } from "fs";
import { launch, inter } from "./browser.ts";
const [apps, out] = process.argv.slice(2);
if (!apps || !out) throw new Error("usage: bun gallery.ts APPS_DIR OUT_DIR");
const INTER = inter();
const tiles: [string, string, string, string?][] = [
  // file, label, object-position, class
  ["threejs", "three.js", "center 58%;transform:scale(1.16);transform-origin:52% 56%", "big"],
  ["mahjong", "Mahjong", "center 45%"],
  ["texasholdem", "Texas Hold 'em", "center 50%"],
  ["sudoku", "Sudoku", "center 50%"],
  ["chess", "Chess", "center 50%"],
  ["solitaire", "Solitaire", "center 18%"],
  ["mario", "Mario", "center 40%"],
  ["2048", "2048", "center;object-fit:contain;background:#faf8ef"],
  ["tetris", "Tetris", "center 45%"],
];
const T = {
  light: { line: "rgba(20,18,16,.10)", shadow: "0 1px 2px rgba(20,18,16,.06), 0 14px 30px -14px rgba(20,18,16,.30)" },
  dark: { line: "rgba(255,255,255,.08)", shadow: "0 1px 2px rgba(0,0,0,.5), 0 16px 34px -14px rgba(0,0,0,.8)" },
};
const b = await launch();
for (const scheme of ["light", "dark"] as const) {
  const t = T[scheme];
  const html = `<!doctype html><html><head><style>
@font-face{font-family:Inter;src:url(file://${INTER})}
html,body{margin:0;background:transparent}
.stage{width:1280px;height:664px;padding:24px;box-sizing:border-box;font-family:Inter,sans-serif}
.grid{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:196px;gap:14px;width:1232px}
.tile{position:relative;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px ${t.line},${t.shadow};background:#111}
.tile.big{grid-column:span 2;grid-row:span 2;border-radius:18px}
.tile img{width:100%;height:100%;object-fit:cover;display:block}
.tile::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06);pointer-events:none}
.label{position:absolute;left:10px;bottom:10px;display:flex;align-items:center;gap:7px;padding:5px 11px 5px 9px;border-radius:999px;
  background:rgba(14,13,11,.74);backdrop-filter:blur(8px);color:#f6f1e8;font-size:12.5px;font-weight:600;letter-spacing:-.01em;
  box-shadow:0 0 0 1px rgba(255,255,255,.08)}
.big .label{left:14px;bottom:14px;font-size:14.5px;padding:7px 14px 7px 11px}
.dot{width:7px;height:7px;border-radius:50%;background:linear-gradient(135deg,#ffb84a,#f08a24 55%,#e2531f);box-shadow:0 0 8px rgba(240,138,36,.8)}
</style></head><body><div class="stage"><div class="grid">
${tiles.map(([f, l, pos, cls]) => `<div class="tile ${cls ?? ""}"><img src="file://${apps}/app-${f}.png" style="object-position:${pos}"><span class="label"><i class="dot"></i>${l}</span></div>`).join("\n")}
</div></div></body></html>`;
  const file = `${out}/gallery-${scheme}.html`;
  writeFileSync(file, html);
  const p = await b.newPage();
  await p.setViewport({ width: 1280, height: 664, deviceScaleFactor: 1.5 });
  await p.goto(`file://${file}`, { waitUntil: "load" });
  await new Promise(r => setTimeout(r, 500));
  await p.screenshot({ path: `${out}/gallery-${scheme}.png`, omitBackground: true, clip: { x: 0, y: 0, width: 1280, height: 664 } });
  await p.close();
}
await b.close();

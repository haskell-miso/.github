// Rasterizes SVGs to PNGs of the given size, next to them:
//   bun raster.ts WIDTH HEIGHT FILE.svg...
import { launch } from "./browser.ts";
const [ws, hs, ...files] = process.argv.slice(2);
const w = Number(ws), h = Number(hs);
if (!w || !h || files.length === 0) throw new Error("usage: bun raster.ts WIDTH HEIGHT FILE.svg...");
const b = await launch();
for (const f of files) {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  await p.goto(`file://${f}`, { waitUntil: "load" });
  await new Promise(r => setTimeout(r, 400));
  await p.screenshot({ path: f.replace(/\.svg$/, ".png"), clip: { x: 0, y: 0, width: w, height: h } });
  await p.close();
}
await b.close();
console.log("ok");

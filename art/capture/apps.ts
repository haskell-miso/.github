// Screenshots the live apps the gallery shows, mid-game:
//   bun apps.ts OUT_DIR [NAME...]
// writes OUT_DIR/app-NAME.png for each app (all of them by default), from
// https://NAME.haskell-miso.org/.
import type { Page } from "puppeteer-core";
import { launch, sleep } from "./browser.ts";

const out = process.argv[2];
if (!out) throw new Error("usage: bun apps.ts OUT_DIR [NAME...]");

// Clicks the first button or link whose text contains (or, exact, is) TEXT.
const click = (p: Page, text: string, exact = false) => p.evaluate((t, exact) => {
  const el = [...document.querySelectorAll("button, [role=button], a")].find(b => {
    const s = (b.textContent || "").trim();
    return exact ? s === t : s.includes(t);
  }) as HTMLElement | undefined;
  el?.click();
  return !!el;
}, text, exact);

type Job = { name: string; w?: number; h?: number; dsf?: number; act: (p: Page) => Promise<unknown> };
const jobs: Job[] = [
  { name: "threejs", act: () => sleep(2000) },
  { name: "chess", act: async p => { await click(p, "Play white"); await sleep(500); await click(p, "Club"); await sleep(400); await click(p, "Play", true); await sleep(2500); } },
  { name: "mahjong", act: async p => { await click(p, "START GAME"); await sleep(3000); } },
  { name: "sudoku", act: async p => { await click(p, "EASY"); await sleep(3000); } },
  { name: "texasholdem", act: async p => { await click(p, "TAKE A SEAT"); await sleep(6000); } },
  { name: "solitaire", act: () => sleep(2000) },
  { name: "mario", act: () => sleep(2000) },
  { name: "tetris", act: () => sleep(1500) },
  { name: "2048", w: 720, h: 760, dsf: 1.5, act: async p => {
      for (const k of ["ArrowLeft", "ArrowUp", "ArrowRight", "ArrowDown", "ArrowLeft", "ArrowUp",
                       "ArrowLeft", "ArrowDown", "ArrowRight", "ArrowUp", "ArrowLeft", "ArrowUp"] as const) {
        await p.keyboard.press(k); await sleep(220);
      }
      await sleep(600);
    } },
];

const only = process.argv.slice(3);
const b = await launch();
let failed = 0;
for (const j of jobs.filter(j => only.length === 0 || only.includes(j.name))) {
  const p = await b.newPage();
  await p.setViewport({ width: j.w ?? 1200, height: j.h ?? 800, deviceScaleFactor: j.dsf ?? 1 });
  try {
    await p.goto(`https://${j.name}.haskell-miso.org/`, { waitUntil: "load", timeout: 45000 });
    await sleep(7000);
    await j.act(p);
    await p.screenshot({ path: `${out}/app-${j.name}.png` });
    console.log("captured", j.name);
  } catch (e) {
    failed++;
    console.error("failed", j.name, String(e).slice(0, 160));
  }
  await p.close();
}
await b.close();
if (failed) process.exit(1);

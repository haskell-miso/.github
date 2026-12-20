// Screenshots haskell-miso.org for the haskell-miso.org README's product shot:
//   bun site.ts OUT_DIR
// writes OUT_DIR/site-{light,dark}.png (the first screen) and
// OUT_DIR/code-{light,dark}.png (the counter example, clicked to 3).
import { launch, sleep } from "./browser.ts";

const out = process.argv[2];
if (!out) throw new Error("usage: bun site.ts OUT_DIR");

const b = await launch();
for (const scheme of ["light", "dark"]) {
  const p = await b.newPage();
  await p.emulateMediaFeatures([{ name: "prefers-color-scheme", value: scheme }]);
  await p.evaluateOnNewDocument((s) => { try { localStorage.setItem("miso.theme", s); } catch {} }, scheme);

  await p.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
  await p.goto("https://haskell-miso.org", { waitUntil: "networkidle0", timeout: 60000 });
  await sleep(2500);
  await p.screenshot({ path: `${out}/site-${scheme}.png` });

  await p.setViewport({ width: 1240, height: 1000, deviceScaleFactor: 2 });
  await p.reload({ waitUntil: "networkidle0", timeout: 60000 });
  await sleep(6000);
  await p.addStyleTag({ content: ".topbar{display:none!important}" });
  const el = await p.$(".code-split");
  if (!el) throw new Error("no .code-split on haskell-miso.org");
  await el.scrollIntoView();
  await sleep(1500);
  for (let i = 0; i < 3; i++) {
    const ok = await p.evaluate(() => {
      const plus = [...document.querySelectorAll(".demo-pane button")].find(b => b.textContent === "+") as HTMLElement | undefined;
      plus?.click();
      return !!plus;
    });
    if (!ok) throw new Error("no + button in .demo-pane");
    await sleep(300);
  }
  await sleep(800);
  await el.screenshot({ path: `${out}/code-${scheme}.png` });
  console.log("captured", scheme);
  await p.close();
}
await b.close();

import puppeteer from "puppeteer-core";

// Launches the Chrome or Chromium that $CHROME names (the flake's dev shell
// sets it). SwiftShader gives headless Chrome WebGL, for the three.js app.
export function launch() {
  const executablePath = process.env.CHROME;
  if (!executablePath) throw new Error("set CHROME to a Chrome or Chromium binary (`nix develop` sets it)");
  return puppeteer.launch({
    executablePath,
    args: ["--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files",
           "--use-gl=swiftshader", "--enable-unsafe-swiftshader"],
  });
}

export const sleep = (ms: number) => new Promise(r => setTimeout(r, ms));

// Inter's variable font, for pages composited from HTML.
export function inter() {
  const f = process.env.INTER_TTF;
  if (!f) throw new Error("set INTER_TTF to InterVariable.ttf (`nix develop` sets it)");
  return f;
}

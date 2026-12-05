#!/usr/bin/env node
// capture.mjs — real screenshots of a live site/app for a motion piece (never hallucinate UI).
//
//   node capture.mjs <url> <out.png> [--device mobile|desktop] [--selector "css"] [--full]
//                    [--wait 3000] [--hide "css,css"] [--info]
//
// mobile = 430x932 @2x (iPhone-class), desktop = 1440x900 @2x.
// --selector crops to one element. --hide removes overlays (chat bubbles, cookie bars).
// --info prints logo <img> URLs and computed font families (for brand-kit building).
// Use the screenshot as the REFERENCE you rebuild as live DOM inside a device frame when
// the screen must animate (a pasted static screenshot reads as a slideshow).
import { homedir } from "node:os";
const { chromium } = await import(`${process.env.MS_HOME || homedir() + "/.local/share/motion-studio"}/node_modules/playwright/index.mjs`);

const argv = process.argv.slice(2);
const pos = argv.filter((a, i) => !a.startsWith("--") && !(argv[i - 1] || "").match(/^--(device|selector|wait|hide)$/));
const opt = (k, d) => { const i = argv.indexOf("--" + k); return i < 0 ? d : argv[i + 1]; };
const flag = (k) => argv.includes("--" + k);
const [url, out] = pos;
if (!url || !out) { console.error("usage: capture.mjs <url> <out.png> [--device mobile|desktop] [--selector css] [--full] [--wait ms] [--hide css] [--info]"); process.exit(2); }

const dev = opt("device", "mobile");
const vp = dev === "desktop" ? { width: 1440, height: 900 } : { width: 430, height: 932 };
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: vp, deviceScaleFactor: 2, ignoreHTTPSErrors: true });
  // "networkidle" hangs on sites that stream fonts/analytics; load + fixed wait is reliable.
  await page.goto(url, { waitUntil: "load", timeout: 60000 });
  await page.waitForTimeout(+opt("wait", 3000));
  await page.evaluate(() => document.fonts && document.fonts.ready);
  const hide = opt("hide", "");
  if (hide) await page.addStyleTag({ content: hide + "{display:none!important}" });
  if (flag("info")) {
    const info = await page.evaluate(() => ({
      title: document.title,
      logos: [...document.images].map((i) => i.currentSrc).filter((s) => /logo/i.test(s)).slice(0, 10),
      fonts: [...new Set([...document.querySelectorAll("h1,h2,h3,p,a,button,body")].map((e) => getComputedStyle(e).fontFamily))].slice(0, 8),
    }));
    console.log(JSON.stringify(info, null, 1));
  }
  const sel = opt("selector", "");
  if (sel) {
    const el = page.locator(sel).first();
    await el.scrollIntoViewIfNeeded();
    const box = await el.boundingBox();
    if (!box) throw new Error("selector not visible: " + sel);
    await el.screenshot({ path: out });
    console.log(`saved ${out} element ${sel} box=${JSON.stringify(box)}`);
  } else {
    await page.screenshot({ path: out, fullPage: flag("full") });
    console.log(`saved ${out} ${dev} ${vp.width}x${vp.height}@2x${flag("full") ? " full-page" : ""}`);
  }
} finally {
  await browser.close();
}

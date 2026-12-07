#!/usr/bin/env node
// Gera os PNGs da marca Adwright a partir dos SVGs de assets/brand/ (Chromium do playwright).
// Uso: python3 assets/brand/src/build_svgs.py && node scripts/brand_export.mjs
import { chromium } from "playwright";
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const brand = join(dirname(fileURLToPath(import.meta.url)), "..", "assets", "brand");
const jobs = [
  ["icon.svg", "icon-512.png", 512, 512, true],
  ["icon.svg", "icon-256.png", 256, 256, true],
  ["icon.svg", "favicon-32.png", 32, 32, true],
  ["social-preview.svg", "social-preview.png", 1280, 640, false],
  ["readme-banner.svg", "readme-banner.png", 1600, 400, false],
];
const browser = await chromium.launch();
for (const [src, out, w, h, transparent] of jobs) {
  const svg = readFileSync(join(brand, src), "utf8").replace(/width="\d+" height="\d+"/, `width="${w}" height="${h}"`);
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
  writeFileSync(join(brand, out), await page.screenshot({ omitBackground: transparent, clip: { x: 0, y: 0, width: w, height: h } }));
  await page.close();
  console.log("ok", out);
}
await browser.close();

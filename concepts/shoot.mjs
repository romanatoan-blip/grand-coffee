// Screenshot concept screens at real mobile size. usage: node shoot.mjs A-tablo [width] [dpr]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url));
const [concept, w = '390', dpr = '2'] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: +w, height: Math.round(+w * 844 / 390) }, deviceScaleFactor: +dpr });
for (const s of ['home', 'card', 'cart']) {
  await page.goto('file://' + path.join(dir, concept, 'index.html') + '?s=' + s);
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => scrollTo(0, 0));
  await page.waitForTimeout(250);
  const out = path.join(dir, concept, `${s}${w === '390' ? '' : '-' + w}.png`);
  await page.screenshot({ path: out });
  console.log(out);
}
await browser.close();

// Screenshot home-v2 variants. usage: node shoot.mjs v1-scena [widths=390] [--full]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const dir = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const full = args.includes('--full');
const [name, widths = '390'] = args.filter(a => !a.startsWith('--'));
const browser = await chromium.launch();
for (const w of widths.split(',').map(Number)) {
  const page = await browser.newPage({ viewport: { width: w, height: Math.round(w * 844 / 390) }, deviceScaleFactor: 2 });
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  page.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await page.goto('file://' + path.join(dir, name + '.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const out = path.join(dir, 'shots', `${name}-${w}${full ? '-full' : ''}.png`);
  await page.screenshot({ path: out, fullPage: full });
  // overflow check: anything wider than viewport (rails excluded by design)
  const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  console.log(out, over > 0 ? `H-OVERFLOW ${over}px` : 'ok', errs.join(' | '));
}
await browser.close();

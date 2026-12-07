// Exporte chaque élément [data-face] d'une page HTML en PNG (les faces des panneaux, à 1 px = 1 mm × l'échelle).
// usage : node ville/outils/faces.mjs <page.html> <dossier> [échelle=2]
// Un élément marqué data-transparent garde un fond transparent (un graffiti sur un rideau, par exemple).
import { createRequire } from 'node:module';
import { homedir } from 'node:os';
import { pathToFileURL } from 'node:url';
import { mkdirSync } from 'node:fs';
import path from 'node:path';
const require = createRequire(process.env.PLAYWRIGHT_PKG || `${homedir()}/Desktop/Portfolio/tools/package.json`);
const { chromium } = require('playwright');
const [page, out, scale] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const b = await chromium.launch({ channel: 'chrome', headless: true });
const p = await b.newPage({ viewport: { width: 4300, height: 1400 }, deviceScaleFactor: Number(scale || 2) });
await p.goto(pathToFileURL(path.resolve(page)).href, { waitUntil: 'networkidle' });
await p.waitForTimeout(800);
for (const el of await p.$$('[data-face]')) {
  const n = await el.getAttribute('data-face');
  await el.screenshot({ path: `${out}/${n}.png`, omitBackground: (await el.getAttribute('data-transparent')) !== null });   // data-transparent : le fond reste transparent
  console.log('face', n);
}
await b.close();

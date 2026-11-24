// Lit une page de la vitrine le-tabouret-de-bar.com avec un vrai Chrome (headless) et écrit sur la sortie standard
// {"status": <code HTTP>, "html": <page rendue>, "retryAfter": <s>}.
// Pourquoi : depuis le 22-11, la vitrine répond 429 (local_rate_limited) à curl et au client Python sur
// /collections/* et /products/*, mais 200 à un vrai Chrome (constaté le 24-11). Utilisé par tb_produit_du_jour.py.
// Usage : node _Scripts/vitrine_html.mjs <url>
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');

const url = process.argv[2];
const navigateur = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
try {
  const page = await (await navigateur.newContext({ locale: 'fr-FR', viewport: { width: 1440, height: 900 } })).newPage();
  const r = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  const tetes = r ? await r.allHeaders() : {};
  const html = r && r.status() === 200 ? await page.content() : '';
  process.stdout.write(JSON.stringify({ status: r ? r.status() : 0, html, retryAfter: Number(tetes['retry-after'] || 60) }));
} finally {
  await navigateur.close();
}

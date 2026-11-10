// JETABLE (2026-10-06) — pas à pas dans le Chrome du robot (CDP 9444), sans jamais fermer le navigateur.
// Usage : node pw.mjs <action.js> <capture.png>
// action.js : corps d'une fonction async qui reçoit `page` (onglet dédié admin.shopify.com) et renvoie une valeur.
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('/Users/redle/.local/node/lib/node_modules/playwright-core');

const [actionFile, shot] = process.argv.slice(2);
const browser = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.CDP_PORT || 9555}`);
const ctx = browser.contexts()[0];
let page = ctx.pages().find((p) => p.url().includes('admin.shopify.com/store/'));
if (!page) page = await ctx.newPage();
await page.setViewportSize({ width: 1400, height: 1000 });
const action = new Function('page', `return (async () => { ${readFileSync(actionFile, 'utf8')} })();`);
let out;
try {
  out = await action(page);
} catch (e) {
  out = 'ERREUR ' + e.message;
}
if (shot) await page.screenshot({ path: shot });
console.log(JSON.stringify({ url: page.url(), out }, null, 1));
process.exit(0); // jamais browser.close()

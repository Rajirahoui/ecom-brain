// Lit l'apiKey de /dpa/rpc (requête dpa.UserPermissions) sur le Chrome 9230, l'écrit dans .dpa_key.
import { createRequire } from 'node:module';
const require = createRequire('/Users/redle/.local/node/lib/node_modules/');
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const b = await chromium.connectOverCDP('http://127.0.0.1:9230');
const page = await b.contexts()[0].newPage();
let key = null;
page.on('request', r => { if (r.url().includes('/dpa/rpc')) { const m = (r.postData() || '').match(/"apiKey":"([^"]+)"/); if (m) key = m[1]; } });
await page.goto('https://www.semrush.com/analytics/overview/?q=tabouret.fr&searchType=domain&db=fr', { waitUntil: 'domcontentloaded', timeout: 60000 });
await page.waitForTimeout(12000);
const login = await page.locator('text=Log In').count();
console.log('key', !!key, 'loginVisible', login, page.url().slice(0, 80));
if (key) fs.writeFileSync(new URL('./.dpa_key', import.meta.url), key);
await page.close(); process.exit(0);

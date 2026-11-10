// JETABLE (test du 2026-10-06) — recherche AliExpress triée par commandes, livraison France.
// Usage : node ae_search.mjs "<requête>" <sortie.json>
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';

const PORT = 9222;
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const [query, out] = process.argv.slice(2);

async function ensureChrome() {
  try { await fetch(`http://127.0.0.1:${PORT}/json/version`); return; } catch {}
  spawn(CHROME, [`--remote-debugging-port=${PORT}`, '--user-data-dir=/tmp/chrome-dl-product',
    '--no-first-run', '--no-default-browser-check', '--window-size=1400,1000', 'about:blank'],
    { detached: true, stdio: 'ignore' }).unref();
  for (let i = 0; i < 30; i++) {
    await sleep(500);
    try { await fetch(`http://127.0.0.1:${PORT}/json/version`); return; } catch {}
  }
  throw new Error('Chrome ne répond pas');
}

await ensureChrome();
const tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl);
let id = 0; const pending = new Map();
const send = (method, params = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = (expression) => send('Runtime.evaluate', { expression, returnByValue: true }).then((r) => r.result && r.result.value);
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } };
await new Promise((r) => (ws.onopen = r));
await send('Network.enable');
await send('Page.enable');
// Livraison France, euros, français.
for (const domain of ['.aliexpress.com', '.aliexpress.us']) {
  await send('Network.setCookie', { name: 'aep_usuc_f', value: 'site=fra&c_tp=EUR&region=FR&b_locale=fr_FR', domain, path: '/' });
}
const slug = query.trim().toLowerCase().replace(/\s+/g, '-');
const url = `https://fr.aliexpress.com/w/wholesale-${encodeURIComponent(slug)}.html?SortType=total_tranpro_desc&g=y`;
await send('Page.navigate', { url });
await sleep(9000);
for (let i = 0; i < 12; i++) { await evaluate('window.scrollBy(0, 900)'); await sleep(700); }
await sleep(2000);
const res = await evaluate(`(() => {
  const seen = new Map();
  for (const a of document.querySelectorAll('a[href*="/item/"]')) {
    const m = a.href.match(/\\/item\\/(\\d{10,})\\.html/);
    if (!m || seen.has(m[1])) continue;
    let el = a, txt = '';
    for (let k = 0; k < 6 && el; k++) { txt = (el.innerText || '').trim(); if (/€/.test(txt) && txt.length > 40) break; el = el.parentElement; }
    const img = (a.querySelector('img') || (el && el.querySelector('img')) || {}).src || '';
    seen.set(m[1], { id: m[1], text: txt.slice(0, 600), img });
  }
  return JSON.stringify({ title: document.title, url: location.href, n: seen.size, items: [...seen.values()] });
})()`);
const data = JSON.parse(res || '{}');
writeFileSync(out, JSON.stringify({ query, url, ...data }, null, 1));
console.log(data.title, '|', data.n, 'résultats');
// Fermer l'onglet seulement, jamais le navigateur.
await fetch(`http://127.0.0.1:${PORT}/json/close/${tab.id}`);
ws.close();
process.exit(0);

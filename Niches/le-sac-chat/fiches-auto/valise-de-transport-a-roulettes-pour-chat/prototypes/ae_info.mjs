// JETABLE (test du 2026-10-06) — lit prix par coloris, livraison France, note, ventes d'une fiche AliExpress.
// Usage : node ae_info.mjs <id> <sortie.json>
import { writeFileSync } from 'node:fs';
const PORT = 9222;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const [pid, out] = process.argv.slice(2);

const tabs = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
let tab = tabs.find((t) => t.type === 'page' && t.url.includes(pid));
const fresh = !tab;
if (!tab) tab = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl);
let id = 0; const pending = new Map();
const send = (method, params = {}) => new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = (expression) => send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }).then((r) => r.result && r.result.value);
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } };
await new Promise((r) => (ws.onopen = r));
await send('Page.enable');
if (fresh) { await send('Page.navigate', { url: `https://fr.aliexpress.com/item/${pid}.html` }); await sleep(9000); }
else { await send('Page.reload'); await sleep(9000); }

const info = JSON.parse(await evaluate(`(() => {
  const txt = document.body.innerText;
  const pick = (re) => { const m = txt.match(re); return m ? m[0] : null; };
  return JSON.stringify({
    url: location.href,
    title: document.title,
    shipTo: pick(/(Livraison|Expédi\\w+)[^\\n]{0,40}(vers|à)[^\\n]{0,40}/i),
    delivery: [...txt.matchAll(/[^\\n]*(Livraison|livr)[^\\n]*/gi)].map(m => m[0].trim()).filter((s,i,a)=>a.indexOf(s)===i).slice(0, 15),
    sold: pick(/[\\d\\s.,+]+ vendus/i),
    rating: pick(/\\b[1-5][.,]\\d\\b(?=[^\\n]{0,30}(avis|évaluations|Avis))/i),
    reviews: pick(/[\\d\\s.,]+ (avis|évaluations)/i),
    store: pick(/[^\\n]{0,60}(Store|Boutique)[^\\n]{0,40}/),
    price: pick(/\\d+,\\d{2}\\s?€/),
    head: txt.slice(0, 2500),
  });
})()`));

// Prix par coloris : cliquer chaque vignette de SKU et relire le prix.
const skus = JSON.parse(await evaluate(`(() => {
  const els = [...document.querySelectorAll('[class*="sku-item--image"], [class*="sku-item--property"] , [data-sku-col]')];
  return JSON.stringify(els.map((e, i) => ({ i, title: e.getAttribute('title') || (e.querySelector('img')||{}).alt || e.innerText.trim() })));
})()`));
const prices = [];
for (const s of skus) {
  await evaluate(`(() => { const els = [...document.querySelectorAll('[class*="sku-item--image"], [class*="sku-item--property"] , [data-sku-col]')]; els[${s.i}] && els[${s.i}].click(); return 1; })()`);
  await sleep(1500);
  const p = await evaluate(`(() => { const el = document.querySelector('[class*="price-default--current"], [class*="price--current"], [class*="product-price-current"]'); const o = document.querySelector('[class*="price-default--original"], [class*="price--original"]'); return JSON.stringify({ cur: el ? el.innerText.trim() : null, orig: o ? o.innerText.trim() : null, stock: (document.body.innerText.match(/[\\d\\s]+ disponibles?/i)||[null])[0] }); })()`);
  prices.push({ ...s, ...JSON.parse(p) });
}
writeFileSync(out, JSON.stringify({ ...info, prices }, null, 1));
console.log(JSON.stringify({ ...info, head: undefined, prices }, null, 1));
ws.close();
process.exit(0);

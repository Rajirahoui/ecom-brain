// Raw CDP: one own tab, Page.navigate per query, extract ad landing hosts, close own tab only.
import fs from 'fs';
const PORT = 9444; const out = process.argv[2]; const qs = process.argv[3] === '--file' ? fs.readFileSync(process.argv[4], 'utf8').split('\n').map(x => x.trim()).filter(Boolean) : process.argv.slice(3);
const PACE = +(process.env.PACE || 12000);
const res = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out)) : {};
const t = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map();
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const EXTRACT = `(() => {
  const hosts = new Set(), names = new Set();
  for (const a of document.querySelectorAll('a[href]')) {
    const h = a.href;
    if (/googleadservices\\.com\\/pagead\\/aclk|\\/aclk\\?/.test(h)) {
      const m = h.match(/[?&]adurl=([^&]+)/);
      if (m) { try { hosts.add(new URL(decodeURIComponent(m[1])).hostname.replace(/^www\\./,'')); } catch(e){} }
      else hosts.add('aclk-noadurl');
    }
  }
  const txt = document.body.innerText;
  return { url: location.href, hosts: [...hosts], sponsor: (txt.match(/Sponsoris/g)||[]).length, snippet: [...txt.matchAll(/Sponsoris[\\s\\S]{0,3500}/g)].map(m=>m[0].replace(/\\n+/g,' | ')).join(' ##### ') };
})()`;
let captchas = 0;
try {
  await send('Page.enable');
  for (const q of qs) {
    if (res[q]) continue;
    await send('Page.navigate', { url: `https://www.google.fr/search?q=${encodeURIComponent(q)}&hl=fr&gl=fr&uule=w%2BCAIQICIaUGFyaXMsSWxlLWRlLUZyYW5jZSxGcmFuY2U%3D` });
    await sleep(4500);
    const consent = await ev(`(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Tout accepter/.test(b.textContent)); if(b){b.click(); return true} return false})()`);
    if (consent) await sleep(3500);
    const r = await ev(EXTRACT);
    if (!r || /sorry|captcha/i.test(r.url)) {
      captchas = (captchas || 0) + 1; console.log(new Date().toISOString().slice(11,16), 'CAPTCHA on', q, '#' + captchas);
      if (captchas >= 4) break;
      await send('Page.navigate', { url: 'about:blank' }); await sleep(25 * 60 * 1000); qs.splice(qs.indexOf(q) + 1, 0, q); continue;
    }
    res[q] = r; fs.writeFileSync(out, JSON.stringify(res, null, 1));
    console.log(new Date().toISOString().slice(11,16), '==', q, '| sponsor', r.sponsor, '| ads:', r.hosts.join(', '));
    await sleep(PACE + Math.random() * PACE * 0.5);
  }
} finally {
  ws.close(); await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`);
}

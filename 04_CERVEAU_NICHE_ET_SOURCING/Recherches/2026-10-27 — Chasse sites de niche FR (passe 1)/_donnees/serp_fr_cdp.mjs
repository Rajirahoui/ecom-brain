// SPIKE (jetable) : Chrome du robot (9444), un onglet à moi, Google UK, sans cliquer. Ferme seulement mon onglet.
import fs from 'fs';
const PORT = +(process.env.PORT || 9444); const [out, listFile] = process.argv.slice(2);
const qs = fs.readFileSync(listFile, 'utf8').split('\n').map(x => x.trim()).filter(Boolean);
const PACE = +(process.env.PACE || 30000);
const res = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out)) : {};
const REUSE = process.env.REUSE === '1';
const t = REUSE ? (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find(x => x.type === 'page')
                : await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map();
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const EXTRACT = `(() => {
  const ads = new Set(), ext = new Set(), dtld = new Set();
  for (const el of document.querySelectorAll('[data-dtld]')) dtld.add(el.getAttribute('data-dtld').replace(/^www\\./, ''));
  for (const a of document.querySelectorAll('a[href]')) {
    const h = a.href;
    try {
      if (/googleadservices\\.com\\/pagead\\/aclk|\\/aclk\\?/.test(h)) {
        const m = h.match(/[?&]adurl=([^&]+)/);
        if (m) ads.add(new URL(decodeURIComponent(m[1])).hostname.replace(/^www\\./, '')); else ads.add('aclk-noadurl');
        continue;
      }
      const u = new URL(h);
      if (/google\\./.test(u.hostname) && u.pathname === '/url') { const t = u.searchParams.get('url') || u.searchParams.get('q'); if (t) ext.add(new URL(t).hostname.replace(/^www\\./, '')); continue; }
      if (!/google|gstatic|youtube|googleusercontent/.test(u.hostname)) ext.add(u.hostname.replace(/^www\\./, ''));
    } catch (e) {}
  }
  const txt = document.body.innerText;
  return { url: location.href, dtld: [...dtld], ads: [...ads], ext: [...ext], sponsored: (txt.match(/Sponsored|Sponsoris/g) || []).length,
    snippet: [...txt.matchAll(/(Sponsored|Sponsoris)[\\s\\S]{0,2500}/g)].map(m => m[0].replace(/\\n+/g, ' | ')).join(' ##### ').slice(0, 6000) };
})()`;
try {
  await send('Page.enable');
  for (const line of qs) {
    const [q, mode] = line.split('\t');
    const key = `${q}${mode ? ' [' + mode + ']' : ''}`;
    if (res[key]) continue;
    await send('Page.navigate', { url: `https://www.google.fr/search?q=${encodeURIComponent(q)}&hl=fr&gl=fr&uule=w%2BCAIQICIaUGFyaXMsSWxlLWRlLUZyYW5jZSxGcmFuY2U%3D${mode === 'shop' ? '&udm=28' : ''}` });
    await sleep(4500);
    const consent = await ev(`(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Reject all|Tout refuser/.test(b.textContent)); if(b){b.click(); return true} return false})()`);
    if (consent) await sleep(3500);
    const r = await ev(EXTRACT);
    if (!r || /\/sorry\//.test(r.url)) { console.log(new Date().toISOString().slice(11, 19), 'CAPTCHA', key); break; }
    res[key] = { at: new Date().toISOString(), ...r }; fs.writeFileSync(out, JSON.stringify(res, null, 1));
    console.log(new Date().toISOString().slice(11, 19), '==', key, '| sponsored', r.sponsored, '| dtld', r.dtld.length, ':', r.dtld.join(', '));
    await sleep(PACE + Math.random() * PACE * 0.5);
  }
} finally { ws.close(); if (!REUSE) await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`); }

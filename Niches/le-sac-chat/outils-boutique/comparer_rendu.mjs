// Compare le rendu et les erreurs JS entre le thème en ligne et un thème en aperçu, dans un Chrome headless à moi.
// Pour chaque page : erreurs JS, captures pleine page (ordinateur 1440 et mobile 390), poids chargé, scripts bloquants.
// Usage : node comparer_rendu.mjs <port_chrome> <id_theme_apercu> <dossier_sortie>
// Chrome lancé à part : --headless=new --remote-debugging-port=<port> --user-data-dir=<profil temporaire>
import fs from 'node:fs';
const [port, theme, out] = process.argv.slice(2);
const PAGES = ['/', '/collections/sac-transport-chat-extensible', '/products/sac-de-transport-zippe-pour-chaton',
  '/products/sac-a-dos-pliable-ventile-pour-chat', '/blogs/actualites', '/blogs/actualites/comment-choisir-un-sac-de-transport-pour-chat',
  '/pages/notre-histoire', '/cart'];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
fs.mkdirSync(out, { recursive: true });

async function onglet() {
  const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl);
  await new Promise((r) => ws.addEventListener('open', r));
  let id = 0; const wait = new Map(); const erreurs = [];
  ws.addEventListener('message', (e) => {
    const m = JSON.parse(e.data);
    if (m.id && wait.has(m.id)) { wait.get(m.id)(m); wait.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') erreurs.push((m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text || '').split('\n')[0]);
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error' && m.params.entry.source !== 'network') erreurs.push('log: ' + m.params.entry.text.slice(0, 160));
  });
  const cmd = (method, params = {}) => new Promise((r) => { const i = ++id; wait.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await cmd('Page.enable'); await cmd('Runtime.enable'); await cmd('Log.enable');
  return { ws, cmd, erreurs, ev: async (x) => (await cmd('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true })).result?.result?.value };
}

const rapport = [];
for (const version of ['enligne', 'apercu']) {
  const o = await onglet();
  if (version === 'apercu') { await o.cmd('Page.navigate', { url: `https://le-sac-chat.com/?preview_theme_id=${theme}&pb=0` }); await sleep(5000); }
  for (const [nomVue, w, h, mobile] of [['ordi', 1440, 900, false], ['mobile', 390, 844, true]]) {
    await o.cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile });
    for (const p of PAGES) {
      o.erreurs.length = 0;
      await o.cmd('Page.navigate', { url: `https://le-sac-chat.com${p}${p.includes('?') ? '&' : '?'}r=${Date.now()}` });
      await sleep(7000);
      const info = await o.ev(`(function(){
        document.querySelectorAll('[id*=cookie], #shopify-pc__banner, .shopify-pc__banner__dialog, #PBarNextFrameWrapper').forEach(function(b){b.remove()});
        var st=document.createElement('style'); st.textContent='*,*::before,*::after{animation:none!important;transition:none!important}'; document.head.appendChild(st);
        document.querySelectorAll('.product-grid,.testimonials-track,[id^=carousel]').forEach(function(s){s.scrollLeft=0});
        var res=performance.getEntriesByType('resource'); var nav=performance.getEntriesByType('navigation')[0];
        var bloquants=Array.from(document.querySelectorAll('head script[src]:not([defer]):not([async]):not([type=module])')).map(function(s){return s.src.split('?')[0].split('/').pop()});
        var fcp=(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime;
        return {theme:(window.Shopify&&Shopify.theme&&Shopify.theme.id)||null, html:nav?nav.decodedBodySize:0, octets:Math.round(res.reduce(function(a,r){return a+(r.transferSize||0)},0)/1024), requetes:res.length, bloquants:bloquants, fcp:Math.round(fcp||0), hauteur:document.documentElement.scrollHeight};
      })()`);
      await sleep(800);
      const img = await o.cmd('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: Math.min(info.hauteur, 9000), scale: 1 } });
      const fichier = `${out}/${version}_${nomVue}_${p.replace(/[^a-z0-9]+/gi, '_')}.png`;
      fs.writeFileSync(fichier, Buffer.from(img.result.data, 'base64'));
      rapport.push({ version, vue: nomVue, page: p, ...info, erreurs: [...o.erreurs] });
    }
  }
  await o.cmd('Page.close'); o.ws.close();
}
fs.writeFileSync(`${out}/rapport.json`, JSON.stringify(rapport, null, 1));
console.log('fini', rapport.length, 'mesures');

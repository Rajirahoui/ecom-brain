// Robot d'indexation Google du store tabouret, par la Search Console ouverte dans le Chrome debug 9260
// (compte tabouretofficial, propriété sc-domain:le-tabouret-de-bar.com). Reprise du robot du 16/11/2026.
// usage : node _Scripts/gsc_indexer.mjs <urls.txt> <registre.tsv> [--demander]
//   Sans --demander : inspecte seulement et note l'état (sur Google ou non).
//   Avec --demander : demande l'indexation des URL absentes de Google, s'arrête sur « Quota dépassé ».
//   Une page déjà sur Google n'est jamais redemandée : le quota (~10 demandes par 24 h) compte aussi les ratés.
// Registre : quand (UTC) <tab> url <tab> état <tab> résultat. La liste du jour vient de _Scripts/tb_indexation.py.
import { readFileSync, appendFileSync } from 'fs';
const PORT = Number(process.env.GSC_PORT || 9260);
// Chrome gèle les onglets d'arrière-plan : une commande sans réponse arrête le robot au lieu de l'endormir
// (30/11 : 5 h 25 bloqué sur la 1re page, rien noté, jusqu'à la fermeture de Chrome).
const DELAI_CDP = Number(process.env.GSC_DELAI_CDP_MS || 60000);
const [fichier, journal, ...opts] = process.argv.slice(2);
const DEMANDER = opts.includes('--demander');
const urls = readFileSync(fichier, 'utf8').split(/\r?\n/).map(s => s.trim()).filter(Boolean);
const tab = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find(t => t.type === 'page' && t.url.includes('search.google.com/search-console') && !t.url.includes('/sitemaps'));  // depuis Sitemaps, l'inspection ne se lance pas
if (!tab) { console.error('onglet Search Console introuvable'); process.exit(1); }
await fetch(`http://127.0.0.1:${PORT}/json/activate/${tab.id}`);   // le mettre au premier plan le dégèle
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let n = 0; const att = {};
ws.onmessage = m => { const d = JSON.parse(m.data); if (att[d.id]) { att[d.id](d.error ? { erreur: d.error } : d.result); delete att[d.id]; } };
const cmd = (method, params = {}) => new Promise(r => {
  const id = ++n;
  const garde = setTimeout(() => { console.error(`Chrome ne répond plus depuis ${DELAI_CDP / 1000} s (${method}) : onglet gelé ou fermé, arrêt.`); process.exit(1); }, DELAI_CDP);
  att[id] = v => { clearTimeout(garde); r(v); };
  ws.send(JSON.stringify({ id, method, params }));
});
const pause = ms => new Promise(r => setTimeout(r, ms));
const hasard = (a, b) => a + Math.random() * (b - a);
const ev = async expr => { const r = await cmd('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); return r?.result?.value; };
const clic = async (x, y) => { for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased']) { await cmd('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 }); await pause(90); } };
// centre d'un élément feuille visible dont le texte vaut exactement `txt`
const position = txt => ev(`(()=>{const e=[...document.querySelectorAll('span,div,button,a')].filter(x=>x.children.length===0&&x.offsetParent!==null&&(x.innerText||'').trim().toUpperCase()===${JSON.stringify(txt)});if(!e.length)return null;const r=e[e.length-1].getBoundingClientRect();return [Math.round(r.x+r.width/2),Math.round(r.y+r.height/2)]})()`);
const dialogues = () => ev(`[...document.querySelectorAll('[role=dialog],[role=alertdialog]')].map(d=>d.innerText).filter(s=>!/version principale/.test(s)).join(' || ')`);
const masquer = async () => { const p = await position('MASQUER'); if (p) { await clic(...p); await pause(1500); } };
const note = (url, etat, resultat = '') => { const l = [new Date().toISOString().slice(0, 19) + 'Z', url, String(etat).replace(/\s+/g, ' '), resultat].join('\t'); appendFileSync(journal, l + '\n'); console.log(l); };

async function inspecter(url) {
  await masquer();
  const barre = `[...document.querySelectorAll('input')].find(i=>/^Inspecter/.test(i.getAttribute('aria-label')||''))`;
  // fenêtre étroite : la barre est repliée en loupe (bouton « Recherche ») ; cliquer la loupe pour la déplier
  const loupe = await ev(`(()=>{const i=${barre};if(i&&i.offsetParent!==null&&i.getBoundingClientRect().width>0)return null;const b=[...document.querySelectorAll('button[aria-label="Recherche"]')].find(b=>b.offsetParent!==null);if(!b)return null;const r=b.getBoundingClientRect();return [Math.round(r.x+r.width/2),Math.round(r.y+r.height/2)]})()`);
  if (loupe) { await clic(...loupe); await pause(hasard(800, 1400)); }
  const p = await ev(`(()=>{const i=${barre};if(!i||i.getBoundingClientRect().width===0)return null;const r=i.getBoundingClientRect();return [Math.round(r.x+r.width/2),Math.round(r.y+r.height/2)]})()`);
  if (!p) return 'barre introuvable';
  await clic(...p); await pause(hasard(500, 1000));
  await ev(`(()=>{const i=${barre};i.focus();i.select();})()`);
  for (const c of url) { await cmd('Input.insertText', { text: c }); await pause(hasard(25, 70)); }
  await pause(hasard(400, 900));
  const avant = await ev('location.href');   // chaque inspection ouvre une page neuve (id=…) : attendre ce changement
  await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13, text: '\r' });
  await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13 });
  for (let i = 0; i < 40; i++) {           // jusqu'à 120 s : le résultat de l'inspection
    await pause(3000);
    if ((await ev('location.href')) === avant) continue;
    const etat = await ev(`(()=>{const t=document.body.innerText;if(!t.split('\\n').some(l=>l.trim()===${JSON.stringify(url)}))return null;if(/URL n.est pas sur Google|URL n.a pas été indexée/.test(t))return 'absente';if(/URL est sur Google/.test(t))return 'indexée';if(/URL n.est pas disponible|n.est pas dans la propriété/.test(t))return 'hors propriété';return null})()`);
    if (etat) return etat;
  }
  const t = await ev(`document.querySelector('[role=main]')?.innerText.slice(0,300).replace(/\\s+/g,' ')`);
  return 'délai dépassé : ' + t;
}

async function demander() {
  for (let essai = 1; essai <= 2; essai++) {
    let p = null;
    for (let i = 0; i < 40 && !p; i++) { p = await position('DEMANDER UNE INDEXATION'); if (!p) await pause(3000); }
    if (!p) return 'bouton absent';
    await clic(...p);
    for (let i = 0; i < 60; i++) {         // jusqu'à 180 s : le test en direct puis la réponse
      await pause(3000);
      const d = (await dialogues()) || '';
      if (/Indexation demandée/.test(d)) { await masquer(); return 'demandée'; }
      if (/Quota dépassé/i.test(d)) { await masquer(); return 'QUOTA'; }
      if (/Petit problème|problème est survenu/.test(d)) { await masquer(); break; }
    }
    await pause(hasard(4000, 8000));
  }
  return 'erreur (2 essais)';
}

for (const url of urls) {
  const etat = await inspecter(url);
  if (!DEMANDER) { note(url, etat); await pause(hasard(3000, 6000)); continue; }
  if (etat === 'indexée') { note(url, etat, 'déjà sur Google'); await pause(hasard(3000, 6000)); continue; }
  if (etat !== 'absente') { note(url, etat, 'non demandée'); continue; }
  const r = await demander();
  note(url, etat, r);
  if (r === 'QUOTA') { console.log('Quota dépassé : arrêt.'); break; }
  await pause(hasard(5000, 10000));
}
ws.close(); process.exit(0);

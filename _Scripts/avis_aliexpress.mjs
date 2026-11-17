#!/usr/bin/env node
// avis_aliexpress.mjs — récupère les avis d'une fiche AliExpress, en JSON brut.
//
// Pourquoi CDP et pas curl : l'endpoint d'avis exige les cookies et l'empreinte
// d'une vraie session AliExpress. Appelé à froid, il rend une page de garde.
// On navigue donc sur la fiche produit, puis on appelle l'API depuis la page.
//
// Usage : node _Scripts/avis_aliexpress.mjs <productId> <sortie.json> [pages=5]
//
// Sortie : un tableau d'avis bruts, champs d'origine conservés (buyerName masqué
// par AliExpress, buyerFeedback, buyerTranslationFeedback, evalDate, skuInfo...).
// On ne réécrit rien ici : on cite mot pour mot.

import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [produit, sortie, pagesArg] = process.argv.slice(2);
if (!produit || !sortie) {
  console.error('usage: avis_aliexpress.mjs <productId> <sortie.json> [pages]');
  process.exit(1);
}
const pages = Number(pagesArg || 5);
const CHROME = process.platform === 'win32'
  ? 'C:/Program Files/Google/Chrome/Application/chrome.exe'
  : '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9338;

const prof = mkdtempSync(join(tmpdir(), 'avis-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${prof}`, '--no-first-run', '--disable-gpu', '--lang=fr-FR',
  'about:blank'], { stdio: 'ignore' });

const dors = ms => new Promise(r => setTimeout(r, ms));
let cible = null;
for (let i = 0; i < 40 && !cible; i++) {
  await dors(400);
  try {
    const liste = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json())
      .filter(p => p.type === 'page');
    if (liste.length) cible = liste[0];
  } catch {}
}
if (!cible) { console.error('Chrome injoignable'); chrome.kill(); process.exit(1); }

const sock = new WebSocket(cible.webSocketDebuggerUrl);
let id = 0;
const attentes = new Map();
sock.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && attentes.has(m.id)) { attentes.get(m.id)(m); attentes.delete(m.id); }
});
await new Promise(r => sock.addEventListener('open', r));
const envoyer = (method, params = {}) => new Promise(res => {
  const n = ++id;
  attentes.set(n, res);
  sock.send(JSON.stringify({ id: n, method, params }));
});
const evaluer = async expr => {
  const r = await envoyer('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.result?.exceptionDetails) return { erreur: r.result.exceptionDetails.text };
  return r.result?.result?.value;
};

await envoyer('Page.enable');
await envoyer('Runtime.enable');
await envoyer('Page.navigate', { url: `https://fr.aliexpress.com/item/${produit}.html` });
await dors(9000);

const tous = [];
for (let page = 1; page <= pages; page++) {
  const url = 'https://feedback.aliexpress.com/pc/searchEvaluation.do'
    + `?productId=${produit}&lang=fr_FR&country=FR&page=${page}&pageSize=20&filter=all&sort=complex_default`;
  const rep = await evaluer(`fetch(${JSON.stringify(url)}, {credentials:'include'})
    .then(function(r){ return r.text(); })
    .then(function(t){ return t.slice(0, 900000); })
    .catch(function(e){ return 'ERREUR ' + e.message; })`);
  if (typeof rep !== 'string' || rep.startsWith('ERREUR')) {
    console.error('page %d : %s', page, rep?.erreur || rep);
    break;
  }
  let donnees;
  try { donnees = JSON.parse(rep); } catch { console.error('page %d : reponse non JSON', page); break; }
  const lot = donnees?.data?.evaViewList || [];
  if (!lot.length) break;
  tous.push(...lot);
  console.error('page %d : %d avis', page, lot.length);
  await dors(1200);
}

writeFileSync(sortie, JSON.stringify(tous, null, 1));
console.error('%d avis → %s', tous.length, sortie);

sock.close();
chrome.kill();

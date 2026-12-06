// Lecture de la Bibliotheque Meta dans le Chrome debug SANS COMPTE (CDP 9340), au RYTHME ANTI-BLOCAGE de meta-rythme.js
// (rythme choisi par Raji le 07/11/2026, rappele le 06/12 : « oublie pas le process Meta »).
//   - 50 pages par heure de travail au plus, puis 10 min de PAUSE ; une heure commence a la 1re page qui suit une pause.
//   - 9 a 12 s entre deux pages (aussi d'une passe a l'autre : l'heure de la derniere page est gardee dans l'etat).
//   - 4 pages au plus par passe (plafond de la consigne evergreen).
//   - Blocage = ARRET : 2 recherches vides de suite -> le script s'arrete et demande le temoin ; temoin vide -> PAUSE DE 2 H
//     (Raji, 06/12 vers 10h50 : « s'il se bloque tu fais juste une pause de 1 h ou 2, tu ne reessaies pas comme un fou »),
//     puis UN SEUL temoin ; s'il est encore vide -> plus rien avant MINUIT (Raji, 06/12 vers 14h05 : « essaye une fois apres
//     les 2 h ; si ca bloque toujours, tu reessaieras a minuit »), puis 1 seul temoin. Aucune autre page Meta pendant ce temps.
// Usage :
//   node meta-9340.mjs etat                      -> affiche l'heure en cours, les pages restantes, la pause
//   node meta-9340.mjs lire <q1> [q2 q3 q4]      -> lit chaque recherche (statut « toutes », country=ALL ; « domaine::active » = page des actives ;
//                                                   « domaine::exact » = phrase exacte, pour une recherche noyee ; combinable : « domaine::active::exact »)
//   node meta-9340.mjs temoin                    -> lit trybullseyeblower.com ; si vide -> pause « bloque » de 2 h (jusqu'a minuit si c'etait deja le temoin d'apres-pause) ; si plein -> leve le blocage
//   node meta-9340.mjs debloque                  -> leve la pause « bloque » a la main (changement de connexion annonce par Raji)
// Jamais browser.close() : le Chrome doit rester ouvert. Jamais d'identifiants. Jamais d'agent.
import { chromium } from 'file:///C:/Users/redle/AppData/Local/npm-cache/_npx/9833c18b2d85bc59/node_modules/playwright/index.mjs';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';

const DIR = 'C:/Users/redle/OneDrive/Bureau/Ecom Brain Reda/05_CERVEAU_META_ADS/Campagnes/_Recherche-produit/_outils-early/';
const ETAT = DIR + 'meta-rythme-etat.json';
const SORTIE = 'C:/Users/redle/OneDrive/Bureau/Ecom Brain Reda/.playwright-mcp/';
const CFG = { parHeure: 50, heureMs: 3600e3, pauseMs: 600e3, maxParPasse: 4, pace: [9000, 12000], blocageMs: 2 * 3600e3 };

const e = existsSync(ETAT) ? JSON.parse(readFileSync(ETAT, 'utf8'))
  : { debut: 0, pages: 0, derniere: 0, bloque: null, log: [] };
const save = () => { e.log = e.log.slice(-300); writeFileSync(ETAT, JSON.stringify(e, null, 1)); };
const hm = (t) => { const d = new Date(t); return String(d.getHours()).padStart(2, '0') + 'h' + String(d.getMinutes()).padStart(2, '0'); };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function mode(now) {
  if (e.bloque && now < (e.bloque.jusqua || Infinity)) return { mode: 'bloque', raison: e.bloque.raison, jusqua: hm(e.bloque.jusqua) };
  if (e.bloque) return { mode: 'temoin-requis', raison: 'fin de la pause de blocage : lancer UN temoin avant toute autre page' };
  if (!e.debut || now >= e.debut + CFG.heureMs + CFG.pauseMs) return { mode: 'nouvelle-heure', reste: CFG.parHeure };
  if (now >= e.debut + CFG.heureMs) return { mode: 'pause', jusqua: hm(e.debut + CFG.heureMs + CFG.pauseMs) };
  return { mode: 'heure-en-cours', reste: Math.max(0, CFG.parHeure - e.pages), finHeure: hm(e.debut + CFG.heureMs) };
}
const status = () => ({ ...mode(Date.now()), debutHeure: e.debut ? hm(e.debut) : null, pagesDeLHeure: e.pages, dernierePage: e.derniere ? hm(e.derniere) : null });

const READER = `async () => { await new Promise(r => setTimeout(r, 5000)); for (let i = 0; i < 6; i++) { window.scrollBy(0, 5000); await new Promise(r => setTimeout(r, 1800)); }
const t = document.body.innerText; const compteur = (t.match(/~?\\s?[\\d\\s\\u00a0\\u202f]+ résultats?/) || [''])[0].trim();
const vide = /Aucune publicité ne correspond/.test(t);
const blocks = t.split('ID dans la bibliothèque').slice(1);
const M = ['jan','fév','mar','avr','mai','jui','jui','aoû','sep','oct','nov','déc'];
const mi = s => { s = s.toLowerCase(); if (s.startsWith('juin')) return 5; if (s.startsWith('juil')) return 6; return M.findIndex(x => s.startsWith(x)); };
const iso = (a,b,c) => c + '-' + String(mi(b)+1).padStart(2,'0') + '-' + String(+a).padStart(2,'0');
const ds = [], inact = []; const pp = {}; const hist = {}; const po = {};
blocks.forEach(b => { const l = b.split('\\n'); const i = l.indexOf('Sponsorisé'); const p = i > 0 ? l[i-1] : '?'; pp[p] = (pp[p]||0)+1;
  const a = b.match(/Début de (?:la )?diffusion le (\\d+) (\\S+) (\\d{4})/); let d = null, k = '';
  if (a) { d = iso(a[1],a[2],a[3]); ds.push(d); k = 'A'; } else { const c = b.match(/(\\d+) (\\S+) (\\d{4}) - \\d+ \\S+ \\d{4}/); if (c) { d = iso(c[1],c[2],c[3]); inact.push(d); k = 'C'; } }
  if (d) { const m = k + d.slice(0,7); hist[m] = (hist[m]||0)+1; if (!po[p] || d < po[p]) po[p] = d; } });
const liens = {}; document.querySelectorAll('a[href*="l.facebook.com/l.php"]').forEach(a => { try { const u = new URL(new URL(a.href).searchParams.get('u')); const k = u.hostname + u.pathname.slice(0, 50); liens[k] = (liens[k]||0)+1; } catch(e){} });
ds.sort(); inact.sort();
return { compteur, vide, lues: blocks.length, datees: ds.length + inact.length, actives_lues: ds.length, inactives_lues: inact.length,
  plus_anciennes_actives: ds.slice(0,5), plus_ancienne_inactive: inact[0] || null, plus_ancienne_par_page: po, hist, pages: pp, liens }; }`;

async function page9340() {
  const nav = await chromium.connectOverCDP('http://127.0.0.1:9340');
  const ctx = nav.contexts()[0];
  let p = ctx.pages().find((x) => x.url().includes('facebook.com')) || ctx.pages().find((x) => !x.url().startsWith('chrome'));
  if (!p) p = await ctx.newPage();
  return { ctx, p };
}

async function lire(queries) {
  const res = [];
  const { ctx, p } = await page9340();
  let vides = 0;
  for (const q of queries.slice(0, CFG.maxParPasse)) {
    const now = Date.now(); const m = mode(now);
    if (m.mode === 'bloque' || m.mode === 'pause') { res.push({ q, refus: m }); break; }
    if (m.mode === 'temoin-requis' && q !== 'trybullseyeblower.com') { res.push({ q, refus: m }); break; }
    if (m.mode === 'nouvelle-heure') { e.debut = now; e.pages = 0; }
    if (e.pages >= CFG.parHeure) { res.push({ q, refus: 'heure pleine (50 pages)' }); break; }
    const attente = e.derniere + CFG.pace[0] + Math.random() * (CFG.pace[1] - CFG.pace[0]) - Date.now();
    if (attente > 0) await sleep(attente);
    // « domaine::active » = page des pubs actives seulement (sinon page « toutes »)
    // « domaine::exact » (ou « domaine::active::exact ») = recherche en PHRASE EXACTE « "domaine" », pour une recherche noyée
    // (06/12 : dad-bag.com = 50 000 resultats sur les mots « dad » et « bag »)
    const [qq, ...fl] = q.split('::'); const statut = fl.includes('active') ? 'active' : 'all';
    const exact = fl.includes('exact');
    const url = `https://www.facebook.com/ads/library/?active_status=${statut}&ad_type=all&country=ALL&is_targeted_country=false&media_type=all&q=${encodeURIComponent(exact ? `"${qq}"` : qq)}&search_type=${exact ? 'keyword_exact_phrase' : 'keyword_unordered'}&sort_data[mode]=total_impressions&sort_data[direction]=desc`;
    await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    // Sur un profil neuf, Facebook recharge la page une fois tout seul (controle rd_challenge) : on attend ce rechargement,
    // on ne recharge JAMAIS nous-memes (06/12 : « Execution context was destroyed » au 1er essai).
    let r = null;
    // 06/12 11h31 : la lecture de pawfresh.be a fige plus de 2 min (page pourtant chargee, 53 cartes) et le timeout du shell
    // a tue le script sans rien imprimer -> delai de 120 s par lecture : la page est comptee (Meta l'a servie), on s'arrete proprement.
    const FIGE = Symbol('fige');
    for (let essai = 0; essai < 3 && !r; essai++) {
      try { r = await Promise.race([p.evaluate(`(${READER})()`), sleep(120000).then(() => FIGE)]); }
      catch (err) { if (!/context was destroyed|navigation/i.test(String(err))) throw err; await p.waitForLoadState('domcontentloaded').catch(() => {}); await sleep(3000); }
      if (r === FIGE) { e.pages += 1; e.derniere = Date.now(); e.log.push({ t: hm(e.derniere), q, fige: true }); save(); res.push({ q, fige: 'lecture > 120 s : page comptee, rien lu ; a relire a la passe suivante' }); return res; }
    }
    if (!r) throw new Error('page jamais stable apres 3 essais (aucun rechargement fait par le script)');
    e.pages += 1; e.derniere = Date.now(); e.log.push({ t: hm(e.derniere), q, lues: r.lues, compteur: r.compteur }); save();
    const cookies = (await ctx.cookies('https://www.facebook.com')).map((c) => c.name);
    const out = { q, cookies, ...r };
    writeFileSync(SORTIE + `meta9340-${q.replace(/[^\w.-]/g, '_')}.json`, JSON.stringify(out, null, 1));
    res.push(out);
    vides = (r.lues === 0) ? vides + 1 : 0;
    if (vides >= 2) { res.push({ arret: '2 recherches vides de suite : lire le temoin (node meta-9340.mjs temoin), rien d enregistrer' }); break; }
  }
  return res;
}

const [cmd, ...args] = process.argv.slice(2);
let out;
if (cmd === 'etat') out = status();
else if (cmd === 'debloque') { e.bloque = null; save(); out = status(); }
else if (cmd === 'temoin') {
  const r = await lire(['trybullseyeblower.com']);
  const t = r[0];
  if (t && !t.refus && t.lues === 0) {
    // Regle de Raji (06/12 vers 14h05) : 1er temoin vide -> pause de 2 h ; temoin vide APRES cette pause -> plus rien avant minuit.
    const minuit = new Date(); minuit.setHours(24, 0, 0, 0);
    const suite = e.bloque
      ? { txt: 'temoin encore vide apres la pause -> pause jusqu a minuit puis 1 seul temoin', jusqua: minuit.getTime() }
      : { txt: 'pause de 2 h puis 1 seul temoin', jusqua: Date.now() + CFG.blocageMs };
    e.bloque = { raison: `temoin vide le ${hm(Date.now())} (cookies : ${(t.cookies || []).join(',')}) -> ${suite.txt} ; prevenir Raji`, jusqua: suite.jusqua }; save();
  }
  else if (t && !t.refus && t.lues > 0 && e.bloque) { e.bloque = null; save(); }
  out = { temoin: t, etat: status() };
} else if (cmd === 'lire') out = { resultats: await lire(args), etat: status() };
else out = { erreur: 'commande inconnue', usage: 'etat | lire <q...> | temoin | debloque' };
console.log(JSON.stringify(out));
process.exit(0);

// Client du Centre de transparence publicitaire Google (appels internes, région France, format Shopping).
// Les appels passent par une page Chrome sans fenêtre : un appel direct hors page est refusé (429) après une quinzaine de requêtes.
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

export const FR = 2250;
const SHOPPING = 4;
// 15 s entre deux appels : à 5 s, l'adresse belge de Raji a pris la page « sorry » après ~220 appels (2026-10-28, 2 h 48).
export const ECART_MS = 15000;
const JOUR_MS = 864e5;

export const ymd = date => +date.toISOString().slice(0, 10).replace(/-/g, '');

export function ageJours(iso, aujourdhui = new Date()) {
  const jour = Date.UTC(aujourdhui.getUTCFullYear(), aujourdhui.getUTCMonth(), aujourdhui.getUTCDate());
  return Math.round((jour - Date.parse(`${iso}T00:00:00Z`)) / JOUR_MS);
}

export const reqSuggestions = mot => ({ '1': mot, '2': 50, '3': 50 });

export function reqAnnonces({ domaine, annonceur, pays = FR, jours = 7, aujourdhui = new Date() }) {
  const filtre = { '6': ymd(new Date(aujourdhui.getTime() - jours * JOUR_MS)), '7': ymd(aujourdhui), '8': [pays] };
  if (domaine) filtre['12'] = { '1': domaine, '2': true };
  if (annonceur) filtre['13'] = { '1': [annonceur] };
  filtre['14'] = [SHOPPING];
  return { '2': 100, '3': filtre, '7': { '1': 1, '2': 0, '3': pays } };
}

export const reqDetail = (annonceur, annonce, pays = FR) => ({ '1': annonceur, '2': annonce, '5': { '1': 1, '2': 0, '3': pays } });

function lireJson(texte) {
  let j;
  try { j = JSON.parse(texte); } catch { throw new Error('réponse illisible'); }
  if (!j || typeof j !== 'object' || Array.isArray(j)) throw new Error('réponse illisible');
  return j;
}

const isoDeSecondes = s => (s ? new Date(Number(s) * 1000).toISOString().slice(0, 10) : null);
const isoDeAaaammjj = n => (n ? `${String(n).slice(0, 4)}-${String(n).slice(4, 6)}-${String(n).slice(6, 8)}` : null);
const nombreOuNull = v => (v === undefined || v === null || v === '' ? null : Number(v));

export function lireSuggestions(texte) {
  const liste = lireJson(texte)['1'] ?? [];
  if (!Array.isArray(liste)) throw new Error('réponse illisible');
  return {
    domaines: liste.filter(x => x['2']?.['1']).map(x => x['2']['1'].toLowerCase()),
    annonceurs: liste.filter(x => x['1']?.['1']).map(x => x['1']['1']),
  };
}

const illisible = () => { throw new Error('réponse illisible'); };

export function lireAnnonces(texte) {
  const liste = lireJson(texte)['1'];
  if (liste === undefined) return [];
  if (!Array.isArray(liste)) illisible();
  return liste
    .map(c => {
      if (!c || typeof c['1'] !== 'string' || typeof c['2'] !== 'string' || !/^\d+$/.test(String(c['6']?.['1'] ?? ''))) illisible();
      return { annonceur: c['1'], annonce: c['2'], format: c['4'] ?? null, debutGlobal: isoDeSecondes(c['6']['1']), finGlobal: isoDeSecondes(c['7']?.['1']), domaine: c['14'] ?? null, nom: c['12'] ?? null };
    })
    .sort((a, b) => a.debutGlobal.localeCompare(b.debutGlobal));
}

// La recherche est filtrée sur le pays : une annonce rendue sans entrée pour ce pays, ou sans ses dates, est une réponse
// que l'on ne sait pas lire, jamais un « non validé ». Seuls les affichages absents sont un vrai verdict.
export function lireEntreePays(texte, pays = FR) {
  const detail = lireJson(texte)['1'];
  if (!detail || typeof detail !== 'object' || !Array.isArray(detail['17'])) illisible();
  const entree = detail['17'].find(x => x && x['1'] === pays);
  if (!entree || !entree['7'] || !entree['5']) illisible();
  return { debut: isoDeAaaammjj(entree['7']), fin: isoDeAaaammjj(entree['5']), affMin: nombreOuNull(entree['2']), affMax: nombreOuNull(entree['3']) };
}

export function codeSortie(message) {
  const http = /^HTTP (\d{3})/.exec(message);
  if (http) return +http[1] === 429 || +http[1] >= 500 ? 3 : 4;
  if (message === 'réseau coupé' || message === 'page bloquée') return 3;
  // Chrome fermé en cours de passe (mémoire saturée, plantage) : la passe attend sur place et reprend avec un Chrome neuf.
  if (/Target page, context or browser has been closed/.test(message)) return 3;
  return message === 'réponse illisible' ? 4 : 1;
}

// La connexion (VPN de Raji, wifi) lâche parfois quelques secondes : l'appel en cours échoue en « Failed to fetch ».
// On attend et on réessaie ; si la coupure dure, la passe s'arrête comme sur un frein et reprendra plus tard.
export async function avecReprises(appel, { essais = 3, pauseMs = 30000, attendre }) {
  for (let essai = 1; ; essai++) {
    try {
      return await appel();
    } catch (e) {
      if (!/Failed to fetch/.test(e.message)) throw e;
      if (essai >= essais) throw new Error('réseau coupé');
      await attendre(pauseMs);
    }
  }
}

// Google renvoie une adresse qu'il juge suspecte vers sa page « sorry » : c'est un frein, la passe reprendra plus tard.
export const pageBloquee = url => /^https:\/\/www\.google\.[a-z.]+\/sorry\//.test(url);

export function lirePaire(paire) {
  const i = paire.indexOf('=');
  return { annonceur: paire.slice(0, i), domaine: paire.slice(i + 1) };
}

export async function ouvrirSession() {
  const require = createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/');
  const { chromium } = require('playwright');
  const navigateur = await chromium.launch({ channel: 'chrome', headless: true });
  const page = await (await navigateur.newContext({ locale: 'fr-FR' })).newPage();
  await page.goto('https://adstransparency.google.com/?region=FR&preset-date=Last+7+days&platform=SHOPPING', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(6000);
  if (pageBloquee(page.url())) {
    await navigateur.close();
    throw new Error('page bloquée');
  }
  let dernier = 0;
  return {
    async appel(service, requete) {
      const attente = dernier + ECART_MS - Date.now();
      if (attente > 0) await page.waitForTimeout(attente);
      dernier = Date.now();
      const r = await avecReprises(() => page.evaluate(async ([service, requete]) => {
        const rep = await fetch(`/anji/_/rpc/${service}?authuser=0`, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: 'f.req=' + encodeURIComponent(JSON.stringify(requete)) });
        return { statut: rep.status, texte: await rep.text() };
      }, [service, requete]), { attendre: ms => page.waitForTimeout(ms) });
      if (r.statut !== 200) throw new Error(`HTTP ${r.statut}`);
      return r.texte;
    },
    fermer: () => navigateur.close(),
  };
}

const lienAnnonce = (annonceur, annonce) => `https://adstransparency.google.com/advertiser/${annonceur}/creative/${annonce}?region=FR`;
const ligne = objet => process.stdout.write(JSON.stringify(objet) + '\n');

// Le filtre Shopping renvoie aussi les annonces texte qui ont débordé sur l'onglet Shopping (format 1).
// Seule une annonce produit (format 2) prouve qu'un site vend sur Google Shopping.
const PRODUIT = 2;

export async function controle(session, domaine) {
  const annonces = lireAnnonces(await session.appel('SearchService/SearchCreatives', reqAnnonces({ domaine }))).filter(a => a.format === PRODUIT);
  const sortie = { domaine, actives7j: annonces.length, annonces: [] };
  const assezAncienne = annonces.length > 0 && ageJours(annonces[0].debutGlobal) >= 90;
  for (const a of assezAncienne ? annonces.slice(0, 2) : []) {
    const pays = lireEntreePays(await session.appel('LookupService/GetCreativeById', reqDetail(a.annonceur, a.annonce)));
    sortie.annonces.push({ lien: lienAnnonce(a.annonceur, a.annonce), debut: pays.debut, fin: pays.fin, affMin: pays.affMin, affMax: pays.affMax, annonceur: a.annonceur, nom: a.nom });
  }
  return sortie;
}

async function cli([commande, ...args]) {
  const session = await ouvrirSession();
  try {
    if (commande === 'brut') process.stdout.write(await session.appel(args[0], JSON.parse(args[1])));
    else if (commande === 'suggestions') for (const mot of args) ligne({ mot, ...lireSuggestions(await session.appel('SearchService/SearchSuggestions', reqSuggestions(mot))) });
    else if (commande === 'controle') for (const domaine of args) ligne(await controle(session, domaine));
    else if (commande === 'paires') {
      const annoncesDe = new Map();
      for (const { annonceur, domaine } of args.map(lirePaire)) {
        if (!annoncesDe.has(domaine)) annoncesDe.set(domaine, lireAnnonces(await session.appel('SearchService/SearchCreatives', reqAnnonces({ domaine }))));
        ligne({ annonceur, domaine, correspond: annoncesDe.get(domaine).some(a => a.annonceur === annonceur) });
      }
    } else if (commande === 'annonceur') {
      const [annonceur, ...domaines] = args;
      for (const domaine of domaines) {
        const annonces = lireAnnonces(await session.appel('SearchService/SearchCreatives', reqAnnonces({ domaine })));
        ligne({ annonceur, domaine, correspond: annonces.some(a => a.annonceur === annonceur) });
      }
    } else throw new Error(`commande inconnue : ${commande}`);
  } finally {
    await session.fermer();
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  cli(process.argv.slice(2)).catch(e => {
    const code = codeSortie(e.message);
    if (code === 1) console.error(e.message);
    else ligne({ arret: e.message });
    process.exitCode = code;
  });
}

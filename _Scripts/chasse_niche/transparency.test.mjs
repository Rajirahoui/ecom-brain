import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { reqAnnonces, reqSuggestions, reqDetail, ageJours, lireSuggestions, lireAnnonces, lireEntreePays, codeSortie, lirePaire, avecReprises, controle, pageBloquee, ECART_MS, ARGS_CHROME, partager, enParallele, pireErreur } from './transparency.mjs';

const fx = nom => readFileSync(new URL(`./fixtures/${nom}`, import.meta.url), 'utf8');

test('reqAnnonces : domaine, France, 7 jours, Shopping', () => {
  const r = reqAnnonces({ domaine: 'beaumiroir.fr', aujourdhui: new Date('2026-10-27T12:00:00Z') });
  assert.deepEqual(r, { '2': 100, '3': { '6': 20261020, '7': 20261027, '8': [2250], '12': { '1': 'beaumiroir.fr', '2': true }, '14': [4] }, '7': { '1': 1, '2': 0, '3': 2250 } });
});

test('reqAnnonces : filtre annonceur', () => {
  const r = reqAnnonces({ annonceur: 'AR123', aujourdhui: new Date('2026-10-27T12:00:00Z') });
  assert.deepEqual(r['3']['13'], { '1': ['AR123'] });
  assert.equal(r['3']['12'], undefined);
});

test('reqSuggestions et reqDetail', () => {
  assert.deepEqual(reqSuggestions('miroir'), { '1': 'miroir', '2': 50, '3': 50 });
  assert.deepEqual(reqDetail('AR1', 'CR2'), { '1': 'AR1', '2': 'CR2', '5': { '1': 1, '2': 0, '3': 2250 } });
});

test('ageJours', () => assert.equal(ageJours('2026-07-29', new Date('2026-10-27T12:00:00Z')), 90));

test('import depuis node -e (sans argv[1]) : aucune erreur', () => {
  const r = spawnSync(process.execPath, ['-e', "import('./transparency.mjs').then(m => console.log(typeof m.reqAnnonces))"], { cwd: new URL('.', import.meta.url), encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
  assert.equal(r.stdout.trim(), 'function');
});

test('lireSuggestions : domaines de miroirs', () => {
  const s = lireSuggestions(fx('suggestions-miroir.json'));
  assert.ok(s.domaines.includes('beaumiroir.fr'));
  assert.ok(s.domaines.every(d => d === d.toLowerCase()));
});

test('lireAnnonces : triées de la plus ancienne à la plus récente, avec domaine', () => {
  const L = lireAnnonces(fx('annonces-beaumiroir.json'));
  assert.ok(L.length >= 1);
  assert.equal(L[0].domaine, 'beaumiroir.fr');
  assert.match(L[0].annonceur, /^AR\d+$/);
  assert.match(L[0].debutGlobal, /^\d{4}-\d{2}-\d{2}$/);
  for (let i = 1; i < L.length; i++) assert.ok(L[i - 1].debutGlobal <= L[i].debutGlobal);
});

test('lireAnnonces : filtre annonceur, domaine absent -> null', () => {
  const L = lireAnnonces(fx('annonces-annonceur.json'));
  assert.ok(L.length >= 1);
  assert.equal(L[0].domaine, null);
});

test('lireEntreePays : France lue dans le champ 17', () => {
  const e = lireEntreePays(fx('detail-beaumiroir.json'));
  assert.deepEqual(e, { debut: '2026-07-23', fin: '2026-10-27', affMin: 200000, affMax: 225000 });
});

const sans = (nom, chemin) => { const j = JSON.parse(fx(nom)); const cles = chemin.split('.'); let o = j; for (const k of cles.slice(0, -1)) o = o[k]; delete o[cles.at(-1)]; return JSON.stringify(j); };
const entreeFrSans = cle => { const j = JSON.parse(fx('detail-beaumiroir.json')); delete j['1']['17'].find(e => e['1'] === 2250)[cle]; return JSON.stringify(j); };

test('lireEntreePays : pays absent de la réponse -> réponse illisible (la recherche était filtrée sur la France)', () =>
  assert.throws(() => lireEntreePays(fx('detail-beaumiroir.json'), 2826), /réponse illisible/));
test('lireEntreePays : champ 17 absent -> réponse illisible', () => assert.throws(() => lireEntreePays(sans('detail-beaumiroir.json', '1.17')), /réponse illisible/));
test('lireEntreePays : début (7) ou fin (5) absents -> réponse illisible', () => {
  assert.throws(() => lireEntreePays(entreeFrSans('7')), /réponse illisible/);
  assert.throws(() => lireEntreePays(entreeFrSans('5')), /réponse illisible/);
});
test('lireEntreePays : affichages absents = vrai « aucun affichage »', () => {
  const j = JSON.parse(fx('detail-beaumiroir.json')); const e = j['1']['17'].find(x => x['1'] === 2250); delete e['2']; delete e['3'];
  assert.deepEqual(lireEntreePays(JSON.stringify(j)), { debut: '2026-07-23', fin: '2026-10-27', affMin: null, affMax: null });
});
test('lireAnnonces : {} = zéro annonce', () => assert.deepEqual(lireAnnonces('{}'), []));
test('lireAnnonces : champ 1 qui n est pas une liste -> réponse illisible', () => assert.throws(() => lireAnnonces('{"1":"x"}'), /réponse illisible/));
test('lireAnnonces : annonce sans date de début (6) -> réponse illisible', () => {
  const j = JSON.parse(fx('annonces-beaumiroir.json')); delete j['1'][0]['6'];
  assert.throws(() => lireAnnonces(JSON.stringify(j)), /réponse illisible/);
});
test('lireAnnonces : annonce sans annonceur (1) -> réponse illisible', () => {
  const j = JSON.parse(fx('annonces-beaumiroir.json')); delete j['1'][0]['1'];
  assert.throws(() => lireAnnonces(JSON.stringify(j)), /réponse illisible/);
});
test('codeSortie : 429 et 5xx = frein (3), autres 4xx = appel changé (4)', () => {
  assert.equal(codeSortie('HTTP 429'), 3);
  assert.equal(codeSortie('HTTP 503'), 3);
  assert.equal(codeSortie('HTTP 400'), 4);
  assert.equal(codeSortie('HTTP 404'), 4);
  assert.equal(codeSortie('réponse illisible'), 4);
  assert.equal(codeSortie('page.goto: Timeout 60000ms exceeded'), 1);
});
// Le 2026-10-31 à 21 h 46, Raji a fermé son Chrome depuis la fenêtre « mémoire saturée » de macOS ; le 2026-10-30, un plantage de
// MTLCompilerService l'avait fermé. Le message ne dépend que de l'appel en cours.
test('codeSortie : Chrome fermé en cours de passe = frein (3), la passe reprend avec un Chrome neuf', () => {
  assert.equal(codeSortie('page.waitForTimeout: Target page, context or browser has been closed'), 3);
  assert.equal(codeSortie('page.evaluate: Target page, context or browser has been closed'), 3);
});
const coupure = () => new Error('page.evaluate: TypeError: Failed to fetch');

test('avecReprises : coupure réseau -> pause puis nouvel essai', async () => {
  const pauses = [];
  let essais = 0;
  const r = await avecReprises(async () => { essais++; if (essais < 3) throw coupure(); return 'ok'; },
    { essais: 3, pauseMs: 30000, attendre: async ms => { pauses.push(ms); } });
  assert.equal(r, 'ok');
  assert.equal(essais, 3);
  assert.deepEqual(pauses, [30000, 30000]);
});

test('avecReprises : coupure qui dure -> « réseau coupé », qui sort en frein (3)', async () => {
  let essais = 0;
  await assert.rejects(avecReprises(async () => { essais++; throw coupure(); }, { essais: 3, pauseMs: 1, attendre: async () => {} }), /^Error: réseau coupé$/);
  assert.equal(essais, 3);
  assert.equal(codeSortie('réseau coupé'), 3);
});

// 2026-11-02 à 14:28 : le réseau du Mac a changé (VPN ou wifi) pendant l'ouverture d'un onglet, et la passe 18 s'est arrêtée
// en « erreur inattendue ». Un changement de réseau se réessaie comme une coupure.
test('avecReprises : réseau changé pendant l ouverture de la page -> nouvel essai', async () => {
  let essais = 0;
  const r = await avecReprises(async () => {
    essais++;
    if (essais < 2) throw new Error('page.goto: net::ERR_NETWORK_CHANGED at https://adstransparency.google.com/?region=FR');
    return 'ok';
  }, { essais: 3, pauseMs: 1, attendre: async () => {} });
  assert.equal(r, 'ok');
  assert.equal(essais, 2);
});

test('codeSortie : erreur réseau de Chrome (net::ERR_…) -> frein (3), jamais erreur inattendue', () => {
  assert.equal(codeSortie('page.goto: net::ERR_NETWORK_CHANGED at https://adstransparency.google.com/'), 3);
  assert.equal(codeSortie('page.goto: net::ERR_INTERNET_DISCONNECTED at https://adstransparency.google.com/'), 3);
});

test('avecReprises : autre erreur -> aucune reprise', async () => {
  let essais = 0;
  await assert.rejects(avecReprises(async () => { essais++; throw new Error('HTTP 429'); }, { essais: 3, pauseMs: 1, attendre: async () => {} }), /HTTP 429/);
  assert.equal(essais, 1);
});

test('lireSuggestions : champ 1 qui n est pas une liste -> réponse illisible', () => assert.throws(() => lireSuggestions('{"1":"x"}'), /réponse illisible/));
test('lirePaire', () => assert.deepEqual(lirePaire('AR12=beau-miroir.fr'), { annonceur: 'AR12', domaine: 'beau-miroir.fr' }));

test('réponse HTML -> erreur « réponse illisible »', () => {
  assert.throws(() => lireAnnonces(fx('page-html.txt')), /réponse illisible/);
  assert.throws(() => lireEntreePays(fx('page-html.txt')), /réponse illisible/);
  assert.throws(() => lireSuggestions(fx('page-html.txt')), /réponse illisible/);
});

export { fx };

// Cas de my-housse.fr (2026-10-28) : le filtre Shopping renvoie aussi les annonces texte qui ont débordé sur l'onglet
// Shopping. La plus ancienne était une annonce texte de 2021 (environ 1 000 affichages sur Shopping) : elle a « prouvé » le site.
const annonce = (creatif, format, debut) => ({ '1': 'AR1', '2': creatif, '4': format, '6': { '1': String(debut) }, '7': { '1': '1793131055' }, '12': 'Vendeur', '14': 'site.fr' });
const recherche = (...annonces) => JSON.stringify({ '1': annonces });

test('lireAnnonces : format lu dans le champ 4 (1 = texte, 2 = annonce produit)', () => {
  const L = lireAnnonces(recherche(annonce('CR2', 2, 1700000000), annonce('CR1', 1, 1635145200)));
  assert.deepEqual(L.map(a => [a.annonce, a.format]), [['CR1', 1], ['CR2', 2]]);
});

const sessionFactice = reponses => {
  const appels = [];
  return { appels, appel: async (service, requete) => { appels.push([service, requete['2']]); return reponses(service, requete); } };
};

test('controle : seules les annonces produit prouvent un site, jamais une annonce texte', async () => {
  const s = sessionFactice(service => service === 'SearchService/SearchCreatives'
    ? recherche(annonce('CR1', 1, 1635145200), annonce('CR2', 2, 1700000000))
    : fx('detail-beaumiroir.json'));
  const sortie = await controle(s, 'site.fr');
  assert.equal(sortie.actives7j, 1);
  assert.deepEqual(sortie.annonces.map(a => a.lien.match(/creative\/(CR\d+)/)[1]), ['CR2']);
  assert.ok(!s.appels.some(([service, creatif]) => service === 'LookupService/GetCreativeById' && creatif === 'CR1'));
});

test('controle : que des annonces texte -> aucune preuve, aucun détail ouvert', async () => {
  const s = sessionFactice(() => recherche(annonce('CR1', 1, 1635145200)));
  const sortie = await controle(s, 'site.fr');
  assert.deepEqual([sortie.actives7j, sortie.annonces], [0, []]);
  assert.equal(s.appels.length, 1);
});

// Cas du 2026-10-28 : après une coupure, le VPN a pris une adresse que Google renvoie vers sa page « sorry ».
// Les appels partaient alors vers www.google.com et revenaient en 404, lus comme un appel changé (4) au lieu d'un frein (3).
test('pageBloquee : page « sorry » de Google = frein', () => {
  assert.equal(pageBloquee('https://www.google.com/sorry/index?continue=https://adstransparency.google.com/'), true);
  assert.equal(pageBloquee('https://adstransparency.google.com/?region=FR&platform=SHOPPING'), false);
  assert.equal(codeSortie('page bloquée'), 3);
});

test('rythme : 15 s entre deux appels (l\'adresse belge a pris la page « sorry » après ~220 appels à 5 s)', () => {
  assert.equal(ECART_MS, 15000);
});

// Un seul Chrome pour toute la passe (Raji, 2026-11-02 : « c'est pas normal que tes sessions Chrome ont 40 Go »).
// Fonctions que Playwright coupe lui-même dans Chrome : Chrome ne garde que la dernière option --disable-features.
function fonctionsDePlaywright() {
  const require = createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/');
  const source = readFileSync(require.resolve('playwright-core/lib/coreBundle'), 'utf8');
  const bloc = source.slice(source.indexOf('disabledFeatures = ['), source.indexOf('].filter(Boolean)', source.indexOf('disabledFeatures = [')));
  return [...bloc.matchAll(/"([A-Za-z0-9]+)"/g)].map(m => m[1]);
}

test('Chrome sans les deux menus cachés de la barre d\'adresse, réglages de Playwright gardés', () => {
  const options = ARGS_CHROME.filter(a => a.startsWith('--disable-features='));
  assert.equal(options.length, 1);
  const coupees = options[0].slice('--disable-features='.length).split(',');
  for (const f of ['WebUIOmniboxPopup', 'WebUIOmniboxAimPopup']) assert.ok(coupees.includes(f), f);
  const playwright = fonctionsDePlaywright();
  assert.ok(playwright.length >= 10, `liste de Playwright introuvable (${playwright.length})`);
  for (const f of playwright) assert.ok(coupees.includes(f), `Playwright coupe aussi ${f} : l'ajouter à ARGS_CHROME`);
});

test('le lot se partage en parts qui se suivent, une par onglet', () => {
  assert.deepEqual(partager(['a', 'b', 'c', 'd', 'e'], 2), [['a', 'b', 'c'], ['d', 'e']]);
  assert.deepEqual(partager(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'], 4), [['a', 'b'], ['c', 'd'], ['e', 'f'], ['g', 'h']]);
  assert.deepEqual(partager(['a'], 20), [['a']]);
  assert.deepEqual(partager([], 20), []);
});

test('les onglets partent un par un, étalés sur les 15 s ; les résultats gardent l\'ordre du lot', async () => {
  const attentes = [];
  const { lignes, erreurs } = await enParallele([['a', 'b'], ['c', 'd'], ['e', 'f'], ['g', 'h']], async (part, sortie) => {
    // le premier onglet finit le dernier : l'ordre du lot doit tenir quand même
    if (part[0] === 'a') await new Promise(r => setTimeout(r, 30));
    for (const mot of part) sortie.push({ mot });
  }, { ecartMs: 15000, attendre: async ms => { attentes.push(ms); } });
  assert.deepEqual(attentes, [3750, 7500, 11250]);
  assert.deepEqual(lignes.map(l => l.mot), ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']);
  assert.deepEqual(erreurs, []);
});

test('un onglet freiné laisse finir les autres, et ses résultats déjà lus sont gardés', async () => {
  const { lignes, erreurs } = await enParallele([['a', 'b'], ['c', 'd']], async (part, sortie) => {
    sortie.push({ mot: part[0] });
    if (part[0] === 'a') throw new Error('HTTP 429');
    sortie.push({ mot: part[1] });
  }, { ecartMs: 15000, attendre: async () => {} });
  assert.deepEqual(lignes.map(l => l.mot), ['a', 'c', 'd']);
  assert.deepEqual(erreurs.map(e => e.message), ['HTTP 429']);
});

test('l\'arrêt rendu à la passe : erreur inattendue, puis réponse illisible, puis frein', () => {
  const frein = new Error('HTTP 429'), illisible = new Error('réponse illisible'), panne = new Error('panne');
  assert.equal(pireErreur([]), null);
  assert.equal(pireErreur([frein]), frein);
  assert.equal(pireErreur([frein, illisible]), illisible);
  assert.equal(pireErreur([frein, panne, illisible]), panne);
});

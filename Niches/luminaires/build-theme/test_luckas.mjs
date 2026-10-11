// Banc d'essai du chat Luckas (2026-10-11), hors ligne : le snippet theme/snippets/estrora-luckas.liquid,
// le bundle theme/assets/luckas.js et la vraie base theme/assets/luckas-base.json tournent sur une page locale.
// Horloge Playwright : le rythme de frappe (jusqu'à 9 s par message) se teste sans attendre.
// Aucune requête vers la boutique : un excès de requêtes a déjà fait limiter la connexion de Raji.
// Lancer : node Niches/luminaires/build-theme/test_luckas.mjs
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import http from 'node:http';
import fs from 'node:fs';

const lire = chemin => fs.readFileSync(new URL(chemin, import.meta.url), 'utf8');
const HANDLE = 'atelier-27-abat-jour-metal';
const snippet = lire('../theme/snippets/estrora-luckas.liquid')
  .replace(/\{%-? comment -?%\}[\s\S]*?\{%-? endcomment -?%\}/g, '')
  .replace(/\{%-? if template\.name == 'product' -?%\}[\s\S]*?\{%-? endif -?%\}\s*(?=<style>)/,
    `<script type="application/json" data-lk-page>{"handle":"${HANDLE}"}</script>\n`)
  .replace(/\{\{ 'luckas\.js' \| asset_url \| json \}\}/g, '"/luckas.js"')
  .replace(/\{\{ 'luckas-base\.json' \| asset_url \| json \}\}/g, '"/base.json"');
if (/\{\{|\{%/.test(snippet)) throw new Error('Balise Liquid non remplacée dans le snippet');

const page = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<style>
  body { margin: 0; font-family: sans-serif; min-height: 2000px; }
  .visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
  .estrora-barre { position: fixed; left: 0; right: 0; bottom: 0; z-index: 30; padding: 12px 16px; background: #FAF6EF; }
  .estrora-barre[hidden] { display: none; }
  .estrora-barre button { width: 100%; height: 56px; }
</style></head><body>
<div class="e-ck" id="e-ck" data-ouvert>bandeau cookies</div>
<div class="estrora-barre" data-barre><button type="button">Ajouter au panier</button></div>
${snippet}
</body></html>`;

// Variante avec le bouton d'achat de la fiche dans la page (colonne de droite sur ordinateur), barre collante masquée.
const pageCta = page
  .replace('<div class="estrora-barre" data-barre>', '<div class="estrora-barre" data-barre hidden>')
  .replace('<body>', `<body><div style="height:1200px"></div>
<div style="display:flex;justify-content:flex-end;padding:0 16px"><button type="button" class="estrora-buy__cta" style="width:min(100%,420px);height:56px">Ajouter au panier</button></div>
<div style="height:1600px"></div>`);
// Variante : bouton d'achat large et centré (il occupe les deux côtés de l'écran).
// Variante : bloc d'achat haut (prix, offre, coloris) avec le bouton tout en bas, comme sur ordinateur.
const pageBloc = page
  .replace('<div class="estrora-barre" data-barre>', '<div class="estrora-barre" data-barre hidden>')
  .replace('<body>', `<body><div style="height:1200px"></div>
<form class="estrora-buy__form" style="width:420px;margin-left:auto;margin-right:16px;padding-top:500px;background:#eee">
<button type="button" class="estrora-buy__cta" style="width:100%;height:56px">Ajouter au panier</button></form>
<div style="height:1600px"></div>`);
const pageCtaLarge = pageCta.replace('justify-content:flex-end', 'justify-content:center').replace('width:min(100%,420px)', 'width:min(100%,1100px)');
const fichiers = {
  '/': ['text/html; charset=utf-8', page],
  '/cta': ['text/html; charset=utf-8', pageCta],
  '/cta-large': ['text/html; charset=utf-8', pageCtaLarge],
  '/bloc': ['text/html; charset=utf-8', pageBloc],
  '/luckas.js': ['text/javascript', lire('../theme/assets/luckas.js')],
  '/base.json': ['application/json', lire('../theme/assets/luckas-base.json')]
};
// etat : retard (ms, temps réel) sur les deux fichiers de Luckas, et panne de la base, pour les scénarios de chargement.
const etat = { retard: 0, panneBase: false };
const serveur = http.createServer(async (req, res) => {
  const chemin = req.url.split('?')[0];
  const f = fichiers[chemin];
  if (!f) { res.statusCode = 404; return res.end(); }
  if (chemin !== '/' && etat.retard) await new Promise(r => setTimeout(r, etat.retard));
  if (chemin === '/base.json' && etat.panneBase) { res.statusCode = 500; return res.end('panne'); }
  res.setHeader('content-type', f[0]);
  res.end(f[1]);
}).listen(0);
const base = 'http://localhost:' + serveur.address().port;
const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });

let ko = 0;
const verifier = (nom, ok, detail) => {
  console.log(`${ok ? '✓' : '✗'} ${nom}${ok ? '' : ' : ' + JSON.stringify(detail)}`);
  if (!ok) ko++;
};

const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
const p = await ctx.newPage();
const exterieures = [];
p.on('request', r => { if (!r.url().startsWith(base)) exterieures.push(r.url()); });
await p.clock.install({ time: new Date('2026-10-11T10:00:00Z') });
await p.goto(base + '/');
await p.clock.runFor(100);

const messages = () => p.$$eval('[data-lk-fil] li', l => l.map(x => ({ qui: x.className, texte: x.textContent })));
const luckas = async () => (await messages()).filter(m => m.qui.includes('luckas'));
const envoyer = async texte => { await p.fill('[data-lk-champ]', texte); await p.press('[data-lk-champ]', 'Enter'); };

// 1. Onglet caché sous le bandeau cookies, visible après le choix.
{
  const sous = await p.isHidden('[data-lk-ouvrir]');
  await p.evaluate(() => document.getElementById('e-ck').removeAttribute('data-ouvert'));
  await p.clock.runFor(100);
  verifier('1 onglet caché tant que le bandeau cookies est ouvert', sous && await p.isVisible('[data-lk-ouvrir]'), { sous });
}

// 1 bis. Onglet noir, icône de message, sans texte visible, nommé pour les lecteurs d'écran.
{
  const o = await p.evaluate(() => {
    const e = document.querySelector('[data-lk-ouvrir]');
    return { texte: e.textContent.trim(), label: e.getAttribute('aria-label') ?? '', fond: getComputedStyle(e).backgroundColor, icone: e.querySelector('svg')?.dataset.icone };
  });
  verifier('1 bis onglet brun avec icône de casque, sans texte, avec un nom accessible',
    o.texte === '' && o.icone === 'casque' && /Luckas/.test(o.label) && o.fond === 'rgb(94, 66, 20)', o);
}

// 2. Sur mobile, l'onglet ne couvre pas la barre d'achat.
{
  const a = await p.locator('[data-lk-ouvrir]').boundingBox();
  const b = await p.locator('.estrora-barre').boundingBox();
  const chevauche = a.y + a.height > b.y && a.y < b.y + b.height;
  verifier('2 onglet au-dessus de la barre d’achat collante', !chevauche, { onglet: a, barre: b });
}

// 3. Ouverture : fenêtre, focus dans le champ, en-tête honnête.
{
  await p.click('[data-lk-ouvrir]');
  await p.waitForFunction(() => !!window.Luckas);
  await p.clock.runFor(50);
  const tete = await p.textContent('.e-lk__tete');
  const focus = await p.evaluate(() => document.activeElement?.hasAttribute('data-lk-champ'));
  verifier('3 ouverture : focus dans le champ, « Luckas » et « assistant virtuel » en tête',
    await p.isVisible('[data-lk]') && focus && /Luckas/.test(tete) && /assistant virtuel/.test(tete), { tete, focus });
}

// 4. À l'ouverture, Luckas se présente vite et nomme le produit de la page (Raji, 2026-10-11).
{
  const ecrit = await p.isVisible('[data-lk-frappe]');
  await p.clock.runFor(1600);
  const l = await luckas();
  verifier('4 accueil « Bonjour et bienvenue chez Estrora ! Que voulez-vous savoir ? » en moins de 1,6 s, après « Luckas écrit »',
    ecrit && l.length === 1 && /^Bonjour et bienvenue chez Estrora\u202F! Que voulez-vous savoir\u202F\?$/.test((l[0]?.texte ?? '').trim()), { ecrit, l });
}

// 5. Question sans nommer le produit : réponse sur le produit de la page.
{
  await envoyer('elle fait quelle taille ?');
  await p.clock.runFor(20000);
  const l = await luckas();
  verifier('5 « elle fait quelle taille ? » répond pour Atelier 27', /26 cm de diamètre/.test(l.at(-1)?.texte ?? ''), l.at(-1));
}

// 6. Deux questions coup sur coup : deux réponses, dans l'ordre.
{
  const avant = (await luckas()).length;
  await envoyer('Quel est le délai de livraison ?');
  await p.clock.runFor(300);
  await envoyer('La livraison est gratuite ?');
  await p.clock.runFor(40000);
  const l = (await luckas()).slice(avant).map(m => m.texte);
  const iDelai = l.findIndex(t => /jours ouvrés/.test(t));
  // La réponse sur les frais est celle qui parle de gratuité sans donner de délai (le délai cite aussi la livraison offerte).
  const iFrais = l.findIndex(t => /offerte|gratuite|Aucun frais/.test(t) && !/jours ouvrés/.test(t));
  verifier('6 deux questions rapides : deux réponses dans l’ordre', iDelai >= 0 && iFrais > iDelai, l);
}

// 7. Hors base : repli avec un lien mail qui reprend la question.
{
  await envoyer('quel temps fait il demain');
  await p.clock.runFor(20000);
  const href = await p.$$eval('[data-lk-fil] a[href^="mailto:"]', a => a.at(-1)?.getAttribute('href') ?? '');
  verifier('7 repli : lien mailto vers contact@estrora.com avec la question',
    href.startsWith('mailto:contact@estrora.com?subject=') && decodeURIComponent(href).includes('temps fait il demain'), href);
}

// 8. Aucun bouton dans le fil.
verifier('8 aucun bouton dans le fil de messages', (await p.$$('[data-lk-fil] button')).length === 0, null);

// 9. Échap ferme et rend le focus à l'onglet.
{
  await p.press('[data-lk-champ]', 'Escape');
  await p.clock.runFor(50);
  const focus = await p.evaluate(() => document.activeElement?.hasAttribute('data-lk-ouvrir'));
  verifier('9 Échap ferme la fenêtre et rend le focus à l’onglet', await p.isHidden('[data-lk]') && focus, { focus });
}

// 10. Rechargement : l'historique revient, rien en cookie ni en localStorage.
{
  const avant = (await messages()).length;
  await p.reload();
  await p.clock.runFor(100);
  await p.evaluate(() => document.getElementById('e-ck')?.removeAttribute('data-ouvert'));
  await p.clock.runFor(100);
  await p.click('[data-lk-ouvrir]');
  await p.waitForFunction(() => !!window.Luckas);
  await p.clock.runFor(100);
  const apres = (await messages()).length;
  const traces = await p.evaluate(() => ({ cookie: document.cookie, local: Object.keys(localStorage) }));
  verifier('10 historique gardé pendant la visite, aucun cookie ni localStorage',
    apres === avant && !/luckas/i.test(traces.cookie) && !traces.local.some(k => /luckas/i.test(k)), { avant, apres, traces });
}

// 11. Aucune requête hors du serveur local.
verifier('11 aucune requête extérieure', exterieures.length === 0, exterieures);

// 12. Prix : seulement si toutes les variantes ont le même prix, et jamais 0 €.
verifier('12 prix transmis seulement si le prix ne varie pas et n’est pas nul',
  /product\.price_varies == false and product\.price > 0/.test(lire('../theme/snippets/estrora-luckas.liquid')), null);

// 13. La mention « assistant virtuel » est lisible (contraste WCAG AA ≥ 4,5).
{
  const contraste = await p.evaluate(() => {
    const rgb = s => s.match(/[\d.]+/g).map(Number);
    const el = document.querySelector('.e-lk__statut');
    const [r, g, b, a = 1] = rgb(getComputedStyle(el).color);
    const op = Number(getComputedStyle(el).opacity) * a;
    const [R, G, B] = rgb(getComputedStyle(document.querySelector('.e-lk')).backgroundColor);
    const mix = [r * op + R * (1 - op), g * op + G * (1 - op), b * op + B * (1 - op)];
    const lum = c => { const v = c.map(x => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
    const l1 = lum([R, G, B]), l2 = lum(mix);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  });
  verifier('13 « assistant virtuel » lisible (contraste ≥ 4,5)', contraste >= 4.5, contraste);
}
await ctx.close();

// Un visiteur neuf, pour les scénarios suivants.
async function visiteur() {
  const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const pg = await c.newPage();
  const navigations = [];
  pg.on('framenavigated', f => { if (f === pg.mainFrame()) navigations.push(f.url()); });
  await pg.clock.install({ time: new Date('2026-10-11T10:00:00Z') });
  await pg.goto(base + '/');
  await pg.evaluate(() => document.getElementById('e-ck').removeAttribute('data-ouvert'));
  await pg.clock.runFor(100);
  return { c, pg, navigations };
}
const textesLuckas = pg => pg.$$eval('[data-lk-fil] li.e-lk__msg--luckas', l => l.map(x => x.textContent));
const attendreReel = ms => new Promise(r => setTimeout(r, ms));

// 14. Question posée juste après l'ouverture : l'accueil d'abord, puis la réponse, sans se croiser.
{
  const { c, pg } = await visiteur();
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForFunction(() => !!window.Luckas);
  await pg.clock.runFor(300);
  await pg.fill('[data-lk-champ]', 'merci');
  await pg.press('[data-lk-champ]', 'Enter');
  await pg.clock.runFor(40000);
  const l = await textesLuckas(pg);
  verifier('14 question juste après l’ouverture : accueil, puis une seule réponse',
    l.length === 2 && /Que voulez-vous savoir/.test(l[0]) && /plaisir|De rien|Je vous en prie/.test(l[1]) && await pg.isHidden('[data-lk-frappe]'), l);
  await c.close();
}

// 23. Mobile, clavier ouvert (iPhone) : la fenêtre se cale au-dessus du clavier, et chaque réponse arrive à l'écran
// sans que le client ait à faire défiler.
{
  const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
  await c.addInitScript(() => {
    const vv = new EventTarget();
    Object.assign(vv, { width: 390, height: 844, offsetTop: 0, offsetLeft: 0, scale: 1 });
    Object.defineProperty(window, 'visualViewport', { configurable: true, value: vv });
    window.__clavier = (h, haut) => { vv.height = h; vv.offsetTop = haut; vv.dispatchEvent(new Event('resize')); };
  });
  const pg = await c.newPage();
  await pg.clock.install({ time: new Date('2026-10-11T10:00:00Z') });
  await pg.goto(base + '/');
  await pg.evaluate(() => document.getElementById('e-ck').removeAttribute('data-ouvert'));
  await pg.clock.runFor(100);
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForFunction(() => !!window.Luckas);
  await pg.clock.runFor(2000);
  await pg.evaluate(() => window.__clavier(450, 120));
  await pg.clock.runFor(100);
  const fen = await pg.locator('[data-lk]').boundingBox();
  for (const q of ['quelle matière ?', 'quels coloris ?', 'elle se branche comment ?', 'c’est quoi le délai de livraison ?']) {
    await pg.fill('[data-lk-champ]', q); await pg.press('[data-lk-champ]', 'Enter');
    await pg.clock.runFor(20000);
  }
  const vu = await pg.evaluate(() => {
    const fil = document.querySelector('[data-lk-fil]').getBoundingClientRect();
    const dernier = [...document.querySelectorAll('li.e-lk__msg--luckas')].at(-1).getBoundingClientRect();
    return { haut: dernier.top >= fil.top - 1 && dernier.top < fil.bottom, bas: dernier.bottom <= fil.bottom + 1 || dernier.height > fil.height };
  });
  await pg.evaluate(() => window.__clavier(844, 0));
  await pg.clock.runFor(100);
  const apres = await pg.locator('[data-lk]').boundingBox();
  const barre = await pg.locator('.estrora-barre').boundingBox();
  verifier('23 clavier ouvert : fenêtre calée sur la zone visible, dernière réponse entièrement à l’écran, puis retour au-dessus de la barre',
    Math.abs(fen.y - 120) <= 1 && Math.abs(fen.height - 450) <= 1 && vu.haut && vu.bas && apres.y + apres.height <= barre.y + 1, { fen, vu, apres, barre });
  await c.close();
}

// 17. « bonjour » puis la question aussitôt : une seule réponse, qui salue et répond, sans « que puis-je pour vous ».
// 18. Même chose, mais la question arrive pendant que Luckas tape sa réponse au « bonjour ».
for (const [num, ecart] of [[17, 300], [18, 1800]]) {
  const { c, pg } = await visiteur();
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForFunction(() => !!window.Luckas);
  await pg.fill('[data-lk-champ]', 'bonjour');
  await pg.press('[data-lk-champ]', 'Enter');
  await pg.clock.runFor(ecart);
  await pg.fill('[data-lk-champ]', 'quel est le délai de livraison ?');
  await pg.press('[data-lk-champ]', 'Enter');
  await pg.clock.runFor(40000);
  const l = await textesLuckas(pg);
  const reponses = l.filter(x => !/Que voulez-vous savoir/.test(x));
  verifier(`${num} « bonjour » puis la question (${ecart} ms) : « Bonjour ! » + la réponse, rien d’autre`,
    /^Bonjour/.test(reponses[0] ?? '') && reponses.join(' ').includes('jours ouvrés') && !l.some(x => /que puis-je|je vous écoute|Dites-moi/.test(x)), l);
  await c.close();
}

// 19 à 22. Le chat ne gêne jamais le bouton d'achat.
const croise = (a, b) => a.x < b.x + b.width && b.x < a.x + a.width && a.y < b.y + b.height && b.y < a.y + a.height;
async function pageCtaOuverte(largeur, hauteur, chemin = '/cta') {
  const c = await browser.newContext({ viewport: { width: largeur, height: hauteur } });
  const pg = await c.newPage();
  await pg.goto(base + chemin);
  await pg.evaluate(() => document.getElementById('e-ck').removeAttribute('data-ouvert'));
  await pg.waitForTimeout(100);
  return { c, pg };
}
const ongletMasque = pg => pg.evaluate(() => {
  const s = getComputedStyle(document.querySelector('[data-lk-ouvrir]'));
  return document.querySelector('[data-lk-ouvrir]').hidden || s.visibility === 'hidden' || s.opacity === '0' || s.pointerEvents === 'none';
});
for (const [num, l, h] of [[19, 390, 844], [20, 1440, 900]]) {
  // Le bouton d'achat traverse tout l'écran au défilement : à aucune position l'onglet ne doit le couvrir.
  const { c, pg } = await pageCtaOuverte(l, h);
  const resultats = [];
  for (const y of [h - 70, h - 130, h - 220, Math.round(h / 2), 120]) {
    await pg.evaluate(yy => { const r = document.querySelector('.estrora-buy__cta').getBoundingClientRect(); window.scrollTo(0, window.scrollY + r.top - yy); }, y);
    await pg.waitForTimeout(250);
    const o = await pg.locator('[data-lk-ouvrir]').boundingBox();
    const cta = await pg.locator('.estrora-buy__cta').boundingBox();
    resultats.push({ y, ok: (await ongletMasque(pg)) || !croise(o, cta), masque: await ongletMasque(pg) });
  }
  await pg.evaluate(() => window.scrollTo(0, 0));
  await pg.waitForTimeout(250);
  const revenu = !(await ongletMasque(pg));
  verifier(`${num} onglet jamais sur le bouton d’achat (${l} px), et visible quand le bouton est loin`, resultats.every(r => r.ok) && revenu, { resultats, revenu });
  await c.close();
}
{
  const { c, pg } = await pageCtaOuverte(1440, 900);
  // Chat ouvert, puis le bouton d'achat arrive à mi-hauteur de l'écran, dans la zone de la fenêtre.
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForTimeout(200);
  await pg.evaluate(() => { const r = document.querySelector('.estrora-buy__cta').getBoundingClientRect(); window.scrollTo(0, window.scrollY + r.top - 600); });
  await pg.waitForTimeout(400);
  const fen = await pg.locator('[data-lk]').boundingBox();
  const cta = await pg.locator('.estrora-buy__cta').boundingBox();
  verifier('21 ordinateur : la fenêtre ouverte ne couvre pas le bouton d’achat', !croise(fen, cta), { fen, cta });
  await c.close();
}
{
  // Ordinateur : l'onglet fermé ne recouvre jamais le bloc d'achat (prix, offre, coloris).
  const { c, pg } = await pageCtaOuverte(1440, 900, '/bloc');
  const resultats = [];
  for (const y of [700, 450, 200]) {
    await pg.evaluate(yy => { const r = document.querySelector('.estrora-buy__form').getBoundingClientRect(); window.scrollTo(0, window.scrollY + r.top - yy); }, y);
    await pg.waitForTimeout(250);
    const o = await pg.locator('[data-lk-ouvrir]').boundingBox();
    const bloc = await pg.locator('.estrora-buy__form').boundingBox();
    resultats.push({ y, ok: (await ongletMasque(pg)) || !croise(o, bloc) });
  }
  verifier('20 bis ordinateur : l’onglet fermé ne recouvre pas le bloc d’achat', resultats.every(r => r.ok), resultats);
  await c.close();
}
{
  // Le bloc d'achat (prix, offre) entre dans la zone de la fenêtre, le bouton est encore sous l'écran.
  const { c, pg } = await pageCtaOuverte(1440, 900, '/bloc');
  // Le client ouvre le chat en haut de page, puis fait défiler jusqu'au bloc d'achat.
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForTimeout(200);
  await pg.evaluate(() => { const r = document.querySelector('.estrora-buy__form').getBoundingClientRect(); window.scrollTo(0, window.scrollY + r.top - 450); });
  await pg.waitForTimeout(400);
  const fen = await pg.locator('[data-lk]').boundingBox();
  const bloc = await pg.locator('.estrora-buy__form').boundingBox();
  const ongletAvant = true;
  verifier('21 ter ordinateur : la fenêtre ne couvre pas le bloc d’achat (prix, offre), même bouton hors écran', !croise(fen, bloc), { fen, bloc });
  await c.close();
}
for (const position of [600, 250]) {
  const { c, pg } = await pageCtaOuverte(1440, 900, '/cta-large');
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForTimeout(200);
  await pg.evaluate(y => { const r = document.querySelector('.estrora-buy__cta').getBoundingClientRect(); window.scrollTo(0, window.scrollY + r.top - y); }, position);
  await pg.waitForTimeout(400);
  const fen = await pg.locator('[data-lk]').boundingBox();
  const cta = await pg.locator('.estrora-buy__cta').boundingBox();
  verifier(`21 bis bouton large et centré à ${position} px : la fenêtre se loge au-dessus ou au-dessous, sans le couvrir`,
    !croise(fen, cta) && fen.height >= 280, { fen, cta });
  await c.close();
}
{
  const c = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const pg = await c.newPage();
  await pg.goto(base + '/');
  await pg.evaluate(() => document.getElementById('e-ck').removeAttribute('data-ouvert'));
  await pg.waitForTimeout(100);
  await pg.click('[data-lk-ouvrir]');
  await pg.waitForTimeout(300);
  const fen = await pg.locator('[data-lk]').boundingBox();
  const barre = await pg.locator('.estrora-barre').boundingBox();
  verifier('22 mobile : la fenêtre s’arrête au-dessus de la barre d’achat', fen.y + fen.height <= barre.y + 1, { fen, barre });
  await c.close();
}

// 15. Entrée avant la fin du chargement : pas de rechargement, la question est gardée puis traitée.
{
  etat.retard = 1500;
  const { c, pg, navigations } = await visiteur();
  const avant = navigations.length;
  await pg.click('[data-lk-ouvrir]');
  await pg.fill('[data-lk-champ]', 'elle fait quelle taille ?');
  await pg.press('[data-lk-champ]', 'Enter');
  await attendreReel(2500);
  await pg.waitForFunction(() => !!window.Luckas);
  await pg.clock.runFor(40000);
  const l = await textesLuckas(pg);
  verifier('15 Entrée avant chargement : aucune navigation, question traitée après le chargement',
    navigations.length === avant && l.some(x => /26\u00A0cm de diamètre/.test(x)), { navigations, l });
  etat.retard = 0;
  await c.close();
}

// 16. Base en panne : une ligne qui donne le mail, pas de rechargement, et nouvel essai à la réouverture.
{
  etat.panneBase = true;
  const { c, pg, navigations } = await visiteur();
  const avant = navigations.length;
  await pg.click('[data-lk-ouvrir]');
  await attendreReel(500);
  await pg.clock.runFor(100);
  const ligne = await pg.$$eval('[data-lk-fil] li', l => l.map(x => x.textContent).join(' '));
  await pg.fill('[data-lk-champ]', 'bonjour');
  await pg.press('[data-lk-champ]', 'Enter');
  await pg.clock.runFor(100);
  etat.panneBase = false;
  await pg.press('[data-lk-champ]', 'Escape');
  await pg.click('[data-lk-ouvrir]');
  await attendreReel(500);
  await pg.waitForFunction(() => !!window.Luckas);
  await pg.clock.runFor(40000);
  const l = await textesLuckas(pg);
  verifier('16 panne de la base : ligne avec le mail, pas de rechargement, réessai réussi à la réouverture',
    /contact@estrora\.com/.test(ligne) && navigations.length === avant && l.some(x => /Bonjour/.test(x)), { ligne, navigations, l });
  await c.close();
}

await browser.close();
serveur.close();
if (ko) { console.log(`\n${ko} échec(s).`); process.exit(1); }
console.log('\nTout est vert.');

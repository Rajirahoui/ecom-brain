// Banc d'essai du bundle remis le 2026-10-07, sur les vraies fiches d'estrora.com.
// Vise un theme (apercu `preview_theme_id`) ou le theme publie. Images, polices et
// scripts tiers bloques : un exces de requetes a deja fait limiter la connexion de Raji.
// Chaque scenario tourne dans un visiteur neuf, et le panier est vide a la fin.
// Lancer : node Niches/luminaires/build-theme/test_bundle.mjs [id_theme]
// SANS_PANIER=1 : structure des fiches seulement, aucun ajout au panier (evite le 429).
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';

const THEME = process.argv[2] || '';
const BASE = 'https://estrora.com';
const url = h => `${BASE}/products/${h}${THEME ? `?preview_theme_id=${THEME}` : ''}`;
const prix = c => (c / 100).toLocaleString('fr-FR', { style: 'currency', currency: 'EUR' });
// Les espaces comptent pas : Shopify ecrit « 54,99€ », Intl « 54,99 € ».
const normal = s => (s || '').replace(/\s+/g, '');

// Offre cochee attendue et mot qui doit figurer dans les noms d'offre.
const FICHES = {
  'galet-applique-murale-verre-aluminium':        { defaut: 2, mot: 'applique', avis: true },
  'trait-applique-miroir-salle-de-bain-noir':     { defaut: 1, mot: 'applique', avis: true },
  'pivot-350-applique-murale-led-orientable':     { defaut: 2, mot: 'applique' },
  'atelier-27-abat-jour-metal':                   { defaut: 2, mot: 'suspension', avis: true },
  'nebuleuse-32-abat-jour-sculptural-blanc':      { defaut: 2, mot: 'abat-jour', avis: true },
  'nuage-abat-jour-a-deplier':                    { defaut: 2, mot: 'abat-jour', avis: true },
  'waveline-suspension-lineaire-led-noire':       { defaut: 1, mot: 'suspension', avis: true },
  'bille-veilleuse-usb-tactile':                  { defaut: 2, mot: 'veilleuse' },
  'liseuse-30-applique-murale-led-spot-lecture':  { defaut: 2, mot: 'applique' },
  'silex-30-applique-murale-pierre-noyer':        { defaut: 2, mot: 'applique' },
  'coupole-lampe-a-poser-verre-laiton':           { defaut: 2, mot: 'lampe' },
  'colonne-183-lampadaire-led-variation':         { defaut: 1, mot: 'lampadaire', avis: true },
  'halo-lampe-de-table-champignon-sans-fil':      { defaut: 2, mot: 'lampe' },
  'fuseau-lampe-de-table-conique-sans-fil':       { defaut: 2, mot: 'lampe' },
  'epingle-55-applique-murale-double-tube-55-cm': { defaut: 2, mot: 'applique' },
  'macaron-suspension-deux-coques':               { defaut: 2, mot: 'suspension', avis: true },
};

const browser = await chromium.launch({
  executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const R = []; let ko = 0; let limite = 0; const urls429 = new Set();
const pause = ms => new Promise(r => setTimeout(r, ms));
const verifier = (nom, ok, detail) => { R.push((ok ? 'ok     ' : 'ECHEC  ') + nom + (ok ? '' : '  ' + JSON.stringify(detail))); if (!ok) ko++; };

async function visiteur(largeur) {
  const ctx = await browser.newContext({
    viewport: { width: largeur, height: largeur < 600 ? 844 : 900 },
    isMobile: largeur < 600, hasTouch: largeur < 600, locale: 'fr-FR' });
  await ctx.route('**/*', r => {
    const t = r.request().resourceType();
    const u = r.request().url();
    if (['image', 'media', 'font'].includes(t)) return r.abort();
    if (!u.startsWith(BASE) && !u.includes('cdn.shopify.com') && !u.includes('/cdn/')) return r.abort();
    return r.continue();
  });
  const p = await ctx.newPage();
  const erreurs = [];
  // 429 : Shopify freine la connexion. On le compte a part, ce n'est pas un defaut du theme.
  p.on('response', r => { if (r.status() === 429) { limite++; urls429.add(r.url().replace(BASE, '').split('?')[0]); } });
  // « Failed to fetch » : requetes tierces coupees par le banc (analytics), pas le theme.
  // « No empty section markup found » : la recherche de Horizon recoit un 429 de Shopify
  // (Chrome automatique). Constate le 2026-10-07 aussi sur l'accueil : pas le theme.
  p.on('pageerror', e => { if (!/Failed to fetch|No empty section markup found/.test(String(e))) erreurs.push(String(e)); });
  // Bandeau cookies deja tranche : il couvrirait la barre d'achat. La barre d'apercu de
  // Shopify (mode `preview_theme_id` seulement) aussi : elle capte les clics du bas d'ecran.
  await ctx.addInitScript(() => {
    try { localStorage.setItem('estrora_cookies_v1', '1'); } catch (e) {}
    document.addEventListener('DOMContentLoaded', () => {
      const s = document.createElement('style');
      s.textContent = '#PBarNextFrameWrapper{display:none!important}';
      document.head.appendChild(s);
    });
  });
  return { ctx, p, erreurs };
}
const panier = p => p.evaluate(() => fetch('/cart.js', { headers: { Accept: 'application/json' } }).then(r => r.json()));
const vider = p => p.evaluate(() => fetch('/cart/clear.js', { method: 'POST', headers: { Accept: 'application/json' } }));
async function scenario(nom, fn) {
  try { await fn(); }
  catch (e) { verifier(`${nom} : scenario termine sans erreur`, false, String(e).split('\n')[0]); }
}

// 1. Structure de chaque fiche, sur ordinateur.
for (const [h, att] of Object.entries(FICHES)) {
  const v = await visiteur(1440);
  await v.p.goto(url(h), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await v.p.waitForTimeout(800);
  const e = await v.p.evaluate(() => {
    const b = document.querySelector('[data-bundle]');
    const cartes = b ? [...b.querySelectorAll('.estrora-bundle__carte')] : [];
    const active = b ? b.querySelector('.estrora-bundle__carte.est-actif') : null;
    const txt = s => (document.querySelector(s) || {}).textContent || '';
    return {
      bundle: !!b,
      selecteur: !!document.querySelector('[data-choix-variante]'),
      noms: cartes.map(c => (c.querySelector('.estrora-bundle__nom') || {}).textContent || ''),
      active: active ? cartes.indexOf(active) + 1 : 0,
      totalActif: active ? (active.querySelector('.estrora-bundle__total') || {}).textContent : '',
      cta: txt('[data-cta-texte]'),
      barre: txt('[data-barre-texte]'),
      note: txt('.estrora-note__nb'),
      temo: document.querySelectorAll('#estrora-temoignages blockquote').length,
      reassurance: [...document.querySelectorAll('.estrora-reass__titre')].some(x => x.textContent.trim() === 'Expédition sous 2 jours'),
      vieuxDelai: [...document.querySelectorAll('.estrora-reass__titre')].some(x => x.textContent.includes('1 à 2 jours')),
    };
  });
  const noms = e.noms.map(n => n.toLowerCase());
  verifier(`${h} : bundle, pas de second selecteur`, e.bundle && !e.selecteur, e);
  verifier(`${h} : offres au bon mot (${att.mot})`, noms.length > 0 && noms.every(n => n.includes(att.mot)), e.noms);
  verifier(`${h} : offre ${att.defaut} cochee`, e.active === att.defaut, e.active);
  verifier(`${h} : bouton = total de l'offre cochee`, normal(e.cta) === normal('Ajouter au panier — ' + e.totalActif), [e.cta, e.totalActif]);
  verifier(`${h} : barre mobile = bouton`, normal(e.barre) === normal(e.cta), [e.barre, e.cta]);
  verifier(`${h} : bandeau « Expédition sous 2 jours »`, e.reassurance && !e.vieuxDelai, e);
  if (att.avis) verifier(`${h} : étoiles « avis vérifiés » + section avis`, /avis vérifiés/.test(e.note) && e.temo >= 2, [e.note, e.temo]);
  verifier(`${h} : aucune erreur JS`, v.erreurs.length === 0, v.erreurs);
  await v.ctx.close();
  await pause(1500);
}

// 2. Macaron : deux modeles a prix differents, total, panier, tiroir.
if (!process.env.SANS_PANIER) await scenario('Macaron', async () => {
  const v = await visiteur(1440);
  await v.p.goto(url('macaron-suspension-deux-coques'), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await v.p.waitForTimeout(800);
  await vider(v.p);
  const choix = await v.p.evaluate(() => {
    const c = document.querySelector('.estrora-bundle__carte.est-actif');
    const blocs = [...c.querySelectorAll('.estrora-bundle__unite-bloc')];
    const pastilles = [...blocs[1].querySelectorAll('.estrora-bundle__pastille input')];
    const premier = blocs[0].querySelector('.estrora-bundle__pastille input:checked');
    const cher = pastilles.reduce((a, x) => (+x.dataset.prix > +a.dataset.prix ? x : a), pastilles[0]);
    return { p1: +premier.dataset.prix, v1: +premier.value, p2: +cher.dataset.prix, v2: +cher.value, sel: `input[name="${cher.name}"][value="${cher.value}"]` };
  });
  await v.p.locator(choix.sel).evaluate(x => x.closest('label').click());
  const apres = await v.p.evaluate(() => {
    const c = document.querySelector('.estrora-bundle__carte.est-actif');
    const u = c.querySelector('.estrora-bundle__unite');
    return { total: c.querySelector('.estrora-bundle__total').textContent,
             unite: u ? getComputedStyle(u).display : 'absent',
             cta: document.querySelector('[data-cta-texte]').textContent,
             haut: (document.querySelector('[data-prix-variante]') || {}).textContent };
  });
  const attendu = prix(choix.p1 + choix.p2);
  verifier('Macaron : total = somme des deux modeles', normal(apres.total) === normal(attendu), [apres.total, attendu]);
  verifier("Macaron : « l'unité » cachee si prix differents", choix.p1 === choix.p2 || apres.unite === 'none', apres.unite);
  verifier('Macaron : bouton suit le total', normal(apres.cta) === normal('Ajouter au panier — ' + attendu), apres.cta);
  verifier('Macaron : prix du haut = 1er exemplaire', normal(apres.haut) === normal(prix(choix.p1)), [apres.haut, prix(choix.p1)]);
  await v.p.locator('.estrora-buy__cta').click();
  await v.p.waitForFunction(() => { const t = document.querySelector('[data-panier]'); return t && !t.hidden; }, null, { timeout: 15000 }).catch(() => {});
  const tiroir = await v.p.evaluate(() => { const t = document.querySelector('[data-panier]'); return t && !t.hidden; });
  const c = await panier(v.p);
  verifier('Macaron : tiroir du panier ouvert', tiroir, tiroir);
  verifier('Macaron : panier = les deux modeles choisis', c.total_price === choix.p1 + choix.p2 && c.item_count === 2, { total: c.total_price, n: c.item_count, lignes: c.items.map(i => [i.variant_id, i.quantity]) });
  verifier('Macaron : bouton rendu apres ajout', normal(await v.p.locator('[data-cta-texte]').textContent()) === normal('Ajouter au panier — ' + attendu), await v.p.locator('[data-cta-texte]').textContent());
  await vider(v.p);
  verifier('Macaron : aucune erreur JS', v.erreurs.length === 0, v.erreurs);
  await v.ctx.close();
});

// 3. Colonne 183 sur mobile : offre 1 cochee, puis offre 2 par la barre collante.
if (!process.env.SANS_PANIER) await scenario('Colonne', async () => {
  const v = await visiteur(390);
  await v.p.goto(url('colonne-183-lampadaire-led-variation'), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await v.p.waitForTimeout(800);
  await vider(v.p);
  await v.p.locator('.estrora-bundle__carte').nth(1).locator('label.estrora-bundle__entete').click();
  const cta = await v.p.locator('[data-cta-texte]').textContent();
  const barre = await v.p.locator('[data-barre-texte]').textContent();
  verifier('Colonne : offre 2 = deux lampadaires au bouton et a la barre', normal(cta) === normal(barre) && normal(cta).includes(normal(prix(34998))), [cta, barre]);
  await v.p.evaluate(() => window.scrollTo(0, document.body.scrollHeight * 0.6));
  await v.p.waitForTimeout(600);
  const barreVisible = await v.p.evaluate(() => { const b = document.querySelector('[data-barre]'); return b && !b.hidden; });
  if (barreVisible) await v.p.locator('[data-barre-cta]').click();
  else await v.p.evaluate(() => document.querySelector('.estrora-buy__form').requestSubmit());
  await v.p.waitForFunction(() => { const t = document.querySelector('[data-panier]'); return t && !t.hidden; }, null, { timeout: 15000 }).catch(() => {});
  const c = await panier(v.p);
  verifier('Colonne : barre collante visible apres defilement', barreVisible, barreVisible);
  verifier('Colonne : panier = 2 lampadaires', c.item_count === 2 && c.total_price === 34998, { n: c.item_count, total: c.total_price });
  verifier('Colonne : tiroir ouvert', await v.p.evaluate(() => !document.querySelector('[data-panier]').hidden), null);
  await vider(v.p);
  verifier('Colonne : aucune erreur JS', v.erreurs.length === 0, v.erreurs);
  await v.ctx.close();
});

// 4. Galet sur mobile : textes du theme, deux finitions differentes.
if (!process.env.SANS_PANIER) await scenario('Galet', async () => {
  const v = await visiteur(390);
  await v.p.goto(url('galet-applique-murale-verre-aluminium'), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await v.p.waitForTimeout(800);
  await vider(v.p);
  const sel = await v.p.evaluate(() => {
    const c = document.querySelector('.estrora-bundle__carte.est-actif');
    const bloc = c.querySelectorAll('.estrora-bundle__unite-bloc')[1];
    const autre = [...bloc.querySelectorAll('.estrora-bundle__pastille input')].find(x => !x.checked && !x.disabled);
    return autre ? `input[name="${autre.name}"][value="${autre.value}"]` : null;
  });
  if (sel) await v.p.locator(sel).evaluate(x => x.closest('label').click());
  await v.p.locator('.estrora-buy__cta').click();
  await v.p.waitForFunction(() => { const t = document.querySelector('[data-panier]'); return t && !t.hidden; }, null, { timeout: 15000 }).catch(() => {});
  const c = await panier(v.p);
  verifier('Galet : deux finitions = deux lignes au panier', c.item_count === 2 && c.items.length === (sel ? 2 : 1), c.items.map(i => [i.variant_title, i.quantity]));
  await vider(v.p);
  verifier('Galet : aucune erreur JS', v.erreurs.length === 0, v.erreurs);
  await v.ctx.close();
});

await browser.close();
console.log(R.join('\n'));
if (limite) console.log(`\n${limite} reponse(s) 429 : Shopify freinait la connexion, relancer plus tard. Adresses : ${[...urls429].join(', ')}`);
console.log(ko ? `\n${ko} ECHEC(S)` : '\nTOUT PASSE');
process.exit(ko ? 1 : 0);

// Banc d'essai des avis Estrora (2026-10-07) : carrousel « Ce qu'en disent les acheteurs »
// et module « Avis clients » du bas, sur les vraies fiches. Aucune ecriture, aucun panier.
// Attendus lus dans Niches/luminaires/avis/<court>.json et _chiffres-4-5-etoiles.json.
// Lancer : node Niches/luminaires/build-theme/test_avis.mjs [id_theme]
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import fs from 'node:fs';

const THEME = process.argv[2] || '';
const AVIS = new URL('../avis/', import.meta.url);
const chiffres = JSON.parse(fs.readFileSync(new URL('_chiffres-4-5-etoiles.json', AVIS), 'utf8'));
const COURT = {
  'atelier-27-abat-jour-metal': 'atelier-27',
  'colonne-183-lampadaire-led-variation': 'colonne-183',
  'macaron-suspension-deux-coques': 'macaron',
  'epingle-55-applique-murale-double-tube-55-cm': 'epingle-55',
};
const url = h => `https://estrora.com/products/${h}${THEME ? `?preview_theme_id=${THEME}` : ''}`;
const virgule = n => String(Number(n).toFixed(1)).replace('.', ',');

const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const R = []; let ko = 0;
const v = (nom, ok, d) => { R.push((ok ? 'ok     ' : 'ECHEC  ') + nom + (ok ? '' : '  ' + JSON.stringify(d).slice(0, 400))); if (!ok) ko++; };

for (const largeur of [1440, 390]) {
  const ctx = await b.newContext({ viewport: { width: largeur, height: largeur < 600 ? 844 : 900 }, isMobile: largeur < 600, hasTouch: largeur < 600 });
  await ctx.route('**/*', r => ['image', 'media', 'font'].includes(r.request().resourceType()) ? r.abort() : r.continue());
  await ctx.addInitScript(() => { try { localStorage.setItem('estrora_cookies_v1', '1'); } catch (e) {}
    document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = '#PBarNextFrameWrapper{display:none!important}'; document.head.appendChild(s); }); });
  for (const [h, court] of Object.entries(COURT)) {
    const liste = JSON.parse(fs.readFileSync(new URL(court + '.json', AVIS), 'utf8'));
    const haut = liste.filter(a => a.carrousel);
    const bas = liste.filter(a => !a.carrousel);
    const c = chiffres[h];
    const p = await ctx.newPage();
    const erreurs = [];
    p.on('pageerror', e => { if (!/Failed to fetch|No empty section markup found/.test(String(e))) erreurs.push(String(e)); });
    await p.goto(url(h), { waitUntil: 'domcontentloaded', timeout: 60000 });
    await p.waitForTimeout(1200);
    const tag = `${court} @${largeur}`;
    const e = await p.evaluate(() => {
      const t = s => [...document.querySelectorAll(s)].map(x => x.textContent.trim());
      const sec = document.getElementById('estrora-avis-clients');
      const items = sec ? [...sec.querySelectorAll('.estrora-ac__avis')] : [];
      const etoiles = items.map(li => {
        const c = li.querySelector(':scope > .estrora-note__etoiles');
        const plein = c.querySelector('.estrora-note__couche--plein');
        return { conteneur: Math.round(c.getBoundingClientRect().width), plein: Math.round(plein.getBoundingClientRect().width), label: c.getAttribute('aria-label') };
      });
      const bouton = sec ? sec.querySelector('.estrora-ac__ecrire') : null;
      return {
        haut: t('#estrora-temoignages blockquote'),
        bas: items.map(li => li.querySelector('.estrora-ac__texte').textContent.trim()),
        visibles: items.filter(li => !li.hidden).length,
        note: sec ? (sec.querySelector('.estrora-ac__chiffre') || {}).textContent : null,
        nb: sec ? (sec.querySelector('.estrora-ac__nb') || {}).textContent : null,
        hautNote: (document.querySelector('.estrora-note__nb') || {}).textContent,
        etoiles,
        hauteurBouton: bouton ? Math.round(bouton.getBoundingClientRect().height) : 0,
        voir: !!(sec && sec.querySelector('[data-ac-voir]') && !sec.querySelector('[data-ac-voir]').hidden),
        debordement: document.documentElement.scrollWidth > window.innerWidth + 1,
        liquid: document.body.innerText.includes('Liquid error'),
      };
    });
    v(`${tag} : carrousel = ${haut.length} avis du haut`, e.haut.length === haut.length && haut.every((a, i) => e.haut[i] === a.texte), [e.haut.length, haut.length]);
    v(`${tag} : module du bas = ${bas.length} autres avis`, e.bas.length === bas.length && bas.every((a, i) => e.bas[i] === a.texte), [e.bas.length, bas.length]);
    v(`${tag} : aucun doublon haut/bas`, e.bas.every(x => !e.haut.includes(x)), null);
    v(`${tag} : 5 visibles d'abord`, e.visibles === Math.min(5, bas.length), e.visibles);
    v(`${tag} : resume ${virgule(c.note_45)} · ${c.nombre_45} avis`, e.note === virgule(c.note_45) && e.nb === `${c.nombre_45} avis`, [e.note, e.nb]);
    v(`${tag} : haut de fiche ${c.nombre_45} avis vérifiés`, (e.hautNote || '').includes(`${c.nombre_45} avis vérifiés`), e.hautNote);
    const fautes = e.etoiles.map((s, i) => ({ i, ...s, note: bas[i] ? (bas[i].note || 5) : null }))
      .filter(s => s.conteneur > 150 || Math.abs(s.plein / s.conteneur - s.note / 5) > 0.06);
    v(`${tag} : etoiles de chaque avis = sa note`, fautes.length === 0, fautes.slice(0, 3));
    v(`${tag} : bouton a 56 px`, e.hauteurBouton === 56, e.hauteurBouton);
    v(`${tag} : pas de debordement, pas d'erreur Liquid`, !e.debordement && !e.liquid, [e.debordement, e.liquid]);
    if (bas.length > 5) {
      await p.locator('[data-ac-voir]').click();
      const n1 = await p.evaluate(() => [...document.querySelectorAll('#estrora-avis-clients .estrora-ac__avis')].filter(li => !li.hidden).length);
      v(`${tag} : « Voir plus d'avis » ajoute 10`, n1 === Math.min(15, bas.length), n1);
    }
    v(`${tag} : aucune erreur JS`, erreurs.length === 0, erreurs);
    await p.close();
    await new Promise(r => setTimeout(r, 1200));
  }
  await ctx.close();
}
await b.close();
console.log(R.join('\n'));
console.log(ko ? `\n${ko} ECHEC(S)` : '\nTOUT PASSE');
process.exit(ko ? 1 : 0);

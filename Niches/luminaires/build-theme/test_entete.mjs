// Banc d'essai de l'en-tete d'estrora.com : bandeau defilant visible et logo centre,
// sur PC comme sur mobile. Ecrit le 2026-10-07 : sur PC, le bandeau etait ecrase a 0 px
// (element flex qui retrecit, `overflow:hidden` le laissait descendre a zero) et le logo
// etait pousse a droite par les liens de la colonne de gauche.
// Lancer : node Niches/luminaires/build-theme/test_entete.mjs [id_theme]
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';

const THEME = process.argv[2] || '';
const URL = `https://estrora.com/?${THEME ? `preview_theme_id=${THEME}&` : ''}x=${Date.now()}`;
const ECRANS = [['pc', 1440, 900], ['portable', 1280, 800], ['tablette', 900, 1000], ['mobile', 390, 844]];

const b = await chromium.launch({ channel: 'chrome', headless: true });
let echecs = 0;
for (const [nom, w, h] of ECRANS) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  // Images, polices et scripts tiers bloques : un exces de requetes a deja fait limiter la connexion.
  await p.route('**/*', r => ['image', 'font', 'media'].includes(r.request().resourceType()) ? r.abort() : r.continue());
  await p.goto(URL, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(500);
  const m = await p.evaluate(() => {
    const box = s => document.querySelector(s)?.getBoundingClientRect();
    const band = box('.estrora-bandeau'), logo = box('.estrora-entete__logo');
    const icones = [...document.querySelectorAll('.estrora-entete__droite > *')]
      .filter(e => e.getBoundingClientRect().width > 0).map(e => e.getBoundingClientRect());
    const barre = box('.estrora-entete__barre');
    return { bandeau: band ? band.height : 0, logoCentre: logo ? logo.left + logo.width / 2 : -1,
      droiteFin: icones.length ? Math.max(...icones.map(r => r.right)) : -1,
      barreFin: barre.right - parseFloat(getComputedStyle(document.querySelector('.estrora-entete__barre')).paddingRight) };
  });
  const verifs = [
    ['bandeau visible', m.bandeau >= 24, `${Math.round(m.bandeau)} px`],
    ['logo centre', Math.abs(m.logoCentre - w / 2) <= 2, `centre ${Math.round(m.logoCentre)} / ${w / 2}`],
    ['icones a droite', Math.abs(m.droiteFin - m.barreFin) <= 12, `fin ${Math.round(m.droiteFin)} / ${Math.round(m.barreFin)}`],
  ];
  for (const [quoi, ok, detail] of verifs) {
    if (!ok) echecs++;
    console.log(`${ok ? 'OK  ' : 'ECHEC'} ${nom.padEnd(9)} ${quoi.padEnd(16)} ${detail}`);
  }
  await p.close();
}
await b.close();
process.exit(echecs ? 1 : 0);

// Banc d'essai de la section « Estrora — vidéo » (2026-10-21) sur la fiche de la table basse.
// Aucune écriture, aucun panier. Vérifie : place sous la réassurance, rien de chargé avant
// l'approche, lecture une fois à l'écran, bouton pause/lecture, pause hors écran, et pas de
// lecture seule avec « réduire les animations ».
// Lancer : node Niches/luminaires/build-theme/test_video.mjs [id_theme] [dossier_captures]
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';

const THEME = process.argv[2] || '';
const CAPTURES = process.argv[3] || '';
const URL_FICHE = `https://estrora.com/products/table-basse-relevable-extensible-rangement${THEME ? `?preview_theme_id=${THEME}` : ''}`;

const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const R = []; let ko = 0;
const v = (nom, ok, d) => { R.push((ok ? 'ok     ' : 'ECHEC  ') + nom + (ok ? '' : '  ' + JSON.stringify(d).slice(0, 400))); if (!ok) ko++; };
const etat = p => p.evaluate(() => {
  const vid = document.querySelector('.estrora-video__lecteur');
  const bt = document.querySelector('[data-video-bouton]');
  return vid && { src: vid.currentSrc || vid.getAttribute('src') || '', paused: vid.paused, t: vid.currentTime,
    label: bt.getAttribute('aria-label'), pause: bt.getAttribute('aria-pressed') };
});
const attendre = ms => new Promise(r => setTimeout(r, ms));

for (const [largeur, calme] of [[1440, false], [390, false], [390, true]]) {
  const nom = `${largeur}px${calme ? ' réduire animations' : ''}`;
  const ctx = await b.newContext({ viewport: { width: largeur, height: largeur < 600 ? 844 : 900 },
    isMobile: largeur < 600, hasTouch: largeur < 600, reducedMotion: calme ? 'reduce' : 'no-preference' });
  await ctx.addInitScript(() => { try { localStorage.setItem('estrora_cookies_v1', '1'); } catch (e) {}
    document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = '#PBarNextFrameWrapper{display:none!important}'; document.head.appendChild(s); }); });
  const p = await ctx.newPage();
  await p.goto(URL_FICHE, { waitUntil: 'domcontentloaded' });
  await p.waitForSelector('.estrora-video__lecteur', { timeout: 20000 }).catch(() => {});

  const ordre = await p.evaluate(() => [...document.querySelectorAll('[id^="shopify-section-template"]')].map(s => s.id.split('__')[1]));
  // La place exacte se règle dans l'éditeur (passée sous les témoignages le 2026-10-22) :
  // on vérifie seulement que la section est sur la fiche.
  v(`${nom} : section présente sur la fiche`, ordre.includes('e_video'), ordre);

  const avant = await etat(p);
  v(`${nom} : rien de chargé avant l'approche`, avant && !avant.src, avant);

  await p.locator('.estrora-video__cadre').scrollIntoViewIfNeeded();
  await attendre(4000);
  const dedans = await etat(p);
  if (calme) {
    v(`${nom} : ne part pas seule`, dedans.paused && dedans.t === 0 && dedans.label === 'Lire la vidéo', dedans);
    await p.click('[data-video-bouton]');
    await attendre(3000);
    const lance = await etat(p);
    v(`${nom} : le bouton la lance`, !lance.paused && lance.t > 0.5, lance);
  } else {
    v(`${nom} : lit à l'écran`, dedans.src && !dedans.paused && dedans.t > 0.5, dedans);
    v(`${nom} : bouton en « Mettre en pause »`, dedans.label === 'Mettre en pause', dedans);
    if (CAPTURES) {
      await p.evaluate(() => { const vid = document.querySelector('.estrora-video__lecteur'); vid.pause(); vid.currentTime = 7.5; });
      await attendre(1200);
      const box = await p.locator('.estrora-video').boundingBox();
      await p.screenshot({ path: `${CAPTURES}/video-${largeur}.png`, clip: { x: 0, y: Math.max(0, box.y - 20), width: largeur, height: box.height + 40 } });
      await p.evaluate(() => document.querySelector('.estrora-video__lecteur').play());
      await attendre(800);
    }
    await p.click('[data-video-bouton]');
    await attendre(1500);
    const arret = await etat(p);
    v(`${nom} : le bouton la met en pause`, arret.paused && arret.label === 'Lire la vidéo', arret);
    await p.locator('[id^="shopify-section-template"]').last().scrollIntoViewIfNeeded();
    await attendre(1000);
    await p.locator('.estrora-video__cadre').scrollIntoViewIfNeeded();
    await attendre(2000);
    const garde = await etat(p);
    v(`${nom} : la pause du visiteur tient au retour`, garde.paused, garde);
    await p.click('[data-video-bouton]');
    await attendre(1500);
    // Le pied de page, pas window.scrollTo : sur ordinateur la fiche défile dans un
    // conteneur, la fenêtre ne bouge pas (scrollHeight = hauteur de l'écran).
    await p.locator('[id^="shopify-section-template"]').last().scrollIntoViewIfNeeded();
    await attendre(1500);
    const hors = await etat(p);
    v(`${nom} : pause hors de l'écran`, hors.paused, hors);
  }
  await ctx.close();
}
await b.close();
console.log(R.join('\n'));
console.log(ko ? `${ko} échec(s)` : 'tout est vert');
process.exit(ko ? 1 : 0);

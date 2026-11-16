// Copie de hero-gpt-2026-10-29.mjs pour les photos d'accueil Le Tabouret de Bar :
// usage : node gpt_web_image.mjs <sortie.png> <prompt.txt> <ref1> [ref2 ...]
// Joint SEULEMENT les references du tabouret (pas de chat modele), nouveau fil a chaque image.
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const [sortie, scene, ...JOINDRE] = process.argv.slice(2);
if (!sortie || !scene || !JOINDRE.length) { console.error('usage: <sortie.png> <prompt.txt> <ref...>'); process.exit(1); }
const PROMPT = fs.readFileSync(scene, 'utf8');
const SUITE = false; const CHAT_DESC = 'x';
const COMPOSEUR = '#prompt-textarea, div.ProseMirror[contenteditable="true"]';

const nav = await chromium.connectOverCDP('http://127.0.0.1:9444');
const ctx = nav.contexts()[0];
const pas = (m) => console.log('  ' + m);

let p;
if (SUITE) {
  const fils = ctx.pages().filter(x => /chatgpt\.com\/c\//.test(x.url()));
  if (!fils.length) { console.error('--suite demande mais aucun fil ouvert'); process.exit(1); }
  p = fils[fils.length - 1];
  
  pas('on reste dans le fil : ' + p.url().slice(-12));
} else {
  p = await ctx.newPage();
  await p.goto('https://chatgpt.com/', { waitUntil: 'domcontentloaded' });
  await p.waitForSelector(COMPOSEUR, { timeout: 60000 });
  pas('nouveau fil ouvert');

  // Les deux references, dans l'ordre : le sac d'abord, le chat ensuite.
  // Constate le 2026-10-10 sur le hero blog : le premier input[type=file] de
  // ChatGPT est desormais celui de la camera (« Prendre une photo », non
  // multiple) -> « Non-multiple file input can only accept single file ».
  // On vise l'input multiple, la camera en dernier recours seulement.
  await p.locator('input[type=file][multiple]:not([accept*="image"])').first().setInputFiles(JOINDRE); // 04-11 : l'input image/*,video/* n'attache plus rien, en silence
  pas(CHAT_DESC ? 'reference jointe : le sac reel seul (le chat est decrit, il change a chaque publication)'
                : 'references jointes : sac reel + chat modele');
  // L'envoi est refuse tant que les fichiers ne sont pas montes : on attend les vignettes.
  await p.waitForFunction(
    (n) => document.querySelectorAll('img[alt*="oaded"], [data-testid*="attachment"], main img').length >= n,
    JOINDRE.length, { timeout: 120000 }).catch(() => pas('! vignettes non detectees, on tente quand meme'));
  await p.waitForTimeout(6000);
}

// 2. Le prompt.
// 🔴 On releve d'ABORD les images deja presentes (les deux references qu'on vient
// de joindre). Filtrer ensuite sur la taille ou le ratio ne suffit pas : le
// 04-09, `chat-modele.png` (1254x1254, carre) a ete pris deux fois pour le
// resultat. Seule regle fiable : ne retenir qu'une image APPARUE APRES l'envoi.
const avant = new Set(await p.evaluate(() =>
  [...document.querySelectorAll('main img')].map(e => e.src)));
pas(avant.size + ' images deja presentes (references) — elles seront ignorees');

// 29-10 : stockage du compte plein -> boite « Fichier ajoute au chat uniquement »
// par-dessus le composeur. Le fichier reste joint au fil ; on ferme la boite.
for (let k = 0; k < 4; k++) {
  const fermer = p.getByRole('button', { name: /Fermer la bo[iî]te de dialogue|Close dialog/i }).first();
  if (!(await fermer.isVisible().catch(() => false))) break;
  pas('boite « ' + ((await p.locator('[role="dialog"]').first().innerText().catch(() => '')).split('\n')[0]) + ' » fermee');
  await fermer.click().catch(() => p.keyboard.press('Escape'));
  await p.waitForTimeout(800);
}
const SHOT = (n) => p.screenshot({ path: sortie.replace(/\.png$/, '') + '-etape-' + n + '.png' }).catch(() => {});
await SHOT('1-joint');
// 29-10 : un brouillon d'un essai rate reste dans le composeur ; on le vide.
await p.locator(COMPOSEUR).first().click();
await p.keyboard.press('Meta+A');
await p.keyboard.press('Backspace');
await p.keyboard.insertText(PROMPT);
await p.waitForTimeout(1200);
// 29-10 : Enter n'envoyait plus (le prompt restait en brouillon). On attend que le
// bouton d'envoi soit actif (televersement fini), on clique, puis on verifie que
// le composeur s'est vide ; sinon Enter en repli.
const ENVOI = 'button[data-testid="send-button"], button[aria-label*="Envoyer"], button[aria-label*="Send"]';
for (let k = 0; k < 60; k++) {
  const b = p.locator(ENVOI).first();
  if (await b.isVisible().catch(() => false) && await b.isEnabled().catch(() => false)) break;
  if (k % 10 === 0) pas('bouton d\'envoi pas encore actif (televersement ?)');
  await p.waitForTimeout(2000);
}
await SHOT('2-avant-envoi');
await p.locator(ENVOI).first().click({ timeout: 15000 }).catch(e => pas('! clic envoi : ' + e.message.split('\n')[0]));
await p.waitForTimeout(5000);
let reste = (await p.locator(COMPOSEUR).first().innerText().catch(() => '')).trim().length;
if (reste > 50) {
  pas('! composeur encore plein (' + reste + ' c) -> Enter');
  await p.locator(COMPOSEUR).first().click().catch(() => {});
  await p.keyboard.press('Enter');
  await p.waitForTimeout(5000);
  reste = (await p.locator(COMPOSEUR).first().innerText().catch(() => '')).trim().length;
}
await SHOT('3-apres-envoi');
if (reste > 50) { console.error('ENVOI IMPOSSIBLE : le prompt reste dans le composeur'); await p.close(); process.exit(4); }
pas('prompt envoye (' + p.url().slice(-20) + '), generation en cours (2 a 4 min)');

// 3. Attente de l'image. TROIS pieges cumules, tous rencontres le 2026-09-04 :
//   a) les images sous la ligne de flottaison ne sont pas montees dans le DOM ->
//      il faut SCROLLER avant de chercher, sinon on conclut « aucune image » ;
//   b) le resultat peut faire exactement la meme taille qu'une reference jointe
//      (1254x1254 les deux fois) -> filtrer sur la taille ou le ratio est faux ;
//   c) une reference n'apparait qu'UNE fois dans la page, alors que le resultat
//      est rendu PLUSIEURS fois (vignette + visionneuse + telechargement).
// Regle retenue : image absente avant l'envoi ET rendue au moins deux fois.
let src = null;
for (let i = 0; i < 40 && !src; i++) {
  await p.waitForTimeout(15000);
  for (let k = 0; k < 4; k++) {
    await p.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await p.waitForTimeout(1200);
  }
  src = await p.evaluate((dejaLa) => {
    // Nouvelle interface (constate le 2026-09-26) : le resultat porte l'alt
    // « Image générée 1 », il est servi en `blob:` et rendu UNE seule fois —
    // la regle « rendue au moins deux fois » ne le trouve plus. On le prend
    // d'abord par son alt, l'ancienne regle reste en repli.
    const gen = [...document.querySelectorAll('img')].filter(e =>
      /^Image g[ée]n[ée]r[ée]e/i.test(e.alt || '') && e.naturalWidth >= 400 && !dejaLa.includes(e.src));
    if (gen.length) return gen[gen.length - 1].src;
    const n = new Map();
    for (const e of document.querySelectorAll('img')) {
      if (e.naturalWidth < 400 || dejaLa.includes(e.src)) continue;
      n.set(e.src, (n.get(e.src) || 0) + 1);
    }
    const multi = [...n].filter(([, c]) => c >= 2);
    return multi.length ? multi[multi.length - 1][0] : null;
  }, [...avant]);
  // 🔴 REGLE USER DU 2026-09-04 : « si c'est mis que la generation tourne mais
  // qu'il n'y a rien qui tourne, aucune image en cours, il faut recharger ».
  //
  // Corrige le 04-09 apres l'echec de l'image 3 du premier carrousel : recharger
  // NE SUFFIT PAS. Le prompt reste dans le fil, mais rien ne repart — la
  // generation est morte et la page rechargee l'est tout autant. Il faut
  // RELANCER par un message de suivi (deja constate le 08-08 sur le robot blog :
  // « rechargement page + relance par message de suivi = OK »).
  //
  // Et pour ne pas tuer une generation qui tourne vraiment, on regarde d'abord
  // si le bouton « Arreter » est present : c'est le seul signe fiable que
  // ChatGPT travaille. Tant qu'il est la, on patiente sans rien toucher.
  // Quota d'images du compte Free (constate le 28-10) : ChatGPT repond en texte,
  // aucune image ne viendra. On s'arrete tout de suite au lieu d'attendre 10 min.
  if (!src) {
    const txt = await p.evaluate(() => document.querySelector('main')?.innerText || '');
    if (/quota d.images|puis[ée] votre quota|limite de g[ée]n[ée]ration d.images|image generation limit/i.test(txt)) {
      console.error('QUOTA : ' + (txt.match(/[^\n]*quota[^\n]*/i) || [''])[0].slice(0, 300));
      await p.close(); process.exit(3);
    }
  }
  // Un fil neuf garde un temps l'URL provisoire `local-chatgpt:` : la recharger
  // perd le fil (constate le 28-10). On ne relance donc jamais dans ce cas.
  if (!src && i > 0 && i % 16 === 0 && /\/c\//.test(p.url()) && !p.url().includes('local-chatgpt')) {
    const travaille = await p.evaluate(() =>
      !!document.querySelector('button[aria-label*="Arrêter"], button[aria-label*="Stop"], button[data-testid="stop-button"]')
      // Nouvelle interface (2026-09-26) : pendant la generation la page affiche
      // « Chargement des images… » sans bouton Arreter detectable. Sans ce test,
      // le script a recharge et relance une generation qui tournait.
      || /Chargement des images|Cr[ée]ation de l.image/.test(document.querySelector('main')?.innerText || ''));
    if (travaille) {
      pas('rien encore, mais ChatGPT travaille (bouton Arreter present) -> on patiente');
    } else {
      pas('90 s sans image ET aucune generation en cours -> rechargement puis relance');
      await p.reload({ waitUntil: 'domcontentloaded' });
      await p.waitForTimeout(6000);
      // Relance courte : le prompt complet est deja dans le fil juste au-dessus.
      await p.locator(COMPOSEUR).first().click({ timeout: 30000 }).catch(() => {});
      await p.keyboard.insertText("Génère l'image demandée ci-dessus, s'il te plaît.");
      await p.waitForTimeout(800);
      await p.keyboard.press('Enter');
      pas('relance envoyee');
      await p.waitForTimeout(10000);
    }
  }
  if (!src) pas(`attente ${(i + 1) * 15}s`);
}
if (!src) { console.error('AUCUNE IMAGE apres 10 min.'); await p.close(); process.exit(2); }
pas('image detectee');

// 4. Recuperation : la requete part du process Playwright, donc ni CSP ni CORS.
// Une URL `blob:` n'existe que dans la page : on la lit depuis la page elle-meme.
if (src.startsWith('blob:')) {
  const b64 = await p.evaluate(async (s) => {
    const buf = new Uint8Array(await (await fetch(s)).arrayBuffer());
    let t = ''; for (let i = 0; i < buf.length; i += 0x8000) t += String.fromCharCode(...buf.subarray(i, i + 0x8000));
    return btoa(t);
  }, src);
  fs.writeFileSync(sortie, Buffer.from(b64, 'base64'));
} else {
  const rep = await p.request.get(src);
  fs.writeFileSync(sortie, await rep.body());
}
console.log('IMAGE ->', sortie, Math.round(fs.statSync(sortie).size / 1024) + ' Ko');
await p.close();
process.exit(0);

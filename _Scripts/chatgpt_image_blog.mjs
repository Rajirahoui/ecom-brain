// Image principale d'un article du robot blog : ChatGPT (compte connecté) dans le Chrome du robot,
// port 9282, profil %USERPROFILE%\.claude\chrome-robot-blog. Une conversation neuve par image.
// La photo du vrai produit est jointe en référence ; l'image est récupérée par fetch dans la page
// et écrite sous le nom demandé (jamais « ChatGPT Image … »).
// Sélecteurs repris de ~/.claude/dolphin-vinted/gen-set-chemise.js (éprouvés) : #upload-photos,
// (interface de novembre 2026 : composer ProseMirror, envoi par Entrée, image dans le message assistant).
// usage : node _Scripts/chatgpt_image_blog.mjs <ref.jpg|url> <prompt.txt> <sortie.png>
// codes : 0 image écrite · 2 ChatGPT déconnecté (Raji doit se connecter) · 3 pas d'image · 4 Chrome absent
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { repartirOnglets } from './chatgpt_onglet.mjs';
const require = createRequire('C:/Users/redle/.claude/tools/chatgpt-auto/node_modules/');
const { chromium } = require('playwright-core');
const PORT = Number(process.env.ROBOT_BLOG_PORT || 9282);
const [ref, promptFile, out] = process.argv.slice(2);
if (!ref || !promptFile || !out) { console.error('usage : node chatgpt_image_blog.mjs <ref> <prompt.txt> <sortie.png>'); process.exit(1); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
const delai = (p, ms, quoi) => Promise.race([p, sleep(ms).then(() => { throw new Error('DELAI ' + quoi); })]);
const log = (...a) => console.log(new Date().toTimeString().slice(0, 8), ...a);
const isImage = b => b.length > 8 && ((b[0] === 0x89 && b[1] === 0x50) || (b[0] === 0xff && b[1] === 0xd8) || (b[0] === 0x52 && b[8] === 0x57));

// La référence : un fichier local, ou une URL (photo produit du CDN Shopify) téléchargée à côté.
let refLocal = ref;
if (/^https?:/.test(ref)) {
  const r = await fetch(ref);
  if (!r.ok) { console.error('référence introuvable :', ref); process.exit(1); }
  refLocal = path.join(os.tmpdir(), 'robot-blog-ref-' + Date.now() + '.jpg');
  fs.writeFileSync(refLocal, Buffer.from(await r.arrayBuffer()));
}
const prompt = fs.readFileSync(promptFile, 'utf8').trim();

let b;
try { b = await chromium.connectOverCDP('http://127.0.0.1:' + PORT); }
catch { console.error(`Chrome du robot absent sur le port ${PORT}`); process.exit(4); }
const ctx = b.contexts()[0];
// ChatGPT connecté ne sert qu'un chargement de page à la fois (2026-12-03) : un 2e onglet chatgpt.com
// restait bloqué sur sa requête et le robot concluait « déconnecté » (code 2). On réutilise l'onglet
// chatgpt.com ouvert au lancement de Chrome, on ferme les autres, et on le laisse ouvert à la fin.
const onglets = ctx.pages();
const { garder, fermer } = repartirOnglets(onglets.map(p => p.url()));
for (const i of fermer) await onglets[i].close().catch(() => {});
const page = garder >= 0 ? onglets[garder] : await ctx.newPage();
await page.bringToFront().catch(() => {});
const fin = async code => { await b.close().catch(() => {}); process.exit(code); };

await delai(page.goto('https://chatgpt.com/', { waitUntil: 'domcontentloaded', timeout: 60000 }), 70000, 'goto').catch(e => log(e.message));
// Interface de novembre 2026 : composer ProseMirror, plus de #prompt-textarea ni de data-testid d'envoi.
const COMPOSER = '.ProseMirror[contenteditable="true"], #prompt-textarea';
for (let k = 0; k < 24; k++) { if (await page.locator(COMPOSER).count().catch(() => 0)) break; await sleep(2500); }
// Connecté ? Un titre de conversation peut contenir « inscription » : on exige un BOUTON dont le texte est
// exactement « Se connecter » / « Log in », et on tient l'historique (/c/…) pour preuve de connexion.
const etat = await delai(page.evaluate(sel => {
  const exact = [...document.querySelectorAll('button, a')].some(e => /^(Se connecter|Log in|Sign up|S’inscrire|S'inscrire)$/i.test((e.innerText || '').trim()));
  return { composer: !!document.querySelector(sel), connexion: exact || /accounts\.google|auth\.openai|\/auth\/login/.test(location.href),
           historique: document.querySelectorAll('a[href^="/c/"]').length };
}, COMPOSER), 15000, 'etat').catch(() => ({ composer: false, connexion: true, historique: 0 }));
if (!etat.composer || etat.connexion || !etat.historique) { log('CHATGPT DECONNECTE dans le Chrome', PORT, JSON.stringify(etat), '— Raji doit se connecter'); await fin(2); }

// Images générées : dans les messages de l'assistant, assez grandes pour ne pas être la vignette envoyée.
// Interface de décembre 2026 : les messages portent data-conversation-role (plus data-message-author-role).
const ASSISTANT = '[data-message-author-role="assistant"], [data-conversation-role="assistant"]';
const generees = () => page.evaluate(sel => [...document.querySelectorAll('img')]
  .filter(i => i.closest(sel) || /^Image g/i.test(i.alt || ''))
  .filter(i => i.naturalWidth >= 512).map(i => i.src), ASSISTANT);
const avant = (await generees()).length;
const champ = page.locator('input[type="file"][accept="image/*"][multiple]').first();
const entree = await champ.count() ? champ : page.locator('input[type="file"][accept^="image"]').first();
// La photo doit être JOINTE avant l'envoi (2026-12-03 : prompt parti sans elle, ChatGPT a demandé la photo).
// Jointe = un bouton « Supprimer <fichier> » dans le formulaire du composer, sans indicateur de chargement.
const jointe = () => page.evaluate(sel => {
  const f = document.querySelector(sel)?.closest('form');
  if (!f) return { n: 0, charge: 0 };
  return { n: [...f.querySelectorAll('button[aria-label]')].filter(b => /^(Supprimer|Remove) /i.test(b.getAttribute('aria-label'))).length,
           charge: f.querySelectorAll('[role="progressbar"], .animate-spin').length };
}, COMPOSER).catch(() => ({ n: 0, charge: 0 }));
let pj = { n: 0, charge: 0 };
for (let essai = 0; essai < 3 && !pj.n; essai++) {
  await entree.setInputFiles(refLocal);
  for (let s = 0; s < 15 && !pj.n; s++) { await sleep(1000); pj = await jointe(); }
}
if (!pj.n) { log('PHOTO DE RÉFÉRENCE NON JOINTE après 3 essais : rien envoyé'); await fin(3); }
for (let s = 0; s < 30 && pj.charge; s++) { await sleep(1000); pj = await jointe(); }
await sleep(3000);
await page.locator(COMPOSER).first().click();
await page.keyboard.insertText(prompt);
await sleep(1500);
await page.keyboard.press('Enter');
log('prompt envoyé, génération…');
await sleep(15000);
const t0 = Date.now(); let dernier = null, stableDepuis = 0;
while (Date.now() - t0 < 7 * 60000) {
  const l = await generees().catch(() => []);
  if (l.length > avant) {
    const src = l[l.length - 1];
    if (src === dernier) { if (Date.now() - stableDepuis > 20000) break; } else { dernier = src; stableDepuis = Date.now(); }
  }
  await sleep(5000);
}
if ((await generees()).length <= avant) { log('PAS D\'IMAGE après 7 min'); await fin(3); }
for (let a = 0; a < 6; a++) {
  const b64 = await delai(page.evaluate(async sel => {
    const im = [...document.querySelectorAll('img')].filter(i => (i.closest(sel) || /^Image g/i.test(i.alt || '')) && i.naturalWidth >= 512).pop();
    if (!im) return null;
    const r = await fetch(im.src); const u = new Uint8Array(await r.arrayBuffer());
    let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000));
    return btoa(s);
  }, ASSISTANT), 60000, 'fetch image').catch(() => null);
  if (b64) {
    const buf = Buffer.from(b64, 'base64');
    if (isImage(buf) && buf.length > 50000) { fs.writeFileSync(out, buf); log('image écrite :', out, Math.round(buf.length / 1024), 'Ko'); await fin(0); }
  }
  await sleep(15000);
}
log('image générée mais non récupérée'); await fin(3);

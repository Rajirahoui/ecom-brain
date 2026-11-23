// Image principale d'un article du robot blog : ChatGPT (compte connecté) dans le Chrome du robot,
// port 9282, profil %USERPROFILE%\.claude\chrome-robot-blog. Une conversation neuve par image.
// La photo du vrai produit est jointe en référence ; l'image est récupérée par fetch dans la page
// et écrite sous le nom demandé (jamais « ChatGPT Image … »).
// Sélecteurs repris de ~/.claude/dolphin-vinted/gen-set-chemise.js (éprouvés) : #upload-photos,
// #prompt-textarea, send-button, stop-button, img[alt^="Image g"].
// usage : node _Scripts/chatgpt_image_blog.mjs <ref.jpg|url> <prompt.txt> <sortie.png>
// codes : 0 image écrite · 2 ChatGPT déconnecté (Raji doit se connecter) · 3 pas d'image · 4 Chrome absent
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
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
const page = await ctx.newPage();
const fin = async code => { await page.close().catch(() => {}); await b.close().catch(() => {}); process.exit(code); };

await delai(page.goto('https://chatgpt.com/', { waitUntil: 'domcontentloaded', timeout: 60000 }), 70000, 'goto').catch(e => log(e.message));
for (let k = 0; k < 24; k++) { if (await page.locator('#prompt-textarea').count().catch(() => 0)) break; await sleep(2500); }
// Connecté ? Le composer existe aussi déconnecté : on exige l'absence des invitations à se connecter.
const etat = await delai(page.evaluate(() => {
  const boutons = [...document.querySelectorAll('button, a')].map(e => (e.innerText || '').trim()).join(' | ');
  return { url: location.href, composer: !!document.querySelector('#prompt-textarea'),
           invite: /Se connecter|Connexion|Log in|Inscription|Sign up/i.test(boutons) || /accounts\.google|auth\.openai/.test(location.href) };
}), 15000, 'etat').catch(() => ({ composer: false, invite: true }));
if (!etat.composer || etat.invite) { log('CHATGPT DECONNECTE dans le Chrome', PORT, '— Raji doit se connecter'); await fin(2); }

const nImgs = () => page.locator('img[alt^="Image g"]').count();
const avant = await nImgs();
await page.locator('#upload-photos').setInputFiles(refLocal);
await sleep(9000);
await page.locator('#prompt-textarea').click();
await page.keyboard.insertText(prompt);
await sleep(1200);
const envoi = page.locator('[data-testid="send-button"]');
if (await envoi.count()) await envoi.click().catch(() => page.keyboard.press('Enter')); else await page.keyboard.press('Enter');
log('prompt envoyé, génération…');
await sleep(10000);
const t0 = Date.now();
while (Date.now() - t0 < 6 * 60000) {
  const occupe = await page.locator('[data-testid="stop-button"]').count().catch(() => 0);
  if (!occupe && (await nImgs()) > avant) break;
  await sleep(6000);
}
if ((await nImgs()) <= avant) { log('PAS D\'IMAGE après 6 min'); await fin(3); }
await sleep(8000); // l'image s'affine encore quelques secondes après l'arrêt du bouton stop
for (let a = 0; a < 6; a++) {
  const b64 = await delai(page.evaluate(async () => {
    const im = [...document.querySelectorAll('img[alt^="Image g"]')].pop();
    if (!im) return null;
    const r = await fetch(im.src); const u = new Uint8Array(await r.arrayBuffer());
    let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000));
    return btoa(s);
  }), 60000, 'fetch image').catch(() => null);
  if (b64) {
    const buf = Buffer.from(b64, 'base64');
    if (isImage(buf) && buf.length > 50000) { fs.writeFileSync(out, buf); log('image écrite :', out, Math.round(buf.length / 1024), 'Ko'); await fin(0); }
  }
  await sleep(15000);
}
log('image générée mais non récupérée'); await fin(3);

// gpt_image_web.mjs <sortie.png> <brief.txt> <ref1> [ref2 ...]
// Génère UNE image dans ChatGPT web, Chrome robot invisible (port 9444), nouvel onglet refermé à la fin.
// Mécanique reprise de ~/.claude/lesacchat/outils-chatgpt/hero-gpt-2026-10-29.mjs (composeur ProseMirror,
// input multiple, image détectée par son alt « Image générée », lecture du blob depuis la page).
import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const [sortie, brief, ...JOINDRE] = process.argv.slice(2);
const PROMPT = fs.readFileSync(brief, 'utf8');
const COMPOSEUR = '#prompt-textarea, div.ProseMirror[contenteditable="true"]';
const pas = (m) => console.log('  ' + m);
const nav = await chromium.connectOverCDP('http://127.0.0.1:9444');
const ctx = nav.contexts()[0];
const p = await ctx.newPage();
const fin = async (code) => { await p.close().catch(() => {}); process.exit(code); };
// Ajout du 17-11 (lot) : toute erreur referme NOTRE onglet, sinon il reste ouvert dans le Chrome partagé.
process.on('uncaughtException', async (e) => { console.error('ERREUR ' + String(e && e.message || e).split('\n')[0]); await fin(1); });
process.on('unhandledRejection', async (e) => { console.error('ERREUR ' + String(e && e.message || e).split('\n')[0]); await fin(1); });
await p.goto('https://chatgpt.com/', { waitUntil: 'domcontentloaded', timeout: 90000 }).catch(() => pas('! goto lent'));
if (!(await p.waitForSelector(COMPOSEUR, { timeout: 90000 }).then(() => true).catch(() => false))) {
  pas('! composeur absent, rechargement');
  await p.reload({ waitUntil: 'domcontentloaded', timeout: 90000 }).catch(() => {});
  if (!(await p.waitForSelector(COMPOSEUR, { timeout: 90000 }).then(() => true).catch(() => false))) { console.error('COMPOSEUR ABSENT'); await fin(5); }
}
pas('nouveau fil');
await p.locator('input[type=file][multiple]:not([accept*="image"])').first().setInputFiles(JOINDRE);
await p.waitForFunction((n) => document.querySelectorAll('img[alt*="oaded"], [data-testid*="attachment"], main img').length >= n, JOINDRE.length, { timeout: 120000 }).catch(() => pas('! vignettes non détectées'));
await p.waitForTimeout(6000);
const avant = new Set(await p.evaluate(() => [...document.querySelectorAll('main img')].map(e => e.src)));
for (let k = 0; k < 4; k++) {
  const f = p.getByRole('button', { name: /Fermer la bo[iî]te de dialogue|Close dialog/i }).first();
  if (!(await f.isVisible().catch(() => false))) break;
  await f.click().catch(() => p.keyboard.press('Escape')); await p.waitForTimeout(800);
}
await p.locator(COMPOSEUR).first().click();
await p.keyboard.press('Meta+A'); await p.keyboard.press('Backspace');
await p.keyboard.insertText(PROMPT);
await p.waitForTimeout(1200);
const ENVOI = 'button[data-testid="send-button"], button[aria-label*="Envoyer"], button[aria-label*="Send"]';
for (let k = 0; k < 60; k++) {
  const b = p.locator(ENVOI).first();
  if (await b.isVisible().catch(() => false) && await b.isEnabled().catch(() => false)) break;
  await p.waitForTimeout(2000);
}
await p.locator(ENVOI).first().click({ timeout: 15000 }).catch(e => pas('! clic envoi : ' + e.message.split('\n')[0]));
await p.waitForTimeout(5000);
let reste = (await p.locator(COMPOSEUR).first().innerText().catch(() => '')).trim().length;
if (reste > 50) { await p.locator(COMPOSEUR).first().click().catch(() => {}); await p.keyboard.press('Enter'); await p.waitForTimeout(5000);
  reste = (await p.locator(COMPOSEUR).first().innerText().catch(() => '')).trim().length; }
if (reste > 50) { console.error('ENVOI IMPOSSIBLE'); await fin(4); }
pas('prompt envoyé ' + p.url().slice(-16));
let src = null;
for (let i = 0; i < 40 && !src; i++) {
  await p.waitForTimeout(15000);
  for (let k = 0; k < 4; k++) { await p.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await p.waitForTimeout(1200); }
  src = await p.evaluate((dejaLa) => {
    const gen = [...document.querySelectorAll('img')].filter(e => /^Image g[ée]n[ée]r[ée]e/i.test(e.alt || '') && e.naturalWidth >= 400 && !dejaLa.includes(e.src));
    if (gen.length) return gen[gen.length - 1].src;
    const n = new Map();
    for (const e of document.querySelectorAll('img')) { if (e.naturalWidth < 400 || dejaLa.includes(e.src)) continue; n.set(e.src, (n.get(e.src) || 0) + 1); }
    const multi = [...n].filter(([, c]) => c >= 2);
    return multi.length ? multi[multi.length - 1][0] : null;
  }, [...avant]);
  if (!src) {
    const txt = await p.evaluate(() => document.querySelector('main')?.innerText || '');
    if (/quota d.images|puis[ée] votre quota|limite de g[ée]n[ée]ration d.images|image generation limit|limite.*images/i.test(txt)) { console.error('QUOTA : ' + (txt.match(/[^\n]*(quota|limite)[^\n]*/i) || [''])[0].slice(0, 300)); await fin(3); }
    if (i > 0 && i % 16 === 0 && /\/c\//.test(p.url()) && !p.url().includes('local-chatgpt')) {
      const travaille = await p.evaluate(() => !!document.querySelector('button[aria-label*="Arrêter"], button[aria-label*="Stop"], button[data-testid="stop-button"]') || /Chargement des images|Cr[ée]ation de l.image/.test(document.querySelector('main')?.innerText || ''));
      if (!travaille) { pas('relance'); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
        await p.locator(COMPOSEUR).first().click({ timeout: 30000 }).catch(() => {}); await p.keyboard.insertText("Génère l'image demandée ci-dessus, s'il te plaît."); await p.waitForTimeout(800); await p.keyboard.press('Enter'); await p.waitForTimeout(10000); }
    }
    pas(`attente ${(i + 1) * 15}s`);
  }
}
if (!src) { console.error('AUCUNE IMAGE après 10 min'); await fin(2); }
if (src.startsWith('blob:')) {
  const b64 = await p.evaluate(async (s) => { const buf = new Uint8Array(await (await fetch(s)).arrayBuffer()); let t = ''; for (let i = 0; i < buf.length; i += 0x8000) t += String.fromCharCode(...buf.subarray(i, i + 0x8000)); return btoa(t); }, src);
  fs.writeFileSync(sortie, Buffer.from(b64, 'base64'));
} else { const rep = await p.request.get(src); fs.writeFileSync(sortie, await rep.body()); }
console.log('IMAGE ->', sortie, Math.round(fs.statSync(sortie).size / 1024) + ' Ko');
await fin(0);

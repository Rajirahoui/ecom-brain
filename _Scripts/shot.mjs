#!/usr/bin/env node
// shot.mjs — capture pleine page à une largeur EXACTE, via CDP.
//
// Pourquoi pas `--window-size` : Chrome headless plafonne la largeur de fenêtre à
// 500 px sur macOS. Une capture demandée à 390 px rend la page à 500 et la rogne,
// ce qui simule un débordement horizontal inexistant. Constaté le 2026-09-08.
// Emulation.setDeviceMetricsOverride impose la vraie largeur de viewport.
//
// Usage : node _Scripts/shot.mjs <url> <sortie.png> [largeur=390] [dpr=2]

import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [url, sortie, largeurArg, dprArg, hMaxArg] = process.argv.slice(2);
if (!url || !sortie) { console.error('usage: shot.mjs <url> <sortie.png> [largeur] [dpr]'); process.exit(1); }
const largeur = Number(largeurArg || 390);
const dpr = Number(dprArg || 2);
const hauteurMax = hMaxArg ? Number(hMaxArg) : null;
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9334;

const prof = mkdtempSync(join(tmpdir(), 'shot-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${prof}`, '--no-first-run', '--disable-gpu', '--hide-scrollbars',
  'about:blank'], { stdio: 'ignore' });

const dors = ms => new Promise(r => setTimeout(r, ms));
let cible = null;
for (let i = 0; i < 40 && !cible; i++) {
  await dors(400);
  try {
    const pages = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json())
      .filter(p => p.type === 'page');
    if (pages.length) cible = pages[0];
  } catch {}
}
if (!cible) { console.error('Chrome injoignable'); chrome.kill(); process.exit(1); }

const ws = new WebSocket(cible.webSocketDebuggerUrl);
let id = 0; const attente = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && attente.has(m.id)) { attente.get(m.id)(m); attente.delete(m.id); } };
await new Promise(r => ws.onopen = r);
const cmd = (method, params = {}) => new Promise(res => { const n = ++id; attente.set(n, res); ws.send(JSON.stringify({ id: n, method, params })); });

await cmd('Page.enable');
await cmd('Emulation.setDeviceMetricsOverride', {
  width: largeur, height: 2400, deviceScaleFactor: dpr,
  mobile: largeur <= 820, screenWidth: largeur, screenHeight: 2400
});
await cmd('Page.navigate', { url });
await dors(7000);

// Écarter le bandeau de consentement et la barre d'aperçu Shopify : ils masquent la
// page sur les captures de contrôle et faussent la comparaison avec la maquette.
await cmd('Runtime.evaluate', { expression: `(() => {
  const banniere = ['#shopify-pc__banner','.shopify-pc__banner','#shopify-pc__prefs',
                    'shopify-preview-bar','#preview-bar-iframe','.shopify-preview-bar'];
  banniere.forEach(s => document.querySelectorAll(s).forEach(e => e.remove()));
  document.querySelectorAll('iframe').forEach(f => {
    if ((f.src||'').includes('preview_bar') || (f.id||'').includes('preview')) f.remove();
  });
})()` });
await dors(400);

// Faire défiler toute la page avant de mesurer : sans cela, le contenu différé n'est
// pas encore monté et cssContentSize rend une hauteur tronquée.
await cmd('Runtime.evaluate', { expression: `(async () => {
  const pas = window.innerHeight;
  for (let y = 0; y < document.body.scrollHeight; y += pas) {
    window.scrollTo(0, y);
    await new Promise(r => setTimeout(r, 120));
  }
  window.scrollTo(0, 0);
})()`, awaitPromise: true });
await dors(1500);

// cssContentSize reste plafonné à la hauteur du viewport émulé : on lit la hauteur
// réelle du document, qui elle est juste.
const hres = await cmd('Runtime.evaluate', {
  expression: `Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)`,
  returnByValue: true });
const cs = { height: hres.result.result.value || 900 };
if (hauteurMax) cs.height = Math.min(cs.height, hauteurMax);
await cmd('Emulation.setDeviceMetricsOverride', {
  width: largeur, height: Math.min(Math.ceil(cs.height), 20000), deviceScaleFactor: dpr,
  mobile: largeur <= 820, screenWidth: largeur, screenHeight: Math.min(Math.ceil(cs.height), 20000)
});
await dors(1200);

const params = { format: 'png', captureBeyondViewport: true };
// captureBeyondViewport ignore la hauteur du viewport : pour ne prendre que le haut
// de page, il faut un `clip` explicite.
if (hauteurMax) params.clip = { x: 0, y: 0, width: largeur, height: hauteurMax, scale: dpr };
const shot = await cmd('Page.captureScreenshot', params);
writeFileSync(sortie, Buffer.from(shot.result.data, 'base64'));

const v = await cmd('Runtime.evaluate', {
  expression: `JSON.stringify({vw:document.documentElement.clientWidth,docW:document.documentElement.scrollWidth})`,
  returnByValue: true });
console.log(`${sortie}  ${largeur}px  ${v.result.result.value}  hauteur ${Math.round(cs.height)}px`);
ws.close(); chrome.kill();

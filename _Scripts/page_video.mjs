// page_video.mjs — filme une page qui défile, en headless, sans toucher l'écran.
//
// Pourquoi pas `screencapture -v` : il filme l'écran réel, donc la souris, les
// autres fenêtres et les à-coups du défilement humain. Ici le défilement est
// régulier au pixel près et rien d'autre n'entre dans le cadre.
//
// Usage : node page_video.mjs <url> <sortie.mp4> [largeur=1440] [secondes=24]
import { spawn, spawnSync } from 'node:child_process';
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [url, sortie, largeurArg, dureeArg] = process.argv.slice(2);
if (!url || !sortie) { console.error('usage: page_video.mjs <url> <sortie.mp4> [largeur] [secondes]'); process.exit(1); }
const W = Number(largeurArg || 1440), H = 900, FPS = 30;
const DUREE = Number(dureeArg || 24);
const IMAGES = FPS * DUREE;

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9351;
const prof = mkdtempSync(join(tmpdir(), 'vid-'));
const frames = mkdtempSync(join(tmpdir(), 'frames-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${prof}`, '--no-first-run', '--disable-gpu', '--hide-scrollbars',
  '--allow-file-access-from-files', '--force-device-scale-factor=1', 'about:blank'], { stdio: 'ignore' });
const dors = ms => new Promise(r => setTimeout(r, ms));

let cible = null;
for (let i = 0; i < 40 && !cible; i++) {
  await dors(400);
  try {
    const pages = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).filter(p => p.type === 'page');
    if (pages.length) cible = pages[0];
  } catch {}
}
if (!cible) { console.error('Chrome injoignable'); chrome.kill(); process.exit(1); }

const ws = new WebSocket(cible.webSocketDebuggerUrl);
let id = 0; const attente = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && attente.has(m.id)) { attente.get(m.id)(m); attente.delete(m.id); } };
await new Promise(r => ws.onopen = r);
const cmd = (m, p = {}) => new Promise(res => { const n = ++id; attente.set(n, res); ws.send(JSON.stringify({ id: n, method: m, params: p })); });
const ev = async e => (await cmd('Runtime.evaluate', { expression: e, returnByValue: true })).result.result.value;

await cmd('Page.enable'); await cmd('Runtime.enable');
await cmd('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false, screenWidth: W, screenHeight: H });
await cmd('Page.navigate', { url });
await dors(4500);

let n = 0;
const prend = async () => {
  const s = await cmd('Page.captureScreenshot', { format: 'png' });
  writeFileSync(join(frames, String(n++).padStart(5, '0') + '.png'), Buffer.from(s.result.data, 'base64'));
};

// 1. le loader se remplit à la molette, comme un visiteur le ferait
const ouverture = Math.round(FPS * 2.2);
for (let i = 0; i < ouverture; i++) {
  await cmd('Input.dispatchMouseEvent', { type: 'mouseWheel', x: W / 2, y: H / 2, deltaX: 0, deltaY: 60 });
  await prend();
}
// 2. on laisse le rideau s'ouvrir et l'entrée du hero se jouer
for (let i = 0; i < FPS * 3; i++) await prend();

// 3. descente régulière jusqu'au pied de page
const hauteur = await ev('Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)');
const reste = IMAGES - n;
const pas = Math.max(1, (hauteur - H) / reste);
for (let i = 0; i < reste; i++) {
  await ev(`window.scrollTo(0, ${Math.round(i * pas)})`);
  await prend();
}

console.log(n, 'images capturées, hauteur', hauteur);
ws.close(); chrome.kill();

const r = spawnSync('ffmpeg', ['-y', '-framerate', String(FPS), '-i', join(frames, '%05d.png'),
  '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', sortie],
  { stdio: ['ignore', 'ignore', 'pipe'] });
if (r.status !== 0) { console.error(String(r.stderr).split('\n').slice(-6).join('\n')); process.exit(1); }
rmSync(frames, { recursive: true, force: true });
console.log('vidéo écrite :', sortie);

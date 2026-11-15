// Jeu des devinettes (méthode de Raji, 15/11) : envoie chaque texte masqué à ChatGPT NON CONNECTÉ (aucune mémoire, aucun historique),
// dans une NOUVELLE conversation par texte, sur un Chrome dédié (port 9280, profil ~/.claude/chrome-chatgpt-devinettes),
// distinct des Chrome des autres sessions. Écrit <texte>.reponse.txt à côté ; un texte déjà répondu est sauté (reprise possible).
// Lancer le Chrome : chrome.exe --remote-debugging-port=9280 --user-data-dir=%USERPROFILE%\.claude\chrome-chatgpt-devinettes https://chatgpt.com/
// usage : node _Scripts/chatgpt_devinette.mjs <fichier.txt>...
import { readFileSync, writeFileSync, existsSync, readdirSync, statSync, unlinkSync } from 'fs';
import { join } from 'path';
import { homedir } from 'os';
const PORT = Number(process.env.DEVINETTE_PORT || 9280);

// VERROU : un seul robot par Chrome. Le 15/11, deux passages ont piloté le même onglet en parallèle
// (une session coupée avait laissé le sien tourner) : les réponses se sont croisées entre les textes.
const VERROU = join(homedir(), '.claude', `devinette-${PORT}.lock`);
if (existsSync(VERROU)) {
  const pid = Number(readFileSync(VERROU, 'utf8'));
  let vivant = false;
  try { process.kill(pid, 0); vivant = true; } catch {}
  if (vivant) { console.error(`ARRÊT : un autre robot (pid ${pid}) pilote déjà le Chrome ${PORT}. Arrêtez-le d'abord.`); process.exit(2); }
}
writeFileSync(VERROU, String(process.pid));
const liberer = () => { try { if (readFileSync(VERROU, 'utf8') === String(process.pid)) unlinkSync(VERROU); } catch {} };
process.on('exit', liberer);
for (const s of ['SIGINT', 'SIGTERM']) process.on(s, () => { liberer(); process.exit(1); });
const pause = ms => new Promise(r => setTimeout(r, ms));
const SAISIE = 'textarea[name="prompt"], #prompt-textarea, [contenteditable="true"]';
const REPONSES = '[data-message-role="assistant"], [data-message-author-role="assistant"], [data-markdown-text-style="assistant-message"]';

async function connecter(neuf = false) {
  const liste = async () => (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).filter(t => t.type === 'page' && t.url.includes('chatgpt.com'));
  let tabs = await liste();
  if (neuf) { for (const t of tabs) await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`); tabs = []; }
  if (!tabs.length) { await fetch(`http://127.0.0.1:${PORT}/json/new?https://chatgpt.com/`, { method: 'PUT' }); await pause(6000); tabs = await liste(); }
  const ws = new WebSocket(tabs[0].webSocketDebuggerUrl); await new Promise((r, e) => { ws.onopen = r; ws.onerror = e; });
  let n = 0; const att = {};
  ws.onmessage = m => { const d = JSON.parse(m.data); if (att[d.id]) { att[d.id](d.error ? { erreur: d.error } : d.result); delete att[d.id]; } };
  const cmd = (method, params = {}, ms = 30000) => Promise.race([
    new Promise(r => { const id = ++n; att[id] = r; ws.send(JSON.stringify({ id, method, params })); }),
    pause(ms).then(() => { throw new Error('ONGLET FIGÉ (' + method + ')'); })]);
  const ev = async expr => { const r = await cmd('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails.exception?.description || r.exceptionDetails.text)); return r.result?.value; };
  return { cmd, ev, fermer: () => ws.close() };
}

// Compte connecté : DEVINETTE_TEMPORAIRE=1 → « Chat éphémère » + « Non personnalisé » (ni mémoire, ni instructions, ni historique),
// vérifié avant CHAQUE envoi ; sans cette garantie, rien n'est envoyé.
const TEMPORAIRE = process.env.DEVINETTE_TEMPORAIRE === '1';
const NON_PERSO = 'Ce chat ignorera la mémoire';

async function clicSouris(c, expr) {
  const pos = await c.ev(`(() => { const e = ${expr}; if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()`);
  if (!pos) return false;
  for (const type of ['mouseMoved', 'mousePressed', 'mouseReleased'])
    await c.cmd('Input.dispatchMouseEvent', { type, x: pos[0], y: pos[1], button: 'left', clickCount: 1 });
  await pause(700);
  return true;
}

async function garantirNonPersonnalise(c) {
  await c.ev(`(() => { const b = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Continuer'); if (b) b.click(); })()`);
  await pause(400);
  if (await c.ev(`document.body.innerText.includes('${NON_PERSO}')`)) return;
  await clicSouris(c, `[...document.querySelectorAll('button')].find(x => /^Personnalisé/.test(x.textContent.trim()))`);
  await clicSouris(c, `[...document.querySelectorAll('[role=menuitemradio],[role=menuitem],[role=option],div')].filter(x => x.innerText && x.innerText.trim().startsWith('Non personnalisé')).sort((a, b) => a.innerText.length - b.innerText.length)[0]`);
  if (!(await c.ev(`document.body.innerText.includes('${NON_PERSO}')`))) throw new Error('mode « Non personnalisé » non garanti : rien envoyé');
}

async function deviner(c, texte) {
  await c.cmd('Page.navigate', { url: TEMPORAIRE ? 'https://chatgpt.com/?temporary-chat=true' : 'https://chatgpt.com/' });   // conversation neuve
  let pret = false;
  for (let i = 0; i < 40 && !pret; i++) { await pause(500); pret = await c.ev(`!!document.querySelector('${SAISIE}')`).catch(() => false); }
  if (!pret) throw new Error('champ de saisie absent');
  await pause(800);
  await c.ev(`(() => { const b = [...document.querySelectorAll('button')].find(x => /Refuser les cookies/.test(x.textContent)); if (b) b.click(); })()`);
  if (TEMPORAIRE) await garantirNonPersonnalise(c);
  await c.ev(`(() => { const el = document.querySelector('${SAISIE}'); el.focus(); if ('value' in el) el.value = ''; })()`);
  await c.cmd('Input.insertText', { text: texte });
  const colle = await c.ev(`(() => { const el = document.querySelector('${SAISIE}'); return (el.value ?? el.innerText ?? '').length; })()`);
  if (colle < texte.length * 0.8) throw new Error(`collage incomplet (${colle}/${texte.length})`);
  await pause(600);
  const avant = await c.ev(`document.querySelectorAll('${REPONSES}').length`);
  // Le bouton est parfois cliqué avant d'être prêt : on vérifie que le message est parti (champ vidé), sinon Entrée, puis nouveau clic.
  const cliquer = () => c.ev(`(() => { const b = document.querySelector('[data-testid="send-button"]') || [...document.querySelectorAll('button')].find(x => /Envoyer/i.test(x.getAttribute('aria-label') || ''));
    if (b && !b.disabled) { b.click(); return true; } return false; })()`);
  const entree = async () => { await c.ev(`document.querySelector('${SAISIE}').focus()`);
    await c.cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13, text: '\r' });
    await c.cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13 }); };
  const parti = async () => { for (let k = 0; k < 6; k++) { await pause(500);
    if (await c.ev(`(() => { const el = document.querySelector('${SAISIE}'); return !el || (el.value ?? el.innerText ?? '').trim().length < 20; })()`)) return true; } return false; };
  let ok = false;
  for (const tenter of [cliquer, entree, cliquer]) { await pause(700); await tenter(); if (await parti()) { ok = true; break; } }
  if (!ok) throw new Error('message non envoyé');
  let rep = '', stable = 0;
  for (let i = 0; i < 120; i++) {
    await pause(1000);
    const e = await c.ev(`(() => { const a = document.querySelectorAll('${REPONSES}');
      return { nb: a.length, txt: a.length ? a[a.length - 1].innerText : '', stop: !!document.querySelector('[data-testid="stop-button"]'),
               dialogue: [...document.querySelectorAll('[role="dialog"]')].filter(d => d.offsetParent).map(d => d.innerText.slice(0, 80)).join(' | ') }; })()`);
    if (e.nb > avant && e.txt) { stable = e.txt === rep && !e.stop ? stable + 1 : 0; rep = e.txt; if (stable >= 3) return rep; }
    if (i === 60 && e.nb <= avant) throw new Error('pas de réponse. Dialogue : ' + e.dialogue);
  }
  if (rep) return rep;
  throw new Error('réponse incomplète');
}

// arguments : des fichiers .txt, ou des dossiers (leurs textes NN-*.txt, sous-dossiers compris, dans l'ordre)
const fichiers = [];
const parcourir = d => { for (const e of readdirSync(d, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
  const p = join(d, e.name);
  if (e.isDirectory()) parcourir(p); else if (/^\d+-.*\.txt$/.test(e.name) && !e.name.endsWith('.reponse.txt')) fichiers.push(p); } };
for (const a of process.argv.slice(2)) statSync(a).isDirectory() ? parcourir(a) : fichiers.push(a);

let c = await connecter();
for (const f of fichiers) {
  const sortie = f.replace(/\.txt$/, '.reponse.txt');
  if (existsSync(sortie) && readFileSync(sortie, 'utf8').trim()) continue;
  const texte = readFileSync(f, 'utf8');
  for (let essai = 1; essai <= 2; essai++) {
    try {
      const rep = await deviner(c, texte);
      writeFileSync(sortie, rep, 'utf8');
      console.log('■', f.split(/[\\/]/).slice(-2).join('/'), '→', rep.replace(/\s+/g, ' ').slice(0, 160));
      break;
    } catch (e) {
      console.log('⚠', f.split(/[\\/]/).slice(-2).join('/'), e.message, essai === 1 ? '→ onglet neuf, nouvel essai' : '→ abandonné');
      try { c.fermer(); } catch {}
      c = await connecter(true);
    }
  }
}
c.fermer(); process.exit(0);

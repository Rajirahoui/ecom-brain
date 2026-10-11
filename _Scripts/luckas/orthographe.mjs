// Deux filets : le correcteur de macOS (hors ligne, mot par mot) et LanguageTool (accords, grammaire).
// Seuls nos propres textes partent vers LanguageTool, jamais un message de client.
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';

const exec = promisify(execFile);
const SCRIPT = fileURLToPath(new URL('./orthographe-macos.js', import.meta.url));

// Un mot garde ses apostrophes internes (« quelqu’un », « aujourd’hui ») ; seule l'élision de tête tombe (« l’ », « jusqu’ »).
export function motsDe(texte) {
  const mots = String(texte).match(/\p{L}+(?:[’'-]\p{L}+)*/gu) ?? [];
  return [...new Set(mots.map(m => m.replace(/^(?:jusqu|lorsqu|puisqu|quoiqu|qu|[cdjlmnst])[’']/i, '')))];
}

export async function fautesMacOS(mots, listeBlanche = []) {
  const blanc = new Set(listeBlanche.map(m => m.toLowerCase()));
  const liste = [...new Set(mots)].filter(m => !blanc.has(m.toLowerCase()));
  const fautes = [];
  for (let i = 0; i < liste.length; i += 300) {
    const { stdout } = await exec('osascript', ['-l', 'JavaScript', SCRIPT, ...liste.slice(i, i + 300)]);
    fautes.push(...JSON.parse(stdout));
  }
  // Le correcteur de macOS signale parfois un mot juste (« cliquez », vu le 2026-10-11) : chaque mot signalé est
  // revérifié seul, et seule une faute confirmée compte.
  const confirmees = [];
  for (const mot of fautes) {
    const { stdout } = await exec('osascript', ['-l', 'JavaScript', SCRIPT, mot]);
    if (JSON.parse(stdout).length) confirmees.push(mot);
  }
  return confirmees;
}

// En français, LanguageTool range presque toute la grammaire en issueType « uncategorized » (CAT_GRAMMAIRE, MISC…) :
// on garde tout, sauf le style et la typographie, et sauf les règles listées comme fausses alertes connues.
const STYLE = /STYLE|TYPOGRAPH|REDUNDANCY/;
const garder = (m, ignorer) => m.rule?.issueType !== 'style' && !STYLE.test(m.rule?.category?.id ?? '') && !ignorer.includes(m.rule?.id);

export async function fautesLanguageTool(textes, { fetch: f = globalThis.fetch, ignorer = [] } = {}) {
  const resultats = [];
  let lot = [];
  let taille = 0;
  const lots = [];
  for (const t of textes) {
    if (taille + t.length > 15000 && lot.length) { lots.push(lot); lot = []; taille = 0; }
    lot.push(t);
    taille += t.length + 2;
  }
  if (lot.length) lots.push(lot);
  for (const l of lots) {
    const texte = l.join('\n\n');
    const debuts = [];
    let pos = 0;
    for (const t of l) { debuts.push(pos); pos += t.length + 2; }
    const rep = await f('https://api.languagetool.org/v2/check', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({ text: texte, language: 'fr' }).toString()
    });
    if (!rep.ok) throw new Error(`LanguageTool : HTTP ${rep.status}`);
    const { matches } = await rep.json();
    for (const m of matches) {
      if (!garder(m, ignorer)) continue;
      let k = debuts.length - 1;
      while (k > 0 && debuts[k] > m.offset) k--;
      resultats.push({ texte: l[k], message: m.message, extrait: texte.slice(m.offset, m.offset + m.length) });
    }
    if (lots.length > 1) await new Promise(r => setTimeout(r, 3500));
  }
  return resultats;
}

// Seconde passe sur la collecte Reddit : lire les commentaires des fils qui
// parlent VRAIMENT de transporter un chat.
//
// POURQUOI CE SCRIPT EXISTE — leçon du 11-09-2026. La première passe choisissait
// les fils à lire par NOMBRE DE COMMENTAIRES. Résultat : 120 fils lus dont
// « 650k€ à placer » et « Os retrouvés dans le jardin ». Le volume n'est pas la
// pertinence. On sélectionne désormais sur le TITRE, et le titre seul.
//
// LANCER : node _Scripts/reddit_relire.mjs <dossier raw> [max]
//   ex. node _Scripts/reddit_relire.mjs raw/reddit-transport-chat-2026-09-11 80
//
// Reprend `fils.json` produit par reddit_collecte.mjs, complète les fils
// manquants, réécrit `fils.md` trié par pertinence. Chrome robot, port 9444.

import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import { readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const DOSSIER = process.argv[2];
const MAX = Number(process.argv[3] ?? 80);
if (!DOSSIER) {
  console.error('usage: node _Scripts/reddit_relire.mjs <dossier raw> [max]');
  process.exit(1);
}

const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
const pause = () => dormir(3000 + Math.random() * 3000);

// Le chat, en mot entier — « ChatGPT » n'est pas un chat. FR et EN.
const CHAT = /(?<!\w)(chats?|chatons?|chatte|f[ée]lin[es]?|matou|minou|cats?|kitten|kitty|feline|maine ?coon)(?!\w)/i;

// Deux vocabulaires, selon le corpus qu'on relit.
// `--vie` : la vie quotidienne (ce dont le compte parle 9 fois sur 10).
// défaut  : le transport. « en train de » est une locution, pas un train.
const TRANSPORT = /transport|caisse|panier|cage|sac|v[ée]to(?!\w)|v[ée]t[ée]rinaire|voiture|avion|cabine|soute|d[ée]m[ée]nag|vacances|voyage|trajet|stress|(?<!en )train(?! de )|carrier|backpack|vet(?!\w)|car ride|in the car|flight|flying|fly|airline|move?ing|road ?trip|travel|crate|harness/i;
const VIE = /r[ée]veill?|nuit|matin|\d ?h du mat|zoomies|miaul|gamelle|croquette|manger|nourriture|r[ée]clame|faim|brosse?r?|poils?|n[oœ]uds|toilettage|dort|dormir|lit(?!i[eè]re)|canap[ée]|couette|oreiller|griffe|gratte|renverse|fait tomber|b[eê]tise|suit partout|ronron|c[aâ]lin|confiance|liti[eè]re|pipi|vomi|maigre|gros|canicule|chaleur|froid|hiver|[ée]t[ée]|carton|clavier|bizarre|habitude|dr[oô]le|wakes? me|night|morning|zoomie|food|feed|hungry|beg|brush|fur|shed|matted|sleeps?|bed|couch|chair|knocks?|scratch|destroy|follows? me|purr|slow blink|litter ?box|throw(s|ing)? up|vomit|overweight|hot|heat|cold|winter|summer|box|keyboard|weird|funny/i;
const MOMENT = process.argv.includes('--vie') ? VIE : TRANSPORT;
const HORS_SUJET = /chatgpt|chatbot|copycat/i;

const pertinent = (f) => CHAT.test(f.titre) && MOMENT.test(f.titre) && !HORS_SUJET.test(f.titre);

const chemin = join(process.cwd(), DOSSIER);
const base = JSON.parse(await readFile(join(chemin, 'fils.json'), 'utf8'));
const retenus = base.fils.filter(pertinent);
const aLire = retenus.filter((f) => !f.fil?.length && f.commentaires >= 2)
  .sort((a, b) => b.commentaires - a.commentaires).slice(0, MAX);

console.log(`${base.fils.length} fils collectés · ${retenus.length} pertinents · ${aLire.length} à lire`);

const nav = await chromium.connectOverCDP('http://127.0.0.1:9444');
const page = await nav.contexts()[0].newPage();
await page.goto('https://www.reddit.com/', { waitUntil: 'domcontentloaded' });
await page.waitForTimeout(2500);

const json = (url) => page.evaluate(async (u) => {
  try {
    const r = await fetch(u, { credentials: 'include' });
    if (!r.ok) return { erreur: r.status };
    return await r.json();
  } catch (e) { return { erreur: String(e).slice(0, 120) }; }
}, url);

function aplatir(noeuds, sortie = []) {
  for (const n of noeuds ?? []) {
    const d = n?.data;
    if (!d || n.kind !== 't1') continue;
    if (d.body && d.body !== '[deleted]' && d.body !== '[removed]') {
      sortie.push({ auteur: d.author, score: d.score, texte: d.body, date: new Date(d.created_utc * 1000).toISOString().slice(0, 10) });
    }
    if (d.replies?.data?.children) aplatir(d.replies.data.children, sortie);
  }
  return sortie;
}

for (const [i, f] of aLire.entries()) {
  await pause();
  const j = await json(`https://www.reddit.com/r/${f.sub}/comments/${f.id}.json?limit=300&sort=top`);
  if (j?.erreur) { console.log(`  ${i + 1}/${aLire.length} ${f.id} — erreur ${j.erreur}`); continue; }
  f.fil = aplatir(j?.[1]?.data?.children ?? []);
  console.log(`  ${i + 1}/${aLire.length} r/${f.sub} — ${f.fil.length} comm — ${f.titre.slice(0, 62)}`);
}

await writeFile(join(chemin, 'fils.json'), JSON.stringify(base, null, 2));

// `fils.md` ne garde QUE les fils pertinents : c'est le fichier qu'on relit à la main.
const avecFil = retenus.filter((f) => f.fil?.length).sort((a, b) => b.fil.length - a.fil.length);
const md = [
  `# Reddit FR — transporter son chat, collecte du ${base.collecte}`,
  '',
  '> Source brute, immuable. Verbatims de propriétaires de chat, matière à publications.',
  `> ${base.fils.length} fils ramenés par la recherche, ${retenus.length} retenus sur le titre, ${avecFil.length} lus en entier, ${avecFil.reduce((s, f) => s + f.fil.length, 0)} commentaires.`,
  '> Sélection : le titre doit nommer un chat ET un moment de transport. Le nombre de commentaires ne sélectionne rien.',
  '',
  ...avecFil.map((f) => [
    `## r/${f.sub} — ${f.titre}`,
    '',
    `${f.date} · ${f.score} points · ${f.commentaires} commentaires · ${f.url}`,
    '',
    f.texte ? `${f.texte.trim()}\n` : '',
    ...f.fil.slice(0, 60).map((c) => `- **${c.score}** — ${c.texte.replace(/\n+/g, ' ').trim()}`),
    '',
  ].join('\n')),
].join('\n');
await writeFile(join(chemin, 'fils.md'), md);

console.log(`\n${avecFil.length} fils pertinents, ${avecFil.reduce((s, f) => s + f.fil.length, 0)} commentaires → ${chemin}/fils.md`);
await page.close();
await nav.close();

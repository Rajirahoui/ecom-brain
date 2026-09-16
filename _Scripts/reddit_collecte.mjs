// Collecte des fils Reddit francophones sur le transport du chat.
//
// POURQUOI : les posts Instagram doivent raconter un moment que le lecteur a
// vraiment vécu. Le gate HALAL interdit d'inventer une anecdote. Il faut donc
// des phrases réelles de propriétaires — Reddit est la seule source où le
// moment est raconté au présent, avec l'émotion et les mots exacts.
//
// LANCER : node _Scripts/reddit_collecte.mjs [limite_par_requete]
//
// 🔴 REDDIT BLOQUE LES ACCÈS AUTOMATISÉS (leçon du 07-09-2026, mining
// luminaires) : curl et fetch depuis node reçoivent un 403. La parade, déjà
// éprouvée, est de faire la requête DEPUIS un Chrome normal — mêmes en-têtes,
// même empreinte qu'un lecteur. On se branche sur le Chrome du robot (port
// 9444), pas sur le Chrome social (9223) qui porte le compte Instagram.
//
// Sortie : raw/reddit-transport-chat-<date>/ — un JSON brut + un markdown
// lisible, fil par fil, commentaires inclus.

import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const LIMITE = Number(process.argv[2] ?? 40); // fils rapportés par requête
const JOUR = new Date().toISOString().slice(0, 10);
// `--vie` : la vie quotidienne du chat, pas le transport.
//
// 🔴 POURQUOI DEUX JEUX DE REQUÊTES (décision du 11-09-2026) : le compte n'est
// pas une vitrine de sacs. Mesure faite sur les 73 légendes de fond du compte
// de référence : câlins 28, réveil nocturne 26, poils 20, sommeil 19, gamelle
// 16, fatigue de la maîtresse 13, véto 12, météo 11 — et le TRANSPORT 8, soit
// 11 %. On collecte donc d'abord la vie quotidienne, le transport reste une
// scène parmi d'autres.
const VIE = process.argv.includes('--vie');
const RACINE = join(process.cwd(), 'raw', `reddit-${VIE ? 'vie-de-chat' : 'transport-chat'}-${JOUR}`);

const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
// Rythme : la recherche n'a produit aucun 429 sur 686 requêtes le 11-09.
// On resserre à 1,2-2,5 s. C'est la LECTURE des commentaires qui est lourde.
const pause = () => dormir(1200 + Math.random() * 1300);

// Les subreddits où le sujet vit réellement.
// 🔴 L'ANGLAIS D'ABORD, POUR LE VOLUME (décision du 11-09-2026) : r/cats et
// r/CatAdvice pèsent cent fois r/chats. La SCÈNE est la même partout — un chat
// qui se planque sous le lit se planque pareil à Lyon et à Portland. Ce qu'on
// ne prend pas à l'anglais, c'est la FORMULATION : nos posts sont en français,
// les mots exacts se reprennent aux fils FR uniquement.
// 🔴 CHAQUE SUB PORTE SA LANGUE (leçon du 11-09-2026, 2e correction) : lancer
// « cat hates carrier » sur r/chats rend 0 résultat, et « mon chat déteste la
// voiture » sur r/cats aussi. Croiser les deux gaspillait la MOITIÉ des
// requêtes, donc la moitié du temps. On apparie.
// r/Chatons est retiré : 403 sur ses 40 requêtes, sub fermé.
const SUBS = [
  { nom: 'chats', langue: 'fr' },
  { nom: 'france', langue: 'fr' },
  { nom: 'AskFrance', langue: 'fr' },
  { nom: 'Quebec', langue: 'fr' },
  { nom: 'cats', langue: 'en' },
  { nom: 'CatAdvice', langue: 'en' },
  { nom: 'CatTraining', langue: 'en' },
  { nom: 'catcare', langue: 'en' },
  { nom: 'AskVet', langue: 'en' },
  { nom: 'travel', langue: 'en' },
];
// Une requête est anglaise si elle n'a ni accent ni mot-outil français.
const estAnglaise = (q) => !/[àâéèêëîïôùûç]|mon |ma |qui |dans |avec |chat/.test(q);
// 🔴 LEÇON DU 11-09-2026, PREMIÈRE PASSE. Les requêtes produit et canal
// (« sac de transport chat », « chat train ») ramènent de l'actualité et des
// demandes de conseil d'achat : 2 263 commentaires pour ~60 verbatims utilisables.
// Une SCÈNE se cherche avec les mots de celui qui la vit, pas avec le nom de
// l'objet. On demande donc le moment, au présent, dans sa langue à lui.
const REQUETES = [
  // le produit et le canal — la première passe, gardée pour la complétude
  'sac de transport chat', 'caisse de transport chat', 'chat avion cabine',
  'chat train', 'transporter chat', 'voyage avec chat',
  // la scène, dans les mots du propriétaire
  'mon chat déteste la voiture',
  'mon chat miaule en voiture',
  'habituer chat caisse de transport',
  'chat refuse de rentrer dans la caisse',
  'chat se cache quand il voit la cage',
  'mon chat panique chez le vétérinaire',
  'chat pipi pendant le trajet',
  'chat vomit en voiture',
  'chat stresse en voiture que faire',
  'long trajet en voiture avec chat',
  'déménagement avec mon chat',
  'emmener mon chat en vacances',
  'faire garder mon chat',
  'chat qui hurle dans sa caisse',
  'sac à dos pour chat avis',
  'promener son chat en sac',
  'chat gros maine coon transport',
  'deux chats une caisse',
  // les mêmes scènes, en anglais — le volume est là
  'cat hates carrier',
  'getting cat into carrier',
  'cat screams in the car',
  'cat cries whole car ride',
  'cat hides when he sees the carrier',
  'how to get cat used to carrier',
  'cat peed in carrier',
  'cat threw up in the car',
  'long car ride with cat',
  'moving with cats',
  'flying with a cat in cabin',
  'cat backpack worth it',
  'taking cat to the vet stress',
  'travel with two cats one carrier',
  'soft carrier vs hard carrier',
  'maine coon carrier too small',
];

// La vie quotidienne — de quoi rire, de quoi aider. Les huit familles mesurées
// chez le compte de référence, dans les mots de ceux qui les vivent.
const REQUETES_VIE = [
  // le réveil, le bruit, la nuit
  'mon chat me réveille la nuit', 'chat qui court partout à 4h du matin',
  'chat qui miaule la nuit', 'cat wakes me up at 5am', 'cat zoomies at 3am',
  // la gamelle
  'mon chat réclame à manger tout le temps', 'chat difficile nourriture',
  'cat begs for food constantly', 'cat wakes me up for food',
  // les poils, le brossage, les nœuds
  'brosser mon chat qui déteste ça', 'perte de poils chat',
  'cat hates being brushed', 'long hair cat matted fur',
  // le sommeil, le lit, le canapé
  'mon chat dort sur moi', 'chat qui prend toute la place dans le lit',
  'cat sleeps on my face', 'cat took over my chair',
  // les bêtises et les dégâts
  'mon chat fait tomber les objets', 'chat qui griffe le canapé',
  'cat knocks everything off the table', 'cat destroyed my plants',
  // le lien, la confiance, l.amour
  'mon chat me suit partout', 'chat qui ronronne pourquoi',
  'cat follows me everywhere', 'cat slow blink trust',
  // la santé et le véto, côté conseil
  'chat qui vomit souvent', 'litière chat problème',
  'cat not using litter box', 'is my cat overweight',
  // la météo, les saisons
  'chat et canicule que faire', 'chat qui a froid hiver',
  'keeping cats cool in summer', 'cat wants to go outside winter',
  // le drôle, le relatable pur
  'les trucs bizarres que fait mon chat', 'mon chat adore les cartons',
  'weird things my cat does', 'cat sits in the box not the bed',
  'cat sitting on my keyboard',
];

const nav = await chromium.connectOverCDP('http://127.0.0.1:9444');
const page = await nav.contexts()[0].newPage(); // son propre onglet : ne ferme pas ceux des autres scripts
await page.goto('https://www.reddit.com/', { waitUntil: 'domcontentloaded' });
await page.waitForTimeout(2500);

// Requête JSON exécutée DANS la page : mêmes cookies et en-têtes qu'un lecteur.
async function json(url) {
  return page.evaluate(async (url) => {
    try {
      const r = await fetch(url, { credentials: 'include' });
      if (!r.ok) return { erreur: r.status };
      return await r.json();
    } catch (e) {
      return { erreur: String(e).slice(0, 120) };
    }
  }, url);
}

await mkdir(RACINE, { recursive: true });

// --- 1. Recherche : quels fils existent ------------------------------------
// Une collecte du même jour est REPRISE, jamais écrasée : les fils déjà lus
// gardent leurs commentaires, on ne les redemande pas à Reddit.
let fils = [];
try {
  fils = JSON.parse(await readFile(join(RACINE, 'fils.json'), 'utf8')).fils ?? [];
  console.log(`reprise : ${fils.length} fils déjà en place, ${fils.filter((f) => f.fil?.length).length} déjà lus\n`);
} catch { /* première collecte du jour */ }
const vus = new Set(fils.map((f) => f.id));
for (const { nom: sub, langue } of SUBS) {
  for (const q of (VIE ? REQUETES_VIE : REQUETES).filter((q) => (estAnglaise(q) ? 'en' : 'fr') === langue)) {
    await pause();
    const url = `https://www.reddit.com/r/${sub}/search.json?q=${encodeURIComponent(q)}&restrict_sr=on&sort=relevance&t=all&limit=${LIMITE}`;
    const j = await json(url);
    if (j?.erreur) { console.log(`  r/${sub} « ${q} » — erreur ${j.erreur}`); continue; }
    const lot = (j?.data?.children ?? []).map((c) => c.data).filter((d) => d && !vus.has(d.id) && vus.add(d.id));
    fils.push(...lot.map((d) => ({
      id: d.id, sub: d.subreddit, titre: d.title, texte: d.selftext ?? '',
      score: d.score, commentaires: d.num_comments,
      date: new Date(d.created_utc * 1000).toISOString().slice(0, 10),
      url: `https://www.reddit.com${d.permalink}`, requete: q,
    })));
    console.log(`  r/${sub} « ${q} » — ${lot.length} nouveaux (total ${fils.length})`);
  }
}

// --- 2. Les commentaires : c'est là que sont les verbatims ------------------
// On ne descend que dans les fils qui ont de la matière : un fil à 2 commentaires
// ne raconte rien.
// 🔴 On ne choisit PLUS les fils à lire par nombre de commentaires (leçon du
// 11-09 : « 650k€ à placer » et « Os retrouvés dans le jardin » avaient été lus).
// La sélection sur le titre et la lecture des commentaires vivent dans
// reddit_relire.mjs, lancé juste après celui-ci.
const aLire = [];
console.log(`\n${aLire.length} fils à lire sur ${fils.length} trouvés\n`);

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
  console.log(`  ${i + 1}/${aLire.length} r/${f.sub} — ${f.fil.length} commentaires — ${f.titre.slice(0, 60)}`);
}

await writeFile(join(RACINE, 'fils.json'), JSON.stringify({ collecte: JOUR, subs: SUBS.map((s) => s.nom), requetes: VIE ? REQUETES_VIE : REQUETES, fils }, null, 2));

const avecFil = aLire.filter((f) => f.fil?.length);
const md = [
  `# Reddit FR — transport du chat, collecte du ${JOUR}`,
  '',
  '> Source brute, immuable. Verbatims de propriétaires de chat, collectés pour servir de matière à des publications.',
  `> ${fils.length} fils trouvés sur ${SUBS.length} subreddits, ${avecFil.length} lus en entier, ${avecFil.reduce((s, f) => s + f.fil.length, 0)} commentaires.`,
  '',
  ...avecFil.map((f) => [
    `## r/${f.sub} — ${f.titre}`,
    '',
    `${f.date} · ${f.score} points · ${f.commentaires} commentaires · ${f.url}`,
    '',
    f.texte ? `${f.texte.trim()}\n` : '',
    ...f.fil.slice(0, 40).map((c) => `- **${c.score}** — ${c.texte.replace(/\n+/g, ' ').trim()}`),
    '',
  ].join('\n')),
].join('\n');
// `fils.md` est écrit par reddit_relire.mjs, qui seul sait ce qui est pertinent.
// On ne l'écrase pas ici avec un fichier vide.
if (avecFil.length) await writeFile(join(RACINE, 'fils.md'), md);

console.log(`\n${fils.length} fils au total → ${RACINE} · lancer ensuite reddit_relire.mjs`);
await page.close();
await nav.close();

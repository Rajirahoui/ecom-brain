// Collecte le contenu public d'UN compte Instagram : légendes, scènes, images.
//
// POURQUOI : servir de banque d'exemples pour écrire et illustrer nos propres
// publications (tournure des textes, scènes dessinées, composition). Lecture
// seule — aucun like, aucun abonnement, aucun commentaire n'est émis.
//
// LANCER : node _Scripts/ig_collecte_compte.mjs <pseudo> [nombre]
//
// Se branche sur le Chrome social déjà ouvert (port 9223, profil
// pw-influence-profile, compte le_sac_chat connecté) — même geste que les
// scripts de prospection du vault Obsidian Google. Chrome doit avoir été lancé
// normalement, jamais par Playwright : un Chrome lancé par Playwright n'obtient
// pas l'accès au trousseau macOS et se croit déconnecté.
//
// 🔴 PAS D'API INTERNE ICI. Le 2026-09-11, /api/v1/users/web_profile_info a
// répondu 429 alors que la navigation normale passait. On lit donc les pages
// comme un lecteur : plus lent, mais c'est ce qui reste disponible quand le
// compte est déjà limité par ailleurs.

import { chromium } from '/Users/redle/.claude/mcp-servers/playwright-google/node_modules/playwright/index.mjs';
import { mkdir, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const PSEUDO = process.argv[2];
const COMBIEN = Number(process.argv[3] ?? 100);
if (!PSEUDO) {
  console.error('usage: node _Scripts/ig_collecte_compte.mjs <pseudo> [nombre]');
  process.exit(1);
}

const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
const pause = () => dormir(6000 + Math.random() * 6000); // 6-12 s entre deux publications

const JOUR = new Date().toISOString().slice(0, 10);
const RACINE = join(process.cwd(), 'raw', `instagram-${PSEUDO}-${JOUR}`);
const IMAGES = join(RACINE, 'images');

// Repérage de la légende dans le texte de la page.
//
// 🔴 LEÇON DU 11-09-2026 : le premier parseur s'ancrait sur la ligne « • » qui
// précède l'horodatage — présente sur les publications modifiées, absente des
// autres. Résultat : 11 légendes lues sur 80. L'ancre fiable est l'HORODATAGE
// RELATIF lui-même (« 10 sem », « 2 j », « 27 min »), toujours présent, toujours
// juste avant le texte.
const HORODATAGE = /^(\d+\s?(min|h|j|sem|ans?)|hier|aujourd’hui)$/i;
// Fins de légende : la première de ces lignes ferme le texte.
const FIN = /^(Voir la traduction|Afficher la traduction|Pour vous|Ajouter un commentaire|Voir les? \d|\d[\d\s  ,.]* (j’aime|j'aime|commentaires?|vues)|Plus de publications|Suivre)$/i;

const nav = await chromium.connectOverCDP('http://127.0.0.1:9223');
const contexte = nav.contexts()[0];
const page = await contexte.newPage(); // chacun son onglet : deux scripts en parallèle ne se ferment pas mutuellement

// --- 1. La grille : on descend jusqu'à tenir assez de liens ------------------
await page.goto(`https://www.instagram.com/${PSEUDO}/`, { waitUntil: 'domcontentloaded' });
await page.waitForTimeout(6000);

const entete = await page.evaluate(() => document.body.innerText.slice(0, 600));
console.log(`--- ${PSEUDO} ---\n${entete.split('\n').slice(0, 8).join(' · ')}\n`);

const liens = new Set();
let stagnation = 0;
while (liens.size < COMBIEN && stagnation < 4) {
  const avant = liens.size;
  for (const h of await page.evaluate(() =>
    [...document.querySelectorAll('a[href*="/p/"], a[href*="/reel/"]')].map((a) => a.getAttribute('href')),
  )) liens.add(h);
  stagnation = liens.size === avant ? stagnation + 1 : 0;
  console.log(`  grille : ${liens.size} liens`);
  await page.evaluate(() => window.scrollBy(0, window.innerHeight * 2));
  await dormir(2500 + Math.random() * 2000);
}

const aVisiter = [...liens].slice(0, COMBIEN);
await mkdir(IMAGES, { recursive: true });

// --- 2. Chaque publication, lue comme un lecteur -----------------------------
const posts = [];
for (const [i, href] of aVisiter.entries()) {
  await pause();
  try {
    await page.goto(`https://www.instagram.com${href}`, { waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(4500);
    const d = await page.evaluate(([FIN_SRC, HORO_SRC]) => {
      const FIN = new RegExp(FIN_SRC, 'i');
      const HORODATAGE = new RegExp(HORO_SRC, 'i');
      const lignes = document.body.innerText.split('\n').map((l) => l.trim());
      // La légende suit l'horodatage relatif de la publication.
      const sep = lignes.findIndex((l) => HORODATAGE.test(l));
      let legende = '';
      if (sep > -1) {
        const corps = [];
        for (const l of lignes.slice(sep + 1)) {
          if (FIN.test(l)) break;
          corps.push(l);
        }
        legende = corps.join('\n').replace(/\n{3,}/g, '\n\n').trim();
      }
      const images = [...document.querySelectorAll('article img, main img')]
        .filter((n) => n.src.includes('scontent') && n.naturalWidth > 300)
        .map((n) => ({ src: n.src, alt: (n.alt || '').slice(0, 400) }));
      const compteurs = lignes.filter((l) => /j’aime|j'aime|commentaire|vues/i.test(l)).slice(0, 4);
      return {
        date: document.querySelector('time')?.getAttribute('datetime') ?? null,
        legende,
        images,
        compteurs,
      };
    }, [FIN.source, HORODATAGE.source]);

    const code = href.match(/\/(p|reel)\/([^/]+)/)?.[2] ?? String(i);
    posts.push({ code, url: `https://www.instagram.com${href}`, reel: href.includes('/reel/'), ...d });
    console.log(`  ${i + 1}/${aVisiter.length} ${code} — ${d.legende.length} c · ${d.images.length} img`);
  } catch (e) {
    console.log(`  ${i + 1}/${aVisiter.length} ${href} — échec : ${String(e).slice(0, 80)}`);
  }
}

// --- 3. Les images : URLs signées du CDN, hors quota Instagram ---------------
// `--sans-images` : deuxième passe sur les seules légendes, sans retélécharger.
let n = 0;
for (const p of process.argv.includes('--sans-images') ? [] : posts) {
  for (const [k, img] of p.images.entries()) {
    try {
      const r = await fetch(img.src);
      if (!r.ok) continue;
      await writeFile(join(IMAGES, `${(p.date ?? '').slice(0, 10)}-${p.code}-${k + 1}.jpg`), Buffer.from(await r.arrayBuffer()));
      n++;
    } catch { /* une image manquante n'arrête pas la collecte */ }
    await dormir(400 + Math.random() * 600);
  }
}

await writeFile(join(RACINE, 'publications.json'), JSON.stringify({ pseudo: PSEUDO, collecte: JOUR, entete, posts }, null, 2));

const md = [
  `# Instagram @${PSEUDO} — collecte du ${JOUR}`,
  '',
  '> Contenu public, lu en lecture seule pour servir de banque d\'exemples (tournure, scènes, composition).',
  `> ${posts.length} publications collectées, ${n} images enregistrées dans \`images/\`.`,
  '',
  ...posts.map((p) => [
    `## ${(p.date ?? '?').slice(0, 10)} — ${p.code}${p.reel ? ' (reel)' : ''}`,
    '',
    `${p.compteurs.join(' · ') || 'compteurs non lus'} · ${p.images.length} image(s) · ${p.url}`,
    '',
    ...(p.images.filter((i) => i.alt).map((i) => `> alt : ${i.alt}`)),
    '',
    p.legende || '(légende non lue)',
    '',
  ].join('\n')),
].join('\n');
await writeFile(join(RACINE, 'legendes.md'), md);

console.log(`\n${posts.length} publications, ${n} images → ${RACINE}`);
await page.close();
await nav.close();

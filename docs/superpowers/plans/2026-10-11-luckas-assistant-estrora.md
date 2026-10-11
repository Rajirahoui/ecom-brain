# Luckas, assistant de chat Estrora : plan de construction

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Un chat sur estrora.com où Luckas répond tout de suite, en français naturel et sans faute, à partir d'une base de réponses vérifiées, sans serveur, sans IA payante et sans cookie.

**Architecture:** Un moteur JavaScript pur (`_Scripts/luckas/`) comprend la question : normalisation, familles de mots, correction des fautes, similarité TF-IDF, repérage du produit, contexte sur deux tours. Une base Markdown éditable par Raji (`Niches/luminaires/luckas/base/`) est compilée en JSON, avec contrôle des règles de texte et de l'orthographe. Une interface (snippet Liquid + bundle `luckas.js`) charge moteur et base au premier clic, et simule un rythme de frappe humain.

**Tech Stack:** Node 24 (`node --test`, ES modules), esbuild 0.24.0 (bundle navigateur), osascript JXA + `NSSpellChecker` (orthographe hors ligne), API publique LanguageTool (grammaire), Liquid Shopify (thème Horizon d'Estrora), Playwright (banc d'interface hors ligne), Python 3 (lecture Admin API).

**Spec:** `docs/superpowers/specs/2026-10-11-luckas-assistant-estrora-design.md`

## Global Constraints

- Coût de fonctionnement : 0 €. Aucun appel réseau depuis le navigateur du visiteur, sauf les deux fichiers du thème (`luckas.js`, `luckas-base.json`).
- Aucun cookie, aucun `localStorage`. Historique de conversation en `sessionStorage` seulement.
- Luckas ne se dit jamais humain et ne s'invente aucune vie. En-tête : « Luckas », puis « assistant virtuel » en petit dessous. À « tu es un robot ? » : réponse vraie.
- Aucun menu, aucun choix cliquable, aucune suggestion de questions. Seul lien cliquable dans une réponse : l'adresse mail.
- Mail de repli : `contact@estrora.com`, avec la phrase « nous vous répondons sous 24 h ouvrées ».
- Textes client : aucun « — » ni « – », aucune tournure « pas X, c'est Y », aucun « fournisseur », « AliExpress », « Temu », « dropshipping », « grossiste », aucune formule de centre d'appel (« N'hésitez pas », « Je reste à votre disposition »), aucun émoji, pas de « !! ». Apostrophe typographique « ’ », espace fine insécable avant « ? ! ; », insécable avant « : ».
- Dans les gabarits produit, jamais de pronom « il » ou « elle » pour le produit (le genre varie) : répéter `{designation}`.
- Rythme : délai = (1,5 à 2,5 s) + 20 ms par caractère, variation ±15 %, plafond 9 s. Au-delà de deux phrases, deux messages ; le second avec 60 % du délai.
- Chiffres : uniquement ceux des sources (fiches en ligne, `products.*.mjs`, pages légales). Une donnée absente part sur la réponse « sinon », jamais au jugé.
- Un seul style de bouton plein sur le store : celui de `.estrora-buy__cta`. Angles vifs, filets fins, aucune carte arrondie.
- Luckas n'existe que sur les fiches produit. Le produit de la page est toujours le contexte par défaut : le client n'a pas à le nommer.
- Écriture du thème : seulement après « je t'autorise » de Raji dans la conversation, d'abord sur une copie du thème.

## Review Focus

- Un visiteur écrit une phrase longue avec politesse, nom de produit et question (« Bonjour, je voudrais savoir si l'ampoule est fournie avec la Colonne svp ») : Luckas doit répondre à la question sur le bon produit, précédé de « Bonjour ! ». Test : moteur, Task 5.
- Un visiteur écrit pendant que Luckas « tape » : les messages ne doivent ni se croiser ni se perdre, chaque question reçoit sa réponse dans l'ordre. Test : interface, Task 11.
- Le prix d'un produit est 0 € dans Shopify : Luckas ne doit jamais annoncer « 0,00 € ». Test : snippet, Task 11 (le prix n'est transmis que s'il est positif).
- Une valeur produit contient un mot inconnu du correcteur (« E27 », « Estrora ») : la compilation ne doit pas bloquer à tort. Test : liste blanche, Task 7.
- Le bandeau cookies et la barre d'achat collante sont visibles sur mobile : l'onglet ne doit couvrir ni l'un ni l'autre. Test : interface, Task 11.

---

## Carte des fichiers

| Fichier | Rôle |
|---|---|
| `_Scripts/luckas/package.json` | Module ES, script de test, esbuild en dépendance de dev |
| `_Scripts/luckas/normaliser.mjs` | `jetons(texte)`, `racine(mot)`, `sansAccents(s)` |
| `_Scripts/luckas/distance.mjs` | `distance(a, b, max)`, `tolerance(longueur)` |
| `_Scripts/luckas/vocabulaire.mjs` | `creerVocabulaire({ familles, mots })` : familles de mots et correction des fautes |
| `_Scripts/luckas/index.mjs` | `creerIndex(docs)` : similarité TF-IDF cosinus |
| `_Scripts/luckas/produits.mjs` | `creerDetecteur(produits)` : repérage d'un produit cité |
| `_Scripts/luckas/gabarit.mjs` | `remplir(modele, valeurs)` |
| `_Scripts/luckas/moteur.mjs` | `creerLuckas(base, options)` : décision et contexte |
| `_Scripts/luckas/rythme.mjs` | `delaiFrappe(texte, alea)`, `decouper(texte)` |
| `_Scripts/luckas/typographie.mjs` | `typographier(texte)` |
| `_Scripts/luckas/lint.mjs` | `motifsInterdits(texte)` |
| `_Scripts/luckas/base.mjs` | `lireBase(texte, fichier)` : lecture du Markdown |
| `_Scripts/luckas/assembler.mjs` | `assembler({ fichiers, produits, config })`, `textesAVerifier(base)` |
| `_Scripts/luckas/orthographe.mjs` + `orthographe-macos.js` | `motsDe`, `fautesMacOS`, `fautesLanguageTool` |
| `_Scripts/luckas/compiler.mjs` | Ligne de commande : base Markdown → `luckas-base.json` |
| `_Scripts/luckas/banc.mjs` | Ligne de commande : taux de bonnes réponses sur le banc |
| `_Scripts/luckas/widget/ui.mjs` + `entree.mjs` + `construire.mjs` | Interface navigateur et son bundle |
| `Niches/luminaires/luckas/config.json` | Mail, seuils, liste blanche, chemin de sortie |
| `Niches/luminaires/luckas/extraire_produits.py` | Lecture des produits en ligne (Admin API, lecture seule) |
| `Niches/luminaires/luckas/produits.json` | Faits par produit, en voix client |
| `Niches/luminaires/luckas/base/*.md` | Les intentions, formulations et réponses |
| `Niches/luminaires/luckas/banc/questions.md` | Questions de test écrites à part |
| `Niches/luminaires/luckas/questions-sans-source.md` | Questions fréquentes sans réponse sourcée, à faire remplir par Raji |
| `Niches/luminaires/luckas/README.md` | Mode d'emploi pour Raji |
| `Niches/luminaires/theme/snippets/estrora-luckas.liquid` | Onglet, fenêtre, styles, chargeur |
| `Niches/luminaires/theme/assets/luckas.js` / `luckas-base.json` | Produits par la construction |
| `Niches/luminaires/build-theme/test_luckas.mjs` | Banc Playwright hors ligne |

Lancer tous les tests du moteur : `node --test "_Scripts/luckas/*.test.mjs"` depuis la racine du vault.

---

### Task 1: Socle et normalisation

**Files:**
- Create: `_Scripts/luckas/package.json`
- Create: `_Scripts/luckas/normaliser.mjs`
- Test: `_Scripts/luckas/normaliser.test.mjs`
- Modify: `.gitignore` (ajouter une ligne)

**Interfaces:**
- Produces: `jetons(texte: string): string[]` (mots sans accents, minuscules, langage SMS déplié, mots vides retirés, mots d'une lettre retirés sauf chiffres) ; `racine(mot: string): string` ; `sansAccents(s: string): string`.

- [ ] **Step 1: Créer le socle**

`_Scripts/luckas/package.json` :

```json
{
  "name": "luckas",
  "private": true,
  "type": "module",
  "scripts": { "test": "node --test \"*.test.mjs\"" },
  "devDependencies": { "esbuild": "0.24.0" }
}
```

Ajouter à la fin de `.gitignore` :

```
_Scripts/luckas/node_modules/
```

Run: `cd "_Scripts/luckas" && npm install` → crée `node_modules/esbuild`.

- [ ] **Step 2: Écrire le test qui échoue**

`_Scripts/luckas/normaliser.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { jetons, racine, sansAccents } from './normaliser.mjs';

test('retire accents, majuscules, ponctuation et mots vides', () => {
  assert.deepEqual(jetons('Quel est le DÉLAI de livraison ?'), ['delai', 'livraison']);
});

test('déplie le langage SMS', () => {
  assert.deepEqual(jetons('c koi le delai de livraison stp'), ['delai', 'livraison']);
  assert.deepEqual(jetons('ya un pb avec ma cmd'), ['probleme', 'commande']);
});

test('garde les nombres et les culots', () => {
  assert.deepEqual(jetons('ampoule E27 de 60 W'), ['ampoule', 'e27', '60']);
});

test('gère les apostrophes droites et typographiques', () => {
  assert.deepEqual(jetons('L’ampoule n’est pas fournie'), ['ampoule', 'pas', 'fournie']);
  assert.deepEqual(jetons("L'ampoule n'est pas fournie"), ['ampoule', 'pas', 'fournie']);
});

test('œ et texte vide', () => {
  assert.deepEqual(jetons('Œuvre'), ['oeuvre']);
  assert.deepEqual(jetons('  ?! '), []);
});

test('racine regroupe singulier, pluriel, féminin et dérivés', () => {
  assert.equal(racine('ampoules'), racine('ampoule'));
  assert.equal(racine('incluse'), racine('inclus'));
  assert.equal(racine('commandes'), racine('commander'));
  assert.equal(racine('remboursement'), racine('rembourse'));
  assert.equal(racine('couleurs'), racine('couleur'));
  assert.equal(racine('hauteur'), racine('haute'));
});

test('racine ne touche ni aux mots courts ni aux nombres', () => {
  assert.equal(racine('cm'), 'cm');
  assert.equal(racine('e27'), 'e27');
  assert.equal(racine('2700'), '2700');
});

test('sansAccents', () => assert.equal(sansAccents('électricité'), 'electricite'));
```

- [ ] **Step 3: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/normaliser.test.mjs"`
Expected: FAIL, `Cannot find module` sur `normaliser.mjs`.

- [ ] **Step 4: Écrire l'implémentation**

`_Scripts/luckas/normaliser.mjs` :

```js
// Normalisation d'une phrase française en jetons comparables.
// Le moteur de Luckas ne compare jamais deux phrases brutes : il compare leurs jetons.

const SMS = {
  koi: 'quoi', kwa: 'quoi', pk: 'pourquoi', pq: 'pourquoi', pourkoi: 'pourquoi',
  cb: 'combien', cmb: 'combien', combi1: 'combien', qd: 'quand', kan: 'quand', kand: 'quand',
  tt: 'tout', tte: 'toute', ts: 'tous', bcp: 'beaucoup', mm: 'meme', ds: 'dans', pr: 'pour',
  vs: 'vous', ac: 'avec', avc: 'avec', tjs: 'toujours', dsl: 'desole',
  slt: 'salut', wsh: 'salut', bjr: 'bonjour', bsr: 'bonsoir', cc: 'coucou',
  mrc: 'merci', mci: 'merci', thx: 'merci', stp: 'svp',
  cmd: 'commande', cde: 'commande', ya: 'y a', jsp: 'je sais pas',
  chui: 'je suis', chuis: 'je suis', jai: 'j ai', jveux: 'je veux', jvoudrais: 'je voudrais',
  pb: 'probleme', pbm: 'probleme', prob: 'probleme', qqch: 'quelque chose', qqn: 'quelqu un',
  oki: 'ok', okay: 'ok', dac: 'ok', daccord: 'ok', rep: 'reponse', dispo: 'disponible',
  info: 'information', infos: 'information', tel: 'telephone', num: 'numero', adr: 'adresse',
  email: 'mail', emails: 'mail', courriel: 'mail', mails: 'mail'
};

const VIDES = new Set((
  'a ai aie aient ais ait as au aux avais avait avec avez avoir avons ' +
  'c ca ce ceci cela celle celles celui ces cet cette ceux d de des du ' +
  'elle elles en es est et etais etait etes etre eu eux il ils j je l la le les leur leurs lui ' +
  'm ma me mes moi mon n ne nos notre nous on ont qu que quel quelle quelles quels qui quoi ' +
  's sa se ses si son sont suis t ta te tes toi ton tu un une vos votre vous y ' +
  'pour par sur dans chez vers svp please alors donc bah euh ben genre puis ' +
  'voudrais voudrait voulais veux veut souhaite souhaiterais aimerais savoir dire pourriez pouvez peux'
).split(' '));

const SUFFIXES = [
  'issements', 'issement', 'ements', 'ement', 'ations', 'ation', 'atrices', 'atrice',
  'ateurs', 'ateur', 'euses', 'euse', 'eurs', 'eur', 'ables', 'able', 'ibles', 'ible',
  'ances', 'ance', 'ences', 'ence', 'ites', 'ite', 'iques', 'ique',
  'ees', 'ee', 'es', 'er', 'ez', 'e', 's', 'x'
];

export const sansAccents = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '');

export function jetons(texte) {
  const brut = sansAccents(String(texte).toLowerCase().replace(/œ/g, 'oe').replace(/æ/g, 'ae'))
    .replace(/[’'`]/g, ' ')
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
  if (!brut) return [];
  const mots = [];
  for (const m of brut.split(/\s+/)) {
    const deplie = SMS[m];
    if (deplie) mots.push(...deplie.split(' '));
    else mots.push(m);
  }
  return mots.filter(m => !VIDES.has(m) && (m.length > 1 || /\d/.test(m)));
}

// Racine légère : retire un suffixe à la fois jusqu'à stabilité, sans descendre sous 4 lettres.
export function racine(mot) {
  let m = mot;
  for (;;) {
    if (m.length <= 4 || /\d/.test(m)) return m;
    const s = SUFFIXES.find(x => m.endsWith(x) && m.length - x.length >= 4);
    if (!s) return m;
    m = m.slice(0, -s.length);
  }
}
```

- [ ] **Step 5: Vérifier le succès**

Run: `node --test "_Scripts/luckas/normaliser.test.mjs"`
Expected: PASS (8 tests).

- [ ] **Step 6: Commit**

```bash
git add .gitignore _Scripts/luckas/package.json _Scripts/luckas/package-lock.json _Scripts/luckas/normaliser.mjs _Scripts/luckas/normaliser.test.mjs
git commit -m "feat(luckas): normalisation des questions en jetons"
```

---

### Task 2: Distance, familles de mots et correction des fautes

**Files:**
- Create: `_Scripts/luckas/distance.mjs`, `_Scripts/luckas/vocabulaire.mjs`
- Test: `_Scripts/luckas/distance.test.mjs`, `_Scripts/luckas/vocabulaire.test.mjs`

**Interfaces:**
- Consumes: `racine`, `sansAccents` (Task 1).
- Produces: `distance(a, b, max = Infinity): number` (Damerau restreinte, renvoie `max + 1` dès que `max` est dépassé) ; `tolerance(n): 0 | 1 | 2` (0 sous 4 lettres, 1 de 4 à 7, 2 à partir de 8) ; `creerVocabulaire({ familles: {canon, motifs}[], mots: Iterable<string> }): { canon(mot): string, famille(mot): string | null, corriger(mot): string | null }`. Un motif qui finit par `*` est un préfixe.

- [ ] **Step 1: Écrire les tests qui échouent**

`_Scripts/luckas/distance.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { distance, tolerance } from './distance.mjs';

test('identique', () => assert.equal(distance('ampoule', 'ampoule'), 0));
test('une lettre en trop, en moins, changée', () => {
  assert.equal(distance('ampoul', 'ampoule'), 1);
  assert.equal(distance('livraizon', 'livraison'), 1);
  assert.equal(distance('comande', 'commande'), 1);
});
test('transposition = 1', () => assert.equal(distance('lviraison', 'livraison'), 1));
test('coupe au-delà de max', () => assert.equal(distance('abc', 'xyz', 1), 2));
test('tolérance selon la longueur', () => {
  assert.equal(tolerance(3), 0);
  assert.equal(tolerance(4), 1);
  assert.equal(tolerance(7), 1);
  assert.equal(tolerance(8), 2);
});
```

`_Scripts/luckas/vocabulaire.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { creerVocabulaire } from './vocabulaire.mjs';
import { racine } from './normaliser.mjs';

const voc = creerVocabulaire({
  familles: [{ canon: 'livraison', motifs: ['livr*', 'expédi*', 'envoi'] }],
  mots: ['ampoule', 'livraison', 'dimensions', 'commande']
});

test('famille par préfixe et par mot exact', () => {
  assert.equal(voc.canon('livrer'), 'livraison');
  assert.equal(voc.canon('expedie'), 'livraison');
  assert.equal(voc.canon('envoi'), 'livraison');
});
test('mot connu : sa racine', () => assert.equal(voc.canon('ampoule'), racine('ampoule')));
test('faute corrigée vers le mot connu', () => {
  assert.equal(voc.canon('ampoul'), racine('ampoule'));
  assert.equal(voc.canon('dimentions'), racine('dimensions'));
});
test('faute corrigée puis rangée dans sa famille', () => assert.equal(voc.canon('lviraison'), 'livraison'));
test('mot inconnu sans voisin : sa racine', () => assert.equal(voc.canon('zebres'), racine('zebres')));
test('un nombre n’est jamais corrigé', () => assert.equal(voc.canon('28'), '28'));
```

- [ ] **Step 2: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/distance.test.mjs" "_Scripts/luckas/vocabulaire.test.mjs"`
Expected: FAIL, modules introuvables.

- [ ] **Step 3: Écrire l'implémentation**

`_Scripts/luckas/distance.mjs` :

```js
// Distance d'édition (insertion, suppression, substitution, transposition de deux lettres voisines).
// S'arrête dès que la meilleure ligne dépasse `max` : la correction des fautes reste rapide.

export const tolerance = n => (n >= 8 ? 2 : n >= 4 ? 1 : 0);

export function distance(a, b, max = Infinity) {
  if (a === b) return 0;
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let avant = null;
  let prec = Array.from({ length: b.length + 1 }, (_, j) => j);
  for (let i = 1; i <= a.length; i++) {
    const ligne = [i];
    let mini = i;
    for (let j = 1; j <= b.length; j++) {
      const cout = a[i - 1] === b[j - 1] ? 0 : 1;
      let v = Math.min(prec[j] + 1, ligne[j - 1] + 1, prec[j - 1] + cout);
      if (avant && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, avant[j - 2] + 1);
      ligne[j] = v;
      if (v < mini) mini = v;
    }
    if (mini > max) return max + 1;
    avant = prec;
    prec = ligne;
  }
  return prec[b.length] > max ? max + 1 : prec[b.length];
}
```

`_Scripts/luckas/vocabulaire.mjs` :

```js
// Ramène chaque mot du visiteur à une forme commune : sa famille (« livrer » → livraison),
// sinon le mot connu le plus proche s'il a fait une faute, sinon sa racine.
import { racine, sansAccents } from './normaliser.mjs';
import { distance, tolerance } from './distance.mjs';

export function creerVocabulaire({ familles = [], mots = [] }) {
  const prefixes = [];
  const exacts = new Map();
  for (const f of familles) {
    for (const brut of f.motifs) {
      const m = sansAccents(brut.toLowerCase().trim());
      if (m.endsWith('*')) prefixes.push([m.slice(0, -1), f.canon]);
      else exacts.set(m, f.canon);
    }
  }
  prefixes.sort((x, y) => y[0].length - x[0].length);
  const connus = new Set([...mots, ...exacts.keys()]);
  const liste = [...connus];

  const famille = m => exacts.get(m) ?? prefixes.find(([p]) => m.startsWith(p))?.[1] ?? null;

  function corriger(m) {
    const tol = tolerance(m.length);
    if (!tol || /\d/.test(m)) return null;
    let meilleur = null;
    let dMin = tol + 1;
    for (const w of liste) {
      if (Math.abs(w.length - m.length) > tol) continue;
      const d = distance(m, w, tol);
      if (d < dMin) { dMin = d; meilleur = w; }
    }
    return meilleur;
  }

  const cache = new Map();
  function canon(m) {
    if (cache.has(m)) return cache.get(m);
    let r = famille(m);
    if (!r) {
      if (connus.has(m)) r = racine(m);
      else {
        const c = corriger(m);
        r = c ? (famille(c) ?? racine(c)) : racine(m);
      }
    }
    cache.set(m, r);
    return r;
  }

  return { canon, famille, corriger };
}
```

- [ ] **Step 4: Vérifier le succès**

Run: `node --test "_Scripts/luckas/distance.test.mjs" "_Scripts/luckas/vocabulaire.test.mjs"`
Expected: PASS (11 tests).

- [ ] **Step 5: Commit**

```bash
git add _Scripts/luckas/distance.mjs _Scripts/luckas/distance.test.mjs _Scripts/luckas/vocabulaire.mjs _Scripts/luckas/vocabulaire.test.mjs
git commit -m "feat(luckas): familles de mots et correction des fautes"
```

---

### Task 3: Index de similarité et repérage du produit

**Files:**
- Create: `_Scripts/luckas/index.mjs`, `_Scripts/luckas/produits.mjs`
- Test: `_Scripts/luckas/index.test.mjs`, `_Scripts/luckas/produits.test.mjs`

**Interfaces:**
- Consumes: `jetons` (Task 1), `distance`, `tolerance` (Task 2).
- Produces: `creerIndex(docs: {id: string, termes: string[]}[]): { noter(termes: string[]): {id, score}[] }` (meilleur cosinus par intention, trié décroissant, scores > 0 seulement) ; `creerDetecteur(produits: {handle, nom, surnoms?}[]): (bruts: string[]) => { handle: string, indices: Set<number> } | null`. Un nom n'est reconnu que si **tous** ses jetons sont présents ; le plus long gagne.

- [ ] **Step 1: Écrire les tests qui échouent**

`_Scripts/luckas/index.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { creerIndex } from './index.mjs';

const idx = creerIndex([
  { id: 'livraison-delai', termes: ['delai', 'livraison'] },
  { id: 'livraison-delai', termes: ['quand', 'recevoir', 'commande'] },
  { id: 'livraison-frais', termes: ['frais', 'livraison'] },
  { id: 'retour-delai', termes: ['delai', 'retour'] }
]);

test('formulation identique : score 1', () => {
  const [a] = idx.noter(['frais', 'livraison']);
  assert.equal(a.id, 'livraison-frais');
  assert.ok(Math.abs(a.score - 1) < 1e-9);
});
test('une ligne par intention, triée', () => {
  const r = idx.noter(['quand', 'recevoir', 'commande']);
  assert.equal(r[0].id, 'livraison-delai');
  assert.equal(new Set(r.map(x => x.id)).size, r.length);
  for (let i = 1; i < r.length; i++) assert.ok(r[i - 1].score >= r[i].score);
});
test('un mot inconnu fait baisser le score', () => {
  const a = idx.noter(['frais', 'livraison'])[0].score;
  const b = idx.noter(['frais', 'livraison', 'zzz'])[0].score;
  assert.ok(b < a);
});
test('aucun terme commun : liste vide', () => assert.deepEqual(idx.noter(['zzz']), []));
```

`_Scripts/luckas/produits.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { creerDetecteur } from './produits.mjs';
import { jetons } from './normaliser.mjs';

const det = creerDetecteur([
  { handle: 'atelier-27', nom: 'Atelier 27', surnoms: ['atelier'] },
  { handle: 'halo-lin', nom: 'Halo Lin', surnoms: ['halo'] },
  { handle: 'colonne-183', nom: 'Colonne 183', surnoms: ['colonne'] }
]);

test('nom complet : le plus long gagne', () => {
  const r = det(jetons('la Atelier 27 fait quelle taille'));
  assert.equal(r.handle, 'atelier-27');
  assert.equal(r.indices.size, 2);
});
test('surnom avec une faute', () => assert.equal(det(jetons('la colone elle est haute ?')).handle, 'colonne-183'));
test('un seul mot d’un nom composé ne suffit pas', () => assert.equal(det(jetons('c’est du lin ?')), null));
test('aucun produit', () => assert.equal(det(jetons('délai de livraison')), null));
```

- [ ] **Step 2: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/index.test.mjs" "_Scripts/luckas/produits.test.mjs"`
Expected: FAIL, modules introuvables.

- [ ] **Step 3: Écrire l'implémentation**

`_Scripts/luckas/index.mjs` :

```js
// Similarité TF-IDF cosinus entre la question et chaque formulation connue.
// Un mot absent de la base pèse lourd et fait baisser le score : Luckas préfère le repli au contresens.

export function creerIndex(docs) {
  const df = new Map();
  for (const d of docs) for (const t of new Set(d.termes)) df.set(t, (df.get(t) ?? 0) + 1);
  const n = docs.length;
  const idf = t => Math.log(1 + n / (df.get(t) ?? 0.5));

  function vecteur(termes) {
    const tf = new Map();
    for (const t of termes) tf.set(t, (tf.get(t) ?? 0) + 1);
    const v = new Map();
    let norme = 0;
    for (const [t, f] of tf) {
      const w = f * idf(t);
      v.set(t, w);
      norme += w * w;
    }
    norme = Math.sqrt(norme) || 1;
    for (const [t, w] of v) v.set(t, w / norme);
    return v;
  }

  const vecteurs = docs.map(d => ({ id: d.id, v: vecteur(d.termes) }));

  return {
    noter(termes) {
      const q = vecteur(termes);
      const meilleurs = new Map();
      for (const d of vecteurs) {
        let s = 0;
        for (const [t, w] of q) {
          const x = d.v.get(t);
          if (x) s += w * x;
        }
        if (s > (meilleurs.get(d.id) ?? 0)) meilleurs.set(d.id, s);
      }
      return [...meilleurs].map(([id, score]) => ({ id, score })).sort((a, b) => b.score - a.score);
    }
  };
}
```

`_Scripts/luckas/produits.mjs` :

```js
// Repère le produit cité dans la question, par son nom complet ou un surnom, fautes comprises.
import { jetons } from './normaliser.mjs';
import { distance, tolerance } from './distance.mjs';

const egal = (a, b) => a === b || (!/\d/.test(b) && distance(a, b, tolerance(b.length)) <= tolerance(b.length));

export function creerDetecteur(produits) {
  const noms = [];
  for (const p of produits) {
    for (const nom of [p.nom, ...(p.surnoms ?? [])]) {
      const t = jetons(nom);
      if (t.length) noms.push({ handle: p.handle, t });
    }
  }
  return bruts => {
    let meilleur = null;
    for (const n of noms) {
      const indices = new Set();
      let complet = true;
      for (const m of n.t) {
        const i = bruts.findIndex((b, k) => !indices.has(k) && egal(b, m));
        if (i < 0) { complet = false; break; }
        indices.add(i);
      }
      if (complet && (!meilleur || indices.size > meilleur.indices.size)) meilleur = { handle: n.handle, indices };
    }
    return meilleur;
  };
}
```

- [ ] **Step 4: Vérifier le succès**

Run: `node --test "_Scripts/luckas/index.test.mjs" "_Scripts/luckas/produits.test.mjs"`
Expected: PASS (8 tests).

- [ ] **Step 5: Commit**

```bash
git add _Scripts/luckas/index.mjs _Scripts/luckas/index.test.mjs _Scripts/luckas/produits.mjs _Scripts/luckas/produits.test.mjs
git commit -m "feat(luckas): similarité TF-IDF et repérage du produit"
```

---

### Task 4: Gabarits, typographie, rythme et règles de texte

**Files:**
- Create: `_Scripts/luckas/gabarit.mjs`, `_Scripts/luckas/typographie.mjs`, `_Scripts/luckas/rythme.mjs`, `_Scripts/luckas/lint.mjs`
- Test: `_Scripts/luckas/gabarit.test.mjs`, `_Scripts/luckas/typographie.test.mjs`, `_Scripts/luckas/rythme.test.mjs`, `_Scripts/luckas/lint.test.mjs`

**Interfaces:**
- Produces: `remplir(modele: string, valeurs: object): string` (`{cle}` tel quel, `{Cle}` avec majuscule initiale, lève `Error('Valeur manquante : cle')`) ; `typographier(texte): string` (idempotent) ; `delaiFrappe(texte, alea = Math.random): number` (ms) ; `decouper(texte): string[]` (1 ou 2 morceaux) ; `motifsInterdits(texte): string[]` (noms des règles violées).

- [ ] **Step 1: Écrire les tests qui échouent**

`_Scripts/luckas/gabarit.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { remplir } from './gabarit.mjs';

test('remplace et met la majuscule initiale', () => {
  assert.equal(
    remplir('{Designation} mesure {dimensions}.', { designation: 'l’abat-jour Atelier 27', dimensions: '27 cm de diamètre' }),
    'L’abat-jour Atelier 27 mesure 27 cm de diamètre.'
  );
});
test('clé en camelCase', () => assert.equal(remplir('{salleDeBain}', { salleDeBain: 'Non.' }), 'Non.'));
test('valeur manquante : erreur qui nomme la clé', () => assert.throws(() => remplir('{prix}', {}), /prix/));
test('texte sans accolade inchangé', () => assert.equal(remplir('Bonjour.', {}), 'Bonjour.'));
```

`_Scripts/luckas/typographie.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { typographier } from './typographie.mjs';

const FINE = ' ', INSEC = ' ';

test('apostrophe typographique', () => assert.equal(typographier("l'ampoule"), 'l’ampoule'));
test('espace fine avant ? ! ;', () => {
  assert.equal(typographier('Oui ?'), `Oui${FINE}?`);
  assert.equal(typographier('Oui?'), `Oui${FINE}?`);
  assert.equal(typographier('Bonjour !'), `Bonjour${FINE}!`);
});
test('insécable avant : et entre nombre et unité', () => {
  assert.equal(typographier('Délai : 2 jours'), `Délai${INSEC}: 2${INSEC}jours`);
  assert.equal(typographier('27 cm et 60 W.'), `27${INSEC}cm et 60${INSEC}W.`);
});
test('idempotent', () => {
  const t = typographier("Délai : 2 à 9 jours. D'accord ?");
  assert.equal(typographier(t), t);
});
test('ne touche pas au mail', () => assert.equal(typographier('Écrivez à contact@estrora.com.'), 'Écrivez à contact@estrora.com.'));
```

`_Scripts/luckas/rythme.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { delaiFrappe, decouper } from './rythme.mjs';

const fixe = v => () => v;

test('réponse courte : entre 1,5 et 3,5 s', () => {
  for (const a of [0, 0.5, 0.999]) {
    const d = delaiFrappe('Oui, elle est fournie.', fixe(a));
    assert.ok(d >= 1500 && d <= 3500, String(d));
  }
});
test('plafond de 9 s', () => assert.ok(delaiFrappe('x'.repeat(2000), fixe(0.999)) <= 9000));
test('plus long, plus lent', () => {
  assert.ok(delaiFrappe('a'.repeat(300), fixe(0.5)) > delaiFrappe('a'.repeat(30), fixe(0.5)));
});
test('au-delà de deux phrases : deux messages', () => {
  assert.deepEqual(decouper('Un. Deux. Trois. Quatre.'), ['Un. Deux.', 'Trois. Quatre.']);
  assert.deepEqual(decouper('Un. Deux. Trois.'), ['Un. Deux.', 'Trois.']);
});
test('deux phrases restent ensemble', () => assert.deepEqual(decouper('Un. Deux.'), ['Un. Deux.']));
test('ne coupe jamais une adresse mail', () => {
  assert.deepEqual(decouper('Écrivez à contact@estrora.com. Nous répondons vite.'), ['Écrivez à contact@estrora.com. Nous répondons vite.']);
});
```

`_Scripts/luckas/lint.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { motifsInterdits } from './lint.mjs';

test('texte propre', () => assert.deepEqual(motifsInterdits('Votre colis arrive en 2 à 9 jours ouvrés.'), []));
test('chaque motif interdit est nommé', () => {
  assert.deepEqual(motifsInterdits('Livré — vite'), ['tiret long']);
  assert.deepEqual(motifsInterdits('Notre fournisseur expédie.'), ['revente']);
  assert.deepEqual(motifsInterdits('N’hésitez pas à revenir.'), ['formule de centre d’appel']);
  assert.deepEqual(motifsInterdits('Super !!'), ['exclamations en série']);
  assert.deepEqual(motifsInterdits('Merci 😊'), ['émoji']);
  assert.deepEqual(motifsInterdits('Ce n’est pas un plafonnier, c’est une suspension.'), ['antithèse']);
  assert.deepEqual(motifsInterdits('Je suis un humain.'), ['se dit humain']);
  assert.deepEqual(motifsInterdits('Je reviens de pause.'), ['vie inventée']);
});
```

- [ ] **Step 2: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/gabarit.test.mjs" "_Scripts/luckas/typographie.test.mjs" "_Scripts/luckas/rythme.test.mjs" "_Scripts/luckas/lint.test.mjs"`
Expected: FAIL, modules introuvables.

- [ ] **Step 3: Écrire l'implémentation**

`_Scripts/luckas/gabarit.mjs` :

```js
// Remplit « {cle} » dans une réponse. « {Cle} » met la première lettre en majuscule (début de phrase).
export function remplir(modele, valeurs) {
  return modele.replace(/\{(\w+)\}/g, (_, cle) => {
    const bas = cle[0].toLowerCase() + cle.slice(1);
    const v = valeurs[cle] ?? valeurs[bas];
    if (v == null) throw new Error(`Valeur manquante : ${bas}`);
    const s = String(v);
    const majuscule = cle[0] !== bas[0];
    return majuscule ? s[0].toUpperCase() + s.slice(1) : s;
  });
}
```

`_Scripts/luckas/typographie.mjs` :

```js
// Typographie française appliquée à la compilation : l'auteur tape au clavier, le client lit propre.
const FINE = ' ';
const INSEC = ' ';
const UNITES = 'cm|mm|m|kg|g|W|V|h|K|lm|jours?|€|%';

export function typographier(texte) {
  return String(texte)
    .replace(/'/g, '’')
    .replace(/\s*([?!;])/g, `${FINE}$1`)
    .replace(/(\S)\s*:(?!\/\/)/g, `$1${INSEC}:`)
    .replace(/«\s*/g, `«${INSEC}`)
    .replace(/\s*»/g, `${INSEC}»`)
    .replace(new RegExp(`(\\d)[ ${INSEC}](${UNITES})(?=[\\s.,;:!?)${FINE}${INSEC}]|$)`, 'g'), `$1${INSEC}$2`)
    .replace(/ {2,}/g, ' ')
    .trim();
}
```

`_Scripts/luckas/rythme.mjs` :

```js
// Rythme d'une personne qui lit puis tape : le délai suit la longueur de la réponse.
export function delaiFrappe(texte, alea = Math.random) {
  const lecture = 1500 + alea() * 1000;
  const brut = lecture + String(texte).length * 20;
  return Math.round(Math.min(brut * (0.85 + alea() * 0.3), 9000));
}

// Au-delà de deux phrases, deux messages, comme quelqu'un qui tape en deux fois.
// On coupe seulement sur une fin de phrase suivie d'une majuscule : une adresse mail n'est jamais coupée.
export function decouper(texte) {
  const phrases = String(texte).trim().split(/(?<=[.!?…])\s+(?=[A-ZÀ-ÖØ-Þ0-9«])/);
  if (phrases.length <= 2) return [String(texte).trim()];
  const coupe = Math.ceil(phrases.length / 2);
  return [phrases.slice(0, coupe).join(' '), phrases.slice(coupe).join(' ')];
}
```

`_Scripts/luckas/lint.mjs` :

```js
// Motifs interdits dans tout texte que lit un client d'Estrora.
const REGLES = [
  ['tiret long', /[—–]/],
  ['revente', /fournisseur|aliexpress|temu|dropshipping|grossiste/i],
  ['formule de centre d’appel', /n[’']h[ée]sitez pas|(je reste|nous restons) à votre disposition/i],
  ['exclamations en série', /!\s*!/],
  ['émoji', /\p{Extended_Pictographic}/u],
  ['antithèse', /\bpas\b[^.?!]{0,60},\s*c[’']est\b/i],
  ['se dit humain', /je suis (un |une )?(humain|humaine|vraie personne|personne réelle)/i],
  ['vie inventée', /je suis au bureau|je reviens de (ma )?pause|je d[ée]jeune/i]
];

export function motifsInterdits(texte) {
  return REGLES.filter(([, r]) => r.test(texte)).map(([nom]) => nom);
}
```

- [ ] **Step 4: Vérifier le succès**

Run: `node --test "_Scripts/luckas/gabarit.test.mjs" "_Scripts/luckas/typographie.test.mjs" "_Scripts/luckas/rythme.test.mjs" "_Scripts/luckas/lint.test.mjs"`
Expected: PASS (17 tests).

- [ ] **Step 5: Commit**

```bash
git add _Scripts/luckas/gabarit.* _Scripts/luckas/typographie.* _Scripts/luckas/rythme.* _Scripts/luckas/lint.*
git commit -m "feat(luckas): gabarits, typographie, rythme de frappe et règles de texte"
```

---

### Task 5: Le moteur de conversation

**Files:**
- Create: `_Scripts/luckas/moteur.mjs`
- Test: `_Scripts/luckas/moteur.test.mjs`

**Interfaces:**
- Consumes: `jetons` (T1), `creerVocabulaire` (T2), `creerIndex`, `creerDetecteur` (T3), `remplir` (T4).
- Produces: `creerLuckas(base, { produitPage = null, alea = Math.random } = {}): { repondre(texte: string): Sortie, accueil(): string }`, avec `Sortie = { type: 'reponse' | 'precision' | 'modele' | 'produit-seul' | 'repli', texte: string, intention: string | null, produit: string | null }`.
- Forme de `base` (produite par Task 6, lue telle quelle par le navigateur) :

```
{
  mail: string,
  seuils: { reponse: number, ecart: number, precision: number },
  familles: { canon: string, motifs: string[] }[],
  textes: { repli: string[], precision: string[], modele: string[], produitSeul: string[], bonjour: string[], accueil: string[] },
  intentions: { id, type: 'general' | 'produit' | 'conversation', sujet: string | null, champ: string | null,
                formulations: string[], reponses: string[], sinon: string[] }[],
  produits: { handle, nom, designation, surnoms: string[], champs: { [cle]: string | string[] | null } }[]
}
```

- `produitPage = { handle, prix? }` : le produit de la page en cours ; `prix` est déjà formaté (« 39,00 € ») et absent si le prix est nul.

- [ ] **Step 1: Écrire le test qui échoue**

`_Scripts/luckas/moteur.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { creerLuckas } from './moteur.mjs';

const intention = (id, type, sujet, champ, formulations, reponses, sinon = []) =>
  ({ id, type, sujet, champ, formulations, reponses, sinon });

const BASE = {
  mail: 'contact@estrora.com',
  seuils: { reponse: 0.45, ecart: 0.1, precision: 0.25 },
  familles: [{ canon: 'livraison', motifs: ['livr*', 'expedi*'] }, { canon: 'retour', motifs: ['retour*', 'renvo*'] }],
  textes: {
    repli: ['Je n’ai pas la réponse. Écrivez-nous à contact@estrora.com.'],
    precision: ['Vous parlez {sujetA} ou {sujetB} ?'],
    modele: ['Vous parlez de quel modèle ?'],
    produitSeul: ['Que voulez-vous savoir sur {designation} ?'],
    bonjour: ['Bonjour !'],
    accueil: ['Bonjour, je suis Luckas.', 'Bonjour, une question sur {designation} ?']
  },
  intentions: [
    intention('salut', 'conversation', null, null, ['bonjour', 'salut', 'bonsoir'], ['Bonjour, que puis-je pour vous ?']),
    intention('livraison-delai', 'general', 'du délai de livraison', null,
      ['quel est le délai de livraison', 'combien de temps pour la livraison', 'je serai livré quand', 'livraison'],
      ['Comptez 2 à 9 jours ouvrés.']),
    intention('livraison-frais', 'general', 'des frais de livraison', null,
      ['combien coûte la livraison', 'frais de livraison', 'la livraison est payante', 'livraison'],
      ['La livraison est offerte.']),
    intention('retour-delai', 'general', 'du délai de retour', null,
      ['combien de temps pour retourner', 'délai de retour', 'je peux renvoyer'], ['Vous avez 14 jours.']),
    intention('produit-dimensions', 'produit', 'des dimensions', 'dimensions',
      ['quelles sont les dimensions', 'elle fait quelle taille', 'combien de haut'],
      ['{Designation} mesure {dimensions}.'], ['Je n’ai pas les mesures de {designation}.']),
    intention('produit-ampoule', 'produit', 'de l’ampoule', 'ampoule',
      ['l’ampoule est fournie', 'ampoule incluse', 'quelle ampoule'], ['{ampoule}'], ['Je ne sais pas pour {designation}.']),
    intention('produit-prix', 'produit', 'du prix', 'prix',
      ['quel est le prix', 'ça coûte combien', 'combien elle coûte'],
      ['{Designation} est à {prix}.'], ['Le prix de {designation} est sur sa fiche.']),
    intention('casse', 'general', null, null, ['test gabarit cassé'], ['{inconnu}'])
  ],
  produits: [
    { handle: 'atelier-27', nom: 'Atelier 27', designation: 'l’abat-jour Atelier 27', surnoms: ['atelier'],
      champs: { dimensions: '27 cm de diamètre', ampoule: null } },
    { handle: 'colonne-183', nom: 'Colonne 183', designation: 'la lampe Colonne 183', surnoms: ['colonne'],
      champs: { ampoule: ['La lampe Colonne 183 fonctionne avec une ampoule E27, non fournie.'] } }
  ]
};

test('question directe', () => {
  const r = creerLuckas(BASE).repondre('Quel est le délai de livraison ?');
  assert.deepEqual(r, { type: 'reponse', texte: 'Comptez 2 à 9 jours ouvrés.', intention: 'livraison-delai', produit: null });
});

test('fautes et langage SMS', () => {
  assert.equal(creerLuckas(BASE).repondre('c koi le delai de livrézon').intention, 'livraison-delai');
});

test('politesse puis question : « Bonjour ! » devant la réponse', () => {
  assert.equal(creerLuckas(BASE).repondre('Bonjour, quel est le délai de livraison ?').texte, 'Bonjour ! Comptez 2 à 9 jours ouvrés.');
});

test('salutation seule : réponse de conversation, sans préfixe', () => {
  const r = creerLuckas(BASE).repondre('bonjour');
  assert.equal(r.intention, 'salut');
  assert.equal(r.texte, 'Bonjour, que puis-je pour vous ?');
});

test('produit de la page', () => {
  const r = creerLuckas(BASE, { produitPage: { handle: 'atelier-27' } }).repondre('elle fait quelle taille ?');
  assert.equal(r.texte, 'L’abat-jour Atelier 27 mesure 27 cm de diamètre.');
  assert.equal(r.produit, 'atelier-27');
});

test('le produit cité l’emporte sur la page, donnée absente : réponse sinon', () => {
  const r = creerLuckas(BASE, { produitPage: { handle: 'atelier-27' } }).repondre('la colonne fait quelle taille');
  assert.equal(r.texte, 'Je n’ai pas les mesures de la lampe Colonne 183.');
  assert.equal(r.produit, 'colonne-183');
});

test('champ en liste de variantes', () => {
  const r = creerLuckas(BASE).repondre('l’ampoule est fournie avec la colonne ?');
  assert.equal(r.texte, 'La lampe Colonne 183 fonctionne avec une ampoule E27, non fournie.');
});

test('phrase longue : politesse + produit + question', () => {
  const r = creerLuckas(BASE).repondre('Bonjour, je voudrais savoir si l’ampoule est fournie avec la Colonne svp');
  assert.equal(r.texte, 'Bonjour ! La lampe Colonne 183 fonctionne avec une ampoule E27, non fournie.');
});

test('sans produit connu : demande le modèle, puis répond', () => {
  const l = creerLuckas(BASE);
  const r1 = l.repondre('quelles sont les dimensions ?');
  assert.equal(r1.type, 'modele');
  assert.equal(r1.texte, 'Vous parlez de quel modèle ?');
  const r2 = l.repondre('l’atelier');
  assert.equal(r2.intention, 'produit-dimensions');
  assert.equal(r2.texte, 'L’abat-jour Atelier 27 mesure 27 cm de diamètre.');
});

test('se souvient du dernier produit', () => {
  const l = creerLuckas(BASE);
  l.repondre('quelle taille fait l’atelier ?');
  assert.equal(l.repondre('et le prix ?').texte, 'Le prix de l’abat-jour Atelier 27 est sur sa fiche.');
});

test('prix fourni par la page', () => {
  const l = creerLuckas(BASE, { produitPage: { handle: 'atelier-27', prix: '39,00 €' } });
  assert.equal(l.repondre('ça coûte combien ?').texte, 'L’abat-jour Atelier 27 est à 39,00 €.');
});

test('deux intentions à égalité : question de précision, puis réponse', () => {
  const l = creerLuckas(BASE);
  const r1 = l.repondre('livraison ?');
  assert.equal(r1.type, 'precision');
  assert.match(r1.texte, /^Vous parlez (du délai de livraison|des frais de livraison) ou (du délai de livraison|des frais de livraison) \?$/);
  assert.equal(l.repondre('les frais').texte, 'La livraison est offerte.');
});

test('hors sujet : repli', () => {
  const r = creerLuckas(BASE).repondre('Vous vendez des voitures ?');
  assert.equal(r.type, 'repli');
  assert.match(r.texte, /contact@estrora\.com/);
});

test('nom de produit seul', () => {
  assert.equal(creerLuckas(BASE).repondre('atelier').texte, 'Que voulez-vous savoir sur l’abat-jour Atelier 27 ?');
});

test('ne répète pas deux fois de suite la même variante', () => {
  const base = structuredClone(BASE);
  base.intentions[1].reponses = ['Réponse A.', 'Réponse B.'];
  const l = creerLuckas(base, { alea: () => 0 });
  const a = l.repondre('quel est le délai de livraison').texte;
  const b = l.repondre('quel est le délai de livraison').texte;
  assert.notEqual(a, b);
});

test('un gabarit cassé ne fait jamais planter : repli', () => {
  assert.equal(creerLuckas(BASE).repondre('test gabarit cassé').type, 'repli');
});

test('accueil : nomme le produit de la page', () => {
  assert.equal(creerLuckas(BASE, { produitPage: { handle: 'atelier-27' } }).accueil(), 'Bonjour, une question sur l’abat-jour Atelier 27 ?');
});

test('accueil sans produit de page : texte sans gabarit', () => assert.equal(creerLuckas(BASE).accueil(), 'Bonjour, je suis Luckas.'));
```

- [ ] **Step 2: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/moteur.test.mjs"`
Expected: FAIL, `moteur.mjs` introuvable.

- [ ] **Step 3: Écrire l'implémentation**

`_Scripts/luckas/moteur.mjs` :

```js
// Le moteur de Luckas : comprend une question et choisit une réponse écrite dans la base.
// Il ne fabrique aucun texte : il choisit, puis remplit un gabarit avec des données vérifiées.
import { jetons } from './normaliser.mjs';
import { creerVocabulaire } from './vocabulaire.mjs';
import { creerIndex } from './index.mjs';
import { creerDetecteur } from './produits.mjs';
import { remplir } from './gabarit.mjs';

const SALUTS = new Set(['bonjour', 'bonsoir', 'salut', 'coucou', 'hello', 'hey']);

export function creerLuckas(base, { produitPage = null, alea = Math.random } = {}) {
  const mots = new Set();
  for (const i of base.intentions) for (const f of i.formulations) for (const m of jetons(f)) mots.add(m);
  const voc = creerVocabulaire({ familles: base.familles, mots });
  const parId = new Map(base.intentions.map(i => [i.id, i]));
  const docs = [];
  for (const i of base.intentions) for (const f of i.formulations) docs.push({ id: i.id, termes: jetons(f).map(voc.canon) });
  const index = creerIndex(docs);
  const produits = new Map(base.produits.map(p => [p.handle, p]));
  const detecter = creerDetecteur(base.produits);

  const derniers = new Map();
  let dernierProduit = null;
  let attente = null;

  function choisir(liste, cle) {
    if (liste.length === 1) return liste[0];
    let i = Math.floor(alea() * liste.length) % liste.length;
    if (derniers.get(cle) === i) i = (i + 1) % liste.length;
    derniers.set(cle, i);
    return liste[i];
  }

  function valeurs(p) {
    const v = { nom: p.nom, designation: p.designation };
    for (const [cle, val] of Object.entries(p.champs ?? {})) {
      if (val == null) continue;
      v[cle] = Array.isArray(val) ? choisir(val, `${p.handle}.${cle}`) : val;
    }
    if (produitPage?.handle === p.handle && produitPage.prix) v.prix = produitPage.prix;
    return v;
  }

  const sortie = (type, texte, intention, produit, salue) => ({
    type,
    texte: salue ? `${choisir(base.textes.bonjour, '_bonjour')} ${texte}` : texte,
    intention,
    produit
  });

  function repli(salue) {
    attente = null;
    return sortie('repli', choisir(base.textes.repli, '_repli'), null, null, salue);
  }

  function repondreA(intention, produit, salue) {
    if (intention.type === 'produit') {
      const p = produit ?? dernierProduit ?? (produitPage ? produits.get(produitPage.handle) : null) ?? null;
      if (!p) {
        attente = { type: 'modele', intention: intention.id };
        return sortie('modele', choisir(base.textes.modele, '_modele'), intention.id, null, salue);
      }
      dernierProduit = p;
      attente = null;
      const v = valeurs(p);
      const manque = intention.champ && v[intention.champ] == null;
      const liste = manque ? intention.sinon : intention.reponses;
      return sortie('reponse', remplir(choisir(liste, intention.id + (manque ? '?' : '')), v), intention.id, p.handle, salue);
    }
    attente = null;
    if (produit) dernierProduit = produit;
    const texte = remplir(choisir(intention.reponses, intention.id), {});
    return sortie('reponse', texte, intention.id, null, salue && intention.type !== 'conversation');
  }

  function decider(texte) {
    const bruts = jetons(texte);
    const trouve = detecter(bruts);
    const produit = trouve ? produits.get(trouve.handle) : null;
    const salue = bruts.some(m => SALUTS.has(m));
    let reste = bruts.filter((_, i) => !trouve?.indices.has(i));
    const sansSalut = reste.filter(m => !SALUTS.has(m));
    if (sansSalut.length) reste = sansSalut;
    const salueContenu = salue && sansSalut.length > 0;
    const termes = reste.map(voc.canon);

    if (attente?.type === 'modele' && produit) {
      const s = termes.length ? index.noter(termes)[0] : null;
      const cible = s && s.score >= base.seuils.reponse ? parId.get(s.id) : parId.get(attente.intention);
      return repondreA(cible, produit, salueContenu);
    }

    if (!termes.length) {
      if (produit) {
        dernierProduit = produit;
        attente = null;
        return sortie('produit-seul', remplir(choisir(base.textes.produitSeul, '_ps'), valeurs(produit)), null, produit.handle, false);
      }
      return repli(false);
    }

    const scores = index.noter(termes);

    if (attente?.type === 'precision') {
      const parmi = scores.filter(s => attente.candidats.includes(s.id));
      const [x, y] = parmi;
      if (x && x.score >= base.seuils.precision && (!y || x.score - y.score >= base.seuils.ecart)) {
        return repondreA(parId.get(x.id), produit, salueContenu);
      }
    }

    const [a, b] = scores;
    if (!a || a.score < base.seuils.reponse) return repli(salueContenu);
    if (b && b.score >= base.seuils.reponse && a.score - b.score < base.seuils.ecart) {
      const ia = parId.get(a.id);
      const ib = parId.get(b.id);
      if (ia.sujet && ib.sujet) {
        attente = { type: 'precision', candidats: [a.id, b.id] };
        if (produit) dernierProduit = produit;
        const t = remplir(choisir(base.textes.precision, '_precision'), { sujetA: ia.sujet, sujetB: ib.sujet });
        return sortie('precision', t, null, produit?.handle ?? null, false);
      }
    }
    return repondreA(parId.get(a.id), produit, salueContenu);
  }

  return {
    repondre(texte) {
      try {
        return decider(texte);
      } catch {
        return repli(false);
      }
    },
    accueil() {
      const p = produitPage ? produits.get(produitPage.handle) : null;
      const avecProduit = base.textes.accueil.filter(t => t.includes('{'));
      const liste = p && avecProduit.length ? avecProduit : base.textes.accueil.filter(t => !t.includes('{'));
      return remplir(choisir(liste.length ? liste : ['Bonjour.'], '_accueil'), p ? valeurs(p) : {});
    }
  };
}
```

- [ ] **Step 4: Vérifier le succès**

Run: `node --test "_Scripts/luckas/moteur.test.mjs"`
Expected: PASS (18 tests). Si « deux intentions à égalité » ou « hors sujet » échoue, imprimer `index.noter(...)` pour la question en cause et corriger la logique, pas les seuils du test.

- [ ] **Step 5: Lancer toute la suite**

Run: `node --test "_Scripts/luckas/*.test.mjs"`
Expected: PASS, 0 échec.

- [ ] **Step 6: Commit**

```bash
git add _Scripts/luckas/moteur.mjs _Scripts/luckas/moteur.test.mjs
git commit -m "feat(luckas): moteur de conversation (précision, modèle, contexte, repli)"
```

---

### Task 6: Lecture de la base Markdown et assemblage

**Files:**
- Create: `_Scripts/luckas/base.mjs`, `_Scripts/luckas/assembler.mjs`
- Test: `_Scripts/luckas/base.test.mjs`, `_Scripts/luckas/assembler.test.mjs`

**Interfaces:**
- Consumes: `typographier`, `motifsInterdits`, `remplir` (T4).
- Produces:
  - `lireBase(texte, fichier): { intentions, textes, familles }` (même forme d'intention que Task 5, plus `source: 'fichier:ligne'`) ;
  - `assembler({ fichiers: {nom, texte}[], produits, config }): { base, erreurs: string[], stats: { intentions, formulations, reponses, produits } }`, `base` ayant exactement la forme lue par `creerLuckas` (Task 5) ;
  - `textesAVerifier(base): string[]` : tous les textes qu'un client peut lire (réponses générales, textes spéciaux, réponses produit remplies pour chaque produit).

Format Markdown (documenté aussi dans le README de Task 8) :

```markdown
---
tags: [luckas]
---
# Titre libre (ignoré)
@type general            ← type par défaut des intentions du fichier (general | produit | conversation)

## livraison-delai       ← une intention
@sujet du délai de livraison
@champ dimensions        ← intentions produit seulement
- une formulation de la question
> une variante de réponse
>? une variante de réponse si le champ manque

## _repli                ← texte spécial : _repli, _precision, _modele, _produit-seul, _bonjour, _accueil
> Je n’ai pas la réponse…

## @familles
- livraison: livr*, expédi*, envoi
```

Lignes vides, `%% commentaire Obsidian %%` et titres `#` ignorés. Toute autre ligne est une erreur avec `fichier:ligne`.

- [ ] **Step 1: Écrire les tests qui échouent**

`_Scripts/luckas/base.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { lireBase } from './base.mjs';

const MD = `---
tags: [luckas]
---
# Livraison
@type general

## livraison-delai
@sujet du délai de livraison
- Quel est le délai de livraison ?
- je reçois quand
> Comptez 2 à 9 jours ouvrés.
> Entre 2 et 9 jours ouvrés.

%% note pour Raji %%

## _repli
> Je n’ai pas la réponse.

## _produit-seul
> Que voulez-vous savoir sur {designation} ?

## @familles
- livraison: livr*, expédi*, envoi
`;

test('lit intentions, textes et familles', () => {
  const b = lireBase(MD, 'x.md');
  assert.equal(b.intentions.length, 1);
  const i = b.intentions[0];
  assert.equal(i.id, 'livraison-delai');
  assert.equal(i.type, 'general');
  assert.equal(i.sujet, 'du délai de livraison');
  assert.equal(i.champ, null);
  assert.deepEqual(i.formulations, ['Quel est le délai de livraison ?', 'je reçois quand']);
  assert.deepEqual(i.reponses, ['Comptez 2 à 9 jours ouvrés.', 'Entre 2 et 9 jours ouvrés.']);
  assert.equal(i.source, 'x.md:7');
  assert.deepEqual(b.textes.repli, ['Je n’ai pas la réponse.']);
  assert.deepEqual(b.textes.produitSeul, ['Que voulez-vous savoir sur {designation} ?']);
  assert.deepEqual(b.familles, [{ canon: 'livraison', motifs: ['livr*', 'expédi*', 'envoi'] }]);
});

test('intention produit : @type, @champ et >?', () => {
  const b = lireBase('## produit-dimensions\n@type produit\n@champ dimensions\n- taille\n> {dimensions}\n>? Non communiqué.', 'p.md');
  const i = b.intentions[0];
  assert.equal(i.type, 'produit');
  assert.equal(i.champ, 'dimensions');
  assert.deepEqual(i.sinon, ['Non communiqué.']);
});

test('ligne inconnue : erreur avec fichier et ligne', () => {
  assert.throws(() => lireBase('## a\nblabla', 'f.md'), /f\.md:2/);
});
```

`_Scripts/luckas/assembler.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { assembler, textesAVerifier } from './assembler.mjs';

const CONFIG = { mail: 'contact@estrora.com', seuils: { reponse: 0.45, ecart: 0.1, precision: 0.25 } };
const SPECIAUX = `## _repli
> Je n'ai pas la réponse. Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées.
## _precision
> Vous parlez {sujetA} ou {sujetB} ?
## _modele
> Vous parlez de quel modèle ?
## _produit-seul
> Que voulez-vous savoir sur {designation} ?
## _bonjour
> Bonjour !
## _accueil
> Bonjour, je suis Luckas.
`;
const PRODUIT = `@type produit
## produit-dimensions
@sujet des dimensions
@champ dimensions
- quelles dimensions
- quelle taille
- combien de haut
> {Designation} mesure {dimensions}.
>? Je n'ai pas les mesures de {designation}.
`;
const PRODUITS = [
  { handle: 'a', nom: 'Atelier 27', designation: 'l’abat-jour Atelier 27', surnoms: ['atelier'], champs: { dimensions: '27 cm de diamètre' } },
  { handle: 'b', nom: 'Colonne 183', designation: 'la lampe Colonne 183', surnoms: ['colonne'], champs: {} }
];
const ok = (extra = '') => [{ nom: 'speciaux.md', texte: SPECIAUX }, { nom: 'produit.md', texte: PRODUIT + extra }];

test('base valide : aucune erreur, typographie appliquée', () => {
  const { base, erreurs, stats } = assembler({ fichiers: ok(), produits: PRODUITS, config: CONFIG });
  assert.deepEqual(erreurs, []);
  assert.equal(stats.intentions, 1);
  assert.equal(base.mail, 'contact@estrora.com');
  assert.ok(base.textes.repli[0].includes('n’ai'));
  assert.ok(base.textes.precision[0].endsWith(' ?'));
});

test('identifiant en double', () => {
  const { erreurs } = assembler({ fichiers: [...ok(), { nom: 'x.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /produit-dimensions/.test(e) && /double/.test(e)));
});

test('texte spécial manquant', () => {
  const { erreurs } = assembler({ fichiers: [{ nom: 'produit.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /_repli/.test(e)));
});

test('repli sans le mail', () => {
  const sansMail = SPECIAUX.replace('contact@estrora.com', 'nous');
  const { erreurs } = assembler({ fichiers: [{ nom: 's.md', texte: sansMail }, { nom: 'p.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /mail/.test(e)));
});

test('motif interdit avec son emplacement', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## produit-x\n@champ dimensions\n- a\n- b\n- c\n> Notre fournisseur dit {dimensions}.\n>? Non.'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /produit\.md:\d+/.test(e) && /revente/.test(e)));
});

test('gabarit qui ne se remplit pas pour un produit', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## produit-y\n@champ dimensions\n- a\n- b\n- c\n> {poids}\n>? Non.'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /poids/.test(e) && /Atelier 27/.test(e)));
});

test('intention produit avec champ mais sans réponse sinon', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## produit-z\n@champ dimensions\n- a\n- b\n- c\n> {dimensions}'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /produit-z/.test(e) && />\?/.test(e)));
});

test('moins de 3 formulations', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## general-w\n@type general\n- a\n> Oui.'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /general-w/.test(e) && /formulations/.test(e)));
});

test('textesAVerifier remplit les réponses produit pour chaque produit', () => {
  const { base } = assembler({ fichiers: ok(), produits: PRODUITS, config: CONFIG });
  const t = textesAVerifier(base);
  assert.ok(t.includes('L’abat-jour Atelier 27 mesure 27 cm de diamètre.'));
  assert.ok(t.includes('Je n’ai pas les mesures de la lampe Colonne 183.'));
  assert.ok(t.every(x => !x.includes('{')));
});
```

- [ ] **Step 2: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/base.test.mjs" "_Scripts/luckas/assembler.test.mjs"`
Expected: FAIL, modules introuvables.

- [ ] **Step 3: Écrire l'implémentation**

`_Scripts/luckas/base.mjs` :

```js
// Lit un fichier Markdown de la base de Luckas (format décrit dans Niches/luminaires/luckas/README.md).
const SPECIAUX = { repli: 'repli', precision: 'precision', modele: 'modele', 'produit-seul': 'produitSeul', bonjour: 'bonjour', accueil: 'accueil' };

export function lireBase(texte, fichier = '') {
  const res = { intentions: [], textes: {}, familles: [] };
  const lignes = texte.split(/\r?\n/);
  let typeDefaut = 'general';
  let cur = null;          // intention en cours
  let special = null;      // clé de texte spécial en cours
  let dansFamilles = false;
  let i = 0;
  if (lignes[0]?.trim() === '---') {
    i = 1;
    while (i < lignes.length && lignes[i].trim() !== '---') i++;
    i++;
  }
  for (; i < lignes.length; i++) {
    const l = lignes[i].trim();
    const ou = `${fichier}:${i + 1}`;
    if (!l || /^%%.*%%$/.test(l) || (/^#(?!#)/.test(l))) continue;
    let m;
    if ((m = l.match(/^##\s+(.+)$/))) {
      const titre = m[1].trim();
      cur = null; special = null; dansFamilles = false;
      if (titre === '@familles') dansFamilles = true;
      else if (titre.startsWith('_')) {
        special = SPECIAUX[titre.slice(1)];
        if (!special) throw new Error(`${ou} : texte spécial inconnu « ${titre} »`);
        res.textes[special] ??= [];
      } else {
        cur = { id: titre, type: typeDefaut, sujet: null, champ: null, formulations: [], reponses: [], sinon: [], source: ou };
        res.intentions.push(cur);
      }
    } else if ((m = l.match(/^@type\s+(general|produit|conversation)$/))) {
      if (cur) cur.type = m[1]; else typeDefaut = m[1];
    } else if ((m = l.match(/^@sujet\s+(.+)$/)) && cur) {
      cur.sujet = m[1].trim();
    } else if ((m = l.match(/^@champ\s+(\w+)$/)) && cur) {
      cur.champ = m[1];
    } else if ((m = l.match(/^-\s+(.+)$/)) && dansFamilles) {
      const [canon, motifs] = m[1].split(':');
      if (!motifs) throw new Error(`${ou} : famille sans « : »`);
      res.familles.push({ canon: canon.trim(), motifs: motifs.split(',').map(s => s.trim()).filter(Boolean) });
    } else if ((m = l.match(/^-\s+(.+)$/)) && cur) {
      cur.formulations.push(m[1].trim());
    } else if ((m = l.match(/^>\?\s*(.+)$/)) && cur) {
      cur.sinon.push(m[1].trim());
    } else if ((m = l.match(/^>\s*(.+)$/)) && (cur || special)) {
      if (cur) cur.reponses.push(m[1].trim()); else res.textes[special].push(m[1].trim());
    } else {
      throw new Error(`${ou} : ligne non reconnue « ${l} »`);
    }
  }
  return res;
}
```

`_Scripts/luckas/assembler.mjs` :

```js
// Assemble les fichiers de la base en un seul objet, applique la typographie et refuse tout défaut.
import { lireBase } from './base.mjs';
import { typographier } from './typographie.mjs';
import { motifsInterdits } from './lint.mjs';
import { remplir } from './gabarit.mjs';

const REQUIS = ['repli', 'precision', 'modele', 'produitSeul', 'bonjour', 'accueil'];

const typoChamps = champs => Object.fromEntries(Object.entries(champs ?? {}).map(([k, v]) =>
  [k, v == null ? null : Array.isArray(v) ? v.map(typographier) : typographier(v)]));

function valeursPossibles(p) {
  const base = { nom: p.nom, designation: p.designation };
  const listes = Object.entries(p.champs).filter(([, v]) => v != null).map(([k, v]) => [k, Array.isArray(v) ? v : [v]]);
  const n = Math.max(1, ...listes.map(([, v]) => v.length));
  return Array.from({ length: n }, (_, i) => ({ ...base, ...Object.fromEntries(listes.map(([k, v]) => [k, v[i % v.length]])) }));
}

export function assembler({ fichiers, produits, config }) {
  const erreurs = [];
  const base = { mail: config.mail, seuils: config.seuils, familles: [], textes: {}, intentions: [], produits: [] };
  const vus = new Map();

  for (const f of fichiers) {
    let lu;
    try { lu = lireBase(f.texte, f.nom); } catch (e) { erreurs.push(e.message); continue; }
    base.familles.push(...lu.familles);
    for (const [k, v] of Object.entries(lu.textes)) (base.textes[k] ??= []).push(...v.map(typographier));
    for (const i of lu.intentions) {
      if (vus.has(i.id)) erreurs.push(`${i.source} : identifiant en double « ${i.id} » (déjà en ${vus.get(i.id)})`);
      vus.set(i.id, i.source);
      base.intentions.push({ ...i, reponses: i.reponses.map(typographier), sinon: i.sinon.map(typographier), sujet: i.sujet && typographier(i.sujet) });
    }
  }

  base.produits = produits.map(p => ({ ...p, designation: typographier(p.designation), champs: typoChamps(p.champs) }));

  for (const k of REQUIS) if (!base.textes[k]?.length) erreurs.push(`texte spécial manquant : _${k === 'produitSeul' ? 'produit-seul' : k}`);
  for (const t of base.textes.repli ?? []) if (!t.includes(config.mail)) erreurs.push(`_repli : le mail ${config.mail} manque dans « ${t} »`);

  for (const i of base.intentions) {
    if (i.formulations.length < 3) erreurs.push(`${i.source} : « ${i.id} » a ${i.formulations.length} formulations (minimum 3)`);
    if (!i.reponses.length) erreurs.push(`${i.source} : « ${i.id} » n’a aucune réponse`);
    if (i.type === 'produit' && i.champ && !i.sinon.length) erreurs.push(`${i.source} : « ${i.id} » a un @champ mais aucune réponse >?`);
    for (const t of [...i.reponses, ...i.sinon]) {
      for (const r of motifsInterdits(t)) erreurs.push(`${i.source} : « ${i.id} » contient un motif interdit (${r}) : « ${t} »`);
    }
    if (i.type !== 'produit') {
      for (const t of i.reponses) { try { remplir(t, {}); } catch (e) { erreurs.push(`${i.source} : « ${i.id} » ${e.message}`); } }
      continue;
    }
    for (const p of base.produits) {
      for (const v of valeursPossibles(p)) {
        const manque = i.champ && v[i.champ] == null;
        for (const t of manque ? i.sinon : i.reponses) {
          try { remplir(t, v); } catch (e) { erreurs.push(`${i.source} : « ${i.id} » pour ${p.nom} : ${e.message}`); }
        }
      }
    }
  }
  for (const [k, liste] of Object.entries(base.textes)) {
    for (const t of liste) for (const r of motifsInterdits(t)) erreurs.push(`_${k} contient un motif interdit (${r}) : « ${t} »`);
  }
  for (const p of base.produits) {
    for (const [k, v] of Object.entries(p.champs)) {
      for (const t of [v].flat().filter(Boolean)) for (const r of motifsInterdits(t)) erreurs.push(`produit ${p.nom}, champ ${k} : motif interdit (${r})`);
    }
  }

  const stats = {
    intentions: base.intentions.length,
    formulations: base.intentions.reduce((n, i) => n + i.formulations.length, 0),
    reponses: base.intentions.reduce((n, i) => n + i.reponses.length + i.sinon.length, 0),
    produits: base.produits.length
  };
  base.intentions = base.intentions.map(({ source, ...i }) => i);
  return { base, erreurs, stats };
}

const EXEMPLES = { designation: 'la lampe Atelier', nom: 'Atelier', sujetA: 'du délai de livraison', sujetB: 'des frais de livraison' };

export function textesAVerifier(base) {
  const out = new Set(Object.values(base.textes).flat().map(t => remplir(t, EXEMPLES)));
  for (const i of base.intentions) {
    if (i.type !== 'produit') { i.reponses.forEach(t => out.add(t)); continue; }
    for (const p of base.produits) {
      for (const v of valeursPossibles(p)) {
        const manque = i.champ && v[i.champ] == null;
        for (const t of manque ? i.sinon : i.reponses) { try { out.add(remplir(t, v)); } catch { /* signalé par assembler */ } }
      }
    }
  }
  return [...out];
}
```

- [ ] **Step 4: Vérifier le succès**

Run: `node --test "_Scripts/luckas/base.test.mjs" "_Scripts/luckas/assembler.test.mjs"`
Expected: PASS (12 tests).

- [ ] **Step 5: Commit**

```bash
git add _Scripts/luckas/base.* _Scripts/luckas/assembler.*
git commit -m "feat(luckas): lecture de la base Markdown et assemblage contrôlé"
```

---

### Task 7: Orthographe, compilateur et banc de mesure

**Files:**
- Create: `_Scripts/luckas/orthographe-macos.js`, `_Scripts/luckas/orthographe.mjs`, `_Scripts/luckas/compiler.mjs`, `_Scripts/luckas/banc.mjs`
- Test: `_Scripts/luckas/orthographe.test.mjs`, `_Scripts/luckas/banc.test.mjs`

**Interfaces:**
- Consumes: `assembler`, `textesAVerifier` (T6), `creerLuckas` (T5).
- Produces:
  - `motsDe(texte): string[]` (mots uniques, élisions « l’ d’ qu’ » retirées) ; `fautesMacOS(mots, listeBlanche = []): Promise<string[]>` ; `fautesLanguageTool(textes, { fetch }): Promise<{ texte, message, extrait }[]>` ;
  - `lireBanc(texte): { tours: string[], attendu: string, produit: string | null, page: string | null }[]` et `evaluer(base, cas): { total, bons, echecs }` dans `banc.mjs` ;
  - CLI `node _Scripts/luckas/compiler.mjs <dossier> [--sans-grammaire]` (code 1 si erreur) ;
  - CLI `node _Scripts/luckas/banc.mjs <dossier>` (code 1 si taux < 90 % ou si une question attendue en repli reçoit une réponse).
- `config.json` (dans le dossier) : `{ "mail", "seuils", "listeBlanche": string[], "sortie": "chemin relatif du JSON" }`.

Format du banc (`banc/questions.md`) : une ligne par cas, `- question => attendu`. `attendu` vaut un identifiant d'intention, `repli`, `precision` ou `modele`. Suffixes facultatifs : `#handle` (produit attendu dans la sortie) et `@handle` (produit de la page). Plusieurs tours : `- tour 1 || tour 2 => attendu` (seule la dernière sortie est jugée).

- [ ] **Step 1: Écrire les tests qui échouent**

`_Scripts/luckas/orthographe.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { motsDe, fautesMacOS, fautesLanguageTool } from './orthographe.mjs';

test('motsDe retire les élisions et garde les mots composés', () => {
  assert.deepEqual(motsDe('L’abat-jour n’est pas fourni, jusqu’à 9 jours.'), ['abat-jour', 'est', 'pas', 'fourni', 'à', 'jours']);
});

test('fautesMacOS repère les fautes et respecte la liste blanche', { skip: process.platform !== 'darwin' }, async () => {
  const f = await fautesMacOS(['livraizon', 'ampoule', 'Estrora', 'suspention'], ['Estrora']);
  assert.deepEqual(f.sort(), ['livraizon', 'suspention']);
});

test('fautesLanguageTool rattache chaque erreur à son texte', async () => {
  const faux = async () => ({ ok: true, json: async () => ({ matches: [
    { offset: 10, length: 2, message: 'Accord', rule: { issueType: 'grammar' } },
    { offset: 0, length: 3, message: 'Style', rule: { issueType: 'style' } }
  ] }) });
  const r = await fautesLanguageTool(['Bonjour.', 'Ils est là.'], { fetch: faux });
  assert.deepEqual(r, [{ texte: 'Ils est là.', message: 'Accord', extrait: 'Il' }]);
});
```

Le texte envoyé est `'Bonjour.' + '\n\n' + 'Ils est là.'` : le second texte commence à l'offset 10, d'où l'extrait `'Il'`. Le match `issueType: 'style'` est ignoré.

`_Scripts/luckas/banc.test.mjs` :

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { lireBanc, evaluer } from './banc.mjs';

test('lireBanc : tours, attendu, produit et page', () => {
  assert.deepEqual(lireBanc('# titre\n- elle fait combien ? => produit-dimensions #atelier-27 @atelier-27\n- quelle taille || l’atelier => produit-dimensions\n- des voitures ? => repli'), [
    { tours: ['elle fait combien ?'], attendu: 'produit-dimensions', produit: 'atelier-27', page: 'atelier-27' },
    { tours: ['quelle taille', 'l’atelier'], attendu: 'produit-dimensions', produit: null, page: null },
    { tours: ['des voitures ?'], attendu: 'repli', produit: null, page: null }
  ]);
});

test('evaluer compte les bons et liste les échecs', () => {
  const base = {
    mail: 'm@x.fr', seuils: { reponse: 0.45, ecart: 0.1, precision: 0.25 }, familles: [],
    textes: { repli: ['Écrivez à m@x.fr.'], precision: ['{sujetA} ou {sujetB} ?'], modele: ['Quel modèle ?'], produitSeul: ['{designation} ?'], bonjour: ['Bonjour !'], accueil: ['Bonjour.'] },
    intentions: [{ id: 'retour', type: 'general', sujet: null, champ: null, formulations: ['délai de retour', 'retourner', 'renvoyer un article'], reponses: ['14 jours.'], sinon: [] }],
    produits: []
  };
  const r = evaluer(base, lireBanc('- délai de retour ? => retour\n- vous vendez des pizzas => repli\n- délai de retour => repli'));
  assert.equal(r.total, 3);
  assert.equal(r.bons, 2);
  assert.equal(r.echecs.length, 1);
  assert.equal(r.echecs[0].obtenu, 'retour');
});
```

- [ ] **Step 2: Vérifier l'échec**

Run: `node --test "_Scripts/luckas/orthographe.test.mjs" "_Scripts/luckas/banc.test.mjs"`
Expected: FAIL, modules introuvables.

- [ ] **Step 3: Écrire l'implémentation**

`_Scripts/luckas/orthographe-macos.js` (JXA, lancé par `osascript -l JavaScript`) :

```js
// Correcteur français intégré à macOS : reçoit des mots en arguments, renvoie ceux qu'il ne connaît pas.
// Vérification mot par mot : checkSpellingOfStringStartingAt reboucle au début d'une phrase et ne finirait jamais.
ObjC.import('AppKit');
function run(argv) {
  const sc = $.NSSpellChecker.sharedSpellChecker;
  sc.setLanguage('fr');
  return JSON.stringify(argv.filter(w => sc.checkSpellingOfStringStartingAt(w, 0).length > 0));
}
```

`_Scripts/luckas/orthographe.mjs` :

```js
// Deux filets : le correcteur de macOS (hors ligne, mot par mot) et LanguageTool (accords, grammaire).
// Seuls nos propres textes partent vers LanguageTool, jamais un message de client.
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';

const exec = promisify(execFile);
const SCRIPT = fileURLToPath(new URL('./orthographe-macos.js', import.meta.url));

export function motsDe(texte) {
  const sans = String(texte).replace(/\b(?:jusqu|lorsqu|puisqu|quoiqu|qu|[cdjlmnst])[’']/gi, ' ');
  return [...new Set(sans.match(/\p{L}+(?:-\p{L}+)*/gu) ?? [])];
}

export async function fautesMacOS(mots, listeBlanche = []) {
  const blanc = new Set(listeBlanche.map(m => m.toLowerCase()));
  const liste = [...new Set(mots)].filter(m => !blanc.has(m.toLowerCase()));
  const fautes = [];
  for (let i = 0; i < liste.length; i += 300) {
    const { stdout } = await exec('osascript', ['-l', 'JavaScript', SCRIPT, ...liste.slice(i, i + 300)]);
    fautes.push(...JSON.parse(stdout));
  }
  return fautes;
}

export async function fautesLanguageTool(textes, { fetch: f = globalThis.fetch } = {}) {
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
      if (!['misspelling', 'grammar'].includes(m.rule?.issueType)) continue;
      let k = debuts.length - 1;
      while (k > 0 && debuts[k] > m.offset) k--;
      resultats.push({ texte: l[k], message: m.message, extrait: texte.slice(m.offset, m.offset + m.length) });
    }
    if (lots.length > 1) await new Promise(r => setTimeout(r, 3500));
  }
  return resultats;
}
```

`_Scripts/luckas/banc.mjs` :

```js
#!/usr/bin/env node
// Mesure le taux de bonnes réponses de Luckas sur des questions écrites à part de la base.
// Lancer : node _Scripts/luckas/banc.mjs Niches/luminaires/luckas
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { creerLuckas } from './moteur.mjs';

export function lireBanc(texte) {
  const cas = [];
  for (const ligne of texte.split(/\r?\n/)) {
    const m = ligne.trim().match(/^-\s+(.+?)\s+=>\s+(\S+)((?:\s+[#@]\S+)*)\s*$/);
    if (!m) continue;
    const suffixes = m[3].trim().split(/\s+/).filter(Boolean);
    cas.push({
      tours: m[1].split('||').map(s => s.trim()),
      attendu: m[2],
      produit: suffixes.find(s => s.startsWith('#'))?.slice(1) ?? null,
      page: suffixes.find(s => s.startsWith('@'))?.slice(1) ?? null
    });
  }
  return cas;
}

export function evaluer(base, cas) {
  const echecs = [];
  for (const c of cas) {
    const l = creerLuckas(base, { produitPage: c.page ? { handle: c.page } : null, alea: () => 0 });
    let r;
    for (const t of c.tours) r = l.repondre(t);
    const obtenu = ['repli', 'precision', 'modele'].includes(r.type) ? r.type : r.intention;
    const bon = obtenu === c.attendu && (!c.produit || r.produit === c.produit);
    if (!bon) echecs.push({ ...c, obtenu, produitObtenu: r.produit, texte: r.texte });
  }
  return { total: cas.length, bons: cas.length - echecs.length, echecs };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const dossier = process.argv[2];
  const config = JSON.parse(fs.readFileSync(path.join(dossier, 'config.json'), 'utf8'));
  const base = JSON.parse(fs.readFileSync(path.resolve(dossier, config.sortie), 'utf8'));
  const cas = lireBanc(fs.readFileSync(path.join(dossier, 'banc/questions.md'), 'utf8'));
  const r = evaluer(base, cas);
  for (const e of r.echecs) console.log(`✗ ${e.tours.join(' || ')}\n   attendu ${e.attendu}${e.produit ? ' #' + e.produit : ''}, obtenu ${e.obtenu}${e.produitObtenu ? ' #' + e.produitObtenu : ''} : « ${e.texte} »`);
  const taux = r.bons / r.total;
  const repliRate = r.echecs.filter(e => e.attendu === 'repli').length;
  console.log(`\n${r.bons}/${r.total} bonnes réponses (${(taux * 100).toFixed(1)} %), ${repliRate} question(s) hors base qui ont reçu une réponse.`);
  if (taux < 0.9 || repliRate > 0) process.exit(1);
}
```

`_Scripts/luckas/compiler.mjs` :

```js
#!/usr/bin/env node
// Compile la base de Luckas : Markdown + produits → JSON lu par le navigateur.
// Lancer : node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas [--sans-grammaire]
import fs from 'node:fs';
import path from 'node:path';
import { assembler, textesAVerifier } from './assembler.mjs';
import { motsDe, fautesMacOS, fautesLanguageTool } from './orthographe.mjs';

const dossier = process.argv[2];
const sansGrammaire = process.argv.includes('--sans-grammaire');
if (!dossier) { console.error('Usage : node _Scripts/luckas/compiler.mjs <dossier> [--sans-grammaire]'); process.exit(2); }

const config = JSON.parse(fs.readFileSync(path.join(dossier, 'config.json'), 'utf8'));
const produits = JSON.parse(fs.readFileSync(path.join(dossier, 'produits.json'), 'utf8'));
const dossierBase = path.join(dossier, 'base');
const fichiers = fs.readdirSync(dossierBase).filter(f => f.endsWith('.md')).sort()
  .map(nom => ({ nom, texte: fs.readFileSync(path.join(dossierBase, nom), 'utf8') }));

const { base, erreurs, stats } = assembler({ fichiers, produits, config });

const textes = textesAVerifier(base);
const blanche = [...config.listeBlanche, ...produits.flatMap(p => motsDe(`${p.nom} ${(p.surnoms ?? []).join(' ')}`))];
const fautes = await fautesMacOS(textes.flatMap(motsDe), blanche);
for (const f of fautes) erreurs.push(`orthographe : « ${f} » (dans « ${textes.find(t => motsDe(t).includes(f))} »)`);

if (!sansGrammaire) {
  try {
    for (const g of await fautesLanguageTool(textes)) {
      if (blanche.some(b => b.toLowerCase() === g.extrait.toLowerCase())) continue;
      erreurs.push(`grammaire : ${g.message} « ${g.extrait} » dans « ${g.texte} »`);
    }
  } catch (e) {
    erreurs.push(`grammaire non vérifiée (${e.message}) : relancer, ou --sans-grammaire pour un essai local`);
  }
}

console.log(`${stats.intentions} intentions, ${stats.formulations} formulations, ${stats.reponses} réponses, ${stats.produits} produits.`);
if (erreurs.length) {
  for (const e of erreurs) console.error(`✗ ${e}`);
  console.error(`\n${erreurs.length} erreur(s) : rien n’est écrit.`);
  process.exit(1);
}
const sortie = path.resolve(dossier, config.sortie);
fs.writeFileSync(sortie, JSON.stringify({ version: new Date().toISOString(), ...base }));
console.log(`Écrit : ${sortie} (${(fs.statSync(sortie).size / 1024).toFixed(0)} Ko)`);
```

- [ ] **Step 4: Vérifier le succès**

Run: `node --test "_Scripts/luckas/orthographe.test.mjs" "_Scripts/luckas/banc.test.mjs"`
Expected: PASS (5 tests). Si `fautesMacOS` renvoie aussi `ampoule`, vérifier que `sc.setLanguage('fr')` est bien appliqué (la liste `availableLanguages` doit contenir `fr`).

- [ ] **Step 5: Commit**

```bash
git add _Scripts/luckas/orthographe* _Scripts/luckas/compiler.mjs _Scripts/luckas/banc.*
git commit -m "feat(luckas): orthographe, compilateur et banc de mesure"
```

---

### Task 8: Données produit et squelette de la base

**Files:**
- Create: `Niches/luminaires/luckas/extraire_produits.py`
- Create: `Niches/luminaires/luckas/produits-live.json` (sortie du script)
- Create: `Niches/luminaires/luckas/produits.json`
- Create: `Niches/luminaires/luckas/config.json`
- Create: `Niches/luminaires/luckas/README.md`
- Create: `Niches/luminaires/luckas/base/00-speciaux.md`, `Niches/luminaires/luckas/base/01-vocabulaire.md`

**Interfaces:**
- Produces: `produits.json` = tableau `{ handle, nom, designation, surnoms, champs }` pour **chaque produit actif** du store ; `champs` a exactement ces clés (valeur `null` si l'information n'est pas sourcée) : `resume`, `type`, `dimensions`, `matiere`, `coloris`, `contenu`, `ampoule`, `installation`, `branchement`, `lumiere`, `variateur`, `salleDeBain`, `exterieur`, `entretien`, `poids`, `cable`, `piece`, `origine`. Chaque valeur est une **phrase complète** en voix client qui nomme le produit (ou une liste de 2 phrases équivalentes), car les gabarits de Task 10 l'affichent telle quelle avec `> {champ}`.

- [ ] **Step 1: Écrire l'extracteur (lecture seule)**

`Niches/luminaires/luckas/extraire_produits.py` :

```python
#!/usr/bin/env python3
"""Lit les produits actifs d'Estrora (Admin API, lecture seule) pour nourrir la base de Luckas.

Usage :
    bash _Scripts/shopify_token.sh
    python3 Niches/luminaires/luckas/extraire_produits.py
Écrit Niches/luminaires/luckas/produits-live.json.
"""
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "build-media"))
from swap_galet_media import gql  # noqa: E402

Q = """
query($apres:String){ products(first:50, after:$apres, query:"status:active"){
  pageInfo{ hasNextPage endCursor }
  nodes{ handle title productType descriptionHtml onlineStoreUrl
    options{ name values }
    metafields(first:50, namespace:"custom"){ nodes{ key type value } } } } }
"""

produits, apres = [], None
while True:
    d = gql(Q, {"apres": apres})["products"]
    for n in d["nodes"]:
        n["metafields"] = {m["key"]: m["value"] for m in n["metafields"]["nodes"]}
        produits.append(n)
    if not d["pageInfo"]["hasNextPage"]:
        break
    apres = d["pageInfo"]["endCursor"]

(ICI / "produits-live.json").write_text(json.dumps(produits, ensure_ascii=False, indent=2))
print("%d produits actifs écrits dans produits-live.json" % len(produits))
```

Run: `bash _Scripts/shopify_token.sh && python3 Niches/luminaires/luckas/extraire_produits.py`
Expected: `16 produits actifs écrits dans produits-live.json` (le nombre réel fait foi ; le noter).

- [ ] **Step 2: Écrire `produits.json`**

Pour chaque produit de `produits-live.json`, une entrée. Sources, dans cet ordre : la fiche en ligne (titre, description, métachamps `custom.*`, options), puis l'objet du même produit dans `Niches/luminaires/produits/products.data.mjs` ou `products.aliexpress.mjs` (champs `specs`, `carton`, `pose`, `installSteps`, `installNote`, `details`, `faqs`, `bulbLine`, `colors`, `sizes`, `unknowns`). Règles :
- `nom` = nom court affiché (« Atelier 27 »), `designation` = article + type + nom (« l’abat-jour Atelier 27 », « la lampe Colonne 183 »), `surnoms` = mots seuls qu'un client utiliserait, jamais un mot courant de la langue qui désigne autre chose (« lin », « nuage » seul est accepté seulement s'il n'est pas un nom commun utilisé dans d'autres questions).
- Une information listée dans `unknowns` ou « non communiquée » vaut `null`.
- Récrire en voix client : jamais « le fournisseur annonce », dire « annoncé compatible E27 » ou le fait lui-même s'il est vérifié.
- `origine` : le pays de fabrication indiqué sur la fiche, dit simplement (« L’abat-jour Atelier 27 est fabriqué en Chine. »). Gate HALAL : l'origine se dit vraie si on la demande.
- `prix` n'est jamais dans `produits.json` : il vient de la page (Task 11).

Exemple d'entrée complète (Atelier 27, depuis `products.data.mjs`) :

```json
{
  "handle": "<handle lu dans produits-live.json>",
  "nom": "Atelier 27",
  "designation": "l’abat-jour Atelier 27",
  "surnoms": ["atelier"],
  "champs": {
    "resume": "L’abat-jour Atelier 27 est un dôme en métal de 27 cm de diamètre, dans l’esprit des lampes d’atelier, proposé en neuf coloris. Il se monte sur un kit de suspension à douille E27.",
    "type": "L’abat-jour Atelier 27 est un abat-jour seul, à monter sur un kit de suspension.",
    "dimensions": "L’abat-jour Atelier 27 mesure 27 cm de diamètre. Sa hauteur n’est pas communiquée.",
    "matiere": "L’abat-jour Atelier 27 est en métal peint.",
    "coloris": "L’abat-jour Atelier 27 existe en jaune, gris, rose, kaki, noir et blanc, tout noir, blanc, bleu et vert.",
    "contenu": "Le colis contient l’abat-jour Atelier 27 seul. Le câble, la rosace, la douille et l’ampoule ne sont pas fournis.",
    "ampoule": "L’ampoule n’est pas fournie avec l’abat-jour Atelier 27. Prévoyez une ampoule à culot E27, sur un kit de suspension E27.",
    "installation": "L’abat-jour Atelier 27 se monte sur la bague d’un kit de suspension E27. Coupez le courant au disjoncteur avant toute intervention, puis suivez la notice du kit.",
    "branchement": "L’abat-jour Atelier 27 n’a aucune partie électrique : c’est le kit de suspension qui se raccorde au plafond, en 230 V. Si vous n’êtes pas à l’aise, faites appel à un électricien.",
    "lumiere": "La lumière de l’abat-jour Atelier 27 dépend de l’ampoule choisie. Le dôme est ouvert vers le bas : selon l’angle, l’ampoule peut se voir.",
    "variateur": null,
    "salleDeBain": null,
    "exterieur": null,
    "entretien": "Un chiffon doux et sec suffit pour l’abat-jour Atelier 27. Évitez les produits abrasifs sur la peinture.",
    "poids": null,
    "cable": "L’abat-jour Atelier 27 est vendu sans câble : la longueur dépend du kit de suspension que vous choisissez.",
    "piece": "L’abat-jour Atelier 27 trouve sa place au-dessus d’un îlot de cuisine, d’une table de salle à manger ou dans une entrée.",
    "origine": "L’abat-jour Atelier 27 est fabriqué en Chine."
  }
}
```

Run: `node -e "const p=require('./Niches/luminaires/luckas/produits.json');const live=require('./Niches/luminaires/luckas/produits-live.json');const h=new Set(p.map(x=>x.handle));const manque=live.filter(x=>!h.has(x.handle)).map(x=>x.handle);console.log(p.length,'produits ; manquants :',manque)"`
Expected: autant de produits que `produits-live.json`, `manquants : []`.

- [ ] **Step 3: Écrire `config.json`**

```json
{
  "mail": "contact@estrora.com",
  "seuils": { "reponse": 0.45, "ecart": 0.1, "precision": 0.25 },
  "listeBlanche": ["Estrora", "Luckas", "E27", "E14", "GU10", "LED", "IP44", "IP65", "USB", "Liège"],
  "sortie": "../theme/assets/luckas-base.json"
}
```

- [ ] **Step 4: Écrire les textes spéciaux**

`Niches/luminaires/luckas/base/00-speciaux.md` :

```markdown
---
tags: [luckas]
---
# Textes spéciaux de Luckas

## _accueil
> Bonjour, je suis Luckas. Une question sur {designation}, sa livraison ou son installation ?
> Bonjour, ici Luckas. Je vous renseigne volontiers sur {designation}. Que voulez-vous savoir ?
> Bonjour, je suis Luckas. Je peux vous renseigner sur nos luminaires, la livraison ou une commande.

## _bonjour
> Bonjour !
> Bonjour à vous !

## _repli
> Je n'ai pas la réponse à cette question. Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées.
> Là, je préfère ne pas vous répondre au hasard. Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées.

## _precision
> Vous parlez {sujetA} ou {sujetB} ?
> Pour être sûr de bien vous répondre : vous parlez {sujetA} ou {sujetB} ?

## _modele
> Vous parlez de quel modèle ?
> Avec plaisir. Pour quel modèle ?

## _produit-seul
> Que voulez-vous savoir sur {designation} ?
> Bien sûr. Qu'aimeriez-vous savoir sur {designation} ?
```

- [ ] **Step 5: Écrire le vocabulaire (familles de mots)**

`Niches/luminaires/luckas/base/01-vocabulaire.md` : une section `## @familles`, une ligne par famille, motifs **sans accent ou avec** (ils sont normalisés), préfixe de 4 lettres minimum. Familles obligatoires (compléter si Task 9 ou 10 en révèle d'autres) :

```markdown
---
tags: [luckas]
---
# Familles de mots

## @familles
- livraison: livr*, expedi*, envoi*, envoy*, acheminement, transporteur*
- colis: colis, paquet*, carton*
- recevoir: recevoir, recoi*, recu, recue, recus, arrive*, arrivee*
- retour: retour*, renvo*, rendre, rends, restitu*
- remboursement: rembours*
- echange: echang*
- annulation: annul*
- commande: command*, achat*, achete*, acheter
- paiement: paie*, paye*, payer, paiement*, reglement*, regler, carte*, paypal
- facture: factur*
- garantie: garanti*
- ampoule: ampoul*, bulbe*, culot*
- dimension: dimension*, taille*, mesur*, grandeur*, format*
- hauteur: hauteur*, haut, haute, hauts, hautes, grand, grande
- largeur: largeur*, large*, diametre*
- couleur: couleur*, coloris, teinte*
- matiere: matiere*, matériau*, materiau*, fabrique en
- installation: install*, monte*, montage*, monter, pose*, poser, fix*
- electricien: electricien*, electricite, electrique*, branch*, raccord*, cabl*
- prix: prix, tarif*, cout*, coute*, couter, cher*
- stock: stock*, disponib*, rupture*
- contact: contact*, joindre, appeler, telephon*, mail, ecrire
- humain: humain*, conseill*, vendeur*, personne*, quelqu
- robot: robot*, bot, ia, automat*, machine*, programme*
- salle: sdb, salle de bain
- variateur: variat*, dimm*, intensit*
- lumiere: lumi*, eclair*, lumens, eclairage*
```

- [ ] **Step 6: Écrire le README pour Raji**

`Niches/luminaires/luckas/README.md` : en français simple, sans wikilink (fichier de niche). Contenu exact :

```markdown
# Luckas, l'assistant du chat Estrora

Luckas répond dans le chat du site à partir des fichiers du dossier `base/`. Il n'invente rien : une question qu'il ne trouve pas part vers contact@estrora.com.

## Ajouter une réponse

1. Ouvrir le fichier du bon thème dans `base/` (livraison, commande, retours, marque, produit, conseil, conversation).
2. Ajouter un bloc :

    ## identifiant-court
    @sujet du sujet en quelques mots   (sert quand Luckas hésite : « Vous parlez du … ou de … ? »)
    - une façon de poser la question
    - une autre façon (en mettre 20 ou plus : SMS, fautes, tournures belges)
    > La réponse, en phrases simples.
    > Une deuxième façon de dire la même chose.

3. Ajouter 3 questions de test dans `banc/questions.md`, écrites autrement que dans la base.
4. Lancer, depuis le dossier Ecom Brain :

    node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas
    node _Scripts/luckas/banc.mjs Niches/luminaires/luckas

5. Si tout passe, demander à Claude de pousser `luckas-base.json` sur le thème.

## Règles

- Jamais de « — », jamais « fournisseur », jamais « n'hésitez pas », pas d'émoji.
- Une donnée produit inconnue reste inconnue : on ne l'écrit pas.
- Les produits : leurs faits sont dans `produits.json`. Une valeur `null` fait répondre « je n'ai pas l'information » avec le mail.
- `questions-sans-source.md` liste les questions fréquentes auxquelles personne n'a encore donné de réponse vraie : c'est là que tes réponses sont les plus utiles.
```

- [ ] **Step 7: Vérifier la compilation partielle**

Run: `node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas --sans-grammaire`
Expected: aucune erreur de format ni d'orthographe sur les textes spéciaux et les champs produit (les intentions viennent aux Tasks 9 et 10 ; 0 intention est accepté ici). Corriger chaque faute signalée dans `produits.json` ; ajouter à `listeBlanche` seulement un nom propre ou un sigle.

- [ ] **Step 8: Commit**

```bash
git add Niches/luminaires/luckas/extraire_produits.py Niches/luminaires/luckas/produits-live.json Niches/luminaires/luckas/produits.json Niches/luminaires/luckas/config.json Niches/luminaires/luckas/README.md Niches/luminaires/luckas/base/00-speciaux.md Niches/luminaires/luckas/base/01-vocabulaire.md
git commit -m "feat(luckas): faits produit sourcés, textes spéciaux et vocabulaire"
```

---

### Task 9: Base générale (livraison, commande, retours, marque, conversation)

**Files:**
- Create: `Niches/luminaires/luckas/base/10-livraison.md`, `11-commande.md`, `12-retours.md`, `13-marque.md`, `20-conversation.md`
- Create: `Niches/luminaires/luckas/questions-sans-source.md`

**Interfaces:**
- Consumes: format de Task 6, familles de Task 8.
- Produces: intentions `general` et `conversation` listées ci-dessous, avec ces identifiants exacts (le banc de Task 12 s'y réfère).

Sources autorisées, et seulement elles : les pages en ligne `Niches/luminaires/build-legal/pages/politique-d-expedition.html`, `politique-de-retour-et-remboursement.html`, `conditions-generales-de-vente.html`, `coordonnees.html`, `mentions-legales.html` ; `Niches/luminaires/BRIEF NICHE.md` § 0 (marque) ; `Niches/luminaires/Banque de verbatims (2026-09-08).md` (formulations réelles des acheteurs, pas des faits). Faits clés déjà lus : préparation 1 à 2 jours ouvrés, acheminement 1 à 7 jours ouvrés, total 2 à 9 jours ouvrés ; livraison France et Belgique ; livraison offerte sans minimum ; mail de confirmation puis mail d'expédition avec numéro de suivi ; rétractation 14 jours à compter de la réception, sans motif ; retour gratuit ; article complet, neuf, facture jointe ; colis abîmé ou défaut : échange ou remboursement, mail avec photos ; remboursement sur le moyen de paiement d'origine sous 14 jours au plus après réception et inspection ; formulaire de rétractation en annexe des CGV ; service client du lundi au vendredi de 9 h à 18 h ; mail contact@estrora.com ; téléphone 0467 07 95 75 ; Estrora est basée à Liège, en Belgique. Moyens de paiement, facture, modification et annulation de commande : lire les CGV avant d'écrire.

Règles d'écriture (chaque réponse) :
- 1 à 3 phrases, ton d'un vendeur attentionné, vouvoiement, aucune formule de centre d'appel, aucun « — ».
- 2 à 4 variantes `>` qui disent exactement la même chose.
- Aucune information hors sources. Si une question fréquente n'a pas de réponse sourcée, ne pas créer l'intention : l'ajouter à `questions-sans-source.md` (une ligne : la question, et ce qu'il faudrait savoir).
- 20 à 40 formulations `-` par intention : langage soigné, oral, SMS (« c combien », « ya », « jsp »), fautes fréquentes (« livraizon », « remboursser »), tournures belges (« endéans », « septante »), questions très courtes (« délai ? », « livraison gratuite ? »). Une formulation ne doit pas pouvoir répondre à une autre intention.
- `@sujet` sur chaque intention `general`, au format « du … », « des … », « de la … », « d’un … » (il complète « Vous parlez … ? »).

Intentions à écrire (identifiant : ce qu'elle couvre) :

`10-livraison.md` (`@type general`) :
- `livraison-delai` : délai total, « je reçois quand »
- `livraison-preparation` : délai avant expédition
- `livraison-frais` : prix de la livraison, livraison gratuite
- `livraison-pays` : pays livrés, « vous livrez en Suisse / au Luxembourg / dans les DOM » (réponse : France et Belgique seulement)
- `livraison-suivi` : numéro de suivi, où est mon colis
- `livraison-transporteur` : quel transporteur
- `livraison-adresse` : changer l'adresse après commande (écrire au mail, au plus vite)
- `livraison-abime` : colis abîmé à la réception

`11-commande.md` (`@type general`) :
- `commande-confirmation` : pas reçu le mail de confirmation (vérifier les indésirables, puis écrire au mail)
- `commande-modifier`, `commande-annuler` : selon les CGV
- `commande-paiement-moyens`, `commande-paiement-securise` : selon les CGV et le checkout Shopify
- `commande-facture` : selon les CGV
- `commande-disponibilite` : « est-ce en stock ? » (si l'ajout au panier est actif sur la fiche, le produit est disponible)
- `commande-comment` : comment commander (choisir le modèle et la variante, ajouter au panier, payer)

`12-retours.md` (`@type general`) :
- `retour-delai`, `retour-frais`, `retour-conditions`, `retour-procedure`, `retour-formulaire`
- `remboursement-delai`, `remboursement-moyen`
- `echange`
- `produit-defectueux`
- `garantie-legale` : garantie légale de conformité de 2 ans (droit européen), sans garantie commerciale en plus

`13-marque.md` (`@type general`) :
- `marque-qui` : qui est Estrora (BRIEF § 0, 2 phrases)
- `marque-ou` : où êtes-vous basés (Liège, Belgique ; vente en ligne)
- `marque-contact` : mail et téléphone
- `marque-horaires` : lundi au vendredi, 9 h à 18 h

`20-conversation.md` (`@type conversation`, pas de `@sujet`) :
- `salut` : bonjour, salut, bonsoir, coucou
- `ca-va` : comment ça va (répondre brièvement puis revenir au client)
- `merci`
- `au-revoir`
- `ok` : ok, d'accord, ça marche, parfait
- `robot` : tu es un robot, une IA, un humain ? (réponse vraie : l'assistant virtuel d'Estrora, qui répond aux questions courantes ; pour parler à l'équipe, le mail)
- `humain` : je veux parler à quelqu'un, un conseiller, un vrai vendeur (le mail et le téléphone aux horaires)
- `nom` : comment tu t'appelles
- `compliment` : super, génial, top, merci beaucoup c'est clair
- `mecontent` : réponse inutile, vous ne comprenez rien, c'est nul (excuse brève, le mail)
- `insulte` : grossièretés (réponse calme et brève, le mail)
- `attente` : attendez, une seconde, je reviens

- [ ] **Step 1: Lire les sources** (pages légales, CGV, BRIEF § 0, banque de verbatims) et noter dans `questions-sans-source.md` chaque question fréquente sans réponse vraie.

- [ ] **Step 2: Écrire les cinq fichiers.**

- [ ] **Step 3: Compiler**

Run: `node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas`
Expected: `0 erreur`, environ 50 intentions et 1 000 formulations ou plus. Corriger chaque faute, chaque motif interdit et chaque remarque de grammaire signalés ; relancer jusqu'à zéro.

- [ ] **Step 4: Relecture humaine de 20 réponses tirées au hasard** : ton, vérité, pas de répétition entre variantes. Corriger.

- [ ] **Step 5: Commit**

```bash
git add Niches/luminaires/luckas/base/1*.md Niches/luminaires/luckas/base/20-conversation.md Niches/luminaires/luckas/questions-sans-source.md
git commit -m "feat(luckas): base générale et conversation"
```

---

### Task 10: Base produit et conseils

**Files:**
- Create: `Niches/luminaires/luckas/base/30-produit.md`, `Niches/luminaires/luckas/base/31-conseil.md`

**Interfaces:**
- Consumes: champs de `produits.json` (Task 8).
- Produces: une intention `produit` par champ, identifiant `produit-<champ>` en kebab-case (`produit-resume`, `produit-type`, `produit-dimensions`, `produit-matiere`, `produit-coloris`, `produit-contenu`, `produit-ampoule`, `produit-installation`, `produit-branchement`, `produit-lumiere`, `produit-variateur`, `produit-salle-de-bain`, `produit-exterieur`, `produit-entretien`, `produit-poids`, `produit-cable`, `produit-piece`, `produit-origine`), plus `produit-prix` ; et des intentions `general` de conseil.

Gabarit de chaque intention produit (exemple complet ; les 18 autres suivent le même modèle avec leur champ) :

```markdown
## produit-ampoule
@sujet de l’ampoule
@champ ampoule
- l'ampoule est fournie ?
- y a une ampoule avec
- ya l ampoul avec ?
- ampoule incluse
- quelle ampoule il faut
- elle prend quel culot
- c'est du E27 ou du E14
- faut acheter l'ampoule à part ?
- quel type d'ampoule
- compatible LED ?
> {ampoule}
>? Je n'ai pas l'information sur l'ampoule de {designation}. Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées.
```

`produit-prix` (le prix ne vient que de la page) :

```markdown
## produit-prix
@sujet du prix
@champ prix
- c'est combien
- quel est le prix
- ça coûte combien
- combien elle coûte
- prix ?
- c'est cher ?
> {Designation} est à {prix}.
> Le prix de {designation} est de {prix}.
>? Le prix de {designation} est indiqué sur sa fiche, juste au-dessus du bouton d'ajout au panier.
```

Règles : `> {champ}` seul en réponse (le champ est déjà une phrase complète). 20 à 40 formulations par intention, **sans nom de produit dedans** (le produit est repéré à part). Aucune formulation commune à deux intentions.

`31-conseil.md` (`@type general`, avec `@sujet`) : uniquement des repères d'éclairage établis, formulés avec prudence (« en général », « on compte souvent »), jamais une promesse sur un produit :
- `conseil-hauteur-suspension` : hauteur d'une suspension au-dessus d'une table (environ 60 à 80 cm entre le plateau et le bas du luminaire)
- `conseil-diametre-table` : diamètre d'une suspension selon la table (repère courant : environ la moitié à deux tiers de la largeur de la table)
- `conseil-temperature` : blanc chaud (2 700 à 3 000 K) pour salon et chambre, plus neutre (3 500 à 4 000 K) pour cuisine et bureau
- `conseil-culot` : différence E27 et E14
- `conseil-electricien` : faut-il un électricien (raccordement en 230 V au plafond : couper le disjoncteur ; en cas de doute, un électricien)
- `conseil-plusieurs-suspensions` : aligner plusieurs suspensions au-dessus d'un îlot (espacement régulier, souvent 60 à 80 cm entre les centres)
- `conseil-choisir` : quelle lampe choisir pour une pièce (renvoyer vers les questions de taille et de pièce, et au mail pour un conseil personnalisé)

- [ ] **Step 1: Écrire `30-produit.md` (19 intentions) et `31-conseil.md` (7 intentions).**

- [ ] **Step 2: Compiler**

Run: `node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas`
Expected: `0 erreur`. Chaque gabarit est rempli pour chaque produit ; une erreur « Valeur manquante » indique un `>?` absent ou un champ mal nommé.

- [ ] **Step 3: Contrôle de vérité** : pour 3 produits pris au hasard, relire les 19 réponses produit rendues (`textesAVerifier`) contre la fiche en ligne. Une différence = corriger `produits.json`.

- [ ] **Step 4: Commit**

```bash
git add Niches/luminaires/luckas/base/30-produit.md Niches/luminaires/luckas/base/31-conseil.md
git commit -m "feat(luckas): réponses produit et conseils d'éclairage"
```

---

### Task 11: Interface du chat

**Files:**
- Create: `_Scripts/luckas/widget/ui.mjs`, `_Scripts/luckas/widget/entree.mjs`, `_Scripts/luckas/widget/construire.mjs`
- Create: `Niches/luminaires/theme/snippets/estrora-luckas.liquid`
- Create: `Niches/luminaires/theme/assets/luckas.js` (produit par `construire.mjs`)
- Modify: `Niches/luminaires/theme/layout/theme.liquid` (une ligne, après `{% render 'estrora-cookies' %}`)
- Test: `Niches/luminaires/build-theme/test_luckas.mjs`

**Interfaces:**
- Consumes: `creerLuckas` (T5), `delaiFrappe`, `decouper` (T4), `luckas-base.json` (T7 à T10).
- Produces: `window.Luckas.demarrer({ racine: HTMLElement, base, produitPage, alea?, attendre? })`. Le snippet lit le produit de la page dans `<script type="application/json" data-lk-page>`.

- [ ] **Step 1: Lire le style du bouton d'achat** dans `Niches/luminaires/theme/sections/estrora-fiche.liquid` (règles `.estrora-buy__cta` : fond, couleur, police, casse, espacement des lettres, hauteur) et la hauteur de `.estrora-barre`. Le bouton « Envoyer » du chat reprend **exactement** ces valeurs ; l'onglet se place à `hauteur de la barre + 12 px` du bas quand la barre est visible.

- [ ] **Step 2: Écrire le banc d'interface qui échoue**

`Niches/luminaires/build-theme/test_luckas.mjs`, sur le modèle de `test_popup_cookies.mjs` (page locale, horloge Playwright, aucune requête vers la boutique). Il sert une page qui contient : une `.e-ck` avec `data-ouvert`, une `.estrora-barre` visible de la hauteur lue au Step 1, le snippet dont les balises Liquid sont remplacées (`{{ 'luckas.js' | asset_url | json }}` → `"/luckas.js"`, `{{ 'luckas-base.json' | asset_url | json }}` → `"/base.json"`, le bloc `data-lk-page` → `{"handle":"atelier-27"}`), le bundle `luckas.js`, et une base de test (celle de `moteur.test.mjs`, typographiée). Vérifications, chacune avec un `console.log('✓ …')` et `process.exit(1)` au premier échec :
1. l'onglet est caché tant que `.e-ck[data-ouvert]` existe, visible après retrait de l'attribut ;
2. sur mobile (390 × 844), le rectangle de l'onglet ne chevauche pas celui de `.estrora-barre` ;
3. clic sur l'onglet : la fenêtre s'ouvre, le focus est dans le champ, l'en-tête contient « Luckas » et « assistant virtuel » ;
4. l'accueil n'apparaît pas avant 1,5 s, « Luckas écrit… » est visible pendant l'attente, l'accueil est affiché à 9 s au plus ;
4 bis. l'accueil nomme le produit de la page (« l’abat-jour Atelier 27 ») ;
5. « elle fait quelle taille ? » → réponse « L’abat-jour Atelier 27 mesure 27 cm de diamètre. » (produit de la page) ;
6. deux questions envoyées coup sur coup pendant que Luckas tape → deux réponses, dans l'ordre ;
7. une question hors base → la réponse contient un lien `mailto:contact@estrora.com?subject=…&body=…` dont le corps contient la question ;
8. aucun élément `button` dans le fil de messages ;
9. Échap ferme la fenêtre et rend le focus à l'onglet ;
10. rechargement de la page puis réouverture : l'historique est revenu (`sessionStorage`), et `document.cookie` comme `localStorage` sont vides de toute clé `luckas` ;
11. aucune requête réseau hors du serveur local.

Run: `node Niches/luminaires/build-theme/test_luckas.mjs`
Expected: FAIL (snippet et bundle absents).

- [ ] **Step 3: Écrire l'interface**

`_Scripts/luckas/widget/ui.mjs` :

```js
// Interface du chat : file d'attente des questions, indicateur de frappe, historique de la visite.
import { creerLuckas } from '../moteur.mjs';
import { delaiFrappe, decouper } from '../rythme.mjs';

const MAIL = /[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g;
const CLE = 'luckas-fil';

export function demarrer({ racine, base, produitPage = null, alea = Math.random, attendre = ms => new Promise(r => setTimeout(r, ms)) }) {
  const luckas = creerLuckas(base, { produitPage, alea });
  const fil = racine.querySelector('[data-lk-fil]');
  const frappe = racine.querySelector('[data-lk-frappe]');
  const form = racine.querySelector('[data-lk-form]');
  const champ = racine.querySelector('[data-lk-champ]');
  const file = [];
  let occupe = false;
  let historique = [];
  const nomPage = produitPage ? base.produits.find(p => p.handle === produitPage.handle)?.nom ?? '' : '';

  const lire = () => { try { return JSON.parse(sessionStorage.getItem(CLE) || '[]'); } catch { return []; } };
  const sauver = () => { try { sessionStorage.setItem(CLE, JSON.stringify(historique.slice(-60))); } catch { /* navigation privée */ } };

  function afficher({ qui, texte, question = '', produit = '' }) {
    const li = document.createElement('li');
    li.className = `e-lk__msg e-lk__msg--${qui}`;
    if (qui === 'client') li.textContent = texte;
    else {
      let pos = 0;
      for (const m of texte.matchAll(MAIL)) {
        li.append(texte.slice(pos, m.index));
        const a = document.createElement('a');
        const sujet = produit ? `Question sur ${produit}` : 'Question pour Estrora';
        a.href = `mailto:${m[0]}?subject=${encodeURIComponent(sujet)}&body=${encodeURIComponent(question ? `${question}\n\n` : '')}`;
        a.textContent = m[0];
        li.append(a);
        pos = m.index + m[0].length;
      }
      li.append(texte.slice(pos));
    }
    fil.append(li);
    fil.scrollTop = fil.scrollHeight;
  }

  function ajouter(msg) { historique.push(msg); sauver(); afficher(msg); }

  async function dire(texte, contexte = {}) {
    const morceaux = decouper(texte);
    for (let k = 0; k < morceaux.length; k++) {
      frappe.hidden = false;
      const d = delaiFrappe(morceaux[k], alea);
      await attendre(k === 0 ? d : Math.round(d * 0.6));
      frappe.hidden = true;
      ajouter({ qui: 'luckas', texte: morceaux[k], ...contexte });
    }
  }

  async function traiter() {
    if (occupe) return;
    occupe = true;
    while (file.length) {
      const question = file.shift();
      const r = luckas.repondre(question);
      const produit = (r.produit ? base.produits.find(p => p.handle === r.produit)?.nom : null) ?? nomPage;
      await dire(r.texte, { question, produit });
    }
    occupe = false;
  }

  form.addEventListener('submit', e => {
    e.preventDefault();
    const q = champ.value.trim();
    if (!q) return;
    champ.value = '';
    ajouter({ qui: 'client', texte: q });
    file.push(q);
    traiter();
  });

  historique = lire();
  if (historique.length) historique.forEach(afficher);
  else dire(luckas.accueil());
}
```

`_Scripts/luckas/widget/entree.mjs` :

```js
import { demarrer } from './ui.mjs';
window.Luckas = { demarrer };
```

`_Scripts/luckas/widget/construire.mjs` :

```js
#!/usr/bin/env node
// Construit le bundle navigateur : node _Scripts/luckas/widget/construire.mjs <sortie.js>
import { build } from 'esbuild';
import { fileURLToPath } from 'node:url';

const sortie = process.argv[2];
if (!sortie) { console.error('Usage : node _Scripts/luckas/widget/construire.mjs <sortie.js>'); process.exit(2); }
await build({
  entryPoints: [fileURLToPath(new URL('./entree.mjs', import.meta.url))],
  bundle: true, format: 'iife', minify: true, target: ['es2020'], outfile: sortie, legalComments: 'none'
});
console.log(`Écrit : ${sortie}`);
```

Run: `node _Scripts/luckas/widget/construire.mjs Niches/luminaires/theme/assets/luckas.js`
Expected: `Écrit : …/luckas.js`, moins de 30 Ko.

- [ ] **Step 4: Écrire le snippet**

`Niches/luminaires/theme/snippets/estrora-luckas.liquid`. Structure obligatoire (les valeurs de style marquées « Step 1 » viennent de la lecture du Step 1 ; les autres sont fixées ici) :

```liquid
{%- comment -%}
  Luckas, l'assistant du chat (2026-10-11). Moteur et base chargés au premier clic seulement.
  Aucun cookie, aucun appel extérieur. Spec : docs/superpowers/specs/2026-10-11-luckas-assistant-estrora-design.md
{%- endcomment -%}
{%- if template.name == 'product' -%}
  <script type="application/json" data-lk-page>{"handle":{{ product.handle | json }}{%- if product.selected_or_first_available_variant.price > 0 -%},"prix":{{ product.selected_or_first_available_variant.price | money | json }}{%- endif -%}}</script>
{%- endif -%}
<style>
  .e-lk-onglet { position: fixed; right: 16px; bottom: 16px; z-index: 40; border: 1px solid currentColor; border-radius: 0;
    background: rgb(var(--color-background, 255 255 255)); color: inherit; font: inherit; padding: 10px 14px; cursor: pointer; }
  html:has(.estrora-barre:not([hidden])) .e-lk-onglet { bottom: calc(/* hauteur Step 1 */ 72px + 12px); }
  .e-lk { position: fixed; right: 16px; bottom: 16px; z-index: 41; width: min(380px, calc(100vw - 32px)); height: min(560px, calc(100dvh - 32px));
    display: flex; flex-direction: column; background: rgb(var(--color-background, 255 255 255)); border: 1px solid rgb(0 0 0 / .15); border-radius: 0; }
  .e-lk[hidden], .e-lk-onglet[hidden] { display: none; }
  .e-lk__tete { display: flex; align-items: center; gap: 12px; padding: 14px 16px; border-bottom: 1px solid rgb(0 0 0 / .1); }
  .e-lk__nom { margin: 0; font-weight: 600; }
  .e-lk__statut { margin: 0; font-size: 12px; opacity: .65; }
  .e-lk__fermer { margin-left: auto; background: none; border: 0; font-size: 22px; line-height: 1; cursor: pointer; color: inherit; }
  .e-lk__fil { flex: 1; overflow-y: auto; list-style: none; margin: 0; padding: 16px; display: flex; flex-direction: column; gap: 10px; }
  .e-lk__msg { max-width: 85%; padding: 10px 12px; line-height: 1.45; border: 1px solid rgb(0 0 0 / .1); border-radius: 0; }
  .e-lk__msg--client { align-self: flex-end; background: rgb(0 0 0 / .04); }
  .e-lk__msg--luckas { align-self: flex-start; }
  .e-lk__msg a { text-decoration: underline; }
  .e-lk__frappe { margin: 0 16px 8px; font-size: 13px; opacity: .65; }
  .e-lk__saisie { display: flex; border-top: 1px solid rgb(0 0 0 / .1); }
  .e-lk__saisie input { flex: 1; min-width: 0; border: 0; padding: 14px 16px; font: inherit; }
  .e-lk__envoyer { /* copie exacte de .estrora-buy__cta, Step 1 */ border-radius: 0; }
  @media (max-width: 749px) { .e-lk { right: 0; bottom: 0; width: 100vw; height: 100dvh; border: 0; } }
</style>
<button type="button" class="e-lk-onglet" data-lk-ouvrir aria-haspopup="dialog" hidden>Une question ?</button>
<div class="e-lk" role="dialog" aria-modal="false" aria-labelledby="e-lk-nom" data-lk hidden>
  <div class="e-lk__tete">
    <div><p class="e-lk__nom" id="e-lk-nom">Luckas</p><p class="e-lk__statut">assistant virtuel</p></div>
    <button type="button" class="e-lk__fermer" data-lk-fermer aria-label="Fermer la conversation">×</button>
  </div>
  <ol class="e-lk__fil" data-lk-fil aria-live="polite"></ol>
  <p class="e-lk__frappe" data-lk-frappe hidden>Luckas écrit…</p>
  <form class="e-lk__saisie" data-lk-form>
    <label class="visually-hidden" for="e-lk-champ">Votre message</label>
    <input id="e-lk-champ" data-lk-champ autocomplete="off" maxlength="500" placeholder="Écrivez votre message">
    <button type="submit" class="e-lk__envoyer">Envoyer</button>
  </form>
</div>
<script>
  (function () {
    var onglet = document.querySelector('[data-lk-ouvrir]');
    var boite = document.querySelector('[data-lk]');
    if (!onglet || !boite) return;
    var pret = null;
    function majOnglet() { onglet.hidden = !!document.querySelector('.e-ck[data-ouvert]') || !boite.hidden; }
    new MutationObserver(majOnglet).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['data-ouvert'] });
    majOnglet();
    function charger() {
      if (pret) return pret;
      var page = document.querySelector('[data-lk-page]');
      pret = Promise.all([
        new Promise(function (ok, ko) {
          var s = document.createElement('script');
          s.src = {{ 'luckas.js' | asset_url | json }}; s.onload = ok; s.onerror = ko; document.head.appendChild(s);
        }),
        fetch({{ 'luckas-base.json' | asset_url | json }}).then(function (r) { return r.json(); })
      ]).then(function (res) {
        window.Luckas.demarrer({ racine: boite, base: res[1], produitPage: page ? JSON.parse(page.textContent) : null });
      });
      return pret;
    }
    function ouvrir() { boite.hidden = false; majOnglet(); charger(); boite.querySelector('[data-lk-champ]').focus(); }
    function fermer() { boite.hidden = true; majOnglet(); onglet.focus(); }
    onglet.addEventListener('click', ouvrir);
    boite.querySelector('[data-lk-fermer]').addEventListener('click', fermer);
    boite.addEventListener('keydown', function (e) { if (e.key === 'Escape') fermer(); });
  })();
</script>
```

Ajouter dans `Niches/luminaires/theme/layout/theme.liquid`, juste après `{% render 'estrora-cookies' %}` (Luckas n'existe que sur les fiches produit) :

```liquid
    {%- if template.name == 'product' -%}{%- render 'estrora-luckas' -%}{%- endif -%}
```

- [ ] **Step 5: Vérifier le succès**

Run: `node _Scripts/luckas/widget/construire.mjs Niches/luminaires/theme/assets/luckas.js && node Niches/luminaires/build-theme/test_luckas.mjs`
Expected: 12 lignes `✓`, code de sortie 0.

- [ ] **Step 6: Commit**

```bash
git add _Scripts/luckas/widget Niches/luminaires/theme/snippets/estrora-luckas.liquid Niches/luminaires/theme/assets/luckas.js Niches/luminaires/theme/layout/theme.liquid Niches/luminaires/build-theme/test_luckas.mjs
git commit -m "feat(luckas): interface du chat, rythme de frappe et banc hors ligne"
```

---

### Task 12: Banc de questions et réglage des seuils

**Files:**
- Create: `Niches/luminaires/luckas/banc/questions.md`
- Modify: `Niches/luminaires/luckas/config.json` (seuils), fichiers `base/*.md` (formulations manquantes)
- Create: `Niches/luminaires/theme/assets/luckas-base.json` (sortie du compilateur)

**Interfaces:**
- Consumes: CLI `compiler.mjs` et `banc.mjs` (T7), base complète (T8 à T10).

- [ ] **Step 1: Écrire le banc, sans regarder les formulations de la base**

`banc/questions.md`, au moins 300 cas : 3 par intention, écrits autrement que dans la base (autre vocabulaire, autre ordre, fautes différentes) ; 30 cas `=> repli` (hors sujet : autres produits, météo, politique, questions de luminaires auxquelles la base n'a pas de réponse vraie) ; 20 cas à deux tours (`modele` puis nom du produit, `precision` puis réponse) ; 30 cas produit avec `@handle` (produit de la page) et 30 avec le nom du produit dans la phrase et `#handle`. Inclure les questions réelles de `Banque de verbatims (2026-09-08).md`.

- [ ] **Step 2: Mesurer**

Run: `node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas && node _Scripts/luckas/banc.mjs Niches/luminaires/luckas`
Expected au premier passage : un taux et une liste d'échecs.

- [ ] **Step 3: Corriger dans cet ordre, puis remesurer**
1. Échec par mot inconnu : ajouter le mot à une famille de `01-vocabulaire.md` ou une formulation à l'intention.
2. Deux intentions qui se volent des questions : rendre leurs formulations plus distinctes.
3. Seulement ensuite, ajuster `seuils.reponse` (entre 0,35 et 0,6) et `seuils.ecart` (entre 0,05 et 0,15) dans `config.json`. Une question hors base qui reçoit une réponse est plus grave qu'une question de la base qui part en repli : en cas de conflit, monter le seuil.

Ne jamais modifier le banc pour le faire passer. Ne jamais copier une question du banc dans la base : écrire une formulation voisine.

- [ ] **Step 4: Atteindre la cible**

Run: `node _Scripts/luckas/banc.mjs Niches/luminaires/luckas`
Expected: taux ≥ 90 %, `0 question(s) hors base qui ont reçu une réponse`, code de sortie 0.

- [ ] **Step 5: Lancer toute la suite**

Run: `node --test "_Scripts/luckas/*.test.mjs" && node Niches/luminaires/build-theme/test_luckas.mjs`
Expected: PASS partout.

- [ ] **Step 6: Commit**

```bash
git add Niches/luminaires/luckas Niches/luminaires/theme/assets/luckas-base.json
git commit -m "feat(luckas): banc de questions, seuils réglés, base compilée"
```

---

### Task 13: Mise en ligne (bloquée jusqu'au « je t'autorise » de Raji)

**Files:**
- Aucun fichier local nouveau. Écritures sur le thème Shopify.

**Interfaces:**
- Consumes: `estrora-luckas.liquid`, `luckas.js`, `luckas-base.json`, `theme.liquid` (T11, T12) ; `Niches/luminaires/build-theme/push_theme_file.py` (options `--lire`, `--ecrire <fichier> <local> [--dry-run]`, `--theme <id>`).

- [ ] **Step 1: Obtenir l'autorisation écrite de Raji** pour écrire dans le thème. Sans elle, s'arrêter ici et le lui dire.

- [ ] **Step 2: Vérifier qu'aucun autre chat n'est actif.** `theme.liquid` appelle `{% render 'chat-drawer' %}` : lire ce snippet sur le thème en ligne (`push_theme_file.py --lire snippets/chat-drawer.liquid`) et vérifier que Shopify Inbox n'affiche pas déjà une bulle. Si oui, demander à Raji de la désactiver dans l'admin (Canaux de vente > Inbox).

- [ ] **Step 3: Dupliquer le thème publié** (mutation `themeDuplicate`, nom « Estrora — Luckas (essai) »), noter son identifiant.

- [ ] **Step 4: Relire `layout/theme.liquid` en ligne** (`--lire layout/theme.liquid`) et vérifier qu'il est identique à la copie locale avant d'y ajouter la ligne `render 'estrora-luckas'`. S'il diffère, reporter la ligne dans la version en ligne, pas l'inverse.

- [ ] **Step 5: Pousser sur la copie, en `--dry-run` puis pour de vrai** : `snippets/estrora-luckas.liquid`, `assets/luckas.js`, `assets/luckas-base.json`, `layout/theme.liquid`, chacun avec `--theme <id de la copie>`.

- [ ] **Step 6: Vérifier en aperçu** (`https://estrora.com/?preview_theme_id=<id>` puis une fiche produit), sur ordinateur et en 390 × 844 : onglet caché sous le bandeau cookies puis visible ; onglet au-dessus de la barre collante ; dix questions réelles (livraison, retour, ampoule de la fiche, dimensions d'un autre produit cité par son nom, « tu es un robot ? », une question hors sujet) ; lien mail ; aucune requête réseau autre que `luckas.js` et `luckas-base.json` à l'ouverture. Limiter les requêtes (voir la règle sur les 429 d'Estrora).

- [ ] **Step 7: Pousser sur le thème publié** les quatre fichiers, puis vérifier une fiche produit en ligne, puis supprimer la copie (`themeDelete`).

- [ ] **Step 8: Noter la mise en ligne** dans `📜 Journal sessions.md` et dans la ligne Estrora de `🗂️ DASHBOARD.md` (texte simple, sans wikilink vers un fichier de cerveau).

# Cortex, maquette mobile 390 px : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** les 21 écrans routés de la maquette Cortex V3 ont une version 390 px avec barre d'onglets en bas, visible sur le canvas à côté du bureau, sans changer un pixel du bureau.

**Architecture:** règles `@media` ajoutées dans chaque planche `.dc.html` (seuil 900 px des pages, 760 px de `Sidebar`) ; `Sidebar` porte la nav mobile ; 21 enveloppes `<Page>Mobile.dc.html` importent la page à 390 px. Vérification par rendu local headless.

**Tech Stack:** Claude Design (fichiers `project/*.dc.html`, runtime `dc-runtime.js`), Python 3 + `_Scripts/cdp_headless.py`, Pillow.

**Spec:** `docs/superpowers/specs/2026-11-16-cortex-mobile-design.md`

## Global Constraints

- Canvas : https://claude.ai/artifact/4ZP1p6xsGnLcy3kpnX6F6F. Copie de travail `C=$S/artifact-files/1cd0c881-cf50-4902-9492-00aa798c8030` avec `S=/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/2a5db708-7fc4-44f5-bed4-dd8802662ffa/scratchpad`. On n'édite que `$C/project/*.dc.html` et `$C/project/canvas.json`.
- Écrans : Main, Niches, Niche, NouvelleNiche, Actions, Recherche, Campagne, Produit, Performance, Contenu, Relecture, Google, Meta, Creas, Serie, Assistant, AssistantNouveau, Reglages, Compte, Equipe, Connexion.
- Bureau intouché : capture 1440 avant et après identique (différence Pillow `getbbox()` = `None`). Toute règle nouvelle vit dans un `@media (max-width:900px)` (pages) ou `(max-width:760px)` (`Sidebar`), ou cible une classe qui n'a aucun effet au-dessus.
- 390 px : `document.documentElement.scrollWidth` ≤ 390 ; aucun élément visible dont le bord droit dépasse 390, sauf dans un conteneur à `overflow-x: auto`.
- Inline gagne sur classe : une règle mobile qui écrase un `style=""` porte `!important`.
- Texte : zéro tiret cadratin ; € collé au nombre par U+00A0 ; aucune note explicative ajoutée dans une carte.
- Pas de nouvelle donnée inventée : le contenu des planches ne change pas, seule la mise en page.

## Review Focus

- Menu du store et menu compte ouverts à 390 px : ils doivent s'afficher en entier, pas coupés par l'`overflow: clip` de l'enveloppe de la barre. Assertion au Task 1.
- Bas de page : le dernier élément de `main` doit finir au-dessus de la barre d'onglets. Assertion `bas_libre` au Task 0, vérifiée sur chaque écran.
- Page de la feuille Menu (Google, Réglages…) : l'onglet Menu est actif et l'entrée surlignée dans la feuille. Assertion au Task 1.
- Fenêtre (pop-up) ouverte à 390 px (Réglages, Équipe) : pleine largeur, boutons visibles. Assertion au Task 5.
- Mascotte animée de l'Assistant : la comparaison 1440 tourne avec `prefers-reduced-motion: reduce`, sinon faux écart.

---

### Task 0: Banc de rendu local

**Files:**
- Create: `$S/cortex-mobile/rendu.py`, `$S/cortex-mobile/base1440/*.png`
- Create: `$C/project/support.js` (copie de `artifact-type/dc-runtime.js`), `$C/_blob/d3f772fade5cd41b6bb077e19fc305e8`, `$C/_blob/76f446f701401814f2f7e590862b2bb2`

**Interfaces:**
- Produces: `python3 $S/cortex-mobile/rendu.py <Page,Page,…> <largeur> [--port N] [--base DIR] [--sortie DIR] [--clic "<sélecteur>"]` ; serveur `python3 -m http.server 8790` lancé dans `$C`, pages sur `http://localhost:8790/project/<Page>.dc.html`. Sortie par page, une ligne JSON : `{"page","largeur","hauteur","scrollWidth","debords":[...],"bas_libre":bool,"diff_base":null|[x0,y0,x1,y1]}` et `<sortie>/<Page>-<largeur>.png` pleine page.

- [ ] **Step 1:** `Artifact read` des chemins `artifact-type/dc-runtime.js` (copié en `$C/project/support.js`) et des deux assets par leur id (copiés sous `$C/_blob/<id>`). Lancer le serveur en arrière-plan.
- [ ] **Step 2:** écrire `rendu.py` sur `Chrome(port, profile neuf)` de `cdp_headless.py` : `emulate(largeur, 900, dpr=1, mobile=False)`, `Emulation.setEmulatedMedia` avec `prefers-reduced-motion: reduce`, `goto` attente 6 s, `--clic` optionnel (`element.click()` puis 1 s), hauteur = `scrollHeight`, re-`emulate` à cette hauteur, capture. `debords` = éléments visibles avec `getBoundingClientRect().right > largeur + 0.5` sans ancêtre à `overflow-x` `auto|scroll|hidden|clip`. `bas_libre` = vrai si pas de `.sb-tabs` visible, sinon bas du dernier descendant visible de `main` ≤ haut de `.sb-tabs`. `diff_base` = `ImageChops.difference(...).getbbox()` contre `<base>/<Page>-<largeur>.png` si `--base`.
- [ ] **Step 3:** contrôle du banc : `rendu.py Niches 1440 --sortie $S/cortex-mobile/base1440` rend `scrollWidth` 1440 et une capture où l'on voit la barre latérale et les 4 cartes (lecture de l'image). Puis les 21 écrans à 1440 dans `base1440`, et une seconde passe identique avec `--base base1440` : `diff_base` `null` partout (le banc est déterministe). Sinon corriger la cause (police pas chargée, animation) avant d'aller plus loin.
- [ ] **Step 4:** état avant travaux : les 21 écrans à 390 dans `$S/cortex-mobile/avant390/`, tableau des `scrollWidth` et nombre de `debords` gardé pour le rapport final.

### Task 1: Barre latérale mobile

**Files:**
- Modify: `$C/project/Sidebar.dc.html` (helmet, markup, `renderVals`)
- Modify: les 20 planches qui importent `Sidebar` : ajouter `class="sbw"` au `div` `style="flex: 1 0 248px; min-width: 0; display: flex; background: #fbfbfb; border-right: 1px solid #edeff3; overflow: clip"` (une seule occurrence par fichier, `sed` exact).

**Interfaces:**
- Produces: classes `.sb-top` (barre du haut), `.sb-tabs` (barre d'onglets, `position: fixed; bottom: 0`), `.sb-sheet` (feuille Menu), `.sbw` (enveloppe), état `menu` dans `Sidebar`. Hauteur de la barre d'onglets : 64 px + `env(safe-area-inset-bottom)`, exposée en `--sb-tabs-h` sur `:root` sous 760 px. Les pages ne référencent que `.sbw` et `--sb-tabs-h`.

Contenu sous 760 px :
- Barre du haut : logo + « Cortex », bouton store compact (point de couleur + nom, chevron), avatar 34 px « R » qui ouvre le menu compte vers le bas (règle `.sb-compte [role="menu"]` existante). Liens verticaux `.sb-nav` cachés.
- Onglets, dans cet ordre : Accueil (`Main.dc.html`, clé `accueil`), Niches (`niches`), Assistant (`assistant`, tuile dégradé `#9cfd00 → #00f537` comme le bureau), Actions (`actions`, pastille « 2 »), Menu (bouton). Chaque onglet : `min-height: 56px`, `flex: 1`, icône 22 px au-dessus d'un libellé 11 px ; actif = encre `#0f0f10` et trait vert de 3 px en haut, inactif `#6b7178`. Fond `#ffffff`, bordure haute `#edeff3`.
- Feuille Menu : voile `rgba(15,15,16,0.32)` + panneau blanc arrondi 20 px en haut, poignée, liste en lignes de 52 px avec les icônes du bureau : Recherche, Ventes, SEO & Contenu, Google, Meta, Créas, séparateur, Réglages, Mon compte, Équipe, séparateur, Se déconnecter en `#b42318`. Clic sur le voile ou un lien ferme.
- Onglet Menu actif quand `active` ∈ `recherche, performance, contenu, google, meta, creas, reglages` ; l'entrée correspondante a le fond `#f0fdf4`.
- Au-dessus de 760 px : `.sb-top`, `.sb-tabs`, `.sb-sheet` en `display: none !important` ; rien d'autre ne bouge.
- `.sbw` sous 760 px : `border-right: 0; overflow: visible; flex-basis: 100%` ; `.sbw ~ main` : `padding-bottom: calc(var(--sb-tabs-h) + 24px) !important`.

- [ ] **Step 1:** `rendu.py Main,Google 390 --sortie $S/cortex-mobile/t1` avant modification : noter `bas_libre` (attendu vrai, pas de barre) et l'absence de `.sb-tabs`.
- [ ] **Step 2:** implémenter dans `Sidebar.dc.html` puis le `sed` des 20 planches.
- [ ] **Step 3:** vérifier à 390 : sur Main, barre du haut ≤ 64 px de haut, `.sb-tabs` présente avec 5 cibles de hauteur ≥ 44, onglet Accueil actif, `bas_libre` vrai. Sur Google : onglet Menu actif ; avec `--clic` sur le bouton Menu, feuille visible avec 10 liens et l'entrée Google surlignée. Avec `--clic` sur le bouton store : la liste des 3 stores visible en entier (bord bas de la liste ≤ hauteur de page, pas coupée). Avec `--clic` sur l'avatar : les 4 entrées du menu compte visibles.
- [ ] **Step 4:** les 21 écrans à 1440 avec `--base base1440` : `diff_base` `null` partout. Lire les captures 390 de Main et Google.

### Tasks 2 à 5: écrans par groupe

Groupes (indépendants, exécutables en parallèle, chacun sur son port Chrome `9351 + n`) :
- **Task 2** : Main, Niches, Niche, NouvelleNiche, Actions.
- **Task 3** : Recherche, Campagne, Produit.
- **Task 4** : Performance, Contenu, Relecture, Google, Meta, Creas, Serie.
- **Task 5** : Assistant, AssistantNouveau, Reglages, Compte, Equipe, Connexion.

**Files:** Modify: le `@media (max-width:900px)` existant de chaque planche du groupe (en ajouter un seul s'il manque). Ajouter une classe sur un élément quand une règle doit l'atteindre ; ne rien changer d'autre au markup.

**Interfaces:**
- Consumes: `.sbw`, `--sb-tabs-h` (Task 1), `rendu.py` (Task 0).

Recette par écran :
1. Lire la capture `avant390/<Page>-390.png` et la ligne JSON : `scrollWidth`, `debords`.
2. Écrire les règles de la spec § « Règles par écran » : `h1.hd` à 30 px ; en-tête qui passe à la ligne, actions principales en pleine largeur ; `.seg`/`.tabs`/rangées de filtres en `overflow-x: auto; scrollbar-width: none; flex-wrap: nowrap; max-width: 100%` ; tableaux de 5 colonnes ou moins en cartes (`thead` caché, `tr` en carte, `td` en ligne libellé/valeur via `data-l` + `::before`) ; tableaux plus larges dans un conteneur `overflow-x: auto` avec `th:first-child, td:first-child { position: sticky; left: 0; background: #ffffff }` ; grilles en 1 colonne, indicateurs chiffrés en 2 ; fenêtres en feuille du bas (`align-items: flex-end`, largeur 100 %, rayon 20 px en haut).
3. `rendu.py <Page> 390 --sortie $S/cortex-mobile/apres390` : `scrollWidth` ≤ 390, `debords` vide, `bas_libre` vrai. Lire la capture : rien de tronqué, aucun texte sur 1 mot par ligne, CTA visibles.
4. `rendu.py <Page> 1440 --base $S/cortex-mobile/base1440` : `diff_base` `null`.

- [ ] **Step 1:** appliquer la recette à chaque écran du groupe.
- [ ] **Step 2:** Task 3 seulement : le classeur 28 colonnes défile à l'horizontale, première colonne restée visible après `scrollLeft = 400` sur son conteneur (`--clic` remplacé par un JS de défilement dans `rendu.py`, option `--js "<expression>"`).
- [ ] **Step 3:** Task 5 seulement : avec `--clic` sur le bouton + de Réglages et sur « Inviter » d'Équipe, la fenêtre fait la largeur de l'écran, ses boutons dans la page, `debords` vide.
- [ ] **Step 4:** rapport du groupe : par écran, `scrollWidth` avant/après, `debords` avant/après, hauteur 390 mesurée (servira au canvas), chemins des captures.

### Task 6: Enveloppes, canvas et publication

**Files:**
- Create: `$C/project/<Page>Mobile.dc.html` ×21, sur le gabarit Calinuage : `<title><titre> mobile</title>`, helmet avec le `<link>` Google Fonts des planches et `body{margin:0}`, `<dc-import name="<Page>" hint-size="390px,<h>px">`, `data-props` `{"$preview":{"width":390,"height":<h>}}`, `renderVals() { return {}; }`.
- Modify: `$C/project/canvas.json` (relu juste avant).

- [ ] **Step 1:** écrire les 21 enveloppes, `h` = hauteur 390 mesurée arrondie à la dizaine supérieure.
- [ ] **Step 2:** `canvas.json` : une entrée `boards` par enveloppe, `w` 390, `h`, `title` = titre bureau + « , mobile », `is_interactive` comme la page ; rangée unique à `y` = bas du canvas actuel + 343 (223 de titre + 120), `x` qui avance de 470 (390 + 80) dans l'ordre Main, Niches, Niche, NouvelleNiche, Recherche, Campagne, Produit, Performance, Contenu, Relecture, Google, Meta, Creas, Serie, Actions, Assistant, AssistantNouveau, Reglages, Compte, Equipe, Connexion ; note `title1` « Mobile 390 px » 223 px au-dessus, `maxW` = largeur de la rangée. Ajouter les 21 chemins en fin d'`order`. Toutes les autres clés intactes. `python3 -m json.tool` passe.
- [ ] **Step 3:** contrôle avant envoi : pour chaque planche modifiée, nombre de `<sc-if` = `</sc-if>`, `<sc-for` = `</sc-for>`, `<div` = `</div>` ; `node --check` sur le script extrait de chaque planche.
- [ ] **Step 4:** publication en lots de 15 fichiers au plus (`url` du canvas, `root` = `$C`, chemins absolus), `project/canvas.json` dans le dernier lot. Ni `capabilities` ni `contract`.
- [ ] **Step 5:** `Artifact read` de `project/canvas.json` et de 2 enveloppes : la version servie porte les 21 planches mobiles ; ouvrir le canvas pour Raji.
- [ ] **Step 6:** mémoire : mettre à jour `cockpit-interface-maquette.md` (planches mobiles, nav en onglets) et noter la reprise de `Sidebar`/`Shell` côté portage dans le plan `2026-11-16-cockpit-portage-maquette-v3.md` (une ligne en tête de la tâche 4).

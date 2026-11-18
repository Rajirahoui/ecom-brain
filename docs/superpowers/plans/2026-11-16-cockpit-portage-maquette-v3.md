# Cockpit, portage de la maquette V3 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** le front Next.js servi sur `http://127.0.0.1:3210` rend à l'identique les écrans de la maquette Cortex V3, construit sur une bibliothèque de composants partagés, avec les données réelles du vault partout où l'app les lit déjà.

**Architecture:** une bibliothèque `src/components/ui/` porte chaque motif répété de la maquette (bouton, étiquette, carte, en-tête, segments, onglets, étapes, indicateur, tableau, interrupteur, fenêtre, icône) et une seule feuille `ui.css`. Un convertisseur `scripts/dc2jsx.mjs` transforme chaque planche `.dc.html` en `page.tsx` serveur qui appelle déjà ces composants, plus une feuille CSS réduite à ce que la page a en propre, cloisonnée sous `.p-<écran>`. Pages en Server Components par défaut : onglets, filtres et segments passent par l'URL (`?onglet=`, comme la fiche niche actuelle), seuls les îlots réellement interactifs sont des Client Components.

**Tech Stack:** Next.js 16.4 App Router (Server Components, Server Actions, `next/link`, `next/image`, `next/font`), React 19.3, `htmlparser2` (dépendance de dev, conversion seulement), `style-to-object` (déjà installé, à déclarer), Vitest 5, Playwright 1.65.

**Spec:** la maquette, canvas https://claude.ai/artifact/4ZP1p6xsGnLcy3kpnX6F6F (version 17), copiée en tâche 0 sous `design/maquette-v3/`. Planche `Composants` = spec de la bibliothèque. Cadre produit : `docs/superpowers/specs/2026-11-15-cockpit-interface-design.md` §9 (cette passe remplace l'étape 7 de son §6).

## Global Constraints

- Dépôt `~/Documents/ecom-cockpit`, travail dans le worktree `~/Documents/ecom-cockpit-design`, branche `design-v3`. Rien sur `main` avant la tâche 13 : le `next dev` de Raji tourne sur `main` en 3210.
- **Un motif, un composant.** Tout motif de la liste Bibliothèque passe par son composant. Contrôle de fin de tâche : `grep -rnE 'className="(btn|tag|card|seg|tabs|kpi|tbl|sw|md)\b' "src/app"` ne rend rien. Un motif nouveau qui apparaît identique sur 2 écrans ou plus entre dans la bibliothèque, pas dans les pages.
- **Serveur d'abord.** `"use client"` seulement sur : `Sidebar`, `Interrupteur`, `Fenetre`, `TacheLigne`, et les îlots `*Ilot.tsx` d'une page. Contrôle : `grep -rl '"use client"' src` ne liste que ces fichiers. Un état qui choisit une vue (onglet, filtre, segment, période, mois, élément sélectionné) est un paramètre d'URL rendu par le serveur ; un état de démonstration dans un bloc Exemple (case cochée, choix, approbation) est un îlot client minimal autour de ce bloc.
- Styles : markup et valeurs de style sortent du convertisseur ; aucune valeur retouchée à la main sans commentaire d'une ligne qui dit pourquoi.
- Donnée réelle : un bloc dont l'app lit déjà la donnée (liste par tâche) y est lié. Tout autre bloc garde le contenu de la maquette et porte `<Exemple />` à droite de son `h2`. Écran sans donnée réelle : un seul `<Exemple />` dans l'`EnTete` (`exemple`). Aucun chiffre de maquette sans cette étiquette. Pastille « 2 » d'Actions dans la barre latérale : retirée.
- Écritures réelles : uniquement `basculerTache` et `ajouterTache` (`src/app/niches/[slug]/actions.ts`, déplacé en tâche 3).
- Planches sans route : `Composants`, `Logos`, `Mascottes`, `Mascottes2`, `Arbre`, `AssistantPanel` (aucun écran ne l'ouvre).
- Pas de débordement horizontal à 390 px. Polices `next/font/google` : Geist, Geist Mono, Instrument Sans 500 et 600 (noms de famille littéraux, vérifié le 16/11). Images par `next/image`.
- Zéro tiret cadratin dans tout texte ajouté (code, commentaires, commits).

### Correspondance planche → route

| Planche | Route | Scope CSS |
|---|---|---|
| Main | `/` | `p-accueil` |
| Niches | `/niches` | `p-niches` |
| Niche | `/niches/[slug]` | `p-niche` |
| NouvelleNiche | `/niches/nouvelle` | `p-nouvelle` |
| Recherche | `/recherche` | `p-recherche` |
| Campagne | `/recherche/[id]` | `p-campagne` |
| Produit | `/produit` | `p-produit` |
| Performance | `/performance` | `p-ventes` |
| Contenu | `/contenu` | `p-contenu` |
| Relecture | `/contenu/relecture` | `p-relecture` |
| Google | `/google` | `p-google` |
| Meta | `/meta` | `p-meta` |
| Creas | `/creas` | `p-creas` |
| Serie | `/creas/serie` | `p-serie` |
| Actions | `/actions` | `p-actions` |
| Assistant | `/assistant` | `p-assistant` |
| AssistantNouveau | `/assistant/nouveau` | `p-assistant-nouveau` |
| Reglages | `/reglages` | `p-reglages` |
| Compte | `/compte` | `p-compte` |
| Equipe | `/equipe` | `p-equipe` |
| Connexion | `/connexion` (hors Shell) | `p-connexion` |

Toutes les routes sauf `/connexion` vivent sous `src/app/(app)/`. Images : `/_blob/d3f772fade5cd41b6bb077e19fc305e8` → `/logos/google.png`, `/_blob/76f446f701401814f2f7e590862b2bb2` → `/logos/meta.png`. Taille de bouton par planche : `sm` pour Reglages, Compte, Equipe, Assistant, AssistantNouveau ; `lg` pour Connexion ; `md` ailleurs.

### Bibliothèque (`src/components/ui/`, exportée par `index.ts`)

| Composant | Props | Classe CSS |
|---|---|---|
| `Btn` | `variante?: "p"\|"s"\|"g"\|"d"` (défaut `"g"`), `taille?: "sm"\|"md"\|"lg"`, `href?: string`, reste des props `button` ou `a` | `.btn .btn-<v> .btn-sm/.btn-lg` ; `href` interne → `Link`, externe → `a`, sinon `button type="button"` |
| `Tag` | `ton?: "ok"\|"n"\|"w"\|"r"\|"b"` (défaut `"n"`), `mono?: boolean`, `className?`, `style?` | `.tag .t-<ton>` |
| `Card` | `as?: "section"\|"div"\|"article"\|"aside"` (défaut `"section"`), `className?`, `style?`, `aria-label?` | `.card` |
| `EnTete` | `titre: ReactNode`, `sousTitre?: ReactNode`, `actions?: ReactNode`, `taille?: 36\|40\|44` (défaut 40), `exemple?: boolean` | en-tête `h1.hd` des 21 écrans |
| `Seg` | `items: { label: string; href: string; actif: boolean }[]`, `label: string` (aria), `taille?: "sm"\|"md"`, `plein?: boolean` | `.seg`, liens avec `aria-current` |
| `Onglets` | mêmes `items`, `label: string` | `.tabs` souligné (Niche, Google, Produit) |
| `Etapes` | `etape: number \| null` | 11 pas : courant `#00e33a`, passés `#9be7a9`, à venir `#edeff3`, `null` tout `#edeff3` |
| `Kpi` | `label: string`, `valeur: ReactNode`, `detail?: ReactNode` | `.kpi` |
| `Tableau` | `minWidth: number`, `children` | boîte `overflow-x: auto; margin: 0 -12px` + `table.tbl` |
| `Interrupteur` | `label: string`, `defaultChecked?: boolean` | `.sw` (client) |
| `Fenetre` | `ouvert: boolean`, `onFermer: () => void`, `titre: string`, `largeur?: 480\|560`, `children` | `.md` (client) |
| `Icone` | `nom: NomIcone`, `taille?: number` (16), `couleur?: string` (`currentColor`), `epaisseur?: number` | les 17 icônes de `design/maquette-v3/icones.json` |
| `Exemple` | aucune | étiquette `t-n` « Exemple », `title="Contenu de la maquette, pas encore relié aux données"` |

Hors bibliothèque, propres au domaine : `Sidebar`, `Shell` (`src/components/`), `TacheLigne` (client, case liée à `basculerTache`). Reste local aux pages : `.row` (6 variantes sur 8 écrans), les mascottes (géométries différentes sur 2 écrans).

## Review Focus

- Un `<sc-for>` dans un `<tbody>` (Recherche, Campagne, Contenu) doit rester dans le tableau ; un parseur conforme à la norme HTML l'en sort. Test `garde un sc-for dans un tbody` (tâche 2).
- Une même classe a des valeurs différentes selon l'écran (44 cas relevés). Un écran ne doit pas déteindre sur le suivant à la navigation client. Test e2e `le style d'un écran ne fuit pas sur le suivant` (tâche 3, activé en tâche 4).
- Un espace entre deux éléments en ligne existe en HTML et disparaît en JSX. Test `garde l'espace entre deux éléments en ligne` (tâche 2).
- Cocher une tâche quand le fichier a changé ailleurs : le message de conflit s'affiche. Test e2e (tâche 4).
- Le `?store=` choisi suit chaque entrée de la barre latérale, et un paramètre de vue (`?onglet=`, `?filtre=`) inconnu retombe sur la vue par défaut sans erreur. Tests e2e (tâches 3 et 5).

---

## Recette de portage d'un écran (tâches 4 à 12)

1. `node scripts/dc2jsx.mjs design/maquette-v3/<Planche>.dc.html` : écrit `page.tsx` et `<scope>.css` dans le dossier de la route (table), imprime les avertissements.
2. Porter `vals()` dans `page.tsx` depuis le `renderVals()` recopié en commentaire : données de vault pour les blocs « Données réelles » de la tâche, données de maquette pour les autres. Supprimer le commentaire une fois porté. Page sans lecture du vault : `vals()` synchrone, pas de `Suspense` (page prérendue).
3. Traiter chaque avertissement : état de vue → paramètre d'URL lu dans `searchParams` (valeur inconnue → défaut) ; état de démonstration → `<Écran>Ilot.tsx` client ; variante CSS locale → prop d'un composant si elle existe, sinon règle gardée avec un commentaire ; lien dynamique → vraie valeur.
4. Remplacer les motifs que le convertisseur laisse en markup (en-tête, segments, onglets, étapes, indicateurs, tableaux, interrupteurs, fenêtres) par leurs composants ; `<Exemple />` sur les blocs non liés.
5. Contrôles Global Constraints (grep motifs, grep `"use client"`).
6. `e2e/ecrans/<scope>.spec.ts` : `visiter()` de `e2e/outils.ts` sur chaque route de la tâche, plus les assertions de la tâche (projets `mobile` 390 et `bureau` 1440).
7. `npm run lint && npx tsc --noEmit && npm test && npx playwright test e2e/ecrans/<scope>.spec.ts` verts ; captures `fullPage` de chaque route dans `test-results/captures/<scope>-{1440,390}.png`, listées dans le rapport.
8. Commit.

---

### Task 0: Worktree, maquette et dépendances

**Files:** Create `design/maquette-v3/` (28 `.dc.html`, `canvas.json`, `icones.json`), `public/logos/google.png`, `public/logos/meta.png`. Modify `package.json`.

- [ ] **Step 1:** `git -C ~/Documents/ecom-cockpit worktree add ~/Documents/ecom-cockpit-design -b design-v3 main`, puis `npm ci` dans le worktree.
- [ ] **Step 2:** copier depuis `/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/6c45e98e-978e-4b59-9f7c-4d006cac7c42/scratchpad/v3/` : `project/*.dc.html` et `project/canvas.json` vers `design/maquette-v3/`, `icones.json` vers `design/maquette-v3/icones.json`, `assets/d3f772fade5cd41b6bb077e19fc305e8.png` vers `public/logos/google.png`, `assets/76f446f701401814f2f7e590862b2bb2.png` vers `public/logos/meta.png`.
- [ ] **Step 3:** `npm i -D htmlparser2` et `npm i style-to-object`. Vérifier : `ls design/maquette-v3/*.dc.html | wc -l` rend `28` ; `node -e 'console.log(Object.keys(require("./design/maquette-v3/icones.json")).length)'` rend `17`.
- [ ] **Step 4:** commit `chore: add the V3 mockup sources, icons and logos`.

### Task 1: Bibliothèque de composants

**Files:**
- Create: `src/lib/sx.ts`, `src/components/ui/{ui.css,index.ts,Btn.tsx,Tag.tsx,Card.tsx,EnTete.tsx,Seg.tsx,Onglets.tsx,Etapes.tsx,Kpi.tsx,Tableau.tsx,Interrupteur.tsx,Fenetre.tsx,Icone.tsx,Exemple.tsx}`
- Test: `src/lib/sx.test.ts`, `src/components/ui/ui.test.tsx`
- Modify: `vitest.config.ts` (`include` + `src/**/*.test.tsx` et `scripts/**/*.test.mjs` ; `esbuild: { jsx: "automatic" }`)

**Interfaces:**
- Produces: `sx(css: string): React.CSSProperties` ; la table Bibliothèque ; `type NomIcone` = union des 17 clés de `icones.json`.

`ui.css` : jetons en custom properties sur `:root` (encre `#0f0f10`, texte secondaire `#5b6066`, trait `#edeff3`, trait doux `#f1f2f5`, fonds `#fbfbfb` et `#f6f6f6`, dégradé `#9cfd00 → #00f537`, focus `#00e33a`) et les classes `.hd .mono .lab .card .btn .btn-p .btn-p:hover .btn-s .btn-g .btn-d .btn:disabled .btn-sm .btn-lg .tag .t-ok .t-n .t-w .t-r .t-b .inp .inp:focus .fld .chk .tbl (th, td, tr:last-child td, tbody tr:hover td) .seg .kpi .tabs .sw .md`. Valeur de chaque classe = sa variante majoritaire sur les 21 écrans ; `.btn-p:hover`, `.btn-s`, `.btn:disabled`, `.inp:focus` viennent de `Composants.dc.html`. Relevé à refaire par script et à coller dans le rapport : pour chaque sélecteur, la variante retenue et les écrans qui en dévient. `.btn-sm` = `min-height:40px;padding:0 16px` (Réglages, Compte, Équipe, Assistant), `.btn-lg` = `min-height:48px;gap:10px` (Connexion). `.hd` majoritaire = `line-height:1.15`.

- [ ] **Step 1: tests qui échouent.** `sx.test.ts` : `sx("display: flex; flex-wrap: wrap")` vaut `{ display: "flex", flexWrap: "wrap" }` ; `sx("-webkit-line-clamp: 4")` vaut `{ WebkitLineClamp: "4" }` ; `sx("--ch-x: 2px")` garde `--ch-x` ; `sx("font: 500 14px 'Geist', sans-serif")` garde la valeur ; `sx("")` vaut `{}`. `ui.test.tsx` avec `renderToStaticMarkup` de `react-dom/server` : `<Btn variante="p">Go</Btn>` rend `<button type="button" class="btn btn-p">Go</button>` ; `<Btn taille="sm">` porte `btn-sm` ; `<Tag ton="ok">` porte `tag t-ok` ; `<Etapes etape={4} />` rend 11 pas dont 4 `#9be7a9`, 1 `#00e33a`, 6 `#edeff3` ; `<Etapes etape={null} />` rend 11 `#edeff3` ; `<Seg label="Canal" items={[{label:"Meta",href:"?canal=meta",actif:true},{label:"Google",href:"?canal=google",actif:false}]} />` porte `aria-current="page"` sur Meta seulement ; `<Icone nom="plus" />` rend `<path d="M12 5v14M5 12h14">` ; `<EnTete titre="Ventes" exemple />` contient `<h1` et `Exemple`.
- [ ] **Step 2:** `npx vitest run src/lib src/components/ui` → FAIL.
- [ ] **Step 3:** implémenter `sx` (`style-to-object` + kebab → camelCase, custom properties intactes, `-ms-` → `ms`), `ui.css`, puis chaque composant ; markup et styles inline repris de la planche qui porte la variante majoritaire (`Seg` : Niches ; `Onglets` : Niche ; `Etapes` : Main ; `Kpi` : Contenu ; `Interrupteur` : Compte ; `Fenetre` : Equipe ; `EnTete` : Actions avec actions, Recherche sans).
- [ ] **Step 4:** tests PASS. Commit `feat: shared UI library from the mockup`.

### Task 2: Convertisseur dc2jsx

**Files:** Create `scripts/dc2jsx.mjs`. Test `scripts/dc2jsx.test.mjs`.

**Interfaces:**
- Consumes: noms et props de la Bibliothèque ; `design/maquette-v3/icones.json` ; `src/components/ui/ui.css` (lu pour comparer les règles).
- Produces: `convertir(html: string, planche: string): { page: string; css: string; avertissements: string[] }` et la CLI `node scripts/dc2jsx.mjs <fichier.dc.html> [--sortie <dossier>] [--scope <classe>]` qui écrit `page.tsx` et `<scope>.css` dans le dossier de la route (table Correspondance) ou dans `--sortie`, et imprime les avertissements. `--scope` remplace le scope de la table (obligatoire pour une planche hors table, comme `Sidebar`).

Règles :
- Parse `htmlparser2` (`lowerCaseAttributeNames: false`, `recognizeSelfClosing: true`, `decodeEntities: true`) du contenu de `<x-dc>` ; `<helmet>` mis à part.
- Cadre : racine avec `dc-import name="Sidebar"` → sortir `<main>` et ses frères suivants ; sinon les enfants de la racine. Le tout dans `<div className="<scope>" style={sx(\`display: contents; …\`)}>` qui reprend de la racine `font-family`, `color`, `font-size`, `line-height`, `letter-spacing`.
- `sc-for list="{{X}}" as="o"` → `{(X).map((o, $index) => (<Fragment key={$index}>…</Fragment>))}` ; `sc-if value="{{X}}"` → `{X ? (<>…</>) : null}` ; `hint-*` supprimés ; autre `dc-import` → erreur.
- Trous : `true`, `false`, nombres littéraux ; variable de boucle et `$index` tels quels ; autre chemin pointé → `v.<chemin>` ; expression → erreur citant le trou.
- Attributs : `class` → `className`, `for` → `htmlFor`, `style` → ``style={sx(`…`)}`` avec `${…}` par trou, trou seul → `{…}`, valeur mêlée → gabarit, `aria-*`/`data-*` intacts, kebab → camelCase, table des minuscules HTML (`tabindex readonly maxlength minlength colspan rowspan autocomplete autofocus inputmode enterkeyhint`), attribut nu → `{true}`, gestionnaire `on*` → avertissement `état local ligne N`.
- Champs : `value` d'`input` → `defaultValue`, `checked` → `defaultChecked`, texte de `textarea` → `defaultValue`, `option selected` → `defaultValue` du `select`.
- Bibliothèque : élément de classe `btn` → `Btn` (`variante` depuis `btn-p/s/g/d`, `taille` depuis la table Taille de bouton, `href` gardé, autres classes en `className`) ; `tag` → `Tag` (`ton` depuis `t-*`, `mono` si la classe `mono` est là) ; `card` → `Card` (`as` = balise d'origine) ; `svg` dont le contenu égale une entrée de `icones.json` → `Icone` (`taille` = `width`, `couleur` = `stroke` ou `fill`, `epaisseur` = `stroke-width`) ; `img` → `Image` de `next/image` (`width`/`height` requis, sinon avertissement) avec `src` remappé (table Images ; autre `/_blob/` → erreur).
- Liens : `href` d'une planche → chemin de la route (`Link` si élément `a`, prop `href` si `Btn`) ; route à `[slug]`/`[id]` → avertissement `lien dynamique ligne N`.
- Texte : `{ } < >` échappés en `{"…"}` ; nœud fait d'espaces entre deux frères → `{" "}` ; suites d'espaces réduites à une ; espace de tête ou de queue contenant un saut de ligne → `{" "}`.
- CSS : règles du `helmet` sans `<link>` ni `body{…}`, imbriquées sous `.<scope> { … }` ; une règle dont le sélecteur existe dans `ui.css` est supprimée si son corps est identique, supprimée sans avertissement si c'est `.btn` d'une planche de la table Taille, sinon gardée avec l'avertissement `variante locale : <sélecteur>` ; `@keyframes nom` remontés à la racine en `<scope>-nom`, renommés dans `animation`/`animation-name`.
- `page.tsx` : imports nécessaires seulement ; `async function vals(props: PageProps<"<route>">)` qui lève `"à porter"` ; `export default function Page(props)` → `<Suspense fallback={<Chargement />}><Contenu {...props} /></Suspense>` ; `async function Contenu(props)` → `const v = await vals(props); return (…)` ; en bas, la classe `Component` d'origine en commentaire de bloc.

- [ ] **Step 1: tests qui échouent**, chacun sur un `.dc.html` en chaîne :
  - `garde un sc-for dans un tbody` : `<tbody><sc-for list="{{rows}}" as="r"><tr><td>{{r.a}}</td></tr></sc-for></tbody>` → `<tbody>{(v.rows).map((r, $index) =>` puis `<tr><td>{r.a}</td></tr>`.
  - `convertit le style inline avec ses trous` : `style="background: {{o.fond}}; gap: 4px"` en boucle `as="o"` → ``style={sx(`background: ${o.fond}; gap: 4px`)}``.
  - `garde l'espace entre deux éléments en ligne` : `<p><b>a</b>\n  <i>b</i></p>` → `<b>a</b>{" "}<i>b</i>`.
  - `passe les attributs svg en camelCase` : `stroke-width` → `strokeWidth`, `viewBox` et `aria-hidden` intacts.
  - `produit les composants de la bibliothèque` : `<a href="Niches.dc.html" class="btn btn-p">Voir</a>` → `<Btn variante="p" href="/niches">Voir</Btn>` ; même bouton dans la planche `Reglages` → `taille="sm"` ; `<span class="tag t-ok mono">` → `<Tag ton="ok" mono>` ; `<section class="card span2" style="padding: 24px">` → `<Card as="section" className="span2" style={sx(\`padding: 24px\`)}>` ; le svg `<path d="M12 5v14M5 12h14"></path>` en `width="16" stroke="#0f0f10" stroke-width="2.2"` → `<Icone nom="plus" taille={16} couleur="#0f0f10" epaisseur={2.2} />`.
  - `signale un lien dynamique` : `href="Niche.dc.html"` → avertissement `lien dynamique`.
  - `remplace une image de maquette` : `/_blob/d3f772fade5cd41b6bb077e19fc305e8` → `/logos/google.png` dans un `Image` ; autre `/_blob/` → erreur.
  - `réduit le css à ce que la page a en propre` : helmet `body{margin:0}.btn-p{<corps identique à ui.css>}.g-r{gap:20px}.tag{height:30px}@keyframes cligne{0%{opacity:0}}.ia{animation:cligne 4s infinite}` en scope `p-x` → contient `.p-x {`, `.g-r{gap:20px}`, `.tag{height:30px}`, `@keyframes p-x-cligne` hors du bloc, `animation:p-x-cligne 4s infinite` ; ne contient ni `body` ni `.btn-p` ; avertissement `variante locale : .tag`.
  - `sort main sans la barre latérale` : racine + colonne `dc-import name="Sidebar"` + `<main>` + `<aside>` → `<main` et `<aside` présents, `Sidebar` absent, scope `display: contents; font-family: 'Geist', system-ui, sans-serif; color: #0f0f10; font-size: 14px; line-height: 1.45; letter-spacing: -0.007em`.
  - `refuse une expression dans un trou` : `{{ a + b }}` → erreur qui cite le trou.
  - `rend un champ non contrôlé` : `<input value="40 €">` → `defaultValue="40 €"`.
- [ ] **Step 2:** `npx vitest run scripts` → FAIL. **Step 3:** implémenter. **Step 4:** PASS, puis contrôle réel : convertir les 21 planches de la table vers `/tmp/dc2jsx-essai/` (option `--sortie <dossier>` de la CLI) sans aucune erreur ; coller dans le rapport le nombre d'avertissements par planche.
- [ ] **Step 5:** commit `feat: dc.html to Next.js page converter`.

### Task 3: Shell, barre latérale, routes

**Files:**
- Create: `src/components/Sidebar.tsx`, `src/components/sidebar.css`, `src/app/(app)/layout.tsx`
- Modify: `src/app/layout.tsx`, `src/app/globals.css`, `src/components/Shell.tsx`, `src/components/StoreOptions.tsx`
- Move (`git mv`): toutes les routes de `src/app/` vers `src/app/(app)/`, URL inchangées ; chaque import `@/app/…` mis à jour (dont `TacheListe` vers `@/app/(app)/niches/[slug]/actions`)
- Delete: `src/components/Nav.tsx`, `src/components/StoreSelect.tsx`
- Test: `e2e/ecrans/socle.spec.ts`, `e2e/lecture.spec.ts`

**Interfaces:**
- Produces: `<Sidebar stores={StoreLigne[]} />`, `type StoreLigne = { slug: string; label: string; detail: string }`.

- [ ] **Step 1:** `globals.css` : `@import "tailwindcss/theme.css" layer(theme);` et `@import "tailwindcss/utilities.css" layer(utilities);` à la place de `@import "tailwindcss";` (la maquette tourne sur les styles par défaut du navigateur, sans preflight) ; variables et bloc sombre supprimés ; `body { margin: 0; background: #ffffff; }` ; règles `.md` et `main { overflow-wrap: anywhere; }` gardées. `layout.tsx` : `Instrument_Sans({ subsets: ["latin"], weight: ["500", "600"] })`, import de `@/components/ui/ui.css`, plus de `Shell`. `(app)/layout.tsx` rend `<Shell>{children}</Shell>`.
- [ ] **Step 2:** `Shell` (serveur) : racine ``sx(`display: flex; flex-wrap: wrap; min-height: 100vh; background: #ffffff; font-family: 'Geist', system-ui, sans-serif; color: #0f0f10; font-size: 14px; line-height: 1.45; letter-spacing: -0.007em`)``, colonne ``sx(`flex: 1 0 248px; min-width: 0; display: flex; background: #fbfbfb; border-right: 1px solid #edeff3; overflow: clip`)`` avec `<Suspense><StoreOptions /></Suspense>`, puis `{children}`. Ni `header` ni `main` : chaque page porte son `<main>`.
- [ ] **Step 3:** `Sidebar` : `node scripts/dc2jsx.mjs design/maquette-v3/Sidebar.dc.html --sortie src/components --scope p-sidebar` puis renommer en `Sidebar.tsx` / `sidebar.css` et en faire un Client Component. Entrée active par `usePathname()` (`/` exact, préfixe ailleurs, aucune sur `/compte` et `/equipe`) ; chaque entrée garde le `?store=` courant ; sélecteur « Tous les stores » (pastille `#c9cdd3`) puis une ligne par niche à `storeUrl`, `label` = `marque ?? label`, `detail` = `storeUrl` sans `.myshopify.com`, pastille `#0f0f10` pour `doudou-peluche`, `#00c838` sinon ; choisir une ligne pousse `?store=<slug>` ; pastille « 2 » retirée ; menu compte vers `/compte`, `/equipe`, `/reglages`, `/connexion`. Logo par `<Icone nom="logo-cortex" />`. `StoreOptions` rend `<Sidebar stores={…} />`.
- [ ] **Step 4: e2e** `e2e/ecrans/socle.spec.ts` : `la barre latérale suit la maquette` (1440 : colonne de 248 px, liens dans l'ordre `Assistant, Accueil, Niches, Recherche, Ventes, SEO & Contenu, Google, Meta, Créas, Actions, Réglages`, `font-family` calculée de « Cortex » commence par `"Instrument Sans"`) ; `le store choisi suit la navigation` (choisir « Arbre à chat », seule niche du vault de test à store et sans marque, cliquer Niches → `/niches?store=chat`) ; `le style d'un écran ne fuit pas sur le suivant` en `test.fixme` (aller sur `/reglages`, cliquer Accueil, un `.btn` de l'Accueil a `min-height: 44px`).
- [ ] **Step 5:** `e2e/lecture.spec.ts` : compter les `href` distincts de campagnes (`new Set(liens).size` vaut `3`).
- [ ] **Step 6:** lint, `tsc`, `npm test`, `npm run e2e` verts. Commit `feat: mockup shell and sidebar`.

### Task 4: Accueil

> Ajout du 16/11 (maquette mobile, version 21 du canvas) : avant cette tâche, recopier les 22 planches modifiées dans `design/maquette-v3/` et reprendre `Sidebar`/`Shell` (déjà portés en tâche 3) pour la barre d'onglets mobile. Spec : `docs/superpowers/specs/2026-11-16-cortex-mobile-design.md`.

`/` (`Main`). **Composants :** `EnTete`, `Card`, `Btn`, `Tag`, `Etapes`, `TacheLigne` (nouveau, `src/components/TacheLigne.tsx`, client : case `.chk`, texte barré quand fait, appel `basculerTache(slug, index, fait, version)`, erreur en `role="alert"` dans un `Tag ton="r"`). `TacheListe` supprimé quand plus utilisé (tâche 5).

**Données réelles :** « Aujourd'hui » sur `listNiches()` filtré par `?store=` et `aujourdhuiParis()` : En retard (`quand < jour`), Cette semaine (`jour <= quand <= jour + 6 j`), Sans date ; groupe vide non rendu ; `store` = `marque ?? label` ; date `JJ/MM`. « Niches » : une ligne par niche, `marque ?? label`, `libelleEtape(n)`, `<Etapes etape={n.etape} />`, lien `/niches/<slug>`. **Exemple :** À trancher (îlot `AccueilIlot.tsx` pour les choix), Actions, Abonnements Shopify, Échéances, 7 derniers jours.

**e2e (`e2e/ecrans/p-accueil.spec.ts`) :** le test écrit dans `Niches/chat/_index.md` de `vaultE2E()` une tâche datée d'hier (calculée à l'exécution), elle apparaît sous « En retard » ; la cocher la barre après rechargement ; conflit : modifier ce fichier entre chargement et clic → alerte « Le fichier a changé depuis l'affichage. Recharge la page. » ; cinq étiquettes « Exemple » ; activer le `fixme` de la tâche 3.

### Task 5: Niches, fiche niche, nouvelle niche

**Niches** (`/niches`). **Composants :** `EnTete`, `Seg` (`?filtre=toutes|store|sans`, défaut `toutes`), `Card`, `Etapes`, `Tag`, `Btn`. **Données réelles :** toutes les cartes : `marque ?? label` en titre, `label` en sous-titre si `marque` existe, `libelleEtape`, `Etapes`, `storeUrl` sans `.myshopify.com` en `Tag ton="ok"` ou « Pas de store » en `Tag ton="n"`, première tâche ouverte avec `(JJ/MM)` ; puces `faits` non rendues (aucune source). Bouton vers `/niches/nouvelle`.

**Fiche niche** (`/niches/[slug]`). **Composants :** `EnTete`, `Onglets` (`?onglet=vue|brief|journal|store|gate`, inconnu → `vue`), `Etapes`, `TacheLigne`, `Card`, `Tag`, `Btn`. **Données réelles :** titre, store, onglets `vue`, `brief` (`Markdown` ou « Pas encore de BRIEF »), `journal` (une carte par bloc), barre d'étapes, « Tâches » avec cases et ajout (`ajouterTache`, formulaire en îlot `NicheIlot.tsx`). `notFound()` conservé, `actions.ts` déplacé avec la route. **Exemple :** onglets `store` et `gate`, Store, Gestes manuels, Google Ads, bloc produit. Supprimer `TacheListe`.

**Nouvelle niche** (`/niches/nouvelle`) : `EnTete exemple`, aucune écriture.

**e2e (`e2e/ecrans/p-niches.spec.ts`) :** trois niches ; « Avec store » ne garde que « Arbre à chat », « Sans store » les deux autres ; `?filtre=nimportequoi` rend la vue Toutes ; fiche `chat` sur chaque onglet via `visiter`, `?onglet=nimportequoi` rend Vue ; ajouter une tâche et la retrouver après rechargement ; `/niches/inexistante` montre « Niche introuvable » ; `/niches/nouvelle` passe `visiter`.

### Task 6: Recherche, campagne, dossier produit

**Recherche** (`/recherche`). **Composants :** `EnTete`, `Card`, `Tableau`, `Tag`, `Btn`, `Seg` (`?canal=meta|google`). **Données réelles :** tableau des campagnes = `listCampagnes()` : date `JJ/MM`, `numero` (vide si nul), `titre` en lien `/recherche/<id>`, canal en `Tag` (`Meta` → `b`, `Google` → `ok`, autre → `n`, absent → « Non renseigné ») ; sous-titre avec le vrai nombre de campagnes. **Exemple :** carte de la dernière campagne et formulaire Nouvelle campagne ; « Ouvrir le classeur » et « Lire la synthèse » → `/recherche/<id le plus récent>`, « Lancer la recherche » → `/assistant/nouveau`.

**Campagne** (`/recherche/[id]`). **Données réelles :** titre, ligne date · canal · marché, « Classeur complet » = `readClasseurSur(classeur)` dans `Tableau` (erreur → son message ; sans classeur → bloc absent), synthèse en `Markdown` sous le classeur si elle existe. Double décodage de l'`id` et `notFound()` conservés. **Exemple :** Le crible, segments et filtres du classeur (en URL).

**Produit** (`/produit`) : `EnTete exemple`, `Onglets` en URL.

**e2e (`e2e/ecrans/p-recherche.spec.ts`) :** trois campagnes ; en-tête de colonne « NOM PRODUIT » sur la campagne à classeur ; `/recherche/inexistante` → « Campagne introuvable » ; `/produit` passe `visiter`.

### Task 6b: Synchronisation de la maquette mobile (canvas v21)

Ajoutée le 16/11 : la maquette a reçu sa version mobile 390 px (spec `docs/superpowers/specs/2026-11-16-cortex-mobile-design.md`, canvas version 1794854415-c934). Rien ne bouge au-dessus de 760 px (barre latérale) ni de 900 px (pages).

**Files:** Modify `design/maquette-v3/*.dc.html` (22 planches) et `canvas.json` ; `src/components/Sidebar.tsx`, `src/components/sidebar.css`, `src/components/Shell.tsx` ; les écrans déjà portés et leur CSS (`(app)/page.tsx`, `niches/`, `niches/[slug]/`, `niches/nouvelle/`, `recherche/`, `recherche/[id]/`, `produit/`). Test : `e2e/ecrans/socle.spec.ts`, specs des écrans portés.

- [ ] **Step 1:** recopier les planches v21 (copie locale `/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/6c45e98e-978e-4b59-9f7c-4d006cac7c42/scratchpad/v21/project/`) dans `design/maquette-v3/`, commit `chore: mockup v21 with mobile rules`. `git diff HEAD~1 -- design/maquette-v3` est la liste des changements à porter.
- [ ] **Step 2:** barre latérale, sous 760 px, comme la planche `Sidebar` v21 : barre du haut dans le flux (logo, store en pastille compacte, avatar qui ouvre le menu compte vers le bas) ; barre d'onglets fixe en bas (Accueil, Niches, Assistant, Actions, Menu ; cibles ≥ 44 px ; `env(safe-area-inset-bottom)` ; pastille « 2 » d'Actions retirée comme au bureau) ; feuille Menu (Recherche, Ventes, SEO & Contenu, Google, Meta, Créas, Réglages, Mon compte, Équipe, Se déconnecter) ; une route de la feuille active l'onglet Menu et surligne son entrée. Classe `sbw` sur la colonne du `Shell`, règles `sbw` portées une fois dans `sidebar.css`. Au-dessus de 760 px : rendu inchangé.
- [ ] **Step 3:** écrans portés : appliquer le diff de leur planche (classes ajoutées, attributs `data-l`, règles `@media`) à la page et à sa CSS ; une retouche mobile locale déjà posée part si la règle v21 couvre le même besoin.
- [ ] **Step 4: e2e** (projet `mobile`) : barre d'onglets visible avec 5 cibles ≥ 44 px, onglet Accueil actif sur `/` ; sur `/recherche` l'onglet Menu est actif et « Recherche » surlignée dans la feuille ouverte ; liste des stores et menu compte entièrement visibles une fois ouverts ; sur chaque route portée, le bas du dernier élément de `main` est au-dessus de la barre d'onglets. Projet `bureau` : barre d'onglets absente.
- [ ] **Step 5:** captures 390 des 7 routes portées et 1440 de `/` et `/niches` (bureau inchangé) dans `.superpowers/captures/`, lint, `tsc`, `npm test`, `npm run e2e` verts. Commit `feat: mobile navigation and screens from mockup v21`.

### Task 7: Ventes, SEO & Contenu, relecture

`/performance`, `/contenu`, `/contenu/relecture` : `EnTete exemple`. Segments et mois de Contenu en URL (`?vue=`, `?mois=`) ; le tiroir « Nouveaux articles » s'ouvre par `?tiroir=articles` et se ferme par un lien qui retire le paramètre (aucun JavaScript). `Kpi` pour les indicateurs, `Tableau` pour les tableaux.

**e2e (`e2e/ecrans/p-contenu.spec.ts`) :** `visiter` sur les trois ; le tiroir s'ouvre au clic sur son bouton et se ferme par `Fermer`.

### Task 8: Google et Meta

`/google`, `/meta` : `EnTete exemple`, `Onglets` en URL, `Kpi`, `Tableau`, logos par `Image`.

**e2e (`e2e/ecrans/p-canaux.spec.ts`) :** `visiter` sur les deux ; chaque onglet de Google s'affiche au clic.

### Task 9: Créas et série

`/creas`, `/creas/serie` : `EnTete exemple`, segments en URL.

**e2e (`e2e/ecrans/p-creas.spec.ts`) :** `visiter` sur les deux.

### Task 10: Actions

`/actions` : `EnTete exemple`, run choisi par `?run=audit|articles|recherche|question` (défaut `audit`), Approuver et Refuser en îlot `ActionsIlot.tsx` (état local de démonstration).

**e2e (`e2e/ecrans/p-actions.spec.ts`) :** `visiter` ; cliquer « Articles SEO » puis « Approuver » affiche « Approuvé. L'agent reprend et programme les articles. ».

### Task 11: Assistant

`/assistant`, `/assistant/nouveau` : `EnTete exemple` quand la planche a un `h1`, sinon `<Exemple />` dans l'en-tête de conversation ; icônes par `Icone` ; mascottes locales, `prefers-reduced-motion` respecté comme dans la maquette ; saisie et envoi en îlot client seulement si la planche a un état local.

**e2e (`e2e/ecrans/p-assistant.spec.ts`) :** `visiter` sur les deux (`h1` d'AssistantNouveau : « Bonjour Raji »).

### Task 12: Réglages, compte, équipe, connexion

`/reglages`, `/compte`, `/equipe` : `EnTete exemple` sauf Réglages ; `Interrupteur`, `Fenetre` (îlot de la page pour l'ouvrir), onglets en URL. **Réglages, donnée réelle :** une ligne « Supabase » en tête de Connexions, au gabarit des autres lignes, dont l'état vient du contrôle actuel de `reglages/page.tsx` (`/auth/v1/settings`, délai 5 s, mêmes cinq messages) en îlot client ; autres lignes `<Exemple />`.

`/connexion` dans `src/app/connexion/` hors groupe `(app)`, `Btn taille="lg"`, `<Exemple />` en haut du formulaire, liens vers `/`.

**e2e (`e2e/ecrans/p-compte.spec.ts`) :** `visiter` sur `/reglages`, `/compte`, `/equipe` ; `/connexion` sans `nav[aria-label="Navigation principale"]` et sans débordement ; la ligne Supabase dit « Renseignez l'URL et la clé publique Supabase. » sans variables d'environnement.

> Découpage du 16/11 (contrôleur) : la tâche 12 se fait en deux. **12a** = Réglages, Compte, Équipe (tout ce qui précède sauf `/connexion`). **12b** = Connexion, ci-dessous.

### Task 12b: Connexion sur le verrou d'hébergement

Contexte : ChatGPT a posé un verrou par mot de passe pour l'hébergement Netlify (commit `7c763af` sur `origin/main`) : `src/lib/hosted-access.ts` (`motDePasseValide`, `creerSessionCortex`, `accesCortex`, cookie `__Host-cortex-session` signé HMAC, 7 jours), `src/proxy.ts` (en mode hébergé, sans session : page HTML brute `pageConnexionCortex`, sinon 401), `src/app/connexion/route.ts` (POST du mot de passe). La page est brute, sans lien avec la maquette.

- [ ] **Step 1:** dans le worktree, `git fetch origin && git merge origin/main` (apporte `7c763af`) ; tests verts avant toute modification.
- [ ] **Step 2:** primitives de sécurité intactes : `motDePasseValide`, `creerSessionCortex`, `accesCortex`, attributs du cookie et durée ne changent pas. Seul le transport change : page Next `src/app/connexion/page.tsx` (planche `Connexion`, hors Shell) pour le GET ; POST déplacé de `connexion/route.ts` vers `src/app/connexion/session/route.ts` (même logique, erreur = 303 vers `/connexion?erreur=1`, succès = 303 vers `/` ou vers `?suite=` si c'est un chemin interne commençant par `/` et pas `//`).
- [ ] **Step 3:** `proxy.ts`, mode hébergé, sans session valide : GET qui accepte `text/html` → 303 vers `/connexion?suite=<chemin>` ; passent sans session uniquement `/connexion` (GET), `/connexion/session` (POST) et les fichiers statiques que la page charge (`/_next/static` déjà exclu, plus ceux que la page demande réellement, à lister) ; tout le reste 401 comme aujourd'hui. Hors mode hébergé : rien ne change.
- [ ] **Step 4:** la page reprend la planche `Connexion` (panneau gauche, carte du formulaire, mascotte) avec un seul champ réel « Mot de passe Cortex » et le bouton « Se connecter » ; les contrôles de la maquette sans mécanisme réel (Google, e-mail, inscription, mot de passe oublié) ne sont pas rendus (écart assumé : pas de faux contrôle sur une page de sécurité). `?erreur=1` affiche « Mot de passe incorrect. » en `role="alert"`. Hors mode hébergé, la page s'affiche avec `<Exemple />` et le formulaire indique que le verrou n'est actif qu'en ligne.
- [ ] **Step 5: tests** vitest du proxy en mode hébergé (variables d'environnement posées dans le test) : `/niches` GET HTML sans cookie → 303 vers `/connexion?suite=%2Fniches` ; `/niches` GET non HTML → 401 ; `/connexion` GET → passe ; `/connexion/session` POST → passe ; cookie valide → passe ; `?suite=//evil.com` ignoré à la connexion. Tests existants de `hosted-access` verts. e2e : `/connexion` sans barre latérale, sans débordement à 390 et 1440.
- [ ] **Step 6:** captures 1440 et 390 de `/connexion` et `/connexion?erreur=1` ; commit.

### Task 13: Recette finale et bascule sur main

- [ ] **Step 1:** `e2e/lecture.spec.ts` : `PAGES` reçoit `/niches/nouvelle`, `/produit`, `/contenu/relecture`, `/google`, `/meta`, `/creas`, `/creas/serie`, `/assistant`, `/assistant/nouveau`, `/compte`, `/equipe`.
- [ ] **Step 2:** contrôles Global Constraints : grep motifs vide, grep `"use client"` limité à la liste, `grep -rn "—" src scripts e2e` vide.
- [ ] **Step 3:** `npm run lint && npx tsc --noEmit && npm test && npm run e2e` verts, sortie dans le rapport ; `npm run build` : relever dans le rapport la taille du JavaScript client par route (sortie de `next build`).
- [ ] **Step 4:** captures `fullPage` de chaque route à 1440 et 390 dans `test-results/captures/`.
- [ ] **Step 5:** sur `main` : `git merge --no-ff design-v3` ; `curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:3210/` rend `200` ; `curl -s http://127.0.0.1:3210/niches | grep -c "Navigation principale"` rend au moins `1`.
- [ ] **Step 6:** `git worktree remove ~/Documents/ecom-cockpit-design`.

# Cortex Sites v2, lot 4 (Contrôles et mise en ligne) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** l'atelier gagne l'onglet **Contrôles**.
- Les 5 portes du SHIP GATE sont lues sur chaque version, avec leurs fautes. Chaque faute a « Voir dans la planche » et « Corriger avec Claude ».
- La liste Mes sites montre les 5 voyants.
- « Mettre en ligne », possible seulement à 5 sur 5, lance une tâche Claude Code en trois gestes. Chacun attend le GO de Raji dans sa carte de garde-fou.

**Architecture :**
- **Rapport.** En fin de version, Claude Code écrit `controles.json` :
  - `maquette_store.py controler` mesure HALAL et SEO ;
  - Claude Code juge HALAL (images), Brand et CRO ;
  - le rapport part avec la toile.

  La Perf se mesure après le code : la tâche de code lance Lighthouse sur l'aperçu et dépose `perf.json`, par la même voie. Cortex relit les deux avec une fonction pure aux mêmes règles. Tout ce qu'il ne sait pas lire est « inconnu », jamais « bon ».
- **Fautes vers le lot.** Le geste `controle` (déjà permis par la base) ne porte que `{porte, faute}` venus de la page. Le serveur recopie la règle, la planche, la cible et le texte depuis le rapport, puis la ligne part au Mac avec les autres changements.
- **Mise en ligne.** Nouveau métier relais `mise_en_ligne`. Sa consigne fait les trois gestes dans l'ordre de la spec : thème, produits, mot de passe. Chaque geste est relu avant d'être fait, ce qui rend « Reprendre » sans effet sur ce qui est déjà fait. Le garde-fou s'arrête sur toute action de la page Préférences de l'admin Shopify, celle du mot de passe.

**Tech Stack :**
- Cortex : Next.js App Router, TypeScript, Vitest (`renderToStaticMarkup`, `fauxHeberge`), Playwright (banc hébergé).
- Vault : Python 3, `_Scripts/test_maquette_store.py`.
- Lighthouse 12 via `npx`, branché sur le Chrome du relais.

**Spec :** `docs/superpowers/specs/2026-12-06-cortex-sites-v2-design.md` (vault Ecom Brain).
- § Objectifs 1 (voyants) et 8 ;
- § Le design 7 ;
- § Données (`mise_en_ligne`) ;
- § Lots point 4 ;
- Précisions 1, 2, 3, 7 et 8.

Planche `Controles` de https://claude.ai/artifact/8GJTaV2CFYB2aSWrY3TvxD.

## Écarts avec la spec, tranchés ici

1. **La Perf n'est pas dans `controles.json`.** Précision 1 l'y met, mais `controles.json` fait partie de la version de maquette (précision 2), et la Perf se mesure après le code. Elle va donc dans `perf.json`, déposé par la tâche de code dans `sortie/toile/`.
   - La tâche `code` gagne le genre de fichier `code`, dont le seul fichier permis est `perf.json`.
   - Coût si faux : un store codé avant ce lot n'a pas de Perf, et la porte reste « inconnu » jusqu'au prochain code.
2. **Lighthouse sur le Chrome du relais.** Port 9444 (README), `--disable-storage-reset` pour garder la session admin.
   - Si l'aperçu tombe sur la page de mot de passe, Claude Code tape le mot de passe du store dans ce Chrome (carte de garde-fou), puis relance.
   - S'il y tombe encore, `perf.json` dit `a_mesurer` et la porte est « inconnu » avec la raison.
3. **Fautes identifiées.** Une faute a un `id` unique dans sa porte : `m1`, `m2`… pour les mesurées, que `controler` recalcule à chaque passage, et `j1`, `j2`… pour les jugées, que `controler` garde. Les fautes Perf ont des ids fixes (`accueil-lcp`, `produit-poids`…).
4. **La cible d'une faute mesurée** est le chemin CSS de l'élément, calculé sur la planche source avec la règle de `cheminDe`. Le DOM rendu peut s'en écarter : le cadre dit alors qu'il ne l'a pas trouvé, et la planche s'ouvre sans soulignage. Une faute jugée peut avoir `cible: null`.
5. **SEO mesuré** sur les planches ordinateur qui sont des pages (pas les composants MenuOuvert et TiroirPanier) :
   - un seul H1 ;
   - un H1 de 10 à 70 caractères (« longueur des titres » : les planches n'ont pas de `<title>`, il relève du thème) ;
   - un `alt` non vide sur chaque image ;
   - sur `Collection.dc.html`, un paragraphe d'au moins 20 mots.
6. **HALAL mesuré :**
   - les règles de `regles_copy.fautes()` nommées `avis ou note chiffrée`, `fausse rareté`, `fausse urgence` et `avis clients` ;
   - un délai de plus de 30 jours (`livr…`, `expédi…` ou `délai` suivi d'un nombre de jours au-delà de 30).

   La transparence sur commande et les images sont jugées.
7. **Produits.** La mise en ligne passe en ACTIVE tous les produits DRAFT du store, en un seul appel `bulk-update-product-status`, donc une seule carte, qui les liste.
   - Coût si faux : un brouillon qu'on voulait garder caché passe en ligne si Raji accepte la carte sans la lire.
8. **Mot de passe.** L'API Admin ne le retire pas : elle le lit seulement (`onlineStore { passwordProtection { enabled } }`, vu dans la doc Shopify 2026-10). Le retrait passe par l'admin dans le Chrome du relais.
   - Le garde-fou actuel ne l'arrête que si la description du clic contient « mot de passe ». On ajoute une règle par chemin : toute action sur `/online_store/preferences` d'un hôte Shopify demande une carte.
9. **« Reprendre »** relance une tâche `mise_en_ligne` neuve (v+1) avec le même `lancement`. La consigne relit chaque geste avant de le faire.
10. **Un seul lot.** Les fautes ajoutées depuis Contrôles rejoignent la liste des changements de la version. L'onglet Contrôles montre la même liste et le même « Envoyer » (`Changements`), comme Sections et Marque.

## Global Constraints

- **Dépôts.**
  - Cortex : `~/Documents/ecom-cockpit`, base `origin/main` (cd30fda ou plus récent). Worktree `~/Dev/cortex-chantiers/sites-v2-lot4`, branche `sites-v2-lot4`.
  - Vault : `~/Documents/Ecom Brain`, branche courante. Ne commiter que les fichiers de ce plan.
- **Migration : aucune.**
  - La base accepte déjà `geste = 'controle'` et une `valeur` de 2 Ko au plus (`20261222100000_cortex_sites_gestes.sql`).
  - `chantier` est en jsonb.
  - Avant de pousser : `ls supabase/migrations` ne montre aucun fichier neuf de la branche.
- **Copie visible.** « Claude Code » ou « Claude », jamais « Mac », « relais » ni « ordinateur ». Pas de tiret cadratin. Aucun sous-titre sous un h1.
- **Ordre des portes** : HALAL, Brand, CRO, SEO, Perf, partout (`PORTES = ["halal", "brand", "cro", "seo", "perf"]`, libellés `HALAL`, `Brand`, `CRO`, `SEO`, `Perf`).
- **États d'une porte** : « bon », « N à corriger », « après le code », « inconnu ». Une porte n'est « bon » que si son rapport est lisible, marqué fait, et sans faute.
- **Phrases fixées (zéro faux état)** :
  - « Pas de rapport de contrôle pour cette version : la prochaine en aura. » ;
  - « Lecture du rapport impossible pour le moment : recharge la page. » ;
  - « Claude Code n'a pas fini cette porte. » ;
  - « Perf pas mesurée : Claude Code n'a pas déposé sa mesure. » ;
  - « Perf à mesurer : <raison>. » ;
  - « Élément introuvable dans la planche : elle s'ouvre sans soulignage. » ;
  - « Ce contrôle n'est plus dans le rapport. » ;
  - « Le store n'est pas encore codé : la mise en ligne vient après le code. » ;
  - « Mettre en ligne demande 5 portes sur 5 : N pour l'instant. » ;
  - « 5 portes sur 5 : la mise en ligne attend ton GO. » ;
  - « Ton GO : chaque geste qui publie attend ton accord dans sa carte. » ;
  - « Claude Code met le store en ligne. » ;
  - « La mise en ligne s'est arrêtée. Reprendre repart du geste raté. » ;
  - « Mise en ligne finie par Claude Code : le store passe en ligne dès que le vault est à jour. » ;
  - « Le store est en ligne. » ;
  - « La mise en ligne est déjà en cours. » ;
  - « Le store est déjà en ligne. » ;
  - « Aperçu absent : Claude Code doit recoder le store. » ;
  - « Contrôles : N sur 5. La mise en ligne demande 5 sur 5. » ;
  - « Claude Code n'est pas connecté : <libellé du voyant>. ».
- **Valeurs fixées :**
  - faute : clés exactes `id`, `regle`, `planche`, `cible`, `texte` ;
  - `id` suit `^[a-z0-9-]{1,40}$` et est unique dans sa porte ;
  - `regle` : 1 à 80 caractères ;
  - `planche` : un `.dc.html` de la version ;
  - `cible` : `null` ou `CIBLE` (`src/lib/maquette/retravail.ts`) ;
  - `texte` : 1 à 300 caractères ;
  - 100 fautes au plus par porte ;
  - `LCP_MAX_MS = 2500` ;
  - `POIDS_PRODUIT_MAX = 2 * 1024 * 1024` ;
  - 0 erreur console ;
  - `DELAI_MAX_J = 30`, `H1_MIN = 10`, `H1_MAX = 70`, `INTRO_MOTS = 20`.
- **HALAL.**
  - Rien n'est publié sans 5 sur 5, revérifié par le serveur au lancement, et sans les cartes.
  - Aucune porte n'est « bon » par défaut.
  - Le texte d'une faute vient toujours du rapport, jamais de la page.
- **Espace.** `modeHeberge() ? await espaceDe(u) : ESPACE_ORIGINE`, comme `src/lib/sites/variantes.ts`.
- **Échec d'une confirmation** : la tâche proposée est annulée (`annulerTache`), comme `src/lib/sites/releve.ts`.
- **Téléphone 390** : portes et fautes en une colonne ; la liste des changements passe sous les portes.
- **Avant tout push** : `npx next build`, puis `npx next typegen`. Après un rebase, relancer tsc, vitest et le build.

## Review Focus

1. **Un `controles.json` d'une autre version ou abîmé** : `version` différente, planche absente, cible hors `CIBLE`, clé en trop, 101 fautes. Tout le rapport compte comme absent : « Pas de rapport de contrôle… », jamais « bon ». Test à la tâche 2.
2. **Un « Corriger avec Claude » forgé** : porte ou id inconnus, faute d'une autre version, texte envoyé par la page, même faute deux fois, 101 choix. Refus ou doublon ignoré ; le texte et la cible viennent du rapport. Test à la tâche 3.
3. **« Mettre en ligne » forgé ou trop tôt** : store pas codé, 4 sur 5, déjà en ligne, déjà en cours, Claude Code hors ligne, aperçu sans thème. Refus avec la phrase, aucune tâche. Test à la tâche 8.
4. **Perf trompeuse** : aperçu sur la page de mot de passe, rapport Lighthouse illisible, code d'une autre version. « inconnu » ou « après le code », jamais « bon ». Tests aux tâches 1 et 2.
5. **Le mot de passe retiré par un clic décrit sans « mot de passe »** (« Case à cocher », « Enregistrer ») sur la page Préférences : carte quand même. Test à la tâche 7.

---

### Task 0: Worktree Cortex

- [ ] **Step 1 : créer le worktree et l'installer**

```bash
git -C ~/Documents/ecom-cockpit fetch origin
git -C ~/Documents/ecom-cockpit worktree add ~/Dev/cortex-chantiers/sites-v2-lot4 -b sites-v2-lot4 origin/main
cd ~/Dev/cortex-chantiers/sites-v2-lot4 && npm ci && cp ~/Documents/ecom-cockpit/.env.local . && npx next typegen
```
Expected : `npx vitest run src/lib/maquette src/lib/sites src/lib/relais` passe.

---

### Task 1: `controler` et `perf` (vault)

**Files :**
- Modify : `_Scripts/maquette_store.py`, `_Scripts/test_maquette_store.py`
- Modify : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant).md` (§ 4, et un § 6 « Contrôles »)
- Modify : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md` (sous « Depuis une maquette validée » : « Perf après le code » ; puis un § « Mise en ligne (tâche Cortex) »)
- Modify : `00_CERVEAU_MERE/05_SHIP GATE.md` (une ligne sous le titre, sans wikilink : le gate se lit dans Cortex, onglet Contrôles, depuis `controles.json` et `perf.json`)

**Interfaces :**
- Produces :
  - `chemin_css(...)`, la règle de `cheminDe` en Python : `body > <tag>:nth-of-type(<rang>)` pour chaque niveau. Le rang compte les frères de même balise. Si la planche n'a pas de `<body>`, la racine en tient lieu.
  - `controler(dossier: Path) -> tuple[dict, list[str]]` rend le rapport et les refus. La CLI `controler <dossier>` :
    - écrit `<dossier>/controles.json` (indenté, UTF-8) seulement sans refus ;
    - imprime `controles.json : <n> fautes`, et sort 0 ;
    - sinon imprime les refus et sort 1.
  - `perf(accueil: Path, produit: Path, apercu: str) -> dict`. La CLI `perf --accueil <json> --produit <json> --apercu <url> --sortie <fichier>` écrit le fichier et sort 0.

`controles.json` :

```json
{ "version": 3,
  "portes": {
    "halal": { "fait": false, "fautes": [ { "id": "m1", "regle": "fausse rareté", "planche": "Produit.dc.html", "cible": "body > x-dc:nth-of-type(1) > section:nth-of-type(2) > p:nth-of-type(1)", "texte": "« Plus que 3 en stock »" } ] },
    "brand": { "fait": false, "fautes": [] },
    "cro":   { "fait": false, "fautes": [] },
    "seo":   { "fait": true,  "fautes": [] } } }
```

Règles de `controler` :
- `version` vient du nom du dossier `v<N>` ;
- les fautes `m<k>` sont recalculées à chaque passage, numérotées dans l'ordre des planches du canvas puis du document ;
- si un `controles.json` lisible existe, ses fautes `j<k>` et le `fait` de halal, brand et cro sont gardés ;
- sinon ces trois `fait` valent `false` ;
- `seo.fait` vaut toujours `true` ;
- refus :
  - `controles.json illisible` ;
  - une faute jugée hors schéma (clés, id `^j\d{1,3}$` unique dans la porte, `regle` de 1 à 80, planche du canvas, `cible` nulle ou au motif `CIBLE`, `texte` de 1 à 300) ;
  - plus de 100 fautes dans une porte.
- planches lues : celles du canvas, sauf `*Mobile.dc.html`, qui importent leur page ordinateur.

Mesures (écarts 5 et 6) :

| Porte | Règle (`regle`) | Où | `texte` | `cible` |
|---|---|---|---|---|
| halal | nom de la règle de `fautes()` | texte propre de chaque élément | « … » (l'extrait, 200 car. au plus) | l'élément |
| halal | `délai de plus de 30 jours` | idem | idem | l'élément |
| seo | `un seul H1` | pages | « Aucun H1 » ou « N H1 » | `null` ou le 2e H1 |
| seo | `longueur du H1` | pages | « H1 de N caractères : de 10 à 70 » | le H1 |
| seo | `alt` | toute planche | « Image sans texte alternatif » | l'image |
| seo | `intro de collection` | `Collection.dc.html` | « Pas de texte d'introduction de 20 mots au moins » | `null` |

`perf.json` :

```json
{ "apercu": "https://x.myshopify.com/?preview_theme_id=1", "a_mesurer": null,
  "fautes": [ { "id": "accueil-lcp", "regle": "LCP", "planche": "Accueil.dc.html", "cible": null, "texte": "LCP de 3,4 s sur l'aperçu téléphone : 2,5 s au plus." } ] }
```

Règles de `perf` :
- Lit les rapports Lighthouse JSON : `finalDisplayedUrl` (sinon `finalUrl`), `audits["largest-contentful-paint"].numericValue`, `audits["total-byte-weight"].numericValue` et `len(audits["errors-in-console"].details.items)`.
- Un rapport absent ou illisible : `a_mesurer` vaut « rapport Lighthouse illisible (<page>) », et `fautes` est vide.
- Une URL finale dont le chemin commence par `/password` : `a_mesurer` vaut « l'aperçu s'ouvre sur la page de mot de passe », et `fautes` est vide.
- Les ids possibles, toujours dans cet ordre :

  | id | Planche | Condition |
  |---|---|---|
  | `accueil-lcp` | `Accueil.dc.html` | LCP ≥ 2 500 ms |
  | `produit-lcp` | `Produit.dc.html` | LCP ≥ 2 500 ms |
  | `produit-poids` | `Produit.dc.html` | plus de 2 Mo |
  | `accueil-console` | `Accueil.dc.html` | au moins une erreur |
  | `produit-console` | `Produit.dc.html` | au moins une erreur |

  Textes : « LCP de X s sur l'aperçu téléphone : 2,5 s au plus. », « Page produit de X Mo : 2 Mo au plus. » et « N erreur(s) dans la console. ». Les nombres s'écrivent avec une virgule et une décimale.

- [ ] **Step 1 : tests qui échouent**, avec `_toile`, `_completes` et `_page` du fichier :
  - `test_chemin_css` :
    - dans `<body><x-dc><section></section><section><p>a</p><p>b</p></section></x-dc></body>`, le second `<p>` donne `body > x-dc:nth-of-type(1) > section:nth-of-type(2) > p:nth-of-type(2)` ;
    - sans `<body>`, même résultat.
  - `test_controler_mesure` : une toile complète où :
    - `Produit.dc.html` contient `<p>Plus que 3 en stock</p>` et `<p>Livraison en 35 jours</p>` ;
    - `Accueil.dc.html` porte deux `<h1>` et un `<img src="a.webp">` ;
    - `Collection.dc.html` n'a pas d'intro.

    Attendus :
    - halal : 2 fautes `m1` `fausse rareté` et `m2` `délai de plus de 30 jours`, avec la cible du `<p>` ;
    - seo : `un seul H1` (« 2 H1 ») pour Accueil, `alt` et `intro de collection` ;
    - `halal.fait`, `brand.fait` et `cro.fait` à `false`, `seo.fait` à `true`, `version` à 3 pour un dossier `v3` ;
    - `<p>Livraison en 7 à 12 jours</p>` ne donne rien.
  - `test_controler_garde_le_juge` :
    - un `controles.json` existant avec `cro: {fait: true, fautes: [j1]}` et une vieille `m9` en halal ;
    - après `controler`, `j1` et `cro.fait` restent, et `m9` a disparu.
  - `FAUTES_CONTROLES` (paramétré, un refus attendu chacun) :
    - `j1` sur `Absente.dc.html` ;
    - `cible: "div.x"` ;
    - `texte` de 301 caractères ;
    - id `x1` ;
    - deux `j1` ;
    - une clé `en_trop` ;
    - un fichier `{` (illisible).
  - `test_perf` (dicts Lighthouse minimaux écrits en JSON) :
    - accueil : LCP 3 400, 1 Mo, 2 erreurs ; produit : LCP 1 200, 3 Mo, 0 erreur. Donne `accueil-lcp`, `produit-poids` et `accueil-console`, dans cet ordre, avec « LCP de 3,4 s sur l'aperçu téléphone : 2,5 s au plus. » ;
    - `finalDisplayedUrl` en `https://x.myshopify.com/password` : `a_mesurer` vaut « l'aperçu s'ouvre sur la page de mot de passe », et `fautes` est vide ;
    - un fichier produit absent : `a_mesurer` vaut « rapport Lighthouse illisible (produit) ».
- [ ] **Step 2 :** `python3 _Scripts/test_maquette_store.py`. Expected : FAIL (`controler` inconnu).
- [ ] **Step 3 : implémenter.**
  - Un parseur `HTMLParser` qui rend, pour chaque élément, sa balise, ses attributs, son texte propre et `chemin_css`.
  - Les règles HALAL viennent de `regles_copy.REGLES`, filtrées par nom : aucune copie de motif.
  - Les sous-commandes s'ajoutent à côté de `verifier-releve`.
- [ ] **Step 4 :** `python3 _Scripts/test_maquette_store.py`. Expected : PASS.
- [ ] **Step 5 : recettes.**
  - **Recette maquette, § 4.** Ajouter après le 1 :
    - « `python3 _Scripts/maquette_store.py controler Niches/<niche>/maquette/v<N>/` » ;
    - puis juger, sans rien corriger de ce qu'on relève :
      - HALAL : chaque image de `img/` regardée, aucune femme ; transparence sur commande dite sur Produit ou Livraison ;
      - Brand : nom, voix et promesse du BRIEF § 0 ;
      - CRO : la checklist § 2 du SHIP GATE, page par page, téléphone d'abord ;
    - ajouter ses fautes `j1`, `j2`… et passer `fait` à `true` sur les trois portes ;
    - relancer `controler` jusqu'à zéro refus ;
    - copier `controles.json` dans `$CORTEX_RELAIS_SORTIE/toile/`.
  - **Recette maquette, § 6 « Contrôles ».** Le schéma ci-dessus et ses règles, une ligne chacune.
  - **Recette build, « Perf après le code ».** Les commandes de la tâche 2 (`consigneCode`), et le repli « mot de passe » de l'écart 2.
  - **Recette build, « Mise en ligne (tâche Cortex) ».** Les trois gestes de la tâche 7 (`consigneMiseEnLigne`), leurs lectures, et l'écriture `statut: live` / `live_depuis` après le 3 seulement.
- [ ] **Step 6 : commit vault**

```bash
git add _Scripts/maquette_store.py _Scripts/test_maquette_store.py "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant).md" "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md" "00_CERVEAU_MERE/05_SHIP GATE.md"
git commit -m "feat(controles): maquette_store controler and perf, recipes for the controls report, Perf after code and going live"
```

---

### Task 2: Lire le rapport (Cortex)

**Files :**
- Create : `src/lib/maquette/controles.ts`, `controles.test.ts` (pur)
- Create : `src/lib/sites/controles.ts`, `controles.test.ts` (server-only)
- Modify : `src/lib/relais/maquette-fichiers.ts` (`Genre`, `cheminToile`, `versionDeMaquette`), `maquette-fichiers.test.ts`
- Modify : `src/lib/relais/taches.ts` (`formeTache` : `code` reçoit `maquette: {version}`)
- Modify : `src/lib/relais/maquette.ts` (`consigneMaquette`, `consigneCode`), `maquette.test.ts`

**Interfaces :**
- Consumes : `lireObjetToile`, `fichiersVersion` (`src/lib/maquette/toile.ts`), `CIBLE`, `LigneChaine` (`chantiersDe`).
- Produces, dans `src/lib/maquette/controles.ts` :
  - `PORTES`, `type Porte`, `LIBELLES_PORTES: Record<Porte, string>` ;
  - `type Faute = { id: string; regle: string; planche: string; cible: string | null; texte: string }` ;
  - `type Controles = Record<Exclude<Porte, "perf">, { fait: boolean; fautes: Faute[] }>` ;
  - `type Perf = { aMesurer: string | null; fautes: Faute[] }` ;
  - `lireControles(brut: unknown, version: number, planches: string[]): Controles | null` ;
  - `lirePerf(brut: unknown, planches: string[]): Perf | null` ;
  - `type EtatPorte = { porte: Porte; etat: "bon" | "a_corriger" | "apres_code" | "inconnu"; raison: string | null; fautes: Faute[] }` ;
  - `etatPortes(c: Controles | null, codee: boolean, perf: Perf | null): EtatPorte[]` ;
  - `libelleEtat(e: EtatPorte): string` ;
  - `bonnes(e: EtatPorte[]): number` ;
  - `lienPlanche(niche: string, tache: string, f: Faute): string` ;
  - les phrases fixées des contrôles, en constantes exportées.
- Produces, dans `src/lib/sites/controles.ts` : `controlesDeVersion(espace: string, lignes: LigneChaine[], tache: string, version: number): Promise<EtatPorte[]>`.

Règles :
- **`lireControles`** rend `null` sur tout écart :
  - clés exactes `version` et `portes`, et `version` égale à celle demandée ;
  - `portes` avec exactement les clés halal, brand, cro et seo ;
  - `fait` booléen ;
  - fautes selon les valeurs fixées, `planche` dans `planches`.
- **`lirePerf`** suit les mêmes règles sur `{ apercu, a_mesurer, fautes }` : `apercu` est une chaîne, `a_mesurer` vaut `null` ou une chaîne de 1 à 200 caractères.
- **`etatPortes`** :
  - `c` null : les 4 premières portes sont « inconnu » avec la phrase « Pas de rapport… » ;
  - `fait` à false : « inconnu », avec « Claude Code n'a pas fini cette porte. » ;
  - au moins une faute : `a_corriger` ;
  - sinon `bon` ;
  - Perf :
    - `!codee` : `apres_code` ;
    - `perf` null : « inconnu », avec « Perf pas mesurée… » ;
    - `aMesurer` : « inconnu », avec « Perf à mesurer : <raison>. » ;
    - sinon comme les autres.
- **`libelleEtat`** : « bon », « 1 à corriger » ou « N à corriger », « après le code », « inconnu ».
- **`lienPlanche`** : `/sites/<niche>?tache=<tache>&planche=<encodé>`, plus `&cible=<encodé>` si la cible n'est pas nulle.
- **`controlesDeVersion`** :
  - planches : les `.dc.html` de `fichiersVersion` ;
  - `controles.json` lu par `lireObjetToile`, puis `JSON.parse` ;
  - le code : la dernière ligne `code` dont `parent === tache` ; `codee` si elle est `finie` ;
  - sa `perf.json` lue sous `(espace, code.id, code.chantier.version)` ;
  - une lecture qui lève donne les 5 portes « inconnu », avec « Lecture du rapport impossible pour le moment : recharge la page. » ;
  - un fichier absent ou un JSON illisible donne `null`.
- **`cheminToile`** :
  - genre `maquette` : accepte aussi `controles.json` ;
  - nouveau genre `code` : seul `perf.json` passe.
- **`versionDeMaquette`** accepte le type `code`.
- **`formeTache`** ajoute `code` à la liste qui reçoit `maquette: {version}`.
- **`consigneMaquette`**, après l'étape 1 actuelle :
  - `2. python3 _Scripts/maquette_store.py controler ${dossier}, puis juge HALAL (chaque image, aucune femme ; transparence sur commande), Brand (BRIEF § 0) et CRO (SHIP GATE § 2, téléphone d'abord) : ajoute tes fautes j1, j2… dans controles.json, passe fait à true sur ces trois portes, relance controler jusqu'à zéro refus. Ne corrige pas ce que tu relèves : Raji choisit.` ;
  - les étapes suivantes sont renumérotées ;
  - l'étape de copie ajoute `controles.json` ;
  - les Livrables nomment `controles.json`.
- **`consigneCode`**, avant « Livrables » :
  - `Perf : sur le Chrome du relais (port 9444, session admin Shopify ouverte), npx -y lighthouse@12 "<aperçu>" --port=9444 --disable-storage-reset --only-categories=performance --output=json --output-path="$TMPDIR/cortex-perf-accueil.json" --quiet, puis de même sur la page /products/<un handle> de l'aperçu vers cortex-perf-produit.json ; puis python3 _Scripts/maquette_store.py perf --accueil … --produit … --apercu "<aperçu>" --sortie "$CORTEX_RELAIS_SORTIE/toile/perf.json". Si l'aperçu s'ouvre sur la page de mot de passe : tape le mot de passe du store dans ce Chrome, puis relance les deux mesures. Ne corrige rien de ce que la mesure relève.` ;
  - les Livrables nomment `perf.json`.

- [ ] **Step 1 : tests qui échouent.**
  - `src/lib/maquette/controles.test.ts` :
    - un rapport valide se relit à l'identique ;
    - `version` 2 au lieu de 3, planche `Absente.dc.html`, `cible: "div.x"`, clé `en_trop`, 101 fautes, une porte `perf` dans `portes`, deux fautes `j1` : chaque cas donne `null` ;
    - `etatPortes(null, false, null)` donne 4 portes « inconnu » avec la phrase « Pas de rapport… », puis Perf `apres_code` ;
    - `fait: false` sans faute donne « inconnu », jamais « bon » ;
    - Perf : `codee` sans `perf` donne « Perf pas mesurée… » ; `aMesurer` donne « Perf à mesurer : l'aperçu s'ouvre sur la page de mot de passe. » ;
    - `bonnes` vaut 5 seulement quand les 5 sont `bon` ;
    - `libelleEtat` : « 1 à corriger », « 2 à corriger » ;
    - `lienPlanche` encode `body > p:nth-of-type(1)`.
  - `src/lib/sites/controles.test.ts` (`fauxHeberge`, objets posés dans le bucket comme `src/lib/sites/releve.test.ts`) :
    - maquette v3 finie avec `controles.json` et un code fini qui a `perf.json` : 5 états lus ;
    - sans code : Perf `apres_code` ;
    - code fini sans `perf.json` : Perf « inconnu ».
  - `maquette-fichiers.test.ts` :
    - `controles.json` passe en `maquette` ;
    - `perf.json` passe en `code`, `autre.json` non.
  - `maquette.test.ts` :
    - `consigneMaquette` contient `maquette_store.py controler Niches/plaid/maquette/v2/` et « Ne corrige pas ce que tu relèves » ;
    - `consigneCode` contient `--port=9444 --disable-storage-reset` et `"$CORTEX_RELAIS_SORTIE/toile/perf.json"`.
  - Le test de `formeTache` (chercher `maquette: { version` dans `taches.test.ts`) : une tâche `code` v3 reçoit `maquette: { version: 3 }`.
- [ ] **Step 2 :** `npx vitest run src/lib/maquette/controles.test.ts src/lib/sites/controles.test.ts src/lib/relais`. Expected : FAIL sur les nouveaux tests.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 :** même commande, puis `npx tsc --noEmit`. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(controles): read controles.json and perf.json per version, accept them from the relay, ask for them in the consignes`.

---

### Task 3: Geste `controle`

**Files :**
- Modify : `src/lib/maquette/gestes.ts`, `gestes.test.ts`
- Modify : `src/lib/maquette/corrections.ts`, `corrections.test.ts`
- Modify : `src/lib/maquette/commentaires.ts`, `commentaires.test.ts`

**Interfaces :**
- Consumes : `controlesDeVersion`, `PORTES`, `LIBELLES_PORTES` (tâche 2).
- Produces :
  - `type ValeurControle = { porte: Porte; faute: string; regle: string; planche: string; cible: string | null; texte: string }`, ajouté à `Valeur` ;
  - `lireValeur("controle", v)` relit cette forme (clés exactes, bornes des valeurs fixées, planche au motif des planches) ;
  - `libelleGeste` : `Contrôle <Libellé> : <texte>` ;
  - `fusionner` : une faute déjà en attente (même `porte` et même `faute`) n'est pas ajoutée, et rien n'est retiré ;
  - `ajouterControles(u: string, tache: string, choix: unknown): Promise<{ ajoutes: number }>`.

Ligne envoyée (spec § Lignes envoyées au Mac) :

```
Contrôle CRO, Produit (Produit.dc.html) [body > main:nth-of-type(1) > button:nth-of-type(1)] : le bouton Ajouter sort de l'écran au défilement : corriger.
```

Sans cible, le crochet disparaît : `Contrôle SEO, Collection (Collection.dc.html) : Pas de texte d'introduction de 20 mots au moins : corriger.`

`ajouterControles`, dans l'ordre :
1. `maquette(u, tache)`, comme les autres fonctions du fichier ;
2. `choix` doit être un tableau de 1 à 100 objets aux clés exactes `porte` (dans `PORTES`) et `faute` (`^[a-z0-9-]{1,40}$`), sinon « Changement illisible. » ;
3. `controlesDeVersion(m.espace, await chantiersDe(u, { niche }), tache, m.version)`. Une faute absente des `fautes` de sa porte donne « Ce contrôle n'est plus dans le rapport. », et rien n'est enregistré ;
4. la valeur se construit depuis le rapport ;
5. les doublons du choix et les fautes déjà en attente sont sautés (`fusionner`) ;
6. une ligne par faute : `geste: "controle"`, `fichier: faute.planche`, `texte: libelleGeste(v)` ;
7. rend le nombre de lignes ajoutées.

- [ ] **Step 1 : tests qui échouent.**
  - `gestes.test.ts` :
    - `lireValeur("controle", …)` relit une valeur valide ;
    - cible `div.x`, porte `ux` ou clé en trop : `null` ;
    - `fusionner` saute la même porte et faute ;
    - libellé : `Contrôle CRO : le bouton Ajouter sort de l'écran au défilement`.
  - `corrections.test.ts` : les deux lignes ci-dessus, mot pour mot, avec les titres `Produit` et `Collection`.
  - `commentaires.test.ts` (rapport posé dans le bucket de la maquette) :
    - `[{porte:"cro", faute:"j1"}]` ajoute 1 ligne, dont la valeur reprend le texte du rapport ;
    - le même choix deux fois de suite donne 0 au second appel ;
    - `[{porte:"cro", faute:"j1", texte:"forgé"}]` : « Changement illisible. » ;
    - `[{porte:"cro", faute:"j9"}]` : « Ce contrôle n'est plus dans le rapport. », 0 ligne ;
    - 101 choix : « Changement illisible. » ;
    - une faute Perf (`accueil-lcp`) est lue dans `perf.json` du code de la version ;
    - `envoyerCorrections` envoie la ligne `Contrôle CRO, … : corriger.`.
- [ ] **Step 2 :** `npx vitest run src/lib/maquette`. Expected : FAIL sur les nouveaux tests.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(controles): controle geste, built server-side from the report, one line per fault in the batch`.

---

### Task 4: « Voir dans la planche »

**Files :**
- Modify : `src/lib/maquette/retravail.ts`, `retravail.test.ts`
- Modify : `src/app/(app)/assistant/maquette/[tache]/Retravail.tsx`, `Toile.tsx` et leurs tests
- Modify : `src/app/(app)/sites/[niche]/page.tsx`

**Interfaces :**
- Produces :
  - **dans le cadre**, sur `{cortex:"souligner", cible}` :
    - `cible` doit être une chaîne de 500 caractères au plus, au motif `CIBLE` recopié dans le script ;
    - l'élément trouvé reçoit `data-cx-faute` et `scrollIntoView({block:"center"})` ;
    - le cadre répond `{cortex:"souligne", trouve: boolean}` ;
    - le style du script gagne `[data-cx-faute]{outline:3px solid #b42318!important;outline-offset:2px!important}`.
  - `lireSouligne(data: unknown): boolean | null` (`trouve` booléen et clés exactes `cortex` et `trouve`, sinon `null`) ;
  - `PropsToile` gagne `planche?: string | null` (la planche choisie au départ si elle est dans la toile) et `cible?: string | null` ;
  - `Retravail` gagne `souligner?: string | null`. Il l'envoie après `pret`. Sur `trouve: false`, il affiche `<p role="status">Élément introuvable dans la planche : elle s'ouvre sans soulignage.</p>` ;
  - `/sites/[niche]` lit `?planche=` (motif des planches) et `?cible=` (`CIBLE`). Une valeur hors motif est ignorée.

- [ ] **Step 1 : tests qui échouent.**
  - `retravail.test.ts`, en exécutant le script dans `jsdom` comme les tests de `apercu-plan` :
    - `souligner` sur une cible présente pose `data-cx-faute` et répond `trouve: true` ;
    - absente : `trouve: false` ;
    - `div.x` ou `body > img[onerror]` : aucune réponse, aucun attribut.
  - `lireSouligne` :
    - `{cortex:"souligne", trouve:true}` donne `true` ;
    - `trouve: "oui"` ou une clé en plus donne `null`.
  - `Toile.test.tsx` : `planche: "Produit.dc.html"` ouvre Produit en Retravailler, et une planche absente de la toile garde la première.
  - `Retravail.test.tsx` : après `souligne: false`, la phrase fixée.
- [ ] **Step 2 :** `npx vitest run src/lib/maquette/retravail.test.ts "src/app/(app)/assistant/maquette"`. Expected : FAIL.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(retravail): open a planche on a flagged element and underline it, with a reply when it is gone`.

---

### Task 5: Onglet Contrôles

**Files :**
- Modify : `src/app/(app)/sites/[niche]/OngletsAtelier.tsx` (et son test)
- Create : `src/app/(app)/sites/[niche]/controles/page.tsx`, `VueControles.tsx`, `VueControles.test.tsx`, `actions.ts`, `controles.css`

**Interfaces :**
- Consumes : tâches 2 à 4, `chargerAtelier`, `Changements` et `CadreAtelier` (`AtelierCommun.tsx`), `listerCommentaires`, `SansMaquette`.
- Produces :
  - `OngletAtelier` gagne `"controles"`, et l'item « Contrôles » pointe vers `/sites/<niche>/controles?tache=` ;
  - `ajouterControlesAction(tache: string, choix: unknown): Promise<Reponse<{ ajoutes: number }>>`, sur le modèle de `src/app/(app)/sites/calquer/actions.ts` ;
  - `VueControles({ niche, tache, portes, enLot, mise })` :
    - `enLot` est un `string[]` de clés `<porte>:<faute>` en attente ;
    - `mise` est le panneau de la tâche 8, `null` jusque-là.

Page `/sites/<niche>/controles?tache=` :
- `chargerAtelier` ;
- sans maquette : `SansMaquette` ;
- sinon `controlesDeVersion`, et `listerCommentaires` pour `enLot` et la liste ;
- rendu : onglets « Contrôles » actif, `VueControles`, puis `Changements` à droite (sous les portes en 390).

`VueControles` :
- une section par porte, dans l'ordre :
  - `h2` au libellé de la porte, puis l'état (`libelleEtat`) et la raison s'il y en a une ;
  - les fautes : `texte`, la règle, le titre de la planche ;
  - les actions de chaque faute : « Voir dans la planche » (lien `lienPlanche`), et « Corriger avec Claude » ou, si elle est déjà dans le lot, « Dans le lot » (désactivé) ;
- en haut, « Tout corriger avec Claude (N) » : N fautes, toutes portes confondues, pas encore dans le lot ; absent si N vaut 0 ;
- après une action réussie, `router.refresh()` ; un refus s'affiche dans une ligne `role="alert"`.

- [ ] **Step 1 : tests qui échouent.**
  - `OngletsAtelier.test.tsx` : 4 onglets, Contrôles actif sur sa page, avec `?tache=` encodé.
  - `VueControles.test.tsx` :
    - les 5 portes dans l'ordre HALAL, Brand, CRO, SEO, Perf ;
    - « 2 à corriger », « après le code », et « inconnu » avec sa raison ;
    - le lien « Voir dans la planche » vaut `lienPlanche(...)` ;
    - une faute en lot affiche « Dans le lot », désactivé ;
    - « Tout corriger avec Claude (3) » compte 3 fautes quand 1 des 4 est déjà en lot ;
    - le bouton est absent quand tout est en lot ;
    - aucune porte ne dit « bon » quand le rapport manque.
- [ ] **Step 2 :** `npx vitest run "src/app/(app)/sites/[niche]"`. Expected : FAIL.
- [ ] **Step 3 : implémenter**, puis `npx next typegen`.
- [ ] **Step 4 :** même commande, puis `npx tsc --noEmit`. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(sites): Contrôles tab, the five gates per version with their faults, see in the planche or add to the batch`.

---

### Task 6: Voyants sur Mes sites

**Files :**
- Modify : `src/app/(app)/sites/Sites.tsx`, `Sites.test.tsx`, `page.tsx`, `p-sites.css`

**Interfaces :**
- Consumes : `controlesDeVersion`, `LIBELLES_PORTES`, `libelleEtat`.
- Produces :
  - `Site` gagne `portes: EtatPorte[] | null`. `null` vaut pour une carte sans version, ou une lecture qui a levé : la carte n'affiche alors aucun voyant ;
  - la carte montre `<ul className="st-voyants" aria-label="SHIP GATE">`, un `<li data-etat="<etat>" aria-label="<Libellé> : <libelleEtat>">` par porte, avec le libellé en texte ;
  - le genre `code` : le bouton devient « Contrôles », vers `/sites/<niche>/controles`.

- [ ] **Step 1 : tests qui échouent** (`Sites.test.tsx`) :
  - une carte `relire` avec des portes montre 5 voyants dans l'ordre, dont `aria-label="CRO : 2 à corriger"` ;
  - `portes: null` : aucun `st-voyants` ;
  - genre `code` : lien « Contrôles » vers `/sites/plaid/controles`.
- [ ] **Step 2 :** `npx vitest run "src/app/(app)/sites/Sites.test.tsx"`. Expected : FAIL.
- [ ] **Step 3 : implémenter.** Dans `page.tsx`, appeler `controlesDeVersion(espace, lignes, e.tache, e.version).catch(() => null)` pour chaque niche qui a une version, en réutilisant les lignes déjà lues pour `etatSite`.
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(sites): five SHIP GATE lights on each site card, Contrôles as the coded store's main button`.

---

### Task 7: Métier `mise_en_ligne` et garde-fou des Préférences

**Files :**
- Modify : `src/lib/relais/chantiers.ts` (`Metier`, `Lancement`, `Chantier.lancement`, `METIERS_LIBELLES`)
- Create : `src/lib/relais/mise-en-ligne.ts`, `mise-en-ligne.test.ts`
- Modify : `src/lib/relais/metiers.ts`, `src/app/(app)/assistant/CarteMetier.tsx`
- Modify : `src/lib/relais/gardefous.ts`, `gardefous.test.ts`

**Interfaces :**
- Produces :
  - `Metier` gagne `"mise_en_ligne"` ;
  - `type Lancement = { maquette: string; version: number; code: string; theme: string }`, et `Chantier.lancement?: Lancement` ;
  - `METIERS_LIBELLES.mise_en_ligne = { nom: "Mise en ligne", bouton: null, corriger: "Reprendre la mise en ligne", titre: (c) => \`Mise en ligne · ${c.niche}\` }` ;
  - `METIERS.mise_en_ligne` :
    - `prete` : niche connue et `storeUrl`, sinon `Niche inconnue : <slug>.` ou `Pas de store relié à <slug>.` ;
    - `consigne` : `consigneMiseEnLigne` ;
    - `versionSuivante` : `maxVersion("mise_en_ligne")` ;
    - `vue` : comme `variantes` ;
    - `enfant` : `null` ;
    - `nouveau` : `{ type, niche, version, lancement: p.lancement as Lancement }` ;
  - `CarteMetier` : `mise_en_ligne: null` ;
  - `consigneMiseEnLigne(c: Chantier): string`, au texte exact ci-dessous ;
  - garde-fou : `CHEMIN_PREFERENCES = /\/online_store\/preferences(?:\/|$)/`. Dans `gardeNavigateur`, après le test des lectures et avant la famille « secret » : `if (shopify && CHEMIN_PREFERENCES.test(chemin)) return MOTIFS_GARDE.ecriture;`.

Texte exact de la consigne (`<theme>`, `<niche>`, `<version>` remplacés) :

```
Objectif : mettre en ligne le store de la niche <niche>, codé depuis la maquette v<version> (thème <theme>). Trois gestes, dans cet ordre, chacun seulement s'il n'est pas déjà fait. Chaque geste qui publie attend l'accord de Raji dans sa carte : n'en contourne aucun.
Avant tout, sans rien écrire : switch-shop puis get-shop-info ; si le store n'est pas celui de la niche <niche> (🗂️ DASHBOARD.md), arrête-toi et dis pourquoi.
1. Thème : lis theme(id: "gid://shopify/OnlineStoreTheme/<theme>") { role }. MAIN : déjà fait. Sinon publie ce thème (theme_publish), puis relis jusqu'à MAIN.
2. Produits : lis products(first: 250, query: "status:draft") { nodes { id title } }, toutes les pages. Aucun : déjà fait. Sinon passe-les tous en ACTIVE en un seul appel bulk-update-product-status, puis relis jusqu'à zéro DRAFT.
3. Mot de passe : lis onlineStore { passwordProtection { enabled } }. false : déjà fait. Sinon, dans le Chrome du relais, ouvre https://admin.shopify.com/store/<handle>/online_store/preferences, décoche la protection par mot de passe, enregistre, puis relis jusqu'à false.
Après le 3 seulement : dans Niches/<niche>/_index.md, frontmatter, statut: live et live_depuis: <date du jour AAAA-MM-JJ>. Rien d'autre dans le vault.
Un geste échoue ou une carte est refusée : arrête-toi, dis lequel, et n'écris rien dans le vault. Le store n'est pas public tant que le 3 n'est pas fait.
Méthode : 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md, § Mise en ligne.
Livrable : une ligne par geste, « fait » ou « déjà fait ».
```

- [ ] **Step 1 : valider en lecture sur le vrai schéma** (mémoire « vrai schéma »). Sur le store de plaid, avec l'outil GraphQL du connecteur Shopify, en lecture seulement, lancer les trois requêtes de lecture de la consigne. Pour le thème, prendre le thème publié (`themes(roles: MAIN)`).
  - Expected : aucune erreur de schéma ni de scope.
  - Noter les trois réponses dans le ledger.
  - Si une requête est refusée, corriger la consigne avant d'aller plus loin.
- [ ] **Step 2 : tests qui échouent.**
  - `mise-en-ligne.test.ts` :
    - la consigne pour `{ niche: "plaid", lancement: { version: 4, theme: "123", … } }` contient `gid://shopify/OnlineStoreTheme/123` ;
    - les gestes 1, 2 et 3 sont dans cet ordre ;
    - elle contient « Après le 3 seulement ».
  - `gardefous.test.ts` :
    - `browser_click` avec `element: "Case à cocher"` et `browser_click` avec `element: "Enregistrer"` sur `https://admin.shopify.com/store/x/online_store/preferences` : motif `ecriture` ;
    - `browser_snapshot` sur la même page : `null` ;
    - `browser_click` sur `https://admin.shopify.com/store/x/products` avec `element: "Enregistrer"` : `null` (inchangé) ;
    - `mcp__claude_ai_Shopify__bulk-update-product-status` avec `{ status: "ACTIVE" }` : `ecriture` ;
    - `theme_publish` : `ecriture`.
  - Un test de `metiers` (chercher celui de `boutiques_meta`) : `METIERS.mise_en_ligne.nouveau` porte `lancement`, et `prete` refuse une niche sans store.
- [ ] **Step 3 :** `npx vitest run src/lib/relais`. Expected : FAIL sur les nouveaux tests.
- [ ] **Step 4 : implémenter.**
- [ ] **Step 5 :** même commande, puis `npx tsc --noEmit`. Expected : PASS.
- [ ] **Step 6 : commit** : `feat(relais): mise_en_ligne task in three idempotent steps, and a guard card on any Shopify preferences action`.

---

### Task 8: Lancer la mise en ligne

**Files :**
- Create : `src/lib/sites/mise-en-ligne.ts`, `mise-en-ligne.test.ts`
- Modify : `src/app/(app)/sites/[niche]/controles/actions.ts` (`mettreEnLigneAction`), `page.tsx`, `VueControles.tsx`, `VueControles.test.tsx`

**Interfaces :**
- Consumes : tâches 2, 5 et 7, `etatSite`, `apercuStore`, `lireTache`, `lireVoyantMac`, `proposerChantier`, `confirmerTache`, `annulerTache`.
- Produces :
  - `type EtatMise = { genre: "aucune" } | { genre: "en_cours"; id: string } | { genre: "arretee"; id: string } | { genre: "finie"; id: string }` ;
  - `etatMiseEnLigne(lignes: LigneChaine[], niche: string): EtatMise`. La plus haute version de `mise_en_ligne` de la niche décide : statut vivant donne `en_cours`, `finie` donne `finie`, tout autre statut donne `arretee` ;
  - `themeDeLApercu(lien: string | null): string | null`, les chiffres de `preview_theme_id` ;
  - `lancerMiseEnLigne(u: string, niche: string): Promise<{ id: string }>` ;
  - `mettreEnLigneAction(niche: string): Promise<Reponse<{ id: string }>>` ;
  - `type PanneauMise = { bonnes: number; codee: boolean; enLigne: boolean; etat: EtatMise; horsLigne: string | null }`, passé à `VueControles` par `mise`.

`lancerMiseEnLigne`, dans cet ordre, chaque refus avec sa phrase fixée et sans tâche :
1. `SLUG` et `getNiche`, sinon « Niche inconnue. » ;
2. `enLigne(n)` : « Le store est déjà en ligne. » ;
3. `etatSite(n, lignes).genre !== "code"` : « Le store n'est pas encore codé : la mise en ligne vient après le code. » ;
4. `etatMiseEnLigne` à `en_cours` : « La mise en ligne est déjà en cours. » ;
5. `apercuStore` du code, puis `themeDeLApercu` à null : « Aperçu absent : Claude Code doit recoder le store. » ;
6. `bonnes(controlesDeVersion(...)) < 5` : « Contrôles : N sur 5. La mise en ligne demande 5 sur 5. » ;
7. voyant `hors_ligne` : « Claude Code n'est pas connecté : <libellé>. » ;
8. dans le fil de la dernière maquette, `proposerChantier(u, fil, "mise_en_ligne", niche, { lancement: { maquette: e.tache, version: e.version, code: e.code, theme } })`, puis `confirmerTache`. En cas d'échec : `annulerTache`, puis relancer l'erreur.

Panneau « Mise en ligne » de `VueControles`, sous les portes. Un seul état s'affiche, le premier qui s'applique :

| Condition | Phrase | Bouton |
|---|---|---|
| `enLigne` | « Le store est en ligne. » | aucun |
| `finie` | « Mise en ligne finie par Claude Code : le store passe en ligne dès que le vault est à jour. » | aucun |
| `!codee` | « Le store n'est pas encore codé : la mise en ligne vient après le code. » | « Mettre en ligne » désactivé |
| `en_cours` | « Claude Code met le store en ligne. » | « Mettre en ligne » désactivé |
| `bonnes < 5` | « Mettre en ligne demande 5 portes sur 5 : N pour l'instant. » | « Mettre en ligne » désactivé |
| `arretee` | « La mise en ligne s'est arrêtée. Reprendre repart du geste raté. » | « Reprendre la mise en ligne » |
| sinon | « 5 portes sur 5 : la mise en ligne attend ton GO. » | « Mettre en ligne » |

Toujours affiché : « Ton GO : chaque geste qui publie attend ton accord dans sa carte. ». Si `horsLigne`, le bouton est désactivé et la raison du voyant s'affiche. Un refus du serveur s'affiche dans une ligne `role="alert"`.

- [ ] **Step 1 : tests qui échouent.**
  - `mise-en-ligne.test.ts` (`fauxHeberge`, vault en fichiers, rapport et `perf.json` posés dans le bucket, appareil en ligne par `battement` comme `src/lib/sites/meta.test.ts`) :
    - **refus** :
      - pas codé ;
      - 4 sur 5 (Perf « inconnu ») ;
      - niche `live` ;
      - Claude Code hors ligne ;
      - aperçu sans `preview_theme_id` ;
      - aucune tâche `mise_en_ligne` créée dans chacun de ces cas.
    - **5 sur 5** :
      - une tâche confirmée, dont le `lancement` porte `theme: "123"` et le fil de la maquette ;
      - relancée : « La mise en ligne est déjà en cours. », une seule tâche ;
      - une v1 échouée puis relancée : une v2 neuve.
    - `etatMiseEnLigne` : aucune, en cours, finie, et la v2 échouée qui l'emporte sur la v1 finie.
    - `themeDeLApercu("https://a.myshopify.com/?preview_theme_id=123")` donne `"123"`, et `null` donne `null`.
  - `VueControles.test.tsx` : les 7 lignes du tableau ; le bouton désactivé avec la raison hors ligne ; la phrase du GO toujours là.
- [ ] **Step 2 :** `npx vitest run src/lib/sites/mise-en-ligne.test.ts "src/app/(app)/sites/[niche]/controles"`. Expected : FAIL.
- [ ] **Step 3 : implémenter.** La page calcule `PanneauMise` : `bonnes(portes)`, `e.genre === "code"`, `enLigne(n)`, `etatMiseEnLigne(lignes, niche)` et le voyant.
- [ ] **Step 4 :** même commande, puis `npx tsc --noEmit`. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(sites): Mettre en ligne at five gates out of five, rechecked server-side, with Reprendre after a stop`.

---

### Task 9: Vérification, relecture, mise en ligne

- [ ] **Step 1 : tout lancer.**
  - Run : `npx vitest run && npx eslint "src/app/(app)/sites" src/lib/maquette src/lib/relais src/lib/sites && npx next build`.
  - Côté vault : `python3 _Scripts/test_maquette_store.py`.
  - Expected : tout passe. Une erreur eslint dans un fichier que la branche ne touche pas se note, sans se corriger.
- [ ] **Step 2 : e2e hébergé.** Ajouter à `e2e/heberge/sites.spec.ts` :
  - un compte neuf ouvre `/sites/plaid/controles` et `/sites/plaid/controles?tache=x&planche=../a&cible=javascript:1` : page introuvable, sans erreur ;
  - `/sites` tient en 390 px.

  Puis : `NEXT_PUBLIC_SUPABASE_URL=http://127.0.0.1:3230 NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_faux_cortex npx next build && npx playwright test --project=heberge e2e/heberge/sites.spec.ts`. Expected : PASS. Puis `npx next typegen`.
- [ ] **Step 3 : relecture de branche** par un relecteur neuf, sur Sonnet (règle de budget de Raji). Lui donner :
  - le diff `origin/main...sites-v2-lot4` ;
  - la spec ;
  - ce plan et sa Review Focus ;
  - les lignes `Ruling:` du ledger.
- [ ] **Step 4 : sur GO de Raji**, et sans migration :
  1. `git fetch`, puis rebase sur `origin/main` si main a bougé, puis tsc, vitest et `next build`. Si main a amené une migration, vérifier qu'elle est en prod (`supabase migration list`) ;
  2. la chaîne toute en `&&` : ancêtre, push sur main, `git archive origin/main`, copie de `~/Documents/ecom-cockpit-cerveau/.vercel/project.json`, `vercel deploy --prod --yes --archive=tgz` (mémoire « deploy »).
- [ ] **Step 5 : contrôle de Raji en prod**, sur plaid :
  - une nouvelle version de maquette (une correction suffit) arrive avec `controles.json` ;
  - l'onglet Contrôles montre les 5 portes, et Perf « après le code » ;
  - « Voir dans la planche » souligne l'élément, ou dit qu'il est introuvable ;
  - « Corriger avec Claude » ajoute la ligne au lot ;
  - les voyants paraissent sur la carte de Mes sites ;
  - la mise en ligne réelle attend un store prêt : ce lot ne publie rien de lui-même.
- [ ] **Step 6 : fermer.**
  - `pgrep -fl ~/Dev/cortex-chantiers/sites-v2-lot4` doit être vide ;
  - puis `git worktree remove --force` et `git branch -D sites-v2-lot4`, une fois vérifié qu'elle est dans `origin/main` ;
  - noter le commit en prod dans la mémoire `cortex-sites-v2-maquette` et sa ligne d'index.

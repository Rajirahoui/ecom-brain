# Cortex : les pages Sites (plan)

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** une entrée « Sites » qui liste les sites de toutes les niches, et un site qui se retravaille :
- clic sur un texte : on le réécrit ;
- clic sur le reste : on le commente ;
- un lot de changements part au Mac et fait la v+1 ;
- une fois codé, l'aperçu Shopify réel.

**Architecture :**
- **Sélection dans la planche :** un script de même origine (`__retravail.js`), injecté par la route à jeton comme `__composants.js`. Il parle au parent par `postMessage`, et le parent n'écoute que son iframe.
- **Changements :** ce sont les commentaires existants, avec deux colonnes (`cible`, `avant`).
- **Pages :** `/sites` et `/sites/[niche]` réutilisent le chargement et la `Toile` de `/assistant/maquette/[tache]`.

**Tech Stack:** Next.js 16 (Suspense + `connection()`), vitest (environnement node), faux Supabase `e2e/faux-supabase.mjs`.

**Spec:** `docs/superpowers/specs/2026-11-30-cortex-sites-design.md`. Maquette validée : canvas Cortex, planches `Sites`, `Site`, `SiteCode`, `SitesMobile`, `SiteMobile`.

## Global Constraints

- **Worktree :** `~/Dev/cortex-chantiers/sites`, branche `sites`, depuis main f21c466.
- **Copie visible :** zéro cadratin ; boutons de 44 px au téléphone (390).
- **Isolation :** le cadre reste `sandbox="allow-scripts"` sans `allow-same-origin`, avec la CSP_TOILE inchangée. Le parent accepte un message seulement si `event.source === iframe.contentWindow` et si sa forme est validée.
- **Bornes :** `cible` fait 500 caractères au plus, `avant` et `texte` 2 000 au plus. Un texte réécrit identique à l'avant, ou vide, est refusé.
- **Source unique :** le vault. Rien n'écrit dans une planche ni dans Shopify depuis la page.
- **Zéro faux état :** sans maquette, sans aperçu ou sans lien, la page le dit tel quel.
- **Livraison :** `npx next build` avant tout push. Push et déploiement sur GO de Raji seulement. Messages de commit en anglais.

## Review Focus

- **Message forgé par la planche** (`{cortex:"clic"}` avec 1 Mo de texte ou du HTML) : il est borné, rendu en texte, et jamais pris d'un autre cadre.
- **Re-rendu de la planche par son runtime après l'aperçu :** le texte réécrit peut disparaître de la planche, mais la liste des changements reste juste.
- **Niche dont la dernière version tourne encore sur le Mac :** la carte dit « Le Mac dessine », jamais « à relire ».
- **Code fini sans lien d'aperçu dans le compte rendu :** « Lien d'aperçu absent », jamais un lien inventé.
- **Changement envoyé puis page rechargée :** il n'est ni renvoyé ni perdu (`envoye_v`).

---

### Task 1 : données et texte des corrections

**Files:**
- Create: `supabase/migrations/20261218100000_cortex_sites.sql`
- Modify:
  - `e2e/faux-supabase.mjs` (colonnes `cible`, `avant` de `cortex_maquette_commentaires`) ;
  - `src/lib/maquette/commentaires.ts` ;
  - `src/lib/maquette/corrections.ts` ;
  - `src/app/(app)/assistant/maquette/[tache]/actions.ts`.
- Test:
  - `src/lib/maquette/corrections.test.ts` (créé s'il n'existe pas) ;
  - `src/lib/maquette/commentaires.test.ts`.

**Interfaces:**
- Produces:
  - `Commentaire` gagne `cible: string | null; avant: string | null` ;
  - `ajouterCommentaire(u, tache, { fichier, texte, x?, y?, cible?, avant? })` ;
  - `texteCorrections(lignes: { fichier; texte; cible?; avant?; description? }[], titres)` ;
  - `ajouterCommentaireAction(tache, fichier, texte, extra?: { cible?: string; avant?: string; description?: string })`.

- [ ] **Tests rouges :**
  - « texte réécrit : `Titre (Fichier), texte « avant » [cible] : remplacer mot pour mot par « après ».` » ;
  - « élément : `Titre (Fichier), élément « description » [cible] : commentaire.` » ;
  - « planche : inchangé » ;
  - « avant identique au texte, vide, cible au-delà de 500 : refusé » ;
  - « cible et avant enregistrés et relus par `listerCommentaires` ».
- [ ] **Implémentation :**
  - migration : `alter table public.cortex_maquette_commentaires add column if not exists cible text check (char_length(cible) <= 500), add column if not exists avant text check (char_length(avant) <= 2000);` ;
  - `description` n'est pas stockée : elle est ajoutée au texte du commentaire d'élément, sous la forme « description » en tête.
- [ ] `npx vitest run src/lib/maquette src/lib/espaces` vert, puis commit `feat(sites): element and text changes on a mockup version`.

### Task 2 : script de sélection dans la planche

**Files:**
- Create:
  - `src/lib/maquette/retravail.ts`, avec les fonctions pures `estTexte(el)`, `cheminDe(el)`, `lireClic(data)` (validation), et `RETRAVAIL`, le script servi au cadre ;
  - `src/lib/maquette/retravail.test.ts`.
- Modify: `src/app/api/maquette/[jeton]/[...chemin]/route.ts`, `src/lib/maquette/composants.ts` (`injecterComposants` pose aussi `__retravail.js`).
- Test: `src/app/api/maquette/[jeton]/[...chemin]/route.test.ts`.

**Interfaces:**
- Produces:
  - `type Clic = { genre: "texte" | "element"; cible: string; description: string; texte: string; rect: { x: number; y: number; w: number; h: number } }` ;
  - `lireClic(data: unknown): Clic | null` ;
  - messages `{cortex:"mode",actif}` et `{cortex:"apercu",cible,texte}` du parent vers le cadre, `{cortex:"clic",...Clic}` du cadre vers le parent.

- [ ] **Tests rouges :**
  - « `cheminDe` : `body > main:nth-of-type(1) > h1:nth-of-type(1)` sur un arbre factice » ;
  - « `estTexte` : h1 de texte oui, div avec une image non, bouton de texte oui » ;
  - « `lireClic` refuse : autre `cortex`, genre inconnu, cible > 500, texte > 2 000, rect non fini ; tronque `description` à 120 » ;
  - route : « `__retravail.js` servi en text/javascript avec la CSP, injecté après `__composants.js` ».
- [ ] **Implémentation :**
  - `RETRAVAIL` est construit depuis les mêmes fonctions (`estTexte.toString()`, `cheminDe.toString()`) pour que le test couvre le code servi ;
  - inactif par défaut ;
  - actif : contour au survol, clic capturé avec `preventDefault` et `stopPropagation`, `parent.postMessage(..., "*")` ;
  - sur `apercu` : `textContent` de la cible.
- [ ] Vitest vert, puis commit `feat(sites): pick an element inside the sandboxed board`.

### Task 3 : mode Retravailler dans la toile

**Files:**
- Create:
  - `src/app/(app)/assistant/maquette/[tache]/Retravail.tsx`, avec `VueRetravail` (planche en grand, pont de messages) et `Editeur` (popover au bureau, feuille du bas sous 760 px) ;
  - `Retravail.test.tsx`.
- Modify: `Toile.tsx` (segment « Retravailler / Toile », Retravailler par défaut quand `mode="site"`), `Commentaires.tsx` (ligne de texte réécrit : avant barré, après), `maquette.css`.

**Interfaces:**
- Consumes: `lireClic`, `ajouterCommentaireAction(tache, fichier, texte, extra)`.
- Produces: `ToileVue` prop `mode?: "site" | "assistant"` et `retourLibelle?: string`.

- [ ] **Tests rouges :**
  - « mode site : segment Retravailler pressé, planche choisie en grand, consigne « Clic sur un texte : tu le réécris » » ;
  - « `Editeur` texte : textarea prérempli de l'avant, OK désactivé si inchangé ou vide » ;
  - « `Editeur` élément : textarea vide, libellé « Commenter » » ;
  - « `Commentaires` : un changement de texte montre l'avant barré et l'après » ;
  - « le pont ignore un message dont la source n'est pas l'iframe » (fonction pure `accepter(event, fenetre)`).
- [ ] **Implémentation :**
  - le parent envoie `{cortex:"mode",actif:true}` au chargement de l'iframe ;
  - l'éditeur est placé avec `rect × échelle` ;
  - OK → action → `apercu` vers le cadre → `router.refresh()`.
- [ ] Vitest vert, puis commit `feat(sites): rework a board, rewrite texts and comment elements`.

### Task 4 : pages Sites

**Files:**
- Create:
  - `src/lib/sites/etat.ts`, avec `etatSite(niche, lignes, maintenant)` pur ;
  - `src/lib/sites/etat.test.ts` ;
  - `src/app/(app)/sites/{page.tsx, Sites.tsx, p-sites.css, demande.ts}` ;
  - `src/app/(app)/sites/[niche]/page.tsx`, `src/app/(app)/sites/nouveau/page.tsx` (lance l'Assistant comme `/niches/nouvelle`).
- Modify:
  - `src/components/rubriques.ts` (`{ href: "/sites", nom: "Sites", icone: "site" }` après Niches) ;
  - `design/maquette-v3/icones.json` (`site`) ;
  - `src/app/(app)/assistant/maquette/[tache]/page.tsx` : extraire `chargerToile(u, tache)` dans `src/lib/maquette/charger.ts`, partagé par les deux pages.
- Test: `src/app/(app)/sites/Sites.test.tsx`, `src/components/rubriques.test.ts` si présent.

**Interfaces:**
- Produces: `type EtatSite = { niche: string; marque: string | null; genre: "relire" | "mac" | "code" | "en_ligne" | "vide" | "arretee"; version: number | null; tache: string | null; enAttente: number; apercu: ApercuStore | null }`.

- [ ] **Tests rouges :**
  - `etatSite` :
    - « sans maquette : vide » ;
    - « dernière version en cours : mac » ;
    - « finie non validée : relire » ;
    - « enfant code fini : code, avec apercu » ;
    - « enLigne : en_ligne » ;
    - « statut abandonnée : arretee ».
  - `Sites` :
    - « une carte par niche, arrêtées repliées en bas » ;
    - « Pas encore de site : lien `/sites/nouveau?niche=` ».
  - « rubrique Sites après Niches ».
- [ ] `/sites/[niche]` :
  - charge la dernière version de maquette de la niche, puis rend `Toile` avec `mode="site"` et le retour « Sites » ;
  - si l'enfant code est fini, ajoute le bloc d'aperçu (`apercuStore`, lien, captures) et « Retravailler ».
- [ ] « Faire le site avec l'IA » :
  - `demandeSite(niche)` : texte visible « Fais le site de la niche <slug>. » ;
  - consigne cachée : poser « Partir de zéro » ou « Calquer une boutique » par `poser_question`, puis `proposer_maquette_store`.
- [ ] Vitest, tsc et `next build` verts, puis commit `feat(sites): sites list and a site page per niche`.

### Task 5 : vérifier et livrer

- [ ] `npx vitest run && npx tsc --noEmit && npx next build`.
- [ ] Relecture finale neuve (Sonnet) sur la Review Focus. Corrections : test rouge d'abord.
- [ ] GO de Raji pour la migration `20261218100000`, le push et le déploiement. Puis vérification des routes en production.

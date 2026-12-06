# Cortex Sites v2, lot 1 (atelier rapatrié, liste enrichie) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `/sites` redevient la liste des sites avec vignette, état, changements en attente et bon bouton, et `/sites/<niche>` rouvre l'atelier Retravailler sur la dernière version de maquette.

**Architecture:**
- On reprend le code supprimé le 01/12 (commit `8c95c2a`, lire dans `8c95c2a^`), sur `origin/main` à jour.
- On garde ce que le 01/12 a apporté : lien public du site sans code myshopify, lien « Ouvrir dans Claude Design ».
- La logique d'état reste une fonction pure testée.
- Les pages serveur lisent les tâches et le stockage des versions et ne tombent jamais sur une lecture ratée.
- Aucun onglet dans l'atelier : un seul onglet existe à ce lot (spec § Objectifs 2).

**Tech Stack:** Next.js App Router (server components, `connection()`, `Suspense`), TypeScript, Vitest + `react-dom/server`, Supabase via les libs existantes.

**Spec:** `docs/superpowers/specs/2026-12-06-cortex-sites-v2-design.md` (vault Ecom Brain), § 1 et 2, lot 1. Maquette : planches `Main`, `Atelier`, `SitesMobile`, `AtelierMobile` de https://claude.ai/artifact/8GJTaV2CFYB2aSWrY3TvxD.

## Global Constraints

- Dépôt : `~/Documents/ecom-cockpit`, base `origin/main` (le `main` local est périmé). Travail dans un worktree `~/Dev/cortex-chantiers/sites-v2`, jamais sous `~/Documents`.
- Aucun sous-titre sous le titre de page (commit 72953af).
- Copie visible : « Claude Code » ou « Claude », jamais « Mac », « relais » ni « ordinateur » pour désigner l'exécutant.
- Le code `*.myshopify.com` n'apparaît jamais en texte, seulement dans un `href`.
- Liens externes : `target="_blank" rel="noreferrer"`, avec `<span aria-hidden="true">↗</span>`.
- Aucun état inventé : une lecture ratée (vignette, changements, version) donne une carte qui en dit moins, jamais un faux chiffre ni « 0 » présenté comme lu.
- Charte du 03/12 : texte et boutons `#1d1d1f`, fond `#fafafa`, accent `--accent-fort` (#128042), doux #E3F6EB, bord #BDEFD3. Reprendre les variables CSS existantes de l'app.
- Téléphone 390 : la grille passe en une colonne. L'atelier garde le comportement mobile de `Toile` (feuille du bas).
- Aucune migration à ce lot.
- `npx next build` passe avant tout push (mémoire « next build seul voit use server »).

## Review Focus

1. **Stockage d'une version illisible** (canvas.json absent ou cassé) : la carte s'affiche sans vignette ni nombre de planches, et la page ne tombe pas. Test en tâche 2 (`resumeToile`) et tâche 3 (rendu sans vignette).
2. **Une niche qui n'a qu'un canvas Claude Design**, sans tâche de maquette : on attend « Reprendre dans l'atelier », pas « Faire le site avec l'IA » nu, et l'atelier ne plante pas. Tests en tâches 3 et 4.
3. **Une niche abandonnée qui a des versions** : repliée dans « Arrêtées (N) », jamais dans la grille. Test en tâche 3.
4. **Slug forgé dans l'URL** (`/sites/Plaid`, `/sites/../x`, `?niche=a%20b`) : 404, jamais une requête. Test de `estSlug` en tâche 4.
5. **Une version plus récente que la version codée** : la carte dit « vN à relire », et l'atelier explique que l'aperçu vient d'une autre version. État testé en tâche 1, bandeau repris tel quel en tâche 5.

---

### Task 0: Worktree

- [ ] **Step 1: Créer le worktree et installer**

```bash
git -C ~/Documents/ecom-cockpit fetch origin
git -C ~/Documents/ecom-cockpit worktree add ~/Dev/cortex-chantiers/sites-v2 -b sites-v2-lot1 origin/main
cd ~/Dev/cortex-chantiers/sites-v2 && npm ci
```
Expected : `npx vitest run src/app/\(app\)/sites` passe (état de départ).

---

### Task 1: État d'un site (fonction pure)

**Files:**
- Create: `src/lib/sites/etat.ts`, à reprendre de `8c95c2a^:src/lib/sites/etat.ts`
- Test: `src/lib/sites/etat.test.ts`, à reprendre de `8c95c2a^:src/lib/sites/etat.test.ts`

**Interfaces:**
- Produces :
  - `type GenreSite = "vide" | "mac_dessine" | "relire" | "arret" | "mac_code" | "code" | "en_ligne" | "arretee"`
  - `type LigneSite = { id: string; parent: string | null; statut: string; chantier?: Chantier | null }`
  - `type EtatSite = { niche: string; label: string; marque: string | null; genre: GenreSite; version: number | null; tache: string | null; code: string | null; codeDe: string | null; storeUrl: string | null }`
  - `function etatSite(n: Niche, lignes: LigneSite[]): EtatSite`

  Le paramètre `enAttente` (mort en v1) et le champ `enAttente` sont **retirés** : le compte vient de la page (tâche 3).

- [ ] **Step 1: Reprendre le test et retirer `enAttente`**

```bash
git show "8c95c2a^:src/lib/sites/etat.test.ts" > src/lib/sites/etat.test.ts
```
Dans le test « dernière version finie, non validée », remplacer l'appel par `etatSite(niche(), [m("a", 1, "finie"), m("b", 2, "finie", "a")])` et l'attente par `{ genre: "relire", version: 2, tache: "b" }`.

- [ ] **Step 2: Lancer, voir échouer**

Run : `npx vitest run src/lib/sites/etat.test.ts`
Expected : FAIL, « Failed to resolve import "./etat" ».

- [ ] **Step 3: Reprendre `etat.ts` sans `enAttente`**

`git show "8c95c2a^:src/lib/sites/etat.ts" > src/lib/sites/etat.ts`, puis retirer `enAttente` de la signature, du type et de `base`. Garder l'import `enLigne` de `@/lib/vault/niches` (`(n: Niche) => boolean`, vérifié sur main le 06/12). Celui de `src/lib/etat/temps.ts` est une autre fonction (`(vuLe, maintenant)`), ne pas le prendre.

- [ ] **Step 4: Lancer, voir passer**

Run : `npx vitest run src/lib/sites/etat.test.ts`
Expected : 7 tests PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/sites/etat.ts src/lib/sites/etat.test.ts
git commit -m "feat(sites): bring back the site state of a niche, without the dead pending-count parameter"
```

---

### Task 2: Résumé d'une version (vignette et nombre de planches)

**Files:**
- Create: `src/lib/sites/resume.ts` (pur, sans `server-only`)
- Create: `src/lib/sites/vignette.ts`, repris de `8c95c2a^:src/lib/sites/vignette.ts` et réécrit autour de `resumeToile`
- Test: `src/lib/sites/resume.test.ts`

**Interfaces:**
- Consumes : `rangees(t: Toile)` et `captureDe(fichier: string)` de `@/lib/maquette/rangees` ; `fichiersVersion`, `lireObjetToile` de `@/lib/maquette/toile` ; `signerJeton` de `@/lib/maquette/jeton`.
- Produces :
  - `function resumeToile(toile: unknown, presents: Set<string>): { premiere: string | null; planches: number } | null` : `null` si `toile` n'est pas un canvas v3 avec `boards` objet. `premiere` = la capture (`captureDe`) de la première planche, dans l'ordre des rangées, dont la capture est présente. `planches` = nombre d'entrées de `boards`.
  - `async function apercuVersion(espace: string, tache: string, version: number): Promise<{ vignette: string | null; planches: number } | null>` (server-only) : `null` sans `canvas.json` ou s'il est illisible. `vignette` = `/api/maquette/<jeton>/<capture encodée>` ou `null`.

- [ ] **Step 1: Écrire le test**

```ts
import { describe, expect, it } from "vitest";
import { resumeToile } from "./resume";

const toile = { v: 3, boards: { "Accueil.dc.html": { x: 0, y: 0, w: 1440, h: 900 }, "AccueilMobile.dc.html": { x: 1520, y: 0, w: 390, h: 1600 } }, order: ["Accueil.dc.html", "AccueilMobile.dc.html"] };

describe("résumé d'une version", () => {
  it("la première planche dont la capture est arrivée, et le nombre de planches", () => {
    expect(resumeToile(toile, new Set(["canvas.json", "Accueil.webp", "AccueilMobile.webp"]))).toEqual({ premiere: "Accueil.webp", planches: 2 });
  });
  it("capture de la première absente : la suivante", () => {
    expect(resumeToile(toile, new Set(["AccueilMobile.webp"]))?.premiere).toBe("AccueilMobile.webp");
  });
  it("aucune capture : pas de vignette, le compte reste", () => {
    expect(resumeToile(toile, new Set())).toEqual({ premiere: null, planches: 2 });
  });
  it.each([null, "x", { v: 2, boards: {} }, { v: 3, boards: null }, { v: 3 }])("toile illisible %j : null", (t) => {
    expect(resumeToile(t, new Set())).toBeNull();
  });
});
```

- [ ] **Step 2: Lancer, voir échouer**

Run : `npx vitest run src/lib/sites/resume.test.ts`
Expected : FAIL, import introuvable.

- [ ] **Step 3: Implémenter `resumeToile` dans `resume.ts`, puis `apercuVersion` dans `vignette.ts`**

`apercuVersion` :
1. lit `fichiersVersion` ;
2. parse `canvas.json` dans un `try` ;
3. appelle `resumeToile` ;
4. signe le jeton seulement s'il y a une `premiere`.

- [ ] **Step 4: Lancer, voir passer**

Run : `npx vitest run src/lib/sites`
Expected : PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/sites/resume.ts src/lib/sites/resume.test.ts src/lib/sites/vignette.ts
git commit -m "feat(sites): summarize a mockup version, first captured board and board count"
```

---

### Task 3: Liste des sites (`/sites`)

**Files:**
- Modify: `src/app/(app)/sites/Sites.tsx` (réécrit), `src/app/(app)/sites/page.tsx`, `src/app/(app)/sites/p-sites.css`
- Test: `src/app/(app)/sites/Sites.test.tsx` (réécrit)

**Interfaces:**
- Consumes : `EtatSite`, `etatSite` (tâche 1) ; `apercuVersion` (tâche 2) ; `listerCommentaires(u, tache)`, dont les lignes portent `envoye_v` ; `domainePublic`, `hote` (déjà utilisés par la page actuelle) ; `listNiches()` **sans filtre** (les abandonnées vont dans « Arrêtées »).
- Produces :
  - `type Site = EtatSite & { enAttente: number | null; vignette: string | null; planches: number | null; site: string | null; maquette: string | null }`. `enAttente: null` = illisible.
  - `function SitesVue({ sites }: { sites: Site[] })`

Copie fixée par la maquette `Main` et la spec § 1 :

| genre | étiquette | bouton principal (`href`) |
|---|---|---|
| vide | Pas encore de site | `Faire le site avec l'IA` (`/sites/nouveau?niche=<n>`) ; si `maquette` : `Reprendre dans l'atelier` (`/sites/nouveau?niche=<n>&reprendre=1`) |
| mac_dessine | Claude Code dessine la v<N> | `Suivre` (`/sites/<n>`) |
| relire | v<N> à relire | `Relire la v<N>` (`/sites/<n>`) |
| arret | La v<N> s'est arrêtée | `Voir la v<N>` (`/sites/<n>`) |
| mac_code | Claude Code code le store | `Suivre` (`/sites/<n>`) |
| code | Codé, aperçu Shopify | `Voir l'aperçu` (`/sites/<n>`) |
| en_ligne | En ligne | `Ouvrir l'atelier` (`/sites/<n>`) |

Le reste de la carte :
- **Ligne de faits** :
  - `v<N> · <planches> planches` si `planches` ;
  - puis, en `relire` :
    - `enAttente > 0` : `<k> changement(s) pas encore envoyé(s)` ;
    - `enAttente === null` : rien.
- **Liens secondaires** : `Ouvrir le site ↗` si `site`, `Ouvrir dans Claude Design ↗` si `maquette`.
- **Arrêtées** : `<details>` avec le résumé `Arrêtées (<k>)`, une ligne par niche (marque, puis `Voir la maquette` si `tache`).
- **En-tête** : `<h1>Sites</h1>` seul. Ni onglet « À aller voir », ni « Calquer une boutique » : ils arrivent au lot 3.

- [ ] **Step 1: Écrire le test**

```tsx
import { describe, expect, it } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { SitesVue, type Site } from "./Sites";

const base = { label: "x", code: null, codeDe: null, storeUrl: null, enAttente: 0, vignette: null, planches: null, site: null, maquette: null };
const s = (o: Partial<Site> & Pick<Site, "niche" | "genre">): Site => ({ ...base, marque: o.niche, version: null, tache: null, ...o }) as Site;
const carte = (h: string, nom: string) => h.split("<article").find((c) => c.includes(nom)) ?? "";

describe("page Sites", () => {
  const h = renderToStaticMarkup(<SitesVue sites={[
    s({ niche: "plaid", marque: "Douce Veillée", genre: "relire", version: 2, tache: "t2", enAttente: 3, planches: 24, vignette: "/api/maquette/j/Accueil.webp", site: "https://8dhv-aa.myshopify.com", maquette: "https://claude.ai/artifact/abc" }),
    s({ niche: "doudou", marque: "Calinuage", genre: "relire", version: 1, tache: "t1", enAttente: 1 }),
    s({ niche: "poele", genre: "vide" }),
    s({ niche: "vieux", genre: "vide", maquette: "https://claude.ai/artifact/def" }),
    s({ niche: "chat", marque: "Chateliers", genre: "arretee", version: 3, tache: "t9" }),
  ]} />);

  it("version à relire : étiquette, faits, bouton vers l'atelier", () => {
    const c = carte(h, "Douce Veillée");
    expect(c).toContain("v2 à relire");
    expect(c).toContain("v2 · 24 planches");
    expect(c).toContain("3 changements pas encore envoyés");
    expect(c).toContain('href="/sites/plaid"');
    expect(c).toContain("Relire la v2");
    expect(c).toContain('src="/api/maquette/j/Accueil.webp"');
  });
  it("un seul changement : au singulier", () => expect(carte(h, "Calinuage")).toContain("1 changement pas encore envoyé<"));
  it("liens externes ; le code myshopify jamais en texte", () => {
    const c = carte(h, "Douce Veillée");
    expect(c).toContain('href="https://claude.ai/artifact/abc" target="_blank" rel="noreferrer"');
    expect(c).toContain("Ouvrir dans Claude Design");
    expect(c.replace(/href="[^"]*"/g, "")).not.toContain("myshopify");
  });
  it("sans site : faire avec l'IA ; avec un canvas Claude Design seul : reprendre dans l'atelier", () => {
    expect(carte(h, "poele")).toContain('href="/sites/nouveau?niche=poele"');
    expect(carte(h, "vieux")).toContain('href="/sites/nouveau?niche=vieux&amp;reprendre=1"');
    expect(carte(h, "vieux")).toContain("Reprendre dans l&#x27;atelier");
  });
  it("arrêtée : repliée en bas, jamais dans la grille", () => {
    expect(carte(h, "Chateliers")).toBe("");
    expect(h).toContain("Arrêtées (1)");
    expect(h).toContain('href="/sites/chat"');
  });
  it("aucune vignette : aucune image ; aucun sous-titre sous le titre", () => {
    expect(carte(h, "Calinuage")).not.toContain("<img");
    expect(h).toMatch(/<h1>Sites<\/h1>(?!<p)/);
  });
});
```

- [ ] **Step 2: Lancer, voir échouer**

Run : `npx vitest run "src/app/(app)/sites/Sites.test.tsx"`
Expected : FAIL sur les attentes de copie.

- [ ] **Step 3: Réécrire `SitesVue` et la page**

`SitesVue` : partir de `8c95c2a^:src/app/(app)/sites/Sites.tsx`, avec le tableau de copie ci-dessus et sans le `<p>` d'aide sous le titre.

`page.tsx` reprend `8c95c2a^:src/app/(app)/sites/page.tsx`. Changements :
- `listNiches()` sans filtre ;
- `etatSite(n, lignes)` ;
- `enAttente` : compte des `envoye_v === null` en `relire`. `null` si la lecture échoue, `0` hors `relire` ;
- `apercuVersion(...).catch(() => null)` ;
- `site` calculé comme la page actuelle (`domainePublic`, sinon `https://${hote(storeUrl)}`) ;
- `maquette: n.maquetteUrl`.

CSS : reprendre `8c95c2a^:src/app/(app)/sites/p-sites.css`, couleurs de la charte. Sous 820 px, grille en une colonne.

- [ ] **Step 4: Lancer, voir passer**

Run : `npx vitest run "src/app/(app)/sites"`
Expected : PASS.

- [ ] **Step 5: Commit**

```bash
git add "src/app/(app)/sites"
git commit -m "feat(sites): site cards with thumbnail, state, pending changes and the next action; stopped niches folded"
```

---

### Task 4: Faire ou reprendre le site avec l'IA (`/sites/nouveau`)

**Files:**
- Create: `src/app/(app)/sites/demande.ts`, repris de `8c95c2a^`
- Create: `src/app/(app)/sites/nouveau/page.tsx`, repris de `8c95c2a^`
- Test: `src/app/(app)/sites/demande.test.ts`

**Interfaces:**
- Consumes : `LancerNiche` (`../../niches/nouvelle/LancerNiche`), `lienNiche` (`../../niches/nouvelle/demande`), `getNiche` (`@/lib/vault/niches`).
- Produces :
  - `function estSlug(s: unknown): s is string` : `/^[a-z0-9]+(?:-[a-z0-9]+)*$/`.
  - `function demandeSite(niche: string, maquetteUrl?: string | null): { texte: string; consigne: string }`.
    - Sans `maquetteUrl` : la consigne de `8c95c2a^`.
    - Avec : même consigne, plus une ligne avant l'étape 2 : « Une maquette Claude Design existe pour cette niche (<url>). Si ses fichiers sont dans le vault (`Niches/<niche>/maquette-v*/`), pars d'eux : proposer_maquette_store doit les redessiner au format de la recette, sans rien inventer. »
    - `texte` avec reprise : `Reprends le site de la niche <niche> dans l'atelier.`

- [ ] **Step 1: Écrire le test**

```ts
import { describe, expect, it } from "vitest";
import { demandeSite, estSlug } from "./demande";

describe("faire le site avec l'IA", () => {
  it("sans maquette : la consigne guidée habituelle", () => {
    const d = demandeSite("plaid");
    expect(d.texte).toBe("Fais le site de la niche plaid.");
    expect(d.consigne).toContain("Partir de zéro");
    expect(d.consigne).not.toContain("Claude Design");
  });
  it("avec un canvas Claude Design : reprendre, en partant des fichiers du vault", () => {
    const d = demandeSite("plaid", "https://claude.ai/artifact/abc");
    expect(d.texte).toBe("Reprends le site de la niche plaid dans l'atelier.");
    expect(d.consigne).toContain("https://claude.ai/artifact/abc");
    expect(d.consigne).toContain("Niches/plaid/maquette-v*/");
  });
  it.each(["plaid", "poele-inox"])("slug valide %s", (s) => expect(estSlug(s)).toBe(true));
  it.each(["Plaid", "../x", "a b", "", "a--b", null, 3])("slug refusé %j", (s) => expect(estSlug(s)).toBe(false));
});
```

- [ ] **Step 2: Lancer, voir échouer**

Run : `npx vitest run "src/app/(app)/sites/demande.test.ts"`
Expected : FAIL, import introuvable.

- [ ] **Step 3: Implémenter `demande.ts` et la page**

La page fait `notFound()` si `!estSlug(niche)`. Avec `reprendre=1`, elle lit `getNiche(niche)` et passe `n.maquetteUrl` (`notFound()` si la niche n'existe pas).

- [ ] **Step 4: Lancer, voir passer**

Run : `npx vitest run "src/app/(app)/sites"`
Expected : PASS.

- [ ] **Step 5: Commit**

```bash
git add "src/app/(app)/sites/demande.ts" "src/app/(app)/sites/demande.test.ts" "src/app/(app)/sites/nouveau"
git commit -m "feat(sites): make or take back a niche site with the guided Assistant"
```

---

### Task 5: Atelier (`/sites/<niche>`)

**Files:**
- Create: `src/app/(app)/sites/[niche]/page.tsx`, repris de `8c95c2a^`

**Interfaces:**
- Consumes :
  - `estSlug` (tâche 4), `etatSite` (tâche 1) ;
  - `chargerToile(u, tache)` (`@/lib/maquette/charger`) ;
  - `Toile` avec `mode="site"`, `retour="/sites"`, `retourLibelle="Sites"`, `baseVersion={"/sites/<n>?tache="}`, `bandeau` ;
  - `apercuStore` (`@/lib/relais/apercu`), `ApercuDuStore` (`../../assistant/CarteTacheMac`) ;
  - `chantiersDe`, `lireTache` (`@/lib/relais/taches`).

Comportement : celui de `8c95c2a^`. Différences :
- `estSlug` à la place de la regex en ligne ;
- état sans tâche :
  - `Faire le site avec l'IA`, ou `Reprendre dans l'atelier` si `n.maquetteUrl` (mêmes `href` que tâche 3) ;
  - plus `Ouvrir dans Claude Design ↗` si `n.maquetteUrl`.

  Classes de bouton de la tâche 3.

- [ ] **Step 1: Reprendre la page et l'adapter**

```bash
mkdir -p "src/app/(app)/sites/[niche]"
git show "8c95c2a^:src/app/(app)/sites/[niche]/page.tsx" > "src/app/(app)/sites/[niche]/page.tsx"
```
Puis appliquer les deux différences ci-dessus.

- [ ] **Step 2: Vérifier le typage et le build**

Run : `npx tsc --noEmit && npx next build`
Expected : aucune erreur, la route `/sites/[niche]` listée.

- [ ] **Step 3: Vérifier dans l'app comme un client neuf**

Lancer `npm run dev` avec le banc local à faux services (mémoire « audit clics », `AUDIT_SORTIE`), puis ouvrir :
- `/sites` :
  - une carte « vN à relire » ;
  - une carte « Pas encore de site » ;
  - un compte sans store relié ;
  - à 1440 et à 390 px ;
- `/sites/<niche>` :
  - planche cliquable en Retravailler ;
  - retour « Sites » ;
  - feuille du bas à 390 px ;
- `/sites/Plaid` : 404.

Expected : rien ne tombe, aucune console d'erreur, aucun « Mac » dans la copie.

- [ ] **Step 4: Commit**

```bash
git add "src/app/(app)/sites/[niche]"
git commit -m "feat(sites): the workshop again, latest mockup version in Rework mode with the Shopify preview once coded"
```

---

### Task 6: Vérification finale et mise en ligne

- [ ] **Step 1: Tout lancer**

Run : `npx vitest run && npx eslint "src/app/(app)/sites" src/lib/sites && npx next build`
Expected : tout passe.

- [ ] **Step 2: Relecture de branche** par un relecteur neuf, sur le diff `origin/main...sites-v2-lot1`.

- [ ] **Step 3: Sur GO de Raji**, fusionner dans `main`, pousser, puis déployer selon la mémoire « deploy » : `vercel deploy` enchaîné en `&&` après le push, depuis un `git archive` de `main`, jamais depuis le worktree.

- [ ] **Step 4: Fermer le chantier** : `pgrep -fl ~/Dev/cortex-chantiers/sites-v2` vide, puis `git worktree remove`. Noter le commit en prod dans la mémoire `cortex-sites-v2-maquette`.

---

## Lots suivants

Chacun aura son plan, écrit quand le précédent est en ligne, depuis la même spec :
- lot 2 : Sections et Marque ;
- lot 3 : Calquer et À aller voir ;
- lot 4 : Contrôles et mise en ligne ;
- lot 5 : En ligne.

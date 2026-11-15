# Cockpit, plan 1 : socle et lecture du vault (Implementation Plan)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Une app Next.js locale qui affiche l'Accueil (tâches dues), les Niches, la fiche niche et la Recherche en lisant le vault, et qui coche les tâches en réécrivant le seul champ `taches` du frontmatter.

**Architecture:** Next.js App Router, un seul processus sur `127.0.0.1`. Une couche `src/lib/vault/` lit les `.md` et `.xlsx` du vault (chemin dans `VAULT_DIR`) ; les pages sont des Server Components ; une seule écriture, par Server Action, sur le champ `taches`. Aucune API externe dans ce plan.

**Tech Stack:** Node 22, Next.js 15 (App Router, TypeScript), Tailwind 4, `yaml` 2 (YAML 1.2, ne convertit pas les dates), `exceljs` 4, `react-markdown` 9 + `remark-gfm` 4, Vitest 3.

**Spec:** `docs/superpowers/specs/2026-11-15-cockpit-interface-design.md` (sections 3, 5.2, 5.3, 5.4, étapes 1 et 2 de la section 6).

**Plans suivants (hors de celui-ci) :** 2 Performance et Contenu (Shopify, GSC, caches) · 3 Back : hébergement, moteur d'actions, cerveau (`2026-11-15-cockpit-plan-3-back-cerveau-hebergement.md`) · 5 Actions métier (audit, articles, recherche) · 6 Passe design.

## Global Constraints

- Dépôt : `~/Documents/ecom-cockpit/`, git à lui, jamais dans le vault. Chemin du vault par `VAULT_DIR` (`.env.local`, valeur `/Users/rajirahoui/Documents/Ecom Brain`).
- Écoute uniquement sur `127.0.0.1` (`next dev -H 127.0.0.1 -p 3210`, idem `next start`).
- Dans ce plan, la seule écriture autorisée dans le vault est le champ `taches` de `Niches/<slug>/_index.md`. Tout le reste du fichier reste octet pour octet.
- Aucun chiffre ni donnée d'exemple affichés : un bloc sans source affiche « Non branché ».
- Interface en français. Zéro tiret cadratin (—) dans les textes de l'interface.
- Statuts du pipeline (verbatim vault) : `brief → offre → design → copy → build → seo → gate → live → feedback`, ou `abandonnée`.
- « Aujourd'hui » = date du jour à `Europe/Paris`.

## Review Focus

1. Noms de fichiers à accents sous macOS (`Synthèse.md` peut être en NFD sur disque) : le fichier doit être trouvé quand même. Test dans la tâche 4.
2. Le frontmatter change sur disque entre la lecture et le clic (session Claude Code en parallèle) : l'écriture est refusée avec un message, jamais d'écrasement. Test dans la tâche 3.
3. Dates YAML (`updated: 2026-11-02`) : restent des chaînes `AAAA-MM-JJ`, pas des objets Date décalés d'un jour par le fuseau. Test dans la tâche 2.
4. Niche sans `BRIEF NICHE.md`, sans `store_url`, ou avec un statut inconnu : la page s'affiche, avec « pas de store » ou « étape inconnue ». Test dans la tâche 2.
5. Campagne sans `Synthèse.md` ni classeur (campagnes 3, 4, 14, 16, 17) : elle apparaît dans la liste avec ce qu'elle a. Test dans la tâche 4.

---

### Task 1: Squelette de l'app et ossature

**Files:**
- Create: `~/Documents/ecom-cockpit/` (via `npx create-next-app@15 ecom-cockpit --ts --tailwind --app --src-dir --eslint --no-turbopack --import-alias "@/*"`)
- Create: `src/lib/config.ts`, `src/components/Shell.tsx`, `src/components/StoreSelect.tsx`, `src/app/layout.tsx` (remplace), `vitest.config.ts`, `.env.local`, `.env.example`
- Test: `src/lib/config.test.ts`

**Interfaces:**
- Produces: `vaultDir(): string` (lit `process.env.VAULT_DIR`, lève `Error("VAULT_DIR absent ou introuvable")` si vide ou si le dossier n'existe pas) ; `Shell` (barre latérale : Accueil `/`, Niches `/niches`, Recherche `/recherche`, Performance `/performance`, Contenu & SEO `/contenu`, puis séparateur, Actions `/actions`, Réglages `/reglages`) ; `StoreSelect` (lit et écrit `?store=<slug>`, option « Tous » = paramètre absent, options tirées de `listNiches()` de la tâche 2, injectées en props).

- [ ] **Step 1:** Créer le projet, ajouter `vitest`, scripts `dev`/`start` avec `-H 127.0.0.1 -p 3210`, `test: vitest run`. `git init`, premier commit.
- [ ] **Step 2: Test qui échoue** — `config.test.ts` : `vaultDir()` lève si `VAULT_DIR` vaut `""` ; lève si le dossier n'existe pas ; rend le chemin quand il existe (dossier temporaire).
- [ ] **Step 3:** `npm test` → FAIL (module absent).
- [ ] **Step 4:** Implémenter `vaultDir()`, `Shell`, `StoreSelect`. Pages `/performance`, `/contenu`, `/actions`, `/reglages` rendent un titre et « Non branché ».
- [ ] **Step 5:** `npm test` → PASS ; `npm run dev`, `curl -s http://127.0.0.1:3210/performance | grep -c "Non branché"` → `1` ou plus.
- [ ] **Step 6:** Commit `feat: app shell, sidebar and vault config`.

### Task 2: Lecture des niches

**Files:**
- Create: `src/lib/vault/frontmatter.ts`, `src/lib/vault/niches.ts`
- Create: `tests/fixtures/vault/Niches/{chat,doudou,vide}/_index.md`, `tests/fixtures/vault/Niches/doudou/BRIEF NICHE.md`
- Test: `src/lib/vault/niches.test.ts`

**Interfaces:**
- Produces:
  - `splitFrontmatter(text: string): { fm: Record<string, unknown>; fmRaw: string; body: string }` (parse avec `yaml` en schéma `core`, YAML 1.2)
  - `type Tache = { quoi: string; quand?: string; fait: boolean }`
  - `type Niche = { slug: string; label: string; marque: string | null; statut: string; etape: number | null; storeUrl: string | null; updated: string | null; taches: Tache[]; journal: string[]; mtimeMs: number; hasBrief: boolean }`
  - `listNiches(root = vaultDir()): Promise<Niche[]>` (dossiers de `Niches/` qui ont un `_index.md`, triés par `updated` décroissant)
  - `getNiche(slug: string, root = vaultDir()): Promise<Niche | null>`
  - `ETAPES: Record<string, number>` = `{ brief: 2, offre: 3, design: 4, copy: 5, build: 6, seo: 7, gate: 8, live: 9, feedback: 10 }` ; `abandonnée` et inconnu donnent `null`.
- `label` = frontmatter `niche` ; `marque` = frontmatter `marque` de `BRIEF NICHE.md` s'il existe, sinon `null` ; `storeUrl` = `store_url` non vide sinon `null` ; `journal` = `etape_suivante` découpé sur `/\s\|\|?\s/`, morceaux vides retirés, ordre conservé.

- [ ] **Step 1: Fixtures** — `chat` : statut `seo`, `store_url` rempli, `updated: 2026-11-02`, `etape_suivante: "BLOC A || BLOC B | BLOC C"`, `taches` à 2 entrées (une avec `quand: 2026-11-20`). `doudou` : statut `design`, `store_url: ""`, BRIEF avec `marque: "Calinuage"`. `vide` : statut `inconnu`, pas de `taches`, pas de BRIEF.
- [ ] **Step 2: Tests qui échouent**
  ```ts
  const n = await getNiche("chat", FIX)
  expect(n!.etape).toBe(7)
  expect(n!.updated).toBe("2026-11-02")          // chaîne, pas Date
  expect(n!.journal).toEqual(["BLOC A", "BLOC B", "BLOC C"])
  expect(n!.taches[0]).toEqual({ quoi: expect.any(String), quand: "2026-11-20", fait: false })
  expect((await getNiche("doudou", FIX))!.marque).toBe("Calinuage")
  expect((await getNiche("doudou", FIX))!.storeUrl).toBeNull()
  const v = (await getNiche("vide", FIX))!
  expect([v.etape, v.taches, v.hasBrief, v.marque]).toEqual([null, [], false, null])
  expect(await getNiche("absente", FIX)).toBeNull()
  expect((await listNiches(FIX)).map(n => n.slug)).toEqual(["chat", /* puis par updated */ ...])
  ```
- [ ] **Step 3:** `npm test` → FAIL.
- [ ] **Step 4:** Implémenter `frontmatter.ts` et `niches.ts`.
- [ ] **Step 5:** `npm test` → PASS. Contrôle sur le vrai vault : `VAULT_DIR=... npx tsx -e "import('./src/lib/vault/niches.ts').then(m=>m.listNiches()).then(l=>console.log(l.map(n=>[n.slug,n.etape,n.storeUrl,n.journal.length])))"` → 4 niches, `arbre-a-chat` en étape 7 avec `vzfbgt-k0.myshopify.com`, `poele-inox` en étape 2 avec `null`.
- [ ] **Step 6:** Commit `feat: read niches from vault frontmatter`.

### Task 3: Écriture du champ `taches`

**Files:**
- Create: `src/lib/vault/taches.ts`, `src/app/niches/[slug]/actions.ts` (Server Actions)
- Test: `src/lib/vault/taches.test.ts`

**Interfaces:**
- Consumes: `splitFrontmatter`, `getNiche`, `Tache` (tâche 2).
- Produces:
  - `class ConflitError extends Error` (message : « Le fichier a changé depuis l'affichage. Recharge la page. »)
  - `writeTaches(slug: string, taches: Tache[], expectedMtimeMs: number, root = vaultDir()): Promise<void>`
  - Server Actions `basculerTache(slug: string, index: number, fait: boolean, mtimeMs: number)` et `ajouterTache(slug: string, quoi: string, quand: string | undefined, mtimeMs: number)`, qui appellent `writeTaches` puis `revalidatePath`.
- Algorithme d'écriture (non déterminé par les tests, à suivre) : relire le fichier ; si `mtimeMs` diffère, lever `ConflitError` ; dans le texte brut du frontmatter, retirer le bloc `taches:` existant (la ligne `taches:` et les lignes suivantes qui commencent par une espace ou `-`) ; insérer le nouveau bloc sérialisé juste avant le `---` fermant ; tâche vide (`[]`) → `taches: []` ; écrire dans un fichier temporaire du même dossier puis `rename`.

- [ ] **Step 1: Tests qui échouent**
  ```ts
  // copie de la fixture chat dans un dossier temporaire
  await writeTaches("chat", [{ quoi: "X", fait: true }], mtime, TMP)
  const avant = fixtureText.replace(/taches:[\s\S]*?(?=\n---)/, "")
  const apres = (await read(TMP)).replace(/taches:[\s\S]*?(?=\n---)/, "")
  expect(apres).toBe(avant)                                  // reste octet pour octet
  expect((await getNiche("chat", TMP))!.taches).toEqual([{ quoi: "X", fait: true }])
  // niche sans champ taches : le champ est ajouté, le reste intact
  // conflit : on touche le fichier (utimes +5 s) avant l'écriture
  await expect(writeTaches("chat", [], staleMtime, TMP)).rejects.toBeInstanceOf(ConflitError)
  // quoi contenant « : » et des guillemets survit à l'aller-retour
  ```
- [ ] **Step 2:** `npm test` → FAIL.
- [ ] **Step 3:** Implémenter `taches.ts` et les Server Actions.
- [ ] **Step 4:** `npm test` → PASS.
- [ ] **Step 5:** Commit `feat: write niche tasks with conflict guard`.

### Task 4: Lecture des campagnes de recherche

**Files:**
- Create: `src/lib/vault/campagnes.ts`, `src/lib/vault/classeur.ts`
- Create: `tests/fixtures/vault/04_CERVEAU_NICHE_ET_SOURCING/Recherches/` avec trois dossiers : `2026-11-14 - Campagne 28 (Qamar v2)` (Synthèse.md **nommé en NFD**, avec frontmatter `canal`, `marche` et une section `## Verdict en une ligne`, plus `Recherche.xlsx` de 3 lignes), `2026-08-17 — Campagne 4 (top-scaling FR)` (seulement `Recherche.xlsx`), `2026-08-25 — Campagne 17 (spy)` (seulement un `.md` quelconque)
- Test: `src/lib/vault/campagnes.test.ts`

**Interfaces:**
- Produces:
  - `type Campagne = { id: string; date: string; titre: string; numero: number | null; canal: string | null; marche: string | null; resume: string | null; synthese: string | null; classeur: string | null; fichiers: string[] }` (`id` = nom du dossier encodé URL ; `synthese`, `classeur` = chemins absolus ou `null`)
  - `listCampagnes(root = vaultDir()): Promise<Campagne[]>` (triées par date décroissante, puis numéro décroissant)
  - `getCampagne(id: string, root = vaultDir()): Promise<Campagne | null>`
  - `readClasseur(path: string): Promise<{ headers: string[]; rows: string[][] }>` (première feuille, ligne 1 = en-têtes, cellules en texte, lignes entièrement vides retirées, 500 lignes max)
- Nom de dossier : `/^(\d{4}-\d{2}-\d{2})\s+[—-]\s+(.+)$/` ; numéro par `/Campagne (\d+)/`. Les dossiers qui ne matchent pas et les fichiers (`.xlsx` à la racine de `Recherches/`) sont ignorés.
- Synthèse : fichier dont le nom normalisé NFC vaut `Synthèse.md`. Classeur : `Recherche.xlsx`. `resume` : premier paragraphe sous `## Verdict en une ligne` s'il existe, sinon premier paragraphe du corps qui n'est pas un titre, coupé à 280 caractères ; `null` sans synthèse.

- [ ] **Step 1:** Générer les fixtures (le `.xlsx` par un petit script `exceljs` committé dans `tests/fixtures/make-xlsx.ts`).
- [ ] **Step 2: Tests qui échouent**
  ```ts
  const l = await listCampagnes(FIX)
  expect(l.map(c => c.numero)).toEqual([28, 17, 4])
  const c28 = l[0]
  expect(c28.synthese).not.toBeNull()                       // trouvé malgré le NFD
  expect([c28.canal, c28.marche]).toEqual(["Meta (interruption)", "Europe ouverte"])
  expect(c28.resume).toMatch(/^Top 3/)
  expect((await readClasseur(c28.classeur!)).rows).toHaveLength(3)
  const c4 = l[2]
  expect([c4.synthese, c4.resume, c4.classeur !== null]).toEqual([null, null, true])
  expect(l[1].fichiers).toHaveLength(1)
  ```
- [ ] **Step 3:** `npm test` → FAIL.
- [ ] **Step 4:** Implémenter.
- [ ] **Step 5:** `npm test` → PASS. Contrôle réel : `listCampagnes()` sur le vault → au moins 28 entrées, aucune exception, `readClasseur` sur chacun des classeurs présents sans exception.
- [ ] **Step 6:** Commit `feat: read research campaigns and workbooks`.

### Task 5: Pages Niches, fiche niche et Recherche

**Files:**
- Create: `src/lib/markdown.ts`, `src/components/Markdown.tsx`, `src/components/TacheListe.tsx` (client)
- Create: `src/app/niches/page.tsx`, `src/app/niches/[slug]/page.tsx`, `src/app/recherche/page.tsx`, `src/app/recherche/[id]/page.tsx`
- Test: `src/lib/markdown.test.ts`

**Interfaces:**
- Consumes: `listNiches`, `getNiche`, `basculerTache`, `ajouterTache`, `listCampagnes`, `getCampagne`, `readClasseur`.
- Produces: `sansWikilinks(md: string): string` (`[[a|b]]` → `b`, `[[a]]` → `a`, `![[x]]` → retiré) ; `Markdown` (react-markdown + remark-gfm, sans HTML brut).
- `/niches` : une carte par niche (marque ou label, étape « 7 / 10 · seo » ou « étape inconnue », première tâche non faite, store ou « pas de store »), filtrée par `?store`.
- `/niches/[slug]` : onglets par `?onglet=` : `vue` (barre d'étapes 0 à 10, `TacheListe` cochable + ajout), `brief` (rendu de `BRIEF NICHE.md` ou « Pas encore de BRIEF »), `store` (« Non branché », plan 2), `journal` (un bloc par entrée de `journal`). 404 si `getNiche` rend `null`.
- `TacheListe` : sur `ConflitError`, affiche le message et ne coche rien.
- `/recherche` : tableau date, campagne, canal, résumé. `/recherche/[id]` : synthèse rendue, puis tableau du classeur s'il existe, puis liste des autres fichiers en chemins.

- [ ] **Step 1: Test qui échoue** — `sansWikilinks("voir [[04_CERVEAU/00_Cerveau NICHE|NICHE]] et [[wiki/index]] ![[img.png]]")` → `"voir NICHE et wiki/index "`.
- [ ] **Step 2:** `npm test` → FAIL ; implémenter ; `npm test` → PASS.
- [ ] **Step 3:** Implémenter les quatre pages et `TacheListe`.
- [ ] **Step 4: Vérification sur le vrai vault** — `npm run build && npm start`, puis :
  - `curl -s 127.0.0.1:3210/niches | grep -c "pas de store"` → `2` (plaid, poele-inox)
  - `curl -s -o /dev/null -w "%{http_code}" 127.0.0.1:3210/niches/arbre-a-chat?onglet=journal` → `200`
  - `curl -s -o /dev/null -w "%{http_code}" 127.0.0.1:3210/niches/inexistante` → `404`
  - `/recherche` liste la campagne 28 en premier ; la fiche de la campagne 28 affiche le tableau du classeur.
  - Dans le navigateur, cocher puis décocher une tâche d'une fixture copiée (pas du vrai vault) : `git diff` du fichier ne montre que le bloc `taches`.
- [ ] **Step 5:** Commit `feat: niches, niche detail and research pages`.

### Task 6: Accueil

**Files:**
- Create: `src/lib/aujourdhui.ts`, `src/app/page.tsx` (remplace)
- Test: `src/lib/aujourdhui.test.ts`

**Interfaces:**
- Consumes: `listNiches`, `Tache`, `Niche`.
- Produces:
  - `aujourdhuiParis(now = new Date()): string` (`AAAA-MM-JJ` à `Europe/Paris`, via `Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Paris" })`)
  - `tachesDues(niches: Niche[], jour: string): { niche: Niche; tache: Tache; index: number; retard: boolean }[]` (non faites avec `quand <= jour`, triées par `quand` croissant ; `retard` si `quand < jour`)
- Page : bloc « Aujourd'hui » (tâches dues, cochables via `TacheListe`, retard en évidence), compteur « N tâches sans date » par niche, puis tuiles « Actions », « Échéances », « Chiffres » qui affichent « Non branché ». Filtrée par `?store`.

- [ ] **Step 1: Tests qui échouent**
  ```ts
  expect(aujourdhuiParis(new Date("2026-11-15T23:30:00Z"))).toBe("2026-11-16")   // minuit passé à Paris
  const d = tachesDues([nicheAvec([{quoi:"a",quand:"2026-11-10",fait:false},{quoi:"b",quand:"2026-11-15",fait:false},
                                   {quoi:"c",quand:"2026-11-20",fait:false},{quoi:"d",quand:"2026-11-01",fait:true},{quoi:"e",fait:false}])], "2026-11-15")
  expect(d.map(x => [x.tache.quoi, x.retard])).toEqual([["a", true], ["b", false]])
  ```
- [ ] **Step 2:** `npm test` → FAIL ; implémenter ; `npm test` → PASS.
- [ ] **Step 3:** `curl -s 127.0.0.1:3210/ | grep -c "Non branché"` → `3`.
- [ ] **Step 4:** Commit `feat: home with tasks due today`.

### Task 7: Découpage initial des tâches dans le vault (avec Raji)

Tâche de données, pas de code. Exécutée dans une session Claude Code ouverte sur le vault.

**Files:**
- Modify: `Niches/{arbre-a-chat,doudou-peluche,plaid,poele-inox}/_index.md` (champ `taches` seulement)
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Niche — index (template).md` (ajouter `taches: []`)
- Modify: `CLAUDE.md`, ligne « État d'une niche » du tableau Source de vérité : `(statut, étape, store, métriques, taches)` et une phrase : « une session qui fait avancer une niche met à jour `taches` en plus de `etape_suivante` »

- [ ] **Step 1:** Pour chaque niche, extraire de `etape_suivante` les « A FAIRE », « RESTE A RAJI » et « RAJI : » encore ouverts en tâches courtes (une ligne, verbe d'action, date quand le texte en donne une). Présenter la liste des 4 niches à Raji par AskUserQuestion (valider / retirer), sans rien écrire.
- [ ] **Step 2:** Après validation, écrire les `taches` (Edit sur le seul bloc frontmatter), le template et la ligne de `CLAUDE.md` (accord de Raji donné par l'approbation du spec, section 5.4).
- [ ] **Step 3: Vérification** — `git diff --stat` ne touche que ces 6 fichiers ; dans chaque `_index.md`, le diff n'ajoute que des lignes `taches` ; `Niches/Niches.base` s'ouvre dans Obsidian sans erreur ; le Cockpit affiche les tâches dues sur l'Accueil.
- [ ] **Step 4:** Commit dans le vault : `feat(niches): split next actions into dated tasks`.

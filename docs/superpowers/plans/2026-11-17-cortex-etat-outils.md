# Cortex : état réel des outils de chaque PC, plan de construction

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Réglages de Cortex en ligne (API, MCP, Skills) affiche l'état réel des outils branchés sur le PC de chaque membre, avec un bouton Tester réel, sans qu'aucune clé d'outil ne quitte le PC.

**Architecture:**
- **Sur le PC :** un script Node sans dépendance, `scripts/cortex-etat.mjs`, servi par Cortex et rangé dans `~/.cortex/`. Il teste les outils et poste les seuls résultats sur `POST /api/etat`, avec une clé d'appareil.
- **Côté serveur :** trois tables Supabase en accès serveur seul, via `clientAdmin()`, et des Server Actions pour les gestes du membre (créer ou retirer un appareil, demander un test).
- **Page Réglages :** elle garde tous ses boutons. Seuls les états, les détails et les boutons Tester et Relancer deviennent réels.
- **Écart assumé avec la spec §5.3 :** les gestes du membre (créer ou retirer un appareil, demander un test) passent par des Server Actions et non par des routes `/api/appareils` et `/api/etat/tester`. Toutes les écritures de session du code passent déjà ainsi (`niches/[slug]/actions.ts`, `equipe/actions.ts`). Seules les deux routes appelées par le PC restent des routes.

**Tech Stack:** Next.js 16.4.6 (App Router, `cacheComponents`), React 19.3, `@supabase/supabase-js` 2.119, zod 4.6.7, vitest 5.1, Playwright 1.65, Node 22.

**Spec:** `/Users/rajirahoui/Documents/Ecom Brain/docs/superpowers/specs/2026-11-17-cortex-etat-outils-design.md` (approuvée par Raji le 17/11, tous les boutons gardés).

## Global Constraints

- **Dépôt et lieu de travail :**
  - Dépôt : `Rajirahoui/ecom-cockpit`.
  - Travail dans un worktree neuf `~/Documents/ecom-cockpit-etat`, branche `etat-outils`, partie de `origin/main` après la fusion du lot « invitations ».
  - Ne jamais écrire dans `~/Documents/ecom-cockpit` (le `next dev` de Raji tourne sur 3210) ni dans `~/Documents/ecom-cockpit-auth` (autre session).
- **Ports :** 3211 pour l'e2e, 3212 pour l'e2e hébergé, 3230 et au-delà pour le faux Supabase. Jamais 3210.
- **Dépendances :** aucune nouvelle, ni dans l'app ni dans le script. Le script s'en tient à la bibliothèque standard de Node 22.
- **Tables :** le régime de `cortex_vault_files` à l'identique.
  - RLS active, `revoke all ... from anon, authenticated, public`, `grant select, insert, update, delete ... to service_role`.
  - Commentaires SQL en français.
  - Migration nommée `YYYYMMDDHHMMSS_cortex_<nom>.sql`.
- **Ce qui ne quitte jamais le PC :** clé, jeton, mot de passe, adresse e-mail, sortie brute de commande. Les journaux ne portent que des codes, jamais un message qui pourrait contenir une adresse ou une clé.
- **Ce qui ne bouge pas dans Réglages :**
  - Les boutons sans effet réel restent tels quels : actions de service hors Tester, + des clés, Ajouter la clé, Retirer, + MCP, interrupteurs, ajout de skill, plafonds.
  - Aucun bouton n'est retiré.
- **Textes de l'interface :**
  - En français, sans tiret cadratin.
  - « Non branché » quand il n'y a pas de donnée. Aucun état « Branché » sans `verifie_le`.
  - Heure de Paris : `timeZone: "Europe/Paris"`.
- **Rythme :**
  - Un passage du PC toutes les 2 minutes et au début de chaque session Claude Code.
  - Tests complets si la config a changé, si une demande attend, ou si le dernier test complet a plus de 15 minutes.
  - « Hors ligne » au-delà de 10 minutes sans contact.
  - Relecture de la page toutes les 10 s pendant 3 minutes au plus.
- **Ce qui attend le GO de Raji :**
  - `supabase db push`, le push sur `main` (mise en ligne Netlify, 15 crédits) et l'installation sur son Mac.
  - Messages de commit en anglais.

## Review Focus

1. **Cortex local et e2e sur le Mac de Raji :** la page ne doit jamais lire son vrai `~/.cortex/dernier-etat.json` pendant l'e2e. On attend que `CORTEX_ETAT_LOCAL` le remplace et que `e2e/demarrer.mjs` le pointe vers un fichier absent. Test dans la tâche 8.
2. **Une ligne de `claude mcp list` dont la commande ou l'URL contient un secret** (`--token abc123…`, `?key=…`) : seuls le nom, le type et le statut sortent. Test dans la tâche 4.
3. **Un appareil retiré dont le PC tourne encore :** `/api/etat` répond 401. Le passage s'arrête proprement, écrit `revoque` dans son journal local et ne relance pas en boucle. Test dans la tâche 5.
4. **Un rapport malformé ou trop gros** (plus de 500 lignes, `detail` de 10 Ko, `etat` inconnu, `cle` avec espaces) : réponse 400, et aucune ligne écrite ni effacée. Test dans la tâche 3.
5. **Deux appareils pour un membre, l'un hors ligne :** sélection par défaut sur le dernier vu, Tester inactif avec la raison sur l'appareil hors ligne. Un autre membre ne voit ni l'un ni l'autre. Tests dans les tâches 7 et 8.

---

## Fichiers

| Fichier | Rôle |
|---|---|
| `supabase/migrations/20261118090000_cortex_etat_outils.sql` | 3 tables |
| `e2e/faux-supabase.mjs` (modifié) | PostgREST générique par table, opérateur `in` |
| `src/lib/etat/rapport.ts` | schéma zod du rapport, constantes de taille |
| `src/lib/etat/donnees.ts` | tout accès aux 3 tables |
| `src/lib/etat/temps.ts` | `enLigne`, `ilYa` |
| `src/lib/etat/script.ts` | lecture du script servi et de sa version |
| `src/app/api/etat/route.ts` | POST, clé d'appareil |
| `src/app/api/etat/script/route.ts` | GET, clé d'appareil |
| `src/proxy.ts` (modifié) | deux entrées sans session |
| `next.config.ts` (modifié) | `outputFileTracingIncludes` du script |
| `scripts/cortex-etat.mjs` | script du PC (un seul fichier, téléchargé tel quel) |
| `scripts/cortex-etat.test.mjs` | tests du script |
| `.github/workflows/script-etat-windows.yml` | tests du script sous Windows |
| `src/app/(app)/reglages/actions.ts` | Server Actions du membre |
| `src/app/(app)/reglages/etatReel.ts` | données réelles vers lignes de Réglages |
| `src/app/(app)/reglages/AppareilsIlot.tsx` | carte « Mes appareils » |
| `src/app/(app)/reglages/page.tsx`, `ReglagesIlot.tsx`, `p-reglages.css` (modifiés) | rendu réel |
| `e2e/heberge/etat-outils.spec.ts` | parcours hébergé |

---

### Task 0: Préalables

**Files:** aucun fichier du dépôt.

- [ ] **Step 1 : vérifier que le lot invitations est fusionné.** Lancer `git -C ~/Documents/ecom-cockpit-auth status --short` et `git -C ~/Documents/ecom-cockpit fetch && git -C ~/Documents/ecom-cockpit log --oneline -5 origin/main`. Attendu : `origin/main` contient la migration `20261117120000_cortex_invitations.sql` (`git ls-tree origin/main supabase/migrations/`). Sinon, **s'arrêter** et le signaler : ce plan modifie `src/proxy.ts`, `e2e/faux-supabase.mjs` et `src/lib/hosted-access.test.ts`, que ce lot réécrit.
- [ ] **Step 2 : créer le worktree.** Lancer `git -C ~/Documents/ecom-cockpit worktree add ~/Documents/ecom-cockpit-etat -b etat-outils origin/main`, puis `cd ~/Documents/ecom-cockpit-etat && npm ci`.
- [ ] **Step 3 : ligne de base.** `npx vitest run` doit être tout vert ; noter le nombre de tests. Puis lancer `npm run e2e` : tout vert attendu, ports 3211 et 3212 libres d'abord (`lsof -iTCP:3211 -iTCP:3212 -sTCP:LISTEN` vide).
- [ ] **Step 4 : lire** `e2e/heberge/invitations.spec.ts` et `src/lib/auth/invitations.ts` tels que fusionnés. Ce sont les modèles d'accès aux tables (`clientAdmin().from()` + `verifier`) et de création d'un second membre en e2e.

---

### Task 1: Tables et faux Supabase multi-tables

**Files:**
- Create: `supabase/migrations/20261118090000_cortex_etat_outils.sql`
- Modify: `e2e/faux-supabase.mjs`
- Test: `src/lib/auth/faux-supabase.test.ts` (ajouts)

**Interfaces:**
- Produces, tables (noms de colonnes exacts, repris partout) :
  - `cortex_appareils(id uuid pk default gen_random_uuid(), user_id uuid not null references auth.users(id) on delete cascade, nom text not null check (char_length(nom) between 1 and 60), cle_empreinte text not null unique, cree_le timestamptz not null default now(), vu_le timestamptz, revoque_le timestamptz, version_script text)`, index `(user_id, revoque_le)`.
  - `cortex_etats(appareil_id uuid not null references cortex_appareils(id) on delete cascade, cle text not null, famille text not null check (famille in ('api','mcp','skill')), service text not null, libelle text not null, etat text not null check (etat in ('ok','partiel','ko','absent')), detail text not null default '', verifie_le timestamptz not null, primary key (appareil_id, cle))`.
  - `cortex_demandes_test(id uuid pk default gen_random_uuid(), appareil_id uuid not null references cortex_appareils(id) on delete cascade, cle text, demande_le timestamptz not null default now(), servie_le timestamptz)`, index partiel `(appareil_id) where servie_le is null`.
- Produces, faux : `/rest/v1/<table>` pour `cortex_invitations`, `cortex_appareils`, `cortex_etats` et `cortex_demandes_test`. Chaque table a ses propres valeurs par défaut et contraintes d'unicité ; l'opérateur `in.(a,b)` s'ajoute. Le comportement de `cortex_invitations` ne change pas.

- [ ] **Step 1 : tests du faux.** Dans `faux-supabase.test.ts`, ajouter `it("PostgREST tables d'état : défauts, unicité, filtres in et is.null")`, qui passe par `clientAdmin().from(...)` sous `fauxHeberge()` :
  - insertion `cortex_appareils` sans `id` : la ligne lue a un `id` uuid, un `cree_le` ISO et `vu_le === null` ;
  - seconde insertion avec la même `cle_empreinte` : `error.code === "23505"` ;
  - insertion de deux `cortex_etats` sur le même `(appareil_id, cle)` : la seconde rend `23505` ;
  - `.from("cortex_etats").select("*").in("appareil_id", [a, b])` rend les lignes des deux appareils ;
  - `.from("cortex_demandes_test").select("id").eq("appareil_id", a).is("servie_le", null)` ne rend que les demandes non servies ;
  - le test `cortex_invitations` existant reste vert sans modification.
- [ ] **Step 2 :** `npx vitest run src/lib/auth/faux-supabase.test.ts`. Attendu : échec « Route absente du faux Supabase ».
- [ ] **Step 3 : implémenter.** Dans `faux-supabase.mjs`, remplacer la branche à chemin unique par un registre `TABLES` : `{ [nom]: { lignes: [], defauts: () => objet, uniques: string[][] } }`.
  - Les valeurs par défaut sont posées avant d'étaler la charge.
  - L'unicité est vérifiée sur chaque jeu de colonnes et rend `409 {code:"23505"}`.
  - `in.(…)` est découpé sur les virgules.
  - Les défauts actuels de `cortex_invitations` (`id`, `cree_le`, `utilise_le`, `utilise_par`) et son unicité `empreinte` sont repris à l'identique.
- [ ] **Step 4 : écrire la migration** : les colonnes ci-dessus, le régime RLS des Global Constraints, une ligne de commentaire par table.
- [ ] **Step 5 :** `npx vitest run src/lib/auth/` doit être tout vert.
- [ ] **Step 6 : commit.** `git add supabase/migrations/20261118090000_cortex_etat_outils.sql e2e/faux-supabase.mjs src/lib/auth/faux-supabase.test.ts && git commit -m "feat: device and tool-status tables, multi-table Supabase fake"`

---

### Task 2: Accès aux données d'état

**Files:**
- Create: `src/lib/etat/rapport.ts`, `src/lib/etat/donnees.ts`, `src/lib/etat/temps.ts`
- Test: `src/lib/etat/donnees.test.ts`, `src/lib/etat/temps.test.ts`

**Interfaces:**
- Consumes : `clientAdmin()` depuis `@/lib/auth/supabase` ; les tables de la tâche 1.
- Produces :
  - `rapport.ts` :
    ```ts
    export const LIGNES_MAX = 500; export const OCTETS_MAX = 262_144;
    export const EtatOutil: z.ZodObject // { cle: /^(api|mcp|skill):[A-Za-z0-9._:@\/-]{1,200}$/, famille: "api"|"mcp"|"skill", service: string 1..80, libelle: string 1..120, etat: "ok"|"partiel"|"ko"|"absent", detail: string max 4000 (skill) / 300 (api, mcp), verifie_le: ISO datetime }
    export const Rapport: z.ZodObject // { version_script: string 1..80, etats?: EtatOutil[] max LIGNES_MAX, cles uniques, servies?: uuid[] max 50 }
    export type EtatOutil = z.infer<typeof EtatOutil>; export type Rapport = z.infer<typeof Rapport>;
    ```
  - `donnees.ts` (toutes les erreurs Supabase lèvent `Error("État des outils indisponible : " + code)`) :
    ```ts
    export type Appareil = { id: string; nom: string; cree_le: string; vu_le: string | null; version_script: string | null };
    export type Demande = { id: string; cle: string | null };
    export function empreinteCle(cle: string): string                       // sha256 hex
    export async function creerAppareil(userId: string, nom: string): Promise<{ appareil: Appareil; cle: string }> // cle = randomBytes(32).toString("base64url"), rendue une fois
    export async function appareilDeCle(cle: string): Promise<{ id: string; user_id: string } | null> // non révoqué seulement
    export async function enregistrer(appareilId: string, r: Rapport): Promise<Demande[]> // vu_le, version_script ; si etats : delete puis insert ; servies -> servie_le ; rend les demandes non servies
    export async function listerAppareils(userId: string): Promise<Appareil[]>        // non révoqués, vu_le desc nulls last
    export async function revoquerAppareil(userId: string, id: string): Promise<boolean> // revoque_le + delete etats et demandes ; false si pas à lui
    export async function lireEtats(userId: string, appareilId: string): Promise<EtatOutil[]> // vide si l'appareil n'est pas à lui
    export async function demanderTest(userId: string, appareilId: string, cle: string | null): Promise<string | null> // id de la demande, null si pas à lui ou révoqué
    export async function demandeServie(userId: string, demandeId: string): Promise<boolean>
    ```
  - `temps.ts` :
    ```ts
    export const HORS_LIGNE_MS = 600_000;
    export function enLigne(vuLe: string | null, maintenant: Date): boolean
    export function ilYa(iso: string, maintenant: Date): string // "à l'instant" (< 1 min), "il y a N min" (< 60), "il y a N h" (< 24), sinon "le JJ/MM à HH h MM" heure de Paris
    ```

- [ ] **Step 1 : tests de `temps.test.ts`.**
  - `enLigne(null, t)` vaut false ; à 9 min 59 s, true ; à 10 min 1 s, false.
  - `ilYa` à 30 s rend `"à l'instant"`, à 5 min `"il y a 5 min"`, à 3 h `"il y a 3 h"`.
  - `ilYa("2026-11-16T12:32:00Z", 2026-11-17T20:00Z)` rend `"le 16/11 à 13 h 32"`.
- [ ] **Step 2 : tests de `donnees.test.ts`** sous `fauxHeberge()`, deux membres créés par `creerCompte` :
  - `creerAppareil` rend une clé de 43 caractères ; la table ne contient que `empreinteCle(cle)` et jamais la clé en clair ;
  - `appareilDeCle(cle)` rend l'appareil, `appareilDeCle("x")` rend null, et après `revoquerAppareil` il rend null ;
  - `enregistrer` avec 2 états puis avec 1 : `lireEtats` n'en rend qu'1, `vu_le` est posé ;
  - `demanderTest` puis `enregistrer({servies:[id]})` : `demandeServie` vaut true, et la demande n'est plus rendue par `enregistrer` ;
  - le membre B : `lireEtats(B, appareilDeA)` rend `[]`, `revoquerAppareil(B, appareilDeA)` rend false, `demanderTest(B, appareilDeA, null)` rend null, `listerAppareils(B)` rend `[]` ;
  - `revoquerAppareil` efface les états et les demandes de l'appareil ;
  - tests de schéma sur `Rapport.safeParse` : 501 lignes refusées, `detail` de 301 caractères en famille `mcp` refusé et de 4000 en `skill` accepté, `etat: "vert"` refusé, `cle: "mcp:mon serveur"` refusée, deux `cle` identiques refusées.
- [ ] **Step 3 :** `npx vitest run src/lib/etat/`. Attendu : échec, modules absents.
- [ ] **Step 4 : implémenter** les trois fichiers avec les signatures ci-dessus. Le modèle est `invitations.ts` (`clientAdmin().from()` + `verifier`). `maintenant()` vaut `new Date().toISOString()`.
  - Le remplacement des états se fait par delete puis insert, écrit avec ce commentaire : `// shortcut: delete puis insert, non atomique ; une lecture peut tomber entre les deux. Passer par une fonction SQL si un écran vide est vu.`
- [ ] **Step 5 :** `npx vitest run src/lib/etat/` doit être vert.
- [ ] **Step 6 : commit.** `git commit -m "feat: device and tool-status data access"`

---

### Task 3: Routes du PC et proxy

**Files:**
- Create: `src/lib/etat/script.ts`, `src/app/api/etat/route.ts`, `src/app/api/etat/script/route.ts`
- Modify: `src/proxy.ts`, `next.config.ts`, `src/lib/hosted-access.test.ts`
- Test: `src/app/api/etat/route.test.ts`

**Interfaces:**
- Consumes : `Rapport`, `OCTETS_MAX`, `appareilDeCle` et `enregistrer` de la tâche 2.
- Produces :
  - `script.ts` : `export async function scriptServi(): Promise<{ texte: string; version: string }>`. Lit `path.join(process.cwd(), "scripts/cortex-etat.mjs")` ; `version` = les 12 premiers caractères du sha256 hex du texte. Le résultat est gardé en mémoire du processus.
  - `POST /api/etat` :
    - en-tête `Authorization: Bearer <clé>`, corps JSON `Rapport` ;
    - réponse 200 `{ version: string; demandes: { id: string; cle: string | null }[] }` ;
    - 401 si la clé est absente, inconnue ou révoquée ; 400 `{ erreur: "rapport_invalide" }` ; 413 au-delà de `OCTETS_MAX` ; 404 hors mode hébergé.
  - `GET /api/etat/script` : même clé ; 200 `text/javascript; charset=utf-8` avec l'en-tête `x-cortex-version`.
  - Proxy : `PARCOURS` gagne `"POST /api/etat"` et `"GET /api/etat/script"`. Le commentaire devient « routes ouvertes sans session : le parcours de connexion, et les deux routes du PC qui vérifient elles-mêmes leur clé ».
  - `next.config.ts` : `outputFileTracingIncludes: { "/api/etat/script": ["./scripts/cortex-etat.mjs"], "/api/etat": ["./scripts/cortex-etat.mjs"] }`.

- [ ] **Step 1 : tests de `route.test.ts`** sous `fauxHeberge()`, handlers importés directement (`import { POST } from "@/app/api/etat/route"`) :
  - sans en-tête : 401 ; `Bearer faux` : 401 ; clé d'un appareil révoqué : 401 ;
  - rapport valide avec 2 états : 200, `demandes: []`, `version` sur 12 caractères hexadécimaux, `lireEtats` en rend 2 ;
  - battement `{version_script:"x"}` après une `demanderTest` : 200, et la demande est rendue ;
  - **Review Focus 4** : un corps de 501 lignes, un `detail` de 10 000 caractères en `mcp`, `etat:"vert"` et `cle:"mcp:a b"` rendent chacun 400, et `lireEtats` rend toujours les 2 états d'avant ;
  - un corps de 300 000 octets rend 413 ;
  - hors mode hébergé (`NEXT_PUBLIC_CORTEX_HOSTED=""`) : 404 ;
  - `GET /api/etat/script` avec une bonne clé : 200, corps commençant par `#!/usr/bin/env node`, `x-cortex-version` égal à la `version` du POST ; sans clé : 401.
- [ ] **Step 2 : tests du proxy** dans `hosted-access.test.ts` : ajouter les deux routes à la copie locale de `PARCOURS`. Vérifier que `GET /api/etat`, `DELETE /api/etat` et `POST /api/etat/tester` sans session restent à 401.
- [ ] **Step 3 :** `npx vitest run src/app/api src/lib/hosted-access.test.ts`. Attendu : échec.
- [ ] **Step 4 : implémenter.**
  - Lire le corps en texte, refuser au-delà de `OCTETS_MAX` octets, puis `JSON.parse` et `Rapport.safeParse`.
  - La clé passe par `appareilDeCle`. Ne jamais journaliser l'en-tête.
  - Créer un `scripts/cortex-etat.mjs` minimal (shebang et une ligne) pour que la route ait un fichier. La tâche 4 le remplit.
- [ ] **Step 5 :** relancer les tests de l'étape 3, puis `npx vitest run`. Tout doit être vert.
- [ ] **Step 6 : commit.** `git commit -m "feat: device-key routes for tool-status reports and script download"`

---

### Task 4: Script du PC, tests des outils

**Files:**
- Modify: `scripts/cortex-etat.mjs`
- Test: `scripts/cortex-etat.test.mjs`

**Interfaces:**
- Produces, en exports nommés (le CLI suit en tâche 5) :
  ```js
  // exec injectable : (cmd, args, { cwd, timeout }) => Promise<{ code: number, stdout: string }>
  export function lireEnv(texte)            // -> { [cle]: valeur } ; accepte `KEY=v`, `export KEY="v"`, `KEY='v'`, ignore # et lignes vides
  export function lireMcpClaude(texte, maintenant) // -> EtatOutil[] famille "mcp"
  export function lireMcpCodex(json, maintenant)   // -> EtatOutil[] famille "mcp", service "codex"
  export function sansSecret(etat)          // -> etat avec detail "" si motif secret (e-mail, shpat_, sk-, sb_secret_, Bearer, suite [A-Za-z0-9_-]{32,})
  export async function testerTout({ exec, fetch, home, vault, maintenant }) // -> EtatOutil[] (déjà passés par sansSecret)
  ```
- `cle`, `service` et `libelle` par outil (repris par la tâche 7) :

| Outil | `cle` | `service` | `libelle` | Test |
|---|---|---|---|---|
| MCP Claude | `mcp:<nom>` | `claude` | nom | `claude mcp list`, cwd = vault si lisible sinon home |
| MCP Codex | `mcp:codex:<nom>` | `codex` | nom | `codex mcp list --json` (PATH, sinon `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex`) |
| Claude | `api:claude` | `claude` | `Claude` | `claude auth status --json` |
| Shopify | `api:shopify:<niche>` | `shopify` | nom de la boutique | `~/.shopify-<niche>.env`, requête `{shop{name}}` |
| Search Console | `api:gsc` | `gsc` | `Search Console` | `gcloud auth application-default print-access-token` + `GET https://www.googleapis.com/webmasters/v3/sites` |
| Merchant Center | `api:gmc` | `gmc` | `Merchant Center` | `GET https://merchantapi.googleapis.com/accounts/v1/accounts` avec le même jeton |
| Firecrawl | `api:firecrawl` | `firecrawl` | `Firecrawl` | `firecrawl credit-usage --json` |
| Ubersuggest | `api:ubersuggest` | `ubersuggest` | `Ubersuggest` | recopie l'état de `mcp:ubersuggest` |
| Chrome | `api:chrome` | `chrome` | `Chrome de Cortex` | connexion TCP à 127.0.0.1:9222, fermée aussitôt |
| Clés simples | `api:<service>` | `trendtrack`, `meta`, `pushrank`, `ads` | nom | `~/.trendtrack.env`, `~/.meta.env`, `~/.pushrank.env`, `~/.google-ads.env` |
| Skills | `skill:<source>:<groupe>` | `Projet`, `Perso`, `Plugins` ou `Codex` | groupe | lecture des dossiers |

- Règles d'état :
  - **MCP Claude :**
    - `✔`/`√` Connected donne `ok`.
    - `!` Connected · tools fetch failed et `!` Needs authentication donnent `partiel`, detail `connecté, outils illisibles` ou `connexion à refaire`.
    - `✘`/`×` donne `ko`, detail `échec de connexion`.
    - `⏸`, `⊘` et `- Not configured` donnent `absent`.
    - Le detail ajoute le type (`http` si la ligne finit par `(HTTP)`, `sse`, sinon `stdio`) et la portée `plugin`/`claude.ai` d'après le préfixe.
    - Ne jamais recopier la commande, l'URL ni le texte après le séparateur `—`.
  - **MCP Codex :** `enabled:false` donne `absent` ; `auth_status:"not_logged_in"` donne `partiel` ; sinon `partiel`, detail `déclaré, Codex ne le teste pas`.
  - **Claude :** `loggedIn:true` donne `ok`, detail `abonnement <subscriptionType>` ; sinon `ko`. Ne lire que `loggedIn` et `subscriptionType`.
  - **Shopify :**
    - 200 donne `ok`, detail `<shop.name>`.
    - Sur 401 : renouveler par `client_credentials` (`POST https://${SHOPIFY_SHOP}/admin/oauth/access_token`), réécrire la seule ligne `SHOPIFY_ACCESS_TOKEN=` du fichier en écriture atomique (fichier temporaire puis rename, droits 600), puis réessayer une fois.
    - Version d'API : `SHOPIFY_API_VERSION` du fichier, sinon `2025-10`.
  - **Search Console :** 200 donne `ok`, detail `<n> sites` ; en-tête `x-goog-user-project` = `quota_project_id` lu dans `~/.config/gcloud/application_default_credentials.json` (Windows : `%APPDATA%/gcloud/...`). Pas d'ADC donne `absent`.
  - **Merchant Center :** 200 donne `ok`, detail `<n> comptes` ; 403 donne `ko`, detail `ADC sans accès Merchant` ; pas d'ADC donne `absent`.
  - **Firecrawl :** `success` donne `ok`, detail `<used>/<planCredits> crédits, période jusqu'au JJ/MM` ; commande absente donne `absent`.
  - **Chrome :** port ouvert donne `ok`, detail `port 9222 ouvert` ; fermé donne `absent`. Jamais de requête HTTP ni de session CDP.
  - **Clés simples :** fichier présent avec une valeur donne `partiel`, detail `clé présente, non testée`. Pas de fichier : rien n'est envoyé. `~/.playwright-mcp.env` n'est pas un service et reste ignoré.
  - **Skills :**
    - Groupes `Projet` (dossiers de `<vault>/.claude/skills`), `Perso` (`~/.claude/skills` hors `synced`, `.trash`) et `Codex` (`~/.codex/skills`) : un groupe par source.
    - Plugins : `claude plugin list --json`, `enabled:true`, un groupe par plugin, skills = dossiers contenant `SKILL.md` sous `installPath/skills`.
    - `etat` vaut `ok` ; `detail` = noms séparés par des espaces, tronqué à 4000.
  - Tout outil absent du PC : aucune ligne.

- [ ] **Step 1 : tests de `cortex-etat.test.mjs`** (vitest, `exec` et `fetch` simulés, `home` dans `fs.mkdtemp`) :
  - `lireMcpClaude` sur la sortie réelle relevée le 17/11 (9 lignes, copiée en fixture dans le test) : 8 `ok` et `voicestudio` en `ko` ; le detail de `voicestudio` ne contient ni `127.0.0.1` ni `ECONNREFUSED` ;
  - même sortie avec les glyphes `√` et `×` (Windows) : même résultat ;
  - variantes `! Needs authentication`, `! Connected · tools fetch failed — x` (caractère U+2014 dans la fixture), `⏸ Pending approval (run \`claude\` to approve)`, `⊘ Disabled for this project (re-enable via /mcp)` : les états de la règle ;
  - **Review Focus 2** : `secret: npx srv --token abcdefghijklmnopqrstuvwxyz0123456789 - ✔ Connected` et `k: https://x.io/mcp?key=sk-123456 (HTTP) - ✔ Connected` : aucun champ de l'état ne contient `abcdef` ni `sk-` ni `x.io` ;
  - `lireEnv` sur `export TRENDTRACK_API_KEY="abc"`, `SHOPIFY_SHOP=x.myshopify.com` et `# note` rend les deux clés sans guillemets ;
  - `lireMcpCodex` sur `[{name:"firecrawl",enabled:true,auth_status:"not_logged_in",transport:{type:"streamable_http",url:"https://u?k=s"}}]` rend `partiel`, sans l'URL ;
  - `sansSecret` vide le detail sur `raji@exemple.fr`, `shpat_abc`, `sb_secret_x` et une chaîne de 40 caractères base64url ; il garde `Chateliers`, `106 sites` et `abonnement max` ;
  - `testerTout` avec un `home` qui contient `.shopify-ecombrain.env` et `.trendtrack.env` :
    - un `fetch` Shopify 200 `{data:{shop:{name:"Chateliers"}}}` donne `api:shopify:ecombrain` en `ok`, detail `Chateliers` ;
    - un `fetch` 401 puis un renouvellement 200 réécrit seulement la ligne du jeton : les autres lignes restent identiques, droits 600 ;
    - `api:trendtrack` en `partiel` ; aucune ligne `api:meta` ;
  - `claude auth status --json` avec `email` dans la sortie : aucun champ de `api:claude` ne contient l'adresse ;
  - aucun état produit par `testerTout` ne contient la valeur d'une clé lue dans `home`.
- [ ] **Step 2 :** `npx vitest run scripts/cortex-etat.test.mjs`. Attendu : échec.
- [ ] **Step 3 : implémenter** les exports. Chaque commande et chaque requête a un délai maximal de 20 s, sauf `claude mcp list` qui en a 60. Les tests sont lancés en parallèle (`Promise.all`), et un test qui lève une erreur donne `ko` avec le detail `test en échec`.
- [ ] **Step 4 :** relancer l'étape 2. Tout doit être vert.
- [ ] **Step 5 : commit.** `git commit -m "feat: PC script tool checks with secret-free results"`

---

### Task 5: Script du PC, passage et mise à jour

**Files:**
- Modify: `scripts/cortex-etat.mjs`
- Test: `scripts/cortex-etat.test.mjs`

**Interfaces:**
- Consumes : `testerTout` (tâche 4) ; `POST /api/etat` et `GET /api/etat/script` (tâche 3).
- Produces :
  ```js
  export async function passage({ home, exec, fetch, maintenant, session = false, cwd }) // -> "complet" | "battement" | "revoque" | "occupe" | "erreur"
  export function empreinteConfig({ home, vault })  // sha256 de : liste triée des fichiers ~/.shopify-*.env et ~/.<service>.env, mtime de ~/.claude.json, ~/.claude/settings.json, <vault>/.mcp.json, ~/.codex/config.toml, et noms des dossiers de skills
  ```
- Fichiers dans `~/.cortex/` :
  - `appareil.json` `{ url, cle, vault? }` ;
  - `dernier-etat.json` `{ verifie_le, etats }` ;
  - `passage.json` `{ empreinte, dernier_complet }` ;
  - `portee-projet.json` `{ vault, noms }` ;
  - `verrou` ;
  - `journal.log`, tronqué à 1 Mo.
- CLI : `node cortex-etat.mjs passage [--session]`, et dispatch en fin de fichier, gardé par `import.meta.url === pathToFileURL(process.argv[1]).href`.
- Algorithme du passage :
  1. Pas de `appareil.json` : rend `erreur`.
  2. Verrou de moins de 3 minutes présent : rend `occupe`.
  3. Calculer l'empreinte. Une passe complète est due si l'empreinte a changé ou si `dernier_complet` a plus de 15 minutes. Avec `--session`, elle est toujours due.
  4. Si une passe est due : `testerTout`, puis POST avec `etats`. Sinon : POST battement.
  5. Si la réponse contient des demandes et qu'aucune passe n'a été faite : `testerTout`, puis POST avec `etats` et `servies`. Si une passe venait d'être faite, envoyer `servies` dans un second POST.
  6. Si `version` diffère des 12 premiers caractères du sha256 de son propre fichier :
     - GET du script dans `cortex-etat.mjs.neuf` ;
     - `node --check` dessus, puis rename sur le fichier courant ;
     - si le `--check` échoue, garder l'ancien.
  7. Un 401 rend `revoque` et écrit `revoque` dans le journal ; aucun nouvel essai avant le passage suivant.
  8. Toute autre erreur réseau rend `erreur` et écrit seulement son code dans le journal.
- Portée projet :
  - Avec `--session` et un `cwd` qui contient `.mcp.json` : écrire `portee-projet.json` avec `cwd` et les noms des serveurs de `.mcp.json`.
  - Sans `--session` : si les noms de `portee-projet.json` manquent dans le résultat (vault illisible depuis la tâche planifiée), reprendre leurs lignes depuis `dernier-etat.json` sans les modifier.

- [ ] **Step 1 : tests** (`home` temporaire, `fetch` qui enregistre les appels) :
  - premier passage : `complet`, un POST avec `etats` ;
  - second passage, même empreinte, à +2 min : `battement`, POST sans `etats` ;
  - à +16 min : `complet` ;
  - nouveau fichier `~/.shopify-test.env` : `complet` ;
  - un battement qui reçoit `demandes:[{id:"d1",cle:null}]` déclenche un POST avec `etats` et `servies:["d1"]` ;
  - **Review Focus 3** : une réponse 401 rend `revoque`, le journal contient `revoque`, un seul appel `fetch` a eu lieu, et le code de sortie du CLI vaut 0 ;
  - un verrou âgé de 1 minute rend `occupe` sans appel ; un verrou âgé de 4 minutes est repris ;
  - mise à jour : une `version` différente et un script neuf valide remplacent le fichier ; un script neuf qui ne passe pas `node --check` laisse l'ancien en place ;
  - portée projet : `--session` dans un `cwd` dont le `.mcp.json` contient `playwright` écrit `portee-projet.json`. Au passage suivant sans `--session`, si `exec` ne rend pas `playwright`, le POST contient quand même la ligne `mcp:playwright` d'avant ;
  - `dernier-etat.json` est écrit après chaque passe complète.
- [ ] **Step 2 :** lancer les tests. Attendu : échec.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 :** relancer les tests. Tout doit être vert.
- [ ] **Step 5 : commit.** `git commit -m "feat: PC script run loop, device heartbeat and self-update"`

---

### Task 6: Script du PC, installation

**Files:**
- Modify: `scripts/cortex-etat.mjs`
- Create: `.github/workflows/script-etat-windows.yml`
- Test: `scripts/cortex-etat.test.mjs`

**Interfaces:**
- Produces :
  ```js
  export async function installer({ home, plateforme, url, cle, vault, exec, nodeChemin, path }) // -> { tache: string, hook: boolean }
  export async function desinstaller({ home, plateforme, exec })
  ```
- CLI : `node cortex-etat.mjs installer --url <url> --cle <clé> [--vault <dossier>]`, et `node cortex-etat.mjs desinstaller`.
- Effets d'`installer`, tous relançables sans dégât :
  1. Copier son propre fichier vers `~/.cortex/cortex-etat.mjs` s'il n'y est pas.
  2. Écrire `~/.cortex/appareil.json`, droits 600 hors Windows.
  3. Tâche planifiée :
     - **Mac :** `~/Library/LaunchAgents/com.cortex.etat.plist` avec `Label com.cortex.etat`, `ProgramArguments [nodeChemin, ~/.cortex/cortex-etat.mjs, passage]`, `StartInterval 120`, `RunAtLoad true`, `ProcessType Background`, `WorkingDirectory ~/.cortex`, sorties dans `~/.cortex/journal.log`, `EnvironmentVariables.PATH` = le `PATH` du shell qui installe.
     - Activation : `launchctl bootout gui/<uid>/com.cortex.etat` (erreur ignorée), puis `launchctl bootstrap gui/<uid> <plist>`.
     - **Windows :** `schtasks /Create /F /SC MINUTE /MO 2 /TN CortexEtat /TR "\"<nodeChemin>\" \"<home>\\.cortex\\cortex-etat.mjs\" passage"`.
     - `nodeChemin` vaut `process.execPath`.
  4. Hook `SessionStart` :
     - dans `~/.claude/settings.json`, une copie de sauvegarde est faite d'abord dans `~/.cortex/settings.json.sauvegarde` ;
     - ajouter `{ "hooks": [{ "type": "command", "command": "\"<nodeChemin>\" \"<home>/.cortex/cortex-etat.mjs\" passage --session", "async": true, "timeout": 60 }] }` à la fin de `hooks.SessionStart`, sans toucher aux autres entrées ;
     - si une entrée dont la commande contient `cortex-etat.mjs` existe déjà, la remplacer ;
     - écriture atomique.
  5. Lancer un premier `passage` et afficher son résultat.
- `desinstaller` défait les étapes 2 à 4. Le hook est retiré par le même motif `cortex-etat.mjs`.

- [ ] **Step 1 : tests** (`home` temporaire, `exec` qui enregistre les appels) :
  - Mac : le plist contient `StartInterval` 120 et le `PATH` passé ; `exec` reçoit `launchctl bootstrap gui/<uid> …/com.cortex.etat.plist` ;
  - un `settings.json` avec un `SessionStart` existant (NotchBuddy) en garde l'entrée et en ajoute une seconde ; une seconde installation n'en ajoute pas une troisième ;
  - Windows (`plateforme: "win32"`) : `exec` reçoit `schtasks` avec `/MO 2` et `/TN CortexEtat` ;
  - `desinstaller` retire l'entrée du hook, garde NotchBuddy, efface `appareil.json` et appelle `launchctl bootout` ;
  - `appareil.json` a les droits `0o600` sur Mac.
- [ ] **Step 2 :** lancer les tests. Attendu : échec.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 : workflow Windows.** `.github/workflows/script-etat-windows.yml` : `on: push` limité aux chemins `scripts/cortex-etat*` et au workflow, `runs-on: windows-latest`, `actions/setup-node` en Node 22, `npm ci`, `npx vitest run scripts/cortex-etat.test.mjs`.
- [ ] **Step 5 :** `npx vitest run` doit être tout vert.
- [ ] **Step 6 : commit.** `git commit -m "feat: PC script installer for launchd, Task Scheduler and SessionStart hook"`

---

### Task 7: Server Actions et données réelles de Réglages

**Files:**
- Create: `src/app/(app)/reglages/actions.ts`, `src/app/(app)/reglages/etatReel.ts`
- Test: `src/app/(app)/reglages/actions.test.ts`, `src/app/(app)/reglages/etatReel.test.ts`

**Interfaces:**
- Consumes : `donnees.ts` et `temps.ts` (tâche 2) ; `SERVICES`, `MCP` et `GROUPES` (`donneesReglages.ts`, non modifié).
- Produces :
  - `actions.ts` (`"use server"`). Chaque action revérifie `modeHeberge()` et `utilisateurCortex(await clientServeur())`, et rend `{ ok: false, erreur }` sinon :
    ```ts
    export type Resultat<T = object> = ({ ok: true } & T) | { ok: false; erreur: string };
    export async function brancherAppareil(nom: string): Promise<Resultat<{ cle: string; commandes: { mac: string; windows: string } }>>
    export async function retirerAppareil(id: string): Promise<Resultat>
    export async function tester(appareilId: string, cle: string | null): Promise<Resultat<{ demande: string }>>
    export async function testFini(demande: string): Promise<Resultat<{ fini: boolean }>>
    ```
    Commandes, avec `<url>` = `process.env.URL` sinon l'origine de la requête :
    - **Mac :** `mkdir -p ~/.cortex && curl -fsS -H "Authorization: Bearer <clé>" <url>/api/etat/script -o ~/.cortex/cortex-etat.mjs && node ~/.cortex/cortex-etat.mjs installer --url <url> --cle <clé>`
    - **Windows (PowerShell) :** `New-Item -Force -ItemType Directory $HOME\.cortex | Out-Null; Invoke-WebRequest -Headers @{Authorization="Bearer <clé>"} <url>/api/etat/script -OutFile $HOME\.cortex\cortex-etat.mjs; node $HOME\.cortex\cortex-etat.mjs installer --url <url> --cle <clé>`
  - `etatReel.ts` :
    ```ts
    export type Ligne = { etat: string; tag: "ok" | "n" | "w" | "r"; detail: string; verifie: string | null; cle: string | null; ancien: boolean };
    export type Vue = { appareils: (Appareil & { enLigne: boolean; vu: string | null })[]; choisi: string | null;
      services: Record<string, Ligne>; mcp: { nom: string; type: string; ligne: Ligne }[]; groupes: [string, string, string][] };
    export function construireVue(appareils: Appareil[], etats: EtatOutil[], choisi: string | null, maintenant: Date): Vue
    export async function vueReelle(userId: string, choisi: string | null): Promise<Vue>
    ```
    Règles de `construireVue` :
    - `choisi` = l'id demandé s'il appartient à la liste, sinon le premier de la liste (dernier vu).
    - Pour chaque service de `SERVICES`, les lignes dont le `service` vaut l'id (`claude`, `shopify`, `gsc`, `gmc`, `ads`, `meta`, `pushrank`, `trendtrack`, `ubersuggest`, `firecrawl`, `chrome`) donnent :
      - aucune ligne : `Non branché`/`n` ;
      - toutes `ok` : `Branché`/`ok` ;
      - au moins une `ko` : `En échec`/`r` ;
      - sinon : `Partiel`/`w`.
    - `detail` = libellés et details joints par ` · ` ; `verifie` = `ilYa` du plus ancien `verifie_le` ; `cle` = `api:<id>` (`null` pour Shopify, qui teste tout).
    - Correspondance des états MCP : `ok` donne `Branché` ; `ko` donne `En échec` ; `partiel` donne `Partiel` ; `absent` donne `Coupé`.
    - `groupes` = `[libelle, service, detail]` des lignes `skill`.
    - `ancien` = un appareil est choisi et il n'est pas en ligne. Sans appareil (mode local), `ancien` vaut false.

- [ ] **Step 1 : tests de `etatReel.test.ts`** (purs) :
  - aucun appareil : tous les services en `Non branché`, `mcp: []`, `groupes: []` ;
  - Shopify : deux lignes `ok` donnent `Branché` avec `Chateliers · Calinuage` dans le detail ; une `ok` et une `ko` donnent `En échec` ;
  - `vu_le` à -11 min : `ancien` vaut true et `appareils[0].enLigne` vaut false ;
  - **Review Focus 5** : appareils A (vu à -1 min) et B (vu à -1 h). `choisi` absent donne A ; `choisi = B` donne B avec `ancien` ; `choisi = "inconnu"` donne A ;
  - une ligne `mcp:playwright` `ok` donne `{ nom: "playwright", ligne.etat: "Branché" }`.
- [ ] **Step 2 : tests de `actions.test.ts`**, sous `fauxHeberge()` avec `next/headers` simulé comme dans les tests existants :
  - sans session : chaque action rend `ok:false` ;
  - `brancherAppareil("Mac de Raji")` rend `cle`, et `commandes.mac` contient `/api/etat/script` et `--cle <cle>` ;
  - un `nom` vide ou de 61 caractères rend `ok:false` ;
  - **Review Focus 5** : le membre B voit `retirerAppareil(idDeA)` et `tester(idDeA, null)` rendre `ok:false` ;
  - `tester` puis `enregistrer({servies})` font passer `testFini` à `fini: true`.
- [ ] **Step 3 :** lancer les tests. Attendu : échec.
- [ ] **Step 4 : implémenter.** Les actions qui écrivent appellent `refresh()` de `next/cache`, comme `niches/[slug]/actions.ts`.
- [ ] **Step 5 :** relancer les tests. Tout doit être vert.
- [ ] **Step 6 : commit.** `git commit -m "feat: device actions and real Réglages view model"`

---

### Task 8: Réglages réel, carte des appareils, parcours hébergé

**Files:**
- Create: `src/app/(app)/reglages/AppareilsIlot.tsx`, `e2e/heberge/etat-outils.spec.ts`
- Modify: `src/app/(app)/reglages/page.tsx`, `ReglagesIlot.tsx`, `p-reglages.css`, `e2e/demarrer.mjs`
- Test: `e2e/heberge/etat-outils.spec.ts`, e2e existants

**Interfaces:**
- Consumes : `vueReelle` et `construireVue` (tâche 7), les actions (tâche 7), `Fenetre`, `Btn`, `Tag`, `Card` et `TitreCarte` (`@/components/ui`).
- Produces :
  - `page.tsx` :
    - en mode hébergé, `const vue = await vueReelle(moi.id, un("appareil"))` ;
    - en local, `construireVue([], etatsLocaux, null, new Date())` où `etatsLocaux` vient de `process.env.CORTEX_ETAT_LOCAL ?? ~/.cortex/dernier-etat.json` ; fichier absent ou illisible : `vue = null`.
    - Pastilles : `compte.api = SERVICES.length + 1`, `compte.mcp = vue ? vue.mcp.length : MCP.length`, `compte.skills` = somme des groupes affichés. Le test `p-compte.spec.ts:69` reste vrai.
  - `ConnexionsIlot({ vue?: Vue; enLigne?: boolean; appareil?: string | null })` et `McpIlot({ vue?: Vue; enLigne?: boolean; appareil?: string | null })` : sans `vue`, le rendu est strictement l'actuel. Avec `vue` :
    - état, ton et detail de chaque ligne viennent de `vue` ; `<Exemple />` disparaît des lignes réelles ;
    - « vérifié il y a … » est ajouté au detail, et « ancien » si `ancien` ;
    - les jauges Claude sont remplacées par « Jauges : non branché ».
  - Les boutons Tester (API) et Tester/Relancer (MCP) deviennent réels si `appareil` est posé :
    - au clic : `tester(appareil, ligne.cle)`, puis la ligne affiche « Test demandé » ;
    - toutes les 10 s, `testFini(demande)`, au plus 18 fois ; quand le test est fini : `router.refresh()` ;
    - au-delà : « Pas de réponse du PC » ;
    - hors ligne : `disabled`, avec `title` = « PC hors ligne depuis <vu> ».
  - Tous les autres boutons, interrupteurs et fenêtres restent inchangés.
  - `AppareilsIlot({ appareils, choisi })`, carte « Mes appareils » posée dans la troisième colonne de l'onglet API, sous « Plafonds » :
    - lignes de classe `ap` (pas `cx`) : nom, « en ligne » ou « hors ligne depuis … », lien de sélection `?appareil=<id>` par `lienAvec`, bouton « Retirer » (`retirerAppareil`) ;
    - bouton « Brancher ce PC » : il ouvre une `Fenetre` avec le champ « Nom de l'appareil » (60 caractères maximum), puis affiche une seule fois les commandes Mac et Windows avec un bouton Copier chacune ;
    - texte d'aide : « Les outils se branchent sur ton PC. Cortex les voit dans les 2 minutes. Clés attendues : ~/.shopify-<boutique>.env, ~/.<service>.env. » ;
    - aucun appareil : la carte affiche « Aucun PC branché » et le bouton seul.
  - Onglet Skills : avec `vue`, la source est `vue.groupes` au lieu de `GROUPES`. `SOURCES` gagne « Codex » seulement si un groupe a cette source.
  - `e2e/demarrer.mjs` : `CORTEX_ETAT_LOCAL` pointe vers un chemin absent du dossier temporaire, dans les deux modes.

- [ ] **Step 1 : spec `e2e/heberge/etat-outils.spec.ts`.** Créer le membre comme dans `invitations.spec.ts`, puis :
  - `/reglages` sans appareil : « Aucun PC branché » ; la ligne Shopify affiche « Non branché » ;
  - « Brancher ce PC », nom « Mac test » : la commande Mac est visible ; la clé est extraite de la commande ;
  - `page.request.post("/api/etat", { headers: { authorization: "Bearer " + cle }, data: rapport })`, avec `rapport` = `api:shopify:ecombrain` `ok` detail `Chateliers` et `mcp:playwright` `ok` ;
  - rechargement : la ligne Shopify affiche « Branché » et « Chateliers » ; l'onglet MCP a la pastille 1 et la ligne « playwright » ;
  - Tester sur Shopify : la ligne affiche « Test demandé ». Un battement par `page.request.post` rend une demande, puis un POST avec `servies` ; dans les 15 s, la ligne n'affiche plus « Test demandé » ;
  - `vu_le` vieilli à -11 min par `PATCH http://127.0.0.1:3230/rest/v1/cortex_appareils?id=eq.<id>` (en-tête `apikey: sb_secret_faux_cortex`), puis rechargement : « hors ligne depuis », Tester `disabled` ;
  - un second membre dans un autre contexte : « Aucun PC branché », sans « Mac test » ;
  - « Retirer » : le POST suivant de la clé rend 401.
- [ ] **Step 2 :** `npm run e2e -- --project=heberge e2e/heberge/etat-outils.spec.ts`. Attendu : échec.
- [ ] **Step 3 : implémenter** les composants et la page. Le style des lignes `.ap` reprend `.cx` (mêmes règles mobiles `@media (max-width:900px)` dans `p-reglages.css`), conçu à 390 px d'abord.
- [ ] **Step 4 : Review Focus 1.** Dans `e2e/ecrans/p-compte.spec.ts`, ajouter un test : en mode local, avec un `~/.cortex/dernier-etat.json` réel présent sur la machine, `/reglages` affiche toujours `Exemple` sur la ligne Claude et la pastille MCP vaut `MCP.length`. Cela prouve que `CORTEX_ETAT_LOCAL` isole l'e2e.
- [ ] **Step 5 :** `npm run e2e` (tous les projets) doit être tout vert, puis `npx vitest run`, `npx tsc --noEmit` et `npx eslint src scripts`.
- [ ] **Step 6 : commit.** `git commit -m "feat: real tool status, device card and test button in Réglages"`

---

### Task 9: Mise en ligne et vérification réelle (GO de Raji à chaque étape)

**Files:** `docs/etat-outils.md` (créé : pas-à-pas en français, sans tiret cadratin).

- [ ] **Step 1 : écrire `docs/etat-outils.md`.**
  - Migration : `supabase db push --dry-run` puis `supabase db push`.
  - Mise en ligne : push sur `main`.
  - « Brancher ce PC » sur le Mac : copier la commande Mac, ajouter `--vault "/Users/rajirahoui/Documents/Ecom Brain"`.
  - Retrait : `node ~/.cortex/cortex-etat.mjs desinstaller` puis « Retirer » dans Réglages.
  - Commit : `git commit -m "docs: tool-status rollout steps"`.
- [ ] **Step 2 : demander le GO à Raji** (AskUserQuestion) pour, dans l'ordre : la migration, le push sur `main`, l'installation sur son Mac. Ne rien faire sans réponse.
- [ ] **Step 3 : après le GO, vérification sur le site en ligne** (Chrome visible, compte de Raji) :
  - « Brancher ce PC », puis lancer la commande dans un terminal du Mac ;
  - dans les 2 minutes, Réglages > MCP montre les serveurs de `claude mcp list` avec « vérifié il y a » ;
  - Shopify montre Chateliers et Calinuage ;
  - Tester sur Firecrawl : la ligne change en moins de 3 minutes ;
  - `launchctl list | grep com.cortex.etat` : présent, dernier code 0 ;
  - `grep -E "shpat_|sb_secret_|@" ~/.cortex/journal.log` : vide.
- [ ] **Step 4 : rapport à Raji.** Ce qui est vérifié en réel (Mac, Claude Code) ; ce qui ne l'est pas (Windows, Codex : tests et CI seulement) ; le coût Netlify mesuré après 24 h dans l'usage du site (seuil : 10 % des 300 crédits mensuels, sinon revenir vers Raji).

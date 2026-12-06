# Rédiger en un clic et fenêtres de progression : plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** « Rédiger » prépare et lance l'article en un clic, et une fenêtre montre l'avancée réelle de la rédaction et de « Proposer des sujets ».

**Architecture:** Côté serveur, `redigerSujet` enchaîne préparation et lancement ; `planDeDemarrage` écrit son avancée dans `demarrage.encours`, lue par `GET /api/contenu/demarrage`. Côté client, un composant `FenetreTravail` (sur `Fenetre`) rend mascotte, barre, étapes et pied ; Sujets le pilote avec `suivreRedaction`, Cortex propose le sonde pendant l'action.

**Tech Stack:** Next.js App Router (server actions, route handlers), Supabase, Vitest (faux Supabase, faux Ubersuggest), React.

**Spec:** `docs/superpowers/specs/2026-12-06-cortex-rediger-un-clic-popup-design.md`

Dépôt : worktree `~/Dev/cortex-chantiers/redaction-popup`, branche `redaction-popup`.

## Global Constraints

- Aucun état simulé : chaque étape affichée vient d'un signal réel (retour d'action, `suivreRedaction`, `encours` en base).
- Copie en français, zéro cadratin.
- Actions : `exigerAdmin` d'abord, codes courts, jamais le message d'une exception.
- `encours` ignoré au-delà de 330 s ; effacé en fin de passage, succès ou erreur.

## Review Focus

- Sujet `a_preparer` dont la fiche a été remplie à la main : Rédiger garde cette fiche, il ne la remplace pas par les défauts. Test dans la tâche 1.
- Analyse Google occupée (`serp_occupee` → statut `a_preparer` sans écart bloquant) : la fenêtre propose Réessayer, pas « À toi de trancher ». Test dans la tâche 1 (forme du retour).
- Fermer la fenêtre pendant la rédaction : la boucle s'arrête et la page se relit ; la ligne pilote seule ensuite. Pas de `refresh()` dans `redigerSujetAction`. Vérifié à la relecture.
- Passage Proposer qui échoue au milieu (`serp_occupee`, Ubersuggest en panne) : `encours` effacé. Test dans la tâche 2.
- Premier passage d'une niche (pas de `demarrage` antérieur) : `lireDemarrage` reste null pendant le passage. Test dans la tâche 2.

---

### Task 1 : `redigerSujet` et son action

**Files:** Modify `src/lib/propositions/gestes.ts`, `src/lib/propositions/gestes.test.ts`, `src/app/(app)/contenu/sujets/actions.ts`.

**Interfaces — Produces:**
- `redigerSujet(id: string): Promise<{ article: string } | { statut: StatutSujet; ecarts: Verdict[] }>`
- `redigerSujetAction(id: string): Promise<Resultat<{ article?: string; statut?: StatutSujet; ecarts?: Verdict[] }>>` (sans `refresh()`)

- [ ] Tests dans `gestes.test.ts` (mock `lancerRedaction` ajouté au mock de `../articles/sujets`) :
  - `pret` → `{ article }`, aucune préparation appelée.
  - `a_preparer` sans type → préparation avec les défauts (type de la niche, mot-clé capitalisé), puis lancement si `pret`.
  - `a_preparer` avec type et titre posés → préparation avec la fiche existante (`"titreTravail":"Mon titre"`), puis lancement.
  - préparation rendue `a_preparer` → `{ statut: "a_preparer", ecarts }`, aucun lancement.
  - `ecarte` → `statut_invalide`.
- [ ] `validerSujet` rend aussi `ecarts` (l'ancien test passe à `toMatchObject`).
- [ ] Implémenter, `npx vitest run src/lib/propositions/gestes.test.ts` vert, commit.

### Task 2 : avancée de `planDeDemarrage` et route de lecture

**Files:** Modify `src/lib/motscles/conquerir.ts`, `src/lib/motscles/demarrage.ts`, `src/lib/motscles/demarrage.test.ts` ; Create `src/app/api/contenu/demarrage/route.ts`.

**Interfaces — Produces:**
- `type Avancee = { le: string; etape: 0 | 1 | 2 | 3; rapports: number; idees: number }` (0 boutique, 1 BRIEF et veille, 2 Ubersuggest, 3 contrôles)
- `lireAvancee(niche: string): Promise<Avancee | null>` (session ; null au-delà de 330 s)
- `collecterSuggestions(…, max?, suivre?: (p: { rapports: number; idees: number }) => Promise<void>)`, même dernier paramètre pour `collecterConcurrents`, appelé après chaque rapport payé.
- `GET /api/contenu/demarrage?niche=` → `{ encours: Avancee | null }`, `no-store`, 400 sans niche valide, 401/403 selon `ErreurConnecteur`.

- [ ] Tests dans `demarrage.test.ts` : pendant le 2ᵉ appel `google_suggestions`, la ligne lue porte `encours.etape === 2` et `rapports ≥ 1` ; après le passage, `lireAvancee` null ; passage en échec (`outils.google_suggestions` en erreur) : `lireAvancee` null ; premier passage : `lireDemarrage` null pendant le passage (lu au même moment).
- [ ] Implémenter (écriture fusionnée avec le `demarrage` précédent, try/finally qui efface `encours`), tests verts, commit.

### Task 3 : `FenetreTravail` et la ligne de sujet

**Files:** Create `src/app/(app)/contenu/FenetreTravail.tsx` ; Modify `src/app/(app)/contenu/sujets/SujetsIlot.tsx`, `src/app/(app)/contenu/sujets/p-sujets.css`, `src/app/(app)/contenu/sujets/sujets.test.tsx`.

**Interfaces — Produces:** `FenetreTravail({ ouvert, onFermer, etiquette, titre, texte, etapes: { nom: string; etat: "fait" | "encours" | "avenir" | "erreur"; detail?: string }[], fini?: boolean, children /* zone de fin */, pied })`.

- [ ] Tests (`sujets.test.tsx`) : la ligne montre « Rédiger » et « Modifier la fiche » pour un sujet à préparer ; « Modifier la fiche » ouvre le formulaire.
- [ ] `ActionsSujet` : clic Rédiger → fenêtre, étape 1 en cours pendant `redigerSujetAction`, puis `suivreRedaction` (`surEtape`) ; fins de la spec ; fermeture → annule + `router.refresh()`.
- [ ] Tests verts, commit.

### Task 4 : fenêtre de Cortex propose

**Files:** Modify `src/app/(app)/contenu/sujets/CortexPropose.tsx`.

- [ ] Pendant `proposerSujets` : sondage de la route toutes les 1,5 s, étapes de la spec avec « n / 12 rapports » et le nombre d'idées ; fin : sujets proposés (Fermer, Voir les sujets → `?statut=propose`), aucun retenu, partiel, interrompue (Réessayer).
- [ ] Suite complète `npx vitest run`, `npx next build`, commit.

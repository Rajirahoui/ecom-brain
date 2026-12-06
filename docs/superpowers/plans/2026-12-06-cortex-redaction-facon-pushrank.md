# Rédaction façon PushRank, lettre d'intention, pages concurrentes : plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** « Rédiger » ne s'arrête plus que sur un interdit, chaque mot-clé et sujet porte sa lettre d'intention Ubersuggest, et « Cortex propose » tire des sujets prouvés des pages concurrentes classées.

**Architecture:** Lot 1 passe les verdicts `type_page`, `cannibalisation`, `doublon` en « avertissement » (un clic les acquitte par des levées), donne une longueur par défaut à la Recherche, remonte `raison` jusqu'à la fenêtre, lit l'intention déjà présente dans les rapports Ubersuggest et l'affiche en lettre. Lot 2 remplace `competitors` par `domain_keywords` (cache 30 jours par domaine) et garde une preuve par mot-clé, affichée sur le sujet.

**Tech Stack:** Next.js App Router (server actions, route handlers), Supabase (migrations SQL, faux Supabase des tests), Vitest, React (`renderToStaticMarkup`).

**Spec:** `docs/superpowers/specs/2026-12-06-cortex-redaction-facon-pushrank-design.md`

Dépôt : worktree `~/Dev/cortex-chantiers/redaction-pushrank` (`git -C ~/Documents/ecom-cockpit worktree add ~/Dev/cortex-chantiers/redaction-pushrank -b redaction-pushrank origin/main`, puis `npm ci`, copier `.env.local`). Chemins ci-dessous relatifs au worktree.

## Global Constraints

- Aucun état simulé : intention, position, preuve absentes = rien d'affiché, jamais une valeur devinée.
- Copie en français, zéro cadratin.
- Actions : `exigerAdmin` d'abord, codes courts, jamais le message d'une exception.
- Budget de « Proposer » : 12 rapports par passage (`MAX_RAPPORTS`), bail `ubersuggest_serp`.
- Migrations : jamais appliquées en prod sans le « go » de Raji ; en prod, migration d'abord, déploiement ensuite (le code écrit les nouvelles colonnes).
- Fin de chaque lot : `npx vitest run`, `npx eslint` sur les fichiers touchés, `npx next build`, puis arrêt pour le « go » de Raji (fusion, `supabase db push`, déploiement selon la mémoire `deploy-cortex-enchaine-sur-le-push`).

## Review Focus

- Plan du mois : un mot déjà couvert ou à SERP commerciale reste écarté des propositions alors que son verdict passe en « avertissement ». Test dans la tâche 1.
- Nuit : un sujet `pret` dont les avertissements sont levés part ; un sujet `pret` à avertissement ouvert ne part pas. Test dans la tâche 2.
- Article resté en `echec_redaction` d'avant (raison `RAISON_SANS_CIBLE`, `cible` null) relancé : la Recherche se refait et passe au brief. Test dans la tâche 3.
- Mot-clé qui a déjà une intention, nouveau rapport sans intention : la valeur reste. Test dans la tâche 5.
- Domaine concurrent en cache frais : 0 rapport, et il ne réduit pas la part des suggestions. Test dans la tâche 9.

---

## Lot 1 : flux façon PushRank et lettre d'intention

### Task 1 : verdicts en avertissement

**Files:** Modify `src/lib/articles/ecarts.ts`, `src/lib/articles/ecarts.test.ts`, `src/lib/articles/sujets.ts` (`leverEcart`), `src/lib/articles/sujets.test.ts`, `src/lib/motscles/planDuMois.ts` (filtre l. 92-101), son test, `src/lib/articles/chaine.ts:85`, `src/lib/articles/chaine.test.ts` ou `gate.test.ts` (là où le rejet `type_page` est testé).

**Interfaces — Produces:**
- `type RegleLevable = "type_page" | "cannibalisation" | "doublon" | "mot_de_passe"` (ecarts.ts)
- `avertissementsOuverts(ecarts: Verdict[], leves: { regle: string }[]): Verdict[]` : les `etat === "avertissement"` sans levée de même règle.
- `leverEcart(id: string, regle: RegleLevable, raison: string): Promise<Sujet>` : exige un écart de cette règle en `avertissement` (sinon `statut_invalide`) ; autre règle → `regle_non_levable`.

- [ ] Tests `ecarts.test.ts` : `verdictTypePage` à 3 pages commerciales sur 5 → `etat: "avertissement"`, détail inchangé ; `verdictCannibalisation` à 4 adresses communes → `"avertissement"` ; `verdictDoublon` couvert → `"avertissement"` ; `statutDesEcarts([type_page avertissement, doublon avertissement], [])` → `"pret"` ; avec `interdits` `bloque` → `"a_preparer"` ; `avertissementsOuverts([type_page avert., cannibalisation avert.], [{ regle: "type_page" }])` → seulement cannibalisation.
- [ ] Test plan du mois : un candidat couvert par une page et un candidat à SERP commerciale en cache restent dans `ecartes`, avec leur détail.
- [ ] Test `leverEcart` : cannibalisation en avertissement → levée écrite, statut `pret` ; `"interdits"` → `regle_non_levable`.
- [ ] Test chaîne : SERP de la recherche à 3 pages commerciales, sans levée → la porte qualité rejette comme aujourd'hui ; avec levée `type_page` → passe.
- [ ] Lancer, voir échouer : `npx vitest run src/lib/articles/ecarts.test.ts src/lib/articles/sujets.test.ts src/lib/motscles src/lib/articles/chaine.test.ts src/lib/articles/gate.test.ts`. Expected: FAIL sur les nouveaux cas.
- [ ] Implémenter : les trois `bloque` deviennent `avertissement` ; plan du mois refuse sur `etat === "avertissement"` pour doublon et type de page ; `chaine.ts` calcule `typePage.bloque` sur `"avertissement"` ; `leverEcart` comme ci-dessus.
- [ ] Même commande. Expected: PASS. Commit `feat(ecarts): type de page, cannibalisation et doublon avertissent sans bloquer`.

### Task 2 : Rédiger, Rédiger quand même, nuit

**Files:** Modify `src/lib/propositions/gestes.ts`, `gestes.test.ts`, `src/app/(app)/contenu/sujets/actions.ts`, `actions.test.ts`, `src/lib/nuit/etapes.ts:150-153`, son test.

**Interfaces — Consumes:** `avertissementsOuverts`, `leverEcart`, `RegleLevable` (tâche 1).
**Produces:**
- `redigerSujet(id): Promise<{ article: string } | { statut: StatutSujet; ecarts: Verdict[]; avertissements: Verdict[] }>` : un sujet `pret` (d'emblée ou après préparation) avec `avertissementsOuverts` non vide rend `{ statut: "pret", ecarts, avertissements }` sans lancer.
- `redigerQuandMeme(id): ReturnType<typeof redigerSujet>` : `exigerAdmin`, une `leverEcart(id, e.regle, "Rédigé quand même")` par avertissement ouvert, puis `redigerSujet(id)`.
- `redigerQuandMemeAction(id)` = `agir(() => redigerQuandMeme(id), false)`. Supprimés : `passerOutreEtRediger`, `passerOutreEtRedigerAction`, `leverEcartAction`.

- [ ] Tests `gestes.test.ts` : `pret` + type_page avertissement non levé → `{ statut: "pret", avertissements: [type_page] }`, `lancerRedaction` non appelé ; même sujet avec levée → `{ article }` ; `a_preparer` préparé en `pret` avec cannibalisation avertissement → rien lancé ; `redigerQuandMeme` avec deux avertissements → `leverEcart` appelé deux fois avec `"Rédigé quand même"`, puis lancement.
- [ ] Test nuit : deux sujets `pret`, l'un à avertissement ouvert, l'autre levé → seul le levé passe à `lancerRedaction`.
- [ ] Lancer, voir échouer : `npx vitest run src/lib/propositions/gestes.test.ts src/lib/nuit "src/app/(app)/contenu/sujets/actions.test.ts"`. Expected: FAIL.
- [ ] Implémenter ; la nuit filtre `avertissementsOuverts(s.ecarts, s.leves).length === 0` dans sa sélection (`statutDesEcarts` inchangé).
- [ ] Même commande. Expected: PASS. Commit `feat(sujets): Rédiger quand même en un clic, la nuit saute les avertissements`.

### Task 3 : Recherche sans cible, cause d'un échec

**Files:** Modify `src/lib/articles/recherche.ts` (`longueurCible`, dégradation l. 236-239), `recherche.test.ts`, `src/lib/articles/chaine.ts` (suppression de `RAISON_SANS_CIBLE` et de sa sortie), `chaine.test.ts`, `src/app/api/articles/avancer/route.ts`, `route.test.ts`, `src/app/(app)/contenu/sondage.ts`.

**Produces:**
- `longueurCible(c: Concurrent[], l): { mots: number; h2: number }` (plus de null) : sans article, `{ mots: max(800, round(1200 × FACTEUR[l] / 10) × 10), h2: 4 }`.
- `Suivi = { statut: string; etape: string; erreur: string | null; raison: string | null }` ; la réponse POST de `/api/articles/avancer` porte `raison` (colonne de l'article).

- [ ] Tests : `longueurCible([], "standard")` → `{ mots: 1200, h2: 4 }` ; `"courte"` → `{ mots: 800, h2: 4 }` ; `"longue"` → `{ mots: 1680, h2: 4 }` ; `etapeRecherche` sans article lisible → dégradation `"Longueur par défaut : aucun article concurrent mesurable"`, plus « pas de longueur visée ».
- [ ] Test chaîne : étape recherche sans article concurrent → `vers: "brief"`, statut non `echec_redaction` ; article en `echec_redaction` à l'étape recherche avec `etat.recherche.cible` null, relancé → passe au brief.
- [ ] Test route : article en `echec_redaction` avec `raison: "X"` → corps JSON `raison: "X"`.
- [ ] Lancer, voir échouer : `npx vitest run src/lib/articles/recherche.test.ts src/lib/articles/chaine.test.ts src/app/api/articles/avancer`. Expected: FAIL.
- [ ] Implémenter ; `suivreRedaction` recopie `corps.raison ?? null`.
- [ ] Même commande. Expected: PASS. Commit `feat(redaction): longueur par défaut sans concurrent, la cause d'un échec remonte`.

### Task 4 : fenêtre et ligne de sujet

**Files:** Modify `src/app/(app)/contenu/sujets/SujetsIlot.tsx`, `travail.ts`, `travail.test.ts`, `SujetsListe.tsx`, `sujets.test.tsx`, `src/app/(app)/contenu/calendrier.ts`, `calendrier.test.ts`.

**Consumes:** `redigerQuandMemeAction`, retour `avertissements` (tâche 2), `Suivi.raison` (tâche 3).
**Produces:** `libelleAvertissements(n: number): string | null` (travail.ts) : 0 → null, 1 → `"1 avertissement"`, n → `"n avertissements"`.

- [ ] Tests `travail.test.ts` : `libelleAvertissements` 0, 1, 3.
- [ ] Tests `sujets.test.tsx` : ligne d'un sujet `pret` à deux avertissements ouverts → texte « 2 avertissements » près du statut ; la fiche ne rend plus « Passer outre ».
- [ ] Test calendrier : entrée `pret` à un avertissement ouvert → texte suffixé « · 1 avertissement ».
- [ ] Lancer, voir échouer : `npx vitest run "src/app/(app)/contenu"`. Expected: FAIL.
- [ ] Implémenter la fenêtre : retour avec `avertissements` non vide → `etiquette: "À vérifier avant de rédiger"`, `texte: "Cortex a relevé ce qui suit. Tu peux rédiger quand même :"`, liste des avertissements (détail), pied « Ouvrir la fiche » puis « Rédiger quand même » (encre, lance `lancer(() => redigerQuandMemeAction(f.id))`). Bloquants (`interdits`, `brief`) → « À toi de trancher » sans bouton de levée. Échec → texte `suivi.raison ?? (suivi.erreur ? dit(suivi.erreur) : "Rédaction échouée")`. Supprimer champ raison, `levable`, `levableSeul` (et son test), `bloqueTypePage`. `ProposeIlot` n'affiche pas « Prêt » : rien à y changer.
- [ ] Même commande. Expected: PASS. Commit `feat(sujets): fenêtre « Rédiger quand même », cause d'échec, compte d'avertissements`.

### Task 5 : intention lue chez Ubersuggest

**Files:** Create `supabase/migrations/20261221100000_cortex_mots_cles_intention.sql` (`alter table public.cortex_mots_cles add column if not exists intention text;`). Modify `src/lib/niches/ubersuggest.ts`, `ubersuggest.test.ts`, `src/lib/articles/serp.ts` (`apercuMotCle`), `serp.test.ts`, `src/lib/motscles/conquerir.ts` (`lireMots`, `ajouterMots`, `completerVolumes`, `MotCle`, `creerSujetDepuisMotCle`), `conquerir.test.ts`, `src/lib/motscles/planDuMois.ts`, son test, `src/lib/articles/reglages.ts`, `reglages.test.ts`.

**Produces:**
- `lireIntention(v: unknown): Intention | null` (niches/ubersuggest.ts, `Intention` existant) : tableau d'un seul code connu → `CODES[code]` ; plusieurs codes → null ; texte sans casse par préfixe `inform`, `navig`, `commerc`, `transac` → information, navigation, comparaison, achat ; autre → null.
- `apercuMotCle(...)` rend aussi `intention: Intention | null` (`search_intent`).
- `lireMots(...)` rend `{ mot, volume, intention }[]` (clés `searchIntent` ou `search_intent` du même objet).
- `MotCle.intention: Intention | null`.
- `intentionDeGoogle(i: IntentionGoogle | null): Intention | null` (reglages.ts ; `IntentionGoogle` = `Intention` de `lib/niches/ubersuggest.ts` importé sous ce nom, `Intention` = celui de `lib/articles/types.ts`) : information → informationnel, comparaison → comparatif, achat → transactionnel, navigation et null → null.

- [ ] Tests `lireIntention` : `[1]` → information ; `[3, 4]` → null ; `"Transactional"` → achat ; `"Commerciale"` → comparaison ; `"Navigational"` → navigation ; `"Autre"` → null ; `undefined` → null.
- [ ] Tests conquerir : `keyword_suggestions` avec `searchIntent: [1]` → ligne insérée `intention: "information"` ; mot déjà en base sans intention, nouveau rapport avec → colonne remplie ; mot déjà en base avec `"achat"`, nouveau rapport sans → reste `"achat"` ; `completerVolumes` écrit l'intention de `keyword_overview`.
- [ ] Tests plan du mois : mot `navigation` → écarté, raison `"Recherche de marque"` ; mot `comparaison` → sujet créé avec `intention: "comparatif"` ; `creerSujetDepuisMotCle` recopie de même.
- [ ] Lancer, voir échouer : `npx vitest run src/lib/niches src/lib/motscles src/lib/articles/serp.test.ts src/lib/articles/reglages.test.ts`. Expected: FAIL.
- [ ] Implémenter ; `ajouterMots` insère les neufs puis met à jour `intention` des connus où elle est null et le rapport en donne une.
- [ ] Même commande. Expected: PASS. Commit `feat(motscles): intention Ubersuggest gardée sur les mots-clés et les sujets`.

### Task 6 : lettre d'intention

**Files:** Create `src/app/(app)/contenu/LettreIntention.tsx`, `src/app/(app)/contenu/lettreIntention.test.tsx`. Modify `src/app/(app)/contenu/mots-cles/MotsClesVue.tsx`, `motsCles.test.tsx`, `src/app/(app)/contenu/sujets/SujetsListe.tsx`, `sujets.test.tsx`, la feuille CSS de contenu partagée (ou une `p-*.css` existante importée par les deux pages).

**Produces:** `lettreIntention(v: string | null): { lettre: "I" | "C" | "T" | "N"; libelle: string } | null` (accepte les deux vocabulaires : information/informationnel → I « Informationnel », comparaison/comparatif → C « Comparatif », achat/transactionnel → T « Transactionnel », navigation → N « Navigationnel ») ; `LettreIntention({ intention })` rend la lettre avec `title` et `aria-label` « Intention : <libellé en minuscules> », rien si null.

- [ ] Tests : `lettreIntention("achat")` → T ; `"comparatif"` → C ; `null` → null ; rendu `LettreIntention` `"information"` contient `aria-label="Intention : informationnel"` ; tableau Mots-clés a l'en-tête « Intention » et une lettre par mot qui en a une ; tableau Sujets idem depuis `sujet.intention`.
- [ ] Lancer, voir échouer : `npx vitest run "src/app/(app)/contenu"`. Expected: FAIL.
- [ ] Implémenter ; couleurs depuis les jetons Cortex existants : I bleu, C ambre, T vert, N gris ; pastille carrée de la hauteur d'une ligne de tableau.
- [ ] Même commande. Expected: PASS. Commit `feat(contenu): lettre d'intention dans Mots-clés et Sujets`.

### Fin du lot 1

- [ ] `npx vitest run`, `npx eslint` sur les fichiers touchés, `npx next build`. Expected: verts (échecs connus hors branche : `scripts/cortex-relais.test.mjs` I2 sous charge, `prefer-const` de `seoPreparation.ts` et `ventesPreparation.ts`, à nommer s'ils réapparaissent).
- [ ] Relecture fraîche de la branche (un relecteur). Correctifs.
- [ ] Arrêt : demander à Raji le « go » pour migration `20261221100000` en prod, fusion, déploiement.

## Lot 2 : pages concurrentes dans Sujets

### Task 7 : lecture réelle de `domain_keywords`

**Files:** Create `src/lib/motscles/fixtures/domain-keywords-<domaine>.json`.

- [ ] Appeler l'outil `domain_keywords` du serveur MCP Ubersuggest sur le concurrent suivi le plus gros de la niche arbre à chat (zooplus.fr, sinon wanimo.com), langue fr, France : 1 rapport. Serveur refusé → arrêt, demander à Raji de le reconnecter (`/mcp`).
- [ ] Noter au ledger : arguments acceptés (limite, tri), ordre des lignes, nombre de lignes, valeurs de `search_intent` vues, forme de `url`. Enregistrer la réponse telle quelle en fixture.
- [ ] Si les valeurs d'intention vues sortent des préfixes de `lireIntention` : ajouter le cas et son test (tâche 5) avant la suite. Commit `test(motscles): réponse réelle de domain_keywords`.

### Task 8 : lecture et cache des mots d'un domaine

**Files:** Create `supabase/migrations/20261222100000_cortex_pages_concurrentes.sql`, `src/lib/motscles/pagesConcurrentes.ts`, `pagesConcurrentes.test.ts`. Modify `src/lib/integrations/ubersuggest.ts:271` (`OutilLecture` + `"domain_keywords"`).

Migration : table `cortex_domaine_mots (espace_id uuid not null references cortex_espaces(id), domaine text not null, mots jsonb not null, releve_le timestamptz not null, primary key (espace_id, domaine))`, mêmes RLS et droits que `cortex_veille_trafic` ; `alter table public.cortex_mots_cles add column if not exists preuve jsonb;`.

**Produces:**
- `type MotDomaine = { mot: string; position: number; url: string; volume: number | null; intention: Intention | null }`
- `type Preuve = { domaine: string; url: string; position: number; volume: number | null; le: string }`
- `lireMotsDomaine(brut: unknown): MotDomaine[]` : lignes sans `keyword` ou sans `position` numérique ignorées ; réponse sans tableau `results` → `ErreurConnecteur("reponse_invalide")`.
- `motsDuDomaine(domaine: string, echeance: number, deps?: { appeler?: Appeler; maintenant?: () => number }): Promise<{ mots: MotDomaine[]; rapports: 0 | 1 }>` : cache de moins de 30 jours → 0 rapport ; sinon appel, écriture du cache, 1 rapport.
- `domainesFrais(domaines: string[]): Promise<Set<string>>`.

- [ ] Tests : fixture de la tâche 7 lue (nombre de lignes, une ligne exacte) ; fixture chateliers → 2 lignes ; `motsDuDomaine` deux fois de suite → un seul appel, `rapports` 1 puis 0 ; cache de 31 jours → nouvel appel ; migration appliquée sur le Postgres jetable (modèle `src/lib/articles/migration.test.ts`).
- [ ] Lancer, voir échouer : `npx vitest run src/lib/motscles/pagesConcurrentes.test.ts`. Expected: FAIL.
- [ ] Implémenter. Même commande. Expected: PASS. Commit `feat(motscles): mots-clés d'un domaine concurrent, gardés 30 jours`.

### Task 9 : collecte concurrents par les pages classées

**Files:** Modify `src/lib/motscles/conquerir.ts` (`collecterConcurrents`, `ajouterMots`), `conquerir.test.ts`, `src/lib/motscles/demarrage.ts` (l. 100-117, `MAX_CONCURRENTS` 2 → 5), `demarrage.test.ts`.

**Consumes:** `motsDuDomaine`, `domainesFrais`, `MotDomaine`, `Preuve` (tâche 8).

- [ ] Tests conquerir : un domaine dont les mots sont en positions 3, 12, et un `navigation` en 2 → seul le mot en 3 est ajouté, `source: "concurrent"`, `preuve: { domaine, url, position: 3, volume }`, `intention` gardée ; même mot classé 5ᵉ chez un 2ᵉ domaine → preuve du 3ᵉ gardée ; mot déjà en base à preuve vieille de 31 jours et pire → remplacée.
- [ ] Tests demarrage : 6 boutiques suivies → 5 lues, triées par visites mesurées (`cortex_veille_trafic.apercu.visites`, non mesurées en dernier) puis nom ; 2 domaines en cache frais sur 5 → les suggestions reçoivent `12 - 3` rapports ; aucun appel `competitors`.
- [ ] Lancer, voir échouer : `npx vitest run src/lib/motscles`. Expected: FAIL.
- [ ] Implémenter. Même commande. Expected: PASS. Commit `feat(proposer): sujets tirés des pages concurrentes classées`.

### Task 10 : preuve sur le sujet

**Files:** Modify `src/lib/motscles/conquerir.ts` (`lirePreuves`), `conquerir.test.ts`, `src/app/(app)/contenu/sujets/SujetsListe.tsx` (et la page qui lui passe ses données), `travail.ts`, `travail.test.ts`, `sujets.test.tsx`.

**Produces:** `lirePreuves(niche: string): Promise<Map<string, Preuve>>` (clé `mot_cle`) ; `textePreuve(p: Preuve): string` (travail.ts) : `${domaine}${chemin} · ${position === 1 ? "1ʳᵉ" : position + "ᵉ"}` puis ` · ${volume formaté}/mois` si volume.

- [ ] Tests : `textePreuve({ domaine: "zooplus.fr", url: "https://www.zooplus.fr/arbre-xl", position: 3, volume: 2400 })` → `"zooplus.fr/arbre-xl · 3ᵉ · 2 400/mois"` ; position 1, volume null → `"… · 1ʳᵉ"` ; ligne de sujet dont le mot a une preuve → lien vers l'url, `target="_blank"`, `rel="noopener noreferrer"`, texte ci-dessus.
- [ ] Lancer, voir échouer : `npx vitest run src/lib/motscles "src/app/(app)/contenu/sujets"`. Expected: FAIL.
- [ ] Implémenter. Même commande. Expected: PASS. Commit `feat(sujets): la preuve concurrente sous le sujet`.

### Fin du lot 2

- [ ] Suite complète, eslint, `npx next build`, relecture fraîche, correctifs.
- [ ] Arrêt : « go » de Raji pour migration `20261222100000`, fusion, déploiement. Puis retrait du worktree (pgrep du chemin avant).

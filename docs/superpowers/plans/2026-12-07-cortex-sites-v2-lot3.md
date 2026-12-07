# Cortex Sites v2, lot 3 (Calquer et À aller voir) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** deux pages de plus dans Sites.
- **Calquer** : on colle l'adresse d'une boutique, Claude Code la relève, on choisit ses sections une par une, et Claude Code les reprend dans la version suivante de notre maquette.
- **À aller voir** : par niche, les boutiques à regarder, venues de trois sources : la Veille, le top 10 Google du mot-clé principal et les pubs Meta.

En plus, les sections relevées entrent dans la bibliothèque de l'onglet Sections.

**Architecture :**
- **Relevé par section** : `sections.json` reçoit un schéma fixe, écrit dans la recette et contrôlé par `maquette_store.py verifier-releve`. Cortex le relit avec une fonction pure aux mêmes règles. Les sections d'avis portent le rôle `avis` et ne se reprennent jamais.
- **Calque partiel** : le type `Calque` reçoit `sections`. « Calquer N sections » fait la v+1 de la dernière version par `continuerTache`, qui accepte un calque facultatif. `consigneMaquette` ne liste alors que les sections choisies.
- **À aller voir** : une fonction pure fusionne les trois sources par domaine.
  - Google lit le cache SERP existant (`serp.ts`).
  - Meta est un nouveau métier relais, `boutiques_meta`, qui écrit `boutiques-meta.json`.
  - La Veille vient de `lireVeille`.

**Tech Stack :**
- Cortex : Next.js App Router, TypeScript, Vitest (`renderToStaticMarkup`, `fauxHeberge`), Playwright (banc hébergé).
- Vault : Python 3, `_Scripts/test_maquette_store.py`.

**Spec :** `docs/superpowers/specs/2026-12-06-cortex-sites-v2-design.md` (vault Ecom Brain).
- § Objectifs 6 et 7 ;
- § Le design 3 (Bibliothèque, « Relevée chez une boutique »), 5 et 6 ;
- § Données (Suggestions Meta) ;
- § Lots point 3 ;
- Précisions 2, 6 et 7.

Planches `Calquer` et `AVoir` de https://claude.ai/artifact/8GJTaV2CFYB2aSWrY3TvxD.

## Écarts avec la spec, tranchés ici

1. **Schéma de `sections.json`.** La spec et la recette décrivent les sections en prose (rôle, angle, promesse, mécanique), et Cortex ne vérifie aujourd'hui que `marque`. Le schéma est donc fixé (tâche 1), avec un rôle unique `avis` pour « avis ou témoignages ». Un relevé d'avant ce schéma est illisible : l'écran le dit et propose « Refaire le relevé ».
   - Coût si faux : les relevés déjà faits sont à refaire, une tâche Claude Code chacun.
2. **Mot-clé principal.** Aucun code ne lit le mot-clé du BRIEF, et les tableaux SEO n'ont pas la même forme d'une niche à l'autre (plaid n'a pas de § 6). On en fait un contrat d'une ligne en § 6 : `` Mot-clé principal : `…` ``. La ligne entre dans le gabarit et dans les 3 BRIEF actifs :
   - doudou-peluche : `peluche`, tête à 33 100 dans son § 6 ;
   - arbre-a-chat : `arbre a chat`, Accueil à 90 500 dans son § 6 ;
   - plaid : `plaid`, « viser la tête à 40 500 » dans `Niches/plaid/SEO — architecture et mots-clés (2026-10-12).md`.

   Coût si faux : une niche sans la ligne n'a ni Google ni Meta, et l'écran le dit.
3. **Avis du fournisseur.** Cortex ne cherche pas s'il en existe. Une section d'avis n'est jamais envoyée. La consigne du calque dit à Claude Code d'utiliser les avis du fournisseur, cités mot pour mot, s'il y en a dans le dossier de la niche, et sinon de n'en mettre aucun.
   - Coût si faux : l'emplacement des avis du relevé n'est pas reproduit automatiquement.
4. **Calquer part d'une maquette.** Il faut une version finie : le relevé tourne dans son fil, et le calque en fait la v+1. Sans maquette, la page renvoie vers « Faire le site avec l'IA » (`/sites/nouveau`), dont l'Assistant sait déjà calquer.
5. **Un seul concurrent par lignée de maquette.** Calquer une boutique B sur une maquette déjà calquée sur A est refusé, sinon le contrôle des 8 mots contre A tomberait.
6. **« Comparer avec la vN »** n'a pas de vue propre sur la page Calquer. La v+1 porte le calque, et la toile compare déjà une maquette calquée à son relevé (`comparer.ts`, `charger.ts`). Après l'envoi, la page renvoie vers l'atelier.
7. **« Nouveautés depuis la dernière visite »** : la dernière visite est notée par membre, pas par boutique (`cortex_veille_vues`). La page montre donc le compteur exact de la niche (`tuiles.nouveautes`), en lien vers la Veille. Les cartes disent seulement « Suivie en Veille ».
8. **Meta.** Le métier `recherche` est une campagne produit complète. Un métier neuf, `boutiques_meta`, ne fait que la bibliothèque publicitaire, pour le mot-clé. Chaque recherche a son propre fil, et aucune capture n'est faite : la vignette vient d'un relevé s'il en existe un.
9. **Google.** Aucun appel payant à l'ouverture de la page : on lit le cache (`serpEnCache`). Le bouton « Lire Google » coûte 1 rapport Ubersuggest (`serpAnalysee`).
10. **Bibliothèque « Relevée chez une boutique ».** La ligne envoyée demande le contrôle `--calque` sur ce relevé. La porte serveur de Valider ne le refait pas, parce qu'elle ne connaît que le calque de la lignée.
    - Coût si faux : le contrôle de copie de ces sections repose sur Claude Code seul.

## Global Constraints

- **Dépôts.**
  - Cortex : `~/Documents/ecom-cockpit`, base `origin/main` (9e8e847 ou plus récent). Worktree `~/Dev/cortex-chantiers/sites-v2-lot3`, branche `sites-v2-lot3`.
  - Vault : `~/Documents/Ecom Brain`, branche courante. Ne commiter que les fichiers de ce plan.
- **Migration : aucune.**
  - `relevee` est une action dans `valeur` : le check de la base ne borne que la taille.
  - `chantier` est en jsonb.
  - Avant de pousser : `ls supabase/migrations` ne montre aucun fichier neuf de la branche.
- **Copie visible.** « Claude Code » ou « Claude », jamais « Mac », « relais » ni « ordinateur ». Pas de tiret cadratin. Aucun sous-titre sous un h1.
- **Phrases fixées (zéro faux état)** :
  - « Pas encore de maquette pour cette niche : le calque part d'une version. » ;
  - « Ce relevé n'a pas de sections lisibles : refais-le. » ;
  - « Le relevé de <domaine> n'a pas abouti. » ;
  - « Claude Code relève <domaine>. Reviens ici quand il a fini. » ;
  - « Avis clients : jamais repris. À la place, Claude Code met les avis du fournisseur cités mot pour mot s'il y en a, sinon rien. » ;
  - « Pas de mot-clé principal dans le BRIEF : ajoute la ligne « Mot-clé principal : … » en § 6. » ;
  - « Google pas encore lu pour « <mot> ». » ;
  - « Pas encore cherché sur Meta. » ;
  - « Claude Code cherche sur Meta. » ;
  - « Résultat de plus de 7 jours : relance. » ;
  - « La recherche Meta n'a pas abouti. ».

  Vignette absente : un cadre neutre, jamais une image inventée.
- **HALAL.** Une section de rôle `avis` n'est jamais cochable ni acceptée par le serveur. Les noms et domaines des concurrents ne vont jamais dans une planche.
- **Niches jamais croisées.**
  - Relevés, mot-clé et Veille sont lus dans la niche courante.
  - Un `dossier` de relevé suit `^teardown/[a-z0-9.-]{1,80}/\d{4}-\d{2}-\d{2}/$` et reçoit le préfixe `Niches/<niche>/` de la maquette.
- **Valeurs fixées :**
  - `PAGES_RELEVE = ["accueil", "collection", "produit", "panier"]` ;
  - `ROLES_RELEVE = ["accroche", "produits", "benefices", "preuve", "avis", "offre", "reassurance", "faq", "histoire", "contenu", "navigation", "autre"]` ;
  - `ID_SECTION` (lot 2) ;
  - `nom` : 60 caractères au plus ; `angle`, `promesse`, `mecanique` : 300 au plus, vides permis ;
  - 40 sections au plus par page ;
  - 30 sections calquées au plus ;
  - reprises : `structure`, `angle`, `offre` ;
  - relevé réutilisé 30 jours (`RELEVE_FRAIS_J`) ;
  - Meta montré 7 jours (`META_FRAIS_J = 7`), 50 boutiques au plus ;
  - Google : top 10.
- **Espace.** Tout se lit dans l'espace courant : `modeHeberge() ? await espaceDe(u) : ESPACE_ORIGINE`, comme `src/lib/sites/variantes.ts`.
- **Échec d'une confirmation.** Une tâche proposée dont la confirmation lève est annulée (`annulerTache`), comme dans `src/lib/suivi/lancer.ts`. Aucune tâche ne reste vivante sans être partie (mineur 7 du lot 2).
- **Téléphone 390** : cartes en une colonne. Sur Calquer, la capture passe au-dessus de la liste.
- **Avant tout push** : `npx next build`, puis `npx next typegen`. Après un rebase, relancer tsc, vitest et le build.

## Review Focus

1. **Un relevé d'ancien format** (`pages` en tableau, rôle « témoignages », pas d'`id`). L'écran dit « Ce relevé n'a pas de sections lisibles : refais-le. ». « Refaire le relevé » passe outre la réutilisation de 30 jours. Tests aux tâches 2 et 4.
2. **Une adresse collée qui n'est pas une boutique** (`amazon.fr`, `https://fr.wikipedia.org/wiki/Plaid`, `javascript:alert(1)`, du texte, le domaine de notre propre store). Refus avec sa raison, aucune tâche créée. Test à la tâche 2.
3. **Un choix forgé envoyé à `calquerAction`** (section d'avis, id absent du relevé, planche absente de la version, 31 sections, reprise vide, clé `nom` ajoutée). Refus, rien ne part, et le nom vient toujours du relevé. Test à la tâche 3.
4. **Deux calques sur une même lignée, ou une maquette qui tourne encore.** « Cette maquette suit déjà le relevé de A : un seul concurrent par maquette. » ou « Claude dessine encore la vN : attends sa fin. ». Test à la tâche 3.
5. **« Chercher sur Meta » tapé deux fois, ou Claude Code hors ligne.** Une seule tâche part. Le bouton est grisé avec la raison du voyant. Un résultat de plus de 7 jours n'est pas montré. Tests aux tâches 7 et 8.

---

### Task 0: Worktree Cortex

- [ ] **Step 1 : créer le worktree et l'installer**

```bash
git -C ~/Documents/ecom-cockpit fetch origin
git -C ~/Documents/ecom-cockpit worktree add ~/Dev/cortex-chantiers/sites-v2-lot3 -b sites-v2-lot3 origin/main
cd ~/Dev/cortex-chantiers/sites-v2-lot3 && npm ci && cp ~/Documents/ecom-cockpit/.env.local . && npx next typegen
```
Expected : `npx vitest run src/lib/maquette src/lib/sites` passe.

---

### Task 1: Contrats du relevé et du mot-clé principal (vault)

**Files :**
- Modify : `_Scripts/maquette_store.py` (ajouter `ROLES_RELEVE`, `PAGES_RELEVE`, `verifier_releve`, sous-commande `verifier-releve`)
- Modify : `_Scripts/test_maquette_store.py`
- Modify : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette).md`, § 6 bis, puce `sections.json`
- Modify : `02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template).md`, § 6
- Modify : `Niches/doudou-peluche/BRIEF NICHE.md`, `Niches/arbre-a-chat/BRIEF NICHE.md`, `Niches/plaid/BRIEF NICHE.md`

**Interfaces :**
- Produces :
  - `verifier_releve(dossier: Path) -> list[str]`, qui rend une faute par ligne, toutes préfixées `sections.json: ` ;
  - CLI `python3 _Scripts/maquette_store.py verifier-releve <dossier>` : sortie 1 et les fautes s'il y en a, sinon 0 ;
  - le schéma ci-dessous, que la tâche 2 recopie.

```json
{ "marque": "Nom affiché",
  "pages": { "accueil": [ { "id": "hero", "nom": "Hero", "role": "accroche", "angle": "…", "promesse": "…", "mecanique": "…" } ] } }
```

Règles :
- `marque` est une chaîne non vide ;
- `pages` est un objet, avec au moins une clé, et seulement des clés de `PAGES_RELEVE` ;
- chaque page porte 1 à 40 sections ;
- chaque section a exactement les clés `id`, `nom`, `role`, `angle`, `promesse` et `mecanique` ;
- `id` suit `^[a-z0-9-]{1,40}$` et est unique dans sa page ;
- `nom` est non vide, 60 caractères au plus ;
- `role` est dans `ROLES_RELEVE` ;
- les trois textes sont des chaînes de 300 caractères au plus.

- [ ] **Step 1 : tests qui échouent** dans `test_maquette_store.py`, dans le style du fichier :

```python
def test_releve_valide(tmp):  # sections.json conforme -> []
    assert verifier_releve(tmp) == []

FAUTES_RELEVE = [
    (None, "sections.json absent"),
    ({"marque": "Z", "pages": [[]]}, "pages doit être un objet"),
    ({"marque": "", "pages": {"accueil": [S("hero")]}}, "marque absente"),
    ({"marque": "Z", "pages": {"blog": [S("hero")]}}, "page inconnue « blog »"),
    ({"marque": "Z", "pages": {"accueil": [S("hero", role="témoignages")]}}, "rôle « témoignages » hors liste"),
    ({"marque": "Z", "pages": {"accueil": [S("Hero 1")]}}, "id « Hero 1 »"),
    ({"marque": "Z", "pages": {"accueil": [S("hero"), S("hero")]}}, "id « hero » en double"),
    ({"marque": "Z", "pages": {"accueil": [S("hero", nom="x" * 61)]}}, "nom de plus de 60"),
    ({"marque": "Z", "pages": {"accueil": [S("hero", angle="x" * 301)]}}, "angle de plus de 300"),
    ({"marque": "Z", "pages": {"accueil": [S(f"s{i}") for i in range(41)]}}, "plus de 40 sections"),
    ({"marque": "Z", "pages": {"accueil": [dict(S("hero"), en_trop=1)]}}, "clés"),
]
```

Chaque cas écrit le json, ou aucun fichier pour `None`, et vérifie qu'une faute contient le texte attendu. `S(id, **k)` rend une section valide (`role="accroche"`, textes `"a"`).

- [ ] **Step 2 :** `python3 _Scripts/test_maquette_store.py`. Expected : FAIL (`verifier_releve` inconnu).
- [ ] **Step 3 : implémenter** `verifier_releve` et la sous-commande, à côté de `verifier`.
- [ ] **Step 4 :** `python3 _Scripts/test_maquette_store.py`. Expected : PASS.
- [ ] **Step 5 : recette § 6 bis.** La puce `sections.json` devient le schéma ci-dessus, avec les règles et les rôles, une ligne chacun :
  - `accroche` : bannière d'ouverture, promesse principale ;
  - `produits` : grille ou carrousel de produits ;
  - `benefices` : pourquoi l'acheter ;
  - `preuve` : labels, presse, chiffres sourcés ;
  - `avis` : avis ou témoignages clients, notes, compteurs d'avis ;
  - `offre` : prix, lot, remise, garantie mise en avant ;
  - `reassurance` : livraison, retours, paiement, service ;
  - `faq` : questions fréquentes ;
  - `histoire` : la marque, l'atelier ;
  - `contenu` : guide, conseils, vidéo ;
  - `navigation` : menu, fil d'Ariane, pied de page ;
  - `autre`.

  Ajouter ensuite : « Vérifier avec `python3 _Scripts/maquette_store.py verifier-releve Niches/<niche>/teardown/<domaine>/<date>/` jusqu'à zéro faute, avant la copie vers `$CORTEX_RELAIS_SORTIE/toile/`. »
- [ ] **Step 6 : contrat du mot-clé.**
  - Dans le gabarit, en tête du § 6 : `` Mot-clé principal : `` `` `` (la tête de l'accueil, une seule) ``.
  - Dans les 3 BRIEF, la ligne avec la valeur de l'écart 2. Pour plaid, insérer `## 6. SEO` juste avant `## 7.`.
- [ ] **Step 7 : commit vault**

```bash
git add _Scripts/maquette_store.py _Scripts/test_maquette_store.py "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette).md" "02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template).md" "Niches/doudou-peluche/BRIEF NICHE.md" "Niches/arbre-a-chat/BRIEF NICHE.md" "Niches/plaid/BRIEF NICHE.md"
git commit -m "feat(releve): fixed sections.json schema with verifier-releve, and the BRIEF's main keyword line"
```

---

### Task 2: Relevé par section (Cortex)

**Files :**
- Create : `src/lib/maquette/releve-sections.ts`, `src/lib/maquette/releve-sections.test.ts`
- Modify : `src/lib/maquette/calque.ts` (`etatReleve`), `src/lib/maquette/calque.test.ts`
- Modify : `src/lib/relais/releve.ts` (`consigneReleve`), `src/lib/relais/releve.test.ts`
- Create : `src/lib/sites/releve.ts`, `src/lib/sites/releve.test.ts`
- Create : `src/app/(app)/sites/calquer/actions.ts`

**Interfaces :**
- Consumes :
  - `releveRecent`, `LigneReleve`, `RELEVE_FRAIS_J` (`calque.ts`) ;
  - `VIVANTS` (`src/lib/sites/etat.ts`) ;
  - `normaliserDomaine(saisie): string | null` (`src/lib/reseau/public.ts:29`) ;
  - `ecarteDOffice(domaine): boolean` (`src/lib/veille/concurrents.ts:28`) ;
  - `pretePourMaquette`, `chantiersDe`, `lireTache`, `proposerChantier`, `confirmerTache`, `annulerTache` ;
  - `lireObjetToile`, `fichiersVersion`, `signerJeton` ;
  - `etatSite(n, lignes).storeUrl`, `getNiche`, `estSlug`, `aujourdhuiParis`.
- Produces (pur, `releve-sections.ts`) :
  - `PAGES_RELEVE`, `ROLES_RELEVE`, `type PageReleve`, `type RoleReleve` ;
  - `type SectionRelevee = { id: string; nom: string; role: RoleReleve; angle: string; promesse: string; mecanique: string }` ;
  - `type SectionsReleve = { marque: string; pages: Partial<Record<PageReleve, SectionRelevee[]>> }` ;
  - `lireSectionsReleve(brut: unknown): SectionsReleve | null`, aux règles de la tâche 1 : tout écart rend `null` ;
  - `estAvis(s: SectionRelevee): boolean`.
- Produces (pur, `calque.ts`) :
  - `type EtatReleve = { genre: "aucun" } | { genre: "en_cours"; id: string } | { genre: "fini"; id: string; version: number; calque: Calque } | { genre: "echoue"; id: string }` ;
  - `etatReleve(lignes: LigneReleve[], niche: string, domaine: string, maintenant: number): EtatReleve`.

  La ligne qui compte est celle de plus haute `chantier.version` parmi les relevés de la niche et du domaine :
  - statut dans `VIVANTS` : `en_cours` ;
  - `finie` depuis moins de `RELEVE_FRAIS_J` : `fini` ;
  - `finie` plus ancienne : `aucun` ;
  - autre statut : `echoue`.
- Produces (serveur, `src/lib/sites/releve.ts`) :
  - `lancerReleve(u: string, niche: string, adresse: string, refaire: boolean): Promise<{ id: string; reutilise: boolean }>` ;
  - `sectionsDuReleve(espace: string, tache: string, version: number): Promise<SectionsReleve | null>` ;
  - `capturesReleve(espace: string, tache: string, version: number): Promise<Partial<Record<PageReleve, string>>>`. Une URL `/api/maquette/<jeton>/<page>-ordinateur.webp` par capture reçue, avec un seul `signerJeton({ espace, tache, version })` ;
  - `releverAction(niche: string, adresse: string, refaire: boolean): Promise<Reponse<{ id: string; reutilise: boolean }>>`, sur le modèle de `src/app/(app)/sites/[niche]/sections/actions.ts`.

`lancerReleve`, dans cet ordre :
1. slug et niche, sinon « Niche inconnue. » ;
2. `normaliserDomaine(adresse)`, sinon « Adresse illisible : colle l'adresse d'une boutique. » ;
3. le domaine, ou son domaine enregistrable (les deux derniers labels), passe `ecarteDOffice` : « <domaine> est une place de marché ou un site d'info : rien à calquer. » ;
4. le domaine de `storeUrl` : « C'est ton propre store. » ;
5. `pretePourMaquette` refuse : sa raison ;
6. `etatReleve` :
   - `en_cours` : « Le relevé de <domaine> est déjà en cours. » ;
   - `fini` sans `refaire` : rendre `{ id, reutilise: true }` ;
7. le fil de la dernière maquette de la niche, sinon « Pas encore de maquette pour cette niche : le calque part d'une version. » ;
8. `proposerChantier(u, fil, "releve", niche, { calque: { domaine, dossier: \`teardown/${domaine}/${aujourdhuiParis()}/\` } })`, puis `confirmerTache`. Si la confirmation lève : `annulerTache`, puis relancer l'erreur.

- [ ] **Step 1 : tests qui échouent.**

`releve-sections.test.ts` :

```ts
const S = (id: string, role = "accroche", k: Partial<Record<string, string>> = {}) => ({ id, nom: id.toUpperCase(), role, angle: "a", promesse: "p", mecanique: "m", ...k });
it("lit un relevé au format", () => {
  const r = { marque: "Zolux", pages: { accueil: [S("hero"), S("avis-clients", "avis")], panier: [S("recap", "offre")] } };
  expect(lireSectionsReleve(r)).toEqual(r);
  expect(estAvis(S("x", "avis"))).toBe(true);
});
it.each([
  null, "x", { marque: "Z", pages: [] }, { marque: "Z", pages: {} }, { marque: "", pages: { accueil: [S("a")] } },
  { marque: "Z", pages: { blog: [S("a")] } }, { marque: "Z", pages: { accueil: [S("a", "témoignages")] } },
  { marque: "Z", pages: { accueil: [S("Hero 1")] } }, { marque: "Z", pages: { accueil: [S("a"), S("a")] } },
  { marque: "Z", pages: { accueil: [S("a", "accroche", { nom: "x".repeat(61) })] } },
  { marque: "Z", pages: { accueil: [S("a", "accroche", { angle: "x".repeat(301) })] } },
  { marque: "Z", pages: { accueil: Array.from({ length: 41 }, (_, i) => S(`s${i}`)) } },
  { marque: "Z", pages: { accueil: [{ ...S("a"), en_trop: 1 }] } },
])("illisible %#", (brut) => expect(lireSectionsReleve(brut)).toBeNull());
```

`calque.test.ts`. Ligne de relevé `L(id, statut, version, domaine = "zolux.fr", fini_le = null)` pour la niche plaid ; `NOW = Date.parse("2026-12-10T12:00:00Z")`.
- `[]` donne `aucun` ;
- `en_attente` donne `en_cours` ;
- `finie` le 2026-12-01 donne `fini`, avec version et calque ;
- `finie` le 2026-11-01 donne `aucun` ;
- `finie` v1 récente plus `echouee` v2 donnent `echoue` (v2) ;
- un autre domaine est ignoré.

`releve.test.ts` : la consigne contient la phrase « au format du § 6 bis de la recette » et `python3 _Scripts/maquette_store.py verifier-releve Niches/plaid/teardown/zolux.fr/2026-12-01/`.

`src/lib/sites/releve.test.ts`, avec `fauxHeberge` et les aides de `src/lib/sites/variantes.test.ts` :
- « adresse refusée : texte, `javascript:alert(1)`, `amazon.fr`, `https://fr.wikipedia.org/wiki/Plaid`, notre store ; aucune tâche créée » ;
- « relevé lancé dans le fil de la maquette, confirmé ; tapé deux fois : « Le relevé de zolux.fr est déjà en cours. » » ;
- « relevé fini de moins de 30 jours : réutilisé, aucune tâche ; refaire : une tâche neuve » ;
- « sans maquette : la phrase, aucune tâche » ;
- « sections et captures : `sections.json` déposé dans le bucket est relu ; un ancien format rend null ; une URL signée par capture reçue, aucune pour une capture absente ».

- [ ] **Step 2 :** `npx vitest run src/lib/maquette/releve-sections.test.ts src/lib/maquette/calque.test.ts src/lib/relais/releve.test.ts src/lib/sites/releve.test.ts`. Expected : FAIL.
- [ ] **Step 3 : implémenter.**
  - Dans `consigneReleve`, remplacer la puce `sections.json` par : `- sections.json au format du § 6 bis de la recette : { "marque", "pages": { "accueil" | "collection" | "produit" | "panier": [ { "id", "nom", "role", "angle", "promesse", "mecanique" } ] } }, rôles : <ROLES_RELEVE séparés par des virgules> ;`.
  - Avant « Copie ensuite », ajouter : `Vérifie avec python3 _Scripts/maquette_store.py verifier-releve ${d} jusqu'à zéro faute.`
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(calque): sections.json read with the vault's rules, relevé state, launch from Sites with refusals`.

---

### Task 3: Calque par sections

**Files :**
- Modify : `src/lib/relais/chantiers.ts` (`Calque`, `Reprise`, `SectionCalquee`)
- Modify : `src/lib/relais/maquette.ts` (`consigneMaquette`), `src/lib/relais/maquette.test.ts`
- Modify : `src/lib/relais/taches.ts` (`continuerTacheSans`, `continuerTache`)
- Modify : `src/lib/maquette/releve-sections.ts` (`lireChoixCalque`) et son test
- Create : `src/lib/sites/planches.ts` (`planchesOrdinateur`), utilisée aussi par `src/app/(app)/sites/[niche]/sections/page.tsx`
- Create : `src/lib/sites/calque.ts`, `src/lib/sites/calque.test.ts`
- Modify : `src/app/(app)/sites/calquer/actions.ts` (`calquerAction`)

**Interfaces :**
- Consumes : la tâche 2 (`SectionsReleve`, `estAvis`, `sectionsDuReleve`), `continuerTache`, `fichiersVersion`, `chantiersDe`, `lireTache`.
- Produces :
  - `type Reprise = "structure" | "angle" | "offre"` ;
  - `type SectionCalquee = { page: PageReleve; id: string; nom: string; reprend: Reprise[]; vers: string }` ;
  - `Calque` reçoit `sections?: SectionCalquee[]` ;
  - `continuerTache(u: string, id: string, reponse: string, calque?: Calque): Promise<{ id: string }>`. Avec un calque : `chantier = { ...lignee, calque, version }`. Sans calque, rien ne change ;
  - `planchesOrdinateur(chemins: string[]): string[]`, la sélection que fait aujourd'hui la page Sections, sortie telle quelle ;
  - `lireChoixCalque(choix: unknown, sections: SectionsReleve, planches: string[]): SectionCalquee[] | string`. Une chaîne est le message de refus :
    - « Une section d'avis ne se calque pas. » pour un choix qui vise une section d'avis ;
    - « Choix illisible. » pour tout autre écart : pas un tableau, 0 ou plus de 30 éléments, clés autres que `page`, `id`, `reprend`, `vers`, section absente ou en double, `reprend` vide ou avec doublon, `vers` hors des planches.

    Le `nom` vient du relevé ;
  - `calquerSections(u: string, niche: string, releve: string, choix: unknown): Promise<{ id: string }>` ;
  - `calquerAction(niche: string, releve: string, choix: unknown): Promise<Reponse<{ id: string }>>`.

`calquerSections`, dans cet ordre :
1. dernière maquette de la niche (plus haute version) :
   - aucune : « Pas encore de maquette pour cette niche : le calque part d'une version. » ;
   - pas `finie` : « Claude dessine encore la v<N> : attends sa fin. » ;
2. le relevé (UUID) : `lireTache(u, releve, 0)`, `type === "releve"`, même niche, `finie`, sinon « Relevé introuvable. » ;
3. `sectionsDuReleve`, sinon « Ce relevé n'a pas de sections lisibles : refais-le. » ;
4. la lignée porte un calque d'un autre domaine : « Cette maquette suit déjà le relevé de <domaine> : un seul concurrent par maquette. » ;
5. `lireChoixCalque` avec `planchesOrdinateur` de la dernière version ;
6. `continuerTache(u, derniere, \`Reprendre ${n} section(s) du relevé de ${domaine}, listées plus haut.\`, { domaine, dossier, releve, sections })`. Accorder « section » au pluriel au-delà de 1.

Bloc de `consigneMaquette` quand `c.calque?.sections?.length` : la ligne « On reprend : les mêmes pages… » est remplacée par les lignes ci-dessous. Les lignes « On réécrit », « Images » et « Jamais » restent.

```
On reprend seulement ces <n> sections du relevé, chacune à sa place dans la page de notre maquette indiquée, et rien d'autre :
- <page> du relevé, « <nom> » [<id>] → <vers> : <reprises>.
Aucune section d'avis du relevé n'est reprise. Si une de nos pages montre des avis, ce sont ceux du fournisseur, cités mot pour mot avec leur origine, trouvés dans Niches/<niche>/ ; sinon aucune section d'avis.
```

`<reprises>` liste, dans cet ordre et séparés par des virgules : `la structure`, `l'angle`, `la mécanique d'offre`.

- [ ] **Step 1 : tests qui échouent.**
  - `maquette.test.ts` : avec deux sections, la consigne contient `- accueil du relevé, « HERO » [hero] → Accueil.dc.html : la structure, l'angle.` et la ligne des avis, mais pas « les mêmes pages ». Sans sections, le test existant du calque complet reste vert.
  - `releve-sections.test.ts` (`lireChoixCalque`) :
    - un choix valide rend le `nom` du relevé ;
    - une clé `nom` ajoutée rend « Choix illisible. » ;
    - avis ;
    - id absent ;
    - `vers: "Ailleurs.dc.html"` ;
    - 31 éléments ;
    - `reprend: []` ;
    - `reprend: ["structure", "structure"]` ;
    - section en double.
  - `src/lib/sites/calque.test.ts` (`fauxHeberge`, maquette v1 finie avec ses planches, relevé fini avec `sections.json` dans le bucket) :
    - « Calquer 2 sections : une tâche fille de la v1, chantier v2 avec `calque.sections` de longueur 2 et `calque.releve`, consigne avec les 2 lignes » ;
    - « maquette en cours : « Claude dessine encore la v1 : attends sa fin. » » ;
    - « lignée calquée sur autre.fr : refus, aucune tâche » ;
    - « relevé d'ancien format : « Ce relevé n'a pas de sections lisibles : refais-le. » ».
- [ ] **Step 2 :** `npx vitest run src/lib/relais/maquette.test.ts src/lib/maquette/releve-sections.test.ts src/lib/sites/calque.test.ts`. Expected : FAIL.
- [ ] **Step 3 : implémenter.** `planchesOrdinateur` reprend la sélection de `sections/page.tsx`, que la page appelle désormais.
- [ ] **Step 4 :** même commande, puis `npx vitest run src/lib/relais "src/app/(app)/sites"`. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(calque): calque chosen sections into the next version, one competitor per mockup`.

---

### Task 4: Page Calquer

**Files :**
- Create : `src/app/(app)/sites/ChoixNiche.tsx`. `ChoixNiche({ niches, href }: { niches: { slug: string; label: string }[]; href: (slug: string) => string })` rend des liens-boutons, pas de `<select>`.
- Create : `src/app/(app)/sites/calquer/page.tsx`, `VueCalquer.tsx`, `VueCalquer.test.tsx`, `calquer.css`

**Interfaces :**
- Consumes : tâches 2 et 3, `captureConcurrente(fichier, largeur)` (`src/lib/maquette/comparer.ts:6`), `listNiches`, le filtre des niches non abandonnées de `src/app/(app)/sites/page.tsx`.
- Produces :
  - `EtatReleveVue({ etat, domaine, niche, lisible }: { etat: EtatReleve; domaine: string; niche: string; lisible: boolean })` ;
  - `VueCalquer({ niche, releve, domaine, sections, captures, planches, suivie }: { niche: string; releve: string; domaine: string; sections: SectionsReleve; captures: Partial<Record<PageReleve, string>>; planches: string[]; suivie: boolean })`.

Page `/sites/calquer?niche=&url=` (Suspense et `connection()`, comme `/sites`) :
- **sans niche valide** : h1 « Calquer une boutique », puis « Pour quel site ? » et `ChoixNiche` vers `/sites/calquer?niche=<slug>` ;
- **niche sans maquette** : la phrase fixée, et un lien « Faire le site avec l'IA » vers `/sites/nouveau?niche=` ;
- **niche, sans adresse ou adresse illisible** : un formulaire GET (`niche` caché, champ `url` libellé « Adresse de la boutique », bouton « Voir ») ;
- **adresse lisible** : `EtatReleveVue` ;
  - `aucun` : bouton « Relever <domaine> » (`releverAction`, `refaire=false`) ;
  - `en_cours` : la phrase fixée, et un bouton « Rafraîchir » (`router.refresh`) ;
  - `echoue` : la phrase fixée, et « Relancer » (`refaire=true`) ;
  - `fini` mais pas lisible : la phrase fixée, et « Refaire le relevé » (`refaire=true`) ;
  - `fini` et lisible : `VueCalquer`.

`VueCalquer` :
- un segment par page présente dans le relevé, dans l'ordre de `PAGES_RELEVE` ;
- à gauche, la capture de la page (`<img alt="Page <page> relevée">`), ou un cadre neutre sans `<img>` ;
- à droite, une ligne par section, dans l'ordre : case cochée, `nom`, rôle, promesse ; trois cases de reprise (`structure`, `angle`, `offre`), cochées ; un `<select>` « Page de notre maquette ». Par défaut, il vise la planche dont `captureConcurrente(planche, 1440)` vaut `<page>-ordinateur.webp`, sinon la première ;
- une section `avis` : case décochée et désactivée, plus la phrase fixée des avis ;
- le bouton « Calquer N sections », désactivé à 0 ou au-delà de 30. En cas de succès : « Calque envoyé : Claude Code prépare la version suivante. » et un lien « Voir l'atelier » vers `/sites/<niche>` ;
- le lien « Fiche Veille de <domaine> » vers `/veille/<domaine>`, seulement si `suivie`.

- [ ] **Step 1 : tests qui échouent** (`VueCalquer.test.tsx`, `renderToStaticMarkup`, actions simulées comme dans `VueSections.test.tsx`) :
  - « sections dans l'ordre, cochées ; l'avis grisé avec sa phrase ; un nom `<b>x</b>` échappé » ;
  - « page cible par défaut : Accueil.dc.html pour la page accueil » ;
  - « « Calquer 2 sections » pour 2 sections hors avis ; sans capture : aucun `<img>` » ;
  - « lien Veille seulement si suivie » ;
  - `EtatReleveVue` : les quatre phrases et leurs boutons.
- [ ] **Step 2 :** `npx vitest run "src/app/(app)/sites/calquer"`. Expected : FAIL.
- [ ] **Step 3 : implémenter.** `npx next typegen` après l'ajout des routes.
- [ ] **Step 4 :** même commande, puis `npx tsc --noEmit`. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(sites): Calquer page, relevé state, sections to pick with their target page`.

---

### Task 5: Bibliothèque « Relevée chez une boutique »

**Files :**
- Modify : `src/lib/maquette/gestes.ts` (`ValeurSection`, `lireSection`, `libelleGeste`), `gestes.test.ts`
- Modify : `src/lib/maquette/corrections.ts` (`ligneGeste`), `corrections.test.ts`
- Modify : `src/lib/sites/releve.ts` (`bibliothequeReleves`), son test
- Modify : `src/app/(app)/sites/[niche]/sections/page.tsx`, `VueSections.tsx`, `VueSections.test.tsx`

**Interfaces :**
- Produces :
  - `ValeurSection` gagne `{ action: "relevee"; releve: { tache: string; dossier: string; page: PageReleve }; section: Section; apres: Section | null }`. `lireSection` exige :
    - des clés exactes ;
    - `tache` en UUID ;
    - `dossier` qui suit la regex des Global Constraints ;
    - `page` dans `PAGES_RELEVE`.

    `fusionner`, `planDepuisGestes` et `deplacements` l'ignorent comme `ajouter`. Un id relevé égal à un id du plan ne déplace rien.
  - `libelleGeste` : `Ajouter « <nom> » (relevé) <après « X » | en premier>`.
  - La ligne envoyée :

    `<titre> (<fichier>) : ajouter <après « X » [x] | en premier> une section sur la structure de « <nom> » [<id>], page <page> du relevé <dossier> de la niche : structure seule, textes réécrits depuis le BRIEF, puis verifier --calque sur ce relevé.`
  - `type SourceReleve = { tache: string; dossier: string; domaine: string; page: PageReleve; sections: SectionRelevee[] }`, avec les sections d'avis retirées.
  - `bibliothequeReleves(espace: string, lignes: LigneReleve[], niche: string): Promise<SourceReleve[]>` : le dernier relevé fini et lisible de chaque domaine de la niche, une entrée par page.

- [ ] **Step 1 : tests qui échouent.**
  - `gestes.test.ts` :
    - un `relevee` valide est relu ;
    - sont refusés : `dossier: "teardown/../x/2026-12-01/"`, `page: "blog"`, `tache: "pas-un-uuid"` et une clé en trop ;
    - libellé : `Ajouter « Bandeau garanties » (relevé) après « Hero »` ;
    - `planDepuisGestes` ignore un `relevee` dont l'id vaut `hero`.
  - `corrections.test.ts` : la ligne exacte pour `Accueil (Accueil.dc.html)`, après `« Hero » [hero]`, section `« Bandeau garanties » [garanties]`, page `accueil`, dossier `teardown/zolux.fr/2026-12-01/`.
  - `VueSections.test.tsx` :
    - le panneau « Ajouter une section » montre le groupe « Relevée chez une boutique », par « <domaine>, page <page> », sans la section d'avis ;
    - sans relevé : « Aucun relevé lisible pour cette niche. » et le lien « Calquer une boutique » vers `/sites/calquer?niche=<niche>`.
- [ ] **Step 2 :** `npx vitest run src/lib/maquette "src/app/(app)/sites/[niche]/sections" src/lib/sites/releve.test.ts`. Expected : FAIL.
- [ ] **Step 3 : implémenter.** « Ajouter » envoie le geste `relevee` après la section choisie, sinon après la dernière, comme l'ajout du catalogue.
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(sections): sections from the niche's relevés in the library, structure only`.

---

### Task 6: Mot-clé principal et source Google

**Files :**
- Create : `src/lib/sites/mot-cle.ts` (pur et serveur), `mot-cle.test.ts`
- Create : `src/lib/sites/voir.ts` (pur), `voir.test.ts`
- Create : `src/app/(app)/sites/voir/actions.ts` (`lireGoogleAction`)

**Interfaces :**
- Consumes : `SerpLue`, `serpEnCache`, `serpAnalysee` (`src/lib/articles/serp.ts`), `normaliserDomaine`, `ecarteDOffice`, la lecture du BRIEF de `pretePourMaquette`.
- Produces :
  - `motCleDuBrief(brief: string): string | null`. Regex multiligne ``/^Mot-clé principal\s*:\s*`([^`\n]{2,80})`\s*$/m``, valeur trimée ;
  - `motClePrincipal(niche: string, root = racineVault()): Promise<string | null>`. Le slug est vérifié avant tout accès disque ;
  - `type SuggestionGoogle = { domaine: string; position: number; motCle: string }` ;
  - `suggestionsGoogle(serp: SerpLue, exclus: string[]): SuggestionGoogle[]`. Règles :
    - position ≤ 10, genre différent de `marketplace` ;
    - le domaine passe `normaliserDomaine` ;
    - écarté si le domaine ou son domaine enregistrable passe `ecarteDOffice`, ou si le domaine est dans `exclus` ;
    - un domaine apparaît une fois, à sa meilleure position ;
    - tri par position ;
  - `raisonGoogle(s: SuggestionGoogle): string` : `1re sur « plaid »` pour la 1re place, sinon `<n>e sur « plaid »` ;
  - `lireGoogleAction(niche: string): Promise<Reponse<null>>`. Sans mot-clé : la phrase fixée. Sinon `serpAnalysee(mot, { echeance: Date.now() + 25_000 })`.

- [ ] **Step 1 : tests qui échouent.**

```ts
expect(motCleDuBrief("## 6. SEO\n\nMot-clé principal : `arbre a chat`\n")).toBe("arbre a chat");
expect(motCleDuBrief("Mot-clé principal : arbre a chat")).toBeNull(); // contrat : entre backticks
expect(motCleDuBrief("Mot-clé principal : `a`")).toBeNull();
expect(motCleDuBrief("rien")).toBeNull();

// serp : adapter les champs annexes au type SerpLue réel ; les organiques sont ceux-ci
const o = (position: number, url: string, genre: string) => ({ position, url, titre: null, genre });
const serp = { motCle: "plaid", organiques: [
  o(1, "https://www.amazon.fr/s?k=plaid", "marketplace"), o(2, "https://www.maison-plaid.fr/collections/plaids", "collection"),
  o(3, "https://fr.wikipedia.org/wiki/Plaid", "article"), o(4, "https://maison-plaid.fr/products/x", "produit"),
  o(5, "https://notre-store.fr/", "autre"), o(6, "https://www.cdiscount.com/maison/plaid.html", "produit"), o(11, "https://loin.fr/", "autre"),
] } as unknown as SerpLue;
expect(suggestionsGoogle(serp, ["notre-store.fr"])).toEqual([{ domaine: "maison-plaid.fr", position: 2, motCle: "plaid" }]);
expect(raisonGoogle({ domaine: "a.fr", position: 1, motCle: "plaid" })).toBe("1re sur « plaid »");
expect(raisonGoogle({ domaine: "a.fr", position: 3, motCle: "plaid" })).toBe("3e sur « plaid »");
```

`motClePrincipal` : sur une racine temporaire, le BRIEF qui porte la ligne rend sa valeur. Un slug `../x` rend null sans lire le disque.

- [ ] **Step 2 :** `npx vitest run src/lib/sites/mot-cle.test.ts src/lib/sites/voir.test.ts`. Expected : FAIL.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(voir): the BRIEF's main keyword and Google suggestions from the SERP cache`.

---

### Task 7: Recherche Meta (`boutiques_meta`)

**Files :**
- Modify : `src/lib/relais/chantiers.ts` (`Metier`, `Chantier.meta`, `METIERS_LIBELLES`)
- Create : `src/lib/relais/boutiques-meta.ts`, `boutiques-meta.test.ts`
- Modify : `src/lib/relais/metiers.ts` (`METIERS.boutiques_meta`)
- Modify : tout le câblage relais que le lot 2 a fait pour `variantes`. Le trouver par `git grep -n '"variantes"' src`. Concerne `taches.ts` (`formeTache`), `maquette-fichiers.ts` (`Genre`, `cheminToile`, `versionDeMaquette`) et `assistant/CarteMetier.tsx`.
- Modify : `src/lib/sites/voir.ts` (`etatMeta`, `META_FRAIS_J`), `voir.test.ts`
- Create : `src/lib/sites/meta.ts`, `meta.test.ts`
- Modify : `src/app/(app)/sites/voir/actions.ts` (`chercherMetaAction`)

**Interfaces :**
- Produces :
  - `Metier` gagne `"boutiques_meta"`, et `Chantier` gagne `meta?: { motCle: string }` ;
  - `METIERS_LIBELLES.boutiques_meta = { nom: "Boutiques Meta", bouton: null, corriger: "Relancer la recherche Meta", titre: (c) => \`Boutiques Meta : « ${c.meta?.motCle} »\` }` ;
  - `METIERS.boutiques_meta` :
    - `prete` : ok si `getNiche(niche, root)` la trouve, sinon `Niche inconnue : <slug>.` ;
    - `consigne` : `consigneBoutiquesMeta` ;
    - `versionSuivante` : `maxVersion("boutiques_meta")` ;
    - `vue` : comme `variantes` ;
    - `enfant` : `null` ;
    - `nouveau` : `{ type, niche, version, meta: { motCle: String(p.motCle) } }` ;
  - le seul fichier accepté pour ce genre est `boutiques-meta.json` ;
  - `consigneBoutiquesMeta(c: Chantier): string`, texte exact (le mot-clé est mis sur une ligne, borné à 80 caractères) :

```
Boutiques qui font de la publicité sur Meta pour « <mot> », niche <niche>.
Méthode : Chrome du relais, garde-fous anti-ban du § 0.4 de 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette).md, aucune connexion à un compte.
Ouvre la bibliothèque publicitaire Meta (facebook.com/ads/library), pays France, toutes les publicités, actives seulement, recherche « <mot> ». Parcours 100 publicités au plus.
Pour chaque publicité, relève le domaine de son lien de destination. Une publicité sans lien vers une boutique est ignorée, comme les places de marché (Amazon, Cdiscount, Etsy, AliExpress, Temu, Shein).
Écris $CORTEX_RELAIS_SORTIE/toile/boutiques-meta.json : [{ "domaine": "exemple.fr", "pubs_actives": 12 }], 50 boutiques au plus, par pubs_actives décroissant.
N'écris rien dans le vault ni dans un store.
```

  - `lireBoutiquesMeta(brut: unknown): { domaine: string; pubs: number }[] | null` :
    - `null` si ce n'est pas un tableau ;
    - on garde les 50 premiers ;
    - un élément aux clés autres que `domaine` et `pubs_actives`, au domaine illisible ou écarté d'office, ou au nombre hors des entiers de 1 à 10 000 est sauté ;
    - un domaine apparaît une fois, avec son plus grand nombre ;
    - tri décroissant ;
  - `type EtatMeta = { genre: "aucune" } | { genre: "en_cours"; id: string } | { genre: "finie"; id: string; version: number } | { genre: "perimee" } | { genre: "echouee"; id: string }` ;
  - `etatMeta(lignes: LigneReleve[], niche: string, maintenant: number): EtatMeta`. Compte la plus haute version de `boutiques_meta` de la niche :
    - statut vivant : `en_cours` ;
    - `finie` depuis moins de 7 jours : `finie` ;
    - `finie` plus ancienne : `perimee` ;
    - autre statut : `echouee` ;
  - `lancerRechercheMeta(u: string, niche: string): Promise<{ id: string }>`, dans cet ordre :
    1. slug et niche ;
    2. `motClePrincipal`, sinon la phrase fixée ;
    3. `lireVoyantMac(u)` à l'état `hors_ligne` : « Claude Code n'est pas connecté : <libellé du voyant>. » ;
    4. `etatMeta` à `en_cours` : « La recherche Meta est déjà en cours. » ;
    5. fil neuf `Boutiques Meta · <marque ou label>`, comme `src/lib/suivi/lancer.ts:84-88` ;
    6. `proposerChantier(u, fil, "boutiques_meta", niche, { motCle })` puis `confirmerTache`. En cas d'échec : `annulerTache` et suppression du fil, puis relancer l'erreur ;
  - `boutiquesMetaDe(espace: string, tache: string, version: number): Promise<{ domaine: string; pubs: number }[] | null>` ;
  - `chercherMetaAction(niche: string): Promise<Reponse<{ id: string }>>`.

- [ ] **Step 1 : tests qui échouent.**
  - `boutiques-meta.test.ts` :
    - la consigne contient la 3e et la 5e ligne exactes pour `« plaid »` ;
    - un mot-clé avec un saut de ligne est mis sur une ligne ;
    - `lireBoutiquesMeta` : `[{ domaine: "a.fr", pubs_actives: 3 }, { domaine: "www.a.fr", pubs_actives: 5 }, { domaine: "amazon.fr", pubs_actives: 9 }, { domaine: "b.fr", pubs_actives: 0 }, { domaine: "c.fr", pubs_actives: 2, x: 1 }]` donne `[{ domaine: "a.fr", pubs: 5 }]`, et `"x"` donne `null`.
  - `voir.test.ts` (`etatMeta`, `NOW` fixe) : aucune, en cours, finie depuis 6 jours, finie depuis 8 jours (`perimee`), et la v2 échouée qui l'emporte sur la v1 finie.
  - `meta.test.ts` (`fauxHeberge`) :
    - « sans appareil connecté : refus « Claude Code n'est pas connecté », aucune tâche » ;
    - « appareil connecté : une tâche `boutiques_meta` confirmée, avec le mot-clé du BRIEF ; tapé deux fois : « La recherche Meta est déjà en cours. » » ;
    - « sans mot-clé dans le BRIEF : la phrase fixée ».
  - Le test de `cheminToile` : `boutiques-meta.json` est accepté pour le genre `boutiques_meta`, `autre.json` est refusé.
- [ ] **Step 2 :** `npx vitest run src/lib/relais src/lib/sites`. Expected : FAIL sur les nouveaux tests.
- [ ] **Step 3 : implémenter.**
- [ ] **Step 4 :** même commande. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(voir): boutiques_meta relay task, Meta Ad Library shops for the main keyword, kept 7 days`.

---

### Task 8: Page À aller voir, et onglets de Sites

**Files :**
- Modify : `src/lib/sites/voir.ts` (`boutiquesAVoir`, `filtrer`), `voir.test.ts`
- Create : `src/app/(app)/sites/OngletsSites.tsx` (`ongletsSites`)
- Modify : `src/app/(app)/sites/Sites.tsx`, `Sites.test.tsx`
- Create : `src/app/(app)/sites/voir/page.tsx`, `VueVoir.tsx`, `VueVoir.test.tsx`, `voir.css`

**Interfaces :**
- Consumes : tâches 2, 6 et 7, `lireVeille(u, niche)` (`src/lib/veille/lecture.ts:76`), `suivreConcurrentAction(niche, domaine)` (`src/app/(app)/veille/actionsPropose.ts:35`), `lireVoyantMac`, `ChoixNiche`.
- Produces :
  - `type Source = "veille" | "google" | "meta"` ;
  - `type CarteVoir = { domaine: string; pastilles: { source: Source; raison: string }[]; vignette: string | null; suivie: boolean }` ;
  - `boutiquesAVoir(e: { veille: string[]; google: SuggestionGoogle[]; meta: { domaine: string; pubs: number }[]; exclus: string[]; vignettes: Record<string, string> }): CarteVoir[]`. Règles :
    - une carte par domaine ;
    - les pastilles dans l'ordre veille, google, meta ;
    - raisons : « Suivie en Veille », `raisonGoogle`, `<n> pub(s) active(s) sur Meta` (pluriel au-delà de 1) ;
    - `suivie` vaut vrai si le domaine est en Veille ;
    - les domaines `exclus` sont retirés ;
    - tri : nombre de pastilles décroissant, puis meilleure position Google, puis pubs Meta décroissantes, puis domaine ;
  - `filtrer(cartes: CarteVoir[], source: Source | null): CarteVoir[]` ;
  - `ongletsSites(actif: "mes-sites" | "voir"): ItemNav[]` : « Mes sites » vers `/sites`, « À aller voir » vers `/sites/voir`.

Page `/sites/voir?niche=&source=` :
- **sans niche valide** : h1 « À aller voir », puis `ChoixNiche` vers `/sites/voir?niche=<slug>` ;
- **avec une niche**, on lit :
  - Veille : les domaines de la niche et `tuiles.nouveautes` ;
  - le mot-clé principal ;
  - `serpEnCache(mot)`, passé à `suggestionsGoogle` avec en `exclus` le domaine de `storeUrl` ;
  - `etatMeta`, puis `boutiquesMetaDe` si elle est finie ;
  - les vignettes : `capturesReleve(...).accueil` des relevés finis de la niche, par domaine ;
  - le voyant.

`VueVoir` :
- les onglets de Sites, puis le bouton « Calquer une boutique » vers `/sites/calquer?niche=` ;
- le filtre Toutes / Veille / Google / Meta, en liens `?source=` ;
- une ligne d'état par source :
  - Google : la phrase « pas encore lu » et « Lire Google » ; ou, si le cache a plus de 30 jours, « Lu le <date>, plus de 30 jours : relis Google. » ; ou la phrase « pas de mot-clé » ;
  - Meta : la phrase de son état et « Chercher sur Meta ». Le bouton est désactivé avec la raison du voyant hors ligne, ou s'il manque le mot-clé, ou si la recherche est en cours ;
  - Veille : « <n> nouveautés depuis ta dernière visite » en lien vers `/veille`, si n > 0 ;
- les cartes :
  - la vignette (`<img alt="Accueil de <domaine>">`), ou un cadre neutre ;
  - le domaine et les pastilles ;
  - « Ouvrir » (`https://<domaine>`, `target="_blank" rel="noopener noreferrer"`) ;
  - « Calquer » vers `/sites/calquer?niche=<niche>&url=https://<domaine>` ;
  - « Suivre » (`suivreConcurrentAction`), absent si `suivie`. Si `suivreProposition` échoue pour un domaine qui n'est pas une proposition de la Veille, appeler `suivreBoutique` avec un FormData `domaine` et `niche`, comme il le fait ; un test le couvre ;
- un formulaire GET vers `/sites/calquer` (`niche` caché, champ `url` libellé « Une boutique vue ailleurs »).

Sur `/sites`, `Sites.tsx` affiche les mêmes onglets, « Mes sites » actif, et le bouton « Calquer une boutique » vers `/sites/calquer`.

- [ ] **Step 1 : tests qui échouent.**
  - `voir.test.ts` :
    - `maison.fr` présent dans les trois sources donne une carte avec 3 pastilles dans l'ordre, et `suivie: true` ;
    - le domaine exclu est retiré ;
    - le tri suit les règles ;
    - `filtrer(…, "meta")` ne garde que les cartes qui ont une pastille meta ;
    - `1 pub active sur Meta` et `12 pubs actives sur Meta`.
  - `VueVoir.test.tsx` :
    - cartes et pastilles ;
    - « Suivre » absent sur une carte suivie ;
    - « Chercher sur Meta » désactivé avec la raison hors ligne ;
    - les trois phrases d'état de Google ;
    - sans vignette, aucun `<img>` ;
    - le filtre actif ;
    - le lien « Calquer » encodé.
  - `Sites.test.tsx` : les onglets, et le lien « Calquer une boutique ».
- [ ] **Step 2 :** `npx vitest run src/lib/sites/voir.test.ts "src/app/(app)/sites"`. Expected : FAIL.
- [ ] **Step 3 : implémenter**, puis `npx next typegen`.
- [ ] **Step 4 :** même commande, puis `npx tsc --noEmit`. Expected : PASS.
- [ ] **Step 5 : commit** : `feat(sites): À aller voir page merging Veille, Google and Meta, and the Sites tabs`.

---

### Task 9: Vérification, relecture, mise en ligne

- [ ] **Step 1 : tout lancer.**
  - Run : `npx vitest run && npx eslint "src/app/(app)/sites" src/lib/maquette src/lib/relais src/lib/sites && npx next build`
  - Côté vault : `python3 _Scripts/test_maquette_store.py`.
  - Expected : tout passe. Une erreur eslint dans un fichier que la branche ne touche pas se note, sans se corriger.
- [ ] **Step 2 : e2e hébergé.** Ajouter à `e2e/heberge/sites.spec.ts` :
  - un compte neuf voit sur `/sites` les onglets et « Calquer une boutique » ;
  - `/sites/calquer` et `/sites/voir` montrent le choix de niche ;
  - `/sites/voir?niche=Plaid` et `/sites/calquer?niche=Plaid&url=javascript:alert(1)` montrent le choix de niche, sans erreur ;
  - le tout tient en 390 px.

  Puis : `NEXT_PUBLIC_SUPABASE_URL=http://127.0.0.1:3230 NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_faux_cortex npx next build && npx playwright test --project=heberge e2e/heberge/sites.spec.ts`. Expected : PASS. Puis `npx next typegen`.
- [ ] **Step 3 : relecture de branche** par un relecteur neuf, sur Sonnet (règle de budget de Raji). Lui donner le diff `origin/main...sites-v2-lot3`, la spec, ce plan et sa Review Focus.
- [ ] **Step 4 : sur GO de Raji**, et sans migration :
  1. `git fetch`, puis rebase sur `origin/main` si main a bougé, puis tsc, vitest et `next build` ;
  2. la chaîne toute en `&&` : ancêtre, push sur main, `git archive origin/main`, copie de `~/Documents/ecom-cockpit-cerveau/.vercel/project.json`, `vercel deploy --prod --yes --archive=tgz` (mémoire « deploy »).
- [ ] **Step 5 : contrôle de Raji en prod**, sur plaid :
  - `/sites/voir` : « Lire Google » donne des cartes, puis « Chercher sur Meta » lance la tâche, et ses boutiques arrivent ;
  - « Calquer » sur une carte : le relevé part, ses sections paraissent avec l'avis grisé, puis « Calquer 2 sections » lance la v+1 ;
  - onglet Sections : le groupe « Relevée chez une boutique ».
- [ ] **Step 6 : fermer.**
  - `pgrep -fl ~/Dev/cortex-chantiers/sites-v2-lot3` doit être vide ;
  - puis `git worktree remove --force` et `git branch -d sites-v2-lot3` ;
  - noter le commit en prod dans la mémoire `cortex-sites-v2-maquette` et sa ligne d'index ;
  - les mineurs différés du lot 2 restent ouverts, sauf le 7, réglé ici par la règle « échec d'une confirmation ».

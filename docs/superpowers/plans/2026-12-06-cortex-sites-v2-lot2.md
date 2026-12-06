# Cortex Sites v2, lot 2 (Sections et Marque) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** dans l'atelier d'un site, deux onglets de plus, **Sections** et **Marque**.
- **Sections** : réordonner, masquer, dupliquer, prendre une variante ou ajouter une section.
- **Marque** : changer les 7 variables de marque, avec un aperçu immédiat dans la planche.

Chaque geste devient un changement du lot, que Claude Code applique dans la version suivante.

**Architecture :**
- **Deux contrats de planche**, écrits dans la recette et vérifiés par `maquette_store.py verifier` :
  - `data-section` et `data-section-nom` sur les sections ;
  - les 7 variables `--cx-*` sur `:root`.
- **Trois messages typés entre le cadre et Cortex**, ajoutés au script `RETRAVAIL` et relus par des fonctions pures :
  - `plan`, du cadre vers Cortex ;
  - `apercu-plan` et `marque`, de Cortex vers le cadre.
- **Changements** : les gestes sont des lignes de `cortex_maquette_commentaires` avec deux colonnes neuves, `geste` et `valeur`. Ils partagent la liste et le bouton « Envoyer » de Retravailler.
- **Variantes** : le métier relais `variantes` dessine 3 versions d'une section. Cortex n'en montre que les captures.

**Tech Stack :**
- Cortex : Next.js App Router, TypeScript, Vitest (`renderToStaticMarkup`, `new Function` pour le script du cadre), Supabase (migration SQL), Playwright (banc hébergé).
- Vault : Python 3, `_Scripts/test_maquette_store.py` avec son propre lanceur.

**Spec :** `docs/superpowers/specs/2026-12-06-cortex-sites-v2-design.md` (vault Ecom Brain), § Objectifs 4 et 5, § Le design 2 à 4, § Données, § Lignes envoyées au Mac, § Lots point 2, Précisions 2, 3 et 7. Planches `Sections` et `Marque` de https://claude.ai/artifact/8GJTaV2CFYB2aSWrY3TvxD.

## Écarts avec la spec, tranchés ici

1. **Polices.** La spec veut 6 familles servies en woff2 par Cortex, parce que « la CSP coupe le réseau du cadre ». C'est faux : `CSP_TOILE` (`src/lib/maquette/jeton.ts:7`) autorise déjà `style-src https://fonts.googleapis.com` et `font-src https://fonts.gstatic.com`. Les 6 familles sont donc des Google Fonts, chargées par un `<link>` que Cortex injecte avec ses scripts. Aucun fichier de police, aucune route.
   - Coût si c'est faux : l'adresse IP de qui ouvre l'atelier part chez Google, comme c'est déjà le cas pour les planches aujourd'hui.
2. **« Relevée chez une boutique »** (2e source de la bibliothèque) passe au lot 3, qui construit justement le relevé par section. Ce lot livre le catalogue et la section neuve.
3. **Aperçu immédiat** : seulement pour l'ordre, le masquage et la marque. La spec interdit au cadre de créer un nœud, donc dupliquer, ajouter et variante restent des changements en attente, marqués dans la liste.
4. **Contrats** :
   - `data-section` est exigé sur les 5 pages ordinateur requises (`REQUISES_ORDINATEUR`), et contrôlé partout où il apparaît ;
   - les 7 variables sont exigées sur toute planche qui ne finit pas par `Mobile.dc.html`, puisqu'une page téléphone importe sa page ordinateur.

## Global Constraints

- **Dépôts.**
  - Cortex : `~/Documents/ecom-cockpit`, base `origin/main` (786cf6d ou plus récent). Worktree `~/Dev/cortex-chantiers/sites-v2-lot2`, branche `sites-v2-lot2`.
  - Vault : `~/Documents/Ecom Brain`, sur la branche courante. Ne commiter que les fichiers de ce plan.
- **Migration.** Une seule, `supabase/migrations/20261221100000_cortex_sites_gestes.sql`, poussée sur GO de Raji, jamais avec une autre (mémoire « db push »).
- **Copie visible.** « Claude Code » ou « Claude », jamais « Mac », « relais » ni « ordinateur » pour désigner l'exécutant. Pas de tiret cadratin. Aucun sous-titre sous un h1.
- **Zéro faux état.**
  - Une version sans contrat affiche une seule ligne :
    - « Cette version n'a pas de sections repérées : la prochaine en aura. » ;
    - « Cette version n'a pas de variables de marque : la prochaine en aura. »
  - Une lecture ratée donne moins, jamais un chiffre, une valeur ou une capture inventés.
- **Niches jamais croisées.** Le catalogue ne porte ni texte, ni image, ni couleur. Rien n'est lu dans le dossier d'une autre niche.
- **Cadre.** Chaque message est typé, borné et relu des deux côtés. Rien n'est injecté en HTML : `textContent`, `setProperty`, `hidden` et le déplacement de nœuds existants seulement.
- **Valeurs fixées :**
  - `ID_SECTION = /^[a-z0-9-]{1,40}$/` ;
  - 40 sections au plus par plan ;
  - `nom` coupé à 60 caractères ;
  - `valeur` : 2048 octets JSON au plus ;
  - description neuve : 500 caractères au plus ;
  - couleurs `#RRGGBB` ;
  - rayon de `0px` à `32px` ;
  - 6 polices : `DM Sans`, `Work Sans`, `Jost` (sans-serif), `Lora`, `Playfair Display`, `Cormorant` (serif).
- **Les 7 variables**, dans cet ordre : `--cx-fond`, `--cx-texte`, `--cx-bouton`, `--cx-accent`, `--cx-police-titre`, `--cx-police-texte`, `--cx-rayon`.
- **Téléphone 390** : les onglets défilent horizontalement, les panneaux passent sous la planche.
- **Avant tout push** : `npx next build` doit passer, puis `npx next typegen` si un build a tourné sur une autre révision (piège du lot 1).

## Review Focus

1. **Un cadre envoie un plan forgé ou démesuré** (ids avec guillemets, 500 sections, `nom` contenant du HTML, doublons). `lirePlan` rend `null`, ou coupe à 40 et à 60 caractères, et le nom s'affiche en texte. Tests en tâche 5.
2. **Une version d'avant les contrats** (aucun `data-section`, aucune `--cx-*`). L'onglet dit sa phrase d'une ligne, ne déduit rien et ne tombe pas. Tests en tâches 6 et 7.
3. **Le même geste deux fois**, ou défait : une section déplacée trois fois, masquée puis réaffichée, une variable remise à sa valeur de départ, un double clic. Le résultat est un seul changement, ou aucun, jamais un doublon envoyé. Test de `fusionner` en tâche 3.
4. **Des changements hérités de la version mère**, qui visent une section absente du nouveau plan (`listerCommentaires` rend aussi les non-envoyés du parent). `planDepuisGestes` ignore les ids inconnus, l'aperçu ne casse pas, la liste les montre. Test en tâche 3.
5. **« 3 variantes » tapé deux fois**, ou alors que des variantes de la même section tournent déjà. Une seule tâche part, la seconde demande est refusée avec sa raison. Test en tâche 9.

---

### Task 0: Worktree Cortex

- [ ] **Step 1 : créer le worktree et l'installer**

```bash
git -C ~/Documents/ecom-cockpit fetch origin
git -C ~/Documents/ecom-cockpit worktree add ~/Dev/cortex-chantiers/sites-v2-lot2 -b sites-v2-lot2 origin/main
cd ~/Dev/cortex-chantiers/sites-v2-lot2 && npm ci && cp ~/Documents/ecom-cockpit/.env.local . && npx next typegen
```
Expected : `npx vitest run src/lib/maquette` passe.

---

### Task 1: Contrats de planche dans le vérificateur (vault)

**Files :**
- Modify : `_Scripts/maquette_store.py` (`verifier`, `_verifier_toile`, `capturer`, `main`)
- Test : `_Scripts/test_maquette_store.py`

**Interfaces :**
- Produces :
  - `fautes_contrat(nom: str, html: str, exiger_sections: bool) -> list[str]`. Format des fautes : `"<planche>: <message>"`.
  - `verifier(dossier: Path, calque: Path | None = None, variantes: str | None = None) -> list[str]` :
    - avec `variantes=<id>`, la toile ne doit lister que `A.dc.html`, `B.dc.html` et `C.dc.html` ;
    - chaque planche porte exactement une section de premier niveau, `data-section="<id>"` ;
    - les variables et les fautes de texte sont contrôlées ;
    - les planches requises ne sont pas exigées.
  - `capturer(dossier, sortie, variantes: str | None = None)` passe `variantes` à `verifier`.
  - CLI : `verifier <dossier> [--calque X] [--variantes <id>]`, `capturer <dossier> --sortie X [--variantes <id>]`.

Messages exacts :
- `aucune section repérée (data-section)`
- `data-section « <id> » refusé`
- `data-section « <id> » en double`
- `section « <id> » sans data-section-nom`
- `section « <id> » dans une autre section`
- `variable <nom> absente de :root`
- `variable <nom> déclarée mais jamais utilisée`

- [ ] **Step 1 : écrire les tests**

Mettre `PROPRE` au contrat, pour que `test_toile_complete_et_propre_sans_faute` reste vrai :
```python
VARS = "".join(f"--cx-{v}:{x};" for v, x in [("fond", "#fafafa"), ("texte", "#1d1d1f"), ("bouton", "#1d1d1f"), ("accent", "#128042"), ("police-titre", '"Lora", serif'), ("police-texte", '"DM Sans", sans-serif'), ("rayon", "8px")])
UTILISE = "body{background:var(--cx-fond);color:var(--cx-texte);font-family:var(--cx-police-texte)}h1{font-family:var(--cx-police-titre)}a{background:var(--cx-bouton);border-radius:var(--cx-rayon)}i{color:var(--cx-accent)}"
PROPRE = f'<!doctype html><html><body><x-dc><helmet><style>:root{{{VARS}}}{UTILISE}</style></helmet><section data-section="hero" data-section-nom="Hero"><h1>Le plaid qui reste sur le canapé</h1></section></x-dc></body></html>'
```
Nouveaux tests, avec leurs attentes :
```python
def test_contrat_sections_absentes_sur_une_page_requise():
    assert m.fautes_contrat("Accueil.dc.html", PROPRE.replace(' data-section="hero" data-section-nom="Hero"', ""), True) == ["Accueil.dc.html: aucune section repérée (data-section)"]

def test_contrat_sections_non_exigees_ailleurs():
    assert m.fautes_contrat("Cgv.dc.html", PROPRE.replace(' data-section="hero" data-section-nom="Hero"', ""), False) == []

def test_contrat_id_refuse_double_sans_nom_imbrique():
    html = PROPRE.replace('<section data-section="hero" data-section-nom="Hero">', '<section data-section="Hé ro" data-section-nom="X"></section><section data-section="a" data-section-nom="A"></section><section data-section="a"><div data-section="b" data-section-nom="B"></div></section><section>')
    f = m.fautes_contrat("Accueil.dc.html", html, True)
    assert "Accueil.dc.html: data-section « Hé ro » refusé" in f
    assert "Accueil.dc.html: data-section « a » en double" in f
    assert "Accueil.dc.html: section « a » sans data-section-nom" in f
    assert "Accueil.dc.html: section « b » dans une autre section" in f

def test_contrat_variables():
    f = m.fautes_contrat("Accueil.dc.html", PROPRE.replace("--cx-accent:#128042;", "").replace("i{color:var(--cx-accent)}", "").replace("border-radius:var(--cx-rayon)", ""), True)
    assert f == ["Accueil.dc.html: variable --cx-accent absente de :root", "Accueil.dc.html: variable --cx-rayon déclarée mais jamais utilisée"]

def test_contrat_mobile_exempte():
    assert m.fautes_contrat("AccueilMobile.dc.html", '<x-dc><dc-import name="Accueil"></dc-import></x-dc>', False) == []

def test_variantes_toile_de_trois():
    d = _toile({"A.dc.html": 1440, "B.dc.html": 1440, "C.dc.html": 1440})
    assert m.verifier(d, variantes="hero") == []
    assert "B.dc.html: une seule section « coffrets » attendue" in m.verifier(d, variantes="coffrets")
```
Message de variante : `une seule section « <id> » attendue`.

- [ ] **Step 2 : lancer, voir échouer**

Run : `python3 _Scripts/test_maquette_store.py`
Expected : `FAIL test_contrat_...` et `FAIL test_variantes_toile_de_trois`.

- [ ] **Step 3 : implémenter**

- Extraire les sections avec le `HTMLParser` déjà utilisé (`_Texte`), en suivant la pile des éléments qui portent `data-section`.
- Trouver les variables avec `--cx-<nom>\s*:` dans un bloc `:root{…}` des `<style>`, et l'usage avec `var(--cx-<nom>)`.
- `_verifier_toile` appelle `fautes_contrat(f, html, f in REQUISES_ORDINATEUR)` sur toute planche qui ne finit pas par `Mobile.dc.html`.

- [ ] **Step 4 : lancer, voir passer**

Run : `python3 _Scripts/test_maquette_store.py`
Expected : `ok` partout, exit 0.

- [ ] **Step 5 : commit (vault)**

```bash
git add _Scripts/maquette_store.py _Scripts/test_maquette_store.py
git commit -m "feat(maquette): board contracts, sections and brand variables, plus three-board variant check"
```

---

### Task 2: Recette et catalogue (vault)

**Files :**
- Modify : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant).md`
- Create : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Sections (catalogue).md`

**Interfaces :**
- Produces : le format du catalogue lu par `lireCatalogue` (tâche 6).
  - Un tableau Markdown, sous le titre `## Types de section`.
  - En-tête exacte : `| id | Nom | Rôle | Disposition | Vu dans |`.
  - `id` suit `[a-z0-9-]{1,40}`.
  - Aucune autre table dans le fichier.

- [ ] **Step 1 : recette, § 2 Fichiers**, ajouter les deux contrats, mot pour mot :
  - **Sections** : chaque section de premier niveau des 5 pages ordinateur porte `data-section="<id>"` (`[a-z0-9-]{1,40}`, unique dans la planche) et `data-section-nom="<libellé court>"`. Jamais une section dans une autre. Les pages `Mobile` n'ont rien à porter.
  - **Marque** : toute planche hors `Mobile` déclare dans `<helmet><style>`, sur `:root`, les 7 variables `--cx-fond`, `--cx-texte`, `--cx-bouton`, `--cx-accent`, `--cx-police-titre`, `--cx-police-texte`, `--cx-rayon`, et s'en sert (`var(--cx-…)`).
    - Les valeurs de départ viennent du BRIEF (§ direction artistique) quand il en porte.
    - Les polices sont prises parmi `DM Sans`, `Work Sans`, `Jost`, `Lora`, `Playfair Display`, `Cormorant`, chargées par `<link>` Google Fonts dans `<helmet>`. Le thème les reprend depuis la bibliothèque de polices Shopify.
  - Le vérificateur refuse une planche sans ces contrats.

- [ ] **Step 2 : recette, nouvelle section `## 5. Variantes d'une section`** (tâche `variantes`) :
  - entrées : niche, version N, planche, section `<id>` et son nom ;
  - dessiner A, B et C, trois partis pris différents de cette seule section (disposition, hiérarchie, image), même BRIEF, mêmes variables `--cx-*`, mêmes règles de contenu (§ 3) ;
  - chaque planche est autonome (`support.js`, `<helmet>` avec ses variables, une seule section `data-section="<id>"`), plus un `canvas.json` v3 qui ne liste que les 3 ;
  - dossier : `Niches/<niche>/maquette/v<N>/variantes/<id>/` ;
  - fin de tâche :
    1. `python3 _Scripts/maquette_store.py verifier <dossier> --variantes <id>` jusqu'à zéro faute ;
    2. `capturer <dossier> --sortie "$CORTEX_RELAIS_SORTIE" --variantes <id>` ;
    3. copier `A|B|C.dc.html` dans `$CORTEX_RELAIS_SORTIE` ;
    4. vérifier que les 3 captures sont là.

- [ ] **Step 3 : catalogue.** 12 à 20 types relevés dans nos maquettes (`Niches/*/build-theme/maquette-*/` et `Niches/*/maquette/v*/`, pages ordinateur), un par ligne.
  - `Vu dans` = le nom du store, rien d'autre.
  - Aucun texte, aucune image, aucune couleur copiés.
  - En tête, une ligne qui le rappelle : « Types seulement : Claude Code redessine chaque section neuve pour la niche, avec son BRIEF et ses variables. »
  - Liens : uniquement des fichiers du cerveau 03 et son hub (discipline de liens du `CLAUDE.md`).

- [ ] **Step 4 : vérifier**

Run : `python3 _Scripts/graph_audit.py | tail -5`
Expected : aucune arête nouvelle hors du lobe 03.

- [ ] **Step 5 : commit (vault)**

```bash
git add "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant).md" "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Sections (catalogue).md"
git commit -m "docs(maquette): board contracts, section variants recipe and the section type catalogue"
```

---

### Task 3: Gestes (pur) et migration

**Files :**
- Create : `src/lib/maquette/gestes.ts`, `src/lib/maquette/gestes.test.ts`
- Create : `supabase/migrations/20261221100000_cortex_sites_gestes.sql`

**Interfaces :**
- Produces (`gestes.ts`, pur, sans `server-only`) :
  ```ts
  export const GESTES = ["texte", "element", "planche", "section", "marque", "controle"] as const;
  export type Geste = (typeof GESTES)[number];
  export const VARIABLES = ["--cx-fond", "--cx-texte", "--cx-bouton", "--cx-accent", "--cx-police-titre", "--cx-police-texte", "--cx-rayon"] as const;
  export type Variable = (typeof VARIABLES)[number];
  export const POLICES = { "DM Sans": "sans-serif", "Work Sans": "sans-serif", Jost: "sans-serif", Lora: "serif", "Playfair Display": "serif", Cormorant: "serif" } as const;
  export const ID_SECTION = /^[a-z0-9-]{1,40}$/;
  export type Section = { id: string; nom: string };
  export type ValeurSection =
    | { action: "deplacer"; section: Section; apres: Section | null }
    | { action: "masquer" | "afficher" | "dupliquer"; section: Section }
    | { action: "variante"; section: Section; variante: "A" | "B" | "C"; tache: string }
    | { action: "ajouter"; type: Section; apres: Section | null }
    | { action: "neuve"; description: string; apres: Section | null };
  export type ValeurMarque = { variable: Variable; de: string | null; a: string };
  export type Valeur = ValeurSection | ValeurMarque;
  export function valeurDeMarque(variable: Variable, v: string): boolean;
  export function lireValeur(geste: Geste, v: unknown): Valeur | null;
  export function libelleGeste(v: Valeur): string;
  export function fusionner(attente: { id: string; geste: Geste; valeur: Valeur | null }[], geste: Geste, v: Valeur): { retirer: string[]; ajouter: boolean };
  export function planDepuisGestes(sections: Section[], gestes: ValeurSection[]): { ordre: string[]; masquees: string[] };
  ```

Règles :
- **`valeurDeMarque`** :
  - couleurs : `/^#[0-9a-fA-F]{6}$/` ;
  - polices : clé de `POLICES` ;
  - `--cx-rayon` : `/^(\d|[12]\d|3[0-2])px$/`.
- **`lireValeur`** : refuse
  - le JSON de plus de 2048 octets ;
  - un `nom` vide ou de plus de 60 caractères ;
  - un id hors `ID_SECTION` ;
  - une `description` vide ou de plus de 500 caractères ;
  - une `tache` qui n'est pas un UUID ;
  - toute clé en trop ;
  - les gestes `texte`, `element`, `planche` et `controle`, qui ne portent pas de valeur (`null`).
- **`libelleGeste`**, le texte lisible stocké dans `texte` :
  - « Déplacer « Coffrets » après « Hero » » ;
  - « Masquer « Coffrets » » ;
  - « Variante B de « Coffrets » » ;
  - « Ajouter « Réassurance en 4 pictos » après « Hero » » ;
  - « Section neuve après « Hero » » ;
  - « Bouton : #8C6E54 → #6F4E37 » ;
  - libellés des variables : Fond, Texte, Bouton, Accent, Police des titres, Police du texte, Arrondis.
- **`fusionner`**, sur les seuls changements non envoyés :
  - `deplacer` X retire les `deplacer` X en attente, puis s'ajoute ;
  - `afficher` X avec un `masquer` X en attente : retire le masquage et ne s'ajoute pas (et l'inverse) ;
  - un `masquer` X déjà en attente : ne s'ajoute pas ;
  - marque V : retire les marque V en attente. Si `a` vaut le `de` du plus ancien en attente, ne s'ajoute pas. Sinon s'ajoute, avec `de` repris du plus ancien (fait par l'appelant, tâche 4) ;
  - le reste s'ajoute.
- **`planDepuisGestes`** : part de l'ordre de `sections` et applique les gestes dans l'ordre.
  - `deplacer` place après `apres`, ou en tête si `null` ;
  - masquer et afficher basculent ;
  - un id absent de `sections` est ignoré.

- [ ] **Step 1 : écrire les tests** (extrait, les autres suivent les règles une par une)

```ts
const s = (id: string): Section => ({ id, nom: id.toUpperCase() });
const SECTIONS = [s("hero"), s("coffrets"), s("avis"), s("faq")];
it("plan : déplacer, masquer, ignorer l'inconnu", () => {
  expect(planDepuisGestes(SECTIONS, [
    { action: "deplacer", section: s("faq"), apres: s("hero") },
    { action: "masquer", section: s("avis") },
    { action: "deplacer", section: s("disparue"), apres: null },
  ])).toEqual({ ordre: ["hero", "faq", "coffrets", "avis"], masquees: ["avis"] });
});
it("trois déplacements de la même section : un seul changement", () => {
  const att = [{ id: "1", geste: "section" as const, valeur: { action: "deplacer" as const, section: s("faq"), apres: s("hero") } }];
  expect(fusionner(att, "section", { action: "deplacer", section: s("faq"), apres: null })).toEqual({ retirer: ["1"], ajouter: true });
});
it("masquer puis afficher : aucun changement", () => {
  const att = [{ id: "2", geste: "section" as const, valeur: { action: "masquer" as const, section: s("avis") } }];
  expect(fusionner(att, "section", { action: "afficher", section: s("avis") })).toEqual({ retirer: ["2"], ajouter: false });
});
it("variable remise à sa valeur de départ : aucun changement", () => {
  const att = [{ id: "3", geste: "marque" as const, valeur: { variable: "--cx-bouton" as const, de: "#8C6E54", a: "#6F4E37" } }];
  expect(fusionner(att, "marque", { variable: "--cx-bouton", de: "#6F4E37", a: "#8C6E54" })).toEqual({ retirer: ["3"], ajouter: false });
});
it.each([
  ["section", { action: "deplacer", section: { id: "a\"b", nom: "x" }, apres: null }],
  ["section", { action: "neuve", description: "x".repeat(501), apres: null }],
  ["marque", { variable: "--cx-bouton", de: null, a: "red" }],
  ["marque", { variable: "--cx-police-titre", de: null, a: "Comic Sans" }],
  ["marque", { variable: "--cx-rayon", de: null, a: "33px" }],
  ["marque", { variable: "--cx-autre", de: null, a: "#000000" }],
  ["section", { action: "masquer", section: s("hero"), en_trop: 1 }],
  ["texte", { action: "masquer", section: s("hero") }],
])("valeur refusée %s %j", (g, v) => expect(lireValeur(g as Geste, v)).toBeNull());
```

- [ ] **Step 2 : lancer, voir échouer**

Run : `npx vitest run src/lib/maquette/gestes.test.ts`
Expected : FAIL, import introuvable.

- [ ] **Step 3 : implémenter `gestes.ts` et écrire la migration**

```sql
-- Sites v2, lot 2 (spec du 06/12, § Données) : le geste d'un changement et sa valeur structurée.
begin;
alter table public.cortex_maquette_commentaires
  add column if not exists geste text,
  add column if not exists valeur jsonb check (valeur is null or octet_length(valeur::text) <= 2048);
update public.cortex_maquette_commentaires
  set geste = case when avant is not null then 'texte' when cible is not null then 'element' else 'planche' end
  where geste is null;
alter table public.cortex_maquette_commentaires
  alter column geste set default 'planche',
  alter column geste set not null,
  add constraint cortex_maquette_commentaires_geste_check check (geste in ('texte','element','planche','section','marque','controle'));
commit;
```

- [ ] **Step 4 : lancer, voir passer**

Run : `npx vitest run src/lib/maquette/gestes.test.ts`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add src/lib/maquette/gestes.ts src/lib/maquette/gestes.test.ts supabase/migrations/20261221100000_cortex_sites_gestes.sql
git commit -m "feat(maquette): typed section and brand gestures, merge rules, preview plan, and their migration"
```

---

### Task 4: Changements portés par geste, et lignes envoyées

**Files :**
- Modify : `src/lib/maquette/corrections.ts`, `src/lib/maquette/commentaires.ts`, `src/app/(app)/assistant/maquette/[tache]/actions.ts`
- Test : `src/lib/maquette/corrections.test.ts` (créer s'il n'existe pas), `src/lib/maquette/commentaires.test.ts`

**Interfaces :**
- Consumes : `Geste`, `Valeur`, `lireValeur`, `libelleGeste`, `fusionner` (tâche 3).
- Produces :
  - `Commentaire` gagne `geste: Geste; valeur: Valeur | null`. Le select lit les deux colonnes ; une ligne sans `geste` (avant migration) est lue `planche`.
  - `texteCorrections(lignes: { fichier: string; texte: string; cible?: string | null; avant?: string | null; geste?: Geste; valeur?: Valeur | null }[], titres: Record<string, string>): string`
  - `ajouterGeste(u: string, tache: string, fichier: string, geste: "section" | "marque", valeur: unknown): Promise<Commentaire | null>`. La colonne `texte` reçoit `libelleGeste(valeur)`. Rend `null` quand la fusion annule le geste. Lève une erreur si `lireValeur` refuse. Sur une marque, remplace `de` par celui du plus ancien changement en attente sur la même variable.
  - `ajouterGesteAction(tache: string, fichier: string, geste: "section" | "marque", valeur: unknown): Promise<Reponse<Commentaire | null>>`, dans `executer`, comme les autres actions.

Lignes exactes (`ou` = `<titre> (<fichier>)`, `s` = `« <nom> » [<id>]`) :
- `${ou}, section ${s} : la placer après ${apres}.` (`apres` null : `: la placer en premier.`)
- `${ou}, section ${s} : la masquer.` / `: l'afficher.` / `: la dupliquer juste après.`
- `${ou}, section ${s} : la remplacer par la variante B (variantes/<id>/B.dc.html).`
- `${ou} : ajouter une section du type « <nom> » [<type id>] du catalogue après ${apres}, dessinée neuve pour cette niche.`
- `${ou} : ajouter une section neuve après ${apres} : <description sur une ligne>.`
- `Marque, --cx-bouton : #8C6E54 → #6F4E37, sur toutes les planches.` (`de` null : `Marque, --cx-bouton : #6F4E37, sur toutes les planches.`)

- [ ] **Step 1 : écrire les tests**
  - `texteCorrections` : une attente par forme de ligne ci-dessus, avec les valeurs exactes de la spec. Les 3 formes existantes restent inchangées.
  - `commentaires.test.ts`, sur le faux client du test existant :
    - un `deplacer` deux fois sur la même section laisse une seule ligne en attente ;
    - `masquer` puis `afficher` ne laisse aucune ligne, et `ajouterGeste` rend `null` ;
    - une valeur refusée lève l'erreur `Changement illisible.` et n'écrit rien ;
    - sur une marque, le `de` gardé est celui du premier changement.

- [ ] **Step 2 : lancer, voir échouer**

Run : `npx vitest run src/lib/maquette`
Expected : FAIL sur les nouvelles attentes.

- [ ] **Step 3 : implémenter.** `envoyerCorrections` passe `geste` et `valeur` à `texteCorrections`. Aucun autre changement de flux.

- [ ] **Step 4 : lancer, voir passer**

Run : `npx vitest run src/lib/maquette "src/app/(app)/assistant/maquette"`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add src/lib/maquette "src/app/(app)/assistant/maquette/[tache]/actions.ts"
git commit -m "feat(maquette): section and brand changes join the lot, merged, with the exact lines sent to Claude Code"
```

---

### Task 5: Messages du cadre et polices

**Files :**
- Modify : `src/lib/maquette/retravail.ts`, `src/lib/maquette/composants.ts`
- Test : `src/lib/maquette/retravail.test.ts`, `src/lib/maquette/composants.test.ts`

**Interfaces :**
- Consumes : `ID_SECTION`, `VARIABLES`, `POLICES`, `valeurDeMarque`, `Section` (tâche 3).
- Produces :
  - `lirePlan(data: unknown): Section[] | null`. Exige `{cortex:"plan", sections}`, ids sur `ID_SECTION` et uniques, `nom` chaîne non vide coupée à 60. Plus de 40 sections : les 40 premières.
  - `lireMarque(variables: unknown): Partial<Record<Variable, string>> | null`. Accepte un objet ne portant que des clés de `VARIABLES`, chaque valeur passant `valeurDeMarque`.
  - `valeurCss(variable: Variable, v: string): string`. Pour une police, `"<Famille>", <générique>`. Sinon `v`.
  - `RETRAVAIL`, côté cadre :
    - après `pret`, envoie `{cortex:"plan", sections}` : les `[data-section]` sans ancêtre `[data-section]`, dans l'ordre du document, `nom` pris dans `data-section-nom` ;
    - reçoit `apercu-plan` : à la première réception, pose un commentaire repère avant chaque section, puis remet les nœuds dans l'ordre demandé, chacun à la place d'un repère. `hidden` sur les masquées, retiré sur les autres. Ignore un id inconnu ;
    - reçoit `marque` : revalide nom et format dans le cadre, puis `document.documentElement.style.setProperty` ;
    - garde le filtre `e.source !== parent` existant.
  - `injecterComposants` ajoute, avant ses scripts, `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&family=Work+Sans:wght@400;600&family=Jost:wght@400;600&family=Lora:wght@400;600&family=Playfair+Display:wght@400;600&family=Cormorant:wght@400;600&display=swap">`.

- [ ] **Step 1 : vérifier les 6 familles.** Chacune doit exister dans Google Fonts **et** dans la bibliothèque de polices Shopify (MCP Shopify `search_docs_chunks` « font library »). Une famille absente de Shopify est remplacée par une famille du même genre, et le remplacement est noté dans la recette (tâche 2) et dans `POLICES`.

- [ ] **Step 2 : écrire les tests**
  - `lirePlan` :
    - un plan valide passe ;
    - 41 sections donnent 40 ;
    - un `nom` de 61 caractères est coupé à 60 ;
    - rendent `null` : un id `a"b`, un id en double, `sections` absent, `cortex:"autre"`.
  - `lireMarque` : passent un `#6F4E37` et `Lora` ; rendent `null` `--cx-autre`, `url(x)` et `40px`.
  - Script du cadre (patron `new Function("window","document","parent", RETRAVAIL)` du test existant) :
    - un document `header, [hero], [coffrets], [avis], footer` envoie le plan `hero, coffrets, avis` ;
    - `apercu-plan {ordre:["avis","hero","coffrets"], masquees:["coffrets"]}` donne l'ordre `header, avis, hero, coffrets(hidden), footer` ;
    - un second `apercu-plan` avec l'ordre d'origine remet tout, `hidden` retiré ;
    - un message venu d'une autre source est sans effet ;
    - `marque {"--cx-bouton":"#6F4E37"}` pose la propriété, `marque {"--cx-bouton":"red"}` ne pose rien.
  - `composants.test.ts` : le `<link>` Google Fonts est présent une seule fois et précède `__retravail.js`.

- [ ] **Step 3 : lancer, voir échouer**

Run : `npx vitest run src/lib/maquette/retravail.test.ts src/lib/maquette/composants.test.ts`
Expected : FAIL.

- [ ] **Step 4 : implémenter**

- [ ] **Step 5 : lancer, voir passer.** Même commande. Expected : PASS.

- [ ] **Step 6 : commit**

```bash
git add src/lib/maquette/retravail.ts src/lib/maquette/retravail.test.ts src/lib/maquette/composants.ts src/lib/maquette/composants.test.ts
git commit -m "feat(maquette): plan, plan preview and brand messages between Cortex and the board, with the six brand fonts"
```

---

### Task 6: Catalogue et marque de départ (serveur)

**Files :**
- Create : `src/lib/maquette/catalogue.ts`, `src/lib/maquette/marque.ts`, `src/lib/maquette/marque.test.ts`, `src/lib/maquette/catalogue.test.ts`

**Interfaces :**
- Consumes : `VARIABLES`, `valeurDeMarque` (tâche 3) ; `lireVaultSiExiste(chemin)` (`@/lib/vault/storage`) ; `lireObjetToile` (`@/lib/maquette/toile`).
- Produces :
  - `CATALOGUE = "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Sections (catalogue).md"`
  - `type TypeSection = { id: string; nom: string; role: string; disposition: string; vu: string }`
  - `lireCatalogue(md: string): TypeSection[]` (pur) : les lignes du tableau sous `## Types de section`, en-tête exacte de la tâche 2, ids valides et uniques. Toute ligne malformée est sautée.
  - `catalogueSections(): Promise<TypeSection[] | null>` (server-only) : `null` si le fichier manque.
  - `lireVariables(texte: string): Partial<Record<Variable, string>>` (pur) : `--cx-<nom>\s*:\s*([^;}\n]+)`. Une police `"Lora", serif` est ramenée à `Lora`. Seules les valeurs qui passent `valeurDeMarque` sont gardées.
  - `marqueDeDepart(espace: string, tache: string, version: number, niche: string): Promise<{ valeurs: Record<Variable, string>; source: "brief" | "planche" } | null>` (server-only).
    - Ordre de lecture : le BRIEF (`Niches/<niche>/BRIEF NICHE.md`) s'il porte les 7 variables, sinon `Accueil.dc.html` de la version.
    - `null` si aucune des deux sources ne porte les 7 variables valides. Jamais de mélange de sources, jamais de valeur inventée.

- [ ] **Step 1 : écrire les tests**
  - `lireCatalogue` : sur un tableau de 3 lignes dont une mal formée, rend 2 entrées. Un fichier sans le titre rend `[]`.
  - `lireVariables` : extrait les 7 variables d'un `:root{…}`. Ignore `--cx-bouton: red`. Ramène `"Playfair Display", serif` à `Playfair Display`.
  - `marqueDeDepart`, sources simulées comme dans `commentaires.test.ts` :
    - un BRIEF complet donne `source: "brief"` ;
    - un BRIEF à 6 variables avec une planche complète donne `source: "planche"` ;
    - sans rien de complet : `null`.

- [ ] **Step 2 : lancer, voir échouer**

Run : `npx vitest run src/lib/maquette/catalogue.test.ts src/lib/maquette/marque.test.ts`
Expected : FAIL.

- [ ] **Step 3 : implémenter.** Puis vérifier le vrai catalogue de la tâche 2 avec `npx tsx -e 'import {lireCatalogue} from "./src/lib/maquette/catalogue"; import {readFileSync} from "fs"; console.log(lireCatalogue(readFileSync(process.env.HOME+"/Documents/Ecom Brain/03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Sections (catalogue).md","utf8")).length)'`.
  Expected : le nombre de lignes du tableau (12 à 20).

- [ ] **Step 4 : lancer, voir passer**

Run : `npx vitest run src/lib/maquette`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add src/lib/maquette/catalogue.ts src/lib/maquette/catalogue.test.ts src/lib/maquette/marque.ts src/lib/maquette/marque.test.ts
git commit -m "feat(maquette): read the section type catalogue and the starting brand values, brief first then the board"
```

---

### Task 7: Onglets de l'atelier et onglet Sections

**Files :**
- Create : `src/app/(app)/sites/[niche]/atelier.ts` (chargement serveur commun)
- Create : `src/app/(app)/sites/[niche]/OngletsAtelier.tsx`
- Create : `src/app/(app)/sites/[niche]/sections/page.tsx`, `src/app/(app)/sites/[niche]/sections/VueSections.tsx`, `src/app/(app)/sites/[niche]/sections/VueSections.test.tsx`
- Modify : `src/app/(app)/sites/[niche]/page.tsx` (charge via `atelier.ts`, passe les onglets dans `bandeau`)
- Modify : `src/app/(app)/assistant/maquette/[tache]/Toile.tsx` (exporter `useJeton`, sans autre changement)

**Interfaces :**
- Consumes : `estSlug` (`../demande`), `etatSite`, `chargerToile`, `listerCommentaires`, `ajouterGesteAction`, `planDepuisGestes`, `lirePlan`, `catalogueSections`, `Onglets` / `ItemNav` (`@/components/ui`).
- Produces :
  - `chargerAtelier(niche: string, tacheDemandee: unknown): Promise<{ n: Niche; e: EtatSite; lignes: LigneSite[]; tache: string | null; d: DonneesToile | null }>`. Fait ce que fait la page `[niche]` du lot 1, extrait tel quel. `notFound()` sur un slug refusé ou une niche absente.
  - `ongletsAtelier(niche: string, tache: string, actif: "retravailler" | "sections" | "marque"): ItemNav[]`. Chaque `href` garde `?tache=`. Rendu par `OngletsAtelier`, sous l'en-tête.
  - `VueSections({ tache, version, planches, commentaires, catalogue, variantes, jeton })`, composant client :
    - `planches` : les 5 pages ordinateur présentes dans la version ;
    - `variantes` : tâche 9, `[]` jusque-là ;
    - un sélecteur de page, la planche dans un cadre (même `src` à jeton que `PlancheVivante`), la liste des sections à gauche et les changements à droite (`CommentairesVue`) ;
    - sur `plan` (relu par `lirePlan`) : affiche la liste et renvoie `apercu-plan`, calculé par `planDepuisGestes` à partir des changements de section en attente sur cette planche ;
    - gestes : glisser (HTML5 natif, comme `Fils.tsx`), flèches haut et bas sur la ligne choisie, « Masquer » / « Afficher », « Dupliquer », « 3 variantes » (désactivé jusqu'à la tâche 9), « Ajouter une section » (catalogue ou neuve, 500 caractères) ;
    - chaque geste appelle `ajouterGesteAction` puis rafraîchit.
  - `ListeSections({ sections, gestes })` (pur, testé) : ordre de `planDepuisGestes`, puis les badges « masquée », « dupliquée au prochain envoi », « variante B au prochain envoi » et « ajout au prochain envoi ».

Textes fixés :
- aucun `plan` reçu 5 s après `pret` : « Cette version n'a pas de sections repérées : la prochaine en aura. » ;
- catalogue `null` : « Catalogue des sections absent du vault. » ;
- onglets : « Retravailler », « Sections », « Marque » (Marque arrive à la tâche 8 ; jusque-là, seulement les deux premiers).

- [ ] **Step 1 : écrire les tests**
  - `ongletsAtelier("plaid", "t2", "sections")` : 2 items (3 après la tâche 8). Les `href` sont `/sites/plaid?tache=t2` et `/sites/plaid/sections?tache=t2`. Seul Sections est actif.
  - `ListeSections` sur `[hero, coffrets, avis]` avec les gestes `masquer avis`, `deplacer avis après hero` et `dupliquer coffrets` : rend `hero, avis (masquée), coffrets (dupliquée au prochain envoi)`. Le nom est échappé : un `nom` `<b>x</b>` apparaît comme `&lt;b&gt;`.
  - `VueSections` rendu sans plan reçu : aucune liste, le bouton « 3 variantes » est désactivé.

- [ ] **Step 2 : lancer, voir échouer**

Run : `npx vitest run "src/app/(app)/sites"`
Expected : FAIL.

- [ ] **Step 3 : implémenter.** Sur la page Sections sans tâche : le même écran « Pas encore de maquette » que `[niche]`, sans onglets.

- [ ] **Step 4 : lancer, voir passer, typer**

Run : `npx vitest run "src/app/(app)/sites" && npx tsc --noEmit`
Expected : PASS, 0 erreur.

- [ ] **Step 5 : commit**

```bash
git add "src/app/(app)/sites" "src/app/(app)/assistant/maquette/[tache]/Toile.tsx"
git commit -m "feat(sites): workshop tabs and the Sections tab, reorder, hide, duplicate and add with an instant preview"
```

---

### Task 8: Onglet Marque, et le BRIEF suit la validation

**Files :**
- Create : `src/app/(app)/sites/[niche]/marque/page.tsx`, `src/app/(app)/sites/[niche]/marque/VueMarque.tsx`, `src/app/(app)/sites/[niche]/marque/VueMarque.test.tsx`
- Modify : `src/app/(app)/sites/[niche]/OngletsAtelier.tsx` (3e onglet), `src/lib/relais/metiers.ts` (consigne du métier `code`)

**Interfaces :**
- Consumes : `chargerAtelier`, `ongletsAtelier` (tâche 7), `marqueDeDepart` (tâche 6), `VARIABLES`, `POLICES`, `valeurCss`, `ajouterGesteAction`.
- Produces : `VueMarque({ tache, fichier, depart, commentaires, jeton })`, composant client.
  - `fichier` = `Accueil.dc.html`.
  - `depart` = le retour de `marqueDeDepart`.
  - Contrôles :
    - 4 couleurs (`<input type="color">` plus un champ texte `#RRGGBB`) ;
    - 2 listes de 6 polices ;
    - un curseur pour l'arrondi, de 0 à 32 px.
  - Chaque modification envoie `marque` au cadre (valeurs passées par `valeurCss`). « Avant / Après » envoie les valeurs de départ, puis les valeurs modifiées.
  - « Ajouter au lot » appelle `ajouterGesteAction(tache, fichier, "marque", {variable, de, a})` une fois par variable modifiée. Le bouton est désactivé tant que rien ne change.
  - Les valeurs en attente dans le lot sont reprises au chargement.

Textes fixés :
- `depart` null : « Cette version n'a pas de variables de marque : la prochaine en aura. », et aucun contrôle ;
- source : « Valeurs de départ lues dans le BRIEF. » ou « Valeurs de départ lues dans la planche. ».

Consigne `code`, ligne ajoutée telle quelle : « Avant de coder le thème, recopie les 7 variables `--cx-*` de la version validée dans `Niches/<niche>/BRIEF NICHE.md`, section direction artistique, une ligne `--cx-nom: valeur` chacune. »

- [ ] **Step 1 : écrire les tests**
  - `VueMarque` avec `depart` null : la phrase, aucun `<input>`.
  - Avec `depart` complet : 4 champs couleur, 2 `<select>` de 6 options dans l'ordre de `POLICES`, un `<input type="range" min="0" max="32">`, et « Ajouter au lot » désactivé.
  - `ongletsAtelier(…, "marque")` : 3 items, Marque actif.
  - La consigne `code` contient « recopie les 7 variables ».

- [ ] **Step 2 : lancer, voir échouer**

Run : `npx vitest run "src/app/(app)/sites" src/lib/relais/metiers`
Expected : FAIL.

- [ ] **Step 3 : implémenter**

- [ ] **Step 4 : lancer, voir passer.** Même commande, plus `npx tsc --noEmit`. Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add "src/app/(app)/sites" src/lib/relais/metiers.ts
git commit -m "feat(sites): Brand tab with live preview and before/after; the code task copies the validated values into the brief"
```

---

### Task 9: Variantes d'une section

**Files :**
- Modify : `src/lib/relais/chantiers.ts` (`Metier`, `Chantier`, `METIERS_LIBELLES`)
- Modify : `src/lib/relais/metiers.ts` (`METIERS.variantes`)
- Modify : `src/lib/relais/taches.ts:291` (`maquette: {version}` pour `variantes` aussi)
- Modify : `src/lib/relais/maquette-fichiers.ts` (`versionDeMaquette`, `cheminToile`)
- Create : `src/lib/relais/variantes.ts`, `src/lib/relais/variantes.test.ts`
- Modify : `src/app/(app)/sites/[niche]/sections/` (page, `VueSections`, une action)

**Interfaces :**
- Consumes : `proposerChantier(u, fil, type, niche, params)`, `confirmerTache(u, id)`, `chantiersDe(u, {niche})`, `lireTache`, `fichiersVersion`, `signerJeton`, `pretePourMaquette` (`metiers.ts`), `Section`, `ID_SECTION`.
- Produces :
  - `Metier` gagne `"variantes"`.
  - `Chantier` gagne `section?: { tache: string; version: number; planche: string; id: string; nom: string }`.
  - `METIERS_LIBELLES.variantes = { nom: "Variantes de section", bouton: null, corriger: "Refaire les variantes", titre: (c) => \`Variantes de « ${c.section?.nom} »\` }`.
  - `consigneVariantes(c: Chantier): string`, dans `variantes.ts`, texte exact :
    > `Variantes de section, niche <niche>, maquette v<version> : planche <planche>, section « <nom> » [<id>]. Suis la recette 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant).md, § 5 Variantes d'une section : trois planches A, B et C de cette seule section dans Niches/<niche>/maquette/v<version>/variantes/<id>/, vérifiées avec --variantes <id>, capturées, puis copiées avec leurs captures dans $CORTEX_RELAIS_SORTIE.`
  - `METIERS.variantes` (`DefMetier`) :
    - `prete` = `pretePourMaquette` ;
    - `consigne` = `consigneVariantes` ;
    - `versionSuivante` = `maxVersion("variantes")` ;
    - `nouveau` = `{ type: "variantes", niche, version, section: p.section }` ;
    - `vue` à la manière de `releve` ;
    - `enfant: null`.
  - `cheminToile(c, "variantes")` n'accepte que `/^[ABC]\.(dc\.html|webp)$/`. `versionDeMaquette` accepte `variantes` (genre `"variantes"`).
  - `variantesEnCours(lignes: LigneSite[], tache: string, section: string): LigneSite | null` (pur) : la dernière tâche `variantes` vivante de cette section de cette maquette.
  - `lancerVariantesAction(tache: string, planche: string, section: Section): Promise<Reponse<{ id: string }>>` :
    - valide l'UUID, la planche (`.dc.html` de la version, hors `Mobile`) et la section (`ID_SECTION`, nom de 1 à 60 caractères) ;
    - refuse avec « Les variantes de cette section sont déjà en cours. » si `variantesEnCours` trouve une tâche ;
    - refuse avec « Maquette sans fil de l'Assistant. » si `DonneesToile.fil` est `null` ;
    - sinon `proposerChantier(u, filDeLaMaquette, "variantes", niche, { section: { tache, version, planche, id, nom } })`, puis `confirmerTache`.
  - `VueSections`, pour la section choisie :
    - la dernière tâche `variantes` de cette section : en cours, « Claude Code dessine 3 variantes » ;
    - finie : les captures `A|B|C.webp` présentes, signées pour la tâche `variantes` et sa version ;
    - « Prendre A/B/C » ajoute un geste `variante` avec la `tache` des variantes ;
    - « 3 autres » relance ;
    - moins de 3 captures reçues : « <k> captures sur 3 reçues », seules celles reçues sont proposées.

- [ ] **Step 1 : écrire les tests**
  - `consigneVariantes` contient le chemin du dossier et `--variantes coffrets`.
  - `cheminToile("B.webp", "variantes")` et `cheminToile("A.dc.html", "variantes")` passent ; `D.webp`, `canvas.json`, `../A.webp` et `img/x.png` rendent `null`.
  - `variantesEnCours` : une tâche `en_cours` de la même section la rend ; une tâche `finie`, ou une autre section, ou une autre maquette, rend `null`.
  - L'action, sur le faux client des tests relais existants (`releve.test.ts`) : le premier appel crée une tâche, le second rend l'erreur exacte et ne crée rien.
  - `taches.ts` : une tâche `variantes` prise par l'appareil porte `maquette: { version }` (patron de `releve.test.ts:84`).

- [ ] **Step 2 : lancer, voir échouer**

Run : `npx vitest run src/lib/relais "src/app/(app)/sites"`
Expected : FAIL.

- [ ] **Step 3 : implémenter.** `npx tsc --noEmit` signale chaque `Record<Metier, …>` à compléter ; les compléter tous.

- [ ] **Step 4 : lancer, voir passer**

Run : `npx vitest run && npx tsc --noEmit`
Expected : tout PASS, 0 erreur.

- [ ] **Step 5 : commit**

```bash
git add src/lib/relais "src/app/(app)/sites"
git commit -m "feat(sites): three variants of a section drawn by Claude Code, shown as captures, one to pick into the lot"
```

---

### Task 10: Vérification, relecture, mise en ligne

- [ ] **Step 1 : tout lancer**

Run : `npx vitest run && npx eslint "src/app/(app)/sites" src/lib/maquette src/lib/relais && npx next build`
Expected : tout passe.

- [ ] **Step 2 : e2e hébergé.** Ajouter à `e2e/heberge/sites.spec.ts` :
  - un client neuf sans maquette voit l'écran « Pas encore de maquette » sur `/sites/<niche>/sections` et `/marque`, sans onglets ;
  - `/sites/Plaid/sections` affiche la page introuvable.

  Puis : `NEXT_PUBLIC_SUPABASE_URL=http://127.0.0.1:3230 NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_faux_cortex npx next build && npx playwright test --project=heberge e2e/heberge/sites.spec.ts`
  Expected : PASS. Puis `npx next typegen`.

- [ ] **Step 3 : relecture de branche** par un relecteur neuf, sur Sonnet (règle de budget de Raji), avec le diff `origin/main...sites-v2-lot2`, la spec, ce plan et sa Review Focus.

- [ ] **Step 4 : sur GO de Raji**, dans cet ordre :
  1. pousser la migration (`supabase db push` depuis le dépôt lié, mémoire « Assistant 100 % ») ;
  2. puis la chaîne du lot 1, toute en `&&` : fetch, ancêtre, push sur main, `git archive`, `vercel deploy --prod --archive=tgz` avec le lien `~/Documents/ecom-cockpit-cerveau/.vercel/project.json` (mémoire « deploy »).

- [ ] **Step 5 : contrôle de Raji en prod**, sur la niche plaid (dernière version) :
  - les onglets ;
  - la liste des sections, qui ne paraît que sur une version faite après la tâche 2 ;
  - un déplacement visible tout de suite ;
  - un changement de couleur visible tout de suite ;
  - « Envoyer » qui lance la v+1 ;
  - « 3 variantes ».

  Une version faite avant la tâche 2 doit afficher les deux phrases « pas encore » : c'est attendu.

- [ ] **Step 6 : fermer.** `pgrep -fl ~/Dev/cortex-chantiers/sites-v2-lot2` vide, puis `git worktree remove --force` et `git branch -d sites-v2-lot2`. Noter le commit en prod dans la mémoire `cortex-sites-v2-maquette`.

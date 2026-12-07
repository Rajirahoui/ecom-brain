# Cortex Sites v2, lot 6 (Image du site) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** sur Mes sites, la carte d'une niche dont le store existe montre le haut de la page d'accueil du site (en-tête et premier bloc), pris par Claude Code dans le Chrome du relais, au lieu d'un cadre vide.

**Architecture :**
- **Vault.** `maquette_store.py capturer-site <url> --port 9444 --sortie <fichier.webp>` ouvre un onglet dans le Chrome du relais déjà lancé (session admin Shopify), prend 1440 × 900 en webp de 1 Mo au plus, masque le bandeau de cookies Shopify sans l'accepter, puis referme l'onglet. Sur la page de mot de passe, il sort en code 3 sans rien écrire.
- **Relais.** Nouveau métier `capture_site` : une tâche dans son propre fil, comme `boutiques_meta`. Sa consigne lance la commande et dépose `site.webp` dans `$CORTEX_RELAIS_SORTIE/toile/`.
  - Le Mac envoie déjà `toile/` dès que la tâche servie porte `maquette: { version }` (`taches.ts:291`, `scripts/cortex-etat.mjs:2712`). Côté serveur, il suffit d'ajouter le type à cette liste et d'accepter `site.webp` dans `cheminToile`. Aucun changement sur le Mac.
  - `publier_theme` et `mise_en_ligne` finissent par la même prise.
- **Carte.** `imageSite` lit la dernière `site.webp` d'une tâche finie de la niche, la sert par la route à jeton des vignettes (`/api/maquette/<jeton>/site.webp`) et dit l'état de la dernière prise. La carte montre l'image du site, sinon la vignette de la maquette, sinon le cadre vide.

**Tech Stack :**
- Cortex : Next.js App Router, TypeScript, Vitest (`renderToStaticMarkup`, `fauxHeberge`), Playwright (banc hébergé).
- Vault : Python 3 stdlib, `_Scripts/cdp_headless.py` (client CDP maison).

**Spec :** `docs/superpowers/specs/2026-12-06-cortex-sites-v2-design.md` (vault Ecom Brain), § Le design 9 (Image du site) et § Lots point 6. L'approche (la capture par le Mac) a été choisie par Raji le 07/12, après le relevé des deux stores :
- Calinuage est public, sans image de partage ;
- Douce Veillée est sous mot de passe ;
- Shopify refuse le cadre (`frame-ancestors 'none'`).

## Écarts avec la spec, tranchés ici

1. **La date affichée** est le `fini_le` de la tâche qui a déposé l'image, et non l'heure exacte de la prise. L'écart est de quelques minutes.
2. **Prise ratée.** Est ratée la dernière tâche `capture_site` de la niche (version la plus haute, annulées ignorées) qui a fini sans `site.webp`, ou qui s'est arrêtée (échec, arrêt, expirée, interrompue). Une publication qui finit sans image ne dit rien sur la carte : la publication, elle, a réussi.
3. **L'URL est figée à la proposition** dans `chantier.capture.url` : `https://<domaine public>/` (`domainePublic`), sinon `https://<myshopify>/`. La consigne n'accepte qu'une URL `^https://[a-z0-9.-]+/$`.
4. **Le bandeau de cookies** est masqué par style (`[id^="shopify-pc__"]`), jamais accepté : Clarity ne compte pas la visite de Raji.
5. **Mac hors ligne.** Le bouton reste visible et le clic rend la phrase du voyant. Un voyant sur chaque carte répéterait la même phrase sur toute la grille.
6. **Double tap.** Le contrôle « déjà en cours » se fait avant la proposition, puis se relit après coup : la plus ancienne tâche vivante gagne et l'autre s'annule. C'est le correctif du mineur 5 du lot 5 (`publication.ts`).

## Global Constraints

- **Dépôts.**
  - Cortex : `~/Documents/ecom-cockpit`, base `origin/main` (06da4c1 ou plus récent). Worktree `~/Dev/cortex-chantiers/sites-v2-lot6`, branche `sites-v2-lot6`, `npm ci` dedans.
  - Vault : `~/Documents/Ecom Brain`, branche courante. Ne commiter que les fichiers de ce plan : `git add` fichier par fichier, et le hunk seul si le fichier porte d'autres changements de Raji.
- **Aucune migration.** `chantier` est en jsonb : `capture` y entre sans migration.
- **Copie visible.** « Claude Code », jamais « Mac », « relais » ni « ordinateur ». Pas de tiret cadratin. Dates à la française, en jour de Paris.
- **Phrases fixées (zéro faux état)** :
  - « Prendre l'image du site » ;
  - « Reprendre l'image » ;
  - « Image du JJ/MM » ;
  - « Claude Code prend l'image du site. » ;
  - « La dernière prise de l'image s'est arrêtée. » ;
  - « L'image du site est déjà en cours. » ;
  - « Niche inconnue. » ;
  - « Store pas relié à Cortex : relie-le dans Réglages. » ;
  - « Claude Code n'est pas connecté : <libellé du voyant>. » ;
  - « Session expirée : reconnecte-toi. » ;
  - titre de tâche « Image du site · <niche> », fil « Image du site · <marque, sinon label> », étape de carte « Prend l'image du site ».
- **Valeurs fixées** : fichier `site.webp`, 1440 × 900, dpr 1, qualité webp 80, 70, 60 puis 50, jusqu'à 1 Mo au plus. Port 9444. Rendu attendu 10 s au plus (la boucle existante de `capturer`).
- **Codes de sortie de `capturer-site`**, avec leurs messages :

  | Code | Cas | Message |
  |---|---|---|
  | 0 | image écrite | `site.webp : 1440×900, <N> Ko` |
  | 2 | URL refusée | « URL refusée : https seulement. » |
  | 3 | page de mot de passe | « Page de mot de passe : tape le mot de passe du store dans ce Chrome, puis relance. » |
  | 4 | Chrome absent | « Chrome du relais absent sur le port <N>. » |
  | 5 | trop lourde | « Image trop lourde : plus de 1 Mo même en qualité 50. » |

- **HALAL.** Aucune image n'est créée : la prise montre le store tel qu'il est, déjà passé par le gate. Rien n'est écrit dans un store ni dans le vault par `capture_site`.

## Review Focus

1. **Prise ratée** : mot de passe non passé, Chrome absent, image trop lourde, tâche arrêtée. Aucune `site.webp` n'est déposée. La carte dit « La dernière prise de l'image s'est arrêtée. » et garde l'image d'avant avec sa propre date. Jamais « en cours » figé sur une tâche finie. Tests aux tâches 4 et 5.
2. **Image plus ancienne qu'une publication récente sans image** : la date affichée est celle de l'image, jamais celle de la publication. Test à la tâche 4.
3. **Double tap sur « Prendre l'image du site »** : une seule tâche vivante. Test à la tâche 4.
4. **Action forgée** : niche inconnue, `../x`, niche sans store, domaine hors motif. Refus avec la phrase, aucune tâche, jamais une URL non https ni un guillemet dans la consigne. Tests aux tâches 2 et 4.
5. **Fichier déposé hors `site.webp`** par une tâche `capture_site`, `publier_theme` ou `mise_en_ligne` (planche, json, `../`) : refusé au dépôt. La tâche de code n'accepte toujours que `perf.json`. Test à la tâche 2.

---

### Task 1 : `capturer-site` dans le vault

**Files :**
- Modify : `_Scripts/cdp_headless.py` (classe `Chrome`)
- Modify : `_Scripts/maquette_store.py` (fonction `capturer`, `main`)
- Test : `_Scripts/test_maquette_store.py`

**Interfaces :**
- Produces : `python3 _Scripts/maquette_store.py capturer-site "<url>" --port 9444 --sortie "<fichier.webp>"`, codes de sortie et messages des Global Constraints. `m.url_site(u: str) -> str | None`, `m.est_mot_de_passe(chemin: str) -> bool`, `Chrome.attacher(port) -> Chrome`, `Chrome.fermer()`.

- [ ] **Step 1 : écrire les tests qui échouent**

```python
SCRIPT = str(Path(__file__).with_name("maquette_store.py"))

def test_url_site():
    for u in ["http://calinuage.com/", "javascript:1", "//x.com/", "https://", "file:///etc/passwd", 'https://x.com/"; rm -rf /', "https://x.com/\nA"]:
        assert m.url_site(u) is None, u
    assert m.url_site("https://calinuage.com") == "https://calinuage.com/"
    assert m.url_site(" https://Calinuage.com/ ") == "https://calinuage.com/"

def test_est_mot_de_passe():
    assert m.est_mot_de_passe("/password") and m.est_mot_de_passe("/password/")
    assert not m.est_mot_de_passe("/") and not m.est_mot_de_passe("/products/password")

def test_capturer_site_sans_chrome():
    with tempfile.TemporaryDirectory() as d:
        sortie = Path(d) / "site.webp"
        sortie.write_bytes(b"vieux")  # jamais une image périmée laissée derrière
        r = subprocess.run([sys.executable, SCRIPT, "capturer-site", "http://x.com/", "--sortie", str(sortie)], capture_output=True, text=True)
        assert r.returncode == 2 and "URL refusée : https seulement." in r.stdout
        port = m._port_libre()
        r = subprocess.run([sys.executable, SCRIPT, "capturer-site", "https://x.com/", "--port", str(port), "--sortie", str(sortie)], capture_output=True, text=True)
        assert r.returncode == 4 and f"Chrome du relais absent sur le port {port}." in r.stdout
        assert not sortie.exists()
```

- [ ] **Step 2 : les lancer**

Run : `python3 _Scripts/test_maquette_store.py`
Expected : FAIL sur `url_site` (AttributeError) ; les 53 tests existants passent.

- [ ] **Step 3 : implémenter**
- **`cdp_headless.py`.**
  - `Chrome.attacher(port)` (classmethod) ne lance aucun processus (`proc = None`). Il crée un onglet par `PUT http://127.0.0.1:<port>/json/new?about:blank` (délai de 5 s), puis se connecte au `webSocketDebuggerUrl` de l'onglet. Il lève `ConnectionError` si le port ne répond pas.
  - `fermer()` : pour un onglet attaché, `GET /json/close/<id>` (erreurs ignorées) ; jamais le processus d'un Chrome qu'on n'a pas lancé. Pour un Chrome lancé, le comportement actuel ne change pas.
- **`maquette_store.py`.**
  - Extraire la boucle d'attente du rendu de `capturer` en `_attendre_rendu(chrome)`, sans changer son comportement.
  - `url_site` : `strip()`, minuscules, `https://` seulement, hôte `^[a-z0-9.-]+$`, aucun chemin, et `/` final ajouté.
  - `capturer_site(url, sortie, port) -> int`, dans l'ordre :
    1. effacer `sortie` ;
    2. `attacher(port)` ;
    3. `emulate(1440, 900, dpr=1, mobile=False)`, `goto(url, wait=1.0)`, `_attendre_rendu` ;
    4. si `est_mot_de_passe(location.pathname)`, sortir en 3 ;
    5. masquer `[id^="shopify-pc__"]` (`display: none !important`), puis `scrollTo(0, 0)` ;
    6. `_webp(chrome, 1440, 900, q)` pour q = 80, 70, 60, 50, jusqu'à 1 Mo au plus (constante `SITE_MAX_OCTETS`), sinon sortir en 5 ;
    7. `fermer()` dans un `finally`.
  - Sous-commande `capturer-site` : argument `url`, `--port` (entier, 9444 par défaut), `--sortie` (obligatoire).

- [ ] **Step 4 : relancer**

Run : `python3 _Scripts/test_maquette_store.py`
Expected : tout passe.

- [ ] **Step 5 : essai réel, si le Chrome du relais tourne**

Run : `curl -s http://127.0.0.1:9444/json/version`, puis s'il répond : `python3 _Scripts/maquette_store.py capturer-site "https://calinuage.com/" --port 9444 --sortie <scratchpad>/site.webp`.
Expected : code 0 et `site.webp : 1440×900, <N> Ko`. Ouvrir l'image avec Read : l'en-tête de Calinuage est visible, sans bandeau de cookies, et l'onglet est refermé (`/json/list` n'a pas d'onglet en plus). Si le port ne répond pas : ligne de ledger « essai réel non fait ».

- [ ] **Step 6 : commit (vault)**

```bash
git add _Scripts/cdp_headless.py _Scripts/maquette_store.py _Scripts/test_maquette_store.py
git commit -m "feat(scripts): maquette_store capturer-site, the top of a store's home page from the relay Chrome"
```

### Task 2 : métier `capture_site`, dépôt de `site.webp`

**Files :**
- Modify : `src/lib/relais/chantiers.ts` (`Metier`, `Chantier`, `METIERS_LIBELLES`)
- Create : `src/lib/relais/capture-site.ts`
- Modify : `src/lib/relais/metiers.ts` (déf `captureSite`, `METIERS`)
- Modify : `src/lib/relais/taches.ts:291` (liste des types qui envoient `toile/`)
- Modify : `src/lib/relais/maquette-fichiers.ts` (`Genre`, `cheminToile`, `versionDeMaquette`)
- Modify : `src/lib/relais/carte.ts:157` (libellé de l'étape)
- Modify : `src/app/(app)/assistant/CarteMetier.tsx:296` (`capture_site: null`)
- Test : `src/lib/relais/capture-site.test.ts` (nouveau), plus les tests existants de `maquette-fichiers`, `carte`, `metiers` et de la forme servie au Mac (`grep -rln "maquette: { version" src/lib/relais/*.test.ts`)

**Interfaces :**
- Produces :
  - `FICHIER_SITE = "site.webp"` ;
  - `ligneCapture(url: string): string`, la ligne de commande exacte : `python3 _Scripts/maquette_store.py capturer-site "<url>" --port 9444 --sortie "$CORTEX_RELAIS_SORTIE/toile/site.webp"` ;
  - `URL_CAPTURE = /^https:\/\/[a-z0-9.-]+\/$/` ;
  - `consigneCapture(c: Chantier): string` ;
  - `Chantier.capture?: { url: string }` ;
  - `METIERS.capture_site`.

- [ ] **Step 1 : écrire les tests qui échouent**
  - **`capture-site.test.ts`.**
    - La consigne d'un chantier `{ type: "capture_site", niche: "doudou-peluche", version: 2, capture: { url: "https://calinuage.com/" } }` contient `ligneCapture("https://calinuage.com/")`, la ligne « Page de mot de passe : tape le mot de passe du store dans ce Chrome, puis relance une fois. » et « N'écris rien dans le vault ni dans un store. ».
    - Elle ne contient ni « Mac » ni « — ».
    - `consigneCapture` lève sur `capture.url` = `https://x.com/" ; rm -rf ~`, `http://x.com/` ou absent.
  - **`maquette-fichiers`.**
    - `cheminToile("site.webp", g)` rend `"site.webp"` pour g = `capture_site`, `publier_theme` et `mise_en_ligne`.
    - Pour ces trois genres, `cheminToile` rend null sur `"Accueil.dc.html"`, `"perf.json"`, `"../site.webp"` et `"img/site.webp"`.
    - `cheminToile("site.webp", "code")` reste null.
  - **Forme servie au Mac** : une tâche `capture_site` v3 porte `maquette: { version: 3 }`, comme `publier_theme` et `mise_en_ligne`.
  - **`carte`** : l'étape Bash `python3 _Scripts/maquette_store.py capturer-site "https://calinuage.com/" --port 9444 --sortie x` se lit « Prend l'image du site ». `maquette_store.py capturer dossier` se lit toujours « Capture la maquette ».
  - **`metiers`** (dans `avecSessionVerifiee`, comme le describe `publier_theme`) :
    - `prete` sur une niche sans `store_url` rend « Store pas relié à Cortex : relie-le dans Réglages. » ;
    - `nouveau("vivant", { url: "https://x.com/" }, [])` rend `{ type: "capture_site", niche: "vivant", version: 1, capture: { url: "https://x.com/" } }` ;
    - titre « Image du site · vivant ».

- [ ] **Step 2 : les lancer**

Run : `npx vitest run src/lib/relais`
Expected : FAIL sur les nouveaux cas (module absent, genres refusés) ; les anciens passent.

- [ ] **Step 3 : implémenter**
  - **`METIERS_LIBELLES.capture_site`** : `{ nom: "Image du site", bouton: null, corriger: "Reprendre l'image", titre: (c) => \`Image du site · ${c.niche}\` }`.
  - **`consigneCapture`**, une ligne par point :
    - l'objectif (le haut de l'accueil de la niche, vu sur ordinateur) ;
    - « Méthode : Chrome du relais (port 9444, session admin Shopify ouverte). » ;
    - `ligneCapture(url)` ;
    - la ligne du mot de passe ;
    - « Une autre erreur : arrête-toi et dis-la. » ;
    - « Jamais : fermer ce Chrome, accepter le bandeau de cookies, toucher aux préférences du store. » ;
    - « N'écris rien dans le vault ni dans un store. » ;
    - « Livrable : la ligne rendue par la commande, ou la raison. ».
  - **Déf `captureSite`**, sur le modèle de `boutiquesMeta` :
    - `prete` : niche connue avec `storeUrl` ;
    - `nouveau` : met `capture: { url: String(p.url) }` dans le chantier ;
    - `enfant: null`.
  - **`maquette-fichiers`** : les trois genres n'acceptent que `FICHIER_SITE`. Le message de `versionDeMaquette` cite l'image du site.

- [ ] **Step 4 : relancer**

Run : `npx vitest run src/lib/relais "src/app/(app)/assistant"`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add src/lib/relais/chantiers.ts src/lib/relais/capture-site.ts src/lib/relais/capture-site.test.ts src/lib/relais/metiers.ts src/lib/relais/taches.ts src/lib/relais/maquette-fichiers.ts src/lib/relais/carte.ts "src/app/(app)/assistant/CarteMetier.tsx" <tests touchés>
git commit -m "feat(relais): capture_site job, site.webp accepted from capture, publish and go-live tasks"
```

### Task 3 : la prise à la fin des publications

**Files :**
- Modify : `src/lib/relais/publication.ts` (`consignePublication`)
- Modify : `src/lib/relais/mise-en-ligne.ts` (`consigneMiseEnLigne`)
- Test : `src/lib/relais/publication.test.ts`, et le test de `consigneMiseEnLigne` (`grep -rln consigneMiseEnLigne src/lib/relais/*.test.ts`)

**Interfaces :**
- Consumes : `ligneCapture` (tâche 2).

- [ ] **Step 1 : écrire les tests qui échouent**
  - **`consignePublication`** (retouche et retour) contient « 4. Image du site, après le 3 : » suivi de `ligneCapture("https://<domaine principal lu par get-shop-info>/")`, puis « Ratée : dis-le, la publication reste faite. ». La ligne « Livrable » reste la dernière.
  - **`consigneMiseEnLigne`** contient « Après le 3, l'image du site : » suivi de la même ligne, puis « Ratée : dis-le, la mise en ligne reste faite. ».
  - L'empreinte sha256 de `consigneCode` (lot 5) ne change pas.

- [ ] **Step 2 : les lancer**

Run : `npx vitest run src/lib/relais`
Expected : FAIL sur les deux consignes.

- [ ] **Step 3 : implémenter.** Ajouter les lignes, sans changer les autres. `ligneCapture` accepte ce gabarit tel quel : seule `consigneCapture` valide l'URL.

- [ ] **Step 4 : relancer**

Run : `npx vitest run src/lib/relais`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add src/lib/relais/publication.ts src/lib/relais/mise-en-ligne.ts <tests touchés>
git commit -m "feat(relais): publishing a theme and going live end with the site image"
```

### Task 4 : lire l'image, lancer la prise

**Files :**
- Create : `src/lib/sites/image-site.ts` (`import "server-only"`)
- Test : `src/lib/sites/image-site.test.ts`

**Interfaces :**
- Consumes : `FICHIER_SITE` (tâche 2), `fichiersVersion` (`@/lib/maquette/toile`), `signerJeton` (`@/lib/maquette/jeton`), `domainePublic` (`@/lib/domainePublic`), `hote` (`@/lib/stores`), et dans `@/lib/relais/taches` : `chantiersDe`, `proposerChantier`, `confirmerTache`, `annulerTache`, `lireVoyantMac`.
  - Aussi : `nouveauFil`, `creerFil`, `supprimerFils` (`@/lib/assistant/conversations`), `TERMINAUX`, `SLUG`, `getNiche`.
- Produces :
  - `type ImageSite = { src: string | null; le: string | null; prise: "en_cours" | "ratee" | null }` ;
  - `imageSite(espace: string, lignes: LigneChaine[], niche: string): Promise<ImageSite>` ;
  - `lancerCapture(u: string, niche: string): Promise<{ id: string }>`.

- [ ] **Step 1 : écrire les tests qui échouent.** Le montage est celui de `src/lib/sites/publication.test.ts` : vault de test, `fauxHeberge`, `inserer` direct dans `cortex_relais_taches`, `battement` pour un Mac en ligne, `cortex_maquette_fichiers` pour un fichier présent. On mocke `@/lib/domainePublic` (`calinuage.com`).
  - **`imageSite`** :
    - rien : `{ src: null, le: null, prise: null }` ;
    - une `capture_site` finie avec `site.webp` : `src` en `/api/maquette/<jeton>/site.webp` et `le` = son `fini_le` ;
    - un `publier_theme` fini plus récent, sans `site.webp` : l'image et la date de la capture plus ancienne ;
    - un `publier_theme` fini plus récent, avec `site.webp` : la sienne ;
    - la dernière `capture_site` en `echec` après une image : l'ancienne image et `prise: "ratee"` ;
    - en `accord_demande` ou `en_cours` : `prise: "en_cours"` ;
    - finie sans `site.webp` : `prise: "ratee"` ;
    - une `capture_site` annulée plus récente : ignorée ;
    - une autre niche : rien.
  - **`lancerCapture`, refus dans l'ordre, aucune tâche** :
    1. `../x` et une niche inconnue : « Niche inconnue. » ;
    2. une niche sans `store_url`, ou un domaine public hors motif (`domainePublic` mocké en `evil.com"`) : « Store pas relié à Cortex : relie-le dans Réglages. » ;
    3. Mac hors ligne : « Claude Code n'est pas connecté : » ;
    4. une `capture_site` vivante : « L'image du site est déjà en cours. ».
  - **`lancerCapture`, succès** : une tâche `capture_site` confirmée dans un fil neuf, `chantier.capture.url = "https://calinuage.com/"`. Sans domaine public : `https://<myshopify>/`.
  - **Deux appels simultanés** (`Promise.allSettled`) : un réussi, l'autre refusé « L'image du site est déjà en cours. », une seule tâche non annulée.
  - **Une confirmation qui lève** : la tâche est annulée et le fil supprimé.

- [ ] **Step 2 : les lancer**

Run : `npx vitest run src/lib/sites/image-site.test.ts`
Expected : FAIL (module absent).

- [ ] **Step 3 : implémenter**
  - **`imageSite`.**
    - Candidates : les tâches finies `capture_site`, `publier_theme` et `mise_en_ligne` de la niche, `fini_le` décroissant ; les 5 premières seulement.
    - La première dont `fichiersVersion` liste `site.webp` donne `src` (`signerJeton({ espace, tache, version })`) et `le`.
    - `prise` vient de la dernière `capture_site` non annulée, selon l'écart 2.
    - Une lecture qui lève remonte : la page la rattrape.
  - **`lancerCapture`**, sur le modèle de `lancerRechercheMeta` (`src/lib/sites/meta.ts`) plus la relecture après coup de `lancerPublication` (`src/lib/sites/publication.ts`).
    - L'URL est validée par `URL_CAPTURE` avant la proposition. Hors motif, elle lève « Store pas relié à Cortex : relie-le dans Réglages. ».

- [ ] **Step 4 : relancer**

Run : `npx vitest run src/lib/sites/image-site.test.ts`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add src/lib/sites/image-site.ts src/lib/sites/image-site.test.ts
git commit -m "feat(sites): read the latest site image of a niche, launch a capture_site task"
```

### Task 5 : la carte de Mes sites

**Files :**
- Modify : `src/app/(app)/sites/Sites.tsx` (`Site`, `Carte`)
- Create : `src/app/(app)/sites/PrendreImage.tsx` (client, sur le modèle de `[niche]/en-ligne/RemettreAncien.tsx`)
- Create : `src/app/(app)/sites/actions.ts` (`"use server"`, sur le modèle de `[niche]/en-ligne/actions.ts`)
- Modify : `src/app/(app)/sites/page.tsx`
- Modify : `src/app/(app)/sites/p-sites.css`
- Modify : `e2e/heberge/sites.spec.ts`
- Test : `src/app/(app)/sites/Sites.test.tsx`

**Interfaces :**
- Consumes : `ImageSite`, `imageSite`, `lancerCapture` (tâche 4).
- Produces :
  - `Site.image: ImageSite | null` ;
  - `prendreImageAction(niche: string): Promise<Reponse<{ id: string }>>`, qui appelle `revalidatePath("/sites")` ;
  - `<PrendreImage niche libelle />`, avec `libelle` = « Prendre l'image du site » ou « Reprendre l'image ».

- [ ] **Step 1 : écrire les tests qui échouent.** Dans `Sites.test.tsx`, `base` gagne `image: null`, et `next/navigation` comme `./actions` sont mockés comme dans `VueEnLigne.test.tsx`. Cartes :
  - **store relié, image prise** (`site` et `image = { src: "/api/maquette/j/site.webp", le: "2026-12-07T09:00:00Z", prise: null }`) : `src="/api/maquette/j/site.webp"`, « Image du 07/12 » et « Reprendre l'image ».
  - **image et vignette** : l'image l'emporte, la vignette n'est pas rendue.
  - **minuit de Paris** : `le: "2026-12-06T23:30:00Z"` donne « Image du 07/12 ».
  - **store relié, sans image ni prise** : « Prendre l'image du site » dans `st-vig`.
  - **prise en cours** : « Claude Code prend l'image du site. », sans bouton.
  - **prise ratée avec une image d'avant** : l'image, « Image du 07/12 », « La dernière prise de l'image s'est arrêtée. » et « Reprendre l'image ».
  - **sans store** (`site: null`) : aucune de ces phrases. La carte de Poêle inox reste celle d'aujourd'hui.

- [ ] **Step 2 : les lancer**

Run : `npx vitest run "src/app/(app)/sites/Sites.test.tsx"`
Expected : FAIL sur les nouveaux cas.

- [ ] **Step 3 : implémenter**
  - **`page.tsx`** : `image: espace && site ? await imageSite(espace, lignes, n.slug).catch(() => null) : null`. Une lecture ratée ne montre aucune image et ne fait jamais tomber la page.
  - **`Carte`.** Le cadre `st-vig` montre :
    - `image.src`, sinon `vignette` ;
    - sinon, store relié sans prise en cours : `<PrendreImage libelle="Prendre l'image du site" />`.

    La ligne sous le cadre (`st-img`), pour un store relié :
    - la date si `image.src` ;
    - la phrase « en cours » ou « arrêtée » selon `prise` ;
    - « Reprendre l'image » sauf en cours.
  - **Date** : `toLocaleDateString("fr-FR", { day: "2-digit", month: "2-digit", timeZone: "Europe/Paris" })`.
  - **CSS** : image en `object-fit: cover; object-position: top`, bouton centré dans le cadre, rien ne déborde à 390 px.
  - **e2e** : test « lot 6 : image du site », à 390 × 844 sur `/sites`.
    - `document.documentElement.scrollWidth <= 390`.
    - Chaque `article` qui a « Ouvrir le site » contient « Prendre l'image du site », « Reprendre l'image » ou « Claude Code prend l'image du site. ».

- [ ] **Step 4 : relancer**

Run : `npx next typegen && npx vitest run "src/app/(app)/sites"`
Expected : PASS.

- [ ] **Step 5 : commit**

```bash
git add "src/app/(app)/sites/Sites.tsx" "src/app/(app)/sites/Sites.test.tsx" "src/app/(app)/sites/PrendreImage.tsx" "src/app/(app)/sites/actions.ts" "src/app/(app)/sites/page.tsx" "src/app/(app)/sites/p-sites.css" e2e/heberge/sites.spec.ts
git commit -m "feat(sites): the site image on each card, taken or retaken by Claude Code"
```

### Task 6 : vérification, relecture, GO, contrôle de Raji

- [ ] **Step 1 : suite complète.** Run : `npx tsc --noEmit -p .`, `npx vitest run`, `npx next build`, puis `npx eslint` sur les fichiers touchés.
Expected : tout vert. Une erreur eslint dans un fichier non touché se note telle quelle.
- [ ] **Step 2 : banc hébergé.** Build e2e avec le faux Supabase, puis `npx playwright test e2e/heberge/sites.spec.ts`.
Expected : PASS. Si le port 3211 est tenu par une autre session, attendre.
- [ ] **Step 3 : relecture de branche** par un relecteur neuf, sur Sonnet (règle de budget de Raji). Lui donner :
  - le paquet `review-package` de `origin/main...sites-v2-lot6` ;
  - la spec ;
  - ce plan et sa Review Focus ;
  - les lignes `Ruling:` du ledger.

  Puis une seule passe de correctifs, en TDD.
- [ ] **Step 4 : STOP, GO de Raji** (AskUserQuestion à options) pour le push sur main et le déploiement. Aucune migration. Puis :
  1. rebase sur `origin/main` s'il a bougé, puis tsc, vitest et build ;
  2. la chaîne en `&&` seulement, jamais `||` : fetch, contrôle d'ancêtre, push, fetch, `git archive origin/main` vers un dossier de travail, `cp ~/Documents/ecom-cockpit-cerveau/.vercel/project.json` (chemin vérifié avant), puis `vercel deploy --prod --yes --archive=tgz` ;
  3. `vercel inspect` : Ready.
- [ ] **Step 5 : contrôle de Raji en production**, Mac en ligne :
  - « Prendre l'image du site » sur Calinuage (public) : l'en-tête apparaît avec « Image du JJ/MM », sans bandeau de cookies ;
  - pareil sur Douce Veillée (sous mot de passe) : Claude Code passe le mot de passe dans le Chrome du relais ;
  - Poêle inox ne change pas.
- [ ] **Step 6 : fin.**
  - `pgrep -fl sites-v2-lot6` vide, puis `git worktree remove --force` ;
  - `git branch -D` après le contrôle d'ancêtre ;
  - mémoire `cortex-sites-v2-maquette` et sa ligne d'index ;
  - supprimer l'espace de travail du plan.

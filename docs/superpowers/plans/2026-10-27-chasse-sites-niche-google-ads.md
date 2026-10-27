# Chasse aux sites de niche Google Shopping : plan de construction

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Sur une phrase de Raji, Claude trouve, en appels API gratuits seulement, des sites de niche français dont une annonce Shopping tourne en France depuis au moins 90 jours avec des affichages, et lui rend la liste avec la preuve de chaque site.

**Architecture:** Un client Node (`transparency.mjs`) parle au Centre de transparence publicitaire par ses appels internes, depuis une page Chrome sans fenêtre. Des modules Python purs portent la règle de Raji, les filtres, le registre et le rendu de la note. Un lecteur de la base publique de Google et un lecteur de catalogue Shopify complètent la collecte. `passe.py` enchaîne le tout et reprend là où il s'est arrêté. Claude juge ensuite chaque candidat (niche en un mot, petit vendeur, HALAL), puis `passe.py note` écrit la note de passe.

**Tech Stack:** Node 24 (`node --test`, modules ES), Playwright du dossier `/Users/redle/.claude/mcp-servers/playwright-google/node_modules/` avec le Chrome du système, Python 3.9 (bibliothèque standard seulement), harnais de test maison du vault (`check()`, `FAILED`, `main()`).

**Spec:** `docs/superpowers/specs/2026-10-27-chasse-sites-niche-google-ads-design.md`

## Global Constraints

- Règle de Raji : une même annonce, région France, format Shopping, début en France il y a **au moins 90 jours**, dernière diffusion il y a **7 jours au plus**, affichages renseignés. On ne combine jamais deux annonces.
- Base publique : on garde une annonce si, pour `FR`, la borne haute des affichages `SHOPPING` est **> 1000**, `first_shown` ≥ 90 jours et `last_shown` ≤ 7 jours.
- `2023-03-01` est la date plancher de Transparency pour la France : elle s'affiche « au moins 03-2023 ».
- Appels API seulement : aucune recherche Google, aucune fenêtre visible, aucun clic sur une publicité. Le Chrome du port 9444 n'est jamais touché.
- Rythmes : Transparency, 5 s minimum entre deux appels, une seule session à la fois ; Shopify, 10 s entre deux boutiques. Au premier HTTP 429, arrêt net et sauvegarde.
- Codes région : France = `2250` (Transparency), `FR` (base publique). Format Shopping = `14:[4]`.
- Registre : `04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json`. Pas de revérification d'un domaine avant 30 jours. Un site rendu ne l'est jamais deux fois.
- Livrable : colonnes « Site · Niche · Vendeur · Pub Shopping en France depuis · Affichages en France · Lien de l'annonce · Déjà vu ».
- Discipline de liens : la note de méthode et les notes de passe ne lient que `[[00_Cerveau NICHE]]`.
- Tests sans dépendance externe : Python avec le harnais `check()` du vault (`python3 <fichier>`), Node avec `node:test` (`node --test <fichier>`).
- Commits : seulement les fichiers de la tâche (le dépôt contient d'autres modifications en cours), message terminé par `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

- Transparency change la forme d'une réponse (champ absent, page HTML au lieu de JSON) : la lecture lève « réponse illisible », la passe s'arrête, et aucun domaine n'est marqué « non validé » pour autant. Tests : Task 1 (`lireAnnonces` sur du HTML), Task 6 (sortie 4 du client).
- Un 429 arrive au milieu d'une passe : le registre garde les mots, fichiers et domaines déjà traités, et la relance ne refait rien. Test : Task 6 (`collecte` avec un faux client qui freine au 3e appel).
- Le même domaine arrive par les deux sources, ou deux fois dans une passe : il n'est rendu qu'une fois. Test : Task 6 (`dedoublonne`).
- Un domaine arrive sous plusieurs graphies (`WWW.Beaumiroir.FR.`, `https://beaumiroir.fr/x`) : c'est un seul domaine. Test : Task 2 (`normalise_domaine`).
- Affichages ou date aux limites (`2023-03-01`, minimum absent, maximum absent) : la note écrit « au moins 03-2023 », « jusqu'à 1 000 », « plus de 10 000 000 ». Test : Task 5 (`rendre_note`).

---

### Task 1: Client Transparency (Node)

**Files:**
- Create: `_Scripts/chasse_niche/transparency.mjs`
- Create: `_Scripts/chasse_niche/fixtures/` (réponses brutes capturées)
- Test: `_Scripts/chasse_niche/transparency.test.mjs`

**Interfaces:**
- Produces (pur) : `FR = 2250` ; `ymd(date: Date): number` ; `ageJours(iso: string, aujourdhui: Date): number` ; `reqSuggestions(mot: string): object` ; `reqAnnonces({ domaine?, annonceur?, pays = FR, jours = 7, aujourdhui = new Date() }): object` ; `reqDetail(annonceur: string, annonce: string, pays = FR): object` ; `lireSuggestions(texte: string): { domaines: string[], annonceurs: string[] }` ; `lireAnnonces(texte: string): Array<{ annonceur, annonce, debutGlobal, finGlobal, domaine, nom }>` triée par `debutGlobal` croissant ; `lireEntreePays(texte: string, pays = FR): { debut, fin, affMin, affMax } | null`. Dates en `AAAA-MM-JJ`, affichages en nombres ou `null`.
- Produces (E/S) : `ouvrirSession(): Promise<{ appel(service: string, requete: object): Promise<string>, fermer(): Promise<void> }>`. `appel` respecte 5 s entre deux appels et lève `Error('HTTP 429')` (ou `HTTP <code>`) si le statut n'est pas 200.
- Produces (CLI, une ligne JSON par élément sur la sortie standard) :
  - `node transparency.mjs suggestions <mot>…` → `{ "mot", "domaines", "annonceurs" }`
  - `node transparency.mjs controle <domaine>…` → `{ "domaine", "actives7j", "annonces": [{ "lien", "debut", "fin", "affMin", "affMax", "annonceur" }] }`, au plus les 2 annonces les plus anciennes, aucune si l'annonce la plus ancienne (tous pays) a moins de 90 jours
  - `node transparency.mjs annonceur <AR…> <domaine>…` → `{ "annonceur", "domaine", "correspond": bool }` (vrai si une annonce Shopping FR des 7 derniers jours de ce domaine a `c['1']` = cet annonceur)
  - `node transparency.mjs brut <service> '<json>'` → la réponse brute (sert à capturer les fixtures)
  - Codes de sortie : `0` fini, `3` frein (HTTP 429, ligne `{"arret":"HTTP 429"}`), `4` réponse illisible (ligne `{"arret":"réponse illisible"}`).

- [ ] **Step 1: Écrire les tests des constructeurs de requêtes**

```js
test('reqAnnonces : domaine, France, 7 jours, Shopping', () => {
  const r = reqAnnonces({ domaine: 'beaumiroir.fr', aujourdhui: new Date('2026-10-27T12:00:00Z') });
  assert.deepEqual(r, { '2': 100, '3': { '6': 20261020, '7': 20261027, '8': [2250], '12': { '1': 'beaumiroir.fr', '2': true }, '14': [4] }, '7': { '1': 1, '2': 0, '3': 2250 } });
});
test('reqAnnonces : filtre annonceur', () => {
  const r = reqAnnonces({ annonceur: 'AR123', aujourdhui: new Date('2026-10-27T12:00:00Z') });
  assert.deepEqual(r['3']['13'], { '1': ['AR123'] });
  assert.equal(r['3']['12'], undefined);
});
test('reqSuggestions et reqDetail', () => {
  assert.deepEqual(reqSuggestions('miroir'), { '1': 'miroir', '2': 50, '3': 50 });
  assert.deepEqual(reqDetail('AR1', 'CR2'), { '1': 'AR1', '2': 'CR2', '5': { '1': 1, '2': 0, '3': 2250 } });
});
test('ageJours', () => assert.equal(ageJours('2026-07-29', new Date('2026-10-27T12:00:00Z')), 90));
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `node --test _Scripts/chasse_niche/transparency.test.mjs`
Expected: FAIL, module introuvable.

- [ ] **Step 3: Écrire les constructeurs, `ouvrirSession` et la commande `brut`**

`ouvrirSession` : `createRequire('/Users/redle/.claude/mcp-servers/playwright-google/node_modules/')`, `chromium.launch({ channel: 'chrome', headless: true })`, page `https://adstransparency.google.com/?region=FR&preset-date=Last+7+days&platform=SHOPPING`, 6 s d'attente, puis `fetch('/anji/_/rpc/<service>?authuser=0', POST, 'f.req=' + JSON)` exécuté dans la page (un appel direct hors page est refusé après une quinzaine de requêtes). La CLI ne tourne que si le fichier est lancé directement (`import.meta.url === pathToFileURL(process.argv[1]).href`), pour que les tests puissent l'importer.

- [ ] **Step 4: Relancer les tests des constructeurs**

Run: `node --test _Scripts/chasse_niche/transparency.test.mjs`
Expected: PASS (4 tests).

- [ ] **Step 5: Capturer les fixtures (4 appels réels, 5 s d'écart)**

Run, depuis `_Scripts/chasse_niche/` :
```bash
node transparency.mjs brut SearchService/SearchSuggestions '{"1":"miroir","2":50,"3":50}' > fixtures/suggestions-miroir.json
node transparency.mjs brut SearchService/SearchCreatives "$(node -e "import('./transparency.mjs').then(m=>console.log(JSON.stringify(m.reqAnnonces({domaine:'beaumiroir.fr'}))))")" > fixtures/annonces-beaumiroir.json
```
Puis `LookupService/GetCreativeById` sur la plus ancienne annonce de `annonces-beaumiroir.json` → `fixtures/detail-beaumiroir.json`, et `SearchCreatives` filtré sur son annonceur → `fixtures/annonces-annonceur.json`. Ajouter à la main `fixtures/page-html.txt` contenant `<html><body>Erreur</body></html>`.
Expected : 4 fichiers JSON non vides ; `detail-beaumiroir.json` contient une entrée `"1":2250` dans le champ `17`.

- [ ] **Step 6: Écrire les tests des lecteurs sur les fixtures**

```js
test('lireSuggestions : domaines de miroirs', () => {
  const s = lireSuggestions(fx('suggestions-miroir.json'));
  assert.ok(s.domaines.includes('beaumiroir.fr'));
  assert.ok(s.domaines.every(d => d === d.toLowerCase()));
});
test('lireAnnonces : triées de la plus ancienne à la plus récente, avec domaine', () => {
  const L = lireAnnonces(fx('annonces-beaumiroir.json'));
  assert.ok(L.length >= 1);
  assert.equal(L[0].domaine, 'beaumiroir.fr');
  assert.match(L[0].annonceur, /^AR\d+$/);
  for (let i = 1; i < L.length; i++) assert.ok(L[i - 1].debutGlobal <= L[i].debutGlobal);
});
test('lireEntreePays : France lue dans le champ 17', () => {
  const e = lireEntreePays(fx('detail-beaumiroir.json'));
  assert.match(e.debut, /^\d{4}-\d{2}-\d{2}$/);
  assert.ok(e.affMin !== null || e.affMax !== null);
});
test('lireEntreePays : pays absent -> null', () => assert.equal(lireEntreePays(fx('detail-beaumiroir.json'), 2826), null));
test('réponse HTML -> erreur « réponse illisible »', () => {
  assert.throws(() => lireAnnonces(fx('page-html.txt')), /réponse illisible/);
  assert.throws(() => lireEntreePays(fx('page-html.txt')), /réponse illisible/);
});
```
`fx(nom)` lit `fixtures/<nom>` en texte.

- [ ] **Step 7: Lancer, vérifier l'échec, puis écrire les trois lecteurs**

Champs : `SearchCreatives` → liste `j['1']`, annonce `c['1']` (annonceur), `c['2']` (annonce), `c['6']['1']` et `c['7']['1']` (secondes epoch, tous pays), `c['14']` (domaine, souvent absent quand on filtre par annonceur), `c['12']` (nom). `GetCreativeById` → `j['1']['17']` : entrées par pays, `'1'` code, `'7'` début et `'5'` fin en `AAAAMMJJ`, `'2'`/`'3'` affichages minimum/maximum (chaînes). `SearchSuggestions` → `j['1']`, domaine dans `x['2']['1']`, annonceur dans `x['1']['1']`. Une réponse qui n'est pas du JSON objet lève `Error('réponse illisible')`.

Run: `node --test _Scripts/chasse_niche/transparency.test.mjs`
Expected: PASS (9 tests).

- [ ] **Step 8: Écrire les commandes `suggestions`, `controle`, `annonceur` et vérifier sur le vrai service**

Run, depuis `_Scripts/chasse_niche/` : `node transparency.mjs controle beaumiroir.fr casemira.com`
Expected : 2 lignes JSON. beaumiroir.fr a au moins une annonce avec `debut` = `2026-07-23` et `affMax` renseigné ; code de sortie 0.

- [ ] **Step 9: Commit**

```bash
git add _Scripts/chasse_niche/transparency.mjs _Scripts/chasse_niche/transparency.test.mjs _Scripts/chasse_niche/fixtures
git commit -m "feat(chasse-niche): client Transparency par appels internes, 5 s d'écart"
```

### Task 2: Règle de Raji et filtres (Python pur)

**Files:**
- Create: `_Scripts/chasse_niche/regle.py`, `_Scripts/chasse_niche/filtres.py`, `_Scripts/chasse_niche/grandes_enseignes.txt`
- Test: `_Scripts/chasse_niche/test_regle.py`, `_Scripts/chasse_niche/test_filtres.py`

**Interfaces:**
- Produces : `regle.JOURS_MIN = 90`, `regle.JOURS_ACTIF = 7`, `regle.SEUIL_SHOPPING = 1000` ; `regle.annonce_valide(debut: str|None, fin: str|None, aff_min, aff_max, aujourdhui: date) -> bool` ; `regle.ligne_base(ligne: dict, aujourdhui: date, pays: str = 'FR') -> dict|None` qui rend `{'annonceur', 'nom', 'localisation', 'lien', 'debut', 'fin', 'aff_min', 'aff_max'}` (affichages Shopping, en `int` ou `None` ; `lien` = `creative_page_url` + `?region=FR`).
- Produces : `filtres.normalise_domaine(d: str) -> str` ; `filtres.est_etranger(domaine: str) -> bool` ; `filtres.est_grande_enseigne(texte: str) -> bool` ; `filtres.nom_nettoye(nom: str) -> str`.

- [ ] **Step 1: Écrire les tests**

```python
J = date(2026, 10, 27)
check("90 j pile, fin d'hier, affichages -> valide", r.annonce_valide("2026-07-29", "2026-10-26", 200000, 225000, J))
check("89 j -> non", not r.annonce_valide("2026-07-30", "2026-10-26", 1, 2, J))
check("fin il y a 8 j -> non", not r.annonce_valide("2026-01-01", "2026-10-19", 1, 2, J))
check("aucun affichage -> non (le-coussin.fr)", not r.annonce_valide("2026-07-29", "2026-10-26", None, None, J))
check("plancher 2023-03-01 -> valide", r.annonce_valide("2023-03-01", "2026-10-27", None, 1000, J))
check("début absent -> non", not r.annonce_valide(None, "2026-10-26", 1, 2, J))
# ligne_base : fixtures écrites dans le test (une annonce FR Shopping 5 000-6 000 depuis 2026-05-01, une à 0-1 000, une sans FR, une trop récente)
check("ligne FR Shopping > 1000 gardée", r.ligne_base(LIGNE_OK, J)["aff_max"] == 6000)
check("Shopping 0-1000 rejetée", r.ligne_base(LIGNE_1000, J) is None)
check("sans FR rejetée", r.ligne_base(LIGNE_DE, J) is None)
check("trop récente rejetée", r.ligne_base(LIGNE_JEUNE, J) is None)
check("lien avec ?region=FR", r.ligne_base(LIGNE_OK, J)["lien"].endswith("?region=FR"))
```
```python
check("graphies -> un domaine", f.normalise_domaine("https://WWW.Beaumiroir.FR./x?y") == "beaumiroir.fr")
check("punycode gardé", f.normalise_domaine("xn--coussins-tha-ugb.fr") == "xn--coussins-tha-ugb.fr")
check(".nl étranger", f.est_etranger("horloge.nl"))
check(".fr et .com français", not f.est_etranger("beaumiroir.fr") and not f.est_etranger("casemira.com"))
check("enseigne", f.est_grande_enseigne("www.leroymerlin.fr") and f.est_grande_enseigne("Amazon Europe Core S.à r.l."))
check("petit site", not f.est_grande_enseigne("beaumiroir.fr"))
check("Timeora", f.nom_nettoye("Timeora – Entreprise individuelle") == "timeora")
check("LTD", f.nom_nettoye("WENCHENG ECOMMERCE EMPIRE LTD") == "wencheng ecommerce empire")
check("SAS devant", f.nom_nettoye("SAS ARTAPISSERIE") == "artapisserie")
check("Sp. z o.o.", f.nom_nettoye("Personeo Sp. z o.o.") == "personeo")
check("GmbH & Co. KG", f.nom_nettoye("effect Bilderrahmen GmbH & Co. KG") == "effect bilderrahmen")
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 _Scripts/chasse_niche/test_regle.py ; python3 _Scripts/chasse_niche/test_filtres.py`
Expected: erreur d'import.

- [ ] **Step 3: Écrire `regle.py`, `filtres.py` et `grandes_enseignes.txt`**

`grandes_enseignes.txt` : un motif par ligne, repris de `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-27 — Chasse sites de niche FR (passe 1)/_donnees/big_fr.txt` (enseignes, places de marché, grandes marques), plus `amazon`, `swarovski`, `kiabi`, `gamm vert`. `est_etranger` : extensions `de nl be it es pl pt gr hu ro lt lv ee cz sk at ch uk ie dk se no fi us ca au nz ru ua tr hr si bg rs`. `nom_nettoye` retire, sans tenir compte de la casse, les formes juridiques `SAS SASU SARL EURL SA SNC LTD LIMITED LLC INC GMBH KG CO B.V. BV S.R.L. SRL S.L. SL SP. Z O.O. ENTREPRISE INDIVIDUELLE MICRO ENTREPRISE EI`, remplace la ponctuation (dont « – » et « & ») par des espaces, met en minuscules et réduit les espaces.

- [ ] **Step 4: Relancer**

Run: `python3 _Scripts/chasse_niche/test_regle.py && python3 _Scripts/chasse_niche/test_filtres.py`
Expected: « tous les tests passent » deux fois.

- [ ] **Step 5: Commit**

```bash
git add _Scripts/chasse_niche/regle.py _Scripts/chasse_niche/filtres.py _Scripts/chasse_niche/grandes_enseignes.txt _Scripts/chasse_niche/test_regle.py _Scripts/chasse_niche/test_filtres.py
git commit -m "feat(chasse-niche): règle de Raji et filtres de domaines"
```

### Task 3: Registre

**Files:**
- Create: `_Scripts/chasse_niche/registre.py`
- Test: `_Scripts/chasse_niche/test_registre.py`

**Interfaces:**
- Consumes : `regle.annonce_valide` (Task 2).
- Produces : `CHEMIN` (chemin du registre, Global Constraints) ; `charger(chemin) -> dict` (structure vide `{"domaines": {}, "annonceurs": {}, "mots": {}, "fichiers_base": [], "niches_exclues": [], "derniere_passe": 0}` si absent) ; `sauver(reg, chemin)` (écriture dans un fichier temporaire puis renommage) ; `a_verifier(reg, domaine, aujourdhui, jours=30) -> bool` ; `noter_verification(reg, domaine, valide: bool, preuve: dict|None, aujourdhui)` ; `deja_rendu(reg, domaine) -> bool` ; `noter_rendu(reg, domaines, passe: int, aujourdhui)` ; `noter_reponse(reg, domaine, texte)` ; `exclure_niche(reg, mot)` ; `niche_exclue(reg, mot) -> bool` ; `importer_essai(reg, controles: dict, deja_vus: list[str], aujourdhui) -> int` (nombre de domaines validés).
- Une entrée de domaine : `{"verifie": "AAAA-MM-JJ", "valide": bool, "preuve": {"lien", "debut", "fin", "aff_min", "aff_max", "annonceur"} | null, "rendu": "AAAA-MM-JJ" | null, "passe": int | null, "reponse": str | null}`.

- [ ] **Step 1: Écrire les tests**

```python
check("registre absent -> vide", reg0["domaines"] == {} and reg0["derniere_passe"] == 0)
check("domaine inconnu -> à vérifier", rg.a_verifier(reg, "a.fr", J))
rg.noter_verification(reg, "a.fr", True, PREUVE, J)
check("vérifié aujourd'hui -> pas à revérifier", not rg.a_verifier(reg, "a.fr", J))
check("vérifié il y a 31 j -> à revérifier", rg.a_verifier(reg, "a.fr", J + timedelta(days=31)))
rg.noter_rendu(reg, ["a.fr"], 1, J)
check("rendu", rg.deja_rendu(reg, "a.fr") and reg["domaines"]["a.fr"]["passe"] == 1)
rg.exclure_niche(reg, "Miroirs")
check("niche exclue, casse ignorée", rg.niche_exclue(reg, "miroirs"))
check("sauver puis charger rend le même registre", rg.charger(p) == reg)  # après rg.sauver(reg, p)
# importer_essai : forme des fichiers fr.json de l'essai
ESSAI = {"beaumiroir.fr": {"annonces": [{"lien": "L", "debutFR": "2026-07-23", "finFR": "2026-10-27", "affMin": "200000", "affMax": "225000", "annonceur": "WENCHENG"}]},
         "le-coussin.fr": {"annonces": [{"lien": "L", "debutFR": "2026-07-29", "finFR": "2026-10-26", "affMin": None, "affMax": None, "annonceur": "DLG"}]},
         "mirovana.com": {"annonces": [{"lien": "L", "debutFR": "2026-10-08", "finFR": "2026-10-26", "affMin": None, "affMax": None, "annonceur": "AR"}]}}
n = rg.importer_essai(reg2, ESSAI, ["beaumiroir.fr"], J)
check("règle réappliquée : 1 validé sur 3", n == 1)
check("le-coussin.fr non validé", reg2["domaines"]["le-coussin.fr"]["valide"] is False)
check("déjà vu -> rendu en passe 0", reg2["domaines"]["beaumiroir.fr"]["passe"] == 0)
check("affichages convertis en entiers", reg2["domaines"]["beaumiroir.fr"]["preuve"]["aff_max"] == 225000)
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 _Scripts/chasse_niche/test_registre.py`
Expected: erreur d'import.

- [ ] **Step 3: Écrire `registre.py`**

Les tests écrivent dans un dossier temporaire (`tempfile.mkdtemp()`), jamais dans le vrai registre. `importer_essai` garde, pour chaque domaine, la première annonce qui passe `annonce_valide` ; sinon il note le domaine non validé, avec `preuve` = `None`.

- [ ] **Step 4: Relancer**

Run: `python3 _Scripts/chasse_niche/test_registre.py`
Expected: « tous les tests passent ».

- [ ] **Step 5: Commit**

```bash
git add _Scripts/chasse_niche/registre.py _Scripts/chasse_niche/test_registre.py
git commit -m "feat(chasse-niche): registre des domaines, mots, fichiers et réponses de Raji"
```

### Task 4: Base publique de Google et catalogues Shopify

**Files:**
- Create: `_Scripts/chasse_niche/base_publique.py`, `_Scripts/chasse_niche/catalogue.py`
- Test: `_Scripts/chasse_niche/test_base_publique.py`, `_Scripts/chasse_niche/test_catalogue.py`

**Interfaces:**
- Consumes : `regle.ligne_base` (Task 2).
- Produces : `base_publique.URL = 'https://storage.googleapis.com/ads-transparency-center/api-data/creative-stats/data-{:012d}.json'` ; `base_publique.NB_FICHIERS = 5000` ; `lire_lignes(lignes: Iterable[bytes|str], aujourdhui, pays='FR') -> tuple[list[dict], int]` (lignes gardées, lignes illisibles) ; `lire_fichier(i: int, aujourdhui, pays='FR') -> list[dict]` (lecture en flux, `timeout=300`, rien n'est écrit sur le disque) ; `prochains_fichiers(reg, n: int) -> list[int]`.
- Produces : `catalogue.Frein(Exception)` ; `catalogue.resume(produits: list[dict]) -> dict` → `{"nb": int, "types": [[type, n], …] (6 au plus), "titres": [str, …] (12 au plus, 60 caractères)}` ; `catalogue.classe_erreur(code: int|None) -> str` → `'frein'` (429), `'pas-shopify'` (403, 404), `'autre'` ; `catalogue.lire_boutique(domaine: str) -> dict` → `{"shopify": True, **resume}` ou `{"shopify": False, "titre": str|None, "erreur": str}` ; lève `Frein` sur 429.

- [ ] **Step 1: Écrire les tests**

`LIGNE_OK_JSON` et `LIGNE_DE_JSON` sont les lignes de test de Task 2 (`LIGNE_OK`, `LIGNE_DE`), encodées en JSON sur une ligne, avec `advertiser_id` = `AR1` pour `LIGNE_OK`.

```python
gardees, illisibles = bp.lire_lignes([LIGNE_OK_JSON, b"pas du json", LIGNE_DE_JSON], J)
check("une ligne gardée", len(gardees) == 1 and gardees[0]["annonceur"] == "AR1")
check("une ligne illisible comptée", illisibles == 1)
check("prochains fichiers : saute les lus", bp.prochains_fichiers({"fichiers_base": [0, 1, 3]}, 3) == [2, 4, 5])
check("URL du fichier 7", bp.URL.format(7).endswith("data-000000000007.json"))
```
```python
res = cat.resume([{"title": "Miroir arche doré", "product_type": "Miroir"}, {"title": "Miroir rond", "product_type": "Miroir"}, {"title": "Crochet", "product_type": ""}])
check("compte", res["nb"] == 3)
check("type le plus fréquent d'abord", res["types"][0] == ["Miroir", 2])
check("type vide -> ?", ["?", 1] in res["types"])
check("catalogue vide", cat.resume([]) == {"nb": 0, "types": [], "titres": []})
check("429 -> frein", cat.classe_erreur(429) == "frein")
check("404 -> pas-shopify", cat.classe_erreur(404) == "pas-shopify")
check("réseau -> autre", cat.classe_erreur(None) == "autre")
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 _Scripts/chasse_niche/test_base_publique.py ; python3 _Scripts/chasse_niche/test_catalogue.py`
Expected: erreur d'import.

- [ ] **Step 3: Écrire `base_publique.py` et `catalogue.py`**

`lire_boutique` : `GET https://<domaine>/products.json?limit=250` avec un User-Agent de Chrome 156 sur macOS. Sur 403 ou 404, lire le `<title>` de la page d'accueil. Sur 429, lever `Frein`. Les 10 s d'écart sont à la charge de l'appelant.

- [ ] **Step 4: Relancer, puis vérifier sur le vrai réseau**

Run: `python3 _Scripts/chasse_niche/test_base_publique.py && python3 _Scripts/chasse_niche/test_catalogue.py`
Expected: « tous les tests passent » deux fois.
Run: `python3 -c "import sys,datetime; sys.path.insert(0,'_Scripts/chasse_niche'); import base_publique as b; print(len(b.lire_fichier(0, datetime.date.today())))"`
Expected : un nombre entre 5 et 60 (19 le 27-10), en moins de 2 minutes.

- [ ] **Step 5: Commit**

```bash
git add _Scripts/chasse_niche/base_publique.py _Scripts/chasse_niche/catalogue.py _Scripts/chasse_niche/test_base_publique.py _Scripts/chasse_niche/test_catalogue.py
git commit -m "feat(chasse-niche): lecture en flux de la base publique Transparency et des catalogues Shopify"
```

### Task 5: Note de passe

**Files:**
- Create: `_Scripts/chasse_niche/note.py`
- Test: `_Scripts/chasse_niche/test_note.py`

**Interfaces:**
- Produces : `rendre_note(sites: list[dict], passe: int, aujourdhui: date) -> str`. Un site : `{"domaine", "niche", "vendeur", "debut", "aff_min", "aff_max", "lien", "deja_vu": bool}`. La note contient un en-tête YAML (`type: recherche`, `date`, `tags: [chasse-niche, google-shopping, transparency]`), le titre `# Chasse aux sites de niche FR, passe <N> (<JJ-MM-AAAA>)`, la ligne `Hub : [[00_Cerveau NICHE]].`, puis le tableau des Global Constraints, trié par niche puis par site. `nom_fichier(passe, aujourdhui) -> str` → `"2026-10-27 — Chasse sites de niche FR (passe 1).md"`.

- [ ] **Step 1: Écrire les tests**

```python
md = n.rendre_note([SITE_BEAUMIROIR, SITE_ITALPOUF, SITE_MIROIRSDESIGN], 1, J)
check("titre", "# Chasse aux sites de niche FR, passe 1 (27-10-2026)" in md)
check("hub seul lien", md.count("[[") == 1 and "[[00_Cerveau NICHE]]" in md)
check("plancher", "au moins 03-2023" in md)                    # italpouf : debut 2023-03-01
check("date normale", "23-07-2026" in md)                       # beaumiroir
check("fourchette", "200 000 à 225 000" in md)
check("minimum absent", "jusqu'à 1 000" in md)                  # miroirsdesign : aff_min None, aff_max 1000
check("maximum absent", "plus de 10 000 000" in md)             # site test : aff_min 10000000, aff_max None
check("déjà vu", "| oui |" in md)
check("tri par niche", md.index("miroirs") < md.index("poufs"))
check("nom de fichier", n.nom_fichier(1, J) == "2026-10-27 — Chasse sites de niche FR (passe 1).md")
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 _Scripts/chasse_niche/test_note.py`
Expected: erreur d'import.

- [ ] **Step 3: Écrire `note.py`**

Séparateur de milliers : espace insécable fine (` `) ou espace simple, au choix, mais le même partout ; les tests comparent en remplaçant ` ` par une espace.

- [ ] **Step 4: Relancer**

Run: `python3 _Scripts/chasse_niche/test_note.py`
Expected: « tous les tests passent ».

- [ ] **Step 5: Commit**

```bash
git add _Scripts/chasse_niche/note.py _Scripts/chasse_niche/test_note.py
git commit -m "feat(chasse-niche): rendu de la note de passe"
```

### Task 6: Chef d'orchestre `passe.py`

**Files:**
- Create: `_Scripts/chasse_niche/passe.py`
- Test: `_Scripts/chasse_niche/test_passe.py`

**Interfaces:**
- Consumes : tout ce qui précède. Le client Node est appelé par `subprocess.run(['node', TRANSPARENCY, sous_commande, *elements], capture_output=True, text=True)` ; code 3 → `Frein`, code 4 → `Illisible`.
- Produces :
  - `mots_a_chercher(reg, mots: list[str]) -> list[str]` : chaque mot puis son pluriel en `s`, sans les mots déjà dans `reg["mots"]` ni les niches exclues.
  - `dedoublonne(candidats: list[dict]) -> list[dict]` : un candidat par domaine normalisé ; à égalité, on garde la preuve au début le plus ancien.
  - `collecte(reg, mots, n_fichiers, aujourdhui, client, lire_fichier, lire_boutique, dormir) -> list[dict]` : `client(sous_commande, elements) -> list[dict]` est injecté (faux client dans les tests). Le registre est mis à jour après chaque lot : mots cherchés, fichiers lus, annonceurs vus, domaines vérifiés. Rend les candidats validés et non encore rendus, avec leur `catalogue`.
  - Les champs du client Node (`affMin`, `affMax`, chaînes ou nombres) deviennent `aff_min`, `aff_max` (entiers ou `None`) dès la lecture.
  - CLI : `python3 passe.py collecte --mots <fichier> --fichiers-base 50 --dossier <dossier> [--registre <chemin>]` (registre par défaut : `registre.CHEMIN`) écrit `<dossier>/candidats.json` et sort avec 3 sur frein, 4 sur réponse illisible ; `python3 passe.py note --decisions <fichier> --dossier <dossier>` écrit la note dans `04_CERVEAU_NICHE_ET_SOURCING/Recherches/` et marque les sites gardés comme rendus ; `python3 passe.py reponse <domaine> "<texte>"` ; `python3 passe.py exclure <mot>`.
  - `decisions.json` : liste de `{"domaine", "garde": bool, "niche", "vendeur", "raison"}`, écrite par Claude.

- [ ] **Step 1: Écrire les tests**

```python
check("mot + pluriel, sans les déjà cherchés", ps.mots_a_chercher({"mots": {"pouf": "2026-10-27"}, "niches_exclues": ["hamacs"]}, ["miroir", "pouf", "hamac"]) == ["miroir", "miroirs", "poufs", "hamac"])
c = ps.dedoublonne([{"domaine": "WWW.a.fr", "preuve": {"debut": "2026-05-01"}}, {"domaine": "a.fr", "preuve": {"debut": "2025-01-01"}}])
check("un seul a.fr, preuve la plus ancienne", len(c) == 1 and c[0]["preuve"]["debut"] == "2025-01-01")
# faux client : suggestions -> ["beaumiroir.fr", "horloge.nl", "leroymerlin.fr"], controle -> une annonce valide, freine au 3e appel si demandé
sites = ps.collecte(reg, ["miroir"], 0, J, faux_client, lire_fichier=None, lire_boutique=faux_catalogue, dormir=lambda s: None)
check("étranger et enseigne écartés", [s["domaine"] for s in sites] == ["beaumiroir.fr"])
check("mot noté cherché", "miroir" in reg["mots"] and "miroirs" in reg["mots"])
check("domaine vérifié noté", reg["domaines"]["beaumiroir.fr"]["valide"] is True)
try:
    ps.collecte(reg_b, ["pendule", "pouf"], 0, J, client_qui_freine_au_3e_appel, None, faux_catalogue, lambda s: None)
    check("frein -> exception", False)
except ps.Frein:
    check("frein -> exception", True)
check("travail fait avant le frein gardé", "pendule" in reg_b["mots"])
check("relance : ne recherche pas « pendule »", "pendule" not in ps.mots_a_chercher(reg_b, ["pendule", "pouf"]))
# source B : une ligne de base -> annonceur -> domaine vérifié par « annonceur »
sites_b = ps.collecte(reg_c, [], 1, J, faux_client_b, lambda i, j: [LIGNE_BASE_AR9], faux_catalogue, lambda s: None)
check("source B : domaine trouvé et validé", sites_b[0]["domaine"] == "petitemendigote.fr" and sites_b[0]["preuve"]["annonceur"] == "AR9")
check("fichier noté lu", reg_c["fichiers_base"] == [0])
try:
    ps.collecte(reg_d, ["miroir"], 0, J, client_illisible_au_controle, None, faux_catalogue, lambda s: None)
    check("illisible -> exception", False)
except ps.Illisible:
    check("illisible -> exception", True)
check("illisible : rien marqué non validé", reg_d["domaines"] == {})
```
Faux clients : `faux_client` rend `[{"mot": "miroir", "domaines": ["beaumiroir.fr", "horloge.nl", "leroymerlin.fr"], "annonceurs": []}]` aux `suggestions` et une annonce `{"debut": "2026-07-23", "fin": "2026-10-27", "affMin": 200000, "affMax": 225000, …}` au `controle` ; `client_qui_freine_au_3e_appel` lève `ps.Frein` au 3e appel ; `faux_client_b` rend `["petitemendigote.fr"]` aux `suggestions` de « sybille accessoires » et `correspond: true` à `annonceur AR9 petitemendigote.fr` ; `LIGNE_BASE_AR9` a la forme de `regle.ligne_base` avec `annonceur` = `AR9` et `nom` = `SYBILLE ACCESSOIRES`.

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 _Scripts/chasse_niche/test_passe.py`
Expected: erreur d'import.

- [ ] **Step 3: Écrire `passe.py`**

Ordre dans `collecte` : (1) source A, mots par lots de 20 → domaines normalisés, sans les étrangers, les enseignes ni ceux que `a_verifier` refuse ; (2) source B, fichiers par `prochains_fichiers`, un annonceur gardé par sa ligne au début le plus ancien, `nom_nettoye` → `suggestions` → candidats filtrés → `annonceur` → premier domaine qui correspond ; (3) `controle` des domaines de la source A par lots de 20, validé si une annonce passe `annonce_valide` ; la source B garde sa ligne de base comme preuve ; (4) `lire_boutique` sur chaque validé non rendu, avec `dormir(10)` entre deux boutiques ; sur `catalogue.Frein`, on garde les candidats sans catalogue et on s'arrête de lire les boutiques ; (5) `sauver` après chaque lot. La CLI `collecte` sauve aussi `candidats.json` avant de sortir sur un frein.

- [ ] **Step 4: Relancer**

Run: `python3 _Scripts/chasse_niche/test_passe.py`
Expected: « tous les tests passent ».

- [ ] **Step 5: Petite passe réelle**

Run : `printf 'carillon\n' > /tmp/mots-essai.txt && python3 _Scripts/chasse_niche/passe.py collecte --mots /tmp/mots-essai.txt --fichiers-base 1 --dossier /tmp/passe-essai --registre /tmp/registre-essai.json`
Expected : sortie 0 en moins de 15 minutes ; `candidats.json` contient gaia-carillons.fr avec une preuve qui commence le 2025-08-20 ; le vrai registre du vault n'est pas touché (option `--registre`).

- [ ] **Step 6: Commit**

```bash
git add _Scripts/chasse_niche/passe.py _Scripts/chasse_niche/test_passe.py
git commit -m "feat(chasse-niche): chef d'orchestre de passe, reprise après frein"
```

### Task 7: Skill, méthode, route et mémoire

**Files:**
- Create: `.claude/skills/chasse-sites-niche/SKILL.md`
- Create: `04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping.md`
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md` (§ 5, une ligne au tableau des fichiers)
- Modify: `00_CERVEAU_MERE/00_Orchestrateur.md` (§ 3A, une ligne dans le bloc `ROUTES`)
- Modify: mémoire `chasse-sites-niche-google-ads.md`, `📜 Journal sessions.md`

**Interfaces:**
- Consumes : les CLI de `passe.py` (Task 6).

- [ ] **Step 1: Écrire le skill**

Frontmatter `name: chasse-sites-niche`, `description` qui se déclenche sur « cherche-moi des sites de niche », « trouve des concurrents qui vendent », « chasse aux sites ». Corps, dans l'ordre : (1) demander le pays à Raji (règle de Raji ; France seulement pour l'instant, le dire si un autre pays est demandé) ; (2) écrire environ 100 mots d'un seul terme dans les familles demandées, sans les mots du registre ni les niches exclues, dans `<dossier de passe>/_donnees/mots.txt` ; (3) lancer `passe.py collecte` en arrière-plan et le surveiller ; sur la sortie 3, attendre et relancer plus tard, la passe reprend seule ; sur la sortie 4, s'arrêter et prévenir ; (4) lire `candidats.json` et juger chaque site : niche en un mot, petit vendeur ou marque, HALAL, « mono-produit » si `nb` ≤ 3, indices de dropshipping en une ligne ; écrire `decisions.json` ; (5) lancer `passe.py note`, puis rendre à Raji le tableau des sites gardés et le lien de la note ; (6) noter ses réponses avec `passe.py reponse` et, seulement sur un ordre explicite, `passe.py exclure`. Rappels : aucune analyse de rentabilité, jamais demander de changer de VPN, jamais de recherche Google ni de fenêtre visible.

- [ ] **Step 2: Écrire la note de méthode et la ligne du hub**

La note dit la règle de Raji, les deux sources, le jugement de niche et les pièges (annonces mélangées, extensions étrangères, marques, 429). Elle ne lie que `[[00_Cerveau NICHE]]` et cite les scripts en chemin. Hub § 5 : `| [[04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping\|Chasse sites de niche Google Shopping]] | méthode | trouver, en API, les sites de niche dont une annonce Shopping tourne en France depuis 90 jours avec des affichages |`.

- [ ] **Step 3: Ajouter la route et vérifier le routeur**

Ligne § 3A : `| \`sites de niche\` · \`chasse aux sites\` · \`concurrents qui vendent\` | 0-1 | \`04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping\` | \`chasse-sites-niche\` | HALAL (niches illicites écartées dès la recherche) |`
Run: `python3 _Scripts/test_route.py && python3 _Scripts/route.py "cherche-moi des sites de niche"`
Expected : « tous les tests passent », puis la nouvelle ligne de route.
Run: `python3 _Scripts/graph_audit.py`
Expected : aucune nouvelle arête hors lobe signalée pour les deux fichiers créés.

- [ ] **Step 4: Mettre à jour la mémoire et le journal**

Mémoire `chasse-sites-niche-google-ads.md` : l'outil existe, le skill s'appelle `chasse-sites-niche`, les appels sont seulement en API, le registre se trouve à l'emplacement des Global Constraints. Journal : une ligne datée, au format des entrées voisines.

- [ ] **Step 5: Commit**

```bash
git add .claude/skills/chasse-sites-niche "04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping.md" "04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md" 00_CERVEAU_MERE/00_Orchestrateur.md "📜 Journal sessions.md"
git commit -m "feat(chasse-niche): skill, méthode, route et journal"
```

### Task 8: Passe 1, livrée à Raji

**Files:**
- Create: `04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json`
- Create: `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-27 — Chasse sites de niche FR (passe 1).md`
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-27 — Chasse sites de niche FR (passe 1)/_donnees/` (copie finale des données de l'essai, `decisions.json`)

- [ ] **Step 1: Recopier les données finales de l'essai**

Copier `fr.json`, `fr_new.json`, `niche_fr.json`, `sugg_fr.json` du scratchpad de la session vers `_donnees/` (ils ont grossi depuis la copie de 18 h).

- [ ] **Step 2: Importer l'essai dans le registre, règle réappliquée**

Run : `importer_essai` sur `fr.json` puis `fr_new.json`, avec `deja_vus` = officieltimeora.com, casemira.com, beaumiroir.fr, italpouf.fr, gaia-carillons.fr, carillonseoliens.fr.
Expected : le-coussin.fr est non validé ; les 6 domaines sont en passe 0.

- [ ] **Step 3: Juger les sites validés et écrire `decisions.json`**

Claude applique le jugement du skill (Task 7, étape 4) aux sites validés de l'essai. Les marques de montres et de bijoux (Yema, Chopard, Fred…) et les places de marché (Kaufland, Alibaba) ne sont pas gardées.

- [ ] **Step 4: Écrire la note de passe 1 et rendre la liste à Raji**

Run: `python3 _Scripts/chasse_niche/passe.py note --decisions "<_donnees>/decisions.json" --dossier "<_donnees>"`
Expected : la note existe, son tableau marque les 6 déjà vus « oui », et le registre passe `derniere_passe` à 1.

- [ ] **Step 5: Commit**

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json" "04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-27 — Chasse sites de niche FR (passe 1).md" "04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-27 — Chasse sites de niche FR (passe 1)"
git commit -m "research(chasse-niche): passe 1, sites de niche FR validés par la règle de Raji"
```

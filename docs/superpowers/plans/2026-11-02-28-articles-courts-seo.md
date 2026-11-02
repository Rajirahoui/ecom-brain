# 28 articles courts SEO, Chateliers et Calinuage : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publier 15 articles courts sur `chateliers.com` et 13 sur `calinuage.com`, au format 700 à 900 mots, chacun passé par un gate étendu à zéro refus.

**Architecture:** Les deux stores gardent leur propre gate, étendu sur place : `gate_articles.py` chez Calinuage (paramétré par un champ `format` par fiche, pour que les six articles longs du 01/11 continuent de passer) et `verif_articles_lot2.py` chez Chateliers (seuils resserrés, plus le contrôle des cibles en ligne qui lui manquait). Aucun gate partagé : les formats de manifeste diffèrent et les niches sont cloisonnées. Les gates passent avant la rédaction, pour qu'aucun article ne s'écrive contre une règle qui n'existe pas encore.

**Tech Stack:** Python 3 sans dépendance nouvelle (`re`, `json`, `urllib`), Pillow pour le recadrage (`traiter_images.py`), Shopify Admin GraphQL par les modules maison `shopify.gql` (Chateliers) et `boutique.graphql` (Calinuage), `_Scripts/paa_google.py` en Chrome visible pour les PAA.

**Spec:**
- `Niches/arbre-a-chat/Plan, articles courts SEO (2026-11-02).md`
- `Niches/doudou-peluche/Plan, articles courts SEO (2026-11-02).md`
- `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Recette article de blog (norme La Meute).md` § 8

**Pourquoi un seul plan pour deux stores :** les deux tracks sont indépendants côté code, mais ils partagent la norme § 8 et la même sémantique de refus, et leurs phases s'entrelacent (le sourcing des 15 photos Chateliers tourne pendant que les articles Calinuage s'écrivent). Les tâches disent à quel store elles appartiennent ; aucune tâche ne touche les deux.

## Global Constraints

- Longueur du corps : **700 à 900 mots**, plancher et plafond, pour le seul format `court`.
- H2 : **5 à 7 `<h2>`** dans le HTML, soit 3 à 5 H2 de fond, FAQ et H2 commerciale exclues. Le code écrit la soustraction, il ne devine pas la borne.
- Tableau : **exactement 1** par article.
- FAQ : **4 à 5** questions, verbatim des PAA récoltées du jour.
- Figure : **0 ou 1**, optionnelle. Quand elle est là : `alt`, `<figcaption>`, `width`, `height` obligatoires.
- Sections **interdites** en format court : « En résumé », « Pour qui est ce guide ».
- Statistique de durée ou de part : l'organisme qui la publie est **nommé dans la même phrase**. Hors périmètre : cotes, prix, libellés d'axe de tableau, décomptes du texte. Une phrase d'attribution placée juste avant un `<table>` couvre toutes ses cellules.
- `LIENS_EXTERNES_AUTORISES` ne bouge pas : nommer l'organisme suffit, aucun lien cliquable exigé.
- Chateliers : **zéro statistique** dans les 15 articles. Le refus ne s'y déclenche jamais.
- Zéro tiret cadratin. Puces de 150 caractères maximum. 2 à 6 `<strong>`, aucun dans un Hn. Un H3 ne vit jamais seul.
- Auteur `Raji R.`, 3 tags en minuscules, kicker = premier tag par ordre alphabétique.
- Gate HALAL : aucun chiffre non sourcé, aucun avis, aucune fausse urgence, aucun visage d'homme visible, aucune femme sur les images.
- Publication : `isPublished: false` **avec** `publishDate` futur, 08:00Z, un article par jour. Calinuage démarre le 06/11, Chateliers le 06/11.
- Images Chateliers : **WebP**, clé `images_urls.json` suffixée `.webp`, conforme aux 112 entrées existantes et à ce que `verif_articles_lot2.py` attend. La note « conversion en PNG » du § 3 bis de la spec Chateliers est corrigée par ce plan : changer le format toucherait les 112 images et sort du périmètre.

## Review Focus

1. **Un article sans aucune durée dans le corps, et sans champ `sources`.** C'est le cas des 15 articles Chateliers et de 6 des 13 Calinuage. Le contrôle de statistique ne doit alors rien lever : un refus ici bloquerait les deux tiers du chantier. Test dans la tâche 2.
2. **Une durée à l'intérieur d'un `alt`, d'un `<figcaption>` ou d'un `title_tag`.** Il n'y a pas de phrase autour : l'isolement de phrase par ponctuation peut avaler l'article entier et trouver un organisme à l'autre bout. Test dans la tâche 2.
3. **Un prix du catalogue, `44,90 euros`, et une cote, `76 x 76 cm`.** Ils sont hors périmètre, et un motif de part trop large (`\d+ %`, `\d+,\d+`) les attrape. Un faux refus ici bloque tous les articles qui citent le catalogue. Test dans la tâche 2.
4. **Une fiche du manifeste Calinuage sans champ `format`.** Les six du 01/11 ne l'ont pas. Un accès direct lève `KeyError` et plus rien ne part : le défaut doit être `long`. Test dans la tâche 1.
5. **Un article en ligne sans fichier local.** Chateliers a 44 articles en ligne pour 39 corps dans `articles/`, et `herbe-a-chat-a-quoi-ca-sert`, cible d'un lien retour, est de ceux qui manquent. Le script de lien retour doit lire le corps **en ligne**, sinon il écrase un article publié avec du vide ou meurt sur un fichier absent. Test dans la tâche 11.

---

### Task 1: Calinuage, le gate paramétré par format

**Files:**
- Modify: `Niches/doudou-peluche/build-theme/outils/gate_articles.py:65-114` (`controler_corps`), `:149-155` (`controler_faq`), `:228-246` (`negatif`), `:260-269` (boucle de `main`)
- Modify: `Niches/doudou-peluche/build-theme/articles/manifeste.json` (champ `format` sur les 6 fiches)

**Interfaces:**
- Consumes: rien.
- Produces: `FOURCHETTES: dict[str, tuple[int, int]]` ; `controler_corps(html: str, refus: list[str], forme: str = "long") -> None` ; `controler_faq(html, refus, connues, forme="long") -> None` ; chaque fiche du manifeste porte `format: "court" | "long"`.

- [ ] **Step 1: Write the failing test**

Dans `negatif()`, remplacer l'appel unique par deux passes et deux listes d'attendus. `ARTICLE_PIEGE` reste tel quel pour la passe `long` ; ajouter `ARTICLE_PIEGE_COURT`, un corps qui porte 9 `<h2>`, un « En résumé », un « Pour qui est ce guide », zéro `<table>` et 1 200 mots de remplissage.

```python
attendus_court = ["700 à 900", "<h2>", "En résumé", "Pour qui est ce guide", "tableau"]
attendus_long = ["1 200", "tiret cadratin", "cl-toc", "H3 seul", "<strong>", "indispensable",
                 "dès la naissance", "certificat", "questions PAA", "absente des PAA", "[[PRODUIT]]"]
```

Le motif `"aucune figure"` **sort** de `attendus_long` : le refus disparaît à l'étape 3. Ajouter aussi l'assertion du Review Focus 4 : une fiche sans clé `format` doit être contrôlée comme `long`.

```python
def test_format_absent_vaut_long():
    refus = []
    controler_corps(CORPS_1400_MOTS, refus)      # pas d'argument de forme
    assert not any("700 à 900" in r for r in refus)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd "Niches/doudou-peluche/build-theme" && python3 outils/gate_articles.py --negatif`
Expected: ÉCHEC, « non détecté : ['700 à 900', 'En résumé', 'Pour qui est ce guide', 'tableau'] », et `aucune figure` lève encore un refus sur le corps court.

- [ ] **Step 3: Implement**

Dans `gate_articles.py` :
- `FOURCHETTES = {"court": (700, 900), "long": (1200, 1700)}`, et `controler_corps` prend `forme: str = "long"` et lit sa fourchette dedans.
- Compter `html.count("<h2>")` et retirer 2 (FAQ et H2 commerciale) : en `court`, refus hors de 3 à 5 de fond.
- `html.count("<table")` : refus si différent de 1.
- En `court`, refus si `"En résumé"` ou `"Pour qui est ce guide"` apparaît dans un `<h2>`.
- Supprimer les lignes 91-92 (`aucune figure dans le corps`). Garder 93-97.
- `controler_faq` prend `forme` : en `court`, refus hors de 4 à 5 questions.
- Dans `main`, passer `fiche.get("format", "long")` aux deux fonctions.
- Dans `manifeste.json`, poser `"format": "long"` sur les six fiches existantes.

- [ ] **Step 4: Run tests to verify they pass**

Run: `python3 outils/gate_articles.py --negatif && python3 outils/gate_articles.py --hors-ligne`
Expected: le contrôle négatif lève tous les attendus des deux listes ; le passage hors ligne rend `0 refus au total` sur les six articles du 01/11.

- [ ] **Step 5: Commit**

```bash
git add "Niches/doudou-peluche/build-theme/outils/gate_articles.py" "Niches/doudou-peluche/build-theme/articles/manifeste.json"
git commit -m "feat(calinuage): gate parametre par format, court ou long"
```

---

### Task 2: Calinuage, la statistique sourcée

**Files:**
- Modify: `Niches/doudou-peluche/build-theme/outils/gate_articles.py` (nouvelle fonction + appel dans `main`)

**Interfaces:**
- Consumes: `controler_corps` de la tâche 1.
- Produces: `phrases_avec_chiffre(html: str) -> list[tuple[str, str]]` qui rend `[(motif trouvé, phrase porteuse)]` ; `controler_statistiques(html: str, fiche: dict, refus: list[str]) -> None`. Chaque fiche peut porter `sources: list[str]`, des noms d'organismes.

- [ ] **Step 1: Write the failing test**

Quatre cas, dont trois qui doivent **passer** : c'est la moitié qui empêche un contrôle qui ne contrôle rien.

```python
def test_duree_sans_organisme_refusee():
    refus = []
    controler_statistiques("<p>Un bébé de 4 mois dort 14 heures par jour.</p>", {}, refus)
    assert any("14 heures" in r for r in refus)

def test_duree_avec_organisme_dans_la_phrase_acceptee():
    refus = []
    controler_statistiques("<p>Selon l'OMS, il dort 14 heures par jour.</p>",
                           {"sources": ["OMS"]}, refus)
    assert refus == []

def test_phrase_avant_le_tableau_couvre_ses_cellules():
    html = "<p>Les durées ci-dessous sont celles publiées par l'Inserm.</p><table><tr><td>14 heures</td></tr></table>"
    refus = []
    controler_statistiques(html, {"sources": ["Inserm"]}, refus)
    assert refus == []

def test_cote_prix_et_decompte_hors_perimetre():
    html = "<p>La couverture mesure 76 x 76 cm, coûte 44,90 euros, en trois gestes.</p>"
    refus = []
    controler_statistiques(html, {}, refus)
    assert refus == []
```

Plus les deux cas du Review Focus 1 et 2 :

```python
def test_article_sans_duree_ne_leve_rien():
    refus = []
    controler_statistiques("<p>Le doudou se lave à la main.</p>", {}, refus)
    assert refus == []

def test_duree_dans_un_alt_ou_une_legende_est_ignoree():
    html = '<figure><img alt="Bébé qui dort 14 heures"><figcaption>14 heures de sommeil</figcaption></figure>'
    refus = []
    controler_statistiques(html, {}, refus)
    assert refus == []
```

Les poser dans un `_autotest()` appelé par `--negatif`, comme le fichier le fait déjà pour l'article piégé : le store n'a pas de harnais pytest et on n'en crée pas un à son nom.

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 outils/gate_articles.py --negatif`
Expected: FAIL, `NameError: controler_statistiques`.

- [ ] **Step 3: Implement `controler_statistiques(html, fiche, refus)`**

Deux décisions que la signature ne porte pas :
- Les motifs cherchés sont les durées et les parts, et eux seuls : `\d+\s*(?:h|heures?|min|minutes?)\b` et `\d+\s*%`. Rien d'autre. `76 x 76 cm`, `44,90 euros` et « trois gestes » ne matchent aucun des deux, donc le Review Focus 3 tient par construction plutôt que par exception.
- Le texte fouillé est obtenu en retirant d'abord les `<figure>...</figure>` entiers et les valeurs d'attributs, puis en découpant sur `[.!?]` suivi d'une majuscule ou d'une fin de bloc. Pour chaque `<table>`, la phrase retenue est la dernière du texte qui le précède.

Appeler la fonction dans la boucle de `main`, après `controler_corps`.

- [ ] **Step 4: Run tests to verify they pass**

Run: `python3 outils/gate_articles.py --negatif && python3 outils/gate_articles.py --hors-ligne`
Expected: les 6 assertions passent ; les six articles du 01/11 restent à `0 refus`.

- [ ] **Step 5: Commit**

```bash
git add "Niches/doudou-peluche/build-theme/outils/gate_articles.py"
git commit -m "feat(calinuage): refus d'une duree ou d'une part sans organisme nomme"
```

---

### Task 3: Chateliers, le gate au format court

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/verif_articles_lot2.py:36-92` (`controles_corps`), `:101-129` (`controles_enrichis`), `:132-158` (`controles_fiche`), `:161-180` (`main`)

**Interfaces:**
- Consumes: rien.
- Produces: `FOURCHETTES: dict[str, tuple[int, int]]` ; `controles_corps(a: dict, body: str) -> tuple[int, list[str]]` lit `a.get("format", "long")` ; `negatif() -> int`, appelée par `--negatif`.

- [ ] **Step 1: Write the failing test**

Le fichier n'a aucun contrôle négatif. En ajouter un, sur le modèle de celui de Calinuage, avec un corps piégé au format court.

```python
ARTICLE_PIEGE_COURT = ...   # 9 <h2>, zero <table>, une section « En résumé », 2 100 mots, un cadratin

def negatif():
    mots, e = controles_corps({"format": "court", "faq": []}, ARTICLE_PIEGE_COURT)
    attendus = ["700 a 900", "H2", "tableau", "En résumé", "cadratin"]
    manquants = [x for x in attendus if not any(x in r for r in e)]
    ...
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 verif_articles_lot2.py --negatif`
Expected: FAIL. Aujourd'hui `--negatif` est lu comme un chemin de manifeste et le script meurt sur `FileNotFoundError`.

- [ ] **Step 3: Implement**

Dans `verif_articles_lot2.py` :
- `FOURCHETTES = {"court": (700, 900), "long": (2000, 10**6)}` ; remplacer `if mots < 2000` par la fourchette de `a.get("format", "long")`.
- Remplacer `len(re.findall(r"<h2\b", body)) < 6` par : en `court`, refus hors de 5 à 7 `<h2>` ; en `long`, le seuil de 6 minimum tient.
- Remplacer `if "<table" not in body` par : refus si `body.count("<table")` n'est pas 1.
- Dans `controles_enrichis`, la boucle `for titre, mini in (("Pour qui est ce guide", 3), ("En résumé", 3))` devient conditionnelle : en `long`, les deux sections sont **exigées** comme aujourd'hui ; en `court`, leur présence est un refus.
- Dans `controles_fiche`, `len(a["faq"]) < 5` devient : en `court`, hors de 4 à 5 ; en `long`, 5 minimum.
- `main` branche `--negatif` avant de lire le manifeste, et le manifeste par défaut reste `articles/lot2.json`.

**La figure ne demande aucun changement ici**, contrairement à Calinuage : `controles_enrichis` boucle sur les `<img>` présentes (lignes 118-122) et n'en exige aucune. Un article sans figure passe déjà. Ne pas aller chercher un refus qui n'existe pas.

- [ ] **Step 4: Run tests to verify they pass**

Run: `python3 verif_articles_lot2.py --negatif && python3 verif_articles_lot2.py articles/lot6.json`
Expected: le contrôle négatif lève les cinq attendus ; `lot6.json` (format `long`, champ absent) reste conforme comme avant.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_articles_lot2.py"
git commit -m "feat(chateliers): format court dans le verificateur d'articles, et controle negatif"
```

---

### Task 4: Chateliers, le contrôle des cibles en ligne

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/verif_articles_lot2.py` (nouvelle fonction réseau + drapeau)

**Interfaces:**
- Consumes: `shopify.gql` (déjà importé par `creer_articles.py`), `controles_corps` de la tâche 3.
- Produces: `controler_cibles(liens_par_handle: dict[str, set[str]]) -> dict[str, list[str]]` ; drapeau `--hors-ligne` qui la saute.

- [ ] **Step 1: Write the failing test**

```python
def test_collection_inexistante_refusee():
    erreurs = controler_cibles({"a": {"/collections/nexiste-pas"}})
    assert any("collection inexistante" in r for r in erreurs["a"])

def test_produit_draft_refuse():
    # handle d'un produit connu DRAFT sur la boutique, lu au moment du test
    ...

def test_carte_produit_conditionnelle():
    """Sans produit ACTIVE dans la collection visée, le lien collection seul suffit."""
```

Ce dernier est le pendant du § 3 de la spec Chateliers : le refus « aucun lien produit » de la ligne 73 devient conditionnel.

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 verif_articles_lot2.py --negatif`
Expected: FAIL, `NameError: controler_cibles`.

- [ ] **Step 3: Implement `controler_cibles(liens_par_handle)`**

Une requête `collectionByHandle` / `productByHandle` par cible, avec cache par handle : c'est la forme déjà retenue chez Calinuage (`gate_articles.py:205-225`), on la reprend telle quelle plutôt que d'en inventer une autre. Le refus `aucun lien produit` de la ligne 73 ne se lève que si la collection visée porte au moins un produit ACTIVE.

- [ ] **Step 4: Run tests to verify they pass**

Run: `python3 verif_articles_lot2.py --negatif && python3 verif_articles_lot2.py articles/lot6.json`
Expected: PASS des trois assertions ; `lot6.json` toujours conforme, cibles vérifiées en ligne.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_articles_lot2.py"
git commit -m "feat(chateliers): refus d'un lien vers une cible absente ou non ACTIVE"
```

---

### Task 5: Chateliers, les 15 images à la une

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/televerser_lot.py:22-29` (`alt_de`)
- Create: `Niches/arbre-a-chat/build-theme/articles/unes.json`
- Create: 15 fichiers dans `Niches/arbre-a-chat/assets/sections/` nommés `ch-l7-<sujet>.webp`

**Interfaces:**
- Consumes: `televerser_images.televerser(chemin, alt)`, `traiter_images.py`.
- Produces: 15 clés `ch-l7-*.webp` dans `images_urls.json`, que `controles_fiche` lit par `a["image"] + ".webp"`.

- [ ] **Step 1: Write the failing test**

```python
def test_alt_de_retombe_sur_unes_json():
    assert alt_de("ch-l7-leche-main.webp")   # absent des constantes images_sections
```

Aujourd'hui `alt_de` lève `SystemExit("alt inconnu")` pour tout nom hors `BANDES`, `MASSIF`, `VIGNETTES`.

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -c "import televerser_lot; televerser_lot.alt_de('ch-l7-leche-main.webp')"`
Expected: FAIL, `SystemExit: alt inconnu pour ch-l7-leche-main.webp`.

- [ ] **Step 3: Implement**

`alt_de` cherche d'abord dans les constantes, puis dans `articles/unes.json`, une carte `{fichier: alt}`, et ne lève qu'après les deux. Pas de script neuf : la boucle de reprise et l'idempotence de `televerser_lot.py` servent telles quelles.

- [ ] **Step 4: Sourcer, regarder, traiter, téléverser**

1. 15 photos par Firecrawl sur Pexels, en-tête navigateur obligatoire (l'URL directe rend 403), une par sujet d'article.
2. **Chaque photo regardée à l'œil** : aucun visage d'homme visible, aucune femme, et le sujet correspond vraiment à l'article (une photo d'un autre sujet est une description fausse au sens du gate HALAL).
3. `python3 traiter_images.py <dossier_brut> ch-l7-*.webp` pour le recadrage paysage et le plafond de 250 Ko.
4. `python3 televerser_lot.py ch-l7-*.webp`.

Run: `python3 -c "import json; d=json.load(open('images_urls.json')); print(len([k for k in d if k.startswith('ch-l7')]))"`
Expected: `15`

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/televerser_lot.py" "Niches/arbre-a-chat/build-theme/articles/unes.json" "Niches/arbre-a-chat/build-theme/images_urls.json"
git commit -m "feat(chateliers): 15 images a la une du lot 7, sourcees et televersees"
```

---

### Task 6: Les 28 récoltes de PAA

**Files:**
- Create: `Niches/arbre-a-chat/_donnees/paa/paa-2026-11-02.json`
- Create: `Niches/doudou-peluche/_donnees/paa/paa-2026-11-02.json`

**Interfaces:**
- Produces: deux fichiers au format que `paa_connues()` lit chez Calinuage (`{requête: {"paa": [...]}}`) et que le champ `faq` du manifeste Chateliers reprend verbatim.

- [ ] **Step 1: Récolter, par paquets**

`python3 _Scripts/paa_google.py "requête 1" "requête 2" "requête 3" "requête 4"`, Chrome visible, profil neuf, 8 s entre requêtes. **Par paquets de 4, pas en une session** : au-delà, le challenge anti-abus `/sorry/` tombe et ne se lève qu'avec le temps. Les 28 requêtes principales sont listées au § 3 des deux specs.

- [ ] **Step 2: Vérifier la récolte**

Run: `python3 -c "import json,glob; [print(f, len(json.load(open(f)))) for f in glob.glob('Niches/*/_donnees/paa/paa-2026-11-02.json')]"`
Expected: 15 requêtes côté `arbre-a-chat`, 13 côté `doudou-peluche`, et au moins 4 questions dans chacune.

Filtrer le bruit : Google mélange aux PAA ses filtres interactifs et des questions en anglais. Ce ne sont pas des PAA.

- [ ] **Step 3: Commit**

```bash
git add "Niches/arbre-a-chat/_donnees/paa/paa-2026-11-02.json" "Niches/doudou-peluche/_donnees/paa/paa-2026-11-02.json"
git commit -m "feat: PAA reelles des 28 requetes du lot court"
```

---

### Task 7: Chateliers, le manifeste du lot 7

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/articles/lot7.json`

**Interfaces:**
- Consumes: les clés `ch-l7-*` de la tâche 5, les PAA de la tâche 6, les seuils de la tâche 3.
- Produces: une liste JSON de 15 dicts portant `handle, title, format: "court", tags, summary, author, image, image_alt, collection, produit_encart, enrichi: true, title_tag, description_tag, faq, publish`.

- [ ] **Step 1: Écrire le manifeste, sans corps**

Les 15 handles, requêtes et collections viennent du § 3 de la spec Chateliers. `produit_encart` se choisit dans le catalogue **en ligne**, pas dans la spec : DSERS et les passes de thème repassent des produits en DRAFT en silence. `publish` : un par jour à partir du 2026-11-06, 08:00:00Z.

- [ ] **Step 2: Vérifier que le gate refuse pour la seule raison attendue**

Run: `python3 verif_articles_lot2.py articles/lot7.json`
Expected: 15 FAIL, chacun « corps absent ». Aucune erreur de fiche : c'est ce qui prouve que les 15 fiches sont valides avant d'écrire une ligne de corps.

- [ ] **Step 3: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/articles/lot7.json"
git commit -m "feat(chateliers): manifeste du lot 7, 15 fiches au format court"
```

---

### Task 8: Chateliers, les 15 corps, en trois paquets de 5

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/articles/<handle>.html` × 15

**Interfaces:**
- Consumes: le manifeste de la tâche 7, les PAA de la tâche 6, le squelette HTML du gabarit (`Niches/arbre-a-chat/Gabarit — article de blog (base 2026-09-09).md` § 2) resserré par la recette § 8.
- Produces: 15 corps HTML, 0 refus au gate.

Trois paquets, chacun fini et vérifié avant le suivant : articles 1 à 5, 6 à 10, 11 à 15 dans l'ordre du § 3 de la spec. Un paquet est une unité de revue.

- [ ] **Step 1: Écrire le paquet**

Classes du thème : `ch-reponse` (2 phrases + 3 puces), `ch-retenir` (4 puces), `ch-toc` vide, `[[PRODUIT]]` une fois, H2 de FAQ intitulée exactement « Les questions que Google pose ». Zéro statistique (contrainte globale). Un lien vers un autre guide du lot, pour que les 15 se tiennent.

- [ ] **Step 2: Passer le gate hors ligne**

Run: `python3 verif_articles_lot2.py articles/lot7.json`
Expected: les articles du paquet en `PASS`, les suivants encore « corps absent ».

- [ ] **Step 3: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/articles/"
git commit -m "feat(chateliers): corps des articles N a M du lot 7"
```

Répéter les trois étapes pour les paquets 2 et 3. Au terme du paquet 3 : `15/15 articles conformes`.

---

### Task 9: Calinuage, les 13 fiches au manifeste

**Files:**
- Modify: `Niches/doudou-peluche/build-theme/articles/manifeste.json`

**Interfaces:**
- Consumes: les champs `format` et `sources` des tâches 1 et 2.
- Produces: 13 fiches neuves portant `format: "court"`, et `sources` sur les 7 de la grappe sommeil.

- [ ] **Step 1: Ajouter les 13 fiches**

Handles, requêtes, clusters et collections : § 3 de la spec Calinuage. `publier_le` un par jour à partir du 2026-11-06T08:00:00Z, après les quatre déjà programmés jusqu'au 05/11. L'article 2 (`tableau-sommeil-bebe`) et l'article 8 (`idee-cadeau-naissance`) sont les hubs : ils partent **avant** leurs spokes, sinon `controler_liens_guides` refuse un lien vers un guide publié après.

- [ ] **Step 2: Vérifier**

Run: `cd "Niches/doudou-peluche/build-theme" && python3 outils/gate_articles.py --hors-ligne`
Expected: les 6 anciens à `OK`, les 13 nouveaux en échec de lecture de corps uniquement.

- [ ] **Step 3: Commit**

```bash
git add "Niches/doudou-peluche/build-theme/articles/manifeste.json"
git commit -m "feat(calinuage): 13 fiches du lot court au manifeste"
```

---

### Task 10: Calinuage, les 13 corps, en trois paquets

**Files:**
- Create: `Niches/doudou-peluche/build-theme/articles/<handle>.html` × 13
- Create: les images à la une correspondantes, recadrées 1600 x 900 depuis `Niches/doudou-peluche/visuels/ambiance/`

**Interfaces:**
- Consumes: le manifeste de la tâche 9, les PAA de la tâche 6, le gabarit Calinuage (classes `cl-rep`, `cl-ret`, `cl-toc`).
- Produces: 13 corps, 0 refus au gate.

Paquets : hubs d'abord (articles 2 et 8), puis la grappe sommeil (1, 3, 4, 5, 6, 7), puis la grappe doudou (9, 10, 11, 12, 13).

- [ ] **Step 1: Écrire le paquet**

Chaque statistique de sommeil nomme son organisme dans sa phrase, et l'organisme figure dans le `sources` de la fiche. Le tableau de l'article 2 porte sa phrase d'attribution juste avant le `<table>`. Aucun diagnostic, aucune posologie. Aucune mention interdite par le pivot du 20/10.

- [ ] **Step 2: Les images à la une du paquet**

Recadrage 1600 x 900 depuis `Niches/doudou-peluche/visuels/ambiance/`, sujet au centre, **aucune génération**. `controler_fiche` refuse une fiche dont ni `articles/<image>` n'existe ni `image_url` n'est posé.

Run: `python3 -c "import json,pathlib; m=json.load(open('articles/manifeste.json')); print([f['handle'] for f in m['articles'] if not (pathlib.Path('articles')/f['image']).exists() and not f.get('image_url')])"`
Expected: `[]`

- [ ] **Step 3: Passer le gate**

Run: `python3 outils/gate_articles.py --hors-ligne`
Expected: les articles du paquet à `OK`.

- [ ] **Step 4: Commit**

```bash
git add "Niches/doudou-peluche/build-theme/articles/"
git commit -m "feat(calinuage): corps des articles du lot court, paquet N"
```

Au terme du paquet 3 : `python3 outils/gate_articles.py` en ligne rend `0 refus au total` sur les 19 articles.

---

### Task 11: Les cinq liens retour dans les articles en ligne

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/poser_liens_retour.py`
- Modify: `Niches/doudou-peluche/build-theme/articles/cadeau-naissance-filleule.html`, `cadeau-naissance-original.html`
- Modify: `Niches/arbre-a-chat/build-theme/articles/pourquoi-mon-chat-me-suit-partout.html`, `chat-qui-miaule-la-nuit.html`

**Interfaces:**
- Consumes: `shopify.gql`.
- Produces: `corps_en_ligne(handle: str) -> str` ; `poser_lien(handle: str, phrase_html: str) -> None`, idempotente.

Cinq cibles : `pourquoi-mon-chat-me-suit-partout`, `chat-qui-miaule-la-nuit`, `herbe-a-chat-a-quoi-ca-sert` chez Chateliers ; `cadeau-naissance-filleule`, `cadeau-naissance-original` chez Calinuage.

- [ ] **Step 1: Write the failing test**

C'est le Review Focus 5 : `herbe-a-chat-a-quoi-ca-sert` est **en ligne sans fichier local** (39 corps locaux pour 44 articles en ligne). Lire le fichier local écraserait un article publié avec du vide, ou mourrait sur `FileNotFoundError`.

```python
def test_corps_lu_en_ligne_pour_un_article_sans_fichier_local():
    assert not (RACINE / "articles" / "herbe-a-chat-a-quoi-ca-sert.html").exists()
    corps = corps_en_ligne("herbe-a-chat-a-quoi-ca-sert")
    assert len(corps) > 5000 and "<h2" in corps

def test_poser_lien_est_idempotente():
    avant = corps_en_ligne(H)
    poser_lien(H, PHRASE); poser_lien(H, PHRASE)
    assert corps_en_ligne(H).count(PHRASE) == 1
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 poser_liens_retour.py --test`
Expected: FAIL, `NameError: corps_en_ligne`.

- [ ] **Step 3: Implement**

`corps_en_ligne` lit `articleByHandle` et rend `body`. `poser_lien` insère la phrase avant la H2 de FAQ si elle n'y est pas déjà, puis `articleUpdate`. Les deux corps Calinuage et les deux corps Chateliers qui **existent** en local sont modifiés sur disque aussi, pour que le gate garde la main sur eux ; `herbe-a-chat-a-quoi-ca-sert` n'est touché qu'en ligne, et ce cas est dit dans la docstring.

- [ ] **Step 4: Run tests, puis poser les cinq liens**

Run: `python3 poser_liens_retour.py --test && python3 poser_liens_retour.py`
Expected: PASS, puis `5 liens posés`. Vérifier ensuite que les deux corps Calinuage passent toujours : `python3 outils/gate_articles.py --hors-ligne` rend `0 refus` (ils sont en `format: long`, la fourchette resserrée ne s'applique pas).

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/poser_liens_retour.py" "Niches/arbre-a-chat/build-theme/articles/" "Niches/doudou-peluche/build-theme/articles/"
git commit -m "feat: cinq liens retour hub et spoke dans les articles en ligne"
```

---

### Task 12: L'envoi programmé

**Files:**
- Modify: rien. On exécute.

**Interfaces:**
- Consumes: tout ce qui précède.

- [ ] **Step 1: Le gate complet, en ligne, sur les deux stores**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 verif_articles_lot2.py articles/lot7.json` puis `cd "Niches/doudou-peluche/build-theme" && python3 outils/gate_articles.py`
Expected: `15/15 articles conformes` et `0 refus au total`. **Aucun envoi si un seul refus tombe.**

- [ ] **Step 2: Le contrôle négatif des deux gates, une dernière fois**

Run: `python3 verif_articles_lot2.py --negatif && python3 outils/gate_articles.py --negatif`
Expected: les deux lèvent tous leurs attendus. Un gate vert sur un lot vert ne prouve rien tant que son contrôle négatif n'a pas été relancé après la dernière modification.

- [ ] **Step 3: Envoyer à blanc, puis envoyer**

Run: `python3 creer_articles.py --manifeste articles/lot7.json --dry-run` puis sans le drapeau ; côté Calinuage `python3 outils/envoyer_articles.py --publier`.
Expected: 15 et 13 articles créés, `isPublished: false` avec `publishDate` futur. Un article programmé rend 404 jusqu'à sa bascule : son rendu ne se contrôle qu'après.

- [ ] **Step 4: Relire en ligne le premier article basculé de chaque store**

`curl` l'URL : compter 1 `application/ld+json` Article et 1 FAQPage, vérifier le kicker, le sommaire à 3 entrées minimum, l'image non coupée, et zéro débordement horizontal à 390 px.

- [ ] **Step 5: Commit**

```bash
git add -A
git commit -m "feat: 28 articles courts programmes sur les deux stores"
```

---

### Task 13: Consigner

**Files:**
- Modify: `🗂️ DASHBOARD.md`, `Niches/arbre-a-chat/_index.md`, `Niches/doudou-peluche/_index.md`, les deux specs (section « Fait le »)

- [ ] **Step 1: Écrire ce qui a été fait, et ce qui a surpris**

Dans chaque spec, une section « Fait le 2026-11-02 » au format des plans existants : phase, résultat, mesure. Le DASHBOARD reçoit la prochaine action. Un relevé GSC est à reprendre à J+30 pour juger : c'est la seule mesure qui dira si le format court valait le changement.

- [ ] **Step 2: Commit**

```bash
git add -A && git commit -m "docs: journal du lot de 28 articles courts"
```

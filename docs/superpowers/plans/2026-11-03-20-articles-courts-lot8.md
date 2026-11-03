# 20 articles courts, lot 8 : implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publier 10 articles courts d'information sur `chateliers.com` et 10 sur `calinuage.com`, format 700 à 900 mots, chacun passé par le gate de son store à zéro refus, programmés un par jour.

**Architecture:** Aucun outillage nouveau. Les deux gates couvrent déjà le format `court` depuis le 02/11 (`FOURCHETTES = {"court": (700, 900)}` des deux côtés), les deux envoyeurs savent créer et mettre à jour, les deux savent poser un lien retour. Ce plan produit de la **donnée** : deux fichiers PAA, 20 images, deux manifestes, 20 corps. Les tâches de code se limitent à ce que le lot précédent a laissé en dette et qui bloquerait ce lot.

**Tech Stack:** Python 3 sans dépendance nouvelle, Pillow pour le recadrage, Shopify Admin GraphQL par `shopify.gql` (Chateliers) et `boutique.graphql` (Calinuage), `_Scripts/paa_google.py` en Chrome visible, Pexels par Firecrawl avec User-Agent navigateur.

**Spec:**
- `Niches/arbre-a-chat/Plan, 10 articles information (2026-11-03).md`
- `Niches/doudou-peluche/Plan, 10 articles sieste et cadeau (2026-11-03).md`
- `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Recette article de blog (norme La Meute).md` § 8

**Pourquoi un seul plan pour deux stores :** les deux tracks sont indépendants côté code et les niches sont cloisonnées, mais ils partagent la norme § 8 et la même sémantique de refus, et leurs phases s'entrelacent (le sourcing des 20 photos tourne pendant que les corps s'écrivent). Chaque tâche dit à quel store elle appartient ; aucune tâche ne touche les deux manifestes.

## Global Constraints

- Longueur du corps : **700 à 900 mots**, plancher et plafond.
- H2 : **5 à 7 `<h2>`** dans le HTML, soit 3 à 5 H2 de fond, FAQ et H2 commerciale exclues.
- Tableau : **exactement 1** par article. Figure : 0 ou 1, et si présente `alt` + `<figcaption>` + `width` + `height`.
- FAQ : **4 à 5** questions, verbatim du fichier PAA du jour, **zéro doublon entre articles du même store**.
- Sections interdites : « En résumé », « Pour qui est ce guide ».
- Liens obligatoires par article : **1 guide déjà en ligne le jour de la parution**, **1 collection** portant un produit ACTIVE, **1 produit ACTIVE**.
- **Zéro statistique** dans les 20 articles, donc **zéro champ `sources`**. Cotes, prix, compositions et libellés d'axe de tableau sont hors périmètre du contrôle.
- Zéro tiret cadratin. Puces de 150 caractères maximum. 2 à 6 `<strong>`, aucun dans un Hn. Un H3 ne vit jamais seul.
- Auteur `Raji R.`, 3 tags en minuscules, kicker = premier tag par ordre alphabétique.
- Bornes de champs : `title_tag` 50 à 60, `description_tag` 140 à 155, `summary` / `resume` 140 à 160.
- Calinuage : aucune mention de certificat, EN 71, CE, « dès la naissance », « ne convient pas aux moins de » (pivot du 20/10). Mots bannis du BRIEF § 0.
- Gate HALAL : aucun chiffre non sourcé, aucun avis, aucune fausse urgence, aucun visage d'homme visible, aucune femme sur les images.
- Publication : `isPublished: false` **avec** `publishDate` futur, 08:00Z, un article par jour. Chateliers 21/11 au 30/11, Calinuage 19/11 au 28/11.
- Images Chateliers : **WebP**, clé de `images_urls.json` suffixée `.webp`, préfixe `ch-l8-`. Calinuage : **PNG 1600x900**, `articles/une-<handle>.png`.

## Review Focus

1. **`/collections/pieces-de-rechange` vide ou sans produit ACTIVE.** L'article 3 de Chateliers est le seul à la mailler. `collection_a_un_produit_actif` rend `False` aussi bien pour « aucun produit ACTIVE » que pour « l'API a répondu null », et `False` fait **sauter** le refus (fail-open noté en dette le 02/11) : la collection pourrait être vide et le gate vert. Test dans la tâche 1.
2. **Une PAA générique reprise par deux articles du même store.** Les quatre articles litière de Chateliers (#2, #4, #5, #8) visent des requêtes voisines, et Google sert les mêmes questions sur plusieurs : les poser deux fois en FAQPage sur le même domaine, c'est se cannibaliser. Le gate ne contrôle pas l'unicité inter-articles. Test dans la tâche 2.
3. **Un lien de guide vers une cible du même lot qui paraît après la source.** Chateliers #4, #5 et #10 et Calinuage #3, #4, #5, #10 lient des articles du lot. Le 02/11, trois liens de ce type ont servi un 404 réel pendant quelques minutes. Test dans la tâche 8.
4. **`articleCreate` publie par défaut.** Le 02/11, l'omission d'`isPublished` a mis 13 articles en ligne d'un coup au lieu de les programmer. La cause est corrigée dans le script, rien ne le prouve en continu. Test dans la tâche 9.
5. **Un nom d'image déjà présent dans Shopify Files.** Files dédoublonne sur le NOM : retéléverser sous un nom pris sert l'ancienne image, sans erreur. Les 112 entrées existantes portent des préfixes `ch-l*`. Test dans la tâche 3.

---

### Task 1: Pré-vol des cibles de maillage (les deux stores)

**Files:**
- Create: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t1.py`

**Interfaces:**
- Produces: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/cibles.json`, `{"chateliers": {"<collection>": ["<handle produit ACTIVE>", ...]}, "calinuage": {...}}`. Les tâches 4 et 5 y lisent le `produit_encart` et la `collection` de chaque fiche, au lieu de les inventer.

- [ ] **Step 1: Écrire le contrôle qui distingue « collection vide » de « API muette »**

```python
def test_collection_vide_nest_pas_un_pass():
    # fail-open: collection_a_un_produit_actif rend False dans les deux cas.
    # Le pre-vol doit lever, pas passer.
    assert etat_collection("pieces-de-rechange") in ("ACTIVE", "VIDE", "ABSENTE")
    assert etat_collection("collection-qui-nexiste-pas-du-tout") == "ABSENTE"
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t1.py`
Expected: FAIL, `etat_collection` non défini.

- [ ] **Step 3: Implémenter `etat_collection(handle) -> "ACTIVE" | "VIDE" | "ABSENTE"` dans `verif-t1.py`**

Une requête `collectionByHandle(handle:$h){ id products(first:5, query:"status:ACTIVE"){ nodes{ handle } } }`. `None` sur la collection donne `ABSENTE`, zéro nœud donne `VIDE`. Ne pas réutiliser `collection_a_un_produit_actif`, qui est précisément la fonction fail-open à ne pas croire.

- [ ] **Step 4: Relever les 11 collections des deux specs § 4 et écrire `cibles.json`**

Chateliers : `arbres-a-chat`, `griffoirs`, `arbres-muraux`, `accessoires`, `pieces-de-rechange`. Calinuage : `doudou`, `doudou-plat`, `doudou-ours`, `peluche-lapin`, `cadeau-naissance`, `coffret-naissance`, `doudou-personnalise`.

- [ ] **Step 5: Lancer, vérifier le PASS et lire la sortie**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t1.py`
Expected: PASS, et la sortie nomme l'état des 11 collections. Toute collection `VIDE` ou `ABSENTE` est **substituée dans la spec concernée** avant d'aller plus loin, et la substitution est notée en ruling.

- [ ] **Step 6: Commit**

```bash
git add .superpowers/sdd/2026-11-03-20-articles-courts-lot8/
git commit -m "feat(lot8): pre-vol des cibles de maillage, 11 collections"
```

---

### Task 2: PAA des 20 requêtes (les deux stores)

**Files:**
- Create: `Niches/arbre-a-chat/_donnees/paa/paa-2026-11-03.json`, `Niches/doudou-peluche/_donnees/paa/paa-2026-11-03.json`
- Create: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t2.py`

**Interfaces:**
- Consumes: les requêtes principales des deux specs § 3.
- Produces: deux fichiers au format `{requête: {"q","paa","top"}}`, lus par les tâches 4 à 7.

- [ ] **Step 1: Écrire le contrôle d'unicité inter-articles**

```python
def test_aucune_paa_partagee_entre_deux_articles():
    choix = json.load(open("faq_choisie.json"))   # {handle: [question, ...]}
    vues = {}
    for handle, questions in choix.items():
        for q in questions:
            assert q not in vues, f"« {q} » déjà prise par {vues.get(q)}"
            vues[q] = handle

def test_quatre_paa_minimum_par_requete():
    for requete, bloc in json.load(open(FICHIER)).items():
        assert len(bloc.get("paa", [])) >= 4, requete
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t2.py`
Expected: FAIL, fichiers absents.

- [ ] **Step 3: Récolter les PAA, Chrome visible, profil neuf**

Run: `python3 _Scripts/paa_google.py <requête 1> ... <requête 5>` par paquets de 5, 8 s entre requêtes. Une requête qui rend `{"erreur": "captcha"}` se relance seule après 10 min de refroidissement. Le challenge `/sorry/` ne se lève qu'avec le temps : ne pas insister dans la même minute.

- [ ] **Step 4: Choisir 4 à 5 questions par article et écrire `faq_choisie.json`**

Les questions entrent **verbatim**. Le choix n'est pas « les 4 premières » : sur les quatre requêtes litière, Google sert les mêmes génériques, et le ruling du 02/11 impose de préférer une question plus étroite mais propre à sa page. Filtrer les filtres interactifs de Google et les questions en anglais, qui ne sont pas des PAA.

- [ ] **Step 5: Lancer, vérifier le PASS**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t2.py`
Expected: PASS, 20 requêtes à 4 PAA minimum, zéro question partagée.

- [ ] **Step 6: Commit**

```bash
git add Niches/arbre-a-chat/_donnees/paa/ Niches/doudou-peluche/_donnees/paa/ .superpowers/sdd/2026-11-03-20-articles-courts-lot8/
git commit -m "feat(lot8): PAA des 20 requetes, zero doublon inter-articles"
```

---

### Task 3: Les 20 images à la une

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/articles/images_urls.json`, `Niches/arbre-a-chat/build-theme/articles/unes.json`
- Create: `Niches/doudou-peluche/build-theme/articles/une-<handle>.png` × 10
- Create: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t3.py`

**Interfaces:**
- Produces: clés `ch-l8-<sujet>` dans `images_urls.json` (sans extension dans la clé, `.webp` servi), et les 10 PNG Calinuage. Les tâches 4 et 5 posent `image` et `image_alt` / `alt` depuis `alts.json`.

- [ ] **Step 1: Écrire le contrôle de collision de nom**

```python
def test_aucune_cle_l8_ne_reutilise_un_nom_deja_pris():
    deja = set(json.load(open(IMAGES_URLS)))
    for cle in CLES_L8:
        assert cle not in deja, f"{cle} existe deja : Files servirait l'ancienne image"

def test_dix_alt_pour_dix_images():
    assert len(json.load(open("alts.json"))) == 10
```

- [ ] **Step 2: Lancer, vérifier l'échec**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t3.py`
Expected: FAIL, `CLES_L8` vide ou `alts.json` absent.

- [ ] **Step 3: Sourcer, recadrer, téléverser**

Pexels par Firecrawl avec User-Agent navigateur (l'URL directe rend 403), cadence 5 s. Requêtes visant **l'objet et la scène**, pas la personne : la photo de bébé ramène des femmes sur la majorité des résultats et le gate HALAL les interdit toutes. Recadrage paysage 1600x900, sujet au centre. Vérifier à l'œil chaque photo avant de la retenir. `sips -Z` agrandit une petite image : mesurer avant.

- [ ] **Step 4: Écrire les `alt` sur ce que la photo montre vraiment**

Un `alt` qui décrit une intention plutôt que le fichier servi est une description fausse au sens du gate HALAL. Si aucune photo ne rend le sujet, l'`alt` décrit ce qu'on a trouvé, pas ce qu'on cherchait.

- [ ] **Step 5: Lancer, vérifier le PASS, puis relire le CDN**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t3.py`
Expected: PASS. Puis `curl` d'une URL `ch-l8-*` téléversée et comparaison de taille avant/après, pour prouver que Files n'a pas servi une ancienne image.

- [ ] **Step 6: Commit**

```bash
git add Niches/arbre-a-chat/build-theme/articles/ Niches/doudou-peluche/build-theme/articles/ .superpowers/sdd/2026-11-03-20-articles-courts-lot8/
git commit -m "feat(lot8): 20 images a la une, prefixe ch-l8 neuf"
```

---

### Task 4: Manifeste Chateliers, 10 fiches

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/articles/lot8.json`

**Interfaces:**
- Consumes: `cibles.json` (tâche 1), `faq_choisie.json` (tâche 2), `alts.json` (tâche 3).
- Produces: `lot8.json`, liste de 10 objets au format exact de `lot7.json` : `handle, title, format:"court", enrichi:true, tags, summary, author, image, image_alt, collection, produit_encart, title_tag, description_tag, faq, publish`.

- [ ] **Step 1: Écrire les 10 fiches, handles et requêtes de la spec Chateliers § 3**

Dates `publish` : 21/11 au 30/11 à 08:00:00Z, dans l'ordre du § 3. `produit_encart` et `collection` viennent de `cibles.json`, jamais inventés.

- [ ] **Step 2: Lancer le gate hors ligne sur le manifeste seul**

Run: `cd Niches/arbre-a-chat/build-theme && python3 verif_articles_lot2.py articles/lot8.json --hors-ligne`
Expected: les refus portent sur les corps absents, **pas** sur les champs de fiche. Zéro refus de borne, de tag, de kicker, de collection, de FAQ.

- [ ] **Step 3: Commit**

```bash
git add Niches/arbre-a-chat/build-theme/articles/lot8.json
git commit -m "feat(chateliers): manifeste lot 8, 10 fiches courtes"
```

---

### Task 5: Manifeste Calinuage, 10 fiches

**Files:**
- Modify: `Niches/doudou-peluche/build-theme/articles/manifeste.json`

**Interfaces:**
- Consumes: `cibles.json`, `faq_choisie.json`, `alts.json`.
- Produces: 10 entrées ajoutées à `manifeste["articles"]`, au format exact des 13 fiches courtes du 02/11 : `handle, titre, format:"court", tags, title_tag, description_tag, resume, image, alt, produit_encart, collection, publier_le`.

- [ ] **Step 1: Ajouter les 10 fiches, handles et requêtes de la spec Calinuage § 3**

Dates `publier_le` : 19/11 au 28/11 à 08:00:00Z, dans l'ordre du § 3. **Ne pas toucher aux 19 fiches existantes** : les six du 01/11 n'ont pas de champ `format` et doivent continuer à être lues comme `long`.

- [ ] **Step 2: Lancer le gate hors ligne**

Run: `cd Niches/doudou-peluche/build-theme && python3 outils/gate_articles.py --hors-ligne`
Expected: les refus portent sur les corps absents des 10 nouveaux. Les 19 fiches existantes restent à zéro refus.

- [ ] **Step 3: Commit**

```bash
git add Niches/doudou-peluche/build-theme/articles/manifeste.json
git commit -m "feat(calinuage): 10 fiches courtes sieste et cadeau"
```

---

### Task 6: Les 10 corps Chateliers

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/articles/<handle>.html` × 10

- [ ] **Step 1: Écrire les 10 corps au gabarit du format court**

Ordre : intro 3 temps, encart réponse rapide, encart à retenir (4 puces d'une ligne), sommaire vide rempli en JS, 3 à 5 H2 de fond, 1 tableau, H2 FAQ avec les PAA en `<h3>`, H2 commerciale. Matière : spec § 5. Le lien de guide de la spec § 4 est obligatoire et sa cible doit être en ligne avant la date de la source.

- [ ] **Step 2: Lancer le gate hors ligne**

Run: `cd Niches/arbre-a-chat/build-theme && python3 verif_articles_lot2.py articles/lot8.json --hors-ligne`
Expected: 10/10 articles conformes.

- [ ] **Step 3: Commit**

```bash
git add Niches/arbre-a-chat/build-theme/articles/
git commit -m "feat(chateliers): 10 corps courts, lot 8"
```

---

### Task 7: Les 10 corps Calinuage

**Files:**
- Create: `Niches/doudou-peluche/build-theme/articles/<handle>.html` × 10

- [ ] **Step 1: Écrire les 10 corps au gabarit du format court**

Même ordre qu'en tâche 6. **Aucune durée de sommeil** : les articles sieste décrivent ce qui change dans la journée, les signes de fatigue et la méthode, pas un nombre d'heures. Un tableau de sieste sans heures se construit sur les repères observables (temps d'éveil qui s'allonge, nombre de siestes qui tombe), pas sur des durées chiffrées.

- [ ] **Step 2: Lancer le gate hors ligne**

Run: `cd Niches/doudou-peluche/build-theme && python3 outils/gate_articles.py --hors-ligne`
Expected: zéro refus sur les 29 fiches.

- [ ] **Step 3: Commit**

```bash
git add Niches/doudou-peluche/build-theme/articles/
git commit -m "feat(calinuage): 10 corps courts, sieste et cadeau"
```

---

### Task 8: Gates complets en ligne, les deux stores

**Files:**
- Create: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t8.py`

- [ ] **Step 1: Écrire le contrôle d'ordre de parution des liens internes**

```python
def test_un_lien_de_guide_ne_vise_jamais_une_cible_plus_tardive():
    # Chateliers #4, #5, #10 et Calinuage #3, #4, #5, #10 lient des cibles du lot.
    for source, cible in liens_du_lot():
        assert date(cible) < date(source), f"{source} lie {cible}, qui parait apres"
```

- [ ] **Step 2: Lancer, vérifier l'échec sur un lien volontairement inversé**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t8.py --negatif`
Expected: FAIL annoncé, le contrôle attrape l'inversion.

- [ ] **Step 3: Lancer les deux gates en ligne**

Run: `cd Niches/arbre-a-chat/build-theme && python3 verif_articles_lot2.py --negatif && python3 verif_articles_lot2.py --negatif-reseau && python3 verif_articles_lot2.py articles/lot8.json`
Run: `cd Niches/doudou-peluche/build-theme && python3 outils/gate_articles.py --negatif && python3 outils/gate_articles.py`
Expected: 10/10 côté Chateliers, zéro refus côté Calinuage, contrôles négatifs verts.

- [ ] **Step 4: Commit**

```bash
git add .superpowers/sdd/2026-11-03-20-articles-courts-lot8/
git commit -m "test(lot8): ordre de parution des liens internes, gates verts"
```

---

### Task 9: Envoi programmé

**Files:**
- Create: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t9.py`

**Interfaces:**
- Consumes: `lot8.json` et `manifeste.json`, pour la liste des 20 handles et leur date attendue.

- [ ] **Step 1: Écrire le contrôle de programmation**

```python
def test_creation_ne_publie_pas():
    # articleCreate publie par defaut : l'incident du 02/11 a mis 13 articles en ligne.
    for handle in HANDLES_DU_LOT:
        a = lire_article(handle)
        assert a["isPublished"] is False, handle
        assert a["publishedAt"] > maintenant(), handle
```

- [ ] **Step 2: Envoyer un seul article, le premier, et lire la sortie**

Run: `cd Niches/doudou-peluche/build-theme && python3 outils/envoyer_articles.py --un sieste-bebe`
Expected: la sortie dit **« programmé »**, pas « publié ». Si elle dit « publié », arrêter l'envoi et corriger avant les 19 autres.

- [ ] **Step 3: Lancer le contrôle sur cet article**

Run: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t9.py --un sieste-bebe`
Expected: PASS, `isPublished` faux et date future.

- [ ] **Step 4: Envoyer les 19 restants, puis contrôler les 20**

Run: les deux envoyeurs, puis `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t9.py`
Expected: 20/20 programmés, aucune date au passé.

- [ ] **Step 5: Commit**

```bash
git add .superpowers/sdd/2026-11-03-20-articles-courts-lot8/
git commit -m "feat(lot8): 20 articles programmes, 19 au 30/11"
```

---

### Task 10: Liens retour différés et registre

**Files:**
- Create: `docs/superpowers/plans/2026-11-03-20-articles-courts-lot8-registre.md`

- [ ] **Step 1: Lancer les deux poseurs de liens retour en blanc**

Run: `python3 Niches/doudou-peluche/build-theme/outils/poser_liens_retour.py --blanc` et l'équivalent Chateliers.
Expected: ils **sautent** tout lien dont la cible n'est pas encore en ligne, et le disent. Aucun lien posé aujourd'hui : les cibles paraissent entre le 19 et le 30/11.

- [ ] **Step 2: Écrire le registre**

Les rulings pris en route, les substitutions de collection de la tâche 1, les requêtes PAA qui ont pris un captcha, les liens retour restant à poser et leur date d'ouverture.

- [ ] **Step 3: Commit**

```bash
git add docs/superpowers/plans/
git commit -m "docs(lot8): registre d'execution et liens retour differes"
```

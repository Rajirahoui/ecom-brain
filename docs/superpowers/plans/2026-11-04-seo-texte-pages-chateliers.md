# Plan : le texte des pages Chateliers, passe SEO 2026-11

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** amener chaque page commerciale de Chateliers au niveau de texte que la-fontaine-chat.com obtient 1 vente par jour avec, sans copier sa rédaction au conditionnel ni son bourrage de mot-clé.

**Architecture:** les textes de collection vivent dans un fichier source markdown poussé par un script existant vers le métachamp `custom.texte_seo` (rich text). Les descriptions de fiche vivent dans `descriptionHtml` et se poussent par `productUpdate`. Aucun générateur de thème n'est relancé : les sections Liquid portent des patchs directs qu'une régénération effacerait.

**Tech Stack:** Shopify Admin GraphQL 2025-07 (client credentials, 24 h), Python 3 sans dépendance, `seo_audit.py` du vault pour les contrôles, Ubersuggest MCP FR locId 2250 pour les volumes.

**Spec:** `Niches/arbre-a-chat/SEO — teardown la-fontaine-chat.com, le texte des pages (2026-11-04).md`

## Global Constraints

- GATE HALAL : zéro chiffre, avis ou témoignage inventé · zéro fausse urgence ou rareté · délai annoncé ≤ 30 j · aucun visage d'homme, aucune femme sur les images.
- Zéro tiret cadratin dans tout texte écrit (store, vault, réponses). Puces d'une ligne.
- Gras : 2 à 6 `<strong>` par texte, **jamais dans un Hn** (double signal). Chaque occurrence doit avoir une utilité de lecture.
- Aucune page ne choisit son mot-clé ailleurs que dans `Niches/arbre-a-chat/SEO — Carte mots-clés.md`. Une page sans ligne dans la carte est hors contrat : on écrit la ligne avant le texte.
- Volumes : Ubersuggest, France, locId 2250, graphie **sans accents**, date portée sur chaque ligne. Jamais un autre outil dans le même tableau.
- Toute page se juge d'abord à 390 px de large.
- Les données fournisseur se reprennent telles qu'annoncées, sans embellir. Pas de section « ce que nous ne savons pas ».
- Aucun passage en ligne d'un contenu nouveau sans relecture de Raji sur le premier exemplaire du lot.

## Review Focus

- `poser_textes_collection.py` remplace le métachamp **en entier** : une édition partielle du fichier source écrase le reste du texte. Le contrôle est un comptage de mots avant et après, par collection.
- `metafieldsSet` refuse une valeur vide : retirer un texte passe par `metafieldsDelete`, sinon l'appel échoue sans que le texte bouge.
- Un `<strong>` posé dans un `<h2>` ou à l'intérieur d'un `<a>` passe le parseur sans erreur et viole la règle : le contrôle doit lire l'arbre rich text, pas le HTML source.
- `productUpdate` sur `descriptionHtml` remplace la description entière : le gabarit de fiche doit partir du texte actuel relu par l'API, jamais d'une page blanche.
- Un bloc FAQ déjà rendu par le thème ferait doublon avec une FAQ posée dans la description, et un `FAQPage` décalé d'une question est pire qu'absent : vérifier le rendu avant d'écrire.
- Une écriture relue conforme par l'API peut rester invisible 8 minutes sur le storefront : contrôler par relecture API, puis une seule navigation par page après la fenêtre de throttle.

---

### Task 1 : gras de requête et chaîne de collections sœurs

**Files:**
- Modify: `Niches/arbre-a-chat/SEO — textes de collection (2026-10-13).md` (les 5 blocs entre `<!-- debut -->` et `<!-- fin -->`)
- Run: `Niches/arbre-a-chat/build-theme/poser_textes_collection.py`
- Test: `Niches/arbre-a-chat/build-theme/verif_gras_collection.py` (à créer)

**Interfaces:**
- Consomme : le fichier source et le script de pose existants, inchangés.
- Produit : 5 textes portant 4 à 6 `<strong>` et un lien vers une collection sœur, lus par les tâches suivantes comme état de référence.

Décision de rédaction, parce que le relevé du 04/11 montre **0 occurrence de la requête disponible en paragraphe** sur 4 textes sur 5 : on ne pose pas un gras sur un mot absent, et on ne répète pas la requête pour l'habiller. Par texte : **2 à 3 gras portant la requête**, obtenus en reformulant une phrase existante par section là où la requête se lit naturellement, et **2 à 3 gras portant le fait décisif** (la cote, le calcul, la règle de pose). Total 5 par texte, dans le plafond du vault.

Chaîne de liens à fermer, ancre = le nom de la collection visée : `arbres-a-chat` vers `griffoirs` · `griffoirs` vers `arbres-muraux` · `arbres-muraux` vers `arbre-a-chat-sol-plafond` · `pieces-de-rechange` vers `arbres-a-chat`. Les liens `arbres-a-chat` vers `sol-plafond` et `sol-plafond` vers `arbres-muraux` existent déjà et ne se refont pas.

- [ ] **Step 1 : écrire le contrôle qui échoue**

```python
# verif_gras_collection.py, contrôle lu sur l'arbre rich text relu par l'API
def test_gras_hors_titre_et_plafond():
    for handle, arbre in textes_en_ligne().items():
        gras = runs_gras(arbre)                      # [(texte, dans_heading, dans_lien)]
        assert 4 <= len(gras) <= 6, (handle, len(gras))
        assert not any(d for _, d, _ in gras), handle   # jamais dans un Hn
        assert not any(l for _, _, l in gras), handle   # jamais dans un lien
        assert liens_collections(arbre), handle          # au moins une collection sœur
```

- [ ] **Step 2 : lancer le contrôle et vérifier qu'il échoue**

Run : `python3 verif_gras_collection.py`
Attendu : ECHEC, 1 gras au lieu de 4 sur les 5 collections, aucune sœur sur `griffoirs`, `arbres-muraux`, `pieces-de-rechange`.

- [ ] **Step 3 : relever le compte de mots de référence, par collection**

Run : `python3 verif_gras_collection.py --mots`
Noter les 5 valeurs. Elles servent de garde-fou contre un écrasement du métachamp.

- [ ] **Step 4 : éditer les 5 blocs du fichier source**

Par bloc : reformuler une phrase par section pour y placer la requête, poser les `<strong>`, ajouter le `<a href>` vers la collection sœur dans un paragraphe de corps, haut dans le texte, ancre descriptive. Ne toucher à rien d'autre.

- [ ] **Step 5 : pousser à blanc, puis écrire**

Run : `python3 poser_textes_collection.py` puis `python3 poser_textes_collection.py --ecrire`
Attendu : 5 collections relues, et pour chacune un compte de mots à plus ou moins 3 % de la valeur du Step 3.

- [ ] **Step 6 : lancer le contrôle et vérifier qu'il passe**

Run : `python3 verif_gras_collection.py` puis `python3 seo_audit.py --check motscles`
Attendu : PASS sur les deux.

- [ ] **Step 7 : commit**

```bash
git add "Niches/arbre-a-chat/SEO — textes de collection (2026-10-13).md" Niches/arbre-a-chat/build-theme/verif_gras_collection.py
git commit -m "feat(chateliers): la requete entre dans la zone chaude des textes de collection"
```

---

### Task 2 : les quatre collections sans texte

**Files:**
- Modify: `Niches/arbre-a-chat/SEO — Carte mots-clés.md` (§ 1, deux lignes neuves)
- Modify: `Niches/arbre-a-chat/SEO — textes de collection (2026-10-13).md` (deux blocs neufs)
- Modify: `Niches/arbre-a-chat/build-theme/poser_textes_collection.py` si la liste des handles y est figée

**Interfaces:**
- Consomme : le gabarit de texte validé en Task 1 (5 H2, H3, listes, FAQ, 1 sœur, 4 à 6 gras).
- Produit : `hamac-chat` et `niche-pour-chat` entrent dans le contrat de la carte.

`accessoires` a déjà sa ligne dans la carte (`herbe a chat`, 14 800, conservé le 03/09) et attend seulement son texte. `frontpage` est la collection par défaut de Shopify, pas une page d'atterrissage : elle ne reçoit pas de texte, on vérifie qu'elle ne se positionne pas et on le consigne.

- [ ] **Step 1 : relever les volumes des deux requêtes manquantes**

Ubersuggest FR locId 2250, sans accents : `hamac pour chat`, `hamac chat`, `niche pour chat`, `niche chat interieur`, plus les occupants du top 10 comptés en trois familles. Porter la date.

- [ ] **Step 2 : écrire les deux lignes dans la carte § 1**

Format imposé par la carte : mot-clé, volume, SD, occupants, produit attendu, intention, page cible, statut, priorité, secondaires.

- [ ] **Step 3 : contrôler la cannibalisation**

Les trois contrôles du § 4 de la carte, contre `arbres-a-chat` et contre les fiches `hamac-mural`, `hamac-radiateur`, `hamac-fenetre`, `cabane-bois`.
Attendu : aucune requête portée deux fois. Si recouvrement, la fiche garde la requête longue et la collection prend la générique.

- [ ] **Step 4 : écrire les trois textes**

`accessoires`, `hamac-chat`, `niche-pour-chat`, au gabarit de Task 1, 500 à 600 mots, matière réelle uniquement (cotes, matières, charges annoncées par le fabricant).

- [ ] **Step 5 : pousser et relire**

Run : `python3 poser_textes_collection.py --ecrire` puis `python3 verif_gras_collection.py`
Attendu : 8 collections textées, PASS.

- [ ] **Step 6 : trancher `frontpage`**

Lire la balise canonical et l'état d'indexation de `/collections/frontpage`. Si elle est indexable, la sortir de l'index et consigner la décision dans la carte § 2 (requêtes écartées, avec leur raison).

- [ ] **Step 7 : commit**

```bash
git add "Niches/arbre-a-chat/SEO — Carte mots-clés.md" "Niches/arbre-a-chat/SEO — textes de collection (2026-10-13).md"
git commit -m "feat(chateliers): hamac, niche et accessoires entrent au contrat de mots-cles"
```

---

### Task 3 : le gabarit de fiche sur les 38 fiches

**Files:**
- Create: `Niches/arbre-a-chat/Fiches — gabarit texte long (2026-11-04).md` (source, une section par handle)
- Create: `Niches/arbre-a-chat/build-theme/poser_fiches_texte.py` (pose `descriptionHtml`, `--ecrire`, `--retour`)
- Create: `Niches/arbre-a-chat/build-theme/verif_fiches_texte.py` (contrôle)

**Interfaces:**
- Consomme : la description actuelle relue par l'API, les cotes du sourcing (`Sourcing — tableau produits.md`), les PAA récoltées par `_Scripts/paa_google.py`.
- Produit : 38 descriptions de 350 à 450 mots portant 4 blocs normés.

Gabarit retenu, calqué sur celui qui marche chez le concurrent et compatible avec nos règles : accroche de 3 lignes qui nomme les pièces visibles · bloc specs en liste, une ligne par champ · H2 « Comment ça marche » ou « Ce que vous montez », le mécanisme en langage simple, les gestes en gras · H2 « Dans le colis », liste exacte · H2 « Questions fréquentes », 5 H3 issus des PAA réelles, réponses de 2 lignes · 1 lien vers la fiche sœur de la même collection, ancre descriptive.

- [ ] **Step 1 : vérifier le rendu actuel d'une fiche avant d'écrire**

Lire `/products/le-massif` en page servie, après la fenêtre de throttle, une seule navigation. Relever : la description est-elle rendue une ou deux fois, le thème rend-il déjà une FAQ ou un bloc caractéristiques, le `Product` JSON-LD reprend-il la description.
Attendu : la réponse décide si la FAQ va dans la description ou dans un métachamp `custom.faq` rendu par la section.

- [ ] **Step 2 : écrire le contrôle qui échoue**

```python
def test_gabarit_fiche():
    for handle, html in descriptions_en_ligne().items():
        assert 330 <= mots(html) <= 480, (handle, mots(html))
        assert blocs(html) >= {"specs", "colis", "faq"}, handle
        assert 2 <= gras(html) <= 6, handle
        assert liens_internes(html) >= 1, handle
        assert not motifs_interdits(html), handle   # conditionnel, chiffre non sourcé, aveu d'ignorance
```

- [ ] **Step 3 : lancer le contrôle et vérifier qu'il échoue**

Run : `python3 verif_fiches_texte.py`
Attendu : ECHEC sur 38 fiches, médiane 143 mots, 0 bloc colis, 0 FAQ, 0 lien interne.

- [ ] **Step 4 : récolter les PAA des 5 familles de produit**

Run : `python3 _Scripts/paa_google.py "arbre a chat" "griffoir chat" "arbre a chat mural" "hamac chat" "niche pour chat" --sortie paa-fiches-2026-11-04.json`
Le flag `--sortie` écrase : un fichier par run, puis fusion. Chrome visible, profil neuf, 8 s entre requêtes.

- [ ] **Step 5 : écrire la première fiche et la faire relire**

`le-massif`, au gabarit complet. La soumettre à Raji avant d'écrire les 37 autres.

- [ ] **Step 6 : écrire les 37 restantes, par famille**

Arbres au sol, muraux, griffoirs, hamacs et perchoirs, pièces de rechange et accessoires. Les specs viennent du tableau de sourcing, pas d'une estimation.

- [ ] **Step 7 : pousser, relire, contrôler**

Run : `python3 poser_fiches_texte.py --ecrire` puis `python3 verif_fiches_texte.py` puis `python3 seo_audit.py --check all`
Attendu : PASS. Compter les produits `ACTIVE` après la passe : une app peut en avoir repassé en `DRAFT` entre-temps.

- [ ] **Step 8 : commit**

```bash
git add "Niches/arbre-a-chat/Fiches — gabarit texte long (2026-11-04).md" Niches/arbre-a-chat/build-theme/poser_fiches_texte.py Niches/arbre-a-chat/build-theme/verif_fiches_texte.py
git commit -m "feat(chateliers): les fiches passent au gabarit long, colis et FAQ"
```

---

### Task 4 : mesurer les 174 articles du concurrent

**Files:**
- Create: `Niches/arbre-a-chat/SEO — les 174 articles de la-fontaine-chat (2026-11-04).md`

**Interfaces:**
- Consomme : la liste d'URL déjà extraite du sitemap (245 URL, dont 176 sous `/blogs/infos`).
- Produit : le chiffre qui manque au teardown, et la décision sur notre format court.

Lecture seule, aucune écriture sur nos pages. Peut tourner en parallèle des tâches 1 à 3.

- [ ] **Step 1 : relever 20 articles, pas 174**

Un échantillon de 20 pris au hasard sur les 176 URL, cadence 4 s, retry sur 429 à 15, 30, 45 s. Relever par article : mots, nombre de H2 et H3, gras, liens internes sortants, présence d'une FAQ, présence d'un encart à retenir, auteur, date, destination commerciale du CTA.

- [ ] **Step 2 : conclure sur deux questions**

Leur médiane de longueur tient-elle le format court décidé le 02/11 (700 à 900 mots) ou le contredit-elle. Et combien de leurs articles lient une fiche ou une collection, ce qui dit si leur blog vend ou décore.

- [ ] **Step 3 : commit**

```bash
git add "Niches/arbre-a-chat/SEO — les 174 articles de la-fontaine-chat (2026-11-04).md"
git commit -m "docs(chateliers): releve des articles du concurrent fontaine"
```

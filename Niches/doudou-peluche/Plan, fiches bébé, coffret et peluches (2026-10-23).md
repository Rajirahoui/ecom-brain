---
type: plan
niche: doudou-peluche
date: 2026-10-23
---

# Fiches bébé, coffret et peluches : plan d'exécution

> **Pour l'agent :** exécuter avec `superpowers:executing-plans`, tâche par tâche, cases `- [ ]`.

**But :** les 19 produits poussés par DSERS le 23/10 deviennent des fiches Calinuage finies, en DRAFT jusqu'au GO de Raji ; le coffret « doudou + serviette + lange » existe.

**Architecture :** même chaîne que les peluches du 20-21/10. `donnees/fiches_peluches.py` porte le moteur (`poser_fiche`), un nouveau module `donnees/fiches_bebe.py` porte les données bébé, `donnees/fiches_couleurs.py` scinde une couleur ou un animal en fiche, `carrousel_peluches.py` fait les carrousels img2img. Tout dans `Niches/doudou-peluche/build-theme/`.

**Pile :** Python 3 stdlib, Admin API GraphQL 2026-10 via `boutique.graphql`, tests `python3 tests/tous.py`.

**Décisions de Raji (23/10) :** bébé d'abord (B1, B3, B4, B5, B6), puis coffret, puis E2-E6, puis les 9 nouveaux après contrôle ; Pochita et Barbapapa archivés (fait) ; coffret = une peluche au choix + B1 + B6 ; une couleur ou un animal = une fiche (règle du 21/10).

## Contraintes globales

- Produits en `DRAFT` après passage du script ; jamais `ACTIVE` sans GO de Raji.
- Zéro tiret cadratin, zéro âge (`\d+ mois|ans`, `3+`, `0-3`), zéro « certific », « EN 71 », « norme », « dès la naissance » dans toute copy et tout alt.
- Coefficient = prix affiché / (achat + port) ≥ 2,5 (franchise 293 B : affiché = encaissé). Port inconnu = 1,99 € (choix de Claude, valeur la plus vue le 16/10).
- Paliers de prix : 19,90 · 24,90 · 29,90 · 34,90 · 39,90 · 44,90 ; le plus bas qui passe ×2,5.
- SEO : `seo_titre` ≤ 60 caractères, `seo_desc` 120 à 160 ; H1 commence par le mot-clé (« Doudou plat lapin… », « Lange… », « Peluche… »).
- Photos : aucune femme (même une main), aucune personne sur les visuels générés, aucun texte étranger, aucune photo fournisseur publiée (CDN AliExpress `S` + 32 hex).
- Une couleur ou un animal = une fiche ; tailles = choix sur la fiche. Exception validée : imprimés d'un même doudou plat ou lange = choix sur une fiche.

## Points de vigilance (aucun test ne les couvre seul)

1. Variante fournisseur plus chère que le palier (2 couches Honeyzone à 21,42 €) : prix par variante, sinon variante supprimée.
2. Option « Ships From » (China Mainland) : supprimée de la fiche, pas traduite.
3. Copy qui promet une matière non lue dans la description DSERS : interdit.
4. Fiche scindée par `fiches_couleurs.py` : nouveau produit sans mapping DSERS ; ajouter la ligne au tableau de mapping.
5. `poser_fiche` ne touche pas au statut : le DRAFT doit être posé explicitement.

## Produits (ids Shopify)

| Clé | Produit | Id | Coût DSERS |
|---|---|---|---|
| B1 | doudou plat gaze, 11 imprimés | 16108589449547 | 4,34 à 4,66 |
| B3 | oie au prénom, 16 coloris | 16108597018955 | 9,30 |
| B4 | couverture Honeyzone, 9 variantes | 16108589482315 | 12,44 à 21,42 |
| B5 | plaid tricot, 5 coloris | 16108589515083 | 9,50 à 13,73 |
| B6 | lange mousseline ours | 16108589547851 | 6,19 |
| E2 | girafe 20/30 cm | 16108589351243 | 5,42 à 9,15 |
| E3 | tricératops pastel 30/50 cm | 16108589384011 | 7,35 à 20,53 |
| E4 | dinosaures A-D | 16108589416779 | 6,98 à 7,33 |
| E5 | tortue verte 22/28 cm | 16108589285707 | 6,44 à 10,29 |
| E6 | hérisson 11 à 22 cm | 16108589252939 | 4,40 à 12,50 |
| N1-N9 | oie 50 cm, ours Saint-Valentin, tortue réaliste, singe, jungle ×12, poulet, lapin étoile, avocat, ours cœur | 16108589678923, 16108589646155, 16108589580619, 16108589121867, 16108589089099, 16108589056331, 16108589023563, 16108588990795, 16108588958027 | voir Shopify |

---

### Tâche 1 : moteur réutilisable et DRAFT

**Fichiers :** modifier `donnees/fiches_peluches.py` (`poser_fiche`, `metachamps`) ; test `tests/test_donnees.py`.

**Produit :** `poser_fiche(env, cle, transport=None, fiches=None)` ; `fiches` par défaut `FICHES`. Clés optionnelles d'une fiche : `"type"` (défaut `"Peluche"`), `"format"` (défaut `"peluche"`), `"statut"` (si présent, envoyé tel quel dans `productUpdate`).

- [ ] Test `test_poser_fiche_pose_le_statut_et_le_type` : transport factice qui enregistre les appels ; une fiche minimale avec `"statut": "DRAFT", "type": "Lange", "format": "lange"` ; l'input `productUpdate` contient `status == "DRAFT"`, `productType == "Lange"` et le métachamp `cal.format == "lange"`.
- [ ] Lancer, voir l'échec. Implémenter. Relancer `python3 tests/tous.py` : tout vert, les peluches existantes inchangées (défauts).
- [ ] Commit `feat(calinuage): poser_fiche accepte un autre catalogue, un type et un statut`.

### Tâche 2 : relevé des 5 produits bébé

**Fichiers :** créer `_donnees/bebe-2026-10-23.json` (sous `Niches/doudou-peluche/`).

- [ ] Pour B1, B3, B4, B5, B6 : lire `descriptionHtml`, options, variantes, coût et médias par l'Admin API ; relever dimensions, matière, nombre de couches, poids si écrit. Port : valeur du relevé 16/10 si connue (B1 1,99 ; B4 0 ; B3 2,15), sinon 1,99.
- [ ] Ouvrir chaque photo (Read) : noter par id média `garder` / `refus` + raison (femme, texte étranger, autre article, logo).
- [ ] Calculer pour chaque variante le palier ≥ ×2,5. B4 : 1 couche à 34,90 si ≥ ×2,5, variantes 2 couches à leur palier ou supprimées si > 44,90.
- [ ] Montrer à Raji le tableau prix par fiche (AskUserQuestion, une question) avant la tâche 3.

### Tâche 3 : fiches bébé

**Fichiers :** créer `donnees/fiches_bebe.py` (`FICHES_BEBE`, `poser(env, cles=None, transport=None)` qui appelle `fp.poser_fiche(..., fiches=FICHES_BEBE)`) ; test `tests/test_donnees.py`.

Chaque fiche a les clés de `fiches_peluches.FICHES` plus `"statut": "DRAFT"` et `"type"` / `"format"` : B1 `Doudou`/`doudou-plat`, B3 `Doudou`/`perso` (prénom brodé : réutiliser le gabarit `perso` existant, `templateSuffix` comme `produits_dev`), B4 `Lange`/`lange`, B5 `Plaid`/`plaid`, B6 `Lange`/`lange`. Option « Ships From » listée dans `"supprimer"`.

- [ ] Test `test_fiches_bebe_copy_conforme` : mêmes assertions que `test_fiches_peluches_copy_conforme`, sur `FICHES_BEBE`, plus `f["statut"] == "DRAFT"`.
- [ ] Test `test_fiches_bebe_coefficient` : pour chaque prix de `f["prix"]`, `float(prix) / (cout_max + port) >= 2.5`, avec `cout_max` et `port` lus dans `_donnees/bebe-2026-10-23.json`.
- [ ] Écrire les 5 fiches (copy à partir du BRIEF NICHE et du relevé uniquement). Tests verts.
- [ ] `python3 donnees/fiches_bebe.py` ; relire par l'API : statut DRAFT, titres FR, prix, options traduites, aucune option « Ships From ».
- [ ] Commit `feat(calinuage): cinq fiches bebe en brouillon`.

### Tâche 4 : carrousels bébé

**Fichiers :** modifier `carrousel_peluches.py` (entrées `SERIES` pour B1, B3, B4, B5, B6 sur le modèle de `kawaii-16`).

- [ ] `--plan B1` puis `--generer B1` ; montrer la planche à Raji ; ne pas enchaîner sans son OK sur ce premier carrousel.
- [ ] Les 4 autres ; contrôle visuel de chaque image (zéro personne, texte gravé = valeurs du relevé seulement).
- [ ] `--publier` chacun ; vérifier par l'API qu'aucun média de CDN AliExpress ne reste (`photos_fournisseur.est_fournisseur`).
- [ ] Commit.

### Tâche 5 : coffret

- [ ] Lire `economie.coffret` et la fiche coffret masquée du thème (commit be33f18) ; proposer à Raji, en une question, le prix au palier ≥ ×2,5 sur (peluche la plus chère + B1 + B6 + port).
- [ ] Poser le coffret en DRAFT avec le mécanisme déjà prévu par le thème ; test de coefficient comme tâche 3.
- [ ] Commit.

### Tâche 6 : peluches E2 à E6

- [ ] Relevé comme la tâche 2 (`_donnees/peluches-2026-10-23.json`).
- [ ] Fiches dans `fiches_peluches.FICHES` avec `"statut": "DRAFT"` ; familles multi-animaux ou multi-couleurs (E3, E4) scindées via `fiches_couleurs.py` (`VALEURS`, `FAMILLES`), et le test `test_fiches_couleurs_h1_seo_et_copy` mis à jour (compte de handles).
- [ ] Ajouter les fiches scindées au tableau de `DSERS, 28 fiches à relier (2026-10-21).md` (ou à une note du 23/10 sur le même modèle).
- [ ] Carrousels comme la tâche 4. Commit.

### Tâche 7 : les 9 nouveaux

- [ ] Contrôle par produit (photos, description, coefficient au palier ≤ 44,90) ; verdict garder / tomber avec raison ; une question à Raji avec la liste.
- [ ] Les gardés suivent la tâche 6. Les tombés passent en ARCHIVED.

### Fin

- [ ] `python3 tests/tous.py` vert ; comptage par l'API : tous les produits du 23/10 en DRAFT ou ARCHIVED, zéro ACTIVE.
- [ ] Ligne au `📜 Journal sessions.md` et à `_index.md` de la niche.

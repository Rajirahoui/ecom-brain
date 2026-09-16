# Bille — recherche de décors, rendu et installation v1

> Recherche menée le 2026-09-14. Régime : **projection**. La banque `raw/decors-reels/projection/` et la base cumulative ont été lues avant la recherche. Le contrôle `python3 _Scripts/decors_utilises.py luminaires --exclure` a été exécuté avant la sélection. Les huit décors du carrousel `bille-v1` et tous les logements déjà publiés dans la niche ont été exclus.

## Sélection retenue

### 1 — Chevet d'une chambre adulte à Plaisir

- **Article :** [PAP — colocation meublée de 68 m² à Plaisir](https://www.pap.fr/annonces/colocation-plaisir-r438300038)
- **Photo réelle :** [chambre vert pétrole avec lit double et chevet](https://cdn.pap.fr/photos/pap/cc/91/cc91aca5c89f46273b9bf269d2ea0906/c-p1.jpg)
- **Fichier versé :** `raw/decors-reels/projection/bille--chambre-adulte-plaisir.jpg`
- **Indices de vraie vie :** fenêtre PVC, radiateur, parquet mosaïque, placards blancs, lit et chevet de grande diffusion.
- **Habillage demandé :** lit entièrement fait, couette retombant des deux côtés, trois oreillers, plaid plié au pied.
- **Objet quotidien :** un livre fermé sans texte lisible sur le chevet.
- **Adaptation :** retirer filigrane et lampe existante ; recadrer au niveau du chevet ; poser exactement une Bille éteinte à une échelle crédible de 8,5 cm.
- **Projection médiane :** oui — chambre meublée accessible, propre et habitée, sans architecture spectaculaire.

### 2 — Chevet d'une chambre d'enfant à Serris

- **Article :** [PAP — appartement familial meublé de 107 m² à Serris](https://www.pap.fr/annonces/appartement-serris-77700-r453602398)
- **Photo réelle :** [chambre à deux lits simples et chevet central](https://cdn.pap.fr/photos/pap/96/af/96af4dc30ffc872e032691a13c11e57a/9-p1.jpg)
- **Fichier versé :** `raw/decors-reels/projection/bille--chambre-enfant-serris.jpg`
- **Indices de vraie vie :** lits simples, chevet central, parquet stratifié, fenêtre standard, convecteur et rideaux ordinaires.
- **Habillage demandé :** cadrage resserré sur un lit simple fait avec couette retombante, trois oreillers, plaid, tapis doux et une peluche posée à côté de la veilleuse.
- **Objet quotidien :** la peluche est l'unique objet volontairement décentré.
- **Adaptation :** retirer les trois lampes existantes, les serviettes et le filigrane ; supprimer tout art figuratif ; créer un décor enfant sobre sans personne ; poser exactement une Bille.
- **Projection médiane :** oui — appartement familial équipé de mobilier courant.

### 3 — Étagère de salon à Moisenay

- **Article :** [PAP — appartement meublé de 60 m² à Moisenay](https://www.pap.fr/annonces/appartement-moisenay-77950-r464601116)
- **Photo réelle :** [séjour avec canapé, tapis et étagère cubique](https://cdn.pap.fr/photos/pap/a6/dd/a6ddcbabc1b6b4e2f2b563a8c2a06427/a-p1.jpg)
- **Fichier versé :** `raw/decors-reels/projection/bille--salon-etagere-moisenay.jpg`
- **Indices de vraie vie :** canapé simple, tapis, buffet en mélaminé, table basse, salle à manger et étagère cubique de grande diffusion.
- **Habillage demandé :** trois coussins, plaid plié, tapis conservé, deux livres sans texte et une céramique abstraite dans les cases voisines.
- **Objet quotidien :** une télécommande neutre légèrement de travers sur le canapé.
- **Adaptation :** retirer tous les textes, tableaux, décorations murales, lampes existantes et filigrane ; recadrer à hauteur d'œil sur l'étagère ; poser exactement une Bille dans une case dégagée.
- **Projection médiane :** oui après simplification — l'ameublement et les proportions restent ceux d'un séjour français ordinaire.

### 4 — Coin bureau sombre dans une chambre à Nantes

- **Article :** [PAP — appartement meublé de 33 m² à Nantes](https://www.pap.fr/annonces/appartement-nantes-44000-r190409773)
- **Photo réelle :** [bureau vitré dans une chambre sombre](https://cdn.pap.fr/photos/pap/c5/53/c5535495a9edc03cdbb003e0ebd8a4b1/c-p1.jpg)
- **Fichier versé :** `raw/decors-reels/projection/bille--bureau-sombre-nantes.jpg`
- **Indices de vraie vie :** carrelage courant, radiateur, rideaux sombres, petit bureau, chaise de bureau et bord du lit.
- **Habillage demandé :** lit fait en arrière-plan avec trois oreillers et plaid, carnet fermé et tasse neutre sur le bureau.
- **Objet quotidien :** un crayon sans inscription posé de biais sur le carnet.
- **Adaptation :** retirer lampe de bureau, tableau, filigrane et câbles visibles ; recadrer très près du bureau ; poser exactement une Bille allumée, sans câble apparent après recharge.
- **Projection médiane :** oui — petit logement meublé aux finitions ordinaires, particulièrement crédible en faible lumière.

## Contrôle d'exclusion

- Quatre annonces et quatre villes distinctes : Plaisir, Serris, Moisenay et Nantes.
- Aucun décor du carrousel `bille-v1` n'est repris.
- Aucun logement ni URL de photo déjà publié dans la niche n'est repris.
- Les quatre fichiers source ont des hashes SHA-256 distincts.
- Le second contrôle global `python3 _Scripts/decors_utilises.py luminaires` a été exécuté après ce manifeste et avant toute génération : **aucune collision ne concerne cette passe Bille**. Le rapport global conserve six doublons historiques, tous limités à `cercle-v1` ↔ `silex-30-v1` ; ils sont antérieurs et hors du périmètre de cette production.

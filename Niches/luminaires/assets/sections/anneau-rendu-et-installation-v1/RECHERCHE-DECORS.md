# Anneau — décors réels des sections « Le rendu chez vous » et « L'installation »

> Recherche reprise le 2026-09-14 en régime **PROJECTION** après contrôle global avec `_Scripts/decors_utilises.py`. Les quatre bases initiales, déjà publiées pour Silex 30 ou Liseuse 30, ont été rejetées avant livraison. Les quatre bases retenues ci-dessous viennent de quatre autres annonces et de quatre autres villes. Aucune n'est utilisée par un autre carrousel ou une autre section de la niche.

## Sélection retenue

### 1 — Couloir de distribution ordinaire, Grenoble

- **Fichier local :** `raw/decors-reels/projection/anneau--couloir-grenoble.jpg`
- **Article :** [PAP — appartement à Grenoble](https://www.pap.fr/annonces/appartement-grenoble-38000-r465101130)
- **Photo réelle :** [couloir et rangement](https://cdn.pap.fr/photos/pap/3b/6c/3b6c4de216b2744af948992ecfa089a6/3-p1.jpg)
- **Indices de vraie vie :** passage compact, murs blancs, stratifié clair, plinthes, ouverture cintrée, petit meuble à chaussures et rangement utilitaire.
- **Habillage demandé :** tapis de passage neutre, patère avec un seul manteau, panier rangé ; une enveloppe fermée posée de travers reste le seul objet oublié.
- **Adaptation :** retirer filigrane, luminaire et fournitures visibles ; cadrer le plafond bas et rendre lisibles deux portes de chambres standard ; poser un seul Anneau brun noyer.
- **Une famille française au salaire médian vit-elle ici ? Oui.** Architecture, finitions et rangement sont ceux d'un appartement courant, sans code de prestige.

### 2 — Chambre parentale ordinaire, Dijon

- **Fichier local :** `raw/decors-reels/projection/anneau--chambre-parentale-dijon.jpg`
- **Article :** [PAP — appartement à Dijon](https://www.pap.fr/annonces/appartement-dijon-21000-r462702179)
- **Photo réelle :** [chambre parentale](https://cdn.pap.fr/photos/pap/fb/25/fb250380d99f9efdc136b5d7ce2e52ab/f-p1.jpg)
- **Indices de vraie vie :** papier peint à motif, tête de lit rose rembourrée, stratifié clair, petites tables de chevet et proportions locatives ordinaires.
- **Habillage demandé :** drap-housse tendu, couette retombant des deux côtés, exactement trois oreillers et plaid plié au pied ; un livre fermé sur le chevet reste le seul objet oublié.
- **Adaptation :** retirer filigrane et lampes existantes ; recadrer légèrement vers le plafond bas ; poser un seul Anneau brun noyer au-dessus du lit sans luxifier la pièce.
- **Une famille française au salaire médian vit-elle ici ? Oui.** La chambre repose sur un mobilier accessible et des finitions domestiques courantes.

### 3 — Salon de T3 habité, Rennes

- **Fichier local :** `raw/decors-reels/projection/anneau--salon-t3-rennes.jpg`
- **Article :** [PAP — appartement à Rennes](https://www.pap.fr/annonces/appartement-rennes-35000-r464802084)
- **Photo réelle :** [salon et coin repas](https://cdn.pap.fr/photos/pap/9c/b1/9cb1f46915d75d13dc655591b3bdbab2/9-p1.jpg)
- **Indices de vraie vie :** canapé rouge, fauteuil en cannage, tables en bois, chaises dépareillées, radiateur noir, stratifié gris et portes standard.
- **Habillage demandé :** deux ou trois coussins, un plaid sur l'accoudoir, tapis sous la table basse ; un livre fermé légèrement de travers reste le seul objet oublié.
- **Adaptation :** retirer filigrane et ampoule nue ; conserver le mobilier disparate et la plante intentionnelle ; installer un seul Anneau brun noyer au centre du séjour.
- **Une famille française au salaire médian vit-elle ici ? Oui.** Le mobilier mélangé et les équipements visibles sont crédibles dans un T3 français courant.

### 4 — Entrée compacte, Lille

- **Fichier local :** `raw/decors-reels/projection/anneau--entree-lille.jpg`
- **Article :** [PAP — appartement à Lille](https://www.pap.fr/annonces/appartement-lille-59000-r465101750)
- **Photo réelle :** [entrée et rangement](https://cdn.pap.fr/photos/pap/69/55/69550f5e4ece704ec69f2826e9e0634e/6-p1.jpg)
- **Indices de vraie vie :** entrée étroite, porte blanche, grande armoire à miroir, panneau bois, stratifié clair et interrupteur standard.
- **Habillage demandé :** tapis uni, patère avec un seul manteau, panier tressé ; un trousseau de clés sur une tablette reste le seul objet oublié.
- **Adaptation :** retirer filigrane, ancien plafonnier, attrape-rêves et tapis écrit ; conserver la circulation serrée ; poser un seul Anneau brun noyer.
- **Une famille française au salaire médian vit-elle ici ? Oui.** Le volume étroit et le rangement de grande diffusion appartiennent à un logement ordinaire.

## Contrôles d'exclusion et d'unicité

- Aucun décor de `Niches/luminaires/assets/carrousels/anneau-v1/` n'est repris : ni chambre mansardée, ni couloir de château, ni salon soft-brutaliste, ni cuisine en chêne teinté, ni passage en palissandre, ni cuisine graphique.
- Les quatre URL refusées signalées par Raji (Melun, Concarneau, Champigny-sur-Marne et Sannois) ont disparu de cette passe.
- Après remplacement, `python3 _Scripts/decors_utilises.py luminaires` ne signale **aucune photo réutilisée impliquant `anneau-rendu-et-installation-v1`**. Le rapport global conserve uniquement des doublons historiques entre d'autres passes, hors du périmètre Anneau.

## Recherche neuve

Quatre nouvelles photographies PAP ont été ajoutées dans `raw/decors-reels/projection/`, avec le préfixe `anneau--`. La règle appliquée est désormais globale : un décor publié pour un produit, un carrousel ou une section n'est plus disponible pour un autre livrable.

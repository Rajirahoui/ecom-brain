# Prompts — Macaron, rendu et installation v1

> Outil intégré `imagegen`. Format demandé et obtenu : 1254 × 1254 px. Verrous fournisseur : variantes `04`, `02`, `09`, `06` et galerie `02`. Les textes ci-dessous consignent les prompts finaux ; les premières versions trop larges et la première étape 2 en coupe ont été rejetées.

## Verrou commun des rendus

```text
Photographie carrée de projection dans un logement français ordinaire réellement photographié. Le décor source verrouille architecture, perspective et indices de vraie vie. Supprimer tout luminaire d'origine et toute vue extérieure. Une seule variante Macaron par image. Chaque suspension garde exactement deux coques mates, le disque/anneau LED clair fin et continu, l'intérieur clair de la coque basse, le câble textile noir rectiligne et aucun bulbe visible. Allumée : anneau continu blanc chaud 2700 K et flux inférieur contenu. Aucun extérieur, reflet extérieur, personne, main, visage, texte, logo, filigrane, cote, prix ou claim.
```

## `rendu-01-sejour-familial-22m2.png`

```text
Base : macaron-sections--01-sejour-familial-22m2.jpg. Préserver la petite pièce familiale, parquet, radiateur et rangements. Retirer le plafonnier. Cadrer serré la table en fragments. Installer exactement trois Moutarde et rose identiques, en ligne et à même hauteur, bas des coques 65–75 cm au-dessus de la table. Coque haute : cylindre moutarde arrondi ; coque basse : bol rose poudré. Palette chêne clair, terre cuite et rose. Table dressée, une tasse légèrement décalée. Produit le plus proche : environ un cinquième à un quart de la hauteur.
```

La première génération a été recadrée parce que le produit n'occupait qu'environ 12–15 % de la hauteur.

## `rendu-02-cuisine-ilot-cottage.png`

```text
Base : macaron-sections--02-cuisine-ilot-cottage.jpg. Préserver cuisine blanche, bois clair, électroménager et îlot. Retirer les deux suspensions noires. Transformer fenêtres et porte vitrée en verre dépoli totalement opaque. Installer exactement deux Bleu ciel et jaune, même taille et même hauteur, au-dessus de l'îlot. Coque haute : bol bleu ciel ; coque basse : grand bol jaune moutarde. Planche, torchon, tasse et bol non marqués. Cadrage serré, produit le plus proche 22–27 % de la hauteur.
```

## `rendu-03-coin-repas-jourdain.png`

```text
Base : macaron-sections--03-jourdain-36m2.jpg. Préserver la petite pièce, porte, papier peint, table en bois, banquette jaune, chaises vertes et fragment de canapé bleu. Retirer tous les luminaires existants et fermer complètement le rideau crème. Installer exactement deux Rose et marine, physiquement identiques, de niveau, au-dessus de la table. Coque haute : cylindre rose poudré arrondi ; coque basse : bol bleu marine. Deux couverts, une touche textile rose et un carnet fermé. Cadrage final très serré, chaque produit environ 20–24 % de la hauteur.
```

Deux recadrages ont été nécessaires : le premier plan large laissait le produit à environ 15 % de hauteur.

## `rendu-04-salle-manger-mur-bleu.png`

```text
Base : macaron-sections--04-sejour-40m2-mur-bleu.jpg. Préserver table, chaises, sol, plinthe et porte. Retirer suspension, lampadaire et tableaux. Passer le mur en bleu-charbon mat et la pièce en début de soirée. Installer exactement trois Anthracite et marine en ligne, identiques et de niveau. Coque haute : bol anthracite ; coque basse : bol marine plus large. Couverts sobres, serviette marine et une tasse. Cadrage rapproché, anneaux LED et flux inférieurs cohérents.
```

## `inst-01-coupez-le-courant.png`

```text
Gros plan frontal d'un tableau électrique résidentiel français récent, porte ouverte, deux rangées de modules blancs. Exactement un disjoncteur d'éclairage nettement abaissé en position arrêt, les autres levés. Aucun texte, numéro, marque, fil, outil, personne ou main. Lumière neutre et documentation photoréaliste.
```

## `inst-02-fixez-et-raccordez.png`

```text
Vue honnête AVANT FERMETURE. Plafond blanc ordinaire ; petite platine métallique déjà vissée au plafond. Exactement deux connecteurs isolés fermés, conducteurs bleu et brun entièrement engagés, zéro cuivre ou fil dénudé. Rosace ronde noire INTACTE, non montée, descendue de 15–20 cm sur le câble textile noir et prête à être remontée. Aucun trou dans la rosace, aucune coupe, fenêtre, section transparente ou pièce manquante. Le petit point de sortie plafond est presque entièrement caché par la platine. Produit éteint hors cadre.
```

Une première version en coupe a été rejetée sur retour de Raji : elle donnait l'impression que la rosace resterait trouée une fois montée. La séquence finale montre d'abord les connexions avec la rosace abaissée, puis la rosace fermée dans l'image suivante.

## `inst-03-posez-l-ampoule.png`

```text
Résultat fini dans une salle à manger française ordinaire. Exactement une Macaron Moutarde et rose, droite, allumée, 65–75 cm au-dessus d'une table en chêne clair. Rosace ronde noire entièrement fermée et affleurante au plafond, aucun conducteur visible hors du câble textile noir. Coque haute cylindrique moutarde, disque LED continu, coque basse rose ouverte vers le plan. Deux assiettes, une tasse, deux chaises, interrupteur et plinthe ; aucun outil, emballage, personne, main, texte ou extérieur. Produit 25–32 % de la hauteur.
```

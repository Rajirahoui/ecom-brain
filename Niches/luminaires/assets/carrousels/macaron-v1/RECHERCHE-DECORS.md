# Recherche de décors — Macaron v1

Recherche menée le **2026-09-16**, après exécution de :

```text
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Régime : **projection**. Les dix sources viennent de dix projets Houzz France distincts. Les fichiers ont été conservés dans `raw/decors-reels/projection/` avec le préfixe `macaron--`.

| # | Page réelle | URL de la photo | Fichier local | Indices de vraie vie | Objet quotidien conservé / ajouté | Adaptation demandée | Salaire médian ? |
|---|---|---|---|---|---|---|---|
| 01 | [Arts et Métiers, 3 pièces 64 m²](https://www.houzz.fr/photos/arts-et-metiers-3-pieces-64-m%C2%B2-phvw-vp~211581877) | [photo](https://st.hzcdn.com/simgs/5b2178f0082f598a_14-0266/home-design.jpg) | `macaron--01-salle-manger-arts-metiers.jpg` | Table rectangulaire, parquet, chaises courantes, petite salle à manger | Vaisselle, carafe, chaise décalée | Recadrage serré, store opaque, trois suspensions | Oui, T3 rénové sans volume spectaculaire |
| 02 | [Cuisine, îlot en zellige vert](https://www.houzz.fr/photos/la-cuisine-ilot-en-zellige-vert-de-raphaelle-phvw-vp~212029603) | [photo](https://st.hzcdn.com/simgs/41b156ba08528f0c_9-1041/home-design.jpg) | `macaron--02-cuisine-ilot-zellige.jpg` | Façades standard, four encastré, tabourets, plan courant | Planche, tasse, torchon, coupe de fruits | Fenêtre rendue dépolie, trois suspensions en ligne | Oui, cuisine soignée mais crédible |
| 03 | [Dunois](https://www.houzz.fr/photos/dunois-phvw-vp~203249752) | [photo](https://st.hzcdn.com/simgs/e0a119c705c5f73a_9-9113/home-design.jpg) | `macaron--03-salon-dunois.jpg` | Salon compact, rangements, bois moyen, mobilier accessible | Carafe, assiettes, revue non lisible | Transformation en coin repas, deux variantes partageant le marine | Oui, aménagement de T2/T3 |
| 04 | [Cuisine blanche et vert menthe](https://www.houzz.fr/photos/renovation-cuisine-blanche-et-vert-menthe-dans-un-interieur-haussmannien-phvw-vp~186236280) | [photo](https://st.hzcdn.com/simgs/bc8184390273c697_14-2355/home-design.jpg) | `macaron--04-cuisine-menthe.jpg` | Prises, plan de travail, rangements blancs, sol carrelé | Planche, tasse, légumes, torchon | Fenêtre occultée, deux suspensions rose/menthe | Oui, cuisine domestique fonctionnelle |
| 05 | [Appartement avec salon bleu nuit](https://www.houzz.fr/photos/renovation-totale-appartement-avec-salon-bleu-nuit-phvw-vp~149725116) | [photo](https://st.hzcdn.com/simgs/e1f1169e0d9c53db_14-4377/home-design.jpg) | `macaron--05-salle-manger-bleu-nuit.jpg` | Table familiale, parquet, cheminée existante, chaises dépareillables | Deux couverts, carafe, serviette | Reflets supprimés, deux suspensions anthracite/marine | Oui, appartement ancien rénové, cadrage resserré |
| 06 | [Salon et coin repas méditerranéen](https://www.houzz.fr/photos/amenagement-salon-piece-a-vivre-avec-coin-repas-phvw-vp~194965459) | [photo](https://st.hzcdn.com/simgs/91a10ca103ea5014_14-9019/home-design.jpg) | `macaron--06-salon-mediterraneen.jpg` | Canapé, rotin, table basse, rideaux, matières chaudes | Tasse, livre fermé, bol, plaid | Rideaux entièrement fermés, trio multicolore chaud | Oui, salon décoré mais mobilier courant |
| 07 | [Studio, cuisine et coin repas](https://www.houzz.fr/photos/studio-cuisine-et-coin-repas-phvw-vp~161555297) | [photo](https://st.hzcdn.com/simgs/977146530efdd0fe_14-4163/home-design.jpg) | `macaron--07-cuisine-coin-repas.jpg` | Banquette d'angle, petite table, four, prises, rangements | Deux tasses, petite assiette, torchon | Palette crème/terre cuite, deux suspensions moutarde/rose | Oui, studio compact et identifiable |
| 08 | [Plateau de bureaux transformé en 40 m²](https://www.houzz.fr/photos/transformation-d-un-plateau-de-bureaux-en-appartement-40-m%C2%B2-paris-5e-phvw-vp~218311868) | [photo](https://st.hzcdn.com/simgs/3351348a0a4d157e_14-6672/home-design.jpg) | `macaron--08-repas-colore.jpg` | Table ronde, cuisine compacte, chaises, micro-ondes | Couverts, carafe, tasses, fruits | Trois variantes pastel coordonnées, aucun extérieur | Oui, 40 m² urbain très lisible |
| 09 | [Meuble bois TV de salon suspendu](https://www.houzz.fr/photos/meuble-bois-tv-salon-suspendu-phvw-vp~189633008) | [photo](https://st.hzcdn.com/simgs/6db142200307902d_14-6078/home-design.jpg) | `macaron--09-salon-console.jpg` | Console longue, canapé, tapis, rangement | Vase, livre fermé, plateau, plante | Écran remplacé par un panneau mat, trio marine/rose | Oui, salon contemporain de taille ordinaire |
| 10 | [Appartement haussmannien à Paris](https://www.houzz.fr/photos/appartement-haussmannien-a-paris-phvw-vp~138697699) | [photo](https://st.hzcdn.com/simgs/d371229a0c77ebae_14-6638/home-design.jpg) | `macaron--10-salle-manger-haussmann.jpg` | Radiateur, prises, table familiale, chaises courantes | Vaisselle, carafe, linge, plante | Cadrage rapproché, rideaux opaques, duo rose/menthe et moutarde/rose | Oui après recadrage : les indices domestiques dominent |

## Contrôle d'unicité

Les dix fichiers n'étaient pas présents dans la liste d'exclusion avant génération. Aucun autre produit Macaron n'existait dans la niche. Le rapport final de `_Scripts/decors_utilises.py luminaires` ne signale aucune collision impliquant cette passe.

## Droits

Houzz permet ici de vérifier que les lieux sont construits et photographiés, mais aucune licence commerciale des photographies n'est établie. Les images générées restent des interprétations et ne doivent pas être publiées avant validation des droits ou remplacement par des bases licenciées.

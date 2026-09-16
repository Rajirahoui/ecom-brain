# Prompts — Macaron v1

Génération effectuée avec l'outil d'image intégré, en mode **création** pour les planches studio et **édition précise** pour les projections et corrections locales. Toutes les sorties ont été demandées en carré 1254 × 1254 px.

## Verrou commun

À réinjecter dans chaque prompt :

> Suspension Macaron photoréaliste. Exactement deux coques mates empilées ; anneau LED intégré, fin et légèrement plus large que la coque haute, entre les deux coques ; intérieur clair de la coque basse ; câble textile noir fin et rectiligne. Quand la suspension est allumée, l'anneau émet une lumière blanc chaud 2700 K continue en plus du flux inférieur. Quand elle est éteinte, l'anneau apparaît comme un disque intercalaire clair. Aucun métal brillant, aucune pièce technique inventée, aucune ampoule visible. Uniquement les six variantes fournisseur 02, 03, 04, 06, 09 et 12.

Pour toutes les scènes : aucun extérieur ni reflet extérieur, aucune personne, main, femme ou visage, aucun texte ou logo ; caméra à 1,5–2,5 m, produit à 20–35 % de la hauteur, pièce habillée, lumière chaude contenue.

## Couverture

Références : concurrent `01.png`, variantes `04`, `09`, `03`.

> Fond blanc pur. Exactement trois suspensions éteintes et séparées, câbles noirs jusqu'au bord haut. À gauche Moutarde et rose plus haut ; au centre Rose et marine plus bas ; à droite Bleu ciel et orange à mi-hauteur. Aucune superposition, aucun texte, aucune cote, aucun logo.

## Décors

Les prompts suivants s'ajoutent au verrou commun. Le premier fichier de chaque ligne est la photographie réelle ; les autres sont les variantes fournisseur.

1. `macaron--01-salle-manger-arts-metiers.jpg` + `04` — salle à manger rectangulaire, chêne clair/terre cuite/lin écru, exactement trois Moutarde et rose en ligne, store opaque, table dressée.
2. `macaron--02-cuisine-ilot-zellige.jpg` + `02` — cuisine blanche/bois/inox, exactement trois Bleu ciel et jaune en ligne au-dessus de l'îlot, fenêtre dépolie, planche/tasse/torchon/bol.
3. `macaron--03-salon-dunois.jpg` + `09` puis édition avec `06` — coin repas, exactement deux suspensions : Rose et marine à gauche, Anthracite et marine à droite ; harmonie par la coque basse marine commune.
4. `macaron--04-cuisine-menthe.jpg` + `12` — cuisine pâle et bois blond, exactement deux Rose et vert menthe au-dessus du plan, plantes, fenêtre occultée.
5. `macaron--05-salle-manger-bleu-nuit.jpg` + `06` — pièce du soir, mur marine/bois sombre/pierre grise, exactement deux Anthracite et marine, panneau mural mat sans reflet.
6. `macaron--06-salon-mediterraneen.jpg` + `03`, puis édition avec `02` et `04` — salon terre cuite autour d'une table basse ; trio final : Bleu ciel et orange à gauche, Bleu ciel et jaune au centre, Moutarde et rose à droite ; rideaux opaques.
7. `macaron--07-cuisine-coin-repas.jpg` + `04` — coin repas d'angle crème/terre cuite/chêne clair, exactement deux Moutarde et rose, deux tasses et torchon.
8. `macaron--08-repas-colore.jpg` + `02`, `03`, `12` — table ronde, exactement trois variantes : Bleu ciel et jaune, Bleu ciel et orange, Rose et vert menthe ; rangée lâche équilibrée, table dressée.
9. `macaron--09-salon-console.jpg` + `06`, `09` — console et bout de canapé, exactement trois : Anthracite et marine / Rose et marine / Anthracite et marine ; écran remplacé par panneau abstrait mat.
10. `macaron--10-salle-manger-haussmann.jpg` + `12`, `04` — salle à manger claire recadrée, exactement deux : Rose et vert menthe + Moutarde et rose ; rideaux opaques, radiateur et prises conservés.

## Packshots

Une demande indépendante par variante `04`, `09`, `06`, `12`, `02`, `03` :

> Packshot e-commerce fidèle d'exactement une suspension, parfaitement de face et centrée, complète, sur fond #FFFFFF. Câble noir vertical jusqu'au bord supérieur, produit éteint, ombre très légère. Préserver les deux coques, le disque clair et les couleurs exactes de la référence. Aucun objet, texte, chiffre, logo, cote ou ampoule visible.

## Macro

Références : variante `06` et galerie `01`.

> Macro studio carrée du modèle Anthracite et marine, cadrée très serrée sur la jonction : coque haute anthracite, disque clair, coque basse marine, épaisseur des bords et passage central du câble textile noir. Fond gris chaud neutre, faible profondeur de champ, lumière rasante douce. Aucun clip, vis, évent ou raccord inventé ; aucun texte.

## Planche de cotes

Références : variantes `04`, `06`, `03`, galerie `06`.

> Fond blanc pur. Exactement trois suspensions alignées et mises à l'échelle : petite Moutarde et rose, moyenne Anthracite et marine, grande Bleu ciel et orange. Flèches doubles grises, horizontales et verticales. Conserver exactement quatre chaînes de texte : `18 cm × 24 cm`, `22 cm × 22 cm`, `29 cm × 28 cm`, puis en bas `Fil de 150 cm` en serif brun d'encre. Aucun autre texte.

Une édition ciblée a supprimé les trois hauteurs répétées à côté des flèches verticales, sans modifier les quatre chaînes autorisées.

## Corrections ciblées

- Décor 03 : remplacement du seul luminaire droit par la variante `06`, décor et luminaire gauche verrouillés.
- Décor 06 : conservation du luminaire gauche `03`, remplacement du centre par `02` et du droit par `04`, compte de trois verrouillé.
- Planche de cotes : effacement uniquement des libellés latéraux `24 cm`, `22 cm`, `28 cm` ; flèches et quatre textes autorisés conservés.
- Correction produit du 2026-09-16 : édition indépendante des dix décors. Sur chaque suspension allumée, le disque clair entre les coques devient un anneau LED fin, continu et auto-lumineux à 2700 K, avec un reflet chaud contenu sur les bords voisins. Décor, compte, position, coloris, géométrie et flux inférieur sont verrouillés. La couverture, les six packshots, la macro et la planche de cotes restent éteints et n'ont pas été modifiés.

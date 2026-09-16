# Page d'accueil — Estrora (niche luminaires)

Accueil desktop (1440) et mobile (390) générés depuis la maquette validée
`maquette-src/Main.dc.html` et `Mobile.dc.html`, alimentés par le catalogue réel
(`produits/products.data.mjs`). Les gabarits ne sont pas modifiés.

    node build-home.mjs

Chaque substitution est assertée ; un contrôle final refuse toute page où subsisterait
`travertin`, `[PRIX]`, `[NOM DU PRODUIT]`, `livraison offerte`, `retours gratuits`,
`jours ouvrés` ou `À COMPLÉTER APRÈS SOURCING`, ainsi que tout appel restant aux aides de
dessin CSS `art()` / `mat()`, devenues du code mort une fois les photos en place.

## Ce qui vient du catalogue

| Bloc | Contenu réel |
|---|---|
| Hero | photo de Halo Lin, la seule suspension du lot |
| Nos univers | 4 univers — Suspensions (1 pièce), Appliques murales (3), Plafonniers (1), Abat-jour (3) |
| Filtres | les 4 univers, à la place des 5 matières inventées de la maquette |
| Notre sélection | les 8 pièces, photo de galerie, nom Estrora, spec principale, **PRIX À FIXER** |
| Manifeste | photo de Linéa sous pergola |
| Navigation et pied de page | les 4 univers réels |

La vitrine de chaque univers est choisie à la main dans `build-home.mjs` (constante
`VITRINE`) : la photo la plus lisible du lot, pas la première pièce rencontrée.

## Écarts assumés avec la maquette validée

1. **Promesses de service neutralisées**, comme sur les fiches produit : « Livraison offerte »
   devient « Livraison — frais affichés avant paiement », « Retours gratuits » devient
   « Rétractation 14 jours — droit légal, sans justification », et la réponse FAQ qui
   annonçait « 2 à 9 jours ouvrés » dit maintenant que le délai n'est pas encore arrêté.
   Motif : aucun délai n'est confirmé et la politique tarifaire n'est pas décidée.
2. **Filtre par univers et non par matière.** Nos 8 pièces sont en métal, aluminium, tissu et
   plastique, et la matière de Nuage est contradictoire chez le fournisseur : un filtre
   matière l'obligerait à mentir.
3. **Quatre univers au lieu de trois.** « Lampes à poser » n'existe pas au catalogue ;
   Plafonniers et Abat-jour, oui. La grille passe à 4 colonnes en desktop.
4. **Angle conservé.** L'accueil reste construit sur le format, sur décision de Raji du
   2026-09-07, alors que le mining de verbatims du même jour range la taille à 2-3 % du
   corpus et le montage à 20 %. Cet écart est documenté dans
   `Niches/luminaires/Mining verbatims (2026-09-07)` § 4.

## Rendu de contrôle

Captures dans `../screenshots/accueil-pc.png` et `accueil-mobile.png`.
Chrome headless ne met pas en page en dessous de 500 px de large : les captures mobiles
passent par CDP avec émulation de viewport, sinon la maquette 390 est centrée puis rognée.

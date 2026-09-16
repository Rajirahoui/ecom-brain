# Colonne 183 — tête basculée et blancs à la télécommande

Passe additionnelle du 2026-09-15 pour Estrora, reprise le même jour après le retour de Raji sur la tête retournée. Sélection explicite de Raji : conserver 01, 02, 05, 06 et 07 tels que montrés ; la version de 02 avec les objets blancs dans la niche est le fichier principal. Les dix images de `colonne-183-v1/` restent intactes. Aucun changement Shopify.

| Ordre | Fichier | Fonction |
|---|---|---|
| 01 | `01-rome-menthe-tete-haut.png` | Vue rapprochée du lampadaire retourné, lumière indirecte sur le haut du mur d'un loft romain vert menthe |
| 02 | `02-paris-eden-tete-haut.png` | Vue rapprochée du lampadaire retourné, lumière indirecte sur mur et corniche d'un séjour parisien bleu et olive |
| 03 | `03-paris-atelier-tete-bas.png` | Lecture dans un fauteuil en bois, faisceau descendant |
| 04 | `04-montreal-ocre-tete-bas.png` | Lecture dans un fauteuil en cuir, faisceau descendant |
| 05 | `05-bascule-180-rotation-350.png` | Bascule 180° et rotation 350° |
| 06 | `06-temperatures-telecommande.png` | Quatre blancs 2700 K, 4000 K, 5500 K, 6500 K et télécommande |
| 07 | `07-macro-tete-retournee.png` | Macro de la tête inclinée, de la charnière et du bras coudé |

Les scènes 01–04 sont des mises en scène générées à partir de photographies de lieux réellement construits et de la fiche AliExpress `1005009580354246`. La macro 07 est une interprétation générée des détails visibles sur les photos fournisseur, et non une photographie fournisseur ni une preuve documentaire de finition ou d'assemblage. Les photographies sources sont conservées intactes dans `raw/decors-reels/vitrine/` ; articles, URLs et adaptations sont consignés dans `RECHERCHE-DECORS.md`. Les prompts et corrections figurent dans `PROMPTS.md`.

## QC final — 2026-09-15

- [x] Sept PNG 1254 × 1254 px (`sips`), sept hashes MD5 uniques (sortie `uniq -d` vide).
- [x] 01–02 : tête ovale vue de biais, surface blanche inclinée vers le haut, halo sur haut du mur/plafond/corniche et rebond doux. Les deux anciennes vues, trop éloignées et à tête presque horizontale, ont été remplacées en prenant comme référence principale la **position inclinée réelle** de `galerie/03.jpg` et les détails de `description/07.jpg`.
- [x] 03–04 : face descendante, faisceau lisible sur livre, fauteuil et sol, pièce alentour plus sombre.
- [x] Bras noir court coudé et tête ovale plate lisibles dans les quatre scènes ; boule au sommet du mât, bras en S, court segment horizontal et charnière visibles dans les deux nouvelles vues tête haute. Un seul lampadaire noir posé sur une base ronde au sol par scène.
- [x] 07 : gros plan lisible sur le diffuseur ovale mince incliné, sa bordure noire, sa charnière, le bras coudé et la boule du mât ; aucun détail de produit concurrent.
- [x] 05 : trois positions sur un même bras, arc `180°`, vignette de dessus `350°`, libellés exacts `Bascule 180°, du plafond au sol` et `Rotation 350°` ; aucune autre cote.
- [x] 06 : quatre halos du jaune chaud au blanc bleuté, valeurs `2700 K`, `4000 K`, `5500 K`, `6500 K`, télécommande noire posée seule ; aucun pourcentage ou claim supplémentaire.
- [x] Quatre logements et familles nouveaux ; aucune reprise des huit décors v1. `python3 _Scripts/decors_utilises.py luminaires --exclure` exécuté avant recherche ; aucun de ces quatre articles dans la liste. L'audit global signale six réutilisations anciennes entre `cercle-v1` et `silex-30-v1`, étrangères à cette passe.
- [x] Sept fichiers ouverts et contrôlés visuellement : aucun extérieur discernable derrière les rideaux fermés ; aucune personne, main, visage, femme, logo ou filigrane. Le tableau figuratif de la source Houzz en 02 a été remplacé par une composition abstraite ; deux objets blancs décoratifs non lumineux restent dans la niche de la version sélectionnée par Raji. Un seul lampadaire posé au sol éclaire la scène. Aucun watt, lumen, minuterie, durée de vie ni chiffre non documenté. Aucun texte sur 01–04 ni 07.

Le QC porte sur les images produites. Les photos de lieux AD/Houzz sont des références éditoriales publiques ; leur permission d'exploitation commerciale n'est pas établie ici. À vérifier avant une publication éventuelle. Aucun branchement Shopify n'a été effectué.

# Nébuleuse 32 — six décors vitrine et planche de cotes

> Statut : **QC technique passé le 2026-09-15 ; QC « aucun extérieur visible » sous réserve de la slide 02**. Série additionnelle ; `suspension-lames-blanches-v1/` inchangée. Aucun branchement Shopify.

## Ordre

1. `01-milan-velours-vert.png` — salon néoclassique milanais, vert profond / bois / marbre
2. `02-chaux-argile.png` — chambre wabi-sabi minérale, sable / argile
3. `03-vitrail-belge.png` — salle à manger Art nouveau belge, ambre / mousse / bordeaux
4. `04-jardin-moderniste.png` — salon moderniste tropical, végétal / tabac / béton clair
5. `05-refuge-neige.png` — chambre alpine contemporaine, ardoise / bleu neige
6. `06-repas-gustavien.png` — salle à manger gustavienne, gris pâle / porcelaine
7. `07-cotes-fil-et-abat-jour.png` — planche studio blanche : trois suspensions à longueurs de fil différentes, fil réglable jusqu'à 100 cm et abat-jour 32 × 19,5 cm

Chaque rendu est un nouveau visuel généré à partir d'une photographie de lieu réel et des vues du produit Temu `601105434989785` ; les photographies sources restent dans `raw/decors-reels/vitrine/`, sans retouche ni publication directe. Sources et adaptations : `RECHERCHE-DECORS.md`. Matrice et retouches : `PROMPTS.md`. Champ appliqué du BRIEF NICHE : direction artistique Estrora par produit, photographie du luminaire fidèle au fournisseur et démonstration sans claim.

## QC final

- [x] six PNG carrés 1254 × 1254 px (`sips`, 2026-09-15)
- [x] six hashes uniques (`md5 -q *.png | sort | uniq -d` : sortie vide)
- [x] exactement une suspension/luminaire par scène ; lampe de chevet alpine générée initialement puis supprimée
- [x] lames superposées et comptables, douille et câble blancs, halo chaud contenu, pas de boule cramée
- [x] largeur/hauteur fournisseur 32 × 19,5 cm mises en rapport avec canapé, lit ou table ; aucune grappe ni lustre monumental
- [x] six palettes et familles distinctes ; pas de reprise des sept univers de la v1
- [x] cadrage proche, suspension entière à environ 25–34 % de la hauteur, décor fragmentaire
- [x] aucune personne, main, femme, texte, cote, logo ou filigrane visible après ouverture des six fichiers à taille réelle
- [ ] **aucun extérieur visible** : 03–06 régénérées sans vue dehors et 01 sans vue identifiable ; 02 conservée sur instruction de Raji, mais des silhouettes végétales se distinguent derrière son voilage. Au sens strict du § 13, cette slide reste à arbitrer avant de cocher la ligne pour les six.
- [x] six lieux sources distincts et aucune collision de cette passe dans `python3 _Scripts/decors_utilises.py luminaires`

La lumière du jour est traitée comme une source hors champ ; 01 a un store baissé, 06 un rideau tiré et 03–05 aucun vitrage ouvert sur le dehors. Pour l'alpin, le contraste chaud/froid vient de cette suspension seule : le brief mentionnait une « lampe chaude » tout en imposant exactement un luminaire ; le compte unique prévaut. Le rapport d'unicité global conserve six réutilisations anciennes `cercle-v1`/`silex-30-v1`, sans lien avec cette série.

Génération et corrections : skill `imagegen`, outil intégré ; premier Milan rejeté car trop parisien, première alpine rejetée car deuxième lampe, deux échelles réduites avant livraison, puis 03–06 reprises après la règle « jamais d'extérieur ». Cette série est une mise en scène IA du vrai produit, pas une photographie d'installation réelle ni une preuve d'usage client.

## QC de la planche 07 — 2026-09-15

- [x] PNG carré 1254 × 1254 px (`sips`)
- [x] trois exemplaires visuellement identiques du même abat-jour à lames, avec seulement trois longueurs de câble ; rosaces alignées sur une ligne haute
- [x] exactement trois cotes visibles : `100 cm` au fil gauche, `32 cm` sous l'abat-jour droit et `19,5 cm` à sa droite ; aucune plage ni autre valeur
- [x] les deux cotes de l'abat-jour concernent le seul exemplaire droit
- [x] libellé exact `Hauteur réglable jusqu'à 100 cm`, sans ponctuation finale ; vérifié visuellement et par OCR français
- [x] câble, douille et rosaces blancs ; lames distinctes et non surexposées
- [x] fond blanc studio sans décor, extérieur, personne, logo, prix ou claim

Le maximum de fil `100 cm` vient de Raji et du fournisseur actuel (2026-09-15) ; `32 cm` et `19,5 cm` viennent de `Niches/luminaires/refs/temu-601105434989785/galerie/05.jpeg`. Une seule planche, sans mutation Shopify. Prompt de production et reprises : `PROMPTS.md` ; demande originale : `PROMPT-COTES.md`.

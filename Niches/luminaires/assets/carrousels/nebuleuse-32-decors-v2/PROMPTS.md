# Matrice de génération — Nébuleuse 32 vitrine v2

> Skill `imagegen`, outil intégré, une génération distincte par image ; sources locales consultées et ouvertes avant les appels. Les images fournisseur sont les seuls verrous de produit ; le texte anglais des références cotées est toujours du bruit à exclure. Les rendus finaux sont les six PNG nommés dans `README.md`.

## Verrou commun de la première génération

```text
Use case: photorealistic-natural
Asset type: photographie éditoriale d'intérieur carrée 1:1 de carrousel Estrora
Input images: Image 1 = photographie réelle du lieu, verrou de plan/matières/lumière ; Image 2 = galerie/04.jpeg, verrou exclusif de silhouette ; Image 3 = galerie/05.jpeg, verrou de proportion seulement (son texte n'entre pas dans le rendu).
Primary request: nouvelle photographie rapprochée d'une seule Nébuleuse 32 allumée dans une pièce habitée construite et photographiée. Conserver les lames blanches irrégulières superposées en couches courbes, petite douille blanche et câble blanc fin vertical. 32 cm de large × 19,5 cm de haut par rapport au mobilier.
Composition/framing: suspension entière, environ 25–30 % de hauteur du carré, lames nettes et comptables ; décor seulement en fragments, profondeur de champ courte, pas de plan large ni de showroom.
Lighting/mood: lumière ambiante cohérente, halo chaud contenu entre les couches sans masse blanche cramée.
Constraints: exactement un luminaire ; pas de personnage, visage, femme, main, texte, cote, marque, logo, filigrane, avis ou chiffre inventé. Pas de fleur/sphère/lanterne, grappe ou lustre monumental. Pas des sept univers de la v1.
```

## Deltas exacts et sources de chaque scène

| PNG | Image 1 dans `raw/decors-reels/vitrine/` | Direction ajoutée au verrou commun |
|---|---|---|
| `01-milan-velours-vert.png` | `nebuleuse-32-v2--milan-moscova-velours.jpg` | Milan Moscova, deux canapés velours forêt rayés, rayonnages et boiserie nervurée laquée, fenêtre étroite à stores et marbre géométrique ; Arabescato et stuc, parquet à bâtons rompus en fragments ; lumière rasante. INTERDIRE balcon français, garde-corps, moulures Paris beige, olivier, bouclette et table en pierre. |
| `02-chaux-argile.png` | `nebuleuse-32-v2--majorque-chaux-chanvre.jpg` | Chambre wabi-sabi minérale, enduit chaux sable/argile, lit lin froissé, chevet bois brûlé, céramique irrégulière, fenêtre et doux matin ; pas de villa voûtée ni Japandi en chêne clair. |
| `03-vitrail-belge.png` | `nebuleuse-32-v2--bruxelles-beau-site.jpg` | Salle à manger Art nouveau dans une maison réellement habitée à Bruxelles ; table de chêne, plâtre patiné, buffet et livres, vitrail végétal vert/ambre, menuiserie courbe, laiton patiné. REMPLACER entièrement la grande lanterne source, pas de second luminaire. La porte vitrée générée initialement a été remplacée dans le rendu final par un panneau Art nouveau opaque. |
| `04-jardin-moderniste.png` | `nebuleuse-32-v2--sao-paulo-lgm.jpg` | Salon moderniste tropical, béton clair, plafond bois, claustra/cannage, végétation, cuir tabac, soleil cru et ombres de feuillage ; enlever tout autre appareil visible. La façade ouverte générée initialement a été remplacée dans le rendu final par un mur intérieur ; plantes seulement en pots. |
| `05-refuge-neige.png` | `nebuleuse-32-v2--mammoth-lakes-baies.jpg` | Chambre alpine, chêne brossé, pierre locale grise, laine bouclée, lumière froide hors champ contre halo chaud. Le prompt initial demandait une baie sur montagne enneigée et évoquait une lampe de chevet ; ces deux éléments ont été rejetés et retirés : mur intérieur opaque et seul pendentif dans le rendu final. |
| `06-repas-gustavien.png` | `nebuleuse-32-v2--gustavien-kitchener.jpg` | Salle à manger gustavienne, boiseries gris pâle, parquet blanchi, chaises fuselées, porcelaine blanche, miroir ancien, lumière nordique diffuse hors champ ; retirer le lustre source, pas de décor parisien. La fenêtre de fond de la première génération est occultée par rideau opaque dans le rendu final. |

## Itérations qui ont changé la livraison

1. **01** : première génération avec la cover de v1 comme référence de gamme produisait un salon Parisien quiet luxury ; rejet. Régénérer en joignant uniquement la photo Milan Moscova, `04.jpeg`, `05.jpeg` et en verrouillant les stores, le velours forêt, les rayonnages, le marbre géométrique et l'absence de balcon français.
2. **05** : première génération montrait une lampe de chevet. Retouche `precise-object-edit` : supprimer intégralement abat-jour, base et lumière, reconstruire le chevet avec vase et livre non lumineux, préserver suspension, lit, pierre et cadrage.
3. **04 et 05** : retouche `precise-object-edit` depuis le rendu inspecté + `04.jpeg`. Réduire uniquement la suspension à respectivement ~82 % et ~76 % de sa taille apparente initiale, prolonger le câble vertical, garder inchangés fond, matériaux, lumière et géométrie des lames ; cible 28–31 % de hauteur du cadre avec douille. Chaque résultat final a été rouvert à taille réelle.
4. **Règle de Raji du 15/09 — jamais d'extérieur** : quatre retouches distinctes `precise-object-edit`, chacune avec son PNG précédent comme cible et le verrou exact du produit. Ajouter à chacune : `Interior only. No window showing the outside, no glazed door, no balcony, no terrace, no garden, no street, no landscape, no sky. Any window in frame is fully covered by opaque curtain, interior shutter, lowered blind or frosted glass, with nothing visible behind. Daylight is an off-frame source only. No exterior reflected in any mirror or glass. Exactly one visible pendant; preserve white overlapping irregular curved blades, white cable and socket, 32 cm wide x 19.5 cm high. No people, hands, text, logos or watermark.`
   - **03** : `Replace the entire left glazed doorway and exterior foliage with an opaque Art Nouveau carved oak interior panel with green/amber vegetal decorative inlays backed by solid wood. Preserve table, grapes, books, cabinet and pendant.`
   - **04** : `Replace the open tropical facade with solid pale concrete and warm timber interior walls. Tropical plants are in visible pots inside the room; leaf shadows come from off-frame daylight. Preserve leather chair, sofa and pendant.`
   - **05** : `Erase the right window, snowy mountain, trees and sky. Replace them with brushed oak vertical paneling and dark local stone; preserve cool alpine palette, bed, textiles and only the warm pendant.`
   - **06** : `Replace the background window and tree silhouettes with fully closed opaque pale linen drapes; nothing visible behind. Preserve the interior enfilade, chair, grey paneling, porcelain table and pendant.`

Les quatre retouches ont été ouvertes à taille réelle avant remplacement. 01 et 02 n'ont pas été modifiées, sur instruction de Raji ; 02 laisse toutefois percevoir des silhouettes végétales derrière son voilage et reste une réserve pour le QC strict « aucun extérieur visible ».

Pour reproduire : ne pas traiter la photo de lieu comme une photographie d'installation existante ; c'est une référence de décor. Réévaluer le nombre de luminaires, l'échelle et tout indice de dehors après chaque génération. Le rendu alpin ne doit demander ni lampe de chevet ni montagne visible, même si ces éléments servaient initialement de contraste thermique.

## 07 — planche de cotes, fil réglable et abat-jour

> Sortie : `07-cotes-fil-et-abat-jour.png`, 1254 × 1254. Skill `imagegen`, outil intégré. Références : `Niches/luminaires/refs/temu-601105434989785/galerie/04.jpeg` (silhouette et douille), `galerie/05.jpeg` (rapport 32 × 19,5 cm, sans reprendre ses pouces ni son texte anglais) ; packshot `Niches/luminaires/assets/carrousels/suspension-lames-blanches-v1/09-packshot-eteint.png` (rendu des lames). Le maximum `100 cm` est la donnée de Raji du 2026-09-15. Pas de branchement Shopify.

```text
Use case: infographic-diagram.
Asset type: one square product-carousel dimensions plate for the Nébuleuse 32 pendant.
Scene/backdrop: pure white studio background, neutral light, no room, furniture or outdoors.
Subject: three visually identical copies of the small white irregular curved overlapping-blade shade, white narrow cable, socket and ceiling canopy; canopies on one top line. Only cable lengths differ: long left, medium center, short right.
Composition: distinct countable white blades without blown-out glow; thin continuous gray double-headed dimension arrows. Far left, canopy line to top of lowest shade: "100 cm". Beneath RIGHT shade, edge to edge: "32 cm". To the RIGHT of the same shade, top to bottom: "19,5 cm".
Text (verbatim), in strong dark ink-brown serif beneath the composition: "Hauteur réglable jusqu'à 100 cm". Ordinary straight apostrophe U+0027; no final period.
Constraints: these are the only three dimensional annotations, on one plate. Supplier silhouette and 32 × 19,5 cm proportion remain faithful. No range, other number, logo, price, claim, icon, people, brass, braided cord, sphere, flower, grand chandelier, decor or exterior.
```

Première génération : ponctuation finale parasite ; rejet. Deuxième génération : structure, trois cotes et quincaillerie validées, mais apostrophe courbe. Deux retouches ciblées `text-localization` depuis le rendu inspecté ont conservé la composition et remplacé le seul glyphe par l'apostrophe droite U+0027, sans point final. Le PNG final a été ouvert en grand, contrôlé avec `sips` et OCR français ; l'OCR reconnaît la phrase, `100 cm` et `19,5 cm`, tandis que `32 cm` a été relu visuellement sur la flèche horizontale.

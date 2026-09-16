# Matrice de prompts — suspension à lames blanches

## Verrou commun

Joindre à chaque génération :

1. `01-cover-parisienne.png` comme référence de gamme ;
2. `refs/temu-601105434989785/galerie/04.jpeg` comme verrou de silhouette ;
3. `refs/temu-601105434989785/galerie/05.jpeg` comme source des dimensions.

Bloc commun :

> Conserver exactement la suspension fournisseur : lames blanches irrégulières
> superposées, chevauchements, finition blanche, petite douille blanche et câble
> blanc fin. Échelle réelle : 32 cm de large × 19,5 cm de haut. Un seul
> luminaire. Photographie intérieure haut de gamme, photoréaliste, carré 1:1.
> Aucun texte, logo, watermark, personnage, femme ou visage d’homme visible.
> Ne pas transformer le produit en fleur, lanterne en papier ou grand lustre.

Pour la slide 10, remplacer « aucun texte » par : texte autorisé exclusivement
« 32 cm » et « 19,5 cm ».

## Deltas par slide

| Slide | Demande spécifique |
|---|---|
| 01 — Cover | Salle à manger Parisienne quiet luxury : enduit chaud, moulures et arche haussmannienne, noyer fumé, travertin ivoire, chaises bouclette crème. Fin d’après-midi naturelle, suspension allumée, cover sans texte. |
| 02 — Japandi | Salon Japandi premium : chêne clair rainuré, enduit minéral, canapé bas en lin crème, céramique noire, tapis naturel, une branche ikebana. Matin diffus. |
| 03 — Méditerranée | Coin repas de villa : calcaire clair, voûte en plâtre, arche ouverte sur un olivier, banquette en lin ivoire et table ronde en travertin. Lumière méditerranéenne adoucie. |
| 04 — Art déco | Salon de lecture : panneaux bleu nuit, miroir fumé, Calacatta Viola, fauteuil bordeaux, parquet sombre. Soirée contrastée, laiton limité au décor. |
| 05 — Brutaliste | Penthouse au crépuscule : béton coffré, îlot monolithique en pierre claire, banquette anthracite, vitrage pleine hauteur, sculpture minérale. |
| 06 — Classique sombre | Chambre Parisienne : boiseries anthracite, cheminée sculptée éteinte, parquet chevrons, lit en lin ivoire et chevet en bois fumé. |
| 07 — Cuisine minérale | Cuisine contemporaine : îlot en quartzite, façades en chêne fumé sans poignées, crédence pierre sombre, tabouret chêne noir, verrière diffuse. |
| 08 — Macro | Très gros plan des lames éclairées : bords, chevauchements, translucidité et surface mate, profondeur de champ courte, aucun accessoire. |
| 09 — Packshot | Produit éteint, seul, entièrement visible, vue frontale trois-quarts sur fond ivoire continu, ombre très douce, environ 62 % du cadre. |
| 10 — Dimensions | Produit éteint de face sur fond ivoire. Ligne horizontale sous le produit : « 32 cm ». Ligne verticale à gauche : « 19,5 cm ». Traits brun foncé, texte sans serif lisible sur mobile, aucune autre donnée. |

## Contrôle

- 10 PNG de 1254 × 1254 px ;
- aucun hash dupliqué ;
- cover sans texte ;
- produit unique dans chaque scène ;
- slide 10 sans pouces ni mesure de câble ;
- seules les dimensions sourcées apparaissent.

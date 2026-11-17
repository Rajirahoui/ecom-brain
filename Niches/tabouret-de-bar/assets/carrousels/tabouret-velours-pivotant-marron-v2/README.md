---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pivotant velours marron à accoudoirs, réglable — lot de 2"
fournisseur: "Temu 601101906944196"
created: 2026-11-17
statut: en ligne, génération automatique du lot (n° 5), à valider par Raji
---

# Carrousel v2 — Tabouret pivotant velours marron à accoudoirs

Fait le 17-11 dans la génération automatique demandée par Raji après l'essai du gris clair (`../tabouret-tissu-lin-gris-clair-v2/`). Même gabarit de 12 images, même kit. Seuls changent le bloc produit, la matière, le décor, les références et les cotes.

**Décor :** D9 « Chêne vieilli et mosaïque anthracite », pour les images 1 et 12. Le décor a un îlot : les images 1 et 12 reprennent la composition « îlot » du vert (D3) et du gris foncé (D6).
- Îlot en chêne brut vieilli, pâle et grisé, plan en béton gris, façades et crédence mosaïque anthracite, parquet en chêne.
- Le texte de la bibliothèque donnait « a bowl of lemons » : c'est de la nourriture, donc retiré. Il reste deux objets sur le plan : un vase en grès avec des fleurs blanches et une planche ronde en bois posée contre la crédence.
- Une prise ronde à deux trous ronds sur l'îlot (sur le flanc à l'image 1, sur la face à l'image 12). Comme celle du gris clair, elle a des griffes de terre en haut et en bas plutôt que la broche française : même niveau que l'essai validé, gardée.
- Le chêne pâle et le béton gris font ressortir le velours marron, qui se serait perdu sur un bois foncé.

**Le modèle :** tabouret « fauteuil » à coque baquet, en velours marron chocolat. Ses caractéristiques :
- un dossier évasé qui se prolonge en deux accoudoirs bas, d'une seule pièce avec la coque, sans tube ni bras en métal ;
- des losanges piqués sur l'intérieur du dossier et sur l'intérieur et le dessus des accoudoirs ;
- une assise unie, et un extérieur de coque (dos et flancs) uni ;
- un vérin, un levier, un repose-pieds rond et un socle disque, tous en noir mat.

**Références jointes au moteur** (toutes viennent de `refs/temu-601101906944196/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01-duo-marron-fond-blanc.jpg` | forme : deux tabourets marron, l'un de trois-quarts, l'autre de face, sans texte. Son marron tire sur le roux : le prompt dit de prendre la couleur des photos 2 et 3 |
| `refs/2-client-couleur.jpeg` | avis n° 8, coloris Brun | vraie couleur, losanges du dossier et des accoudoirs, assise unie, métal noir |
| `refs/3-client-losanges.jpeg` | avis n° 29, coloris Brun | vue de dessus : losanges de l'intérieur et des accoudoirs, coussin d'assise uni |
| `refs/4-client-dos.jpeg` | avis n° 8, coloris Brun (`avis-photos/008-2.jpeg`), recadré en bas | vraie vue de dos : panneau uni, plus large en haut ; vues de dos seulement. Le recadrage retire la mention « Door AI gegenereerde inhoud » que le téléphone du client avait posée dans le coin |
| `refs/6-client-matiere.jpeg` | avis n° 29, recadré sur l'assise et l'accoudoir, agrandi × 2 | velours et piqûres, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/03.jpg`, version noire du même modèle, mêmes cotes).

Photo écartée : `avis-photos/066-1.jpeg` (Brun, de dos), qui montre un coin déchiré (avis n° 66, 2 étoiles).

**Moteur :** Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` :
- garde-temps de 7 min et une relance ;
- deux files en parallèle (`fileA`, `fileB`) ;
- les 11 images sont passées au premier essai, en 55 à 75 s chacune, 6 minutes en tout ;
- aucun quota touché ;
- ChatGPT web (`_travail/generer_web.sh`, `gpt_image_web.mjs` corrigé du rouge) n'a pas servi.

Les fichiers temporaires et les journaux de Codex sont rangés dans `_travail/`.

Les prompts sont écrits par `_travail/ecrire_prompts.py`, sur la structure du gris. Dans les lignes de composition, les mots propres au gris ont été remplacés par ceux de ce modèle :
- « six squares » devient « quilted inside », ou les losanges ;
- « chrome » devient « noir » ;
- « linen-look » devient « velours » ;
- les accoudoirs sont nommés dans les vues 2, 3, 6, 7, 8 et 10.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en chêne vieilli, plan béton, vase de fleurs blanches et planche ronde, prise ronde à deux trous sur le flanc de l'îlot. Aucune fenêtre ; le soleil n'entre que par des taches sur le parquet. Produit fidèle : coque baquet, losanges, assise unie, levier, repose-pieds et socle noirs. Les deux tabourets prennent environ 73 % de la largeur, plus que les 60 % visés, mais ils sont entiers et bien visibles (même cas que le gris foncé). |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, flanc uni ; à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` trace 5 cotes : 51 cm accoudoirs compris, dossier de 41 cm de large et 37 cm de haut au-dessus de l'assise, assise de 53 à 73 cm du sol, socle de 41 cm. Pas de profondeur d'assise (38 cm) : elle ne se lit pas sur cette vue. Pas de hauteur totale : le fournisseur ne la donne pas. |
| 4 | `04-macro-velours.png` | Velours marron chocolat, une ligne piquée en diagonale avec les losanges flous au-dessus. Ni lin, ni cuir. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Deux panneaux, comme le noir pivotant qui a la même plage :<br>- îlot de 90 cm, assise de 60 à 65 cm ;<br>- bar de 100 cm, assise de 70 à 73 cm ;<br>- phrase « Ce tabouret se règle de 53 à 73 cm : pour un plan de 80 à 100 cm. ».<br>Pas de panneau table haute : le tabouret ne monte qu'à 73 cm. La silhouette vient de `06-profil.png`, avec l'assise à y 405 et le sol à y 1222. La colonne est raccourcie dans le tronçon 630-845, sous le levier. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, flanc uni de la coque, levier, repose-pieds vu par la tranche. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan des losanges, des accoudoirs et de l'assise unie, coupé à droite. |
| 8 | `08-face.png` | Face stricte, symétrique. |
| 9 | `09-dos.png` | Dos uni en velours, plus large en haut, conforme à la photo du client (avis n° 8). |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos, coupé à gauche, accoudoir droit entier. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, flanc droit. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D9) : deux tabourets aux bords, centre vide sur la face de l'îlot. Carte `_travail/carte_avis.py`, hauteur adaptée à 5 lignes. |

Aucune image refaite. Le marron des images générées est un peu plus chaud et plus roux que sur les photos des clients, prises en lumière froide. Il reste plus proche d'elles que la photo du fournisseur.

**Avis retenu (image 12) :** avis n° 11, coloris Brun, 2 pièces, 5 étoiles, 1er oct. 2025. Texte complet : « Vraiment très doux et couleur identique aux photos. Pour le prix, j'étais un peu dubitative mais la qualité est là ! très satisfaite ! ». La phrase sur le prix sort, le reste est coupé avec […] et les mots sont inchangés. La carte dit : « Vraiment très doux et couleur identique aux photos. […] la qualité est là ! très satisfaite ! ». Elle porte seulement les étoiles et la citation. C'est le seul avis en français à 4 ou 5 étoiles du coloris Brun ; il parle du toucher, de la couleur fidèle aux photos et de la qualité.

À savoir : l'avis n° 103 (3 étoiles, coloris Gris, en allemand) dit que la largeur et le dossier sont plus petits que les cotes annoncées (41 cm au lieu de 51, 32 cm au lieu de 37). L'image 3 garde les valeurs du fournisseur, comme le veut la règle.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-marron-reglable-lot-de-2` (`gid://shopify/Product/16367957442885`, ACTIVE).
- Le v1 a été sauvegardé avant l'envoi : sa liste de médias, avec les adresses des images, est dans le dossier `sauvegarde-produit/` du bloc-notes de session, fichier `tabouret-velours-pivotant-marron-v1-medias.json`.
- Envoi en JPEG qualité 86.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des 9 anciennes.
- Vérifié sur la boutique (`/products/<handle>.json`) : 12 images, premier texte alternatif « Deux tabourets de bar en velours marron devant un îlot en chêne vieilli ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-velours-pivotant-marron.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les 2 copies (`tabouret-velours-pivotant-marron--c-pivotante`, `tabouret-velours-pivotant-marron--marron`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.

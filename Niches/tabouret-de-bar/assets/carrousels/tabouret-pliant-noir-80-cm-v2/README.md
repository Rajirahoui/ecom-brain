---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant noir, sans dossier, assise en résine avec poignée, pieds croisés en acier noir, assise fixe à 80 cm — lot de 2"
fournisseur: "Temu 608917560108173"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot, faite sur le PC
---

# Carrousel v2 — Tabouret de bar pliant noir, 80 cm

Fait par la génération automatique lancée par Raji le 17-11 (modèle n° 27 du lot), le 18-11 au matin, **sur le PC Windows** (le Mac avait les modèles 22 à 25 en cours : le PC a pris la fin de la liste). Kit du pliant effet rotin marron (`../tabouret-pliant-effet-rotin-marron-80-cm-v2/`, Mac), même famille : pieds croisés en X, assise ronde avec poignée, 80 cm. Les cadrages des images 6 à 11 sont repris, couleurs et matière changées. Changent aussi : le bloc produit, l'image 4, le décor, les références et l'image 12 (carte d'avis : ce modèle a un vrai avis avec texte). La fusion des deux textes est faite par un petit générateur gardé hors du vault ; le résultat est `_travail/ecrire_prompts.py`.

**Décor :** D4 « Coin bar bohème », pour les images 1 et 12, 2e usage (la rotation reprend au plus ancien). Le 1er usage, le gris clair (`../tabouret-tissu-lin-gris-clair-v2/`), avait la table haute en pin vue de face, une niche arrondie, une suspension en rotin et un vase de pampa. Ici : appareil de biais pour l'image 1, table haute en pin massif à 107 cm (assise fixe de 80 cm, 27 cm d'écart), plateau en rotin avec deux tasses vides, pothos en pot de terre cuite, même niche et même suspension, parquet chêne, prise française au bas du mur.

**Coloris :** noir. La fiche Temu a deux variantes, « Weight:13 » et « As Shown 1 », sans dire laquelle est noire (à vérifier au panier, voir `a_valider` de la fiche) ; la fiche du site suit le noir des photos.

**Références jointes au moteur** (toutes viennent de `refs/temu-608917560108173/galerie/` ; le dossier `detail/` contient les mêmes fichiers) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/06.jpg`, tabouret de gauche recadré seul | forme : trois-quarts sur fond blanc, pieds en X, rivets, goupille, poignée |
| `refs/2-fournisseur-face.jpg` | `galerie/07.jpg`, vue de face recadrée, cote rouge « 29cm » effacée | barres repose-pieds à plusieurs hauteurs, pieds qui s'écartent vers le sol |
| `refs/3-photo-reelle-terrasse.jpg` | `galerie/09.jpg`, vraie photo en extérieur, tabouret de droite recadré | vraie couleur et vraie texture au jour, X des pieds vu de côté |
| `refs/6-fournisseur-matiere.jpg` | `galerie/07.jpg`, médaillon recadré à l'intérieur du cercle rouge | matière de l'assise et poignée, pour l'image 4 (avec la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/07.jpg`). `refs/7-fournisseur-goupille.jpg` (`galerie/12.jpg`) est gardée pour mémoire, non jointe.

**Produit (bloc PRODUIT des prompts) :** assise presque ronde de 33 × 29 cm et 3 cm d'épaisseur, en résine noire mate au grain fin, bord lisse arrondi, poignée oblongue près du bord arrière ; tubes d'acier noir mat d'environ 1,6 cm, deux paires de pieds croisés en X avec un petit rivet au croisement ; petites équerres noires sous l'assise, goupille de sécurité argentée ; barres repose-pieds à plusieurs hauteurs ; embouts en caoutchouc noir. Assise fixe à 80 cm. Toujours montré déplié.

**Cas particuliers du brief appliqués :**
- **Tabouret pliant** : montré déplié sur toutes les images, aucune image plié.
- **Sans dossier** : l'image 7 est un gros plan de l'assise.
- **Pas de vue de dos** (ce tabouret n'en a pas) : 9 = vue plongeante de face, 10 = gros plan du croisement des pieds et des repose-pieds, comme le pliant marron.
- **Hauteur fixe** : guide à un seul panneau, « Table haute, plan de 105 à 110 cm » (« Plan conseillé » de la fiche).
- **Lot de 2** : l'image 1 montre deux tabourets.
- **Cotes (image 3)** : 80 cm (assise et hauteur totale) et 29 cm de large pour l'assise (vue de dessus du fournisseur), cote placée au-dessus de l'assise (sur la résine noire, le trait ne se voyait pas). Pas tracée : la profondeur de 33 cm, illisible de face. Pas de « Ø » (l'assise n'est pas un cercle parfait).
- **Avis (image 12)** : vrai avis n° 2 de `refs/temu-608917560108173/avis.json`, 5 étoiles, 21 juil. 2026, variante « 13 ». Texte complet : « Pas encore utilisé mais le produit m’a l’air solide et correspond à la description. Merci ». Gardé : la phrase qui parle du produit, entière, mots et apostrophes inchangés ; coupé : « Merci ». La carte porte cinq étoiles et la citation sur trois lignes, rien d'autre. Écartés : n° 1 « super chouette merci » (ne dit rien du produit), n° 3 « 👍 », n° 4 à 7 sans texte. Carte posée au centre (haut de la carte à y = 600), elle cache la prise du mur du fond.

**Moteur :** Codex en ligne de commande, compte 2 (`~/.codex-compte2`), par `../_outils/codex_carrousel.py`, deux générations en parallèle ; les 11 images sont passées au premier essai, de 76 s à 132 s. Journal : `_travail/generation-pc.log`.

**Retouches après génération :**
- **Prise de l'image 1** : broche en haut, deux trous, mais un point entre les trous et une encoche à droite, effacés par `_travail/prise_nettoyage.py`. Avant : `_travail/01-table-haute-deux-tabourets-avant-prise.png`.
- **Marges blanches** : images 6, 8, 9 et 11 cadrées trop serré (92 à 96 % de la hauteur) ; réduites et recentrées à 80 % par `_travail/marges.py`. Originaux : `_travail/*-brut.png`.

| # | Fichier | Contrôle (18/11, PC) |
|---|---|---|
| 1 | `01-table-haute-deux-tabourets.png` | 2 tabourets pliants dépliés devant la table haute en pin, niche arrondie avec céramiques et livres, suspension en rotin, plateau en rotin avec deux tasses, pothos en terre cuite, parquet chêne ; plateau nettement plus haut que les assises ; prise française au bas du mur (retouchée). Ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, X des pieds et goupille ; à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : 29 cm au-dessus de l'assise, 80 cm à droite. Police DM Sans Medium. |
| 4 | `04-macro-resine.png` | Résine noire mate au grain fin, bord arrondi, poignée oblongue. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py ../_polices 06-profil.png 05-guide-hauteurs.png` (avant les marges), masque par seuil : un seul panneau, table haute, plan de 105 à 110 cm. |
| 6 | `06-profil.png` | Élévation de côté : grand X, rivet au croisement, goupille sous l'assise. Marges remises. |
| 7 | `07-gros-plan-assise.png` | Assise vue d'en haut avec sa poignée, haut des pieds, coupé à droite. |
| 8 | `08-face.png` | Face stricte, barres repose-pieds horizontales. Marges remises. |
| 9 | `09-vue-plongeante.png` | De face, légèrement plongeante : dessus de l'assise et poignée. Marges remises. |
| 10 | `10-gros-plan-repose-pieds.png` | Croisement des pieds, rivet, barres repose-pieds et embouts, coupé à gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, X des pieds lisible. Marges remises. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (même pièce, un tabouret à chaque bord, centre vide) ; carte `_travail/carte_avis.py`. |

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-pliant-noir-80-cm-lot-de-2` (`gid://shopify/Product/16369592992069`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi par `../_outils/envoi_shopify.py` (PC) : JPEG qualité 86, nommés `tabouret-de-bar-pliant-noir-80-cm-lot-de-2-<NN-nom>.jpg`.
- Sauvegarde des 9 médias du v1 avant l'envoi : `_travail/sauvegarde-medias-avant.json`.
- Ordre : nouvelles images ajoutées, attente des 12 READY, puis retrait des 9 anciennes du produit (`fileUpdate`, `referencesToRemove`).
- Vérifié par l'Admin API (12 médias, ordre et textes alternatifs de la fiche) et sur la boutique (`/products/tabouret-de-bar-pliant-noir-80-cm-lot-de-2.json` : 12 images).
- Textes alternatifs : clé `alts` de `fiches-produits/tabouret-pliant-noir-80-cm.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.

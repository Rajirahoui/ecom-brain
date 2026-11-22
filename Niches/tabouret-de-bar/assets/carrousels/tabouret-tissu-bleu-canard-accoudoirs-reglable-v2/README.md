---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar fauteuil en tissu tissé bleu canard capitonné, accoudoirs évasés, vérin noir, repose-pieds en piste, pied carré noir, assise réglable de 58 à 83 cm — à l'unité"
fournisseur: "Temu 604116306752202"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar fauteuil en tissu bleu canard, réglable

Nouveau produit N4 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

⛔ **Pivot :** non montré, non écrit (règle de Raji).

**Décor :** D9 « Chêne vieilli et mosaïque anthracite ». D8 (zellige vert bouteille) aurait juré avec le bleu canard ; il est passé au transparent pieds dorés.
- Îlot en chêne vieilli gris-beige, plan en béton, à 92 cm.
- Cruche en grès crème de branches d'olivier, deux tasses grises mouchetées vides.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/06`, tabouret seul sur fond blanc ;
- 2 : `galerie/01`, en cuisine ;
- 3 : `galerie/05`, recadrée sur la vue de profil. Le texte « 36 cm » a été recouvert d'un morceau du tissu voisin.
- 5 : `galerie/05`, cotes ;
- 6 : `galerie/07`, tissu capitonné, sans main.

**Cas particuliers :**
- **Vendu à l'unité**, mais l'image 1 montre deux tabourets (gabarit).
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : vérin, repose-pieds en piste et pied carré.
- **Réglable de 58 à 83 cm** : le guide a deux panneaux.
  - Îlot d'environ 90 cm : assise de 60 à 65 cm.
  - Table haute d'environ 105 cm : assise de 75 à 80 cm.
  - Échelle prise sur la profondeur de 45 cm. Silhouette tirée du 1er profil (trop sombre mais de la bonne forme), `_travail/06-profil-silhouette.png`. Détail en tête de `_travail/guide_hauteurs.py`.
- **Cotes :** 88 à 113 cm (hauteur totale), 58 à 83 cm (assise) et 64 cm (largeur aux accoudoirs), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2.
- Image 6, 1er essai trop sombre (tissu presque noir, médiane 22/51/57 contre 38/119/133 sur l'image 2). Refaite avec une consigne de lumière ajoutée à la fin de `prompts/06-profil.txt`. Ancien essai : `_travail/06-profil-essai1-trop-sombre.png`.
- Image 9, 1er essai du même côté que l'image 11. Refaite avec une consigne d'orientation ajoutée à la fin de `prompts/09-trois-quarts-droite.txt`. Ancien essai : `_travail/09-trois-quarts-droite-essai1-meme-cote-que-11.png`.
- ⚠ Ces deux consignes sont écrites dans les prompts, pas dans `config.json` : relancer `carrousel_v2.py prompts` les effacerait.

**Retouches :**
- Prises des images 1 (point entre les trous, pas de broche) et 12 (déformée) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), puis floutées comme le mur (1,3 et 1,8). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- tissu tissé bleu canard, capitonné en carrés (deux rangs de trois au dossier, trois à l'assise) ;
- accoudoirs évasés ;
- vérin noir avec manette, repose-pieds noir en forme de piste, pied carré noir.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-tissu-bleu-canard-accoudoirs-reglable` (`gid://shopify/Product/16403508363589`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.

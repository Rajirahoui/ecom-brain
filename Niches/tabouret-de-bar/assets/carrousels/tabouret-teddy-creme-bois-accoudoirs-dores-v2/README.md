---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave en tissu bouclé crème, arceau doré (dossier et accoudoirs), quatre pieds en noyer, repose-pieds doré, assise fixe à 67,5 cm — lot de 2"
fournisseur: "Temu 604043023847068"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar scandinave en bouclette crème, accoudoirs dorés, 67,5 cm

Nouveau produit N44 : la fiche existait dans le vault, pas sur la boutique. Coloris « Blanc + Bois » (crème). Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20 « Bleu nuit et marbre blanc » (le crème et le doré ressortent sur le bleu nuit).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** (coloris crème seulement : les gros plans de pieds à repose-pieds noir sont du coloris marron, écartés) :
- 1 : `galerie/01`, deux tabourets, face et trois-quarts ;
- 2 : `galerie/04` recadrée, trois-quarts sur fond blanc (cotes ignorées) ;
- 3 : `galerie/02`, deux tabourets, autres angles ;
- 5 : `galerie/04`, cotes (88 cm au total, 67,5 cm d'assise, 54,7 cm aux accoudoirs, assise 42 cm, repose-pieds à 25,5 cm, 48 x 44 cm au sol) ;
- 6 : `galerie/05`, arceau doré et dossier bouclé de près ;
- 7 : `galerie/06`, assise de près (gardée).

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan des pieds et du repose-pieds doré.
- **Hauteur fixe** : un panneau, Îlot (plan de 92 à 97 cm, fiche), « Assise fixe à 67,5 cm : pour un plan de 92 à 97 cm. » Script repris du rotin N37 (`_travail/guide_hauteurs.py`), sans la fermeture du tressage (elle comblait l'arceau) ; graines dans l'arceau et entre les pieds.
- **Cotes :** 88 cm (hauteur totale, haut de l'arceau) et 67,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- Le titre fournisseur cite du cuir PU marron : rien de tel sur ce coloris. Bouteilles d'alcool des photos fournisseur : jamais reprises.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 245,182,284,221). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. La prise de l'image 12 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque bouclette crème à dossier étroit, arceau doré qui part des côtés de l'assise et fait le tour du dossier ;
- quatre pieds plats en noyer, repose-pieds carré doré ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-scandinave-boucle-creme-bois-accoudoirs-dores-lot-de-2`, 12 images, `gid://shopify/Product/16411950973253`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

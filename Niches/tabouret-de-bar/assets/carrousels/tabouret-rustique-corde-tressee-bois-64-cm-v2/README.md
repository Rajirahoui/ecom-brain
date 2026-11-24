---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar rustique en bois massif ton noyer, dossier et assise en corde de papier tressée (paillage), traverses en H et repose-pieds avant, assise fixe à 64,5 cm — lot de 2"
fournisseur: "Temu 606347844234612"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rustique en bois et corde tressée, 64,5 cm

Nouveau produit N46 : la fiche existait dans le vault, pas sur la boutique. Coloris brun. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11 « Blanc lumineux » (le noyer et la corde cannelle ressortent sur le blanc).
- Pichet en céramique blanche avec branches d'olivier, planche ronde en chêne clair vide.

**Références** (coloris brun seulement ; le coloris naturel clair des autres photos est écarté) :
- 1 : `galerie/02`, deux tabourets, face et trois-quarts ;
- 2 : `galerie/04` recadrée, fond blanc (cotes ignorées) ;
- 3 : `galerie/03`, deux tabourets de trois-quarts ;
- 5 : `galerie/04`, cotes (89 cm au total, 64,5 cm d'assise, assise 43 x 39,5 cm, repose-pieds à 22 cm, 44 x 42 cm au sol) ;
- 6 : `galerie/06`, dossier tressé de près ;
- 7 : `galerie/07`, assise tressée de près (gardée).

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan des pieds et traverses.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm, fiche), « Assise fixe à 64,5 cm : pour un plan de 90 à 95 cm. » Script repris du cannage N43 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cotes :** 89 cm (hauteur totale) et 64,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Corde** : nature non précisée par le fournisseur, le prompt dit « twisted paper cord ». **Prix** fournisseur élevé : à revoir (fiche, `a_valider`). Bouteilles d'alcool des photos fournisseur : jamais reprises.

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai.

**Retouches :**
- Prise de l'image 1 (petite marque sur le côté) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1045,126,1107,188). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. La prise de l'image 12 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- bois ton noyer, pieds arrière qui montent en montants de dossier, chevilles rondes aux assemblages ;
- dossier et assise en corde cannelle tressée en paillage, traverses en H et repose-pieds avant ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-rustique-corde-tressee-bois-64-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412031516997`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

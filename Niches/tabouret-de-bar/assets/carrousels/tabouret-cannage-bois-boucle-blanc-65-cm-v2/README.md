---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois clair couleur miel, dossier ovale en cannage de rotin, assise en tissu bouclé blanc, traverses en bois et repose-pieds avant, assise fixe à 65 cm — lot de 2"
fournisseur: "Temu 605913649931127"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar blanc et bois, cannage et bouclette, 65 cm

Nouveau produit N43 : la fiche existait dans le vault, pas sur la boutique. Coloris « Blanc » (assise blanche, bois clair). Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D10 « Zellige vert d'eau » (le bois miel et le blanc ressortent).
- Pichet en grès crème avec branches d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02`, deux tabourets à un îlot, trois-quarts ;
- 2 : `galerie/04` côté gauche, face sur fond blanc (cotes ignorées) ;
- 3 : `galerie/04` côté droit, profil ;
- 5 : `galerie/04`, cotes (93 cm au total, 65 cm d'assise, assise 45,5 x 40 cm, dossier 40 x 31,5 cm, repose-pieds à 19,5 cm, 45,5 x 50,5 cm au sol) ;
- 6 : `galerie/06`, vignette du cannage.

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan des pieds et traverses.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm, fiche), « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du rotin N37 (`_travail/guide_hauteurs.py`) : graines dans les trois cadres fermés par les traverses ; près du sol, sur 140 px, seul le bois saturé compte (l'ombre au sol fermait le bas).
- **Cotes :** 93 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : un seul avis, 4 étoiles, coloris Beige : « ils sont sympas , je trouve le bois un peu "jaune" mais la qualité est bien et ils sont confortables ». La réserve sur la couleur du bois ne se coupe pas sans changer le sens (même décision que l'acacia) : pas de carte. L'image 12 est une situation.
- **Bois** : couleur miel comme sur les photos ; essence non précisée par le fournisseur. **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 302,153,360,211). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (petites marques sur les côtés) : même greffe, boîte 64,76,120,133, puis flou de 0,5. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- dossier ovale en cannage dans un cadre en bois cintré porté par les pieds arrière, assise bouclette blanche ;
- quatre pieds en bois miel, traverses latérales et arrière, repose-pieds avant bas ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bois-cannage-boucle-blanc-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411924824389`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

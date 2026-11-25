---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en similicuir marron effet daim, coque matelassée à petit dossier, pieds fuselés en métal noir, repose-pieds carré, assise fixe à 64 cm — lot de 2"
fournisseur: "Temu 601099625166507"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar marron en similicuir matelassé, 64 cm

Nouveau produit N63 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D15, meubles taupe, îlot gris à plan en pierre, vitrine à bocaux, chêne clair. Le brun ressort.
- Pichet en céramique crème avec des herbes sèches, petite planche en bois avec une miche de pain.

**Références** :
- 1 : `galerie/03`, deux tabourets bruns sur fond blanc ;
- 2 : `galerie/06`, les mêmes, sous un autre angle ;
- 3 : `detail/03`, les mêmes, sous un autre angle ;
- 5 : `galerie/04`, dessin des cotes : 88, 64, 43, 23,5 ;
- 6 : `galerie/03` recadrée, matelassage (macro).
- Les autres coloris (gris, noir) ne sont pas joints.

**Cas particuliers :**
- **Pas de vue de dos ni de profil** chez le fournisseur : l'image 9 est un trois-quarts vu de l'autre côté, l'image 10 un gros plan du piètement.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N62, pour les pieds en métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, au-dessus et au-dessous de la barre.
- **Cotes :** 88 cm (hauteur totale) et 64 cm (assise), toutes deux du fournisseur.
- **Avis** : 25 avis. La carte reprend un avis 5 étoiles du coloris Brun, texte entier, mots inchangés : « tabourets de bonne qualité, très bien emballés . ils sont très confortables. »
  - Seule l'espace avant le point a été retirée.
  - La carte est posée sur le mur, au-dessus du plan de travail. À y = 640, elle couvrait les pieds et les repose-pieds.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 2, 3, 4, 7 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (point sous le centre) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 268,231,313,275. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 204,255,248,300, puis un flou de 0,6. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- similicuir brun effet daim, coque matelassée en carreaux avec petit dossier ;
- quatre pieds fuselés noirs légèrement écartés, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-marron-similicuir-matelasse-64-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412532244805`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche, un seul produit à ce nom.
- Les deux premiers envois ont échoué pendant l'upload des images (délai dépassé, puis erreur SSL vers `shopify-staged-uploads.storage.googleapis.com`). Aucun produit n'avait été créé (vérifié par le handle) ; le 3e envoi est passé.

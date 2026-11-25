---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise ronde effet chêne clair, cadre en tubes carrés d'acier blanc, repose-pieds carré, assise fixe à 64 cm — lot de 2"
fournisseur: "Temu 603390742500900"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar blanc, assise ronde effet bois, 64 cm

Nouveau produit N68 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, îlot bleu nuit et plan en marbre blanc. Le blanc et le chêne clair ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, deux tabourets dans une cuisine (cotes ignorées) ;
- 2 : `detail/02`, un tabouret près d'un îlot arrondi ;
- 3 : `detail/01`, deux tabourets dans une cuisine ;
- 5 : `galerie/01`, cotes : 64 cm, 32 x 32 cm ;
- 6 : `galerie/01` recadrée (980,320,1500,560), assise et haut d'un pied (macro).
- Le fournisseur n'a aucune photo sur fond blanc. La variante Temu s'appelle « Jaune », mais toutes les photos montrent un cadre blanc et une assise chêne clair.

**Cas particuliers :**
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N42, pour une structure blanche sur fond blanc (`_travail/guide_hauteurs.py`). Seuil 12 : les pieds sont à environ 228, le fond à 254.
  - Graines entre les pieds et dans l'ombre au sol. Sans elles, l'ombre dessinait un faux barreau au ras du sol.
- **Cotes :** 64 cm (assise) et 32 cm (largeur de l'assise ronde), du fournisseur.
- **Avis** : 34 avis. La carte reprend un avis 5 étoiles en français, texte entier, mots inchangés : « deux tabourets de bar qui se glissent facilement sous la table pour un gain de place. très solides et très facile à monter. je valide à 100% ».
  - La carte, sur quatre lignes, est posée en haut, sur les placards et la crédence. Au milieu, elle couvrait les pieds intérieurs.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 2, 4, 8 et 12 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (point au centre, terre en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1044,133,1104,191. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (point au centre) : même greffe, boîte 1136,195,1200,259, puis un flou de 0,6. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). L'image 6 était déjà sous la cible. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- assise ronde effet chêne clair, cadre en tubes carrés blancs ;
- pieds légèrement écartés, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-blanc-assise-ronde-effet-bois-64-cm-lot-de-2`, 12 images, `gid://shopify/Product/16413411770693`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

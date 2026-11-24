---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois courbé ton noyer et simili cuir noir, assise galbée en ailes et dossier séparé tenu par une lame de métal noir, vérin, repose-pieds et socle rond noirs, assise réglable de 59 à 70 cm — lot de 2"
fournisseur: "Temu 609404233608736 (coloris noir)"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois courbé et simili cuir noir, réglable

Nouveau produit N27 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D1 « Cuisine sauge » (premier usage pour un nouveau produit).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne vide.

**Références** (coloris noir seulement ; le marron existe aussi, pas retenu) :
- 1 : `detail/20`, trois-quarts sur fond blanc ;
- 2 : `detail/04`, face (`detail/10` = même vue) ;
- 3 : `detail/14`, profil ;
- 4 : `detail/21`, vraie vue de dos (dos en noyer, lame noire) ;
- 5 : `galerie/03`, cotes (93 à 103,5 cm, assise 59 à 70 cm, repose-pieds 21 à 32 cm, socle 45 cm, assise 51 x 38 cm, dossier 31 cm) ;
- 6 : `detail/18`, assise de près.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur réglable, mais pas assez pour une table haute** (59 à 70 cm) : un seul panneau, Îlot (plan de 85 à 95 cm), « Ce tabouret se règle de 59 à 70 cm : pour un plan de 85 à 95 cm. » Guide copié du N21 ; graines dans le vide de la lame et dans la boucle du repose-pieds.
- **Cotes :** « 93 à 103,5 cm » (hauteur totale) et « 59 à 70 cm » (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Pivot** annoncé par le fournisseur (flèches) : ni montré ni écrit (règle de Raji). **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 987,241,1044,302). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (broches en haut et en bas) : même greffe, boîte 1161,150,1224,218, puis flou de 1,0 comme le fond. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise galbée en ailes et dossier séparé en bois courbé ton noyer, garnis de simili cuir noir ;
- lame de métal noir au dos, manette, vérin, repose-pieds en boucle et socle rond noirs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bois-courbe-simili-cuir-noir-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16411604910405`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

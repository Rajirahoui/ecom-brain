---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vieux rose (rose foncé) à surpiqûres verticales, coque d'une pièce, quatre pieds fuselés en acier noir, cadre repose-pieds noir, assise fixe à 76 cm — lot de 2"
fournisseur: "Temu 603640370673252"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours rose foncé surpiqué, 76 cm

Nouveau produit N39 : la fiche existait dans le vault, pas sur la boutique. Même châssis et mêmes cotes que les velours capitonnés N20 et N38, avec des canaux verticaux au lieu de carrés. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13 « Chêne clair et chevrons » (autre décor que le N38).
- Pichet en céramique blanche avec herbes séchées, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02`, trois-quarts ;
- 2 : `galerie/01`, deux tabourets ;
- 3 : `galerie/04`, profil ;
- 4 : `galerie/05`, vraie vue de dos ;
- 5 : `galerie/06`, cotes (modèle gris) ;
- 6 : `galerie/03`, recadrée sur le dossier surpiqué.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos lisse, image 10 = gros plan du dos.
- **Hauteur fixe** : `05-guide-hauteur.png` du N20 repris tel quel (même silhouette, même 76 cm) : Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. »
- **Cotes :** 104 cm (hauteur totale) et 76 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Couleur** : « rose foncé » sur la fiche ; vieux rose un peu mauve sur les photos, décrit ainsi dans le prompt (« dusty rose »). Pas de collection « rose » dans le méga-menu : rangé dans velours.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous, marques sur les côtés) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 380,150,425,198). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques en haut et en bas, floue) : même greffe, boîte 53,126,97,169, puis flou de 0,9 comme le fond. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours vieux rose à canaux verticaux sur l'avant du dossier, lignes sur l'assise, dos lisse ;
- quatre pieds fuselés noirs, cadre repose-pieds carré noir ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-rose-fonce-76-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411882553669`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

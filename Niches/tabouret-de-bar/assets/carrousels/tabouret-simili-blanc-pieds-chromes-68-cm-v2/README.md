---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir blanc, dossier incurvé surpiqué en pointes, dos lisse, assise épaisse à passepoil, quatre pieds chromés, cadre repose-pieds chromé, assise fixe à 68,5 cm — lot de 2"
fournisseur: "Temu 608914607294307"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en simili cuir blanc, pieds chromés, 68,5 cm

Nouveau produit N35 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19 « Brique et bleu nuit ».
- Pichet en émail blanc avec eucalyptus, planche ronde en bois foncé vide.

**Références** :
- 1 : `detail/20`, trois-quarts sur fond blanc ;
- 2 : `detail/21`, face ;
- 3 : `detail/19`, profil ;
- 4 : `detail/18`, vraie vue de dos ;
- 5 : `galerie/04`, cotes (100 cm au total, 68,5 cm d'assise, dossier 34 cm, assise 42 x 40 cm et 6 cm d'épaisseur, repose-pieds à 24,3 cm, 42 x 45 cm au sol) ;
- 6 : `detail/17`, dossier de près.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos lisse, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau, Îlot (plan de 95 à 100 cm, plan conseillé de la fiche), « Assise fixe à 68,5 cm : pour un plan de 95 à 100 cm. » Guide copié du pin blanc N32 (blanc sur fond blanc : seuil 8, bande du sol limitée aux pieds).
- **Cotes :** 100 cm (hauteur totale) et 68,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- « Renfort croisé » annoncé mais invisible sur les photos : pas montré.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 12 (allemande, floue) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1139,78,1194,132), puis flou de 1,6 comme le fond. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- simili cuir blanc, dossier surpiqué en canaux qui se rejoignent en pointes, dos lisse, passepoils ;
- quatre pieds chromés légèrement évasés, cadre repose-pieds chromé ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-simili-blanc-pieds-chromes-68-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411709505861`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

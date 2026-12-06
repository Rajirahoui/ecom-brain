---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili vert aspect vieilli : assise carrée 47 x 47 x 7 cm, petit dossier coussin 25,5 x 20 cm tenu par deux tiges noires, deux pieds avant droits, base demi-lune posée au sol, assise fixe à 66 cm, hauteur totale 89 cm — lot de 2"
fournisseur: "Temu 605533679495300"
created: 2026-12-04
statut: sur la fiche en brouillon (2026-12-04), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en simili vert, base demi-lune, 66 cm

Nouveau produit N166 : la fiche existait dans le vault, pas sur la boutique. Même annonce que N165 (marron). Configuration : `_travail/config.json` (`scratchpad 6a26f558…/cfg_n165_166.py vert`, structure reprise du velours noir à piètement luge N149, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D5, cuisine familiale : meubles en placage noyer à poignées laiton, péninsule en noyer à plan blanc fin, carrelage gris clair, réfrigérateur blanc en bord de cadre. Le vert olive et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03`, deux verts à un îlot (décor ignoré) ;
- 2 et 3 : `galerie/04` recadrée, le schéma de face et de profil (coloris marron : forme seulement) ;
- 4 : `galerie/10` recadrée, un tabouret taupe vu de dos dans une scène (forme seulement) ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/03` recadrée, dossier et assise verts de près (macro).

**Cas particuliers :**
- **Structure** relevée sur le schéma et les scènes : les deux tiges du dossier descendent jusqu'au sol en pieds arrière, rapprochées (environ 16 cm) ; les pieds avant sont aux coins ; le rail en demi-lune, posé au sol, relie le bas des pieds avant et passe derrière. Barre repose-pieds avant et barres latérales basses.
- **Vue de dos** : aucune sur fond blanc chez le fournisseur ; la forme vient d'un tabouret taupe vu de dos dans une scène (`galerie/10`). Image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » Script repris du velours noir à piètement luge, `_travail/guide_hauteurs.py`. Sol y = 1168, assise y = 344, graines 600,700, 600,980 et 600,1110, seuil 14.
- **Cotes :** 89 cm (hauteur totale) et 66 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1063 610 "v:89 cm:194:630:1010" "v:66 cm:432:680:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 04-12 au matin, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (allemandes : griffes en haut et en bas, point entre les trous) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,165,444 ; boîtes 72,158,125,212 et 284,87,336,137), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise carrée en simili vert aspect vieilli, bord surpiqué, sur un cadre noir fin ;
- petit dossier coussin arrondi tenu par deux tiges noires réunies en haut ;
- pieds avant droits, rail en demi-lune au sol, repose-pieds bas ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
- Écart toléré : sur les vues 2, 7 et 8, la petite barre qui réunit les deux tiges dépasse d'environ 1 cm au-dessus du dossier (chez le fournisseur, elle affleure le haut du dossier).

## Sur la boutique (2026-12-04)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`) : `tabouret-de-bar-vert-simili-cuir-base-demi-lune-66-cm-lot-de-2`, 12 images, `gid://shopify/Product/16441805308229`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.

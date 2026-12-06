---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir rouge capitonné : coque fauteuil à accoudoirs évasés, dossier en trois panneaux capitonnés en carrés, assise capitonnée 40 x 36 cm, colonne noire à vérin, repose-pieds ovale et socle carré noirs, assise réglable de 58 à 83 cm, hauteur totale 88 à 113 cm — à l'unité"
fournisseur: "Temu 604116306763815"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rouge capitonné à accoudoirs, socle carré réglable

Nouveau produit N169 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n169.py`, structure reprise du N167 (velours vert foncé à accoudoirs, réglable), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D12, cuisine blanche sans poignées et colonnes en chêne clair, îlot en chêne clair à plan blanc, trois suspensions en globes plissés, parquet de chêne pâle. Le rouge et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, de face ;
- 3 : `galerie/03`, de profil ;
- 4 : `galerie/04`, dos de trois-quarts ;
- 5 : `galerie/02` (pas de schéma chiffré : cotes du texte) ;
- 6 : `galerie/05` recadrée, le capitonnage vu de dessus (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos ; image 10 = gros plan du pied.
- **Image 9 refaite** : le 1er essai mettait une couture au milieu du dos ; la vraie photo montre un panneau lisse, coutures aux deux coins (prompt précisé). 1er essai : `_travail/09-dos-essai1.png`.
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 60 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 58 à 83 cm : il convient aux deux. » Script repris du N167, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur la profondeur de 45 cm, contrôlée par l'accoudoir de 15 cm et le dossier de 30 cm) ; boucle du repose-pieds évidée et socle carré redessiné en plaque plate (vu un peu de haut sur le profil).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1123 410 "v:88 à 113 cm:139:560:1040" "v:58 à 83 cm:482:722:900"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup, image 9 refaite une fois), synchro git en pause pendant la génération. Premier lot avec le bac à sable Windows « unelevated » (`_Scripts/codex_image_cli.sh`) : plus de fenêtre d'autorisation Windows.

**Retouches :**
- Prises des images 1 et 12 (point entre les trous et griffes ; prise déformée) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 267,283,324,340 et 57,196,106,244), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque fauteuil en simili cuir rouge vif brillant, dossier en trois panneaux capitonnés en carrés, assise capitonnée, aucun bouton, accoudoirs évasés, passepoil ;
- colonne noire mate à vérin, petit levier, repose-pieds en boucle ovale, socle carré plat noir ;
- dos lisse, coutures aux coins ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

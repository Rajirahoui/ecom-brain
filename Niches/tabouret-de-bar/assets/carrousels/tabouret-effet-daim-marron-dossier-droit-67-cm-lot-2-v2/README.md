---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu technique effet daim marron vieilli : haut dossier droit légèrement galbé en deux panneaux séparés par une couture verticale, assise épaisse à passepoil, quatre pieds fuselés en métal noir, cadre repose-pieds noir, assise fixe à environ 67,5 cm, hauteur totale 101 cm — lot de 2"
fournisseur: "Temu 608983326810925"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar effet daim marron à haut dossier, 67,5 cm

Nouveau produit N154 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n154.py`, reprise du N152 effet daim, dossier et pieds changés) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13, îlot en chêne clair à plan blanc épais, parquet en point de Hongrie. Le marron ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1000 px) :
- 1 : `detail/10`, trois-quarts sur fond blanc ;
- 2 : `galerie/07`, face ;
- 3 : `detail/09`, profil ;
- 4 : `galerie/05`, vraie vue de dos ;
- 5 : `galerie/03`, cotes : 101, 61 + 6,6, dossier 44 x 35,5, assise 40 x 39,3, repose-pieds 24, 42 x 44 ;
- 6 : `detail/15`, dossier de près (macro).

**Cas particuliers :**
- **Hauteur d'assise** déduite du schéma : 61 cm sous le coussin + 6,6 cm de mousse, soit environ 67,5 cm.
- **Variante** « Lot de 2-1 » de l'annonce : lot de 2 retenu, à confirmer (fiche).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 67,5 cm : pour un plan de 95 à 100 cm. » Script repris du N152, `_travail/guide_hauteurs.py`. Sol y = 1150, assise y = 432, seuil 14, graines 646,650, 646,800, 646,1000 et 646,1120.
- **Cotes :** 101 cm (hauteur totale) et 67,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1093 780 "v:101 cm:153:600:1010" "v:67,5 cm:462:740:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (encoches latérales de prise allemande sur un visage français) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 1095,177,1169,251 et 1140,127,1205,193, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- haut dossier droit effet daim marron, deux panneaux séparés par une couture verticale, devant et dos ;
- assise épaisse à passepoil ;
- quatre pieds fuselés en métal noir, cadre repose-pieds noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

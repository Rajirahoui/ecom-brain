---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir noir : dossier incurvé surpiqué (canaux verticaux qui se rejoignent en pointes au milieu), dos lisse, assise épaisse à passepoil, quatre pieds ronds noirs à embouts dorés, cadre repose-pieds noir, assise fixe à 68,5 cm, hauteur totale 100 cm — lot de 2"
fournisseur: "Temu 603524675035153"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en simili cuir noir, dossier surpiqué, embouts dorés, 68,5 cm

Nouveau produit N153 : la fiche existait dans le vault, pas sur la boutique. Même annonce que le N152 (marron effet daim). Même modèle que le blanc à pieds chromés (`tabouret-simili-blanc-pieds-chromes-68-cm`) : configuration reprise, matière et pieds changés (`scratchpad/cfg_n152_153.py noir`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D10, îlot habillé de zellige vert d'eau, plan en travertin clair, meubles en chêne clair. Le noir et les embouts dorés ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références :**
- 1 : `detail/30`, trois-quarts sur fond blanc ;
- 2 : `detail/29`, face ;
- 3 : `detail/31`, profil ;
- 4 : `detail/32`, dos ;
- 5 : `galerie/26`, cotes : 100, 68,5, assise 42 x 40 x 6, dossier 34, repose-pieds 24,3, 42 x 45 ;
- 6 : `galerie/27`, dossier de près (macro).

**Cas particuliers :**
- **Renfort croisé** annoncé, visible seulement sous l'assise : pas montré.
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 68,5 cm : pour un plan de 95 à 100 cm. » Script repris du blanc à pieds chromés, `_travail/guide_hauteurs.py`. Sol y = 1190, assise y = 400, seuil 14, graines 626,650, 626,800, 626,1000 et 626,1150.
- **Cotes :** 100 cm (hauteur totale) et 68,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1096 760 "v:100 cm:164:640:1010" "v:68,5 cm:458:750:880"`.
- **Avis** : un seul avis sur l'annonce, sans texte. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 : déjà françaises (broche de terre en haut), laissées telles quelles.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier incurvé en simili cuir noir, surpiqué de canaux verticaux qui se rejoignent en pointes au milieu, dos lisse ;
- assise épaisse à passepoil ;
- quatre pieds ronds noirs à embouts dorés, cadre repose-pieds noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

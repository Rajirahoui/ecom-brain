---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar : dossier en cannage de rotin naturel dans un cadre en bois clair, porté par les montants arrière en métal noir, coussin d'assise épais en chenille ivoire bouclée, structure et cadre repose-pieds en métal noir, assise fixe à 69 cm, hauteur totale 96,5 cm — lot de 2"
fournisseur: "Temu 609034866395240"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar cannage et chenille ivoire, métal noir, 69 cm

Nouveau produit N145 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le B1 (assise chenille noire, ancien script) : description reprise du B1 et adaptée, structure de configuration reprise du N132. Configuration : `_travail/config.json` (`scratchpad/cfg_n145.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D9, îlot en planches de chêne vieilli gris-beige, plan épais en béton gris, meubles bas anthracite, crédence en petite mosaïque anthracite, parquet de chêne. L'ivoire et le rotin ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1000 px) :
- 1 : `detail/11` recadrée, un ivoire de trois-quarts (décor ignoré) ;
- 2 : `galerie/07`, deux ivoire ;
- 3 : `detail/09` recadrée, de côté ;
- 5 : `galerie/08`, cotes : 96,5, 69, 46,2 x 59,8, assise 46, coussin 6,5 ;
- 6 : `detail/16`, cannage et coussin de près (macro).

**Cas particuliers :**
- **Hauteur d'assise** : 69 cm d'après le schéma (galerie/08) ; la fiche noire du même modèle (B1) indique « environ 60 cm (estimée sur photo) », à corriger (fiche).
- **Pas de vue de dos nette** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 69 cm : pour un plan de 95 à 100 cm. » Script repris du N132, `_travail/guide_hauteurs.py`. Sol y = 1152, assise y = 382, seuil 14, graines 627,700 et 627,1050.
- **Cotes :** 96,5 cm (hauteur totale) et 69 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1116 820 "v:96,5 cm:133:620:1010" "v:69 cm:415:760:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1074,90,1133,149 et 1160,118,1214,172, puis un flou de 0,8 (image 1) et de 1,2 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier en cannage de rotin naturel dans un cadre en bois clair, porté par les montants arrière noirs ;
- coussin d'assise épais en chenille ivoire bouclée ;
- structure, pieds et cadre repose-pieds en métal noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

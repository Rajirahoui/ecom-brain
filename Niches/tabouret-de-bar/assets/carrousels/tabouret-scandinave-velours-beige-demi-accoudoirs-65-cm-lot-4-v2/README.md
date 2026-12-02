---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave en velours beige, coque enveloppante à demi-accoudoirs, coussin d'assise, pieds fuselés en métal effet bois clair, repose-pieds carré, assise fixe à 65 cm, hauteur totale 92 cm — lot de 4"
fournisseur: "Temu 608974736859047"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar scandinave en velours beige, demi-accoudoirs, 65 cm

Nouveau produit N114 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n114.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D9, îlot en chêne vieilli à plan en béton gris, mosaïque et meubles anthracite, parquet de chêne. Le beige et le bois clair ressortent.
- Pichet en céramique blanche avec des herbes de la pampa séchées, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/02`, quatre tabourets sur fond blanc ;
- 2 : `galerie/01`, en cuisine (décor ignoré) ;
- 3 : `galerie/03`, de face ;
- 4 : `galerie/04`, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/05`, cotes : 92 cm, 44 x 46 ;
- 6 : `galerie/06`, velours et coussin de près (macro).

**Cas particuliers :**
- **Même coque** que le N14 (`../tabouret-velours-beige-demi-accoudoirs-65-cm-v2/`, pieds noirs) et le B8 : description de la coque reprise, pieds en métal effet bois clair.
- **Vraie vue de dos** (d'après `galerie/04`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N111 (bois clair), passé à 65 cm, `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous du repose-pieds. Sol y = 1208, assise y = 345, seuil 10.
- **Cotes :** 92 cm (hauteur totale, schéma) et 65 cm (assise, texte du fournisseur). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 440 "v:92 cm:161:530:1010" "v:65 cm:434:770:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Nom de modèle et marque** de l'annonce : jamais cités.

**Moteur :** Codex compte 1, le 02-12. L'image 12 a échoué la première fois (prompt retiré du disque par un rebase de la synchro git), refaite ensuite au premier essai.

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 45,137,88,187, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque enveloppante en velours beige chaud à demi-accoudoirs, coussin d'assise séparé, dos lisse ;
- quatre pieds fuselés effet chêne clair, repose-pieds carré du même effet bois ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

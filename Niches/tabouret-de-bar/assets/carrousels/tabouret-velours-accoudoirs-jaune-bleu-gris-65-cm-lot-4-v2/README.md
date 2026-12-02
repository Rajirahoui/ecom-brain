---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours uni, coque enveloppante à demi-accoudoirs et coussin d'assise, quatre pieds fuselés en métal noir, cadre repose-pieds carré noir, assise fixe à 65 cm, hauteur totale 92 cm — lot de 4 couleurs : bleu, jaune, gris clair, gris foncé"
fournisseur: "Temu 609759910531640"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours à accoudoirs, jaune, bleu et gris, 65 cm

Nouveau produit N137 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le B8 (terracotta, gris, beige), fait avec l'ancien script : description du produit reprise du B8 (`../tabouret-velours-accoudoirs-terracotta-gris-beige-lot-4-v2/_travail/ecrire_prompts.py`), structure de configuration reprise du N132. Configuration : `_travail/config.json` (`scratchpad/cfg_n137.py`) ; prompts : `../_outils/carrousel_v2.py`, puis une ligne « COLOURS IN THIS IMAGE » ajoutée à chaque prompt.

**Décor :** D13, îlot en chêne clair à plan blanc épais, meubles blancs, mur blanc avec une étagère en chêne et deux céramiques crème, parquet en point de Hongrie. Les quatre velours et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Couleurs, image par image** (lot mixte) : 1 = bleu + jaune, 2 = gris clair + gris foncé, 3 et 7 = bleu, 4 et 8 = gris foncé, 6 et 11 = jaune, 9 et 10 = gris clair (vraie vue de dos du fournisseur en gris clair), 12 = gris foncé + bleu.

**Références** (800 px) :
- 1 : `galerie/02`, les quatre couleurs ;
- 2 : `galerie/03`, gris foncé de face ;
- 3 : `galerie/06`, gris foncé de près ;
- 4 : `galerie/04`, gris clair de trois-quarts arrière (vrai dos) ;
- 5 : `galerie/05`, cotes : 92, 44 x 46 ;
- 6 : `galerie/06`, gris foncé de près (macro).

**Cas particuliers :**
- **Bleu** : un bleu soutenu (bleu nuit) sur les photos, pas bleu canard : fiche en « bleu ».
- **Vraie vue de dos** (d'après `galerie/04`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N132, `_travail/guide_hauteurs.py`. Sol y = 1211, assise y = 328, seuil 14, graines 627,650 et 627,1100.
- **Cotes :** 92 cm (hauteur totale) et 65 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1121 800 "v:92 cm:155:620:1010" "v:65 cm:438:800:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque et nom de modèle** de l'annonce : jamais cités.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 (encoches sur les côtés) et 12 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1128,157,1195,222 et 1055,68,1110,124, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque enveloppante en velours uni à demi-accoudoirs, coussin d'assise séparé, dos lisse, dans les quatre couleurs du lot ;
- quatre pieds fuselés en métal noir, cadre repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

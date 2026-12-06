---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours crème (blanc cassé chaud) : dossier large (50 cm) et cintré de 25 cm, en bandes de velours épaisses tressées en losanges, tenu par deux fins montants dorés coiffés d'une boule ; assise ronde rembourrée (38 cm, 6 cm) sur un liseré doré ; colonne dorée à vérin, levier noir, repose-pieds en boucle doré de 26 cm, socle rond doré de 37 cm ; assise réglable de 70 à 81 cm, hauteur totale 88 à 100 cm — lot de 4"
fournisseur: "Temu 605563962411782"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours crème tressé, pied doré, 70-81 cm

Nouveau produit N179 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n179.py`, structure reprise du N133 (velours tressé noir, pied doré réglable, guide à deux panneaux, carte d'avis), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D9, îlot en chêne vieilli à lames verticales, plan en béton gris, crédence en mosaïque anthracite, meubles hauts anthracite, parquet de chêne. Le crème et l'or ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/02` recadrée (680,30,1560,1560), trois-quarts ;
- 2 : `galerie/01`, les quatre ;
- 3 : `galerie/03` recadrée (840,180,1470,1420), profil du schéma ;
- 5 : `galerie/03`, schéma coté ;
- 6 : `galerie/04` recadrée (980,320,1470,810), la tresse (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan du pied.
- **Hauteur** : 70 à 81 cm, trop haut pour un îlot standard de 90 cm : le guide propose un bar (plan d'environ 100 cm) et une table haute (plan d'environ 105 cm).
- **Hauteur** : Deux panneaux, bar (plan d'environ 100 cm, assise 70 à 75 cm) et table haute (plan d'environ 105 cm, assise 75 à 81 cm), avec la phrase « Ce tabouret se règle de 70 à 81 cm : pour un plan de 95 à 110 cm. » Script repris du N133, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 37 cm, contrôlée par le dossier) ; vide entre le dossier et l'assise et boucle du repose-pieds évidés ; socle vu de haut redessiné en cône et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1119 540 "v:88 à 100 cm:148:510:1050" "v:70 à 81 cm:455:700:880"`.
- **Avis** : 24 avis sur l'annonce, 10 avec texte. Avis n° 2 (5 étoiles, en français, as***_1, 28-05-2026), mot pour mot : « Trop Trop beau! la qualité est juste top!!! ». Carte posée sur le fond `_travail/12-fond-avis.png` par `_travail/carte_avis.py` (y = 440), étoiles et texte seulement : image `12-avis-client.png`
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 1 : prise déjà française (terre en haut), laissée telle quelle. Fond de l'image 12 (prise allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 203,201,251,250), puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours crème, dossier large tressé en losanges sur deux montants dorés à boule, assise ronde sur liseré doré ;
- colonne dorée à vérin, levier noir, repose-pieds en boucle doré, socle rond doré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

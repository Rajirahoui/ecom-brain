---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable en velours noir : dossier bas en bande de velours tressée tenu par un fin cadre doré, assise carrée épaisse, vérin, levier, demi-anneau repose-pieds et socle rond (41,5 cm) dorés, assise de 61,5 à 82,5 cm, hauteur totale de 83 à 104 cm — à l'unité"
fournisseur: "Temu 601099979269334"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours noir tressé, pied doré, réglable

Nouveau produit N133 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n133.py`, reprise du N53, même modèle en rose) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D10, îlot habillé de zellige vert d'eau, plan en travertin, meubles en chêne clair, mur crème, grandes dalles beiges, lumière rasante. Le noir et l'or ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/04`, noir de trois-quarts sur fond blanc ;
- 2 : `galerie/03`, trois noirs en cuisine (décor ignoré) ;
- 3 : `galerie/12`, noir de face ;
- 5 : `galerie/05`, cotes (version crème) : 83-104, 61,5-82,5, socle 41,5 ;
- 6 : `galerie/12` recadrée, tresse noire (macro).

**Cas particuliers :**
- **Rotation** annoncée par le fournisseur : ni montrée ni écrite (règle de Raji).
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = vérin, levier, repose-pieds et socle.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 61,5 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 61,5 à 82,5 cm : il convient aux deux. » Guide copié du N53, constantes reprises sur `_travail/06-profil-brut.png` : socle x 384 à 896 (41,5 cm, 12,3 px/cm), assise y = 298, sol y = 1216, colonne nue 555-768 et 862-1030, tranche 580-760. Repose-pieds supposé fixe : la colonne est raccourcie ou rallongée au-dessus de lui.
- **Cotes :** « 83 à 104 cm » (hauteur totale) et « 61,5 à 82,5 cm » (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 740 "v:83 à 104 cm:195:720:1090" "v:61,5 à 82,5 cm:414:770:880"`.
- **Avis** (image 12) : avis n° 7 du même modèle (`refs/temu-601099979269334/avis.md`), 5 étoiles, en français, coloris rose : « Très belle qualité ». Texte entier, mots inchangés, rien sur la couleur. Le seul avis noir en français (n° 4) cite le site du fournisseur : écarté (mots non modifiables). Carte (`_travail/carte_avis.py`) posée sur la façade de l'îlot (y = 640).
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 (point entre les trous, encoche sur le côté) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1088,156,1151,224, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. Prise du fond de l'image 12 : déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier bas en bande de velours noir tressée, tenu par un fin cadre doré, assise carrée épaisse en velours noir ;
- levier, vérin, demi-anneau repose-pieds et socle rond dorés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

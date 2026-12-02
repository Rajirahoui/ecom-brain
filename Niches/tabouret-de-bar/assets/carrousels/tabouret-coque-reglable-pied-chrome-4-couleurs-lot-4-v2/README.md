---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable à coque d'une pièce en polypropylène mat avec coussin intégré, vérin, levier, repose-pieds et socle rond (38,5 cm) chromés, assise de 63 à 84 cm — lot de 4 couleurs : gris foncé, bleu canard, blanc, noir"
fournisseur: "Temu 609759910554859"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar réglable, pied chromé, lot de 4 couleurs

Nouveau produit N131 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n131.py`, reprise du N23, même modèle en pied noir) ; prompts : `../_outils/carrousel_v2.py`, puis une ligne « COLOURS IN THIS IMAGE » ajoutée à chaque prompt.

**Décor :** D22, îlot arrondi en enduit beige à la chaux, trois suspensions en rotin, murs en enduit, grandes dalles beiges, lumière chaude. Les quatre couleurs et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Couleurs, image par image** (lot mixte, comme le N121) : 1 = gris foncé + bleu canard, 2 = blanc + noir, 3 = bleu canard, 4 et 7 = noir, 6 et 11 = blanc, 8 = gris foncé, 9 = bleu canard, 10 = coque gris foncé en haut, 12 = noir + bleu canard.

**Références** :
- 1 : `galerie/02`, les quatre couleurs sur fond blanc ;
- 2 : `galerie/03`, gris foncé de face ;
- 3 : `galerie/05`, blanc de profil ;
- 4 : `galerie/04`, bleu canard de trois-quarts (couleur) ;
- 6 : `galerie/06`, coussin noir de près (macro).

**Cas particuliers :**
- **Rotation** annoncée par le fournisseur : ni montrée ni écrite (règle de Raji).
- **Repose-pieds** en boucle devant la colonne, comme sur les photos du fournisseur.
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = vérin, levier, repose-pieds et socle.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 63 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 63 à 84 cm : il convient aux deux. » Guide copié du N23, constantes reprises sur `_travail/06-profil-brut.png` : socle x 380 à 868 (38,5 cm, 12,7 px/cm), coussin y = 335, sol y = 1172, colonne nue 610-800 et 855-1000, tranche 650-750. Repose-pieds supposé fixe : la colonne est raccourcie ou rallongée au-dessus de lui.
- **Cotes :** assise « 63 à 84 cm » et socle « 38,5 cm », du texte du fournisseur (pas de schéma). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 700 "v:63 à 84 cm:356:740:900" "h:38,5 cm:293:670:1160"`. La hauteur totale (104 cm) n'est donnée qu'en position haute : pas tracée.
- **Avis** : un seul, 5 étoiles sans texte : pas de carte. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1112,254,1166,308 et 1181,285,1220,324, puis un flou de 0,8 (image 1) et de 1,4 (image 12, prise hors de la zone nette). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce mate et coussin de la même teinte, dans les quatre couleurs du lot ;
- levier, vérin, repose-pieds en boucle et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel : assise ronde et dossier en panneau aspect bois grège, dossier sur une plaque de métal courbe, bande rivetée noire sous l'assise, quatre pieds en acier noir, anneau repose-pieds noir, assise fixe à 73 cm, hauteur totale 99 cm — lot de 2"
fournisseur: "Temu 604260473395596"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel grège et noir, à dossier, 73 cm

Nouveau produit N138 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n138.py`, reprise du N13, même modèle en brun) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21, meubles bas vert forêt laqués, crédence en marbre blanc veiné, îlot à lattes verticales de chêne, plan en pierre claire, parquet de chêne. Le grège et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1500 px ramenées à 1000) :
- 1 : `galerie/02`, deux grège en cuisine (décor ignoré) ;
- 2 : `galerie/03`, deux grège à un îlot ;
- 3 : `galerie/06` recadrée sous le texte, assise grège et rivets de près ;
- 5 : `galerie/04`, cotes : 73, 99, 54 ;
- 6 : `galerie/06` recadrée (macro).

**Cas particuliers :**
- **Panneaux** en aggloméré à décor bois (annonce) : la fiche n'écrit pas « bois massif ».
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = pieds et anneau.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 73 cm : pour un plan de 100 à 105 cm. » Script repris du N13, `_travail/guide_hauteurs.py`. Sol y = 1203, assise y = 372, seuil 14, graines 627,700 et 627,1100.
- **Cotes :** 99 cm (hauteur totale) et 73 cm (assise), du fournisseur (73,1 et 99,1 arrondis comme le schéma). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1092 740 "v:99 cm:181:660:1010" "v:73 cm:420:720:880"`.
- **Avis** (image 12) : avis n° 6 de ce modèle (`refs/temu-604260473395596/avis.md`), 5 étoiles, en français, coloris grège : « Parfait comme sur les photos excellente qualité ». Texte entier, mots inchangés, sur deux lignes. L'avis n° 1 cite la plateforme : écarté (mots non modifiables). Carte (`_travail/carte_avis.py`) posée sur la façade de l'îlot (y = 560).
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises de l'image 1 (léger point entre les trous) et du fond de l'image 12 (broches en haut et en bas, point au centre) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1029,52,1091,110 et 1095,178,1147,227, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde et dossier aspect bois grège, dossier sur une plaque de métal courbe, bande noire à rivets sous l'assise ;
- quatre pieds en acier noir, anneau repose-pieds noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

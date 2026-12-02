---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar (chaise de bar) en tissu beige sur structure en bois clair : assise épaisse de 13 cm surpiquée en bandes, dossier droit en deux bandes avec une poignée découpée bordée de bois, quatre pieds carrés et barreaux en bois clair, barreau avant à 21 cm, assise fixe à 66 cm, hauteur totale 95 cm — lot de 2"
fournisseur: "Temu 606461392464586"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu beige, pieds en bois, poignée, 66 cm

Nouveau produit N140 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n140.py`, structure reprise du lin gris foncé à pieds bois, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14, meubles noirs mats sans poignées, réglette lumineuse chaude sous les meubles hauts, îlot plaqué noyer à plan noir fin, parquet de chêne moyen, lumière du soir. Le beige et le bois clair ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1200 px ramenées à 1000) :
- 1 : `galerie/07`, deux beiges en cuisine (décor ignoré) ;
- 2 : `galerie/11`, deux beiges à un îlot ;
- 3 : `galerie/02` recadrée, profil (version moutarde : forme seulement) ;
- 5 : `galerie/02`, cotes : 95, 66, assise 45 x 42, épaisseur 13, dossier 39 x 32, barreau 21, 45 x 56 ;
- 6 : `galerie/07` recadrée sur le dossier et la poignée (macro).

**Cas particuliers :**
- **Matière** : la fiche technique Temu dit « rotin », les photos montrent un tissu rembourré sur bois ; matière exacte du tissu non précisée (fiche).
- **Couleurs** : la galerie montre beige, gris et moutarde ; seul le beige est en vente : références beiges, le profil moutarde ne sert qu'à la forme.
- **Pas de vue de dos en beige** : image 9 = trois-quarts droite, image 10 = gros plan des pieds et des barreaux.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » Script repris du lin gris foncé, `_travail/guide_hauteurs.py`. Sol y = 1197, assise y = 392, seuil 14, graines 627,800 et 627,1100.
- **Cotes :** 95 cm (hauteur totale) et 66 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1114 760 "v:95 cm:156:600:1010" "v:66 cm:452:760:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 (point entre les trous, encoches) et 12 : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1119,251,1171,304 et 1163,133,1210,180, puis un flou de 0,8 (image 1) et de 1,2 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- tissu beige, assise épaisse surpiquée en bandes, dossier droit en deux bandes avec poignée découpée bordée de bois ;
- montants arrière, quatre pieds carrés et barreaux en bois clair ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

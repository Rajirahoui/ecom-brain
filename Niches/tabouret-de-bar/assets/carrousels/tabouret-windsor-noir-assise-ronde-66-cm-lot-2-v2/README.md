---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à dossier Windsor : cadre en métal noir mat, dossier arrondi à barreaux verticaux, assise ronde rembourrée en similicuir noir sur un cercle de métal, quatre pieds écartés, repose-pieds en cadre carré, assise fixe à 66 cm, hauteur totale 96 cm — lot de 2"
fournisseur: "Temu 605868955427081"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar Windsor noir, assise ronde, 66 cm

Nouveau produit N151 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le Windsor bronze (`tabouret-vintage-bronze-dossier-windsor-66-cm`), ici en noir sur noir. Configuration : `_travail/config.json` (`scratchpad/cfg_n151.py`, reprise du Windsor bronze, matière et couleurs changées) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D8, îlot aux angles arrondis en enduit blanc chaud, plan en noyer, crédence en zellige vert bouteille, parquet de chêne. Le noir ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (2000 px ramenées à 1000) :
- 1 : `detail/20` recadrée, deux noirs sur fond blanc ;
- 2 : `galerie/01`, deux noirs en cuisine (décor ignoré) ;
- 3 : `detail/19` recadrée, de face (schéma, chiffres ignorés) ;
- 5 : `detail/19`, cotes : 96, 30, 7, 59, 42, 39 ;
- 6 : `detail/20` recadrée, assise noire (macro).

**Cas particuliers :**
- **Variante** « Noir-B » de l'annonce : à confirmer (fiche). La galerie montre aussi du doré, du marron et du blanc : seules les photos noir sur noir servent de référence.
- **Pas de vue de dos ni de profil** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du piètement.
- **Rotation** annoncée par le fournisseur : jamais reprise.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » Script repris du Windsor bronze, `_travail/guide_hauteurs.py`. Sol y = 1176, assise y = 405, seuil 14, graines 626,600, 626,700, 626,1050 et 626,1150.
- **Cotes :** 96 cm (hauteur totale) et 66 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1146 760 "v:96 cm:140:630:1010" "v:66 cm:455:680:880"`.
- **Avis** : un seul avis sur l'annonce ; il parle de rotation et cite la plateforme : pas de carte. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 12 (prise allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîte 72,107,128,167, puis un flou de 1,4. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 est déjà française (broche de terre en haut) : laissée telle quelle. Liseré rose très pâle autour des ombres après la réduction des marges (rééchantillonnage) : gris clairs neutralisés sur les images 6, 8, 9 et 11 (`scratchpad/neutre.py`).
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- cadre en métal noir mat, dossier arrondi à barreaux verticaux ;
- assise ronde épaisse en similicuir noir sur un cercle de métal noir ;
- quatre pieds écartés, repose-pieds en cadre carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

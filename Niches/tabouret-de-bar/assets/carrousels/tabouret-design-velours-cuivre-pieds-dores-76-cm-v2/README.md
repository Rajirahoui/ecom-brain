---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar design en velours cuivré capitonné en carrés, coque d'une pièce, dos lisse, pieds fins dorés, repose-pieds carré doré, assise fixe à 76 cm, hauteur totale 102 cm — à l'unité"
fournisseur: "Temu 609273505486873"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar design en velours cuivré, pieds dorés, 76 cm

Nouveau produit N122 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n122.py`, à partir de celle du N38) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14, meubles noir mat sans poignées, îlot en noyer à plan noir fin, ruban lumineux chaud sous les meubles hauts, parquet de chêne. Le cuivre et l'or ressortent.
- Pichet en céramique blanche avec des herbes de la pampa séchées, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, de face ;
- 3 : `galerie/03`, de profil ;
- 4 : `galerie/04`, de dos (vrai dos) ;
- 5 : `galerie/05`, cotes (version grise) : 76, 102, assise 43,5 x 32,5, repose-pieds 27 ;
- 6 : `galerie/02` recadrée, capitonnage (macro).

**Cas particuliers :**
- **Même dessin** que les velours capitonnés 76 cm (rose foncé N38, vert foncé N20) : configuration reprise, velours cuivré et pieds dorés.
- **Titre du fournisseur** « réglable, pivotant » : faux, quatre pieds fixes sur les photos ; jamais repris.
- **Nom de modèle et marque** (fabricant polonais) : jamais cités.
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du N20, `_travail/guide_hauteurs.py`. Sol y = 1192, assise y = 340, seuil 14.
- **Cotes :** 102 cm (hauteur totale) et 76 cm (assise). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1073 740 "v:102 cm:153:540:1010" "v:76 cm:405:735:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 199,225,242,273 et 62,137,104,182, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours cuivré, capitonnage en carrés sur le dossier et l'assise, dos lisse ;
- quatre pieds fins dorés, repose-pieds carré doré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

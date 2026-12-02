---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige clair, coque d'une pièce à dossier haut piqué en losanges, quatre pieds fins en métal effet chêne, cadre repose-pieds effet chêne à 32,5 cm, assise fixe à 75,5 cm, hauteur totale 112 cm — lot de 4"
fournisseur: "Temu 609548383439233"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours beige, losanges, pieds effet chêne, 75,5 cm

Nouveau produit N129 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n129.py`, reprise du velours gris foncé, même modèle) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D2, îlot habillé de tasseaux de noyer, plan épais en travertin, mur en enduit beige à la chaux, grandes dalles de pierre beige, lumière rasante. Le beige et le bois ressortent en clair-obscur.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02`, trois-quarts ;
- 2 : `galerie/01`, les quatre tabourets ;
- 3 : `galerie/06`, profil ;
- 4 : `galerie/07`, vraie vue de dos ;
- 5 : `galerie/08`, cotes (version grise) : 112, 75,5, assise 44 x 40, repose-pieds 32,5 ;
- 6 : `galerie/04` recadrée sur le dossier en losanges (macro).

**Cas particuliers :**
- **Pieds** : le titre Temu dit « pieds en chêne », la fiche technique dit métal et les pieds sont fins : « effet chêne » partout, à confirmer (fiche).
- **Rotation** annoncée par le titre Temu, absente des photos (quatre pieds fixes) : jamais reprise.
- **Vraie vue de dos** (d'après `galerie/07`) : image 9 = dos, image 10 = gros plan du dos lisse.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75,5 cm : pour un plan de 100 à 105 cm. » Script repris du velours gris foncé, `_travail/guide_hauteurs.py`. Sol y = 1208, assise y = 422, seuil 14, graines 643,705 et 643,1100.
- **Cotes :** 112 cm (hauteur totale) et 75,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1075 800 "v:112 cm:139:600:1010" "v:75,5 cm:444:790:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 (petites encoches sur les côtés) et prise floue de l'image 12 (broche en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1143,146,1201,204 et 1120,134,1166,184, puis un flou de 0,8 (image 1) et de 1,6 (image 12, prise hors de la zone nette). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 9 et 11 ramenées à 80 % (`_travail/marges.py`) ; l'image 8 y était déjà. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours beige clair, dossier haut piqué en losanges, assise piquée, dos lisse ;
- quatre pieds fins effet chêne, cadre repose-pieds carré du même effet ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

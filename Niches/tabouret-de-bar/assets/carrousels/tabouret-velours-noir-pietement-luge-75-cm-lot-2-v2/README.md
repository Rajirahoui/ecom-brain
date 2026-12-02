---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar : assise carrée rembourrée en velours noir, dossier en coussin cylindrique de velours noir tenu par un arceau en tube noir, piètement luge en tube carré noir, barre repose-pieds avant et traverse arrière, assise fixe à 75 cm, hauteur totale 95,5 cm — lot de 2"
fournisseur: "Temu 601099668212013"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours noir, piètement luge, 75 cm

Nouveau produit N149 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n149.py`, structure reprise du velours vert à piètement luge, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25, comptoir en enduit blanc cassé, deux étagères en bois foncé, sol en damier crème et beige. Le noir ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde vide.

**Références** (1000 px) :
- 1 : `galerie/01`, deux noirs sur fond blanc ;
- 2 : `galerie/02` recadrée, trois-quarts du schéma (cotes ignorées) ;
- 3 : `galerie/03`, deux noirs à un îlot (décor ignoré) ;
- 5 : `galerie/02`, cotes : 95,5, 75, assise 39 x 38,5, coussin de dos 26, traverse 35 ;
- 6 : `galerie/01` recadrée, velours (macro).

**Cas particuliers :**
- **Gris foncé** de la même annonce écarté : une seule photo.
- **Pas de vue de dos ni de profil** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du piètement.
- **Image 6 refaite** : la première version inventait deux barres latérales entre le pied avant et le pied arrière. Le fournisseur n'a qu'une barre repose-pieds avant et une traverse arrière ; la consigne de la vue de profil le dit maintenant (« no horizontal bar from the front leg to the back leg »). Première version : `_travail/_v1-06/`.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Script repris du velours vert à piètement luge, `_travail/guide_hauteurs.py`. Sol y = 1203, assise y = 300, seuil 14, graines dans le cadre du piètement luge (640,500, 640,800, 640,1100, 640,1180) et sous le patin (500,1230, 760,1230).
- **Cotes :** 95,5 cm (hauteur totale) et 75 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 700 "v:95,5 cm:170:645:1010" "v:75 cm:385:690:880"`.
- **Avis** : carte sur l'image 12, avis n° 3 de l'annonce (sc***24, 11-02-2026, 5 étoiles, coloris Noir, en français) : « Magnifique et de très bonne qualité ! Rien à dire ». Mots inchangés ; la coupe de ligne a été déplacée (« … très bonne / qualité ! Rien à dire ») pour que la carte tienne entre les deux tabourets (`_travail/carte_avis.py`, y = 560).
- **Marque** : aucune sur l'annonce.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 45,288,87,330 et 239,306,290,357, puis un flou de 1,0 (image 1) et de 1,2 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise carrée épaisse en velours noir sur un cadre carré noir ;
- dossier en coussin cylindrique de velours noir sur un arceau en tube rond noir ;
- piètement luge en tube carré noir, barre repose-pieds avant et traverse arrière, aucune barre latérale ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

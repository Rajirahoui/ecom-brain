---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en rotin naturel, coque à petit dossier enveloppant, quatre pieds en tige d'acier noir, repose-pieds en barres noires, assise fixe à 75 cm, hauteur totale 91 cm — à l'unité"
fournisseur: "Temu 609463557806863"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en rotin naturel, pieds noirs, 75 cm

Nouveau produit N113 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n113.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16, îlot bleu ciel cannelé à plan en marbre blanc, meubles crème, parquet de chêne miel. Le rotin et le noir ressortent.
- Pichet en céramique blanche avec des herbes de la pampa séchées, planche ronde en noyer vide.

**Références** (photos de 1600 px ramenées à 1000) :
- 1 : `galerie/02`, deux tabourets sur fond blanc ;
- 2 : `galerie/03`, trois-quarts ;
- 3 : `galerie/05`, profil ;
- 4 : `galerie/06`, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/09`, cotes : 91 cm, 75 cm, assise 44 x 33, 46 x 44 au sol ;
- 6 : `galerie/07`, rotin de près (macro).

**Cas particuliers :**
- **Autre modèle** que le rotin naturel 66 cm (`../tabouret-rotin-naturel-66-cm-v2/`, dossier haut en chevrons) : ici un petit dossier bas qui enveloppe l'assise.
- **Coloris** : seul le naturel est en vente (le noir est épuisé, ses photos n'ont pas servi).
- **Vraie vue de dos** (d'après `galerie/06`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Script repris du N108 (75 cm), `_travail/guide_hauteurs.py`. Graines entre les pieds, entre les barres et sous elles. Sol y = 1212, assise y = 233, seuil 14.
- **Cotes :** 91 cm (hauteur totale) et 75 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1093 700 "v:91 cm:181:495:1010" "v:75 cm:342:690:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 02-12, tout au premier essai, environ 2 à 4 min par image (3 en parallèle).

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 71,140,125,194, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (même défaut) : même greffe, boîte 35,150,76,200, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque en rotin naturel miel, petit dossier bas qui enveloppe l'assise, brins horizontaux liés sur trois montants gainés, bord épais gainé ;
- quatre pieds fins en tige d'acier noir, évasés, repose-pieds en barres noires sur pattes carrées ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

---
type: carrousel
niche: "Tabouret de bar"
produit: "Fauteuil de bar d'extérieur en toile textilène bleu marine rembourrée à bandes, haut dossier, accoudoirs incurvés, quatre pieds cintrés et anneau repose-pieds en métal laqué brun-noir, assise fixe à 70 cm, hauteur totale 123 cm — lot de 2"
fournisseur: "Temu 605617968245784"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar extérieur bleu à accoudoirs, 70 cm

Nouveau produit N118 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n118.py`, à partir de celle du N112) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13, îlot en chêne clair à plan blanc épais, parquet de chêne en chevrons. Le bleu marine ressort.
- Pichet en céramique blanche avec des branches d'eucalyptus, planche ronde en noyer vide.

**Références** (photos de 1600 px ramenées à 1000) :
- 1 : `galerie/01`, deux fauteuils sur fond blanc ;
- 2 : `galerie/08` recadrée, trois-quarts (cotes ignorées) ;
- 3 : `galerie/03`, deux fauteuils sur fond blanc, autre angle ;
- 5 : `galerie/08`, cotes : 27,5 in = 70 cm, 48,4 in = 123 cm ;
- 6 : `galerie/07` recadrée, toile et accoudoir de près (macro).

**Cas particuliers :**
- **Même modèle** que le N112 (`../tabouret-exterieur-textilene-rouge-accoudoirs-70-cm-v2/`, autre vendeur), ici en bleu marine et en toile rembourrée : le dossier est partagé en trois bandes, l'assise d'un seul panneau.
- **Pivot** : annoncé par le fournisseur (`galerie/06`, « 360° »), jamais montré ni écrit (règle de Raji).
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 70 cm : pour un plan de 95 à 100 cm. » Script repris du N112, `_travail/guide_hauteurs.py`. Sol y = 1204, assise y = 530, seuil 14, graines entre les pieds, sous l'anneau et dans la boucle de l'accoudoir.
- **Cotes :** 123 cm (hauteur totale) et 70 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1108 560 "v:123 cm:179:530:1010" "v:70 cm:590:715:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 02-12 ; le compte 1 a atteint sa limite des 5 heures (retour à 5 h 14), le compte 2 a pris le relais, plusieurs essais au-delà du délai de 7 min 30 repris dans `generated_images`. Synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 76,182,135,240, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques en bas) : même greffe, boîte 28,157,85,215, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- toile textilène bleu marine chiné, rembourrée, dossier à trois bandes, cadre en métal brun-noir ;
- deux accoudoirs plats incurvés, enroulés à l'avant ;
- quatre pieds cintrés depuis un moyeu sous l'assise, anneau repose-pieds rond ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

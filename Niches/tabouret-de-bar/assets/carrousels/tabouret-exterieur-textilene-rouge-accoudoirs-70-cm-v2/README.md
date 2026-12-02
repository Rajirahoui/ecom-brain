---
type: carrousel
niche: "Tabouret de bar"
produit: "Fauteuil de bar d'extérieur en toile textilène rouge brique, haut dossier, accoudoirs incurvés, quatre pieds cintrés et anneau repose-pieds en métal laqué brun-noir, assise fixe à 70 cm, hauteur totale 123 cm — lot de 2"
fournisseur: "Temu 609862452904799"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rouge d'extérieur, toile textilène et accoudoirs, 70 cm

Nouveau produit N112 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n112.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24, îlot en pierre grise brute, mur à tasseaux de chêne, sol en pierre pâle. Le rouge ressort. Comme les autres extérieurs (N18, N55, N69), le fauteuil est montré en cuisine.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, deux fauteuils sur fond blanc ;
- 2 : `galerie/03` recadrée, trois-quarts (cotes ignorées) ;
- 3 : `galerie/05` recadrée, un fauteuil sur une terrasse (encarts retirés) ;
- 5 : `galerie/03`, cotes : 27,5 in = 70 cm, 48,4 in = 123 cm, 22,8 in = 58 cm, 25,2 in = 64 cm ;
- 6 : `galerie/07` recadrée, toile et accoudoir de près (macro).

**Cas particuliers :**
- **Pivot** : le fournisseur annonce un fauteuil pivotant (« 360° »). Règle de Raji : jamais montré ni écrit. La photo `galerie/06` (360°) n'a pas servi. Le moyeu sous l'assise se voit sur l'image 10, sans flèche ni mention.
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Pieds** : sur l'image 8 (face), le piètement est tourné d'un huitième de tour, ce qui montre trois pieds de face ; c'est le même piètement à quatre pieds.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 70 cm : pour un plan de 95 à 100 cm. » Script repris du N18 (extérieur à accoudoirs, 70 cm), `_travail/guide_hauteurs.py`. Graines entre les pieds, sous l'anneau et dans la boucle de l'accoudoir. Sol y = 1150, assise y = 570, seuil 14.
- **Cotes :** 123 cm (hauteur totale) et 70 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1137 560 "v:123 cm:162:495:1010" "v:70 cm:585:720:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 02-12, tout au premier essai, environ 2 à 4 min par image (2 en parallèle).

**Retouches :**
- Prise de l'image 1 (marques entre les trous et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1084,146,1143,205, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise allemande à clips) : même greffe, boîte 1087,97,1130,145, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- toile textilène rouge brique d'une pièce pour l'assise et le haut dossier, cadre en métal brun-noir ;
- deux accoudoirs plats incurvés, enroulés à l'avant ;
- quatre pieds cintrés depuis un moyeu sous l'assise, anneau repose-pieds rond ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

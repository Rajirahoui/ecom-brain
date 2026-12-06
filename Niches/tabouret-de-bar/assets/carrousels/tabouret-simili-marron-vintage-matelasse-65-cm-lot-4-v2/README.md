---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir marron vintage (brun cognac vieilli, nuancé) matelassé en carrés : coque d'une pièce à petit dossier évasé (environ 23 cm), sans accoudoirs, dos lisse ; quatre pieds fins fuselés en métal noir mat, cadre repose-pieds carré noir ; assise de 39 x 35 cm fixe à 65 cm, hauteur totale 88 cm, 39 x 45 cm au sol — lot de 4 à monter"
fournisseur: "Temu 608866557377722"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar marron vintage, simili matelassé, 65 cm

Nouveau produit N176 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n176.py`, structure reprise du N115 (même modèle en velours bleu pétrole, 65 cm, vrai dos), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D7, table haute en bois massif sur pieds noirs, crédence en carreaux à motifs, sol en carreaux ciment noir, blanc et gris. Le marron ressort sur les carreaux.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03`, face sur blanc ;
- 2 : `galerie/02`, les quatre sur blanc ;
- 3 : `galerie/05`, profil ;
- 4 : `galerie/04`, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/06`, schéma coté (88, 39, 45) ;
- 6 : `galerie/03` recadrée (200,0,580,290), le matelassage (macro).

**Cas particuliers :**
- **Même modèle** que le N115 (velours bleu pétrole) et les velours matelassés multicolores : ici en simili cuir marron vieilli.
- **Vrai dos** : image 9 = dos, image 10 = gros plan du dos.
- **Décor « table »** : l'image 1 s'appelle `01-table-haute-deux-tabourets`.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 90 à 95 cm), avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N115 ; sol y = 1220, assise y = 292, graines 640,650 et 640,1050.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1108 400 "v:88 cm:135:520:1010" "v:65 cm:412:705:870"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Prises des images 1 (point et clip) et 12 (point et clip) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 75,225,137,286 et 67,117,135,201), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir marron cognac vieilli et nuancé, coque d'une pièce matelassée en carrés, petit dossier évasé, dos lisse ;
- quatre pieds fins fuselés noirs, cadre repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

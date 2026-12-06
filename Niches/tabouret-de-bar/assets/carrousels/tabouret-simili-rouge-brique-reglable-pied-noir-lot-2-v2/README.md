---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir rouge brique : dossier rectangulaire rembourré à coins arrondis (30 cm), coutures passepoilées, porté par une barre plate noire qui part sous l'arrière de l'assise ; assise carrée rembourrée 42 x 38 x 6 cm ; colonne noire à vérin, levier, repose-pieds en boucle et socle rond de 47 cm noirs, assise réglable de 64 à 85 cm, hauteur totale 98 à 119 cm — lot de 2"
fournisseur: "Temu 608845082547525"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rouge brique réglable, pied noir

Nouveau produit N172 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n172.py`, structure reprise du N150 (simili vert matelassé, réglable, colonne noire, pas de vue de dos), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21, îlot à lattes de chêne et plan en pierre claire, meubles vert forêt laqués, crédence en marbre blanc, parquet de chêne. Le rouge brique et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
Seulement trois photos distinctes chez le fournisseur.
- 1 : `galerie/03`, les deux de face sur fond blanc ;
- 2 : `galerie/01` recadrée (60,430,560,1370), tabouret de gauche en situation, trois-quarts ;
- 3 : `galerie/02` recadrée (830,350,1370,1490), profil du schéma coté ;
- 5 : `galerie/02`, schéma coté ;
- 6 : `galerie/03` recadrée (110,95,560,480), le dossier (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan du pied.
- **Hauteur totale** : 98 à 119 cm sur le schéma, 86 à 120 cm dans le texte de l'annonce ; le schéma est retenu.
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 64 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 64 à 85 cm : il convient aux deux. » Script repris du N150, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 47 cm, contrôlée par le dossier) ; vide sous le dossier et boucle du repose-pieds évidés ; socle vu de haut redessiné en cône court et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1122 625 "v:98 à 119 cm:134:560:1050" "v:64 à 85 cm:450:700:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Prises des images 1 (trait entre les trous) et 12 (prise allemande) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 295,155,356,218 et 275,61,328,114), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir rouge brique satiné aux fines craquelures, dossier rectangulaire lisse à coutures passepoilées sur une barre plate noire, assise carrée rembourrée ;
- colonne noire à vérin, levier noir, repose-pieds en boucle noir, socle rond noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

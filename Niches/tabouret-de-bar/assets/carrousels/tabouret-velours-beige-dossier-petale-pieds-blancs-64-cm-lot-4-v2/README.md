---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige très clair (crème) : coque à dossier pétale de 24 cm, cinq pétales arrondis séparés par des surpiqûres, les pétales des côtés enveloppent l'assise ; assise ronde épaisse de 41 x 39,5 x 7 cm ; quatre pieds fins évasés blancs à patins noirs ; anneau repose-pieds doré à 20 cm du sol ; assise fixe à 64,5 cm, hauteur totale 88 cm, 50 x 51 cm au sol — lot de 4"
fournisseur: "Temu 607317584149587"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar beige à dossier pétale, 64,5 cm

Nouveau produit N173 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n173.py`, structure reprise du N135 (velours gris matelassé, quatre pieds, 64,5 cm fixe, plan de 90 à 95 cm), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6, îlot en chêne fumé foncé à retombée, crédence en carreaux beige, sol en pierre claire. Le crème et le doré ressortent sur le bois foncé.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/02` recadrée (85,245,615,1040), trois-quarts ;
- 2 : `galerie/04` recadrée (80,180,570,1010), face du schéma ;
- 3 : `galerie/04` recadrée (660,180,1160,1010), profil du schéma ;
- 5 : `galerie/04`, schéma coté (88, 64,5, 50 x 51, assise 41 x 39,5 x 7, dossier 24, repose-pieds 20) ;
- 6 : `galerie/02` recadrée (805,165,1135,495), médaillon du dossier et de l'assise (macro).

**Cas particuliers :**
- **Couleur** : la fiche dit beige, les photos montrent un crème (blanc cassé chaud) ; les images suivent les photos.
- **Pieds** : blancs mats comme sur les photos ; la fiche fournisseur dit métal, le prompt les décrivait gainés de velours (rendu blanc mat, sans tissu visible).
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Prix provisoire** 619,9 € le lot de 4, élevé : à valider.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 90 à 95 cm), avec la phrase « Assise fixe à 64,5 cm : pour un plan de 90 à 95 cm. » Script repris du N135 ; sol y = 1183, assise y = 344, graines 627,700 et 627,1050 ; pieds crème : la bande « près du sol » réduite à 25 px (patins noirs seuls).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1072 400 "v:88 cm:174:420:990" "v:64,5 cm:452:705:850"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Prises des images 1 (broche et point entre les trous) et 12 (point et clip) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 1102,242,1157,294 et 1142,182,1193,239), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours crème, dossier en cinq pétales surpiqués au bord festonné, pétales des côtés autour de l'assise, assise ronde épaisse ;
- quatre pieds fins évasés blancs, patins noirs, anneau repose-pieds doré fin ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

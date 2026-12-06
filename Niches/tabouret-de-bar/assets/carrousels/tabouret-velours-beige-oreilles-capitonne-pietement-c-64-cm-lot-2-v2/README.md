---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige clair (champagne pâle) : dossier à oreilles de 33 cm, capitonné à boutons en losanges, bordé d'une rangée de clous argentés, dos lisse ; assise épaisse bordée de deux rangées de clous ; piètement luge en tube carré chromé, deux pieds avant reliés par une barre repose-pieds à environ 20 cm, deux pieds arrière rapprochés, patin au sol en U ; assise fixe à 64 cm, hauteur totale 97 cm, largeur 54 cm — lot de 2"
fournisseur: "Temu 609090700937857"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar beige capitonné à clous, 64 cm

Nouveau produit N174 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n174.py`, structure reprise du N116 (dossier capitonné à clous, pied chromé réglable) pour la configuration, N170 pour le guide, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, îlot bleu nuit à moulures et plan en marbre blanc, crédence en marbre, parquet en chevrons de noyer. Le beige et le chrome ressortent sur le bleu.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/19`, trois-quarts sur blanc ;
- 2 : `galerie/18`, face sur blanc ;
- 3 : `galerie/23` recadrée (545,305,935,965), tabouret de droite en situation ;
- 4 : `galerie/23` recadrée (50,310,435,940), tabouret de gauche vu de dos (vrai dos) ;
- 5 : `galerie/05`, schéma coté en pouces, coloris gris (38,2 po = 97 cm, 25,2 po = 64 cm) ;
- 6 : `galerie/20`, capitonnage de près (macro).

**Cas particuliers :**
- **Vrai dos** : image 9 = dos, image 10 = gros plan du dos.
- **Piètement** : la fiche dit « en C » ; c'est une luge en tube carré avec un patin au sol en U, montrée telle quelle.
- **Cotes** du fournisseur en pouces, converties (97 et 64 cm).
- **Hauteur** : Un panneau, îlot (plan de 90 à 95 cm), avec la phrase « Assise fixe à 64 cm : pour un plan de 90 à 95 cm. » Script repris du N170 ; sol y = 1200 (bas du patin), assise y = 484, graines 680,800 et 680,1080 ; le patin en U, vu de côté, redessiné en barre plate de 2,5 cm.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1104 450 "v:97 cm:149:310:1010" "v:64 cm:500:765:870"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Prises des images 1 (petite encoche sous les trous) et 12 (point et clip) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 977,204,1027,255 et 1137,107,1201,175), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours beige clair, dossier à oreilles capitonné à boutons, rangée de clous argentés, assise à deux rangées de clous, dos lisse ;
- piètement luge en tube carré chromé, barre repose-pieds avant, patin au sol en U ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

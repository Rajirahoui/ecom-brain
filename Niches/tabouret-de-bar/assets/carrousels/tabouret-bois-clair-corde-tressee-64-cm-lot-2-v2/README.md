---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois massif clair : montants arrière, dossier et assise en corde de papier torsadée naturelle tressée en paillage, traverses basses et repose-pieds avant en bois, assise fixe à 64,5 cm, hauteur totale 89 cm — lot de 2 (à confirmer)"
fournisseur: "Temu 606264092376357"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois clair et corde tressée, 64,5 cm

Nouveau produit N144 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n144.py`, reprise du tabouret rustique noyer, même modèle) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19, mur de briques rouges, meubles bas bleu nuit, plan en chêne massif, robinet noir, dalles de pierre gris clair. Le bois clair et la corde ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1000 px) :
- 1 : `galerie/04`, deux clairs, face et trois-quarts (décor ignoré) ;
- 2 : `galerie/12` recadrée, un clair sans les encarts ;
- 3 : `galerie/01`, deux clairs de trois-quarts ;
- 5 : `galerie/05`, cotes (version noyer) : 89, 64,5, assise 43 x 39,5, repose-pieds 22, 44 x 42 ;
- 6 : `galerie/12` recadrée sur le dossier ; 7 : encart de `galerie/12` (assise tressée de près, sans le numéro).

**Cas particuliers :**
- **Fiche technique Temu incohérente** (« bambou, métal ») : photos et titre montrent du bois massif et de la corde.
- **Quantité** à confirmer : titre « Lot de tabourets de bar » sans nombre (fiche).
- **Prix** : 192,02 € chez le fournisseur, prix provisoire 479,9 € : élevé, à valider.
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds et des traverses.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64,5 cm : pour un plan de 90 à 95 cm. » Script repris du rustique noyer, `_travail/guide_hauteurs.py`. Sol y = 1156, assise y = 395, seuil 14, graines 627,700 et 627,1050.
- **Cotes :** 89 cm (hauteur totale) et 64,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1086 800 "v:89 cm:134:620:1010" "v:64,5 cm:396:790:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Bouteilles d'alcool** des photos du fournisseur : jamais reprises. **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (marques sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 74,154,120,201 et 62,100,126,165, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- bois massif clair (pin naturel), montants arrière qui encadrent le dossier ;
- dossier et assise en corde torsadée naturelle tressée en paillage ;
- traverses basses et repose-pieds avant en bois ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

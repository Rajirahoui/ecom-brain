---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque d'une pièce en plastique transparent, quatre pieds fins noirs, repose-pieds carré à 16,7 cm, assise fixe à 65 cm, hauteur totale 101,6 cm — lot de 4"
fournisseur: "Temu 603493268056914"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar transparent, pieds noirs, 65 cm

Nouveau produit N126 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n124_n125.py`, à partir de celle du N54) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25, sol en damier crème et beige, comptoir en enduit blanc cassé chaud, étagères en bois foncé avec céramiques, lumière chaude. La coque claire et le noir ressortent.
- Pichet en céramique blanche avec des herbes de la pampa séchées, planche ronde en noyer vide.

**Références** :
- 1 : `detail/02`, trois-quarts sur fond blanc ;
- 2 : `detail/06`, de face ;
- 3 : `detail/05`, de profil ;
- 5 : `galerie/13`, schéma coté (version dorée) : 101,6 cm, 65 cm ;
- 6 : `detail/08`, coque de près (macro).

**Cas particuliers :**
- **Même dessin** que le N54 (`../tabouret-coque-transparente-pieds-dores-65-cm-lot-4-v2/`, autre vendeur) ; même fabricant décliné en trois fiches (pieds chromés, dorés, noirs).
- **Matière de la coque** : « plastique transparent » sur la fiche, rien de plus.
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N54, `_travail/guide_hauteurs.py` (le contour de la coque transparente ferme la silhouette). Sol y = 1196, assise y = 450, seuil 14.
- **Cotes :** 101,6 cm (hauteur totale) et 65 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 740 "v:101,6 cm:172:480:1010" "v:65 cm:510:710:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (trois trous, marque en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 968,239,1014,282, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en plastique transparent incolore, dossier incliné au bord roulé ;
- quatre pieds fins noirs, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

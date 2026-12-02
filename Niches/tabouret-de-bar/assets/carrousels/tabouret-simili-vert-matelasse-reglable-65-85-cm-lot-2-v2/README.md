---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable : coque enveloppante en similicuir vert aspect vieilli, dossier matelassé de surpiqûres, bord à passepoil surpiqué de fil clair, vérin et colonne noirs avec levier, anneau repose-pieds noir, socle rond noir, assise de 65 à 85,5 cm, hauteur totale 93,1 à 114,1 cm — lot de 2"
fournisseur: "Temu 603647081591829"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar réglable en similicuir vert, 65 à 85,5 cm

Nouveau produit N150 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n150.py`, structure reprise du simili marron vintage réglable, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D22, îlot arrondi en enduit beige à la chaux, trois suspensions en rotin, grands carreaux beiges. Le vert ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (2000 px ramenées à 1000) :
- 1 : `galerie/03`, deux de trois-quarts sur fond blanc ;
- 2 : `galerie/02`, deux de face ;
- 3 : `detail/03` recadrée, un de trois-quarts (cotes ignorées) ;
- 5 : `galerie/04`, cotes : 93,1 à 114,1, 48,1 x 42,9 ;
- 6 : `detail/04` recadrée, assise et passepoil surpiqué (macro).

**Cas particuliers :**
- **Pas de vue de dos** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du pied.
- **Rotation** annoncée par le fournisseur : jamais reprise.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise 65 cm) et Table haute (plan d'environ 105 cm, assise 75 à 80 cm), phrase « Ce tabouret se règle de 65 à 85,5 cm : il convient aux deux. » Script repris du simili marron vintage, constantes RE-MESURÉES sur `_travail/06-profil-brut.png` (en tête de `_travail/guide_hauteurs.py`) : échelle sur le socle de 41 cm (fiche ; 45,5 cm donnerait une assise de 88 cm, hors plage), assise y = 345, sol y = 1185, colonne raccourcie au-dessus du repose-pieds (supposé fixe sur le fourreau).
- **Cotes :** 93,1 à 114,1 cm (hauteur totale) et 65 à 85,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1075 640 "v:93,1 à 114,1 cm:167:640:1010" "v:65 à 85,5 cm:425:640:880"`.
- **Avis** : carte sur l'image 12, avis n° 4 de l'annonce (Isabelle P., 02-06-2026, 5 étoiles, coloris Vert, en français) : « Bonne qualité, couleur conforme aux photos, facile à monter ». Mots inchangés, coupés en trois lignes pour que la carte tienne entre les deux tabourets (`_travail/carte_avis.py`, y = 540). Avis n° 1 (vendeur, livraison) et n° 3 (plateforme) écartés.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 63,313,108,357 et 220,277,268,326, puis un flou de 1,4 (image 1) et de 1,2 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque enveloppante en similicuir vert vieilli, dossier matelassé de surpiqûres, passepoil surpiqué de fil clair ;
- vérin et colonne noirs avec levier, anneau repose-pieds noir, socle rond noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

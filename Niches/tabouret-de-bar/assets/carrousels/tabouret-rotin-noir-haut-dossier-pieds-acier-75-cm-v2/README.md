---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar : coque d'une pièce en rotin noir à haut dossier (barreaux verticaux, deux bandes de ligature, bord enroulé), quatre pieds fins en acier noir évasés, repose-pieds en barres fines, assise fixe à 75 cm, hauteur totale 109 cm — à l'unité"
fournisseur: "Temu 608979031848023"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en rotin noir à haut dossier, pieds en acier noir, 75 cm

Nouveau produit N148 : la fiche existait dans le vault, pas sur la boutique. Même annonce que le N147 (rotin naturel). Configuration : `_travail/config.json` (`scratchpad/cfg_n147_148.py noir`, structure reprise du rotin naturel coque basse, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D12, cuisine blanche sans poignées, grands meubles en chêne, îlot en chêne clair à plan blanc, trois globes plissés. Le rotin noir ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1600 px ramenées à 1000) : 1 : `galerie/04` ; 2 : `galerie/03` ; 3 : `galerie/07` (profil) ; 4 : `galerie/08` (trois-quarts arrière) ; 5 : `galerie/05` (cotes) ; 6 : `galerie/09` (rotin de près). Cotes : 109, 75, assise 44 x 42, 44 x 55 au sol.

**Cas particuliers :**
- **Autre modèle** que le rotin naturel coque basse (91 cm) : ici haut dossier, 109 cm.
- **Vraie vue de dos** (trois-quarts arrière du fournisseur) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Script repris du rotin naturel coque basse, `_travail/guide_hauteurs.py`. Sol y = 1232, assise y = 400, seuil 14, graines 640,650, 640,880, 640,1100, 560,1150, 720,1150 et 640,1200.
- **Cotes :** 109 cm (hauteur totale) et 75 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1103 760 "v:109 cm:184:535:1010" "v:75 cm:478:700:880"`.
- **Quantité** : à l'unité d'après le titre et le texte, mais plusieurs photos montrent deux tabourets (à confirmer, fiche).
- **Prix** provisoire élevé pour un tabouret seul (409,9 €), à valider.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 21,230,77,286 et 27,270,74,320 (plaque source rognée à 109,384,165,444 : son liseré sombre se voyait sur le mur blanc), puis un flou de 1,0 (images 1 et 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en rotin noir, haut dossier à barreaux verticaux et deux bandes de ligature, bord enroulé ;
- quatre pieds fins en acier noir évasés, repose-pieds en barres fines ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque moulée d'une pièce en forme de bol, jaune moutarde mat, ajourée de petits trous ronds, quatre pieds fins en métal noir, barres repose-pieds noires, assise fixe à 75 cm, hauteur totale 98 cm — lot de 2"
fournisseur: "Temu 608825218275254"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar moutarde, coque ajourée, 75 cm

Nouveau produit N130 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n130.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11, îlot blanc mat minimal à plan blanc fin, mur blanc, meubles bas blancs sans poignées, parquet de chêne clair, lumière latérale nette. Le moutarde et le noir ressortent.
- Pichet en céramique blanche avec des branches d'eucalyptus, planche ronde en noyer vide.

**Références** (1600 px ramenées à 1000) :
- 1 : `galerie/01`, trois-quarts sur fond blanc ;
- 2 : `detail/04`, de face ;
- 3 : `detail/05`, de profil ;
- 4 : `detail/07`, vraie vue de dos ;
- 5 : `detail/02` recadrée, cotes : 98, 75, 50 x 50 (silhouette humaine retirée) ;
- 6 : `detail/10`, ajours de près (macro).

**Cas particuliers :**
- **Matière de la coque** non précisée sur l'annonce : le prompt dit « moulded shell », la fiche n'écrit rien sur la matière.
- **Vraie vue de dos** (d'après `detail/07`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Script repris du N113, `_travail/guide_hauteurs.py`. Sol y = 1181, assise y = 321, seuil 14, graines 627,627 et 627,1019 (les trous de la coque, fermés, restent dans la silhouette).
- **Cotes :** 98 cm (hauteur totale) et 75 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1058 780 "v:98 cm:170:720:1010" "v:75 cm:378:720:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Prix** : 325,39 € les deux chez le fournisseur, prix provisoire 799,9 € : très élevé, à valider.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (point entre les trous, encoches sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 44,151,110,211 et 61,110,125,175, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en forme de bol, moutarde mat, ajourée de petits trous ronds réguliers, petit dossier arrondi ;
- quatre pieds fins en métal noir légèrement évasés, barres repose-pieds noires ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

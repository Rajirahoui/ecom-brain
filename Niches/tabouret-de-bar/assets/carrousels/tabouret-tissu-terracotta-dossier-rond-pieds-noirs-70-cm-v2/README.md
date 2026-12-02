---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu texturé terracotta, assise ronde épaisse, dossier bandeau arrondi, quatre pieds fins en métal noir, anneau repose-pieds noir, assise fixe à 70 cm, hauteur totale 95 cm — lot de 2"
fournisseur: "Temu 609223844942966"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu terracotta, dossier rond, 70 cm

Nouveau produit N120 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n120.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D1, meubles bas vert sauge, crédence en zellige blanc, étagère en chêne, îlot sauge à plan en chêne épais, parquet de chêne clair. Le terracotta et le noir ressortent.
- Pichet en céramique crème avec des branches d'olivier, planche ronde en noyer vide.

**Références** (photos de 1500 px ramenées à 1000) :
- 1 : `detail/01`, deux tabourets sur fond blanc ;
- 2 : `detail/04`, trois-quarts ;
- 3 : `detail/03`, de face ;
- 4 : `detail/09`, trois-quarts arrière (vrai dos) ;
- 6 : `detail/05`, assise et dossier de près ;
- 7 : `detail/07`, tissu de près (macro).

**Cas particuliers :**
- **Vendeur** : enseigne française de meubles en ligne ; son nom et le nom du modèle jamais cités. Prix fournisseur élevé : à valider (voir la fiche).
- **Pas de schéma coté** : cotes du texte (70 cm d'assise, 95 cm au total).
- **Vraie vue de dos** (d'après `detail/09`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 70 cm : pour un plan de 95 à 100 cm. » Script repris du N112, `_travail/guide_hauteurs.py`. Sol y = 1150, assise y = 364, seuil 14, graines entre les pieds au-dessus et au-dessous de l'anneau.
- **Cotes :** 95 cm (hauteur totale) et 70 cm (assise). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1059 740 "v:95 cm:158:700:1010" "v:70 cm:400:720:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.

**Moteur :** Codex compte 2 le 02-12 (compte 1 limité jusqu'à 5 h 14), synchro git en pause pendant la génération, environ 6 min pour les 11 images.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1087,261,1135,308 et 1175,206,1224,258, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- tissu texturé terracotta, assise ronde épaisse, dossier bandeau arrondi porté par les pieds arrière ;
- quatre pieds fins en métal noir, anneau repose-pieds rond ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

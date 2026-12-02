---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise ronde épaisse en tissu jaune moutarde, quatre pieds fins cuivrés, anneau repose-pieds cuivré, assise fixe à 75 cm — à l'unité"
fournisseur: "Temu 608921318186934"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar moutarde rond, pieds cuivrés, 75 cm

Nouveau produit N127 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n127.py`, reprise du N96, rond sans dossier) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D15, meubles taupe, vitrine éclairée, îlot gris à plan en pierre épais, parquet de chêne. Le moutarde et le cuivre ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/01`, de face sur fond blanc ;
- 2 : `galerie/03`, deux tabourets devant un îlot (décor ignoré) ;
- 3 : `galerie/02`, assise de près ;
- 6 : `galerie/02` (macro).

**Cas particuliers :**
- **Couleur** : le titre Temu dit « jaune citron », la variante et les photos sont moutarde. On suit les photos.
- **Trois photos seulement**, ni hauteur totale ni cote de l'anneau : l'image 3 ne porte que « 75 cm ». `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1050 680 "v:75 cm:150:660:880"`.
- **Pas de dos** (tabouret sans dossier) : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, comme les autres 75 cm) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » La fiche dit « 95 à 105 cm » : non modifiée. Script `_travail/guide_hauteurs.py`. Sol y = 1106, assise y = 140, seuil 14, graines entre les pieds au-dessus et au-dessous de l'anneau.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Prix** : 180,65 € chez le fournisseur pour un tabouret seul, prix provisoire 449,9 € : à valider.
- **Gamme de tissu** du fournisseur : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1098,201,1159,263 et 1073,173,1115,219, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 8, 9 et 11 réduites, image 6 gardée à 78 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde épaisse en tissu moutarde à poil ras, posée sur un fin cercle cuivré ;
- quatre pieds fins cuivrés, légèrement évasés, anneau repose-pieds rond, patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

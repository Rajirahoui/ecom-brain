---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois massif clair, dossier en cannage dans un cadre en bois, coussin en lin beige, quatre traverses basses, assise fixe à 67 cm, hauteur totale 98 cm — lot de 2"
fournisseur: "Temu 609782190720262"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois clair, dossier cannage, lin beige, 67 cm

Nouveau produit N111 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n111.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, îlot bleu nuit à plan en marbre blanc, meubles blancs, parquet en noyer posé en chevrons. Le bois miel et le lin beige ressortent.
- Pichet en céramique blanche avec des branches d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, deux tabourets devant un îlot (décor ignoré) ;
- 2 : `galerie/04`, de face sur fond blanc ;
- 3 : `galerie/05`, trois-quarts arrière sur fond blanc ;
- 4 : `galerie/06`, vrai dos ;
- 5 : `galerie/07`, cotes : 67 cm, 98 cm, dossier 31,5, largeur 50, assise 41 x 44, traverses à 22 (schéma sur une version grise) ;
- 6 : `galerie/08`, cannage de près (macro).

**Cas particuliers :**
- **Traverses** : la fiche dit « en H », les photos montrent quatre traverses en cadre à la même hauteur. Le carrousel suit les photos ; la fiche est à corriger (noté dans `a_valider`).
- **Vraie vue de dos** (d'après `galerie/06`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 67 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N109 (cannage, 66 cm), passé à 67 cm, `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous de la traverse. Sol y = 1198, assise y = 380, seuil 10.
- **Cotes :** 98 cm (hauteur totale) et 67 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1062 785 "v:98 cm:150:665:1010" "v:67 cm:439:785:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 02-12, tout au premier essai, environ 2 à 4 min par image (3 en parallèle).

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 331,200,380,249, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (même défaut) : même greffe, boîte 46,181,102,236, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- bois massif clair couleur miel, dossier rectangulaire à panneau de cannage entre les deux pieds arrière ;
- coussin carré en lin beige sur une ceinture en bois ;
- quatre pieds droits de section carrée, quatre traverses basses en cadre ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

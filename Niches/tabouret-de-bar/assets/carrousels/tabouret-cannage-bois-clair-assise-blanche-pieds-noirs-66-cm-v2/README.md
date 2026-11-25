---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à dossier en contreplaqué de bois clair et cannage, assise en bois clair garnie d'un coussin en similicuir blanc, pieds fins en métal noir, repose-pieds en tube noir, assise fixe à 66 cm, hauteur totale 95,5 cm — lot de 2"
fournisseur: "Temu 605913649933470"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar à dossier cannage, bois clair, assise blanche, 66 cm

Nouveau produit N109 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n109.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6, cuisine en bois foncé, îlot à plan cascade en bois foncé, suspensions blanches à tête en bois. Le chêne clair, le blanc et le noir ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/06`, deux blancs devant un îlot ;
- 2 : `galerie/07`, deux blancs ;
- 3 : `galerie/01`, schéma de face et de profil, version noire (forme seulement) ;
- 4 : `galerie/03` recadrée, dos du dossier et son cadre en tube noir ;
- 5 : `galerie/01`, cotes : 66 cm, 95,5 cm, dossier 39 x 32, assise 42, profondeur 50,5, repose-pieds à 21,5 ;
- 6 : `galerie/06` recadrée, dossier cannage de près (macro).

**Cas particuliers :**
- **Cannage** : matière exacte non précisée par le fournisseur.
- **Seul le blanc** est en vente : les photos du noir n'ont servi qu'à la forme.
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N84 (garniture claire), `_travail/guide_hauteurs.py`. Graines entre les pieds, entre les deux traverses (à hauteurs différentes sur le profil) et sous elles. Sol y = 1188, assise y = 336, seuil 10.
- **Cotes :** 95,5 cm (hauteur totale) et 66 cm (assise), du fournisseur.
- **Avis** : carte sur l'image 12. Le seul avis de l'annonce (Catherine Robert, 31-05-2026, 5 étoiles, en français) porte sur le coloris NOIR, même modèle. Texte entier, mots inchangés, fautes comprises : « Très bon rapport qualité prix. Les chaises sembles solides. Elles sont bien finies, structure bois lamelles et pieds en acier avec réglages fin pour la stabilité. Conformes aux photos de présentation. Ravie de mon achat ». Carte sur sept lignes, en haut, au-dessus des dossiers sans les toucher.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint le 25-11 à 23 h 17), tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1087,249,1138,299, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (point central, marques sur les côtés et en bas) : même greffe, boîte 1132,312,1178,358, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`. Carte : `_travail/carte_avis.py`, y = 6.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier en bois clair aux angles arrondis avec panneau de cannage, tenu par un tube noir qui monte derrière l'assise ;
- assise en bois clair, coussin en similicuir blanc ;
- quatre pieds fins en métal noir, traverses basses en tube noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-blanc-cannage-pieds-metal-noir-66-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417694056773`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

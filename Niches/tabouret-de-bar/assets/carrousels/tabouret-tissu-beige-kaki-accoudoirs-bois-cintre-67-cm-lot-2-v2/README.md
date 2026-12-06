---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu beige kaki : dossier enveloppant surpiqué de côtes verticales (28 cm), dos lisse, deux accoudoirs plats en bois teinte noyer sur montants obliques, assise carrée rembourrée (44 x 42 cm), quatre pieds en bois cintré, anneau repose-pieds noir à 22 cm, assise fixe à 67 cm, hauteur totale 94 cm — lot de 2"
fournisseur: "Temu 606673473255322"
created: 2026-12-04
statut: sur la fiche en brouillon (2026-12-04), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu beige kaki à accoudoirs en bois, 67 cm

Nouveau produit N164 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 6a26f558…/cfg_n164.py`, structure reprise du tabouret design cannage et lin, bois cintré et anneau, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D15, meubles taupe à poignées noires, vitrine éclairée de bocaux et de verres, îlot gris à épais plan en pierre, parquet de chêne clair. Le beige et le noyer ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (2000 px ramenées à 1000) :
- 1 : `galerie/03`, de face sur fond blanc ;
- 2 : `galerie/10` recadrée, de trois-quarts dans une scène (décor ignoré) ;
- 3 : `galerie/08` recadrée, la vignette de profil ;
- 4 : `galerie/08` recadrée, la vignette de dos (dos lisse en tissu) ;
- 5 : `galerie/04`, cotes : 94, 84 (accoudoirs), 67, 52 x 52, 44 x 42, 28, 22 ;
- 6 : `galerie/02` recadrée, l'accoudoir et le dossier de près (macro).

**Cas particuliers :**
- **Tissu** « chenille » selon le fournisseur : la fiche dit tissu.
- **Pivot** annoncé (« 360°-Drehung ») : jamais montré ni décrit (règle de Raji).
- **Gris, vert et marron** de la même annonce : non repris (une seule photo par couleur).
- **Vraie vue de dos** (vignette du fournisseur) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 67 cm : pour un plan de 95 à 100 cm. » `_travail/guide_hauteurs.py ../_polices _travail/06-profil-brut.png 05-guide-hauteur.png 1194 385 "630,700;630,1050;630,1150" 10`. Le sous-titre et l'écart du modèle copié (« le fabricant conseille 20 à 25 cm ») ramenés à « Comptez 25 à 30 cm ».
- **Cotes :** 94 cm (hauteur totale) et 67 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1102 440 "v:94 cm:139:500:1010" "v:67 cm:438:745:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 04-12 au matin (11 images du premier coup), synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (allemandes : griffes en haut et en bas, point entre les trous) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,165,444 ; boîtes 332,215,377,259 et 40,116,80,157), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier enveloppant en tissu beige kaki, côtes verticales devant, dos lisse ;
- accoudoirs plats en noyer sur montants obliques vissés au côté de l'assise ;
- assise carrée rembourrée, quatre pieds en bois cintré, anneau repose-pieds noir bas ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-12-04)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`) : `tabouret-de-bar-beige-accoudoirs-bois-cintre-67-cm-lot-de-2`, 12 images, `gid://shopify/Product/16441801802053`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.

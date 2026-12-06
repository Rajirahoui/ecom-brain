---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar années 50 noir : dossier rembourré (42 x 32 cm) sur un dos en bois teinte noyer cintré et deux montants noirs, coussin rond épais (45 cm), quatre pieds fuselés teinte noyer à embouts dorés, repose-pieds carré noir, assise fixe à 66 cm, hauteur totale 97 cm — lot de 4"
fournisseur: "Temu 606220270282531"
created: 2026-12-02
statut: sur la fiche en brouillon (2026-12-04), fait sur le PC
---

# Carrousel v2 — Tabouret de bar années 50 noir, 66 cm, lot de 4

Nouveau produit N162 : la fiche existait dans le vault, pas sur la boutique. **Même modèle que N101** (`tabouret-annees-50-simili-noir-noyer-embouts-dores-66-cm`, annonce Temu 605807953473466, lot de 2), vendu ici en lot de 4 sur une autre annonce (vert N161, noir N162, blanc N163). Configuration, références et guide repris de N101 (`scratchpad 71e5c329…/cfg_n161_163.py noir`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D23, cuisine chaulée sous des poutres sombres, îlot blanc à plan en bois, deux suspensions en fibre tressée, tomettes en terre cuite. Le noir, le noyer et le doré ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde vide.

**Cas particuliers :**
- **Matière** de l'assise non précisée sur cette annonce : jamais nommée dans les textes alternatifs.
- **Pivot** annoncé par le fournisseur : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** (reprise de N101) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » `_travail/guide_hauteurs.py ../_polices _travail/06-profil-brut.png 05-guide-hauteur.png` : Sol y = 1189, assise y = 369, graines 669,711 et 669,1000, seuil 14.
- **Cotes :** 97 cm (hauteur totale) et 66 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1064 585 "v:97 cm:146:620:1010" "v:66 cm:435:620:880"`.
- **Avis** : aucun avis en français sur cette annonce (un en polonais, un sans texte). L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1 (quota revenu), le 04-12 au matin, synchro git en pause pendant la génération (`gen2.sh`).

**Retouches :**
- Prises des images 1 et 12 : françaises d'origine (broche en haut), rien retouché.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur et au carrousel N101 :
- dossier rembourré noir sur un dos en bois teinte noyer cintré, deux montants plats noirs ;
- coussin rond épais à passepoil, petit cadre en bois sous l'assise ;
- quatre pieds fuselés teinte noyer à embouts dorés, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-12-04)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`) : `tabouret-de-bar-noir-bois-embouts-dores-66-cm-lot-de-4`, 12 images, `gid://shopify/Product/16441800687941`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche. Envois coupés plusieurs fois (ReadTimeout Google Storage), relancés après contrôle `productByHandle` = None : aucun doublon.

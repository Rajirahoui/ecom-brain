---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar années 50 vert : dossier rembourré (42 x 32 cm) sur un dos en bois teinte noyer cintré et deux montants noirs, coussin rond épais (45 cm), quatre pieds fuselés teinte noyer à embouts dorés, repose-pieds carré noir, assise fixe à 66 cm, hauteur totale 97 cm — lot de 4"
fournisseur: "Temu 606220270282531"
created: 2026-12-02
statut: sur la fiche en brouillon (2026-12-04), fait sur le PC
---

# Carrousel v2 — Tabouret de bar années 50 vert, 66 cm, lot de 4

Nouveau produit N161 : la fiche existait dans le vault, pas sur la boutique. **Même modèle que N102** (`tabouret-annees-50-simili-vert-noyer-embouts-dores-66-cm`, annonce Temu 605807953473466, lot de 2), vendu ici en lot de 4 sur une autre annonce (vert N161, noir N162, blanc N163). Configuration, références et guide repris de N102 (`scratchpad 71e5c329…/cfg_n161_163.py vert`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11, îlot blanc minimaliste à plan blanc, mur blanc, parquet de chêne clair, lumière latérale franche. Le vert, le noyer et le doré ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde vide.

**Cas particuliers :**
- **Matière** de l'assise non précisée sur cette annonce : jamais nommée dans les textes alternatifs.
- **Pivot** annoncé par le fournisseur : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** (reprise de N102) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » `_travail/guide_hauteurs.py ../_polices _travail/06-profil-brut.png 05-guide-hauteur.png` : Sol y = 1186, assise y = 361, graines 627,731 et 627,1003, seuil 14.
- **Cotes :** 97 cm (hauteur totale) et 66 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1077 420 "v:97 cm:174:590:1010" "v:66 cm:451:715:880"`.
- **Avis** : aucun avis en français sur cette annonce (un en polonais, un sans texte). L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1 (quota revenu), le 04-12 au matin, synchro git en pause pendant la génération (`gen2.sh`).

**Retouches :**
- Prise du fond de l'image 12 (allemande : griffes en haut et en bas) : plaque française greffée (`../_outils/prise_greffe.py`, plaque source 109,384,165,444, boîte 690,50,742,99), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Prise de l'image 1 : française d'origine.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur et au carrousel N102 :
- dossier rembourré vert sur un dos en bois teinte noyer cintré, deux montants plats noirs ;
- coussin rond épais à passepoil, petit cadre en bois sous l'assise ;
- quatre pieds fuselés teinte noyer à embouts dorés, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-12-04)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`) : `tabouret-de-bar-vert-bois-embouts-dores-66-cm-lot-de-4`, 12 images, `gid://shopify/Product/16441798197573`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche. Envois coupés plusieurs fois (ReadTimeout Google Storage), relancés après contrôle `productByHandle` = None : aucun doublon.

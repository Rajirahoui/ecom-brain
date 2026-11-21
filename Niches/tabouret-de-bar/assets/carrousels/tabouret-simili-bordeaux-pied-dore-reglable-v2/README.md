---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable en simili cuir bordeaux, dossier enveloppant à oreilles, pied, repose-pieds et socle dorés — lot de 2"
fournisseur: "Temu 609305449307373"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar simili bordeaux, pied doré, réglable

Brouillon B6 de `../_production-v2.md`. Prompts : `_travail/ecrire_prompts.py`.

⛔ **Pivot :** la fiche Temu annonce une rotation à 360°. Elle n'est ni montrée ni écrite, conformément à la règle de Raji.

**Décor :** D1 « Cuisine sauge ».
- Îlot sauge, plan en chêne à 92 cm.
- Bol blanc vide, carafe d'eau.
- Appareil à 25° à droite.

**Références** (photos du fournisseur, recadrées sans textes ni main ; aucun avis) :
- 1 : `galerie/06`, tabouret seul ;
- 2 : `galerie/03`, deux tabourets ;
- 3 : `galerie/08`, pied, manette et socle ;
- 6 : `galerie/07`, dossier et assise de près.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : vérin, repose-pieds et socle.
- **Réglable, mais le fournisseur ne donne pas la plage d'assise**, seulement la hauteur totale (85 à 110 cm) et la profondeur d'assise (43 cm). Le guide a donc deux panneaux : îlot d'environ 90 cm et table haute d'environ 105 cm.
  - La phrase du bas cite la donnée du fournisseur : « Hauteur totale réglable de 85 à 110 cm ».
  - La silhouette est mise à l'échelle sur la profondeur d'assise. Détail en tête de `_travail/guide_hauteurs.py`.
- **Cotes :** 49,7 cm (dossier), 45 cm (socle) et « 85 à 110 cm » (hauteur totale), toutes du fournisseur. Pas de « Ø ».
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (marques sur les côtés et en bas) : remplacée par la plaque française du n° 64 (`--teinte`). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : floue, deux trous, sans marque allemande. Laissée.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- simili cuir bordeaux ;
- dossier enveloppant à oreilles, ouvert sur les côtés ;
- assise épaisse ;
- vérin doré et manette ;
- anneau repose-pieds et socle doré.

## Sur la fiche Shopify (2026-11-22)

- 12 images sur `tabouret-de-bar-simili-bordeaux-pied-dore-reglable-lot-de-2` (`gid://shopify/Product/16374013264197`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.

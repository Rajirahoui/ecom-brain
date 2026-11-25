---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à dossier en cannage synthétique encadré de bois cintré teinte noyer, assise en similicuir noir, quatre pieds en bois courbé teinte noyer, anneau repose-pieds en métal noir, assise fixe à 65 cm, hauteur totale 90 cm — lot de 2"
fournisseur: "Temu 609752125918518"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar noir à dossier cannage, 65 cm

Nouveau produit N104 : la fiche existait dans le vault, pas sur la boutique. Même dessin que le N98 (cannage et lin), autre annonce, assise en similicuir noir. Configuration : `_travail/config.json` (`scratchpad/cfg_n104.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25, sol en damier crème et beige, comptoir en enduit blanc cassé, étagères en bois foncé. Le noir, le noyer et le cannage ressortent.
- Pichet en céramique crème avec de l'eucalyptus séché, bol rond en bois foncé vide.

**Références** :
- 1 : `galerie/19`, trois-quarts sur fond blanc ;
- 2 : `galerie/12`, de face ;
- 3 : `galerie/14`, deux noirs devant un îlot (décor ignoré) ;
- 4 : `detail/04`, vue de dos du même modèle en beige (forme seulement) ;
- 5 : `galerie/15`, cotes : 65 cm, 90 cm, dossier 42 x 35, assise 40-41, 42 au sol ;
- 6 : `galerie/16`, dos du dossier et assise noire de près (macro).

**Cas particuliers :**
- **Cannage synthétique** : la fiche dit cannage synthétique.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** (photo du beige, forme seulement) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N85 (garniture foncée, pieds bois, anneau), `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous de l'anneau. Sol y = 1172, assise y = 342, seuil 14.
- **Cotes :** 90 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le soir du 25-11, tout au premier essai (environ 2 minutes par image).

**Retouches :**
- Prise de l'image 1 (point central, broche en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 142,490,192,547, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française (broche de terre en haut, deux trous), rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier horizontal arrondi, cannage couleur miel dans un cadre en bois cintré noyer foncé, deux montants plats noirs coudés sous l'assise ;
- coussin épais en similicuir noir ;
- quatre pieds en bois courbé noyer, anneau repose-pieds noir vissé, patins ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-noir-dossier-cannage-bois-noyer-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417633108293`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier en bois massif teinte noyer, assise rembourrée crème aspect lin, pieds galbés, anneau repose-pieds en bois, assise fixe à 74 cm — lot de 2"
fournisseur: "Temu 606749474023879"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois teinte noyer, assise crème, 74 cm

Nouveau produit N87 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D1, îlot vert sauge à plan épais en chêne, meubles sauge à boutons laiton, crédence en zellige blanc, étagère en chêne. Le crème et le noyer ressortent.
- Pichet en céramique crème avec des brins d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/02`, deux tabourets sur fond blanc ;
- 2 : `galerie/02` recadrée, un tabouret ;
- 3 : `galerie/01`, deux tabourets dans une cuisine, vus d'en haut (décor ignoré) ;
- 5 : `galerie/03`, cotes (textes allemands ignorés) : 74 cm, assise 46 x 43, repose-pieds à 25,5 cm, plan 101 à 110 cm ;
- 6 : `galerie/02` recadrée, assise de près (macro).
- Seulement 5 photos chez le fournisseur.

**Cas particuliers :**
- **Revêtement** non précisé par le fournisseur (« sièges rembourrés ») : la fiche dit « tissu crème aspect lin ».
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan des pieds et de l'anneau.
- **Hauteur fixe** : un panneau « Bar » (plan de 100 à 110 cm, fiche) avec la phrase « Assise fixe à 74 cm : pour un bar de 100 à 110 cm. »
  - Script repris du N82 (`_travail/guide_hauteurs.py`). Assise crème sur fond blanc : seuil 10.
  - Graines entre les pieds, au-dessus et au-dessous de l'anneau. Sol y = 1152, assise y = 125.
- **Cotes :** une seule, « 74 cm » (hauteur d'assise), du fournisseur. L'assise est vue en biais : une cote de largeur tomberait de travers.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 2, 4, 8 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1140,144,1209,214. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise allemande à clips) : même greffe, boîte 1142,104,1197,162, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise crème aux coins arrondis, légèrement creusée, tissu aspect lin ;
- quatre pieds en bois teinte noyer, évasés et galbés vers le bas ;
- anneau repose-pieds en bois cintré, vissé (têtes de vis noires), patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bois-sans-dossier-assise-creme-74-cm-lot-de-2`, 12 images, `gid://shopify/Product/16415209783621`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

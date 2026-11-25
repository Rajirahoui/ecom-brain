---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en cuir marron, cadre en bois brun noyer, dossier arrondi à barreaux tournés, accoudoirs à volutes, assise ronde cloutée, assise fixe à 65 cm"
fournisseur: "Temu 609430003360863"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en cuir marron, cadre en bois à barreaux, 65 cm

Nouveau produit N60 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D17, îlot en terrazzo clair, murs et meubles blancs. Le bois brun et le cuir ressortent.
- Vase en céramique blanche avec branches d'olivier, pile de deux assiettes crème.

**Références** :
- 1 : `galerie/06`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, de face dans une cuisine (décor ignoré) ;
- 3 : `detail/03`, presque de côté ;
- 4 : `detail/04`, vraie vue de dos (trois-quarts arrière) ;
- 5 : `galerie/05`, cotes en pouces : 37,8 = 96 cm, 26 = 66 cm, 20,4 x 21,7 = 52 x 55 cm, Ø 16,5 = 42 cm. La fiche retient 65 cm.
- 6 : `galerie/06` recadrée, cuir et clous (macro).
- Les photos du coloris noir (`galerie/02`, `07` à `11`) ne sont pas jointes.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos. Comme sur `detail/04`, les barreaux descendent jusqu'au cercle de l'assise et finissent par de petits pieds carrés.
- **Pivot** éventuel du fournisseur : jamais montré ni décrit (règle de Raji).
- **« Cuir »** : annoncé « cuir de vache » par le fournisseur, à confirmer avant la mise en ligne (voir la fiche, `a_valider`).
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche), avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N57 (`_travail/guide_hauteurs.py`) ; sa phrase du bas, codée en dur, a été corrigée.
  - Graines entre les barreaux, entre les pieds et dans l'anneau repose-pieds.
- **Cotes :** 96 cm (hauteur totale) et 65 cm (assise), toutes deux du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite). Tout est passé au premier essai, sauf les images 1 et 2 : leur 1er essai a été refusé pour quota.

**Retouches :**
- Prise de l'image 1 (point au centre et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1097,70,1184,154. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (terre en crochet, point au centre) : même greffe, boîte 1141,80,1206,147, puis un flou de 0,6. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- bois brun noyer satiné, assise ronde en cuir marron bordée de clous dorés ;
- dossier arrondi à barreaux tournés, haut garni de cuir clouté, accoudoirs à volutes ;
- pieds tournés avec bloc sculpté en haut, anneau repose-pieds ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-cuir-marron-cadre-bois-65-cm`, 12 images, `gid://shopify/Product/16412238905669`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

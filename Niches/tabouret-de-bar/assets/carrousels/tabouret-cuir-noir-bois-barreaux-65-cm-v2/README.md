---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar classique en bois teinté brun noyer, assise ronde en cuir noir bordée de clous, dossier arrondi à barreaux tournés garni de cuir, accoudoirs à volutes, pieds tournés, anneau repose-pieds en bois, assise fixe à 65 cm — vendu à l'unité"
fournisseur: "Temu 609855205129271"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en cuir noir et bois à barreaux, 65 cm

Nouveau produit N93 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le N60 (cuir marron), autre annonce : configuration reprise du N60, cuir passé en noir (`_travail/config.json`, `scratchpad/cfg_n93.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11, îlot blanc minimal à plan blanc, mur blanc, parquet en chêne clair. Le cuir noir et le bois brun ressortent.
- Pichet en céramique blanche avec des brins d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/08`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, de face dans une cuisine (décor ignoré) ;
- 3 : `galerie/09`, de côté ;
- 4 : `galerie/10`, de dos ;
- 5 : `galerie/12`, cotes en pouces converties : 96 cm, assise 66 (la variante dit 65), 52 x 55, Ø 42 ;
- 6 : `galerie/08` recadrée, cuir et clous de près (macro).

**Cas particuliers :**
- **Cuir** : « cuir véritable » annoncé, à confirmer sur échantillon avant la mise en ligne (voir la fiche, `a_valider`).
- **Bois** : le texte du fournisseur parle d'un bois « blanc ivoire » ; toutes les photos montrent un brun noyer : on suit les photos.
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N60 (`_travail/guide_hauteurs.py`).
  - Graines entre les barreaux, entre les pieds et sous l'anneau. Sol y = 1191, assise y = 380.
- **Cotes :** 96 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (petites marques sur les côtés et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 44,112,99,168, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- bois teinté brun noyer, assise ronde en cuir noir bordée de clous ;
- dossier arrondi à barreaux tournés, haut garni de cuir noir et cloué, accoudoirs à volutes ;
- quatre pieds tournés cannelés, anneau repose-pieds en bois ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-noir-et-bois-assise-cuir-65-cm`, 12 images, `gid://shopify/Product/16415863144773`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.

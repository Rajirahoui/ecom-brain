# Socle unique de fiche produit (arbre-a-chat) — design

**Date :** 2026-08-31
**Niche :** arbre-a-chat · boutique `vzfbgt-k0.myshopify.com`
**Origine :** retour Raji du 31/08. Les fiches produit n'ont pas la même structure ; Le Massif fait référence, les autres doivent s'en inspirer et n'adapter que le texte.

---

## 1. Constat (mesuré sur le live et sur `build-theme/sections/`)

Cinq sections de fiche coexistent :

| Template | Section | Produits | Lignes |
|---|---|---|---|
| `chatelier` | `ch-fiche.liquid` | le-massif seul | 1106 |
| `ch-produit` | `ch-fiche-bundle.liquid` | 6 arbres + herbe + jouet | 345 |
| `ch-griffoir` | `ch-fiche-griffoir.liquid` | 4 griffoirs | 401 |
| `ch-mural` | `ch-fiche-mural.liquid` | 3 muraux | 407 |
| `ch-piece` | `ch-fiche-piece.liquid` | 1 pièce | 217 |
| `ch-bundle` | `ch-fiche-bundle.liquid` | 4 bundles | — |

Le template `ch-produit` pointe sur la fiche **bundle**. Les six vrais arbres à chat tournent donc sur une fiche générique, pas sur le socle du Massif.

### Écarts constatés

1. **Bénéfices contre caractéristiques.** Le Massif écrit quatre lignes `<strong>promesse</strong> : preuve`. La fiche générique vide `{{ product.description }}` dans `.ch-bdl-liste` : on obtient « Cinq niveaux », « Poteaux à gratter en sisal », des specs.
2. **Aucun sélecteur de formule** sur les six arbres (129 à 199 €). Le Massif a trois formules et la reco au milieu. Les bundles sont câblés en IDs de variante en dur, sur le Massif uniquement.
3. **Sangle de fixation** listée sur le Massif, absente ailleurs, y compris sur l'arbre « du sol au plafond ».
4. **« Ce que nous ne savons pas encore »** en bloc brut dans la buybox des fiches génériques ; traité par astérisque discret sur le Massif.
5. **Galerie** : 12 visuels + rail de vignettes mobile sur le Massif ; grille 2 colonnes sans rail ailleurs, alors que les six arbres ont 10 visuels chacun.
6. **Sticky CTA mobile** présent sur le Massif seul.

### Deux bugs

- `herbe-a-chat-sechee` et `jouet-a-macher-a-lherbe-a-chat` sont en `tpl=ch-produit` : ils affichent la garantie écrite pour un arbre (« Trente jours pour qu'il choisisse l'arbre. S'il préfère le canapé… ») sur un sachet à 9,90 €. Vérifié en live.
- Le bump propose « Ajouter l'herbe à chat séchée » **sur la page de l'herbe à chat**. Le garde-fou `product.handle != 'herbe-a-chat-sechee'` existe dans `ch-fiche-piece`, il manque dans `ch-fiche-bundle`.

### Incohérences de vocabulaire

- « DANS LE CARTON, SANS SUPPLÉMENT » contre « AVEC VOTRE COMMANDE, SANS SUPPLÉMENT ».
- « VOTRE FORMULE » contre « VOS FORMULES ».

---

## 2. Décision

**Une seule section, `ch-fiche-produit.liquid`, sert tous les produits sauf Le Massif.** Les cinq templates existants gardent leur nom (aucune réaffectation produit à faire) et pointent tous sur cette section. Ce qui change d'un produit à l'autre vient de trois sources, dans cet ordre :

1. les **metafields** du produit (bénéfices, formules, offerts) ;
2. sa **collection**, qui donne la famille (fil d'ariane, copy de garantie, copy du bump) ;
3. sa **description Shopify**, qui alimente le chapô et les accordéons.

### Non-objectifs de cette passe

- **Le Massif ne migre pas.** `ch-fiche.liquid` reste sa section : elle porte six sections basses sur mesure (étages, comparatif, longévité, cotes, FAQ, newsletter) et c'est la seule fiche ACTIVE depuis deux jours. Le socle reproduit son ordre de buybox à l'identique ; la migration se décidera une fois le socle éprouvé.
- Pas de refonte des sections basses : `ch-fiche-socle.liquid` reste piloté par collection.
- Pas de nouvelle direction artistique. Le socle recopie le markup du Massif.

---

## 3. Contrat d'ordre de la buybox

Identique desktop et mobile, identique pour toutes les familles. Un bloc dont la donnée manque disparaît, il ne se remplace pas.

```
fil d'ariane
galerie          (desk : 1 grande + grille 2 colonnes · mob : rail + compteur + vignettes)
H1
chapô            (1er <p> de la description, HTML conservé, gras d'attaque préservé)
prix + TTC       (+ « livraison offerte » si la famille l'a)
BÉNÉFICES        (metafield fiche.benefices, 3 à 5 lignes promesse : preuve)
DANS LE CARTON, SANS SUPPLÉMENT   (metafield fiche.offerts, sinon rien)
garantie encadrée                  (copy de la famille)
VOTRE FORMULE    (metafield fiche.formules, sinon rien ; reco au milieu)
bump herbe à chat                  (jamais sur sa propre page)
CTA + icônes de paiement
livraison
3 rassurances
accordéons       (spécs · ce qu'il a en détail · ce qu'on ne sait pas encore · livraison · retours)
sticky CTA mobile
```

Le bloc « ce que nous ne savons pas encore » quitte la buybox et devient un accordéon. Il reste sur la page, il cesse d'être le dernier mot avant l'achat.

---

## 4. Modèle de données

### Metafields à créer, namespace `fiche`, ownerType `PRODUCT`

| Clé | Type | Rôle |
|---|---|---|
| `fiche.benefices` | `multi_line_text_field` | 3 à 5 lignes. Format d'une ligne : `Promesse : preuve`. Rendu `<strong>Promesse</strong> : preuve`. Une ligne sans ` : ` est rendue telle quelle. |
| `fiche.formules` | `list.product_reference` | Les bundles proposés sur cette page, 0 à 3. Le produit lui-même est toujours la première formule, il n'est pas dans la liste. |
| `fiche.formule_reco` | `product_reference` | Celle qui porte le badge NOTRE RECOMMANDATION. Doit être dans `fiche.formules`. |
| `fiche.formule_note` | `single_line_text_field` | Ligne grise sous les formules. Optionnelle. |
| `fiche.offerts` | `list.single_line_text_field` | Clés parmi `sangle`, `guide`, `jouet`. Chaque clé a son icône, son libellé et sa sous-ligne dans la section. |

`specs.dimensions` existe déjà (2 produits), il alimente l'accordéon « Dimensions annoncées par le fabricant ».

### Famille, déduite de la collection

| Collection | Famille | Fil d'ariane | Titre garantie | Bump : guider vers |
|---|---|---|---|---|
| `arbres-a-chat` | arbre | Arbres à chat | Il ne l'adopte pas ? On le reprend, port compris. | l'arbre |
| `arbres-muraux` | mural | Arbres muraux | Il ne l'adopte pas ? On le reprend, port compris. | le parcours |
| `griffoirs` | griffoir | Griffoirs | Il ne s'en sert pas ? On le reprend, port compris. | le griffoir |
| `pieces-de-rechange` | piece | Pièces de rechange | Pas la bonne pièce ? On la reprend, port compris. | le sisal neuf |
| `accessoires` | accessoire | Accessoires | Il n'y touche pas ? On le reprend, port compris. | son coin |

Aucune collection reconnue : famille `arbre`, fil d'ariane sur l'accueil.

### Vocabulaire unifié

« DANS LE CARTON, SANS SUPPLÉMENT » et « VOTRE FORMULE » partout, comme sur Le Massif.

---

## 5. Vérification

Script `build-theme/check_fiches.py`, exécutable seul, sortie 1 au premier échec.

- **Lint source** : équilibre `<div>` / `</div>` sur la section, présence des ancres de bloc, `{% schema %}` valide.
- **Contrôle rendu** : pour chaque produit ACTIVE, requête de la page publique, extraction des marqueurs ordonnés, comparaison à la séquence du contrat, côté desktop et côté mobile.
- **Contrôle famille** : la copy de garantie rendue est celle de la famille du produit, et aucune copy d'une autre famille n'apparaît sur la page.
- **Contrôle bump** : la variante du bump n'est jamais celle du produit affiché.
- **Contrôle bénéfices** : entre 3 et 5 lignes, chacune avec un `<strong>`.

Les produits DRAFT ne sont pas servis par le storefront : ils ne passent que le lint source, plus une relecture des metafields par l'API.

---

## 6. Gate HALAL applicable

- Un bénéfice ne s'écrit que sur une donnée vérifiée. Rien d'inventé, aucun chiffre non constaté.
- Une donnée annoncée par le fabricant et non vérifiée sur pièce garde l'astérisque et sa note de bas de page.
- `sangle` ne se coche que si la sangle est réellement fournie. Au 31/08, seule la fiche du Massif la documente.
- Zéro avis, zéro compteur, zéro barré, zéro fausse rareté.

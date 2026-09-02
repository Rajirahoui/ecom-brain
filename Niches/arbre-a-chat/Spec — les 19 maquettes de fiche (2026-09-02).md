---
type: spec
title: Les 19 maquettes de fiche produit
niche: arbre-a-chat
etape: 4 (blueprint design) puis 6 (build)
created: 2026-09-02
tags: [ecom, design, maquette, fiche, arbre-a-chat]
---

# Spec : les 19 maquettes de fiche produit restantes

Décisions de Raji, 2026-09-01 : **une maquette par produit, en vagues par gabarit**, fiche complète partout, un bullet canapé de formule unique sur les 17 fiches à sisal.

## 1. Ce que le relevé du 02/09 change à cette spec

La spec a été écrite après avoir lu le thème, pas avant. Trois faits déplacent le centre de gravité du travail.

**Le magasin n'a pas 21 fiches, il a 3 objets.** Les cinq gabarits `product.ch-*.json` montent tous la même chose : `ch-fiche-produit` + `ch-fiche-socle` + `ch-maillage`. Seul Le Massif a sa section propre, `ch-fiche.liquid`. Les fichiers `ch-fiche-griffoir`, `-mural`, `-bundle` et `-piece` existent mais ne sont montés nulle part : ce sont des reliquats.

**Ce qui varie par produit est déjà paramétré.** La buybox de `ch-fiche-produit` lit `fiche.benefices`, `fiche.offerts`, `fiche.formules`, `fiche.formule_reco`, `fiche.formule_note`, `fiche.source_prix`, plus `specs.*`. Écrire une fiche, c'est écrire des métachamps, pas une section.

**Les bandes varient par famille, pas par produit.** `ch-fiche-socle` branche sur la collection et rend cinq bandes : FAQ, comparatif, usages, la pose, Maison Chatelier. Cinq familles : `arbres`, `griffoirs`, `muraux`, `pieces`, `accessoires`. Un titre de bande est déjà écrit par famille.

> [!important] Conséquence, à valider par Raji
> « Fiche complète partout » est **déjà vrai structurellement**. Les 19 fiches ont buybox, cinq bandes et maillage. Ce qui leur manque n'est pas de la structure, c'est de la **copy propre au produit** : leurs bandes parlent aujourd'hui au nom de la famille, pas de l'objet.
>
> Donc une maquette par produit ne construit rien de nouveau. Elle sert à **valider une copy avant de l'écrire dans les métachamps**. C'est exactement ce qu'a fait la m2 pour le parcours mural.

## 2. Ce qu'est une maquette, ici

Un canvas Claude Design par produit, deux artboards, sur le modèle de `maquette-m2/` :

| artboard | taille | contenu |
|---|---|---|
| `Main.dc.html` | 1440 × hauteur réelle | desktop : fil d'Ariane, colonne gauche (grande image carrée + grille 2 colonnes), buybox, les bandes retenues |
| `MobileFiche.dc.html` | 390 × hauteur réelle | mobile : carrousel carré pleine largeur, buybox, mêmes bandes |

Plus `canvas.json` avec une annotation portant la **fiche d'identité du produit**, tirée du sourcing, qui sert de gate : matière, composition, origine, coût et prix, preuve fournisseur. **Aucune phrase de la fiche ne dépasse ce tableau.** C'est la règle posée sur la m2, elle devient la règle générale.

Géométrie figée, alignée sur le site en ligne :
- galerie mobile : `width: 100%`, `aspect-ratio: 1 / 1`, zéro gouttière, zéro marge, zéro arrondi, aimant sur le bord de gauche
- galerie desktop : une image carrée pleine colonne, puis les autres en grille de deux colonnes, carrées, arrondi 12 px
- **pas de rail de vignettes** : le site n'en a jamais porté
- prix : 21 px en desktop, 19 px en mobile ; h1 27 px ; h2 de bande 26 px
- palette : encre `#2B1F14`, corps `#5C4B3A`, terre cuite `#B4532A`, crème `#FDFBF7`, sable `#EDE4D3`, beige `#F5EFE6`, filet `#E2D7C3`, gris `#8A7860`, vert `#2B7A3F`

## 2 bis. Les trois points où le site s'écarte de la maquette, exprès

Décisions de Raji du 2026-09-02, postérieures aux artboards. Elles priment sur le § 2 : une passe de conformité qui les annulerait ferait revenir ce qui a été retiré.

| Point | La maquette dit | Le site fait | Pourquoi |
|---|---|---|---|
| Rail de vignettes mobile | aucune vignette | aucune vignette | déjà aligné, rien à faire |
| Fil d'Ariane | présent en desktop et en mobile | **desktop seulement** | la ligne tronquée en mobile ne servait à rien |
| Bloc « Continuer la visite » | absent des artboards, monté un temps en section | **remplacé par l'accordéon « Le reste de la gamme »** | les trois liens reviennent en texte suivi, sans pavé de cartes |
| Chapô sous le titre | absent | **présent** | c'est une vraie ligne de copy, la retirer coûterait du contenu |

Le maillage vit dans `build-theme/snippets/ch-gamme.liquid` : collection la plus profonde, voisin de collection, guide. L'ancre porte le mot-clé que `SEO — Carte mots-clés` attribue à la page cible.

Mesure : `python3 build-theme/verif_maquette.py` compare les deux branches des 21 fiches à leur artboard, en section et en ligne, et vérifie ces trois écarts.

## 3. Le cadre de copy par produit

Chaque maquette produit, dans cet ordre :

1. **La fiche d'identité** (annotation du canvas) : ce que le sourcing établit, et rien d'autre.
2. **Les problèmes retenus**, tirés de `Banque problème → solution (copy)`. Un problème n'est éligible que si **le produit porte le mécanisme qui le résout**. Ceux qui ne le sont pas sont listés comme écartés, avec la raison.
3. **L'objection principale**, inversée en section. Sur la m2 c'était « il faut percer ».
4. **Les bénéfices de buybox**, trois à cinq lignes au format `Promesse : preuve`, plus le bullet canapé si le produit porte du sisal griffable.
5. **Les bandes**, dans l'ordre du socle : FAQ, comparatif, usages, pose, maison.

## 4. Périmètre et vagues

19 fiches restantes. Le Massif (v6) et le parcours mural en pin massif (m2) sont faits.

| vague | famille | n | produits |
|---|---|---|---|
| 1 | arbres | 6 | 170 cm, 184 cm, compact, sol au plafond, double niche, nid fermé |
| 2 | griffoirs et muraux | 6 | feuille, souris, vertical 42, planches lot de 2, hamac mural, parcours 3 éléments |
| 3 | bundles | 4 | salon, durabilité, composition, mur complet |
| 4 | accessoires et pièce | 3 | herbe séchée, jouet à mâcher, poteau de rechange |

Ordre choisi par valeur : les arbres portent le panier moyen, ils passent d'abord.

## 5. Gate par maquette

Une maquette n'est validée que si les cinq passent :

1. **HALAL** : aucun chiffre, avis ou délai qui ne soit dans la fiche d'identité. Zéro visage d'homme réel non consenti, aucune femme. Zéro fausse urgence.
2. **Fiche d'identité** : chaque phrase de la maquette se rattache à une ligne du tableau.
3. **Géométrie** : les réglages du § 2, au pixel.
4. **Voix** : zéro tiret cadratin, bullets d'une ligne, aucun aveu d'ignorance. Les blocs « Ce qu'il a » et « Ce que nous ne savons pas encore » sont bannis.
5. **Accents** : la copy s'écrit en français accentué. Le catalogue a été rendu sans accents jusqu'au 02/09, l'erreur ne se reproduit pas.

## 6. Portage vers Shopify

Une maquette validée se porte **en métachamps**, pas en Liquid :

```
fiche.benefices     multi_line_text_field   3 a 5 lignes « Promesse : preuve »
fiche.offerts       list.single_line        sangle | guide | jouet
fiche.formules      list.product_reference  les bundles proposes sur la fiche
fiche.formule_reco  product_reference       celle qui porte la recommandation
fiche.formule_note  single_line             ligne grise sous le selecteur
fiche.source_prix   single_line             d'ou vient tout montant externe cite
specs.*                                     cotes, matieres, colis
```

Une bande qui devrait parler du produit et non de sa famille est un **écart à instruire** : soit elle devient paramétrable par un nouveau métachamp, soit elle reste au niveau famille. On ne duplique pas `ch-fiche-socle`.

## 7. Ce qui reste ouvert et bloque une partie du travail

- **Trois fiches portent encore une section bannie** : `griffoir-vertical-42-cm-base-stable`, `hamac-mural` et `poteau-sisal-de-rechange` ont « Ce qu'il a » et « Ce que nous ne savons pas encore » dans leur description. Le contenu de « Ce qu'il a » est utile, il doit migrer vers les bénéfices et les accordéons de specs, pas disparaître.
- **Les 45 astérisques n'ont plus de légende** depuis le 31/08. Toute maquette qui en pose un hérite du problème.
- **La source des fourchettes du comparatif** n'est pas affichée.
- **Les avis fournisseur** : l'emplacement est réservé dans le socle, non rendu, tant que les verbatim ne sont pas relevés et datés.

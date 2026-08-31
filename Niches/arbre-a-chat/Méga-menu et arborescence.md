---
type: blueprint
title: Méga-menu et arborescence — Arbre à chat
niche: arbre-a-chat
updated: 2026-08-31
tags: [ecom, blueprint, navigation, seo, arbre-a-chat]
---

# 🧭 Méga-menu et arborescence

> Dérivé direct du § 6 SEO du [[BRIEF NICHE]] — architecture testée à la cannibalisation par
> recouvrement de SERP le 2026-08-24. Toute modification de ce menu se répercute au § 6, pas l'inverse.

## La règle qui dimensionne ce menu

**Aucune entrée de menu vers une collection de moins de 3 produits.** Une entrée *guide* échappe à
la règle : c'est du contenu, elle n'a besoin d'aucun produit.

Pourquoi elle existe : catium.fr porte **25 entrées** de menu réparties en 6 axes — mais il a
**148 produits**. Le catalogue de lancement fait **1 à 15 articles** (décision de Raji du 24/08).
Reproduire son menu ici produirait des collections à un seul produit : pages creuses, signal SEO
négatif, et une promesse de choix que la boutique ne tient pas.

---

## Méga-menu livré le 2026-08-31 — option B, cinq entrées et trois panneaux

Arbitré par Raji sur maquette : arborescence **B**, ligne de pied « Compléter » côté desktop (variante
B1), bloc « Compléter » replié par famille côté mobile (variante B2).

**La barre** : `Arbres à chat` · `Arbres muraux` · `Griffoirs` · `Conseils` · `Notre histoire`.
Les trois premières déroulent un panneau, les deux dernières sont des liens.
`Contact` quitte la barre : il reste au pied de page et dans le menu Aide de l'admin.

### Les trois panneaux

| Entrée | Collection | Tête visée | Volume | En ligne au 31/08 |
|---|---|---|---|---|
| Arbres à chat | `/collections/arbres-a-chat` | `arbre a chat` | **90 500** | **6** |
| Arbres muraux | `/collections/arbres-muraux` | `arbre a chat mural` | 4 400 | **2** |
| Griffoirs | `/collections/griffoirs` | `griffoir chat` | **14 800** | **3**, tous muraux |

Un panneau contient trois colonnes : la collection triée par prix décroissant sur deux colonnes,
puis la carte « celui que je recommande ». Aucun titre, aucun prix, aucun compteur n'est écrit en
dur : tout se lit du catalogue par `snippets/ch-mega-panneau.liquid`. C'est ce qui a tué le
« Voir les 3 arbres » affiché alors que six étaient en ligne.

### Le seuil de 4 — un panneau a deux formes, pas une

Mesuré en headless le 31/08 à 1440 px : avec deux produits, la première colonne du panneau ne
remplissait que **78 px sur 200**, soit 39 %, et la carte « celui que je recommande » répétait un
produit déjà listé, un sur deux. Un gabarit dessiné pour six ne tient pas avec deux.

| Produits visibles | Forme du panneau |
|---|---|
| **1 à 4** | une **grille de cartes** : photo, titre, prix, une ligne. Pas de carte reco séparée, la fiche recommandée porte un liseré et un ruban. Largeur bornée à 380 px par carte, la densité reste la même de 1 à 4 |
| **5 et plus** | la **liste sur deux colonnes** plus la carte « celui que je recommande », comme aujourd'hui pour les arbres |

Le seuil est dans `snippets/ch-mega-panneau.liquid`, il se lit du catalogue. Le jour où les muraux
passent à cinq références, le panneau repasse en liste **tout seul**, sans reprise de code.

> [!note] Pourquoi les vignettes du menu sont en `loading="eager"`
> Un panneau de méga-menu est `display: none` au chargement. Une image `lazy` dans un conteneur
> masqué ne se télécharge qu'au premier survol : les cartes s'affichaient vides une fraction de
> seconde. Les 5 vignettes pèsent 112 Ko en WebP à `width: 400`, c'est le prix accepté.

### La ligne « Compléter », desktop (B1)

Au pied des trois panneaux, une ligne identique : les accessoires avec leur prix, puis
« Pièces de rechange » avec son **état réel**, puis un lien vers la collection accessoires.
Avant, ce bloc annonçait « Poteau sisal 14,90 € » et « Housse de plateforme 14,90 € » alors que la
housse n'existe pas au catalogue et que le poteau est en brouillon. Le libellé affiché est
maintenant celui de la page pièces, « en sourcing », et il redevient un compteur dès qu'une pièce
passe en ligne.

### Le bloc « Compléter », mobile (B2)

Le tiroir est un accordéon à trois familles, une seule ouverte à la fois
(`snippets/ch-drawer-famille.liquid`). Le bloc Compléter vit **dans** chaque famille, replié avec
elle : le complément se décide pendant qu'on regarde un arbre, pas dans une visite séparée.

### Accessoires

La collection existait depuis le 30/08 avec son gabarit et sa description, et **aucune page n'y
menait**. Elle entre à trois endroits : la ligne Compléter des panneaux, le bloc Compléter mobile,
et la rangée de pastilles des pages collection (`sections/ch-collection-generique.liquid`).

### La règle des 3 produits, amendée

Elle vaut pour une collection **créée pour le SEO**, pas pour une famille qui existe déjà et que le
menu rendait invisible. `arbres-muraux` entre au menu avec 2 produits parce que 5 produits muraux
sont en ligne au total, répartis entre `arbres-muraux` et `griffoirs`, et parce que la requête pèse
4 400 par mois.

> [!warning] Réassurance passée de 4 à 3 lignes
> « Pièces d'usure vendues à l'unité* » a été retirée du bandeau des panneaux : zéro pièce n'est
> achetable, c'est une promesse sans produit derrière. Elle revient telle quelle le jour où le
> poteau sisal passe en ligne.

---

## Ce qui n'entre PAS au menu, et pourquoi

| Écarté | Volume | Motif |
|---|---|---|
| **Arbre à chat bois** | 6 600 | **58 % de recouvrement de SERP avec la tête** — même intention, l'accueil la couvre nativement. Une collection dédiée diviserait l'autorité sur la requête qui porte tout le trafic. Le bois reste un argument de fiche produit, pas une collection |
| **Arbre à chat design** | 4 400 | Intention **Informational** dans la graphie sans accents — ne convertit pas. Peut devenir un guide plus tard, jamais une collection |
| **Arbre à chat XXL** | 2 400 | Le XXL du marché pèse **77 kg** (petrebels), le nôtre 15-20 kg. Revendiquer le mot serait une description fausse |
| **Contact** | — | Sorti de la barre le 31/08. Cinq entrées suffisent à couvrir le catalogue ; le contact se trouve au pied de page, dans le menu Aide et sur la page dédiée |

---

## Chemin de croissance — ce qui débloque chaque nouvelle entrée

| Entrée à ajouter | Condition de déblocage | Volume estimé |
|---|---|---|
| Grand arbre à chat | ≥ 3 produits ≥ 150 cm | ~1 000+ |
| Griffoir en carton | ≥ 3 références carton | 1 300 · SD 15 |
| Arbre à chat extérieur | ≥ 3 références traitées extérieur | ~590+ |
| Arbre à chat avec litière | ≥ 3 références meuble-litière | ~590+ |
| Petit arbre à chat | ≥ 3 produits < 80 cm | ~480+ |

> [!warning] Les volumes de cette table sont sous-estimés
> Ils viennent de la grappe relevée en graphie **accentuée**. Ubersuggest sépare les graphies :
> `arbre a chat` rend 90 500 quand `arbre à chat` rend 18 100 — un facteur 2 à 5.
> **Re-relever sans accents avant d'ouvrir chaque collection**, sinon on ouvre ou on refuse une
> collection sur un chiffre faux.

---

## Notes d'implémentation Shopify

- Le méga-menu se construit en **navigation imbriquée** (`Menus` → un menu par panneau, imbriqué
  sous l'entrée parente). Les thèmes Shopify récents rendent un méga-menu à partir d'un menu à
  deux niveaux, sans code.
- **Le mot-clé principal ne devient jamais une collection séparée de l'accueil** : `/collections/arbre-a-chat`
  et la page d'accueil visent la même requête. Choisir **une seule** des deux comme page canonique
  sur `arbre a chat` — recommandation : l'**accueil**, et la collection porte alors un titre distinct
  (ex. « Toute la collection ») avec `rel=canonical` vers l'accueil, ou l'accueil liste directement
  les produits. À trancher à l'étape 4 (blueprint) avec le cerveau TECHNIQUE.
- Les trois guides du panneau CONSEILS sont des **articles de blog**, pas des pages : ils doivent
  pouvoir être datés, mis à jour et maillés vers les collections.

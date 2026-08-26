---
type: blueprint
title: Méga-menu et arborescence — Arbre à chat
niche: arbre-a-chat
updated: 2026-08-24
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

## Méga-menu au lancement — 3 panneaux

### Panneau 1 — ARBRES À CHAT

| Entrée | Cible | Tête visée | Volume | SD | Produits |
|---|---|---|---|---|---|
| Tous les arbres à chat | `/collections/arbre-a-chat` | `arbre a chat` | **90 500** | 30 | 6-8 |
| Arbre à chat mural | `/collections/arbre-a-chat-mural` | `arbre a chat mural` | 4 400 | 21 | 3-4 |

### Panneau 2 — GRIFFOIRS

| Entrée | Cible | Tête visée | Volume | SD | Produits |
|---|---|---|---|---|---|
| Tous les griffoirs | `/collections/griffoir-chat` | `griffoir chat` | **14 800** | 26 | 3-4 |

### Panneau 3 — CONSEILS *(contenu, zéro produit requis)*

C'est ici que vit **l'axe race**, et c'est délibéré : il capte 5 400 recherches sans qu'aucune fiche
produit n'ait à revendiquer « spécial Maine Coon » — revendication interdite tant que le sourcing
lourd n'est pas prouvé (cf. valeur « dire la dimension vraie », BRIEF § 0).

| Entrée | Cible | Tête visée | Volume | SD |
|---|---|---|---|---|
| Quel arbre à chat pour un Maine Coon ? | `/blogs/conseils/arbre-a-chat-maine-coon` | `arbre a chat maine coon` | **5 400** | **16** |
| Mural ou sur pied : lequel choisir ? | `/blogs/conseils/mural-ou-sur-pied` | — | — | — |
| Bien fixer son arbre à chat | `/blogs/conseils/fixation` | — | — | — |

### Hors panneaux

`Contact` · `Suivi de commande`

---

## Ce qui n'entre PAS au menu, et pourquoi

| Écarté | Volume | Motif |
|---|---|---|
| **Arbre à chat bois** | 6 600 | **58 % de recouvrement de SERP avec la tête** — même intention, l'accueil la couvre nativement. Une collection dédiée diviserait l'autorité sur la requête qui porte tout le trafic. Le bois reste un argument de fiche produit, pas une collection |
| **Arbre à chat design** | 4 400 | Intention **Informational** dans la graphie sans accents — ne convertit pas. Peut devenir un guide plus tard, jamais une collection |
| **Arbre à chat XXL** | 2 400 | Le XXL du marché pèse **77 kg** (petrebels), le nôtre 15-20 kg. Revendiquer le mot serait une description fausse |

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

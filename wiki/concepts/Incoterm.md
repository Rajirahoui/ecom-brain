---
type: concept
title: Incoterm
aliases: [Incoterms, EXW, Ex Works, FOB, Free On Board, DDP, Delivered Duty Paid, Prix sortie d'usine, POL]
topics: []
knowledge_domain: ecommerce
cerveaux: [NICHE]
relations:
  - {type: complète, target: "[[Frais de port]]"}
created: 2026-08-27
updated: 2026-08-27
tags: [ecom, concept, logistique, transport, douane, contrat]
---

# Incoterm

## Définition synthétique

Le code contractuel qui dit **où s'arrête la responsabilité du vendeur et où commence celle de l'acheteur** sur un transport international : qui paie quoi, qui prend le risque à quel moment, qui traite la douane.

À ne pas confondre avec les [[Frais de port]], qui décrivent ce que le client final paie sur la boutique. L'incoterm régit la relation B2B avec l'usine et le [[Transitaire]].

## Points importants

- **L'incoterm figure dans la PI** (proforma invoice) au même titre que le prix et le lead time — il fait partie de ce qu'on valide avant le premier acompte (cf. [[Payment terms]]).
- ⭐ **DDP au démarrage, FOB ensuite.** En **DDP**, le transitaire prend la marchandise à l'usine et livre jusqu'à destination — tout est géré, c'est le plus simple quand on débute. En **FOB**, l'usine amène au port de départ et le transitaire prend le relais : plus courant chez les établis, plus optimisable, mais plus de choses à gérer.
- **EXW** (Ex Works) désigne le **prix sortie d'usine** — la marchandise attend d'être récupérée sur place, rien du transport n'est inclus. C'est l'incoterm par défaut du sourcing chinois tel que la source le pratique.
- **Le choix change le champ de la cotation** : en FOB, on renseigne le **POL** (port of loading, port de départ) ; en EXW/DDP, c'est l'adresse de l'usine.
- **L'adresse de livraison doit porter un nom et un téléphone** — celui du responsable du 3PL. Ce n'est pas une formalité : sans contact, la livraison n'aboutit pas.

## Méthodes

Renseigner une demande de cotation :

| Champ | En DDP | En FOB |
|---|---|---|
| Incoterm déclaré | EXW | FOB |
| Adresse de pick-up | l'usine | — |
| POL (port de départ) | — | le port |
| Adresse de livraison | le 3PL, **avec nom et téléphone du responsable** | idem |
| Date | disponibilité du stock | idem |

## Chiffres

Aucune valeur chiffrée — l'incoterm est un cadre contractuel, pas une métrique.

## Contradictions / points de vue

Aucune contradiction relevée. La source décrit l'usage pratique du sourcing chinois vers la France ; elle ne prétend pas couvrir la nomenclature Incoterms complète, qui compte davantage de codes que les trois cités ici.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:03:30 — DDP au démarrage, FOB ensuite.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:04:25 — les champs de la demande de cotation.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-06-11-commander-et-securiser]] @00:07:41 — l'incoterm dans la PI, EXW comme défaut.

## Concepts liés

- [[Transitaire]] — voisinage : c'est lui qui exécute ce que l'incoterm décrit.
- [[Frais de port]] — `complète` : l'un régit le B2B avec l'usine, l'autre ce que le client final voit.
- [[Payment terms]] — voisinage : les deux se figent dans la même PI.

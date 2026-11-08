---
type: concept
title: Avis importés et conformité
aliases: [Import d'avis, Avis AliExpress, Faux avis]
topics: [[[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [MERE, CREATION, TECHNIQUE]
relations:
  - {type: complète, target: "[[Preuve invérifiable]]"}
  - {type: contredit, target: "[[Taux de conversion]]"}
created: 2026-07-20
updated: 2026-11-08
tags: [avis, halal, conformite, boutique, refuse]
---

# Avis importés et conformité

Page critique : la formation Qamar se CONTREDIT elle-même sur ce sujet, et notre gate tranche. Source : [[wiki/sources/2026-07-20-qamar-boutique-module|module 4]] (043/049) + module Intro (003). Claims `cited`.

## Ce qu'enseigne le module Boutique (043 Stamped / 049 Judge.me)

- « Récupérer des avis de vendeurs AliExpress ou Amazon ayant le même produit » (043, [00:47]) — justification : même usine, mêmes retours. Présenté comme solution temporaire de testing.
- Mécanique enseignée : import CSV avec **emails inventés**, **dates choisies/manipulées**, **tri sélectif** (published=false pour les défavorables), badge « **Acheteur vérifié** » laissé actif, **réponses de la boutique rédigées « pour acheter de la trust »**.
- Volume conseillé : 10-20 avis importés au départ ; vrais avis clients demandés par email dès les premières ventes. App d'avis obligatoire (Judge.me/Loox), jamais d'avis « faits à la main dans le thème » (051).

## La contradiction interne de la formation

La vidéo halal 003 (module Intro) pose que reprendre les avis du fournisseur n'est licite qu'à DEUX conditions cumulées : produit strictement identique **ET mention explicite que ces avis ne viennent pas de notre boutique**. Le module Boutique enseigne l'import **sans aucune mention d'origine**, avec des marqueurs qui font croire à des avis natifs. Les deux claims sont conservées et liées (règle wiki) — mais elles sont incompatibles.

## Verdict pour le vault (GATE HALAL — veto)

La technique 043/049 est **NON CONFORME** (tromperie sur l'attribution) — même famille que « zéro chiffre/avis/témoignage inventé » du gate (`00_CERVEAU_MERE/04_Conformité HALAL`). Version conforme si on veut des avis en testing :

1. Produit strictement identique chez le fournisseur.
2. **Mention explicite et visible de la provenance** (ex. « Avis du fabricant/fournisseur pour ce produit »).
3. Pas d'emails inventés, pas de dates manipulées, pas de badge « acheteur vérifié », pas de fausses réponses de la boutique.
4. Pas d'avis achetés/incités par remboursement.
5. Transition la plus rapide possible vers de vrais avis clients (email post-achat J+30 — le flow que l'invité Malcom applique ; app gratuite ≤ 50 commandes/mois).

Extension aux **témoignages IA** (055, 138) : générer des « avis » ou unboxings par avatars de personnes inexistantes = fabrication de témoignages → même veto.
- Avis « de démonstration » codés en dur dans la section de la page produit, adaptés au marché (prénoms, villes) et listés pour être remplacés plus tard par de vrais avis : faux avis au sens du gate, et contraire à la propre règle du pack qui les propose (« aucun chiffre inventé, aucune étude imaginaire »). Un store neuf n'a pas d'avis ; garantie et transparence compensent. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § avis, REGLES-MAISON § 1 et § 9)


## Risques non religieux (`asserted`)

Faux avis = pratique commerciale trompeuse (DGCCRF, France) et violation des règles plateformes ; risque juridique réel en plus du risque de compte pub restreint. Côté Google : les avis produit remontent dans Shopping via les flux — un faux avis y est aussi une donnée structurée mensongère.

## Sources

- [[wiki/sources/2026-07-20-qamar-boutique-module]] — la mécanique enseignée et la contradiction.
- [[wiki/sources/2026-07-20-qamar-coachings-groupes]] — témoignages IA (138), flow J+30.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § avis, REGLES-MAISON § 1 et § 9 : la pratique des avis de démonstration, refusée.


## Concepts liés

- [[Preuve invérifiable]] — relation déclarée `complète` : même famille de refus.
- [[Fausse urgence]] — l'autre veto CRO du gate.
- [[Trois piliers CRO]] — le pilier trust, version licite.
- [[Buy box]] : l'élément 2 du bloc d'achat (note, nombre d'avis, citation) n'affiche que du réel.
- [[Politique publicitaire Meta]] : les avis fabriqués tombent sous les deux régimes.

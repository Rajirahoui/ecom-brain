---
type: source
title: "Liquid reference — documentation officielle Shopify"
created: 2026-08-12
updated: 2026-08-12
tags: [liquid, shopify, theme, documentation, outillage]
sources: "https://shopify.dev/docs/api/liquid"
auteur: Shopify
publie: page vivante — consultee le 2026-08-12
conflit_interet: "aucun au sens commercial : Shopify documente son propre produit. Biais a garder en tete : la doc decrit ce que la plateforme permet, jamais ce qui est prudent commercialement ni ce qui est licite au sens du gate."
---

# Liquid reference (shopify.dev)

## Résumé

Page d'entrée de la référence Liquid officielle. Ce n'est **pas** la référence elle-même : c'est un hub conceptuel (« qu'est-ce qu'un langage de template », bases de la syntaxe, tags, filtres, objets) qui renvoie vers des sous-pages pour le détail objet par objet, filtre par filtre.

Deux blocs de cette page portent une information que la référence détaillée ne contient pas et que l'outillage local ne couvre pas : les **variantes de Liquid hors thèmes**, et les **outils** officiels (linter, CLI, REPL).

> [!note] Pourquoi la référence détaillée n'est pas ingérée
> Les 152 filtres, 30 tags et ~137 objets sont déjà disponibles hors ligne dans le skill `shopify-liquid-themes` (4 712 lignes, dossier `references/`). Les recopier ici créerait une duplication qui périmerait à la première release Shopify. Le wiki garde ce qui **décide** ; la référence exhaustive reste dans le skill, qui se met à jour.

## Claims

- **[Variations of Liquid]** `cited` — Shopify utilise Liquid dans quatre contextes en plus des thèmes : **notification templates** (rendu du contenu dynamique des e-mails), **Shopify Flow**, **order printer templates**, **packing slip templates**. → concepts: [[Liquid]], [[Shopify]]
- **[Variations of Liquid]** `cited` — La documentation précise noir sur blanc : « **These variations aren't included in this reference.** » Autrement dit, un développeur qui maîtrise la référence Liquid des thèmes n'a **aucune** garantie de couverture sur les e-mails transactionnels ou Flow. → concepts: [[Liquid]]
- **[Resources & tools]** `cited` — **Theme Check** : « Command line-based linter for themes. Also comes as an official Visual Studio Code extension. » → concepts: [[Liquid]]
- **[Resources & tools]** `cited` — **Shopify CLI for Themes** : « A powerful command-line tool for building Shopify themes, and exploring Liquid code in a REPL interface. » Le REPL permet d'évaluer du Liquid sans déployer. → concepts: [[Liquid]]
- **[Resources & tools]** `cited` — **Liquid Cheat Sheet** (« A simple reference guide to the Liquid language ») et **Liquid open source** (« Liquid is an open source project on GitHub »). Liquid n'est donc pas un langage propriétaire fermé : le moteur est public, seules les extensions Shopify ne le sont pas. → concepts: [[Liquid]]

## Contradictions repérées

Aucune contradiction interne. Une **convergence** en revanche, et elle est opérationnelle :

- La claim sur les notification templates recoupe directement le gate HALAL. La transparence dropshipping doit figurer « en page produit, page livraison, FAQ **et email de confirmation** » (`00_CERVEAU_MERE/01_Constantes_Operateur` §2). Or l'e-mail de confirmation est un *notification template* — une variante de Liquid que la référence des thèmes ne documente pas. Le vault couvrait le thème et pas l'e-mail : la conformité s'arrêtait à la porte du checkout.

## Hook opérationnel

`knowledge_domain: technical`

- **Cerveau TECHNIQUE** — les trois claims outillage et la claim variantes : matière directe pour `Code_Theme_Liquid` (section variantes hors thème + outillage Theme Check / CLI / REPL).
- **Cerveau MÈRE** — la convergence ci-dessus étend le périmètre du gate : un store peut être conforme sur ses pages et mentir dans son e-mail de confirmation.
- **Aucune niche en cours** n'est concernée : la connaissance reste en réserve.

## Limite de cette source

Page **vivante**, sans numéro de version ni date de publication. Les citations ci-dessus valent pour une consultation du **2026-08-12** et peuvent bouger sans préavis. Aucune claim de cette source ne doit être traitée comme stable dans le temps : à revérifier avant tout usage engageant.

---
type: concept
title: Liquid
aliases: [Shopify Liquid, langage de template Shopify, template Liquid]
topics: []
knowledge_domain: technical
cerveaux: [TECHNIQUE]
relations:
  - {type: utilise, target: "[[Shopify]]"}
created: 2026-08-12
updated: 2026-11-08
tags: [liquid, shopify, theme, template, outillage]
---

# Liquid

## Définition synthétique

Liquid est le langage de template de Shopify : il s'exécute côté serveur et décide de ce que le HTML contient avant qu'il n'atteigne le navigateur. C'est un projet **open source**, dont Shopify maintient une version étendue d'objets et de filtres propres au commerce. Un point structurant pour un marchand : Liquid ne vit **pas uniquement dans le thème** — il rend aussi les e-mails transactionnels, les automatisations et les documents d'expédition, et ces contextes-là ne suivent pas la même documentation.

## Points importants

- **Quatre variantes en plus des thèmes** : notification templates (e-mails), Shopify Flow, order printer templates, packing slip templates (source: [[wiki/sources/2026-08-12-shopify-dev-liquid-reference]]) `cited`.
- **La référence des thèmes ne couvre pas ces variantes.** La documentation le dit explicitement : « These variations aren't included in this reference » (source: [[wiki/sources/2026-08-12-shopify-dev-liquid-reference]]) `cited`. Maîtriser le Liquid de thème ne donne donc aucune garantie sur un e-mail transactionnel.
- **Conséquence de conformité, pas seulement technique.** Une exigence qui porte sur « toutes les communications au client » — transparence dropshipping, délai annoncé, absence de promesse invérifiable — doit être vérifiée **dans les quatre contextes**, pas seulement sur les pages du store. L'e-mail de confirmation est le point aveugle classique.
- **Le moteur est public, les extensions ne le sont pas.** Liquid est open source sur GitHub ; les objets commerce (`product`, `cart`, `customer`…) sont l'apport de Shopify. Utile à savoir quand on cherche pourquoi un filtre existe ici et pas ailleurs.
- **Trois outils officiels** encadrent son écriture (source: [[wiki/sources/2026-08-12-shopify-dev-liquid-reference]]) `cited` :
  - **Theme Check** — linter en ligne de commande, également extension Visual Studio Code officielle ;
  - **Shopify CLI for Themes** — construction de thèmes **et REPL** pour évaluer du Liquid sans déployer ;
  - **Liquid Cheat Sheet** — aide-mémoire de langage.

> [!warning] Ce que la documentation ne dit pas
> Elle décrit ce que la plateforme **permet**, jamais ce qui est prudent commercialement ni ce qui est licite au sens du gate. Un compteur d'urgence est parfaitement écrivable en Liquid et parfaitement documenté ; il reste interdit ici. La doc est une source de capacité, pas d'autorisation.
- ⭐ **Reproduire une section d'un concurrent sans développeur** : capture de la section **et** capture de la version mobile via l'inspecteur, envoyées à l'assistant qui rend le Liquid prêt à coller. Sans la capture mobile, la section ne tient pas sur téléphone (source: [[wiki/sources/2026-08-26-la-meute-app-intelligence-artificielle-01-05-claude-projets-et-skills]] @00:00:44) `asserted`.
- Pièges de thème relevés par le pack La Meute : `themeFilesUpsert` avec `body.type: URL` n'écrit rien de fiable, TEXT seulement ; dans un gabarit JSON l'ensemble des clés de `sections` doit égaler `order` sinon tout le fichier est rejeté ; la préversion d'un produit en DRAFT rend le thème publié, vérifier `window.Shopify.theme` avant de conclure ; 25 sections par gabarit, 50 blocs par section ; `presets` obligatoires sinon la section n'est pas ajoutable ; `{{ block.shopify_attributes }}` sur la racine de chaque bloc ; jamais `block.id` en dur, tester `block.type` ; un snippet appelé par `render` n'a pas accès à `section.settings` ; remplacement ciblé et MD5 comparé au `checksumMd5` ; `render`, jamais `include`. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § shopify-liquid § 2, 3, 7 ; yassine § pièges)
- Clonage d'une section concurrente : on relève une structure et une intention, jamais des octets ; tout ce qui varie devient un setting ou un bloc ; palette et polices de la marque, jamais du concurrent ; classes préfixées par la section. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § shopify-liquid § 6)


## Méthodes

Ordre d'usage quand on écrit du Liquid :

1. **REPL d'abord** — évaluer une expression douteuse dans le REPL du Shopify CLI plutôt que de déployer pour voir.
2. **Theme Check ensuite** — le linter passe avant toute revue humaine ; ce qu'il attrape ne doit jamais consommer du temps de relecture.
3. **Vérifier les quatre contextes** dès qu'une exigence porte sur la communication client, pas seulement le thème.

Le détail d'écriture (sections, blocks, snippets, schema, budget de poids, accessibilité) est une méthode de cerveau, pas une connaissance wiki : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid`.

## Contradictions / points de vue

- **[[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 02-CLES, yassine § pièges, shopify-liquid § 7** : « l'API ne peut pas modifier un thème déjà publié », il faut toujours dupliquer d'abord (`asserted`).
- **Pratique du vault, hors wiki** : les stores Chateliers et Calinuage reçoivent des `themeFilesUpsert` sur le thème MAIN depuis le 2026-09-14 (journal de session, thème 200017871231). La règle du pack est une politique de sécurité présentée comme une limite technique ; sa justification est fausse. **Arbitrage de Raji du 2026-11-08 : adopter la procédure dupliquer, prévisualiser, feu vert, publier** pour le cerveau 03 ; promotion à faire dans la recette build Shopify (fiche `docs/superpowers/reconciliation/2026-11-08-03-TECHNIQUE.md`).

## Sources

- [[wiki/sources/2026-08-12-shopify-dev-liquid-reference]] — variantes hors thèmes, exclusion explicite de la référence, outillage officiel. Page vivante, consultée le 2026-08-12.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § shopify-liquid, yassine § pièges Shopify, 02-CLES § Shopify : pièges de thème, clonage propre, procédure fail-closed.


## Concepts liés

- [[Shopify]] — relation déclarée `utilise` : Liquid est le langage de template de la plateforme.
- [[Flux produit]] — voisinage : le flux Merchant Center se construit à partir des données produit que le Liquid affiche par ailleurs ; les deux doivent dire la même chose (prix, disponibilité, délai).
- [[Délai de livraison annoncé]] — voisinage : le délai doit être identique dans le thème **et** dans le notification template.
- [[Buy box]] : la structure de page produit à mettre en œuvre en sections OS 2.0.

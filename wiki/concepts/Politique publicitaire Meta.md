---
type: concept
title: Politique publicitaire Meta
aliases: [Conformité Meta, Règles publicitaires Meta, Attributs personnels, Personal attributes, Pub refusée, Refus Meta, Meta Advertising Standards, Qualité du compte]
topics: [[[Acquisition payante]], [[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [META]
relations:
  - {type: complète, target: "[[Fausse urgence]]"}
  - {type: complète, target: "[[Preuve invérifiable]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, concept, meta-ads, conformite, refus]
---

# Politique publicitaire Meta

> Connaissance précise et durable. Une seule note par idée, enrichie au fil des sources. Alias : voir frontmatter.

## Définition synthétique

Les règles de la régie Meta qui font refuser une pub ou dégrader la qualité d'un compte : attributs personnels adressés au spectateur, santé et apparence, faux médias, fausse urgence, contenu généré par IA non déclaré. Elles sont distinctes du gate HALAL du vault mais convergent presque toujours avec lui ; le cerveau 05 les listait déjà comme causes de rejet sans détailler la formulation licite.

## Points importants

- Pas d'attribut personnel adressé au spectateur : jamais « your » ou « ton » suivi d'une maladie, d'un médicament, d'un âge, d'une religion, d'une origine, d'un poids, d'une situation financière (« Tired of your arthritis? », « Over 50? » sont refusés). La promesse se formule côté produit (« Designed to ease <problème> ») ou à la 3e personne ; on nomme une situation, jamais un attribut. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 8, hamid § 2.7)
- Pas d'avant/après sur le corps ou la santé ; pas d'allégation médicale sans dispositif médical déclaré ; pas de fausse urgence (rupture inventée, compte à rebours bidon) ; pas de faux média (fausse une, faux logo de chaîne). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 8)
- Mention « Dramatisation » ou « acteurs IA » en petit quand c'est joué. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 8) Gate du vault : la mention ne rend pas licite un témoignage joué, qui reste un faux avis.
- Une pub refusée ne se modifie pas : la modification la renvoie en examen et relance l'apprentissage ; on crée la version corrigée comme nouvelle pub et on coupe l'ancienne. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 06-META-ADS § 6)
- Meta ne donne pas toujours le motif par l'API ; il se lit dans le gestionnaire ou dans « Qualité du compte ». `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 06-META-ADS § 6)
- Si une règle force à adoucir le visuel du problème, on propose la version prudente à côté de la version forte, jamais à la place sans le dire. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 8, hamid § 2.9)
- Mise en ligne : l'humain crée campagnes et ensembles (décisions d'argent), l'agent crée les pubs en pause et ne les active jamais ; aucune case « contenu généré par IA » cochée par l'agent ; pixel partagé au compte publicitaire sinon refus de création (erreur 1815045) ; un fichier = une pub ; vidéos > 100 Mo réencodées en H.264 9:16 AAC. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 06-META-ADS § 2-5)
- Causes de refus les plus fréquentes : attribut personnel, avant/après corporel, fausse urgence, faux média. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 06-META-ADS § 6)

## Méthodes

Audit d'une pub refusée : relever le motif dans le gestionnaire, passer la créa sur les quatre causes ci-dessus, réécrire la ligne fautive côté produit ou à la 3e personne « sans perdre le punch », livrer comme nouvelle pub.

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 8, 06-META-ADS, hamid § 2.7 et § 2.9, decortiquer-pub-concurrent § règles.

## Concepts liés

- [[Fausse urgence]] : refusée par Meta et par le gate, pour des raisons différentes.
- [[Preuve invérifiable]] : le faux média et le témoignage joué en sont deux formes.
- [[Avis importés et conformité]] : les avis fabriqués tombent sous les deux régimes.
- [[Stages of awareness]] : le CTA se durcit avec le stage, dans les limites de ces règles.

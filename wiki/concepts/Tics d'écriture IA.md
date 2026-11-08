---
type: concept
title: Tics d'écriture IA
aliases: [Écriture IA, Signes d'écriture IA, Kill list copy, Voice check, QA voix, Lint de copy, Ça sonne IA, Tics de rédaction IA, Relecture de copy]
topics: []
knowledge_domain: ecommerce
cerveaux: [CREATION, META]
relations: []
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, concept, copywriting, ia, qa]
---

# Tics d'écriture IA

> Connaissance précise et durable. Une seule note par idée, enrichie au fil des sources. Alias : voir frontmatter.

## Définition synthétique

Inventaire fini et largement détectable des tournures qui font reconnaître un texte généré (vocabulaire gonflé, inflation d'importance, parallélismes négatifs, triplets lisses, tirets cadratins, transitions balisées, questions rhétoriques, intimité fabriquée, attributions vagues, variation élégante), et la méthode en deux couches pour les retirer sans toucher la stratégie : un lint mécanique, puis un relecteur qui n'a pas écrit le texte. La charte éditoriale du cerveau 02 en applique déjà la première règle, zéro tiret cadratin.

## Points importants

- Dix familles : vocabulaire IA (densité, pas mot isolé) · inflation d'importance (« change la donne ») · parallélisme négatif et triplet (« pas seulement X, c'est Y ») · queues de participe et évitement de « est / a » · attribution vague (« des études montrent », à la fois tic et risque de conformité) · registre brochure · tics de mise en forme (tirets cadratins, gras mécanique) · transitions balisées et questions rhétoriques (« le résultat ? ») · raclement de gorge et intimité fabriquée (« soyons honnêtes », « que vous soyez X ou Y ») · variation élégante (la répétition est la façon humaine de souligner). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § familles)
- Kill list : « Ce n'est pas X. C'est Y. » en chute et « Pas X. Pas Y. Juste Z. » ; tirets cadratins ; « Et c'est tout » ; vocabulaire marketing IA sauf verbatim client ; « dites adieu / dites bonjour » ; avis, chiffres, presse ou experts inventés. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § kill list)
- Deux couches dans cet ordre : lint mécanique (le script FR/EN du pack, densité par ligne, ne se négocie pas) puis jugement par un relecteur indépendant qui réécrit des lignes dans le registre de la marque, jamais la stratégie ; remplacer un mot par son synonyme échange un tic contre un autre. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § méthode)
- Anti-faux-positifs : un mot signalé n'est pas un verdict, le regroupement l'est ; les verbatim clients sont exemptés à l'écrit et « voisés » à l'oral ; le corpus de la marque prime sur l'inventaire ; propre mais générique est un échec résiduel qui se corrige en amont (plus de corpus de marque). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § discipline)
- Trois checks par ligne porteuse : visuel (peut-on se la représenter), falsifiable (vrai ou faux, sinon « à vérifier, source requise »), seul à pouvoir le dire (le nom du concurrent colle-t-il sans que rien ne change). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § 3 checks)
- Lisibilité Hemingway grade ≤ 6 en anglais ; en français appliquer l'esprit (phrases courtes, mots de tous les jours, aération) sans inventer un grade. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § lisibilité)
- Test de lecture à voix haute à vitesse de jeu ; relire à froid après une pause avant de soumettre ; un premier jet ne se livre jamais. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § oral, § pause)
- Périmètre : livrables créatifs seulement (hooks, scripts, statics, textes principaux, pages) ; jamais sur les briefs ni les prompts. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice § périmètre)

## Méthodes

Linter du pack, à exécuter hors du dossier source : `python3 -I raw/pack-agents-ads/skills/copy-qa-voice/scripts/voice-lint.py <brouillon> --lang fr` ; code 0 propre, 1 signaux. Puis le relecteur rend : VERDICT publiable ou à reprendre, LINT avant/après, SIGNAUX ligne par ligne avec réécriture ou GARDER, CONFLITS (ce qui toucherait stratégie ou claims), RÉSIDUEL.

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § copy-qa-voice, agent-relecture-voix, voice-lint.py.

## Concepts liés

- [[Les gens ne lisent pas]] : la copy e-commerce se scanne, un tic se voit avant d'être lu.
- [[Swipe copy]] : les winners d'une marque fixent son registre et priment sur la liste.
- [[Hook body CTA]] : les répliques d'un script passent les mêmes contrôles.

---
type: concept
title: Fuite de conversion
aliases: [Trou dans la raquette, Incohérence de boutique, Bug de parcours, Chasse aux fuites, Revue avant mise en ligne]
topics: []
knowledge_domain: ecommerce
cerveaux: [TECHNIQUE, MERE]
relations:
  - {type: dépend_de, target: "[[Taux de conversion]]"}
created: 2026-08-27
updated: 2026-11-08
tags: [cro, shopify, ship-gate, build, confiance]
---

# Fuite de conversion

## Définition synthétique

Un défaut de parcours — bug, incohérence, information contradictoire d'un emplacement à l'autre — qui fait perdre des acheteurs sans qu'aucune optimisation ne le compense.

Le principe qui en découle est un ordre de priorité : **« mieux vaut être sûr qu'il n'y a aucun trou dans la raquette plutôt que d'améliorer cette raquette »**.

## Points importants

- ⭐⭐ **Le biais est d'attention, pas de compétence.** Optimiser est plus attirant que débusquer un bug — c'est pour ça que les fuites survivent. Un consultant CRO affirme ne trouver **aucune boutique sans fuite**, quelle que soit sa taille : « il n'y a même aucun site qui me résiste ».
- ⭐ **C'est le premier poste de perte**, avant tout gain d'optimisation.
- ⭐ **La cible réelle est la confiance.** Une information qui se contredit d'une page à l'autre attaque « ce qu'il y a de plus cher en ligne ». Ce n'est pas le bug qui coûte, c'est le doute qu'il installe.
- **Deux réglages de back-office restent souvent aux valeurs par défaut** : la zone d'expédition (souvent États-Unis) et les paliers de franco de port.
- **Ne jamais éditer un thème en live** s'il reçoit du trafic : dupliquer, renommer pour savoir sur quelle version on travaille, garder la capacité de revenir en arrière. Shopify stocke une quinzaine de thèmes — c'est un historique de versions gratuit.

## Méthodes

**Les quatre gestes de la revue avant mise en ligne :**

1. **Commande test réelle**, de bout en bout, emails de confirmation lus.
2. **Cliquer sur tous les boutons et toutes les entrées de menu**, page par page, **en mobile et en desktop** — la mise en page mobile casse là où le desktop tient.
3. **Vérifier qu'un prix, un frais de port ou un délai est identique partout** où il apparaît : page produit, panier, barre d'annonce, conditions Shopify, pages légales, réassurances dans les emails.
4. **Vérifier que les réductions par palier s'appliquent réellement** aux quantités annoncées — ajouter 4 articles, puis 12, et contrôler que la remise correspond à la promesse affichée.

**Ce qui doit être dynamique plutôt que saisi en dur** : les conditions de livraison affichées se lient aux vraies conditions du back-office. Une valeur recopiée à la main dans le thème est une incohérence en attente.

**Le contrôle du contenu rédigé** se fait sur trois questions, avant publication : chaque affirmation chiffrée est-elle **sourcée** ? Une affirmation a-t-elle été **inventée** pour combler un vide ? Une **promesse de résultat** expose-t-elle juridiquement ? Ces trois questions s'automatisent avec un assistant.
- Grille des dix points avant livraison d'une page : un seul appel à l'action dominant · réduction justifiée (sans raison, elle passe pour une fausse promo) · fourchette de livraison courte et réelle près du bouton · « en stock, expédié sous 24 h » seulement si vrai · image 1 du carrousel = produit + 1 à 4 badges · un avis par sous-avatar, aucun ne contredit la pub · congruence pub/page au mot près (titres, sections, chiffres, avis) · au moins 2 autorités réelles · e-mail SAV visible, remboursement et délais clairs, FAQ qui répond aux vraies objections · panier avec économie affichée, suivi ou protection offerts, un avis, peu d'upsells. Le visiteur cherche à confirmer ce qu'il pensait en cliquant ; la page le rassure contre trois peurs : l'arnaque, le produit inefficace, les zones grises. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § grille psycho)


## Chiffres

Aucune valeur chiffrée — c'est un principe de priorité, pas une métrique.

## Contradictions / points de vue

- **Ce principe complète le SHIP GATE sans le contredire.** Le gate vérifiait des critères de qualité (le store *peut* convertir) sans jamais demander de **chasser les incohérences**. Les quatre gestes sont promus au gate § CRO le 2026-08-27, en tête de bloc.
- **Une nuance de méthode** : la chasse aux fuites précède l'optimisation, elle ne la remplace pas. Une boutique sans fuite mais sans offre ne convertit pas davantage.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-01-09-fondations-et-contenu]] @00:00:26 — le principe et le biais d'attention.
- [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-01-09-fondations-et-contenu]] @00:00:49 — la méthode de test et la cohérence des prix.
- [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-10-15-build-tests-et-conversion]] @00:00:00 — la revue page par page en responsive.
- [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-10-15-build-tests-et-conversion]] @00:01:28 — les trois questions de relecture du contenu.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § grille psycho, REGLES-MAISON § 9 : la revue en dix points et les trois peurs.


## Concepts liés

- [[Taux de conversion]] — `dépend_de` : une fuite se lit dans le taux, mais ne se corrige pas en optimisant.
- [[Objections et preuves]] — voisinage : l'incohérence crée une objection que rien ne lève.
- [[Trois piliers CRO]] — voisinage : la chasse aux fuites vient avant les trois piliers, pas à leur place.
- [[Buy box]] : le premier écran que la grille contrôle en priorité.
- [[Static design]] : la congruence pub/page commence dans la créa (loi 7).

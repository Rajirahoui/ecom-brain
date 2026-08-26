---
type: concept
title: Google Ads retargeting de marque
aliases: [Campagne de marque, Brand search, Filet de sécurité Google]
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION, META]
relations:
  - {type: utilise, target: "[[Google Ads]]"}
  - {type: complète, target: "[[Demande existante vs interruption]]"}
  - {type: complète, target: "[[Stratégie d'enchère]]"}
created: 2026-07-20
updated: 2026-08-26
tags: [google-ads, retargeting, search]
---

# Google Ads retargeting de marque

Source : [[wiki/sources/2026-07-20-qamar-canaux-adjacents|module Google Ads de Qamar]] (3 leçons, formateur Idriss). Claims `cited`. À distinguer de notre usage principal de Google Ads (acquisition Search/Shopping, corpus Yass Fox) : ici Google est un **filet**, pas un canal premier.

## À quoi ça sert vraiment

**Ce n'est pas un canal d'acquisition, c'est un filet de sécurité.** Les gens touchés par les pubs Meta tapent le nom de la marque sur Google pour se rassurer avant d'acheter — s'il n'y a rien, ils s'évaporent. « Google Ads, nous on l'utilise en complément de Facebook : c'est une synergie » [01:09].

**Prérequis** : que Meta (ou tout canal d'interruption) tourne déjà et dépense réellement. Sans trafic amont, pas de recherches de marque → la campagne ne dépense rien (et ne coûte rien). Présenté comme **obligatoire dès que la boutique tourne**. Réseau **Search uniquement** — ni Shopping, ni Display, ni Performance Max.
- **Campagne défensive par construction, jamais d'acquisition** — et elle ne se lance pas au début : seulement quand la marque a son propre volume de recherche (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-11-15-les-quatre-campagnes]] @00:00:00) `asserted`.
- **Vue de l'extérieur, elle trahit le canal du concurrent** : une boutique qui n'a qu'une campagne brandée sur Google fait son chiffre ailleurs (source: [[wiki/sources/2026-08-26-la-meute-app-veille-concurrentielle-04-recherche-via-trendtrack]] @00:01:17) `asserted`.

## Structure (volontairement minimale)

**1 campagne → 1 groupe d'annonces → des annonces.**

1. Objectif **Ventes**, type **Recherche**.
2. Stratégie d'enchères = **« Maximiser les clics »**, pas les conversions (aucune donnée de conversion au départ ; le formateur la laisse en permanence car le trafic est déjà chaud) — divergence avec [[Stratégie d'enchère]] du corpus acquisition, conservée : deux usages différents du même levier.
3. **Limite de CPC max : 0,20 EUR** (plafonner pour que Google surveille la dépense).
4. Zones : France (+ BE/LU/CH si on livre le francophone), langue française.
5. **Mots-clés en requête large, en grand nombre** : nom de marque, `<marque> avis`, `<marque> arnaque`, + tout le champ sémantique produit.
6. Annonce responsive : URL finale = **la page produit** ; **15 titres de 30 caractères** et **4 descriptions de 90 caractères** — les faire tous, Google mixe et priorise.
7. **Extensions = le vrai levier de réassurance** : logo, nom d'entreprise, 4 liens annexes (`Nous contacter`, `Qui sommes-nous`, `Nos clients en parlent`, `Informations de livraison`). Pas de numéro de téléphone.
8. Budget de départ **50 EUR/jour**.

## Ce qui diffère de Meta (l'essentiel)

- **On enchérit au clic, pas à la conversion** → **le budget n'est jamais un risque** : pas de recherches = pas de clics = pas de dépense. « Vous pouvez mettre 400 EUR, s'il n'y a pas de clics ça ne dépensera pas » [03:00].
- **Pas de scaling prudent** : on peut doubler le budget d'un coup, pas de learning phase à casser. Paliers cités : 50 → 75 → 100 → 150 EUR.
- **Trafic chaud, pas froid** : le ROAS élevé vient de la dépense Meta en amont — ne pas se leurrer sur l'attribution.
- **La créa n'est pas le levier** : variantes de texte, mots-clés, extensions.
- Boucle de renforcement : plus on dépense sur Meta, plus Google performe.

## Repère chiffré

Marque du formateur, 30 jours : **5 500 EUR dépensés → 70 800 EUR de valeur de conversion (~ROAS 12-13)** — à lire comme la valeur récupérée du trafic Meta, pas comme une performance intrinsèque de Google. `asserted`.

## ☪️ GATE HALAL

Acheter `<marque> avis` / `<marque> arnaque` est licite tant que **l'annonce ne ment pas** : titres et descriptions factuels. Le lien « Nos clients en parlent » doit pointer vers de **vrais avis** ([[Avis importés et conformité]]). Pas de créa visuelle sur ce canal → aucun sujet visage/femme.

## Sources

- [[wiki/sources/2026-07-20-qamar-canaux-adjacents]] — structure complète et doctrine.

## Concepts liés

- [[Demande existante vs interruption]] — relation déclarée `complète` : le pont entre les deux régimes — l'interruption fabrique une demande de marque que le Search capte.
- [[Google Ads]] / [[Stratégie d'enchère]] / [[Suivi de conversion]] — le versant acquisition du même outil.
- [[Objections et preuves]] — ce que les extensions de réassurance doivent porter.

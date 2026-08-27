---
type: concept
title: 3PL
aliases: [Third Party Logistics, Logisticien, Prestataire logistique, Entrepôt tiers, Fulfilment center, 3PL chinois, 3PL français]
topics: []
knowledge_domain: ecommerce
cerveaux: [NICHE, MERE]
relations:
  - {type: complète, target: "[[Transitaire]]"}
  - {type: permet, target: "[[Délai de livraison annoncé]]"}
created: 2026-08-27
updated: 2026-08-27
tags: [ecom, concept, logistique, stock, tresorerie]
---

# 3PL

## Définition synthétique

Le prestataire qui stocke la marchandise et expédie les commandes à la place du marchand. Deux implantations possibles au départ de la Chine — rester sur place, ou rapatrier le stock — et **le choix est un arbitrage de trésorerie avant d'être un arbitrage de vitesse**.

Distinct du [[Transitaire]], qui déplace la marchandise entre pays sans la stocker durablement ni traiter les commandes.

## Points importants

- ⭐⭐ **L'argument décisif est le cash immobilisé, pas le délai.** Depuis la Chine : aucun transit à financer, production relancée toutes les deux semaines. Depuis la France : deux semaines de production **plus** le transit maritime, donc il faut acheter deux mois de stock d'un coup — « vous sortez beaucoup plus de cash d'un coup, vous pouvez moins investir dans vos ads, vous vous développez moins vite ».
- **Le 3PL doit être proche de l'usine** — transit interne court et frais de pick-up plus bas. La contrainte cède devant la région de production : si le produit se fait à Ningbo, on cherche un 3PL près de Ningbo, on ne déplace pas l'usine.
- ⭐ **Le critère qui distingue un bon 3PL : il branche une application, il ne travaille pas par fichier Excel.** Il voit les commandes en direct, les traite automatiquement, et remonte le numéro de suivi dans la boutique — le client reçoit son tracking sans intervention.
- **Le compte fonctionne en prépayé (« top-up »)** : on approvisionne à l'avance, le prestataire prélève à chaque expédition et alerte quand le solde baisse. **Solde à zéro = commandes non expédiées.** Certains avancent les frais et facturent en fin de semaine, ce qui améliore encore la trésorerie.
- **Deux montages pour l'acheminement usine → 3PL** : le 3PL vient chercher (on lui paie le pick-up), ou l'usine livre (le shipping fee se négocie dans le prix dès le départ). En Chine ce trajet coûte peu, même en conteneur.
- **Le « stock en France » est un argument de conversion** — mais il devient une allégation fausse dès qu'une partie du catalogue part encore de Chine. Le cas mixte, le plus probable en transition, n'est traité par aucune source.

## Méthodes

**Choisir son implantation :**

| | 3PL Chine | 3PL France |
|---|---|---|
| Délai client | 3-5 j | 1-3 j, parfois lendemain |
| Transit à financer | aucun | ~55 j de bateau (conjoncturel) |
| Cash immobilisé | un cycle de production | deux mois de stock |
| Argument site | — | « stock en France » : trust et conversion |
| Recommandé | au démarrage | quand on scale |

**Vérifier un 3PL** : application connectée (pas d'Excel) · traitement en 24 h · remontée du tracking dans la boutique · modalités du compte prépayé et seuil d'alerte.

## Chiffres

- **3 à 5 jours** de livraison client depuis la Chine dans le meilleur cas — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:01:14)
- **Plafond de 10 jours** de délai total à ne pas dépasser, traitement compris — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:07:24)
- Traitement en **24 h du lundi au samedi**, pas le dimanche — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:07:24)
- **1 à 3 jours** depuis un 3PL français, parfois le lendemain en express — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:00:00)

## Contradictions / points de vue

- ⛔ **Une claim de la source est écartée par le gate** : « des astuces pour éviter que le client sache que ça vient de Chine, tout en lui donnant un tracking number ». Dissimuler l'origine de l'expédition contredit `00_CERVEAU_MERE/04_Conformité HALAL` § 6 (transparence sur-commande) et `01_Constantes_Operateur` § 2. Claim conservée ici comme mémoire de ce que la source affirme, **jamais transmise à un cerveau**. Ce qui reste utilisable : donner un numéro de suivi lisible est un bon geste de service, il n'a rien à masquer.
- **La même formation se contredit d'un module à l'autre** : son module de fiqh exige au contraire d'informer explicitement l'acheteur que la marchandise n'est pas nécessairement en stock (cf. [[wiki/sources/2026-08-27-la-meute-app-fiqh-ethique-et-transparence-salam]]).
- **Chiffre conjoncturel** : les ~55 jours de bateau sont explicitement liés au détour du canal de Suez au moment du tournage. Ce n'est pas une constante logistique.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:01:14 — l'arbitrage de trésorerie Chine/France.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:05:52 — le critère de l'application connectée.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:07:47 — le compte prépayé et son risque.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:03:58 — la proximité 3PL/usine.

## Concepts liés

- [[Transitaire]] — `complète` : le transitaire déplace, le 3PL stocke et expédie.
- [[Délai de livraison annoncé]] — `permet` : c'est l'implantation du 3PL qui fixe le délai annonçable.
- [[Payment terms]] — voisinage : les deux décident du cash disponible pour l'acquisition.

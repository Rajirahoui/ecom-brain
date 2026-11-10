---
type: audit
niche: le-sac-chat
site: le-sac-chat.com
date: 2026-10-29
perimetre: "tunnel panier → checkout : ShopifyQL (sessions 01-06 → 29-10), Admin API (commandes, paniers abandonnés, thème en ligne 194385117524), parcours d'achat mobile réel en navigateur caché"
tags: [cro, panier, checkout, halal]
---

# Audit panier abandonné le-sac-chat.com — 2026-10-29

Question posée par Raji : « je perds énormément de clients au panier, je ne comprends pas pourquoi ».

## Réponse courte

Une cause est **trouvée et reproduite** : le tiroir panier contient un minuteur « Votre panier est réservé pendant 10:00 ». Quand il arrive à zéro, **il vide tout le panier du client et recharge la page**, sans aucun clic. Un client qui garde l'onglet ouvert pour mesurer son chat, comparer deux sacs ou demander l'avis de quelqu'un revient sur un panier vide.

Ce code est en ligne depuis au moins le 14-07 (dernière modification du fichier). Il avait déjà été repéré le 21-08, mais aucune décision n'a été prise.

## Les chiffres réels (01-06 → 29-10)

Source : ShopifyQL, table `sessions`.

| Pays | Sessions | Avec ajout au panier | Arrivées au checkout | Commandes |
|---|---|---|---|---|
| France | 1 755 | 34 | 17 | 7 |
| Belgique | 195 | 24 | 4 | 1 |
| Finlande | — | 8 | 8 | 0 |
| Tous pays | 3 015 | 75 | 35 | 10 |

Lecture :

- **La Belgique, c'est surtout nous.** 17 des 24 paniers belges tombent les 14-07, 21-08 et 23-08, jours de travail sur le thème et le kit. Les 4 commandes de test du 10-09 (#1016 à #1019) viennent aussi de Belgique.
- **La Finlande, ce sont des robots.** Il y a 8 checkouts pour 0 commande. Le 05-10 à 01h48, deux checkouts à 0 € ont été ouverts avec une adresse jetable (`ilovemyemail.net`), sur le spray offert du kit.
- **En France, les vrais clients** : 34 paniers, puis 17 checkouts (la moitié perdue avant le checkout), puis 7 commandes. Au total, 79 % des paniers sont abandonnés. Pour comparaison, la moyenne e-commerce mesurée par le Baymard Institute tourne autour de 70 %.
- **Shopify ne voit qu'une partie des acheteurs.** Il compte 7 commandes françaises dans ses sessions, alors que l'Admin API en contient 14 sur la même période. Les visiteurs qui refusent les cookies ne sont sans doute pas suivis. Les pourcentages sont donc des ordres de grandeur.
- **Le volume est très faible** : environ 1,5 vrai panier par semaine. Seuls 1,9 % des visiteurs français ajoutent au panier, et la majorité du trafic vient du blog (voir [[AUDIT SEO 2026-10-26]]).

> [!warning] Correction du 29-10, 17h50, après la capture du tableau Shopify de Raji
> La première version de cet audit disait « le checkout lui-même fonctionne ». **C'était faux.** Je n'avais compté que les clients qui avaient tapé leur e-mail (3 en France), alors que la plupart quittent le checkout avant cette étape.

**Le tableau de Raji (Analyses, 1ᵉʳ juin → 29 oct., capture de 17h46)** : 2 491 visites, 70 paniers, 32 checkouts, 10 paiements.

Dans ces chiffres, **9 paniers et 8 checkouts sont mes propres tests** du 29-10, de 17h01 à 17h09, lancés en navigateur caché depuis Liège (ShopifyQL, Belgique, 29-10 : 9 paniers, 8 checkouts, 0 achat). Sans eux, il reste **61 paniers, 24 checkouts et 10 paiements**.

Il y a donc **deux fuites de taille comparable** :

- **Entre le panier et le checkout** : 37 paniers n'arrivent jamais au checkout. C'est là qu'agit le minuteur (cause n° 1).
- **Dans le checkout** : 14 checkouts sur 24 ne paient pas. La capture du checkout (test du 29-10) montre deux freins probables :
  - le **téléphone est obligatoire**. « Prénom » et « Appartement » portent la mention « (optionnel) », pas « Téléphone » ;
  - la livraison s'affiche « Standard — GRATUIT », **sans délai** (cause n° 3).

Les moyens de paiement sont complets : carte, PayPal, Klarna, Apple Pay, Google Pay et Shop Pay, plus Bancontact pour la Belgique. Les 3 clients français qui ont laissé leur e-mail sans payer avaient tous la livraison gratuite bien appliquée.

**Les « Annulations de ventes −409,96 € » du tableau** se décomposent ainsi : 69,99 € (#1003) + 259,98 € (#1006, comptée deux fois) + 29,99 € (#1009) + 50 € (#1012). Pour la #1006, le client a été remboursé de 129,99 € sur sa carte et garde aussi un avoir boutique de 129,99 €, encore utilisable. Le client de la #1003 a annulé et n'a reçu qu'un avoir de 69,99 €, pas son argent.

## Cause n° 1 (confirmée) — le minuteur vide le panier

Fichier : `snippets/cart-drawer.liquid` du thème en ligne `194385117524`, lignes 187 à 197 pour l'affichage et 207 à 470 pour le script.

```js
var TIMER_DURATION = 10 * 60;
...
if (remaining <= 0) {
  display.textContent = '00:00';
  clearEntireCart();   // POST /cart/clear.js puis window.location.reload()
}
```

Reproduction du 29-10 (iPhone 13 simulé, visiteur neuf) :

1. Ajout du sac à dos pliable ventilé : 1 article au panier.
2. Passage sur `/collections/tous-nos-sacs`, tiroir fermé : le minuteur tourne quand même (09:55). Le tiroir est présent dans toutes les pages.
3. Le compteur est avancé à 5 s de la fin.
4. 12 s plus tard, sans aucun clic : **0 article**, et la page s'est rechargée.

Qui est touché : tout client qui passe plus de 10 minutes entre son premier ajout et le clic sur « Procéder au paiement ». Sur un achat réfléchi à 70-130 €, avec un chat à mesurer et des dimensions à comparer, c'est un comportement normal. Un onglet laissé en arrière-plan est vidé aussi.

Combien de clients ont été perdus ainsi : **impossible à compter**, car aucun outil n'enregistre ces vidages. Seul le mécanisme est prouvé.

C'est aussi une **fausse urgence** : aucun stock n'est réservé. Le GATE HALAL (`00_CERVEAU_MERE/04_Conformité HALAL`) l'interdit, et le Code de la consommation la classe parmi les pratiques commerciales trompeuses.

## Cause n° 2 — trois fausses urgences visibles avant le panier

| Élément | Où | Ce qui est faux |
|---|---|---|
| « Stock limité » avec un point rouge clignotant | fiche produit, au-dessus du bouton | affiché en permanence, sans lien avec le stock |
| « OFFRE DE BIENVENUE 22:59:55 » | titre du Kit, fiche produit | le compte à rebours de 23 h démarre à la première visite de chaque visiteur (`localStorage lsc_offre_debut`), puis l'offre alterne sans fin |
| « Votre panier est réservé pendant 10:00 » | tiroir panier | aucune réservation (voir la cause n° 1) |

Un visiteur qui revient le lendemain, ou qui change d'appareil, voit le compteur repartir. Il comprend alors que le compteur est faux, et cela entame sa confiance juste avant le paiement. Cet effet est une hypothèse : on ne peut pas le mesurer avec ce trafic. En revanche, le veto HALAL s'applique de toute façon.

## Cause n° 3 (hypothèse) — le délai de livraison n'apparaît nulle part au moment de payer

- Sur la fiche, la seule mention visible est un badge « Expédition rapide ».
- « 5 à 15 jours ouvrés » se trouve uniquement dans l'accordéon fermé « Expéditions et retours ».
- Le tiroir panier n'affiche aucun délai.
- Au checkout, l'adresse de Paris donne « Standard — GRATUIT », sans délai.

Un client qui cherche le délai doit quitter le tunnel pour le trouver. C'était déjà le point n° 5 de l'audit conversion du 20-08 (vault `Obsidian Google`), et il n'a pas été traité.

## Cause n° 4 (à confirmer) — lenteur mobile

Le 29-10, une seule mesure a été prise depuis Liège en navigateur caché : la fiche produit est utilisable après environ 6 s et finit de charger vers 8 s. 62 % des sessions viennent du mobile. Le chantier vitesse décrit le 20-08 (CSS en double, 216 Ko de code dans la page) n'a pas été fait.

## À côté du panier — un produit à 0 € en accès libre

`/products/spray-calmant-pour-chat-offert-avec-le-kit-voyage` est actif et public à 0,00 €. L'« offre B » du kit en a besoin. Mais n'importe qui peut l'ajouter seul au panier et commander un spray gratuit, livraison offerte. C'est ce qu'ont tenté les robots finlandais le 05-10.

## Les fiches produit les plus ouvertes (01-07 → 29-10)

Source : ShopifyQL, sessions qui **arrivent** sur la fiche (page d'entrée), toutes sources confondues. L'API ne donne pas les vues de fiche en cours de visite : un client qui passe par l'accueil puis ouvre une fiche n'est pas compté ici. Les ajouts au panier venus de Belgique (nos tests) sont retirés.

| Fiche | Entrées | Dont France | Paniers (hors BE) | Commandes | D'où vient le trafic |
|---|---|---|---|---|---|
| Sac à dos pliable ventilé | 121 | 90 | 1 | 1 (BE, Instagram) | Instagram mobile 84, direct 26, Google 6 |
| Sac de transport souple bleu | 65 | — | 0 | 0 | Google mobile 52 |
| Sac cabine extensible | 56 | 37 | 7 | 3 | direct mobile 34, ChatGPT 6, Google 7 |
| Sac à dos randonnée spacieux | 37 | — | 0 | 0 | — |
| Sac à dos extensible adulte | 35 | 12 | 1 | 1 | 11 des 12 paniers sont nos tests belges |
| Sac avion ventilé bleu | 27 | — | 0 | 0 | — |
| Sac de voyage souple | 21 | — | 0 | 0 | — |

Au total, les fiches produit ne reçoivent que 602 entrées sur 2 800 sessions, contre 1 267 pour les articles du blog.

Lecture :

- **La fiche la plus ouverte ne vend pas.** Le sac à dos pliable ventilé reçoit 90 visiteurs français pour 1 seul panier. Son trafic vient d'Instagram, donc de visiteurs qui ne cherchaient pas de sac.
- **Le sac souple bleu attire 52 visiteurs depuis Google mobile, pour 0 panier.** C'est un vrai trafic d'intention perdu : la fiche, le prix ou l'offre ne répondent pas à la recherche.
- **Le sac cabine extensible est la page d'entrée qui transforme le mieux** : 7 paniers sur 56 entrées. Ce tableau mesure les pages d'**entrée** : il ne dit pas quelles fiches vendent.

**Ventes par produit, même période** (ShopifyQL `FROM sales`, ce sont les chiffres de « Ventes totales par produit » du tableau de Raji). 13 produits ont vendu au moins une fois :

| Produit | Ventes nettes | Commandes |
|---|---|---|
| Sac de transport pour chat 10 kg, bleu | 259,98 € | 2 |
| Sac de transport cabine extensible | 139,98 € (209,97 € brut, 1 annulation) | 3 |
| Sac de transport confortable XXL | 129,99 € | 1 |
| Sac de voyage sécurisé | 124,98 € | 2 |
| Sac de transport spacieux | 99,99 € | 1 |
| 5 autres sacs | 59,99 € à 79,99 € chacun | 1 chacun |
| Harnais pour chat | 19,99 € | 1 |
| 2 sacs remboursés (maille 2 chats, extensible ventilé) | 0 € | 1 chacun |

## Corrections proposées (rien n'est appliqué)

| # | Action | Effort | Accord nécessaire |
|---|---|---|---|
| 1 | Retirer le bloc minuteur (lignes 187-197) de `snippets/cart-drawer.liquid`. Sans cet élément, le script de vidage ne démarre jamais, et la logique du cadeau reste intacte. Copie du fichier d'origine gardée. Test : panier rempli, compteur forcé à 5 s, le panier doit rester plein. | 10 min | **oui** : écriture du thème en ligne |
| 2 | Retirer « Stock limité » et le compte à rebours du kit. Le titre devient « Offre de bienvenue », sans heure. | 15 min | oui |
| 3 | Afficher « Livraison gratuite en 5 à 15 jours ouvrés » sous le bouton d'achat et dans le tiroir. Renommer le tarif d'expédition en « Livraison standard gratuite (5 à 15 jours ouvrés) » pour que le délai apparaisse au checkout. Retirer le badge « Expédition rapide ». | 30 min | oui |
| 4 | Bloquer la commande du spray à 0 € seul, avec une validation de panier Shopify. Sinon, le passer en non listé et l'ajouter seulement par le script du kit. | 1 h | oui |
| 5 | Pour mesurer après les corrections : comparer les paniers et les checkouts France sur 4 semaines, sans compter les sessions belges les jours de travail. | — | — |

Les points 1 et 2 sont aussi des mises en conformité HALAL. Ils ne demandent aucun arbitrage commercial.

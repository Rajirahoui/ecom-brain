---
type: synthese
title: Campagne 19 — objet compact à forte densité de valeur
cerveau: NICHE
date: 2026-09-16
tags: [recherche-produit, campagne, compact, densite-de-valeur]
statut: close
verdict: 0 niche retenue sur 19 têtes criblées
---

# Campagne 19 — objet compact à forte densité de valeur

> **Hypothèse testée.** La campagne 18 a démontré que le meuble n'a aucun arbitrage AliExpress parce que
> son prix est dominé par le transport. c19 cherche l'inverse : un objet **léger et cher**, dont le prix
> ne soit pas fait de port. **Verdict : 19 têtes criblées, zéro retenue.**

## 1. Le vivier, et ce qu'il vaut

TrendTrack rechargée (10 000 crédits). `shops/query` sur `mainMarketCountries: ["FR"]`, best-seller
100-400 €, 3-150 produits, ≥ 4 000 visites → **300 boutiques françaises, dont 177 achètent Google**.
C'est un vivier propre et réutilisable, il est au ledger.

Un cluster en est sorti net : **la recharge de voiture électrique**, avec `voldt.fr` (131 annonces Google
actives, 92 % de trafic FR, câbles 104-184 €) et `depow.fr` (37 annonces, 100 % FR, 129-249 €). Objet
léger, cher, douleur réelle, marché en expansion — la courbe de `borne de recharge` monte de 60 500 à
110 000 sur treize mois.

## 2. Pourquoi ça meurt quand même

**La tête du cluster VE est à SD 39**, au-dessus de la butée absolue de 35, et ses variantes tombent sous
le plancher de volume : `cable de recharge voiture electrique` 1 600, `borne de recharge voiture electrique`
6 600. La niche existe, elle est en croissance, et elle n'est prenable ni en difficulté ni en volume.

**Le reste du corpus se partage entre deux murs symétriques :**

| Mur | Têtes | Exemples |
|---|---|---|
| difficulté > 35 | 7 | caméra de surveillance 55, vidéoprojecteur 74, borne de recharge 39, machine à coudre 38, caméra thermique 36 |
| volume < 15 000 | 7 | valise diagnostic auto 8 100 (SD 21), tapis d'acupression 8 100 (SD 15), antivol vélo 12 100, serrure connectée 12 100 |
| panier < 100 € | 2 | traceur GPS 92,99 €, pistolet de massage 59,99 € |
| saisonnalité | 3 | déshumidificateur, platine vinyle, cheminée éthanol |
| intention | 1 | station météo (Informational) |
| marge | 1 | coffre fort ×2,20 |

**Le constat qui compte : l'objet compact renverse le problème du meuble sans le résoudre.**
Le meuble était assez cher mais sans arbitrage. L'objet compact a l'arbitrage et n'est pas assez cher :
`traceur gps` (27 100, SD 21, un spécialiste à DA 21 en 3ᵉ position organique devant Amazon) meurt à
**92,99 € de médiane**, sept euros sous le plancher de panier. `pistolet de massage` (18 100, SD 20) meurt
à 59,99 €. **Lourd → pas d'arbitrage. Léger → pas de panier.**

## 3. La seule ligne qui a passé la marge

`cheminee ethanol` — 22 200, **SD 14**, transactionnel, achat HOMCOM **80,16 € livraison gratuite** contre
98,10 € d'achat maximum au seuil écrit, soit 18 % de marge sous la limite. La meilleure économie de tout
le corpus des deux campagnes.

Tuée par **V7** : 3 600 recherches en juin contre 74 000 en novembre, creux normalisé à **4,9**, très loin
du plancher de 25. Profil de chauffage d'hiver, veto sec, l'assouplissement ne s'applique pas — il vise
les plateaux en expansion, pas les pics de saison.

> [!warning] Correction du 2026-10-03 (campagne 22) : cette ligne ne passait pas la marge
> Le vendeur de la fiche AliExpress est « Aosom ES (EU) Store », et Aosom vend la même gamme HOMCOM en France :
> 97,90 € (Maisons du Monde Marketplace) et 101,90 € (Aosom.fr). Contre un achat relevé à 80,46 €, le
> coefficient réel est de ×1,16 à ×1,42. Le calcul ci-dessus opposait le prix du fabricant à la médiane d'un
> rayon qu'il n'occupe pas. Même motif que la table extensible de la campagne 18.
> Relevés : dossier de la campagne 22, `_donnees/aliexpress_fiches_produit.json` et `_donnees/plancher_fr_google_shopping.json`.

## 4. Arbitrage du seuil de marge — décision de Raji du 2026-09-16

Le vault portait **deux seuils contradictoires** : le **×4** de la note du TOP 10 de la campagne 17, et les
**45 à 65 % de marge nette** de `Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 5 (décision du 15/08),
soit un achat maximum de 32 / 67 / 104 € pour un panier de 100 / 200 / 300 € — un coefficient de ×2,5 à ×5,5.

**Tranché : la règle écrite fait foi.** Les 31 lignes instruites de c18 et c19 ont été repassées à ce seuil.
Quatre lignes y repassaient la marge — puis trois sont retombées à la relecture du sourcing (§ 5).

## 5. Une erreur de méthode, corrigée

Au 14/09 j'ai retenu comme prix d'achat **« le premier produit plausible »** d'une liste AliExpress au lieu
du **moins cher dont le titre correspond exactement au type de produit**. Quatre prix étaient faux, tous
trop bas :

| Niche | Prix retenu le 14/09 | Prix réel au tri par ventes | Effet |
|---|---|---|---|
| banquette lit | 105,28 € | **225,29 €** (KOMHTOM canapé-lit 90x190) | passait à 2 % de la limite → coef ×1,38, morte |
| bureau d'angle | 47,99 € | **59,99 €** (Coleshome bureau en L) | passait à 10 % → morte |
| chaise ergonomique | 59,23 € | **62,99 €** (Symino appui-tête + lombaire) | passait à 0,2 % → morte |
| cheminée éthanol | 91,49 € | **80,16 €** (HOMCOM bioéthanol 0,9 L) | 7 % → 18 %, la seule à s'améliorer |

Les trois lignes qui ne passaient qu'à moins de 10 % de la limite sont toutes retombées. **Une marge sous
10 % de la limite n'est pas un verdict, c'est un appel à re-mesurer.**

## 6. Ce que AliExpress livre gratuitement, et ce que ça change

Relevé ce jour : les bureaux en L, les chaises de bureau et les canapés-lits 90x190 partent en **livraison
gratuite** vers la France. Le port sortant est donc **déjà dans le prix affiché** pour ces catégories.
Le filtre « ≤ 15 kg, format Colissimo » de `Epreuve_Economique_Amont` protège d'un risque qui, sur ces
lignes-là, n'existe pas — le tueur est le prix d'achat lui-même, pas le port qu'on y ajoute.

## 7. Le vrai verrou, mesuré sur les deux campagnes

**115 têtes criblées sur c18 + c19. 36 meurent uniquement sur le plancher de volume de 15 000.**
Et **18 d'entre elles ont une difficulté inférieure ou égale à 25 avec une intention transactionnelle** —
c'est-à-dire les niches les plus faciles à prendre de tout le corpus :

| Tête | Volume | SD | CPC |
|---|---|---|---|
| fauteuil relax électrique | 12 100 | 22 | 0,66 € |
| commode à langer | 12 100 | 25 | 0,42 € |
| fauteuil massant | 9 900 | 17 | 0,96 € |
| meuble sous évier | 9 900 | 19 | 0,21 € |
| valise diagnostic auto | 8 100 | 21 | 1,02 € |
| tapis d'acupression | 8 100 | 15 | 0,52 € |
| fauteuil coquille | 5 400 | 12 | 0,23 € |
| fauteuil releveur | 4 400 | 18 | 1,21 € |
| chaise de douche | 4 400 | 16 | 0,29 € |
| rideau phonique | 4 400 | 20 | 1,65 € |

Huit autres suivent entre 1 600 et 3 600. Le plancher de 15 000 sélectionne mécaniquement les requêtes que
tout le monde vise, donc celles dont la difficulté est haute — et il écarte celles qu'un site neuf pourrait
réellement prendre. C'est le seul critère du dispositif dont l'assouplissement ouvrirait un vivier immédiat,
et il a déjà été discuté : la piste Google Ads de La Meute pose **3 500 à 10 000+**, et le vault a
délibérément gardé 15 000 le 2026-08-26.

---

## 8. Après la décision du 16/09 — le plancher à 8 000 a été appliqué le jour même

Le plancher descendu à 8 000 (grappe ≥ 30 000) rouvre **7 têtes** du corpus. Elles ont été instruites
jusqu'au bout dans la foulée. Résultat : **zéro verte**, et un motif unique.

**Une découverte de méthode d'abord.** En c18 j'avais mesuré `fauteuil relax electrique` (12 100) au lieu
de la tête de catégorie `fauteuil relax` — **60 500, SD 23, CPC 0,47, creux normalisé 55, non saisonnière**.
Elle passait même l'ancien plancher de 15 000. Sa SERP est le meilleur marqueur G4 des deux campagnes :
**jeanneetjean.fr, DA 24, en 2ᵉ position organique avec 7 561 clics**, devant Mobilier de France (41),
Stressless (50) et Conforama (80), avec un angle écrit dans son titre — « 30 jours d'essai gratuit ».
`topper.fr` à DA 21 suit en 8ᵉ. **Leçon : mesurer la tête de catégorie avant sa variante qualifiée.**

Elle meurt quand même : médiane 349,99 €, achat maximum 116 € au seuil écrit, et le fauteuil inclinable
comparable livré gratuitement est à **147,12 €**. Coefficient **×2,26**.

| Tête rouverte à 8 000 | Médiane FR | Achat max (45 % net) | Achat réel | Verdict |
|---|---|---|---|---|
| fauteuil relax *(tête de catégorie retrouvée)* | 349,99 € | 116 € | 147,12 € | ×2,26 |
| valise diagnostic auto | 152,99 € | 47,90 € | 60,54 € (KINGBOLEN EDIAG) | ×2,40 |
| fauteuil massant | 299,00 € | 98,10 € | 147,12 € | ×1,93 |
| commode à langer | 189,90 € | 60,10 € | à relever | — |
| meuble sous évier | 100,90 € | 30,70 € | à relever | — |
| coffre de rangement | 99,95 € | — | — | panier < 100 € |
| tapis d'acupression | 34,99 € | — | — | panier < 100 € |

## 9. La conclusion des deux campagnes, en un seul tableau

Quatorze coefficients réels ont été mesurés sur quatre rayons — meuble, aménagement, objet compact,
diagnostic auto. Chacun est la médiane Shopping française divisée par le prix AliExpress du produit dont le
**titre** correspond au même type d'article.

| | |
|---|---|
| coefficient médian | **×2,23** |
| au-dessus de ×4 | **1 sur 14** (table extensible — et elle meurt parce que HOMCOM vend en direct en France) |
| au-dessus de ×2,5, le plancher écrit | **4 sur 14** |
| entre ×1 et ×2,5 | **10 sur 14** |

**Ce que ça dit, et ça dépasse le meuble.** Sur AliExpress, le prix d'achat d'un produit comparable à la
médiane française se situe entre **une fois et un tiers** de cette médiane, jamais au quart qu'exigeait
l'ancien seuil et rarement au 40 % qu'exige le seuil écrit. La raison est structurelle : **les mêmes usines
chinoises fournissent la distribution française et AliExpress, et AliExpress vend lui-même au détail en
France** — c'est un concurrent, pas un grossiste. Il n'existe pas de palier de gros accessible à l'unité.

Le piège qui se répète à chaque niche : le produit AliExpress **bon marché** correspond au produit français
**bon marché**, pas à la médiane. Sur `valise diagnostic auto`, le lecteur à 21,59 € sur AliExpress fait
face à un lecteur à 20,16 € chez une enseigne française ; c'est le tiers de gamme à 152,99 € qui fixe la
médiane, et lui coûte 60,54 € à l'achat. Comparer la médiane française au bas de gamme chinois fabrique
un coefficient imaginaire.

**Ce qui reste ouvert.** Le coefficient ne s'obtient pas en drop AliExpress : `Epreuve_Economique_Amont` § 5
le disait déjà en toutes lettres — « ces taux ne s'obtiennent qu'en **sourcing usine direct**, sur un produit
sans marque installée ». Les quatorze mesures sont la démonstration expérimentale de cette phrase.

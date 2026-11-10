---
type: concept
title: Arbre de decision scaling (CBO)
created: 2026-07-20
updated: 2026-11-03
tags: [meta-ads, scaling, cbo, decision]
sources: [[2026-07-20-qamar-scaling-module]], [[2026-11-03-qamar-v2-testing]]
---

# Arbre de decision scaling

Source : module Scaling Qamar (090-093). Claims cited.

<!-- v2:2026-11-03-qamar-v2-testing -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> Le module Scaling v2 est **verrouillé** sur le compte (phase 2, non relevée) : cette page reste la référence v1 pour le scaling avancé. Mais le module Testing v2 change le **passage** au scaling : plus de « 7-8 ventes rentables → CBO scaling 200 €/j » ; un ad set **rentable sur 3 jours** déclenche la hausse **de la CBO de testing elle-même** (+20 %, +40 %, parfois +100 % : 72 → 200 €) ; les ad sets peu servis ne sont pas coupés [065 07:12-09:38]. À revoir quand le module Scaling v2 sera accessible.
> Source : [[2026-11-03-qamar-v2-testing]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## Prerequis avant de scaler

Clients satisfaits (sinon avis negatifs) · SAV operationnel ([[litiges-processeurs-de-paiement]]) · emails de panier abandonne (**+15-30 % de CA**) · score de page Facebook sain (score bas → CPM plus hauts → blocages) · crea a **7-8 ventes minimum** en testing (preuve statistique, pas du hasard).

## Lancement

Trier les ad sets de l'ABO par ROAS → selectionner ceux a 7-8+ ventes → **Dupliquer en « configuration d'origine »** (sinon Meta ajoute des options parasites) → nouvelle campagne `CBO 1 – Produit – Scaling` → **cocher « afficher les reactions et commentaires existants »** (conserve le post ID = likes/commentaires accumules) → passer en budget de campagne **200 EUR/jour** (100 si un seul ad set gagnant). **Maximum 5-8 ad sets par CBO** (au-dela, Meta ne depense que sur 2-3 et ignore le reste → couper les ignores et les relancer dans une autre CBO).

## La boucle (attendre 2 jours entre chaque analyse — J1 est souvent mauvais)

| ROAS observe | Action |
|---|---|
| < BE (perte) | **Budget ÷ 2** (200 → 100), +1 jour, repeter. A 50 EUR/j toujours non rentable → **COUPER**. Avant d'abandonner : couper les memes creas dans l'ABO (anti-chevauchement) et relancer la CBO une fois. |
| = BE | +1 jour ; encore BE → ÷ 2, attendre 2 jours, repeter. |
| > 1,5× BE | **+20 %** (200 → 240), attendre 2 jours, repeter. |
| >= 2× BE | **+40-50 %** (200 → 300 → 450...), attendre 2 jours. (×2 possible a 2,5× BE mais risque de re-learning phase.) |

**Plafond de crash** : si ca tourne a 800 EUR/j mais crashe a 1 200 EUR/j deux jours de suite → revenir a 800 **ET dupliquer la CBO a l'identique, la copie repartant a 200 EUR/j** (deux CBO jumelles en parallele).

## ⭐ Mise a jour du 10 juillet 2026 (coaching 089 — le plus recent de la formation)

Cette session revise sensiblement la methode ci-dessus. En cas de divergence, **c'est elle qui fait foi**.

**1. La structure de compte est le diagnostic no 1** — avant la crea, avant le site. Regle dure : **jamais plus d'UNE campagne de testing + UNE campagne de scaling**. Plusieurs campagnes a budgets proches (ex. 50 + 50 EUR) **se chevauchent aux encheres et se cannibalisent** ; l'algo n'optimise plus. Signature du probleme : resultats en dents de scie d'un jour a l'autre, scaling qui « ne prend pas ». Cas reel : 4 CBO actives → tout couper sauf une [20:16].

**2. Pendant que la campagne de scaling decolle, RIEN d'autre ne tourne.** Le testing parallele ne reprend qu'une fois le scaling monte a 200-300 EUR/jour.

**3. Ne jamais casser une campagne rentable** pour « repartir propre ». Si la CBO de testing marche deja, **on la scale directement** — inutile d'en creer une nouvelle.

**4. Scaling incremental, pas de saut brutal** : partir de **50 EUR/jour avec 5-10 winners**, augmenter **chaque jour ou l'on est rentable**. Palier 1 : 200-300 EUR/j (on peut alors ajouter 10 creas de plus et reprendre le testing). Palier 2 : 300-400 EUR/j.

**5. ⚠️ Regle inverse et contre-intuitive : si les perfs se degradent apres une hausse, BAISSER le budget.** « Meta, son objectif, c'est que vous depensiez le plus sur sa plateforme — vous baissez le budget pour un coup de pression a Meta » [14:02]. Remplace le simple « ÷ 2 » mecanique.

**6. Plafond de creas** : ne pas depasser 5-10 creas dans la CBO de scaling tant que le budget est < 200-300 EUR/j, sinon Meta ne depense pas dessus. **Une crea ajoutee a une CBO deja scalee met 3-5 jours avant que Meta depense dessus** — d'ou l'usage pragmatique d'une campagne de testing separee (les deux options sont declarees valables).

**7. Definition operationnelle du winner** : **>= 40-50 EUR depenses + bon ROAS**. ROAS winner > 2 en general ; 1,50 acceptable si peu de creas ; 1,73-1,87 = « winner mais pas enorme ». Ne jamais couper une crea qui n'a depense que 5 EUR.

**8. Reperes de funnel** : ATC → paiement initie = **÷ 2** ; paiement initie → achat = **÷ 2** (soit ~25 % d'ATC → achat). 50 EUR/jour a 1 EUR de CPC ≈ 50 visiteurs/jour.

## ⭐ Precision : 8 ventes par AD SET, pas par crea (coaching 149)

Correction du seuil de bascule vers le scaling :

> « Je prefere attendre huit ventes — pas par crea, **par ad set**. Si tu n'as eu que trois ventes et que ca fait deux jours, il peut y avoir un peu de chance » [30:44].

Trois ventes ne prouvent rien statistiquement. C'est l'**ad set** qui doit cumuler 8 ventes.

## ⭐ Un levier DIRECT sur le CPM (coaching 149) — inedit

Technique non documentee ailleurs dans le corpus : lancer une **campagne objectif Interaction sur le `post_id`** de la crea deja rentable (ou sur une publication liee au produit). L'accumulation de commentaires et de likes fait **baisser les CPM au niveau du Business Manager entier**.

A n'activer que si les CPM ne redescendent pas d'eux-memes.

## ⚠️ Un CPM bas n'est pas un objectif en soi (coaching 149)

Arbitrage a comprendre : **CPM ↔ taux de conversion**. Les marches a CPM bas (Bresil cite) plafonnent rarement au-dessus de **2 % de conversion** ; l'Italie a des CPM et CPC chers mais **5 % de conversion** — le trafic y est bien plus qualifie.

**Si l'on est rentable, optimiser le CPM est une fausse priorite.** Un CPM a 24 EUR avec un ROAS de 2 est declare sain.

## Andromeda : minimiser le nombre de campagnes (coaching 149)

Regle par defaut : les nouvelles creas s'integrent **dans la CBO existante**, pas dans une nouvelle campagne. « Meta prefere, surtout avec Andromeda, quand tu as moins de campagnes, pour que tout soit mieux optimise » [1:29:57].

**Exception unique** : en scaling, quand des creas rentables **refusent de depenser** — la on multiplie les CBO (ou l'on repasse en ABO) pour les forcer. Le coach precise que son account manager Meta desapprouve cette exception, mais qu'elle est largement pratiquee. C'est la reconciliation de la tension notee plus bas sur les « CBO zombies ».

**Un pixel par SITE** — jamais par produit ni par marche. Changement de produit ou de pays : on garde le meme pixel.

## ⭐⭐ Etat le plus recent de la methode (24 avril 2026, coaching 153)

C'est la derniere session de la formation — elle **change plusieurs reglages**.

**1. Le pilotage en scaling se fait au BREAK-EVEN, pas au CPC.** Le CPC et le CPM restent la lecture du *testing* ; en scaling la regle est :

> Toute crea **qui a pris du spend** et reste **sous le break-even pendant ~3 jours consecutifs → on coupe.** Re-tri **toutes les 48-72 h**, ad set par ad set. Ne jamais « laisser Meta gerer ».

« Ca fait 3 jours, je suis BE sur ca — je ne peux pas lui donner du spend alors qu'il n'y a rien. Tu la coupes, et l'algo va distribuer ton budget differemment » [42:35]. Le seuil de ~30 EUR vaut donc **en testing**, et « 3 jours sous le BE » **en scaling** — les deux coexistent.

**2. Nouvelle option Meta : la CBO avec plancher de spend par ad set (« semi-ABO »).** On force **20 EUR minimum sur chaque crea** dans une CBO : on analyse et on coupe vite comme en ABO, tout en scalant dans une seule CBO comme Meta le prefere. **Verdict du formateur : « ca ne fait pas la diff »** — ABO classique et CBO-plancher sont interchangeables. Consequence : **cesser de traiter ABO vs CBO comme un axe de decision.** Reserve : forcer du spend dans une CBO deja rentable peut la perturber.

**3. Cadence d'injection des creas : 5-6 par jour, pas 15.** A ~70 EUR/jour de budget, en ajouter 15 d'un coup = elles ne prendront pas de spend. Il n'y a pas de ratio creas/budget fixe, mais un **debit d'injection**.

**4. Montee de budget : +20 %/jour tant que le compte reste au-dessus du break-even**, jour apres jour.

**5. Les « CBO zombies » sont validees explicitement en scaling** : les creas qui ne depensent pas — ou une crea a ROAS 3 plafonnee a 20 EUR/jour — se sortent dans une **CBO parallele** qui ne contient qu'elles, pour forcer le spend. « Quand tu scales, tu es oblige de faire ca. » ⚠️ Cela **contredit la regle « 1 campagne testing + 1 scaling max »** : en scaling on multiplie les CBO. Le formateur assume, son account manager Meta le lui reproche.

**6. Le descale est un levier tactique**, pas un repli : baisser le budget met « un coup de pression » a Meta, avec rebond constate le lendemain.

**7. Le TAM n'est jamais epuise — c'est la crea qui s'epuise.** Les audiences se renouvellent en continu ; la reponse a l'essoufflement est **de nouveaux contenus sur le meme angle**, pas un changement de marche.

**8. Palier avant d'ouvrir un 2e marche : 1 a 2 kEUR/jour** sur le premier.

**9. Logistique des la validation** : balance prepayee (~1 000 EUR) chez l'agent + **10-20 pieces en stock a l'entrepot** (sinon l'agent commande a l'usine a reception = 1-2 jours de plus).

## ⭐ Le chevauchement ABO/CBO qui tue le scaling (live 146) — le point le plus actionnable

Lancer la CBO de scaling **pendant que l'ABO tourne encore** fait **floper la CBO** sur certains Business Managers : les deux campagnes se disputent les memes encheres.

**Fix verifie sur leur propre produit interne** : **couper les ads gagnantes de l'ABO AVANT de lancer la CBO.** « Ensuite on a coupe les ads qui etaient bien dans notre ABO, puis on a lance la CBO, et la ca a pris » [1:00:02].

C'est la resolution de la regle conditionnelle notee ailleurs (« ne couper que si la CBO ne prend pas ») : mieux vaut couper d'emblee.

**Bascule instantanee de rentabilite** : couper toutes les pubs sans vente et ne garder que la ou les 1-2 rentables fait passer un compte de la perte au profit **sans rien changer d'autre**.

⚠️ **Piege de lecture** : un ROAS de **1,0 a 1,6 est une illusion** — « tu donnes 1 EUR a Meta, tu fais 1 EUR », mais **le cout d'envoi du produit n'est pas compte** → c'est une perte reelle. A croiser avec [[roas-breakeven]].

## Le fonds de roulement — la contrainte cachee du scaling (coaching 135)

**Les encaissements Stripe / Shopify Payments arrivent a J+7.** Consequence directe sur la vitesse de scaling :

> Si l'on depense 1 000 EUR/jour en pub et que l'on genere 2 000 EUR de CA, ces 2 000 EUR n'arrivent que **7 jours plus tard**. Chaque jour on avance 1 000 EUR de tresorerie — au bout d'un moment, « ca va bloquer ».

C'est une raison **structurelle** de scaler progressivement, independante de l'algorithme : ce n'est pas Meta qui limite, c'est la caisse. A croiser avec [[litiges-processeurs-de-paiement]] (versements J+7 puis J+3 avec l'historique).

## Regles transverses

- **Testing perpetuel en ABO** pendant tout le scaling (l'auteur depense ~7 kEUR/semaine rien qu'en testing de creas). Nouveaux ad sets gagnants → les ajouter a la CBO existante **seulement si elle a <= 3 ad sets**, sinon **nouvelle CBO a 200 EUR/j**. Plusieurs CBO en parallele = normal.
- **Juger une crea au nombre d'ACHATS, pas au seul ROAS** : 17 achats a ROAS 6,5 vaut mieux qu'1 achat a ROAS 8.
- **Extension d'audience** d'une crea gagnante : la dupliquer dans de nouveaux ad sets (broad, interets varies, tranches d'age, genre). Si elle marche partout → potentiel de scaling enorme. Les interets restent efficaces ici (contradiction avec le broad-only du testing, conservee).
- **Scaling horizontal** : dupliquer le funnel gagnant sur d'autres marches early ([[cross-market-duplication]]).
- Facebook **sous-trace** : des ventes reelles manquent au reporting. Optimiser la **marge, pas le CA** ; AB tester les offres a chaque nouveau produit.
- « Ce qui est dangereux, c'est de melanger cette strategie avec une autre — suivez une strat » (092, [06:48]).
- ⚠️ 💸 GATE BUDGET : toute hausse de budget exige l'OK explicite de l'utilisateur avec le montant.

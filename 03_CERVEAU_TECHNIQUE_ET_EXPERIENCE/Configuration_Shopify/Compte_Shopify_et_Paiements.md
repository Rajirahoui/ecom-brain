---
type: methode
title: Compte Shopify & paiements — plan, domaine, TVA, processeurs
cerveau: TECHNIQUE
updated: 2026-08-12
tags: [shopify, plan, domaine, tva, paiement, conformite]
---

# 🏦 Compte Shopify & paiements

> **Mission.** Les décisions de compte qui se prennent une fois et coûtent cher à défaire : plan, domaine, paramétrage fiscal, processeurs de paiement.
> **Entrées** : `00_CERVEAU_MERE/01_Constantes_Operateur` §1 (entité juridique), marché visé.
> **Sortie** : un compte configuré, un domaine détenu en propre, une TVA correctement paramétrée, des processeurs qui ne sautent pas au premier pic.
> **Hub du cerveau** : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]].

---

## 1. Choix du plan

| Plan | Quand |
|---|---|
| **Basic** | au lancement — aucune limitation réelle pour lancer et faire ses premières ventes |
| **Growth** | dès qu'un associé ou un assistant a besoin d'un accès employé |
| **Advanced** | à **comparer régulièrement** quand le volume monte : au-delà d'un certain CA, la baisse des frais par commande le rend moins cher que le Basic |
| **Plus** | inutile dans la quasi-totalité des cas. Son seul avantage réel est la personnalisation du checkout, et le checkout natif est déjà optimisé |

Source : `wiki/sources/2026-08-12-guide-rayecom-free-debutant`, label `asserted`.

## 2. TVA — le point où une source se trompe et où ça coûte cher

> [!danger] Correction d'un conseil dangereux
> La source affirme que « **Shopify prélève automatiquement une taxe** sur chaque commande » et explique comment « la **désactiver** » en basculant en *Manual Tax* (`wiki/sources/2026-08-12-guide-rayecom-free-debutant` §5.A) `asserted`. **La formulation est fausse et le conseil, appliqué tel quel, est un risque fiscal.**
>
> - Ce que Shopify facture n'est **pas une taxe** : c'est un **frais de service** pour le calcul automatisé des taxes.
> - Basculer en manuel **n'annule aucune obligation**. La TVA reste due sur chaque vente.
> - En manuel, **c'est toi qui saisis les taux**. Un taux faux ou manquant = TVA sous-collectée = redressement, pas économie.
>
> La bascule en manuel peut être un choix légitime — pour maîtriser ses taux ou éviter un frais de service — **à condition** de configurer correctement chaque pays de vente et de savoir ce qu'on fait. Elle ne se fait jamais « pour arrêter que Shopify prélève ».

Ce qui est vrai et non négociable pour le marché FR/EU : **prix TTC affichés**, TVA applicable selon le régime de l'entité (franchise en base ou non), et régime OSS à vérifier dès que les ventes vers d'autres pays de l'UE dépassent les seuils. Le régime réel figure dans `00_CERVEAU_MERE/01_Constantes_Operateur` §1 — il ne se devine pas ici.

## 3. Nom de domaine

**Acheter chez un registrar externe**, pas chez Shopify : plus de flexibilité et de contrôle sur le domaine, qui reste transférable.

> [!warning] Le motif « anonymat » est à écarter
> La source recommande un `.com` notamment parce qu'il « préserve ton anonymat, contrairement aux extensions nationales où les informations du propriétaire sont plus facilement accessibles » (`wiki/sources/2026-08-12-guide-rayecom-free-debutant` §5.A) `asserted`.
>
> **Ce motif est incompatible avec l'obligation d'identification.** Un store FR/EU doit publier des mentions légales nommant l'éditeur : raison sociale, forme juridique, SIREN, TVA, adresse, directeur de publication. Merchant Center le vérifie aussi et suspend les comptes dont les informations professionnelles sont insuffisantes.
>
> Choisir un `.com` reste défendable — reconnaissance universelle, extension neutre si l'on vise plusieurs marchés européens, pas de pénalité de conversion constatée. **Jamais pour se cacher.**

Un `.fr` est parfaitement viable sur un marché français. Le choix se fait sur la stratégie de marché, pas sur la visibilité du propriétaire.

## 4. Processeurs de paiement

Le cashflow s'arrête avec eux. Un blocage peut geler des fonds plusieurs mois.

**Combinaison de référence : Shopify Payments + PayPal** — la plus stable et la plus simple à maintenir au lancement comme en scaling (source: `wiki/sources/2026-08-12-guide-rayecom-free-debutant`) `asserted`.

| Règle | Pourquoi |
|---|---|
| **Ne pas scaler brutalement** si le processeur a moins de **3 à 6 mois** d'ancienneté | une croissance soudaine déclenche des vérifications automatiques et peut entraîner un blocage |
| **Préserver ses comptes** | se faire bloquer Shopify Payments, PayPal et Stripe simultanément met dans une situation très difficile à défaire |
| **Le délai d'encaissement conditionne la trésorerie** | on avance publicité, produit et livraison **avant** d'encaisser ; le décalage va de quelques jours à plusieurs semaines selon le processeur |

> [!important] Ce qui déclenche vraiment les blocages
> Les vérifications automatiques regardent la croissance, mais les blocages durables viennent surtout des **litiges et des remboursements**. Or ceux-ci descendent presque toujours d'une cause en amont : délai non tenu, produit non conforme à la description, promesse invérifiable. Le meilleur outil de protection du processeur n'est pas une astuce de paramétrage, c'est le gate — voir `00_CERVEAU_MERE/04_Conformité HALAL`.

## 5. Thème — ce qui compte et ce qui n'en vaut pas la peine

Le thème « n'est pas là que se gagne ou se perd une vente » (source, `asserted`). Critères : rapide, épuré, cohérent avec la direction artistique du BRIEF, **sans exiger une dizaine d'applications** pour fonctionner.

Deux limites à poser sur la génération de sections assistée par IA, que la source recommande depuis une capture d'écran de concurrent :

1. **Périmètre** — la source déconseille elle-même de coder à la main le panier et les bundles, où une application évite les régressions. Cohérent avec l'échelle de décision de [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Integrations_Apps]].
2. **Propriété** — reprendre une **structure** est légitime, reproduire une mise en page, des visuels ou des textes ne l'est pas. Le gate interdit la contrefaçon, et une section clonée pixel par pixel n'est pas un format, c'est une copie.

L'écriture du code elle-même : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid]].

## 6. Definition of done

- [ ] Plan choisi, et date de revue du comparatif Advanced posée.
- [ ] Domaine acheté chez un registrar externe, au nom de l'entité — pas pour la masquer.
- [ ] TVA paramétrée pour **chaque** pays de vente, régime confirmé, prix affichés TTC.
- [ ] Mentions légales publiées et cohérentes avec les données du registrar et du compte.
- [ ] Shopify Payments + PayPal actifs, plafond de montée respecté sur les 3 à 6 premiers mois.
- [ ] Délai d'encaissement du processeur connu et intégré au plan de trésorerie.

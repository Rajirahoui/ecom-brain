---
type: methode
title: CRO — panier, A/B tests, lecture du parcours
cerveau: TECHNIQUE
updated: 2026-08-12
tags: [cro, panier, ab-test, clarity, conversion, marge]
---

# 🧪 CRO — panier, A/B tests, parcours

> **Mission.** Faire monter la conversion et la marge par visiteur **sans toucher aux campagnes** : optimiser le panier, décider par test valide, et regarder ce que les visiteurs font réellement.
> **Entrées** : store en ligne avec du trafic, COGS par offre, `BRIEF NICHE` § 4 (offre).
> **Sortie** : un panier instrumenté, des tests concluants, une liste d'optimisations classée par impact observé.
> **Hub du cerveau** : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]].

---

## 1. Le panier — quatre leviers, dont un interdit

| Levier | Ce qu'il fait | Statut ici |
|---|---|---|
| **Barre de progression** | montre ce qu'il manque pour débloquer un avantage réel : livraison offerte, cadeau, palier | **licite** — le seuil existe vraiment, le client peut l'atteindre |
| **Bumps** | produits complémentaires proposés dans le panier, au moment où la résistance est la plus basse | **licite** — à condition que le produit soit pertinent |
| **Badges de réassurance** | garantie, paiement sécurisé, livraison — en haut du panier et sous le bouton de validation | **licite si vrai.** Un badge « avis clients » sur un store sans avis est un mensonge |
| **Compte à rebours de 5 à 10 min** | crée l'urgence pour réduire l'abandon | ❌ **interdit** |

> [!danger] Le timer de panier est une fausse urgence
> La source le recommande explicitement — « un compte à rebours affiché en haut du panier… durée recommandée 5 à 10 minutes » (`wiki/sources/2026-08-12-guide-rayecom-free-debutant` §6.C) `asserted`. **Le panier n'expire pas** à la fin du compteur : rien ne se passe, le prix ne change pas, le stock ne part pas. C'est un mensonge affiché, interdit.
>
> **Ce qui remplace, et qui marche** : la barre de progression vers un seuil réel. Elle crée exactement la même tension — « il me manque 8 € pour la livraison offerte » — mais elle est **vraie**, et elle augmente le panier au lieu de simplement l'accélérer.

## 2. A/B tests — la méthode, et la métrique que presque tout le monde rate

### Ce qui n'est pas un test

Changer un élément, laisser tourner quelques jours, comparer à la semaine précédente. Les conditions ne sont jamais identiques d'une semaine à l'autre : jours fériés, fluctuations de CPM, fêtes commerciales, saisonnalité du trafic. Ce protocole ne produit **aucune** donnée exploitable.

### Ce qu'est un test valide

- deux versions de la même page ou du même élément ;
- affichées **simultanément** à deux groupes ;
- sur **le même trafic**, pendant plusieurs jours.

**Volume minimum cité : 500 ventes par variante** avant d'analyser (source, `asserted`).

**Fiabilité** — score Z, seuil **1,96** pour 95 % de confiance :

```
Z = (p₁ − p₂) / √( p(1−p) · (1/n₁ + 1/n₂) )

p₁, p₂ = taux de conversion des variantes A et B
p      = taux de conversion moyen combiné
n₁, n₂ = nombre de visiteurs par variante
```

En dessous de 1,96, l'écart observé peut venir du hasard : on ne conclut pas, on prolonge ou on abandonne le test.

### La métrique de décision : marge nette par visiteur

> [!important] Ni le taux de conversion, ni le CA par visiteur
> Deux offres peuvent produire le même chiffre d'affaires par visiteur avec des marges très différentes, selon la répartition des bundles vendus, les réductions appliquées et le COGS moyen de chaque offre.

Exemple donné par la source (`asserted`) :

| Variante | Conversion | Panier moyen | **Marge nette / visiteur** |
|---|---|---|---|
| A | 3,0 % | 40 € | 1,10 € |
| B | 2,6 % | 52 € | **1,40 €** |

**B convertit moins et gagne quand même.** C'est elle qu'on scale.

Le calcul suppose un **COGS moyen pondéré par offre**, en tenant compte de la répartition réelle des ventes entre bundles — même mécanique que celle utilisée côté média dans `05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/Strategies_Achat_Media/Regles_Scaling_et_Budgets` § 2 bis. Les deux cerveaux doivent utiliser **la même pondération**, sinon ils prennent des décisions contradictoires sur les mêmes données.

## 3. Regarder avant d'optimiser

**Microsoft Clarity** (gratuit) enregistre le parcours : où les visiteurs cliquent, où ils s'arrêtent, où ils partent.

La lecture est directe : **un fort taux de sortie sur une zone désigne l'élément à corriger**, et donc ce qu'il faut tester ensuite.

| Ce qu'on observe | Ce que ça désigne |
|---|---|
| décrochage sur les images produit | les visuels ne convainquent pas ou chargent mal |
| décrochage sur le bloc bundle | l'offre est illisible ou pas assez évidente |
| décrochage au panier | frais, délai ou friction de paiement |

L'ordre est **observer → tester → décider**, jamais tester au hasard. Un A/B test coûte du trafic ; le lancer sans hypothèse issue d'une observation, c'est dépenser du volume pour rien.

## 4. Vitesse

Trois causes couvrent l'essentiel (source, `asserted`) : **trop d'applications** installées, chacune chargeant ses scripts ; **images non compressées** — une image de 5 Mo sur une fiche produit suffit à dégrader le chargement ; **thème mal optimisé**, trop d'éléments dynamiques.

Méthode complète, budget de poids et mesure : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Optimisations_Vitesse_et_Mobile]].

## 5. Landing pages

Aucun format n'est supérieur : page de collection, landing classique, listicle, advertorial, quiz. Le bon format dépend du **niveau de conscience** du prospect et de l'émotion créée par la publicité juste avant — donc du `BRIEF NICHE` § 2, pas d'un template.

S'inspirer de ce que les concurrents qui scalent ont validé est légitime **au niveau de la structure**. Reproduire une mise en page, des visuels ou des textes ne l'est pas.

## 6. Anti-patterns

1. **Timer de panier** ou tout compteur qui ne décompte rien de réel.
2. **Badge « avis clients »** sur un store qui n'a pas d'avis.
3. **Conclure un A/B test** sous 500 ventes par variante ou sous un score Z de 1,96.
4. **Décider sur le taux de conversion** au lieu de la marge nette par visiteur.
5. **Tester sans hypothèse** issue d'une observation de parcours.
6. **Pondérer différemment** de ce que fait le cerveau META sur les mêmes bundles.
7. **Comparer une semaine à l'autre** en appelant ça un test.

## 7. Definition of done

- [ ] Panier instrumenté : barre de progression vers un seuil réel, bumps pertinents, badges vrais. **Zéro compteur.**
- [ ] Clarity installé, zones de décrochage relevées avant tout test.
- [ ] Chaque test a une hypothèse écrite, deux variantes simultanées, un volume cible et un score Z calculé.
- [ ] Décision prise sur la **marge nette par visiteur**, avec le COGS moyen pondéré par offre.
- [ ] La pondération utilisée est identique à celle du cerveau META.

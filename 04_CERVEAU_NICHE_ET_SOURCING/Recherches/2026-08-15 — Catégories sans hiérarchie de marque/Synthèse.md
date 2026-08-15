---
type: recherche
title: Recherche produit 2026-08-15 — catégories sans hiérarchie de marque
cerveau: NICHE
updated: 2026-08-15
tags: [recherche-produit, vivier, rejet]
---

# 🔍 Recherche du 2026-08-15 — catégories sans hiérarchie de marque

> [!danger] Verdict de campagne : **5 candidates instruites, 5 rejets**
> Le correctif de la campagne 1 a fonctionné — et un second mur, jamais écrit, attendait derrière.

**Tout le détail chiffré est dans `Recherche.xlsx`** : sept onglets, chaque prix daté et attribué à son marchand. Cette note ne porte que le raisonnement.

**Critères en vigueur pour cette campagne** : volume tête ≥ 15 000/mois FR · marge nette 45-65 % du PV HT · panier 100-300 € TTC · prix de vente 5 % sous la médiane · **≤ 15 kg, gabarit Colissimo** · sourcing AliExpress Choice · ≥ 15 références · angle marketing écrit · gate HALAL.

**Critère de construction du vivier** : l'**absence de hiérarchie de marque**, en remplacement du prix qui avait piloté la campagne 1.

## Les six verdicts

| Candidate | Tête relevée | Verdict | Ce qui l'a tuée |
|---|---|---|---|
| Traitement de l'air — **purificateur** | « purificateur d'air » **33 100**/mois, transactionnel, difficulté 29 | **STOP** | Coefficient **×1,78** pour un plancher à ×2,5 · marge nette **28,5 %** pour un plancher à 45 % · l'unité AliExpress comparable coûte 61,39 € quand la France vend déjà du Philips à 69,99 € et du Xiaomi à 79,19 € |
| Traitement de l'air — **déshumidificateur** | « déshumidificateur » **74 000**/mois, transactionnel, difficulté 34 | **STOP** | Coefficient **×1,23**, marge nette **1,2 %** · le **même SKU** (HUMILABS OL20-BD068CF) est à 133,90-147,21 € sur AliExpress et à **79,99 € chez Darty** |
| Rangement d'atelier | « servante d'atelier » **27 100**/mois, commercial, difficulté **13** | **STOP** | Le meilleur profil de recherche de la campagne, tué par le **poids** : 30 à 60 kg, hors Colissimo. Les têtes légères de la famille sont sous le plancher — « rangement atelier » 2 400, « armoire atelier » 1 300 |
| Aquariophilie | « aquarium » **135 000**/mois, **informationnel**, difficulté **80** | **STOP** | Du volume qui ne s'achète pas · la tête transactionnelle « meuble aquarium » ne fait que 5 400/mois |
| Bureau assis-debout | non relevé (Ubersuggest en 504) | **STOP** | **45 €** de port sur 45-55 kg, 23 points de marge nette |
| Poulailler / petit élevage | non relevé (Ubersuggest en 504) | **STOP** | Hors gabarit, **32 €** de port = 23,5 % du prix de vente HT |

**Écartée sans instruction** : culture indoor / hydroponie — elle cochait tous les critères économiques, mais le marché est massivement adossé à la culture du cannabis. À rouvrir seulement sur décision de Raji.

## Ce que la campagne a démontré

**Le correctif a marché.** Le test de marque de la campagne 2 — écart de prix sur SKU identique chez trois revendeurs indépendants — a bien fait son travail : sur le Levoit Core 300S Pro, six revendeurs indépendants s'écartent de **22 %** (149,99 € chez Darty, 153,44 € chez Kaufland, 154,49 € chez Galaxus, 179,99 € chez Conrad, 182,42 € à la Fnac, 183,29 € chez Cdiscount), là où le Deeper de la campagne 1 tenait **0,3 %**. Aucun prix imposé, marché formellement ouvert. **Ce n'est donc pas le même échec que la campagne 1.**

**Le second mur.** Une catégorie déjà importée **en conteneur** par la distribution française ne peut pas être sourcée **à l'unité**. IKEA, Leroy Merlin (marque EQUATION), Cdiscount et Lidl y vendent leur marque propre ; les marques chinoises — Xiaomi, Midea, Comfee, Dreame, Hisense, TCL — y vendent en direct. Leur prix de gros au conteneur bat notre prix d'achat à la pièce, et le résultat se lit sur l'étiquette : **79,99 € chez Darty pour un appareil qu'AliExpress facture 135 € l'unité**.

Formulé en règle, c'est le **test du plancher de détail**, désormais inscrit dans `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` : comparer le prix AliExpress à l'unité à la plus basse offre française neuve du même type ; si AliExpress est au-dessus, la catégorie est fermée. Deux minutes, avant toute instruction. Il aurait tué les deux branches du traitement de l'air avant le relevé de prix.

**Troisième enseignement, moins spectaculaire et plus coûteux** : trois candidates sur six sont mortes sur un critère qui se vérifie en cinq minutes — deux sur le **poids**, une sur l'**intention**. Elles ont pourtant consommé des instructions complètes.

## Ce qui en est sorti

Deux règles écrites au cerveau le soir même :

1. **Le test du plancher de détail** (`Epreuve_Economique_Amont`, § 5) — troisième filtre en tête d'entonnoir, après le poids et l'angle.
2. **L'intention avant le volume** (`Criteres_Volumes_et_Intention`, § 4 et § 5 bis, décision de Raji) — on n'instruit que des têtes `Commercial` ou `Transactional` ; `Informational` sort quel que soit le volume. Le champ est rendu par Ubersuggest dans le même appel que le volume, le filtre est donc gratuit.

## Ce qui n'a pas pu être vérifié

- **Volumes du bureau assis-debout et du poulailler** : Ubersuggest a répondu `504 Gateway Time-out` en fin de session. Sans effet sur le verdict — les deux étaient déjà mortes sur le gabarit.
- **Ratio grappe ÷ tête** : non calculé. Seules les têtes ont été relevées. À reprendre en campagne 3 : c'est lui qui dit si une tête est isolée ou portée par une traîne.
- **Badge Choice** non confirmé fiche par fiche (la vitrine de recherche ne l'expose pas de façon fiable), **délais fournisseurs** vus sur quelques fiches seulement, **lignes de base Google Trends** non relevées. Les trois tombent après le mur économique, qui se referme avant eux.

## Note de méthode

Tous les chiffres de cette campagne ont été relevés **au navigateur** (Google Shopping FR, AliExpress FR) et sur Ubersuggest en localisation France. La première tentative de relevé par recherche web indirecte a été arrêtée par Raji : elle rendait des fourchettes de comparateurs, pas des offres datées. La consigne est reprise dans la mémoire de session.

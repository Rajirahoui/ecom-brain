---
type: concept
title: Payment terms
aliases: [Conditions de paiement, Termes de paiement, Acompte et solde, 30/70, Paiement différé fournisseur, Crédit fournisseur, PI PO CI, Arrhes, Arbun]
topics: [[[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [NICHE, MERE]
relations:
  - {type: permet, target: "[[Contrôle qualité tiers]]"}
  - {type: complète, target: "[[Prestataire et sous-traitance]]"}
created: 2026-08-27
updated: 2026-08-27
tags: [ecom, concept, sourcing, paiement, tresorerie, stock]
---

# Payment terms

## Définition synthétique

La répartition du paiement d'une commande fournisseur dans le temps : ce qu'on verse à la commande, ce qu'on verse après production, et ce qu'on peut différer au-delà de la réception.

C'est le levier de trésorerie le plus lourd du passage en stock — et il ne s'achète pas, il se gagne avec la relation.

## Points importants

- **L'escalier se monte, il ne se demande pas.** Départ à 30/70, puis les paliers s'obtiennent à mesure que la confiance s'établit. La source ne donne **aucun critère mesurable** pour passer d'un palier au suivant : « avec la confiance ».
- ⭐ **Au dernier palier, la marchandise est vendue et encaissée avant d'être payée.** C'est ce que le dropshipping ne permet pas : « vous avez tous les avantages du stock, mais vous payez 2-3 mois après ».
- **Le solde impayé est un levier, pas seulement un délai** — il est ce qui rend opposable le [[Contrôle qualité tiers]] et les clauses de la PO. Payer 100 % d'avance rend le contrat déclaratif.
- **Les arrhes (`arbun`) sont un mécanisme distinct** : une somme versée d'avance que le prestataire conserve si le contrat est annulé. Licites sous conditions — délai fixé, hors vente de type Salam.
- **Ce que l'ouverture ne couvre pas** : l'échéance négociée se tient à la date convenue. Le retard délibéré n'en fait pas partie.
- ⭐⭐ **Un service différé se paie licitement à crédit, contrairement à la marchandise.** L'analogie avec [[Bai Salam]] ne tient pas sur une prestation qui s'exécute dans la durée : service différé et paiement échelonné coexistent, à condition que le prestataire soit identifié. Couvre les transitaires, sociétés de contrôle qualité et agences. (source: [[wiki/sources/2026-08-27-la-meute-app-fiqh-ijara-louage-et-location]] @00:02:05) — `asserted`
- **L'acquittement des droits borne l'escalier par le haut** : les salaires se paient à échéance et les dettes se remboursent dès qu'on en a la possibilité. Le non-remboursement d'une promesse est qualifié durement — « commence à avoir les caractéristiques d'un hypocrite » (Bukhari et Muslim). (source: [[wiki/sources/2026-08-27-la-meute-app-fiqh-zakat-du-commercant]] @00:07:42) — `cited`

## Méthodes

**L'escalier**, dans l'ordre où il se gagne :

`30 / 70` → `20 / 80` → `10 / 90` → `100 % en fin de production` → `70 % fin + 30 % à un mois` → `50 / 50` → **`100 % à 60 jours après réception`**

**La chaîne documentaire qui l'encadre** :

| Document | Émis par | Contenu | Moment |
|---|---|---|---|
| **PI** — proforma invoice | l'usine | produits, quantités, prix unitaire, **incoterm**, payment terms, **lead time** | se valide **avant le premier acompte**, à la fin de la négociation |
| **PO** — purchase order | l'acheteur | reprend la PI **et y ajoute ses clauses** : pénalité de retard, remplacement des défectueux, **obligation de signaler tout changement de matière** | signée et tamponnée par l'usine |
| **CI** — commercial invoice | l'usine | la facture finale | **archivée à chaque commande** — preuve d'achat opposable à un processeur de paiement |

## Chiffres

- Départ **30 % d'acompte / 70 % après contrôle qualité** — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-06-11-commander-et-securiser]] @00:05:05)
- Palier maximal observé : **100 % à 60 jours après réception du stock** — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-06-11-commander-et-securiser]] @00:06:39)
- Le 30/70 **borne la perte maximale à 30 %** de la production en cas de défaillance de l'usine — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:03:20)

## Contradictions / points de vue

- **Aucune contradiction entre sources.** Une question relevait du gate et **elle est tranchée** : `00_CERVEAU_MERE/04_Conformité HALAL` § 6 impose le paiement intégral à la commande, mais **dans la transaction où nous sommes vendeurs** (modèle Salam, client acheteur). L'achat auprès du fournisseur est une transaction distincte — arbitrage de Raji du 2026-08-27, le paiement différé y est autorisé.
- **Effet de calcul non prévu par cet arbitrage** : une dette fournisseur non encore payée **se soustrait de l'assiette de zakat** (cf. [[Zakat commerciale]]). L'escalier a donc une conséquence comptable, pas seulement de trésorerie.
- **Limite de la source** : aucun palier n'est adossé à un critère mesurable — ni nombre de commandes, ni signal. Chaque dossier de niche écrit le palier obtenu et sa date, rien de plus.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-06-11-commander-et-securiser]] @00:06:39 — l'escalier complet.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-06-11-commander-et-securiser]] @00:07:41 — la chaîne PI → PO → CI.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:02:21 — le solde impayé comme levier.
- [[wiki/sources/2026-08-27-la-meute-app-fiqh-ijara-louage-et-location]] @00:12:10 — les arrhes (`arbun`) et leurs conditions.
- [[wiki/sources/2026-08-27-la-meute-app-fiqh-ijara-louage-et-location]] @00:02:05 — le régime du service différé, distinct de celui de la marchandise.
- [[wiki/sources/2026-08-27-la-meute-app-fiqh-zakat-du-commercant]] @00:07:42 — gravité du non-remboursement, obligation de payer dès que possible.
- [[wiki/sources/2026-08-27-la-meute-app-fiqh-ethique-et-transparence-salam]] @00:16:00 — salaires payés à échéance.

## Concepts liés

- [[Contrôle qualité tiers]] — `permet` : c'est le solde non versé qui rend le contrôle opposable.
- [[Négociation fournisseur]] — voisinage : l'escalier est ce que la négociation obtient.
- [[Zakat commerciale]] — voisinage : une dette fournisseur se soustrait de l'assiette.
- [[Prestataire et sous-traitance]] — `complète` : le crédit de service et les arrhes y ont leur régime propre.
- [[Bai Salam]] — voisinage : le paiement intégral vaut côté vente, pas côté achat fournisseur.

---
type: concept
title: Taux de conversion
aliases: [Conversion rate, CVR, Taux de transformation]
topics: [[[Acquisition payante]]]
cerveaux: [TECHNIQUE, CREATION, INTENTION]
knowledge_domain: ecommerce
relations: []
created: 2026-08-11
updated: 2026-11-08
tags: [cro, metrique, conversion, google-shopping]
---

# Taux de conversion

## Définition synthétique

Le taux de conversion est la part des visiteurs qui achètent : conversions / clics (ou / sessions selon l'outil). C'est la mesure de sortie de **la page et de l'offre**, là où le [[ROAS]] mesure le rendement du média et le [[CPC]] son coût d'entrée. Sa lecture est piégeuse pour une raison simple : c'est un ratio, donc il ne veut rien dire tant que le dénominateur est petit. Un taux calculé sur vingt clics n'est pas une information, c'est du bruit.

## Points importants

- **Le format d'annonce déplace le taux.** Shopping convertirait mieux que le réseau de recherche parce que l'internaute voit l'image, le titre et le prix **avant** de cliquer : il arrive en sachant à quoi s'attendre (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:04:44) `asserted`. La qualification se fait donc en amont du clic, pas seulement sur la page.
- **Le canal aussi.** L'auteur déduit des taux supérieurs sur Google par rapport à Meta/TikTok/Snapchat, au motif que le client vient chercher le produit au lieu d'être interrompu — **sans donner de mesure** (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:02) `asserted`. Voir [[Demande existante vs interruption]].
- **Il ne se lit jamais seul.** Croisé avec le nombre de conversions, la dépense et le ROAS, il oriente l'arbitrage ; isolé, il fait couper des produits qui n'avaient pas de volume — voir [[Règle de coupe]].
- **Ce qu'il mesure vraiment est en aval du clic** : clarté de la page produit, crédibilité de la marque, prix, frais et délai affichés, friction du checkout. C'est la matière du cerveau TECHNIQUE et du cerveau CRÉATION, pas du média.

> [!warning] Ligne licite / ligne interdite (gate HALAL)
> - **Licite** : monter le taux par une page plus claire, une offre réellement meilleure, un prix honnête, un délai vrai et tenable, une preuve authentique, moins de friction au paiement.
> - **Interdit** : le monter par une fausse urgence, une fausse rareté, un compteur inventé, un prix barré fictif ou des avis fabriqués. Voir `00_CERVEAU_MERE/04_Conformité HALAL` — un point de conversion gagné par un mensonge est un point nul.
- ⭐⭐ **97 à 99 % des clics payés ne convertissent pas** — corollaire direct d'un taux de 1 à 3 %. « 99 % du trafic pour lequel vous payez, vous ne le rentabilisez pas. » Même rentable, une campagne laisse l'essentiel du budget sans retour : c'est ce qui justifie [[Retargeting]] et [[Lead magnet]]. (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:01:15) — `asserted`
- **Un lecteur d'article de blog n'est pas chaud** : il compare, il réfléchit, et la plupart repartent. Sans point de capture, « on a une visite en plus, et c'est tout ». (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:02:42) — `asserted`
- Sur une page produit, l'essentiel du pouvoir de conversion se joue au premier écran (images et bloc d'achat) ; plus l'acheteur doit réfléchir, plus la conversion baisse, la décision est quasi inconsciente. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § cro-pdp § principes)


## Méthodes

1. **Ne pas lire un taux sous un volume de clics suffisant.** Le trier par clics décroissants avant toute analyse.
2. **Séparer les deux étages** : ce qui se joue avant le clic (format, image, titre, prix affiché) et après (page, offre, checkout). Un taux faible ne dit pas lequel des deux est en cause.
3. **Comparer à soi-même, pas à un standard.** Les taux publiés varient trop selon niche, panier moyen et canal pour servir de repère.
4. **Vérifier le suivi avant de conclure.** Un pixel désynchronisé produit un taux faussement bas — voir [[Suivi de conversion]].

## Chiffres

- 1,2 % — taux de conversion lu à l'écran sur un produit réel (71 € de dépense, 125 clics, ROAS 0,63) — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:47:12). Valeur d'illustration sur une seule référence, pas un repère de marché.
- Tunnel sain : ajout au panier **8-10 %** → paiements atteints **4 %** → conversion **2 %** — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement]] @00:04:15)

### Ce dont il dépend, au-delà du site (2026-08-27)

⭐⭐ **Un taux de conversion ne se lit jamais globalement** — les analytics agrègent toutes les sources et tous les produits. Il dépend d'au moins cinq variables extérieures au site :

- la **qualité du trafic**, donc l'acquisition ;
- le **prix** — « une boutique qui vend des produits très chers aura un taux beaucoup plus faible » ;
- le **marché et la profondeur du besoin** — plus le besoin est urgent, plus le taux monte ;
- l'**autorité de la marque** (parutions presse, notoriété) ;
- le **cycle d'achat**, avec une gradation nette : découverte < retargeting < email capturé < client fidélisé.

S'y ajoutent l'**appareil** — le taux est souvent **deux fois plus élevé sur ordinateur que sur mobile**, moins d'attention disponible sur téléphone — et la **période** (soldes, fin d'année, météo selon la niche).

⭐⭐ **Corollaire contre-intuitif : plus le trafic augmente, plus le taux baisse.** On dilue le cœur d'audience et on fait venir des utilisateurs moins qualifiés, qui demandent plus d'éducation. **Une baisse de taux pendant une montée en trafic n'est pas un signal d'alerte.** C'est le pendant CRO du « gagner des positions et perdre des impressions » côté SEO : un indicateur se dégrade sans qu'il y ait de défaut.

**Conséquence pour les seuils du vault** : le barème du SHIP GATE (8-10 % → 4 % → 2 %) oriente la recherche d'un défaut, il ne prononce pas de verdict — un store à panier élevé qui convertit à 1 % n'est pas nécessairement défaillant (source: [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-10-15-build-tests-et-conversion]] @00:01:40) `asserted`.

⭐ **« Les fondations dépassent les fonctionnalités »** — proposition de valeur, bénéfices, angle, visuels produit, offre passent avant tout ce qui est « gadget et parasite le e-commerce, surtout quand on débute et qu'on a l'impression que tout est important » (@00:03:14) `asserted`.
- **97 à 99 %** des clics payés ne convertissent pas — 2026-03 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:01:15)

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:02 — taux supérieurs affirmés sur Google face aux canaux d'interruption, sans mesure.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:04:44 — pourquoi Shopping qualifie avant le clic.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:47:12 — taux observé sur un produit réel pendant l'arbitrage.
- [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:01:15 — la part du trafic payé qui ne convertit jamais.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § cro-pdp § principes : premier écran et charge cognitive.


## Concepts liés

- [[ROAS]] — voisinage : le taux de conversion est l'un des deux facteurs du ROAS, l'autre étant le [[CPC]].
- [[Suivi de conversion]] — voisinage : l'instrument qui produit le numérateur ; mal posé, il fausse tout.
- [[Google Shopping]] — voisinage : format qui qualifie le visiteur avant le clic.
- [[Demande existante vs interruption]] — voisinage : l'explication avancée pour l'écart de taux entre canaux.
- [[Règle de coupe]] — voisinage : le taux entre dans la décision de couper, baisser ou laisser tourner.
- [[Retargeting]] — voisinage : explique pourquoi la population reciblée convertit mieux.

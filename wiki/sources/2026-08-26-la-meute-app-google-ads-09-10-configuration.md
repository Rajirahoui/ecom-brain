---
type: source
title: "La Meute (app) — Google Ads 9 et 10 : Configurer le compte et la balise de conversion"
created: 2026-08-26
updated: 2026-08-26
tags: [google-ads, la-meute, merchant-center, shopify, balise-de-conversion, gtm]
sources: "[[raw/transcripts/2026-08-14-la-meute-13-13-google-ads-06-6-configurer-google-ads]]"
auteur: "Bilal (La Meute) — intervenant du module Google Ads"
publie: 2026-02
duree: 00:17:55
conflit_interet: "formateur vendant l'accès à sa communauté"
---

# La Meute (app) — Google Ads 9 et 10 : Configurer le compte et la balise de conversion

## Résumé

Les deux leçons de mise en place, **reprises à l'identique**. Elles sont purement procédurales, mais portent deux points que le vault doit connaître avant son premier build : le rôle de l'application Google & YouTube dans le flux Shopify → Merchant Center, et la criticité de la balise de conversion.

Autre source : [[raw/transcripts/2026-08-14-la-meute-13-13-google-ads-07-7-configurer-balise-de-conversion]]

## Claims

- **[Config 00:00:19]** `asserted` — **L'application Shopify « Google & YouTube » est indispensable** : c'est elle qui envoie le flux Shopping au Merchant Center et connecte le compte Google Ads à Shopify. → concepts: [[Merchant Center]], [[Shopify]], [[Timeline GMC vers Ads]]
- **[Config 00:00:44]** `asserted` — **Créer le compte Google Ads sur un compte Google professionnel**, jamais sur un compte personnel. → concepts: [[Google Ads]]
- **[Config 00:01:02]** `asserted` — **Le Merchant Center vérifie les produits du flux** et signale les erreurs — c'est lui qui bloque un produit non conforme, cause n°2 de non-diffusion identifiée dans la leçon 16. → concepts: [[Merchant Center]]
- **[Balise 00:00:00]** `asserted` — ⭐ **Une balise de conversion mal installée fait remonter de mauvaises informations, donc Google Ads s'optimise mal.** C'est présenté comme une étape primordiale à la réussite des campagnes. → concepts: [[Suivi de conversion]], [[Google Ads]]
- **[Balise 00:00:29]** `asserted` — Procédure : coller le bloc fourni dans le thème et ne changer que la ligne portant l'identifiant `GTM-…`. → concepts: [[Suivi de conversion]]

## Contradictions repérées

- **S'articule directement avec la recette build du vault** — `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify` et `wiki/concepts/Timeline GMC vers Ads` couvrent la mise en place ; ces leçons ajoutent l'ordre exact et le point de rupture : **application Google & YouTube installée → flux au Merchant Center → produits validés → balise de conversion vérifiée → seulement ensuite la campagne**.
- **Le suivi de conversion est un point de contrôle du SHIP GATE qui n'y figure pas** — le gate vérifie HALAL, Brand, CRO, SEO et Perf. Une balise défectueuse ne casse rien de visible, mais rend toute la mesure post-lancement fausse. À proposer comme ajout au gate côté « ship » plutôt qu'au build.
- **Aucune claim problématique** dans ces deux leçons : elles sont procédurales et vérifiables dans l'interface.

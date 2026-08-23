---
type: source
title: "EcomBoss live — Expert Google Ads Maxime : PMax Shopping Only, jamais de pause, étiquettes de prix"
created: 2026-08-23
updated: 2026-08-23
tags: [ecom-boss, live, google-ads, pmax, flux-produit, tracking]
sources: "[[raw/transcripts/2026-08-20-ecom-boss-lives-redif-03-03-2025-live-expert-gg-ads-avec-maxime]]"
auteur: "Maxime Bélet (agence Google Ads en Espagne, 6-7 M€ de budget annuel, 150-200 clients) + EcomBoss"
duree: 01:22:58
conflit_interet: "agence vendant la gestion de campagnes et une solution consent mode maison"
---

# EcomBoss live — Expert Google Ads Maxime : PMax Shopping Only, jamais de pause, étiquettes de prix

## Résumé

Le seul intervenant du corpus qui pilote des milliers de campagnes. Apports structurants : la PMax « Shopping Only », l'interdit absolu de la pause de campagne, la segmentation par étiquettes de prix dans le GMC, et le flux alimenté par le SEO du site — jamais édité dans le GMC. **Contredit notre doctrine d'enchère manuelle** — contradiction conservée, décision maintenue.

## Claims

- **[00:24:46]** `asserted` — **PMax « Shopping Only »** : créée depuis le GMC ou l'app de flux (Simprosys), sans assets — pas de titres/images imposés, pas de diffusion parasite. Leur format standard à la place de la Standard Shopping. → concepts: [[Shopping Standard vs Performance Max]]
- **[00:45:19]** `asserted` — Depuis début 2025, PMax et Standard Shopping **coexistent** (Google a corrigé la préemption du trafic) — configuration recommandée : les deux en parallèle, plus éventuellement une PMax sans flux pour les autres réseaux ; formulaire Google pour **bloquer YouTube** si on n'a pas de vidéos (sinon il en fabrique). → concepts: [[Shopping Standard vs Performance Max]]
- **[00:34:38]** `asserted` — **Jamais mettre une campagne en pause** : l'algorithme travaille sur des fenêtres de 45/90 jours ; « j'ai vu des comptes tomber pour ça ». Réduire à 5 €/j plutôt qu'arrêter ; toute descente de budget par paliers de -20/30 %. Même logique côté produits : un produit retiré puis remis ne retrouve pas sa place. → concepts: [[Phase d'apprentissage]]
- **[00:35:29]** `asserted` — La **constance de paiement** agit comme un quality score interne : incidents de paiement → blocages plus fréquents ; celui qui dépense régulièrement avec un bon ROAS reçoit de meilleures fenêtres d'impressions. → concepts: [[Phase d'apprentissage]]
- **[00:41:29]** `asserted` — **Étiquettes GMC par tranche de prix** (règles automatiques : 0-20 €, 20-60 €…) puis campagnes séparées par étiquette — et par ROAS. Motif : un produit à 10 € et un à 1 000 € n'ont ni le même CPA ni le même ROAS cible ; mélangés, les nouveaux produits **cannibalisent** le budget des best-sellers. → concepts: [[Flux produit]], [[Stratégie d'enchère]]
- **[01:07:42]** `asserted` — Phénomène type : ~100 % du budget part sur 20 produits sur 100. Outils : **Dolnail** (~90 €/mois — étiquettes de performance, répartition) ou scripts Google pour voir où la PMax dépense (Shopping vs Display) ; un **CPC qui chute anormalement = budget qui fuit vers le Display**, monter le budget ne sert à rien. → concepts: [[Shopping Standard vs Performance Max]], [[CPC]]
- **[00:16:33]** `asserted` — Flux : **meta-title/meta-description comme source** (configurer l'app de flux ainsi), tous les attributs dans le titre « comme Amazon », **jamais d'édition manuelle dans le GMC** (fige la synchro API) ; **GTIN systématique** (Google identifie le produit, comparaison prix, apps de repricing temps réel) ; taxonomie Google obligatoire. → concepts: [[Flux produit]]
- **[00:56:55]** `asserted` — Démarrage : **aucun objectif** (ni tROAS ni tCPA) jusqu'à 30-45 conversions, puis objectif posé progressivement. ROAS « normal » global de son portefeuille : ~200-300 % ; ses meilleurs comptes 800-1600 %. → concepts: [[ROAS]], [[Phase d'apprentissage]]
- **[00:30:19]** `asserted` — Le levier du dropshipper est **le site, pas la campagne** : « je peux t'envoyer tout le trafic qualifié que je veux, si ton site ne convertit pas ce n'est pas ma faute ». Click share < 10 % = pas compétitif ; 15-20 % = bien positionné ; CTR bon + clics sans ventes = chercher côté page. → concepts: [[Trois piliers CRO]], [[Taux de conversion]]
- **[00:48:44]** `asserted` — Tracking : **ne pas utiliser l'option consent mode de Simprosys** (fait sauter le tracking — le CMv2 se pose autrement) ; garder **deux systèmes** — Simprosys en conversion primaire, événements GA4 importés en secondaire — pour basculer en cas de panne ; conversions améliorées activées ; le top : data layer custom + GTM quand le CA le justifie. → concepts: [[Suivi de conversion]], [[Consent Mode V2]]
- **[00:13:32]** `asserted` — Méthode d'avis **licite** : vendre à prix coûtant pendant une période de lancement pour récolter de vrais avis (souvent positifs — ils ont payé moins cher), puis remonter les tarifs. → concepts: [[Avis importés et conformité]]
- **[00:22:36]** `asserted` — Pages réseaux sociaux visibles avec quelques publications = signal d'existence réelle pour le GMC ; une adresse locale au marché convertit mieux qu'une LLC US (« barrière culturelle »). → concepts: [[Suspension GMC]]

## Contradictions repérées

- **`contredit` (conservée, décision maintenue) — [00:57:23]** : « le CPC max freine les ventes, je ne travaille jamais en CPC manuel — focus CPA/ROAS ». Contredit notre décision du 2026-08-15 (enchère manuelle pour la granularité de la segmentation par marge). EcomBoss défend en direct le manuel pour la rentabilité immédiate en testing. Les deux positions se réconcilient par la **phase** : manuel au test (peu de produits, contrôle), automatique au scaling (historique de conversions réel) — c'est déjà la condition de bascule écrite dans `Pilotage_Encheres_et_Coupe.md` § 2. Point de vue versé à [[Stratégie d'enchère]].
- **[00:11:48-13:06]** : l'invité décrit la triche aux avis (import Amazon/AliExpress modifiés, avis de proches) tout en s'en distanciant (« je ne le fais pas, Google le voit ») — description conservée comme paysage, jamais promue ; seule la méthode prix coûtant (@00:13:32) est retenue.
- « 15 produits minimum pour le Shopping » (croyance de l'hôte) : l'expert répond **non** — pas une règle ; le mono-produit est simplement dur à positionner (les variantes dupliquées aident). Contredit la claim Sébastien « 15+ produits pour la campagne » — les deux convergent en pratique : peu de produits pour valider, davantage pour donner du choix à l'algorithme.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** — PMax Shopping Only, interdit de pause, étiquettes de prix, flux SEO-first, tracking double : promotions vers `Structures_Campagnes_Google.md` et `Pilotage_Encheres_et_Coupe.md` (réconciliation `ajoute`/`précise`).

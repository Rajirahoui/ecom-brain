---
type: ressource
title: SHIP GATE — checklist GO/NO-GO avant live
updated: 2026-08-27
tags: [ecom, gate, cro, seo, perf, brand]
---

# 🚦 SHIP GATE — checklist GO/NO-GO

> Le gate se lit dans Cortex, onglet Contrôles : HALAL, Brand, CRO et SEO depuis `controles.json` de la maquette, Perf depuis `perf.json` du code.

> Aucun store ne passe live sans dérouler cette checklist **dans l'ordre**. Un critère rate → NO-GO, on corrige, on repasse le gate. Le GO final appartient à Raji (après présentation screenshots + checklist).
> Ordre = logique de confiance : un store halal mais moche ne convertit pas ; un store beau mais lent perd le trafic qu'il a gagné.

---

## 0. ☪️ HALAL — veto absolu

Checklist complète : [[00_CERVEAU_MERE/04_Conformité HALAL]]. Résumé :

- [ ] Produit licite, pas de contrefaçon ni marque copiée
- [ ] Descriptions 100 % vraies (matière, origine, état, dimensions réelles)
- [ ] Zéro avis/témoignage/chiffre inventé (pas de faux compteurs de ventes, pas de « 2 847 clients satisfaits » sorti de nulle part)
- [ ] **Passe de relecture du contenu rédigé**, avant publication, sur trois questions : chaque **affirmation chiffrée est-elle sourcée** dans la fiche technique ou un relevé · une affirmation a-t-elle été **inventée** pour combler un vide · une **promesse de résultat** expose-t-elle juridiquement ? (méthode reprise du corpus le 27/08 — elle s'automatise avec un assistant)
- [ ] Zéro fausse urgence / fausse rareté (pas de compte à rebours bidon, pas de « plus que 3 en stock » mensonger)
- [ ] Images : zéro visage d'homme visible, aucune femme dans le cadre, produit fidèle (jamais déformé)
- [ ] Délai de livraison annoncé ≤ 30 j ET tenable ; transparence sur-commande/dropshipping
- [ ] Fournisseur fiable identifié, paiement intégral à la commande

**Un seul item rate → NO-GO immédiat. Pas de discussion.**

## 1. 🎨 BRAND — le store inspire confiance

- [ ] Design tokens appliqués partout (palette, typo, espacements — cf Design tokens) : zéro section qui « sort du thème »
- [ ] Logo + favicon en place, cohérents avec la direction_art du BRIEF
- [ ] Direction artistique = celle du BRIEF NICHE (mood, couleurs, références) — pas un thème Shopify par défaut
- [ ] Photos produit cohérentes entre elles (même style, même lumière)
- [ ] Zéro texte lorem/placeholder, zéro lien mort, zéro page vide
- [ ] Pages légales complètes : mentions légales, CGV, politique de retour (rétractation 14 j EU), confidentialité (RGPD), livraison
- [ ] Le store pourrait passer pour une marque, pas pour un dropship monté en 2 h
- [ ] **Collecte d'avis réelle en place** (app d'avis ou avis vérifiés Merchant Center) : la procédure existe avant le premier client — 90 % des concurrents n'exploitent pas la rubrique, mais un avis non collecté ne s'invente jamais (HALAL § 3)

## 2. 💰 CRO — chaque écran pousse vers l'achat

> [!important] Décision du 2026-08-27 — chercher les fuites AVANT d'optimiser
> Le gate vérifiait des critères de qualité sans jamais demander de **chasser les incohérences**. C'est pourtant le premier poste de perte : « mieux vaut être sûr qu'il n'y a **aucun trou dans la raquette** plutôt que d'améliorer cette raquette ». Le motif est un biais d'attention — optimiser est plus attirant que débusquer un bug — et un consultant CRO affirme ne trouver **aucune boutique sans fuite**, quelle que soit sa taille.
> **Les quatre gestes, à passer avant le reste du bloc CRO** : (1) **commande test réelle** de bout en bout, emails de confirmation lus ; (2) **cliquer sur tous les boutons et toutes les entrées de menu**, page par page, **en mobile et en desktop** ; (3) vérifier qu'un **prix, un frais de port ou un délai est identique partout** où il apparaît — page produit, panier, barre d'annonce, conditions Shopify, pages légales, réassurances dans les emails ; (4) vérifier que les **réductions par palier s'appliquent réellement** aux quantités annoncées. Une incohérence entre deux emplacements attaque directement la confiance, et la confiance est ce qui coûte le plus cher à reconstruire.
> Deux réglages de back-office restent souvent aux valeurs par défaut et se vérifient ici : la **zone d'expédition** (souvent États-Unis) et les **paliers de franco de port**. Sources : `wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-01-09-fondations-et-contenu`.

- [ ] Above-the-fold page produit : photo + promesse (angle du BRIEF) + prix + CTA visibles sans scroll (mobile d'abord)
- [ ] Preuve présente et prise **exclusivement dans la liste unique** du gate — [[00_CERVEAU_MERE/04_Conformité HALAL]] § 3, aucune variante recopiée ici — chaque preuve documentaire d'un tiers portant sa référence à côté de l'affirmation
- [ ] Offre claire : prix psychologique + stack de valeur + garantie visibles (section offre du BRIEF)
- [ ] Objections du BRIEF traitées : chaque objection listée a sa réponse sur la page (FAQ, section dédiée, garantie)
- [ ] Friction checkout minimale : paiement express activé, frais de port annoncés avant le checkout
- [ ] Un seul objectif par page — pas de liens qui fuient hors du funnel sur la page produit
- [ ] Panier/checkout testés de bout en bout (commande test)
- [ ] **Balise de conversion vérifiée par la commande test** : valeur réelle en EUR, un seul événement par commande — une balise mal posée ne casse rien de visible mais fausse l'algorithme et toute lecture post-lancement (détail : `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google.md` § 6)

> [!note] Barème de lecture post-lancement (2026-08-27) — pas un critère de gate, un diagnostic
> Le gate vérifie que le store *peut* convertir ; ces seuils disent où chercher quand il ne convertit pas : **ajout au panier ≥ 8 %, idéalement 10 %**, puis division par deux à chaque étape — **~4 % paiement atteint, ~2 % conversion finale**. Sous 8 % au panier, le problème est l'offre, la navigation ou l'incompréhension du produit — **jamais la campagne**. Sources : `wiki/concepts/Règle du funnel divisé par deux`.
>
> ⚠️ **Réserve ajoutée le 2026-08-27 — ces seuils ne sont pas absolus.** Un taux de conversion dépend d'au moins cinq variables extérieures au site : la **qualité du trafic** (donc l'acquisition), le **prix** — un panier élevé convertit structurellement moins —, la **profondeur du besoin**, l'**autorité de la marque**, et le **cycle d'achat** (découverte < retargeting < email capturé < client fidélisé). S'y ajoute l'**appareil** : le taux est souvent **deux fois plus élevé sur ordinateur que sur mobile**. **Un store à panier élevé qui convertit à 1 % n'est donc pas nécessairement défaillant.** Le barème oriente la recherche d'un défaut, il ne prononce pas de verdict — et il ne se lit que sur des données **segmentées**, une lecture globale mélangeant toutes les sources et tous les produits ne signifiant rien. Corollaire à connaître avant de s'alarmer : **plus le trafic augmente, plus le taux baisse**, parce qu'on dilue le cœur d'audience. Sources : `wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-10-15-build-tests-et-conversion`.

## 3. 🔍 SEO — le store peut gagner du trafic gratuit

- [ ] Title + meta description uniques sur chaque page (mots-clés du BRIEF, intention respectée)
- [ ] H1 unique par page, hiérarchie Hn propre
- [ ] Schema JSON-LD : Product (prix, dispo, avis réels si présents) + Organization + BreadcrumbList — validés
- [ ] Alt text descriptif sur toutes les images
- [ ] Collections = pages d'atterrissage travaillées (texte d'intro, pas des grilles nues)
- [ ] Maillage interne : produits ↔ collections ↔ pages contenu
- [ ] Sitemap accessible, robots.txt sain, aucune page utile en noindex

## 4. ⚡ PERF — le store est rapide

- [ ] Images compressées + dimensionnées (pas de 4000 px pour une vignette), lazy-loading actif
- [ ] Poids page produit raisonnable (< ~2 Mo), pas d'apps/scripts inutiles installés
- [ ] Test mobile réel : le store se charge et se lit correctement sur un téléphone
- [ ] Aucune ressource cassée (console propre)
- [ ] Core Web Vitals estimés verts (LCP < 2,5 s) — mesurer, pas supposer

---

## Verdict

| Gate | Résultat | Notes |
|---|---|---|
| HALAL | ⬜ GO / ⬜ NO-GO | |
| Brand | ⬜ GO / ⬜ NO-GO | |
| CRO | ⬜ GO / ⬜ NO-GO | |
| SEO | ⬜ GO / ⬜ NO-GO | |
| Perf | ⬜ GO / ⬜ NO-GO | |

**Live = 5/5 GO + validation Raji.** Copier ce verdict rempli dans `Niches/<niche>/` + noter la date dans 🗂️ DASHBOARD.

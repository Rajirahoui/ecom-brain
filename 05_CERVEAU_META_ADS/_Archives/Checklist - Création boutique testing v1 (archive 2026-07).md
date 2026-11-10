---
type: archive
title: Checklist boutique testing v1 (formation Qamar v1, juillet 2026)
archived: 2026-11-03
tags: [archive, boutique, qamar-v1]
---

> **ARCHIVE.** Copie intégrale de la checklist v1 au 2026-11-03. La recette en vigueur est [[05_CERVEAU_META_ADS/_Ressources/Checklist - Création boutique testing]] (v2). Les phases que la v2 ne couvre pas encore (paiements, marchés, pages légales) renvoient ici.

# Checklist — Création d'une boutique de testing (méthode Qamar, ingérée 2026-07-20)

> Recette exécutable, source : formation Qamar Ecom module 4 (13 leçons + 2 coachings). Intelligence associée : wiki [[les-gens-ne-lisent-pas]], [[offre-rarete-urgence-trust]], [[avis-importes-et-conformite]] (⚠️ à lire avant la phase Avis), [[boutique-monoproduit-deguisee]].
> **Budget temps : 2-3 jours max.** Objectif : boutique « correcte, pas parfaite » — la page produit reçoit ~90 % du trafic, tout l'effort dessus. Règle n°1 des coachings : **calquer le funnel du concurrent validé** (mêmes éléments, même ordre, même offre) — « ce n'est pas ce que j'aime qui marche, c'est ce que le marché a validé ».

## Phase 0 — Ouverture
1. Nom généraliste court réutilisable (Namelix/ChatGPT) — jamais lié au produit.
2. Email dédié : `hello@`/`contact@`/`help@` (jamais « SAV »).
3. Shopify premier forfait (~32 €/mois après l'offre d'essai) ; upgrade seulement à 2 k€/jour.
4. Thème **Dawn modifié de la formation** (sections SS + custom liquid inclus) → importer + publier.
5. Retirer le mot de passe boutique (Préférences).
6. Domaine **.com** via Shopify (préfixes hello/get/my si pris), ~15 € max.

## Phase 1 — Fondations
7. Palette 5 teintes : principale (couleur produit/niche — jamais rouge, pas de flashy), foncée, très claire, gris F3/F9, blanc. Nuanciers du thème.
8. Logo Looka + Photoshop : PNG transparent, épuré, compact (icône à gauche), **jamais apposé sur les images produit**.
9. Produit : prix promo = **x3 minimum du coût** (plancher 25-30 €, idéal ≥ 29 €) ; prix barré ≈ -40 % ; variantes aux noms évocateurs (Noyer/Chêne) ; stock large ; **max 4 couleurs, idéal 2-3**.
10. Images : AliSave depuis AliExpress (+ 1688/Wildberries/Amazon), détourage + fond gris + ombre. Carré 1:1 cohérent, **JPEG < 300-500 Ko**, traduites en langue du marché, avec le BON persona dessus (enfants pour produit enfant). Jamais le contenu d'un seul concurrent.
11. Template produit dédié `product.<nom>.json` (réutilisable au produit suivant).
12. Fiche : Montserrat (Bold/Regular), pas de zoom image, vignettes ON, média « Remplir », sélecteur de quantité supprimé, paiement dynamique OFF (un seul bouton ATC), coins 6 px.
13. Barre d'annonce noire : promo justifiée (thème de semaine, soldes).
14. Custom liquid (Notion formation) : rareté **UNIQUEMENT si vraie** (gate halal), 2 lignes bénéfices (émotionnel + fonctionnel), image d'offre.

## Phase 2 — Page produit (l'ordre complet est en bas)
15. Analyser 2-3 concurrents performants → **copier l'ordre exact de leurs arguments** ; gros titres = promesse émotionnelle 2 lignes max (« un enfant de 10 ans doit comprendre »), mini-paragraphes 3-4 lignes, image d'abord sur mobile.
16. GIF démonstratif en haut de page : EZGIF, 500 px, 6-7 s (jamais > 10 s), < 5 Mo, autoplay.
17. **Moon Bundle** (code QAMAR30) : 2 paliers (1x/2x), TOUJOURS au-dessus du bouton ajouter au panier, couleurs du site (ColorZilla), ancre de prix si 3 offres.
18. Supprimer les distractions : bouton share, produits recommandés en haut, bouton « acheter maintenant ».

## Phase 3 — Avis ⚠️ GATE HALAL
19. App : Judge.me ou Stamped (gratuit), widget sous l'ATC, 3 avis + Load More, étoiles jaune-orangé.
20. **La formation enseigne l'import d'avis AliExpress/Amazon SANS mention d'origine — NON CONFORME à notre gate ET à sa propre vidéo halal 003.** Notre règle : avis fournisseur du produit STRICTEMENT identique + **mention explicite de leur provenance** ; pas d'emails inventés, pas de dates manipulées, pas de badge « acheteur vérifié » mensonger. Détails : [[avis-importes-et-conformite]]. Dès les premières ventes : vrais avis clients par email.

## Phase 4 — Page d'accueil (rapide — « montrer qu'on est expert de la niche »)
21. 3+ produits complémentaires de la niche, fiches simples, **réellement livrables**, pas de promo dessus (seul le héros est en promo).
22. Bannière (texte incrusté) → 4 icônes → collection « Nos best-sellers » (4 produits, héros en premier) → image-texte + bouton Commander → page produit → newsletter/footer. Fond gris homogène derrière chaque photo.

## Phase 5 — Finalisations
23. Menu : produit, collection, Contact, FAQ, Blog. Page FAQ 8-10 questions (délais, garantie). Blog : 3 articles ChatGPT (~10 min).
24. Comptes clients OFF ; dupliquer le thème puis supprimer la barre de recherche (code base.css).
25. Livraison : zone Francophone (FR/BE/LU/CH) **0 € en testing** (après validation, tester 3,99-4,99 €) ; devise EUR ; marché francophone.
26. Panier en tiroir ; page de paiement : logo + bouton couleur principale.
27. Mentions légales : 3 générateurs Shopify gratuits (confidentialité, remboursement, CGV) → 3 pages complétées → footer « Mentions légales ».
28. **Tester TOUS les boutons** (404) avant publication.

## Phase 6 — Paiement
29. Shopify Payments avec les VRAIES infos (SIRET, numéro fiscal, KBIS) ; Stripe en principal (versements J+7 puis J+3). **PayPal retiré en testing** (litiges AliExpress ; le remettre en phase marque).
30. Délais annoncés PARTOUT (vrais : 6-10 j ouvrés) : page paiement, FAQ, email de confirmation modifié, footer.
31. SAV : boîte mail lue et répondue **1×/jour minimum** — sinon litiges → blacklist définitive Stripe/Shopify Payments ([[litiges-processeurs-de-paiement]]).

## Phase 7 — Conversion (avant de lancer, dès le testing)
32. Les 3 piliers ([[offre-rarete-urgence-trust]]) : offre claire justifiée + garantie 30 j réellement honorée ; rareté/urgence **vraies uniquement** ; trust = logos des transporteurs réellement utilisés, badge volume d'avis **seulement à 100+ avis réels**. Réduction affichée ≤ -40/-50 % en France (-60/-70 % = « scam »).

## Phase 8 — Fulfilment
33. Testing : commandes manuelles AliExpress (attendre 24 h puis expédier ; >10 paiements d'affilée = risque blocage carte) → **DSers** (plan free, mapping variantes, paiement groupé) → **agent dès 10 commandes/jour** (ERP, avance de trésorerie, contrôle factures par échantillon).

## Structure page produit (ordre mobile, haut → bas)
Barre d'annonce → galerie (héros fond gris + ombre) → titre + prix barré/promo → étoiles → variantes → rareté (si vraie) → 2 lignes bénéfices → **bundle** → **bouton ATC** → image d'offre + garantie 30 j → carousel avis courts → image trust (transporteurs réels) → slider 3 vidéos → image-texte promesse principale → 3 étapes en GIFs → image-texte émotionnel → 4 icônes → image-texte fonctionnel → bannière pleine largeur → FAQ → widget avis complets → footer. Desktop : alterner image gauche/droite et fonds noir/blanc/gris.

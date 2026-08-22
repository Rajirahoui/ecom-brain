---
type: source
title: "EcomBoss M4.I — Campagne High Buy Intent : la Search par intentions, assistée par IA"
created: 2026-08-22
updated: 2026-08-22
tags: [ecom-boss, google-ads, search, mots-cles, ia]
sources: "[[raw/transcripts/2026-08-16-ecom-boss-module-04-i-creer-une-campagne-high-buy-intent]]"
auteur: "EcomBoss (Yann ou coach — voix du module boutique)"
duree: 00:12:53
conflit_interet: "formateur vendant l'accès à sa communauté Skool ; démonstration sur Semrush, potentiellement affilié"
---

# EcomBoss M4.I — Campagne High Buy Intent : la Search par intentions, assistée par IA

## Résumé

Construction d'une campagne Search dédiée aux mots-clés « les plus rentables de la niche », démontrée sur les horloges murales. Le cœur réutilisable : **un groupe d'annonces par intention d'achat précise**, chaque groupe collant mots-clés exacts, annonce et page de destination — et un process IA pour extraire ces intentions d'un cluster de 15 000 mots-clés.

## Claims

- **[00:01:20]** `asserted` — Process : export CSV Semrush de tous les dérivés du mot-clé principal (~15 000 sur « horloge murale ») → prompt IA structuré (URL boutique, produit, pays, budget/j, panier moyen, marge, taux de conversion si connu) → l'IA extrait les intentions rentables et propose les groupes d'annonces avec CPC max par mot-clé. → concepts: [[Intention de recherche]], [[Longue traîne]]
- **[00:05:55]** `asserted` — Sur une niche design, les requêtes transactionnelles pures (« acheter X », « X prix ») sont trop faibles (< 1000/mois) ; les intentions proches de l'achat sont ailleurs — taille (« la personne a déjà mesuré »), matière + attribut (bois + noir), usage silencieux, pièce + style. → concepts: [[Intention de recherche]], [[Mot-clé de collection]]
- **[00:03:13]** `asserted` — Paramétrage : campagne dédiée « HBI », stratégie **CPC manuel**, ~10 €/j, mots-clés en **expression exacte**, CPC max fixé mot-clé par mot-clé (« beaucoup plus de contrôle, d'où l'avantage de cette stratégie »). → concepts: [[Stratégie d'enchère]], [[CPC]]
- **[00:10:37]** `asserted` — Chaque groupe d'annonces réécrit **tout** : titres épinglés sur l'intention, liens annexes, et URL de destination vers la collection correspondante — collection à créer d'abord si elle n'existe pas. → concepts: [[Intention de recherche]], [[Mot-clé de collection]]
- **[00:12:31]** `asserted` — Garde-fou : « gardez un œil humain dessus, ne prenez pas pour argent comptant tout ce qui va sortir » de l'IA. → concepts: [[Intention de recherche]]

## Contradictions repérées

- **Convergence forte** avec la décision du 2026-08-15 (`Structures_Campagnes_Google.md` § enchères) : l'enchère **manuelle** au lancement pour rendre la segmentation effective. EcomBoss arrive à la même conclusion par le même argument de granularité — réconciliation `confirme`.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** — structure « un groupe d'annonces par intention » + process d'extraction IA : matière pour `Structures_Campagnes_Google.md` (signalé ; promotion différée, le fichier est déjà dense).
- **Cerveau TECHNIQUE** — dépendance : les collections de destination doivent exister avant la campagne (blueprint).

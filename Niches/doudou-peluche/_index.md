---
type: niche
niche: "Doudou et peluche"
statut: design
etape_suivante: "LOT COURT DE 13 ARTICLES PROGRAMME le 02/11, un par jour du 06 au 18/11 a 08:00Z, apres les six du 01/11. Format court 700 a 900 mots. Deux grappes : sommeil (7 articles, 11 910 de volume) et doudou (6). gate_articles.py paramietre par `format`, les six longs passent sans etre reecrits. UN SEUL ARTICLE PORTE DES DUREES, tableau-sommeil-bebe, source lue et verifiee : recommandations 2015 de la National Sleep Foundation relayees par Vidal, organisme nomme dans la phrase qui precede le tableau et declare dans `sources`. Les six autres articles sommeil n'avancent aucun chiffre. Les deux articles de couchage renvoient au professionnel de sante au lieu d'avancer un age. 13 images a la une Pexels, zero personne sur les treize. 62 questions PAA verbatim, zero doublon. INCIDENT : articleCreate publie par defaut, les treize sont partis EN LIGNE le 02/11 vers 13h01 au lieu d'etre etales ; depublies et reprogrammes dans la foulee, exposition environ deux minutes, cause corrigee dans envoyer_articles.py. A FAIRE : reposer les deux liens retour vers idee-cadeau-naissance apres sa parution le 13/11 ; relire le rendu en ligne le 06/11 ; relever GSC a J+30 (propriete lisible seulement par Chrome debug, authuser=2, compte loris09890). Detail : Plan, articles courts SEO (2026-11-02). || GMC (22/10) : 5 politiques + 9 pages légales, footer complet avec plan du site, livraison France seule offerte, retours 14 jours le temps de la validation GMC (après : JOURS = 30 dans build-theme/donnees/delai_retour.py, relancer, pousser, legal.py) ; photos AliExpress retirées des 30 carrousels en ligne ; juge = build-theme/outils/verif_legal.py (vert). RAJI : saisie Merchant Center. STRUCTURE SEO (21/10) : 40 fiches peluche (une couleur ou un animal = une fiche, H1 mot-clé, pastilles sœurs) par build-theme/donnees/fiches_couleurs.py ; arborescence complète 48 collections + maillage en boucle + noindex auto si vide par donnees/arborescence.py ; méga-menu complet ; fil d'Ariane masqué sur téléphone. COPY (24/10) : puces et cartes émotionnelles sur les 105 pages (trois angles, BRIEF § 3), publieur outils/poser_copy.py. STATIQUES (29/10) : 9 statiques Meta prêtes dans statiques/ (3 angles du 24/10 + 6 répliques concurrents méthode Qamar, README : textes et destinations), validation Raji puis lancement par Raji ; meta-coffret seulement si vraie boîte expédiée. CARROUSELS (24/10) : toutes les déclinaisons ont leurs 5 photos maison, zéro photo AliExpress ; les 15 du 23/10 mises en ligne par Raji le 24/10 ; 8 licences archivées. Sans photo : doudous brodés prénom (lapin, lion, panda, oie) et plume doudou lapin plat, en DRAFT. PHOTOS HUMAINES (24-26/10) : 69 galeries sur 80 en ligne (cadeau, jumeau, papa, nuit), contrôlées à l'œil ; reste 11 (dino doux t-rex vert, 6 oies 50, ours bouclé brun, 3 singes), quota ChatGPT épuisé le 26/10. Reprise : `bash outils/relance_lot_humaines.sh` depuis build-theme, onglet chatgpt.com ouvert dans le Chrome de debug, jeton Shopify frais ; les galeries faites sont sautées (`outils/.lot_humaines_fait`). RAJI : relier dans DSERS les fiches de « DSERS, 28 fiches à relier (2026-10-21).md » et « DSERS, fiches du 23-10 à relier.md » (les 15 déclinaisons du 23/10 sont en ligne sans mapping fournisseur) ; activer Shopify Payments (produits « Épuisé » sinon). ENSUITE : SHIP GATE."
store_url: "016bth-kb.myshopify.com"
produit_live: ""
live_depuis: ""
conv_pct: ""
aov: ""
dernier_feedback: ""
raison_abandon: ""
created: 2026-10-11
updated: 2026-11-02
tags: [ecom, niche]
taches:
  - quoi: Saisie Merchant Center
    fait: false
  - quoi: Relier dans DSERS les 28 fiches du 21/10 et les 15 déclinaisons du 23/10
    fait: false
  - quoi: Activer Shopify Payments
    fait: false
  - quoi: Passer le SHIP GATE
    fait: false
  - quoi: Reposer les 2 liens retour vers idee-cadeau-naissance
    quand: 2026-11-13
    fait: false
  - quoi: Relever GSC Calinuage à J+30 (Chrome debug, authuser=2)
    quand: 2026-12-06
    fait: false
  - quoi: "Finir les 11 galeries photos humaines : outils/relance_lot_humaines.sh"
    fait: false
  - quoi: Valider puis lancer les 9 statiques Meta (statiques/)
    fait: false
---

# 🎯 Doudou et peluche

> [!abstract] Record card, source de l'état
> Le frontmatter ci-dessus est la source unique de l'état de cette niche ; la Base [[Niches/Niches.base|Niches.base]] l'affiche.

## Artefacts de la niche

- Saisie Merchant Center (valeurs au caractère près, contrôlées sur le live le 02/11) : `Niches/doudou-peluche/GMC — fiche de saisie (2026-11-02).md`
- [[BRIEF NICHE]] : racine. § 0 écrit le 2026-10-11 (Calinuage) ; § 1-3 et 5-8 à produire.
- Analyse mots-clés et preuves : `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-11 — Doudou-nounours et plaid/Synthèse.md`
- **Copy de la maquette validée par Raji le 11/10** (« Le tout premier ami de votre enfant. », « Chaque doudou porte sa preuve », etc.) : elle sert de base à la copy du store, on la reprend telle quelle.
- Maquette Calinuage v1 (11/10) : https://claude.ai/artifact/3tRAzJQiDX6joAobhzTzpb (accueil en trois palettes + mobile, fiche produit interactive + mobile). Illustrations dessinées en attendant les vraies photos ; prix, âge, certificat et délai en emplacements.

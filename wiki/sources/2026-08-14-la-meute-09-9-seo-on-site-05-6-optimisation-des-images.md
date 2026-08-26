---
type: source
title: "La Meute 9.6 — Optimisation des images"
created: 2026-08-26
updated: 2026-08-26
tags: [seo, la-meute, images, webp, alt-text, merchant-center, performance]
sources: "[[raw/transcripts/2026-08-14-la-meute-09-9-seo-on-site-05-6-optimisation-des-images]]"
auteur: "La Meute — intervenant non nommé (le même qu'en 9.4 et 9.5)"
publie: 2026-06
duree: 00:17:04
conflit_interet: "recommande une extension Shopify payante (VF Image Resizer Plus) sans déclarer de lien ; propose de l'éviter en travaillant à la main"
---

# La Meute 9.6 — Optimisation des images

## Résumé

La leçon la plus directement exécutable du module : format, poids, nommage, texte alternatif, dimensions, et une chaîne d'outils gratuits. Elle donne des **valeurs chiffrées** que le vault n'avait pas — WebP, 100-300 Ko, format carré 800×800 — et une **contrainte Merchant Center** qui n'apparaît nulle part ailleurs dans le corpus : **les visuels envoyés au flux ne doivent pas comporter de texte incrusté**.

Elle contient aussi le seul passage du corpus où l'auteur **échoue en direct et le montre** : la suppression de texte par IA rate, il garde le résultat imparfait, puis découvre que son fichier « .webp » était en réalité un PNG renommé. L'ordre correct des opérations en sort — **nettoyer d'abord, convertir ensuite**.

## Claims

- **[00:00:24]** `asserted` — **Quatre leviers d'optimisation** : le format, la taille, le poids, et **le contenu de l'image** (retirer des éléments par IA).
- **[00:00:46]** `asserted` — ⭐ **Chaîne causale : image légère → site rapide → conversion.** Seuil énoncé : **3 secondes de chargement, c'est 3 secondes de trop** — le visiteur quitte, ou croit à un problème de connexion et ne revient pas. → concepts: [[Trois piliers CRO]]
- **[00:01:04]** `asserted` — **Sur Shopify, les problèmes de vitesse viennent presque toujours des images** — un site sur mesure peut ralentir par ses animations, « sur Shopify on n'est pas si créatif ».
- **[00:01:24]** `asserted` — ⭐ **Google Images est un canal d'acquisition à part entière.** Certains acheteurs y vont directement, choisissent une image, et cliquent vers le site. « Parfois ton impression, tu la fais uniquement grâce à Google Images » — position nulle sur la SERP classique, mais des images bien classées qui font les ventes. → concepts: [[SERP]]
- **[00:02:07]** `asserted` — Honnêteté de la source : le travail est **long et fastidieux**, il y a beaucoup d'images. « Mais si on veut vendre, on doit faire des concessions. »
- **[00:02:23]** `asserted` — **Erreur 1 — mauvais format.** **Erreur 2 — poids excessif** : « si le stockage se compte en mégaoctets, red flag ». **Erreur 3 — titre et texte alternatif non optimisés.**
- **[00:02:47]** `asserted` — ⭐ **Google ne comprend pas une image par son contenu seul.** « Ce n'est pas parce que sur l'image il y a un sac cabine » — il faut l'aider en **nommant le fichier**.
- **[00:03:09]** `asserted` — ⛔⭐ **Contrainte Merchant Center, vérifiée à l'écran** : sur les résultats Shopping, **aucune photo ne comporte de texte**. Les images envoyées au Merchant Center **ne doivent pas comporter de texte incrusté**. Règle pratique donnée : on peut avoir des images avec texte sur la fiche, **mais il faut aussi, par produit, des images sans texte** à donner au flux. → concepts: [[Merchant Center]], [[Flux produit]]
- **[00:03:32]** `asserted` — **Rappel de dépendance** : Google Ads Shopping passe obligatoirement par le Merchant Center, qui est l'endroit où les produits sont envoyés à Google.
- **[00:03:49]** `asserted` — ⭐⭐ **Format impératif : WebP.** Créé par Google, il **compresse en gardant la qualité** tout en baissant fortement le poids. → concepts: [[WebP]]
- **[00:04:35]** `asserted` — ⭐⭐ **Poids cible : ~100 Ko, 200 Ko au maximum, 300 Ko à la rigueur.** « Ne va pas chercher les mégaoctets — ton image n'ira jamais sur Google Images et elle va énormément ralentir ton site. »
- **[00:04:35]** `asserted` — ⭐ **Nommage des fichiers : diversifier, ne jamais répéter.** Deux raisons — **on ne peut pas avoir deux images de même nom sur un site**, et la variation capte de la longue traîne. Nommer **d'après la fiche produit** qui les accueille, puis décliner : « grande valise rouge », « grande valise rouge à roulettes », « grande valise rouge à rayures ». Bénéfice visé `@00:05:17` : être **le seul** à porter une formulation rare. → concepts: [[Longue traîne]]
- **[00:05:37]** `asserted` — ⭐ **Le texte alternatif (`alt`) sert deux publics** : le **crawler de Google**, qui ne voit pas l'image, et les **personnes malvoyantes ou aveugles** utilisant un lecteur d'écran. → concepts: [[Accessibilité]]
- **[00:06:20]** `asserted` — **Les images n'ont normalement pas à être téléchargées** : DSers les importe depuis AliExpress vers Shopify. Le travail consiste ensuite à **trier et supprimer les mauvaises** côté Shopify. → entities: [[DSers]]
- **[00:06:38]** `asserted` — **Cas des variantes manquantes** : si une variante n'a pas son visuel, la source suggère de **générer la variante par IA (« Nano Banana »)** à partir d'une image existante, en changeant seulement le coloris ou le motif. ⚠️ Voir § Contradictions.
- **[00:07:19]** `asserted` — **Astuces de récupération d'image**, montrées en direct : changer l'extension à l'enregistrement (`.avif` → `.png`) ; ouvrir l'inspecteur (F12), sélectionner l'image et **suivre l'URL pour obtenir la version en grand** — nettement meilleure que la vignette.
- **[00:07:43]** `asserted` — **Outil de compression : Squoosh.** Réglages retenus : sortie **WebP**, curseur de qualité autour de **75**, `advanced settings` à ignorer, et **effort** (plus bas = meilleure qualité, fichier plus lourd). Traitement **par lot par glisser-déposer**. → entities: [[Squoosh]]
- **[00:09:48]** `asserted` — ⭐ **Arbitrage qualité/poids tranché** : « nous on a besoin de qualité, parce qu'on est des vendeurs — et si nos images sont moches, on ne vend pas ». La compression maximale (8 Ko) est montrée puis rejetée.
- **[00:10:47]** `asserted` — **Outil de nettoyage : cleanup.pictures**, pour retirer le texte incrusté d'une image fournisseur. Conseil d'usage `@00:11:35` : **passer un gros pinceau d'un coup** plutôt que lettre par lettre, sinon la retouche laisse deviner les lettres. → entities: [[cleanup.pictures]]
- **[00:10:27]** `asserted` — ⭐ **ORDRE DES OPÉRATIONS, corrigé en direct** : **retirer le texte d'abord, convertir en WebP ensuite** — l'outil de nettoyage exportant en PNG. L'auteur avait fait l'inverse et le signale.
- **[00:11:58]** `asserted` — ⚠️ **Le résultat du nettoyage est imparfait et conservé tel quel** : « le rendu n'est pas top, donc on va rester sur ça ».
- **[00:12:40]** `asserted` — ⭐ **Vérification centralisée : `Contenu → Fichiers` dans Shopify** liste toutes les images et permet de repérer **celles qui ne sont pas optimisées**. C'est là que l'auteur découvre `@00:13:03` que son fichier **portait l'extension `.webp` mais était resté un PNG de 800 Ko** — renommer ne convertit pas.
- **[00:13:24]** `asserted` — **Texte alternatif dans Shopify** : au minimum reprendre le titre ; mieux, **décrire l'image entière et pas seulement le produit**.
- **[00:13:40]** `asserted` — ⭐ **Dimensions : images produit CARRÉES.** 720×720, **800×800** (préférence de l'auteur), ou 1000×1000. **Éviter le rectangulaire**, sauf pour les bannières.
- **[00:14:26]** `asserted` — **Rattrapage sur une boutique existante** : extension Shopify **VF Image Resizer Plus** — 100 images gratuites par mois puis 2 € par centaine ; une alternative citée offre 50 optimisations gratuites pour 14 $. Ce qu'il faut exiger d'une extension : **qu'elle fasse le titre ET le texte alternatif**. → entities: [[VF Image Resizer Plus]]
- **[00:14:48]** `asserted` — ⚠️ **Limite de l'automatisation** : l'extension nomme toutes les images **à l'identique du titre produit, suffixées 1, 2, 3, 4** — elle ne produit **aucune variation de longue traîne**. Pour les déclinaisons fines, **le faire à la main**.
- **[00:17:04]** `asserted` — ⛔ **Avertissement d'usage** : ne sélectionner **que les images de fiches produit** avant de lancer un traitement par lot — l'outil recadre en carré et convertirait aussi les bannières.

## Contradictions repérées

⚠️ **UNE CLAIM À ENCADRER, PAS À REFUSER — génération de variantes par IA.**
`@00:06:38` propose de **générer par IA le visuel d'une variante manquante** en changeant le coloris ou le motif d'une image existante. Le module 3 pose que la description doit correspondre à ce qui sera livré (3.1 `@00:10:49`), que toute présentation avantageuse destinée à inciter est du `tadlis` (3.4 `@00:21:18`), et que la photo doit montrer **un équivalent** de ce qui sera expédié (3.7.1 `@00:10:14`).

Une variante générée n'est donc pas illicite **par nature** : si le fournisseur vend réellement ce coloris et que le rendu correspond, l'image est un équivalent fidèle. Elle le devient dès que le rendu **s'écarte de la vraie couleur, de la vraie matière ou de la vraie finition** — et une IA n'a aucune connaissance de l'article réel. **Condition à écrire : la variante générée doit être validée contre une photo réelle du fournisseur avant publication**, jamais utilisée pour représenter une variante qu'on n'a pas vue.

⚠️ **Une contradiction pratique interne, utile.** `@00:10:27` : l'ordre correct est nettoyage puis conversion. `@00:13:03` : renommer un fichier en `.webp` ne le convertit pas. Ces deux passages sont des erreurs commises puis corrigées à l'écran — **ils valent mieux que la consigne**, parce qu'ils nomment le piège. Conservés comme tels.

⚠️ **Convergence avec le corpus EcomBoss déjà en wiki.** La contrainte Merchant Center sans texte incrusté (`@00:03:09`) prolonge ce que porte déjà `wiki/sources/2026-08-16-ecom-boss-module-04-k-suspension-gmc-misrepresentation`. Les deux sources décrivent le même arbitre — le Merchant Center — avec des exigences différentes et non contradictoires.

Aucune contradiction avec les sources primaires Google.

## Ce que la couche visuelle ajoute

**Non lue. 56 images** disponibles — la leçon est une démonstration outil par outil. Le mot à mot restitue les valeurs (WebP, 75, 100-300 Ko, 800×800) et les chemins Shopify, **donc l'essentiel est capturé**. Manquent : le rendu comparatif PNG/WebP côte à côte dans Squoosh, et le résultat du nettoyage — que l'auteur juge lui-même « pas top », information déjà présente dans le texte.

Priorité visuelle **moyenne** pour ce module, derrière 9.2, 9.5, 9.8 et 9.12.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau TECHNIQUE** — claims `@00:03:49` + `@00:04:35` + `@00:13:40` : ⭐ **le triplet chiffré à inscrire dans la recette build** — **WebP, 100-300 Ko, carré 800×800**. Aucune de ces valeurs n'était dans le vault.
- **Cerveau TECHNIQUE** — claim `@00:10:27` : **nettoyer puis convertir**, jamais l'inverse. Et **renommer n'est pas convertir** (`@00:13:03`).
- **Cerveau TECHNIQUE** — claim `@00:12:40` : `Contenu → Fichiers` comme **contrôle de fin de build** — repérer ce qui n'est pas optimisé avant le SHIP GATE.
- **Cerveau TECHNIQUE** — claim `@00:05:37` : le texte alternatif est **aussi une exigence d'accessibilité**, pas seulement un signal SEO. Argument supplémentaire pour ne jamais le laisser vide.
- **Cerveau INTENTION** — claim `@00:04:35` : **nommer chaque image d'après sa fiche puis décliner**. Levier de longue traîne gratuit, à faire à la main — aucune extension ne le produit.
- **Cerveau INTENTION** — claim `@00:03:09` : ⛔ **prévoir par produit au moins un visuel sans texte incrusté** pour le flux Merchant Center. Contrainte à poser dès la recette carrousel, pas au moment du flux.
- **Cerveau NICHE** — claim `@00:06:20` : au sourcing, DSers rapatrie les visuels ; **le tri est un travail à part**, et le gate images de l'intake s'applique là.

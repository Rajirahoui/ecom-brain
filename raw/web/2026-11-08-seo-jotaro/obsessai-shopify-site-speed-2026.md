---
title: "Shopify Site Speed: Diagnose and Fix Real Issues (2026)"
source: "https://www.obsessai.com/blog/shopify-site-speed"
author:
  - "[[Aman Bedi]]"
published: 2025-03-08
created: 2026-06-22
description: "Diagnose Shopify speed issues with PageSpeed Insights and Web Vitals, then fix them in priority order. App bloat, image weight, and the Shopify-specific traps."
tags:
  - "clippings"
---
## Vitesse du site Shopify: Comment diagnostiquer et résoudre les problèmes de performance réels

Un guide de diagnostic pour optimiser la vitesse de votre site Shopify: utilisez PageSpeed Insights et le rapport Web Vitals pour identifier les facteurs qui ralentissent votre boutique, puis corrigez-les dans le bon ordre sans installer d’applications supplémentaires.

Par [Aman Bedi](https://www.obsessai.com/about#aman-bedi), fondateur d'Obsess AI Publié 8 mars 2025 Mis à jour 11 mai 2026 11 min de lecture

## Points clés à retenir

- 1 Sur Shopify, le JavaScript des applications est presque toujours le principal facteur limitant la vitesse, et non le code du thème ou le poids des images. Commencez par analyser les applications installées avec PageSpeed Insights.
- 2 Indicateurs Web essentiels cibles: LCP inférieur à 2,5 secondes, INP inférieur à 200 ms, CLS inférieur à 0,1. Ce sont les seuils utilisés par Google comme signaux de classement.
- 3 Le CDN de Shopify gère automatiquement la conversion WebP et l'adaptation du format aux appareils mobiles, mais à partir de votre fichier source. Le chargement d'images de 5 Mo prises avec l'appareil photo ralentit inutilement le chargement des pages.
- 4 Pour une mesure réelle, utilisez Google PageSpeed Insights (données réelles CrUX provenant d'utilisateurs de Chrome) — et non des applications de test de vitesse tierces qui fournissent des estimations.

## Diagnostiquer d'abord, puis réparer.

La plupart des conseils d'optimisation de vitesse pour Shopify se résument à une liste d'optimisations génériques: compresser les images, utiliser un thème rapide, activer le chargement différé. Cette liste n'est pas fausse en soi, mais elle constitue un mauvais point de départ. Vous passerez une heure à optimiser les images d'une boutique dont le véritable goulot d'étranglement est un widget de chat, sans que le temps de chargement ne soit amélioré.

Le point de départ idéal est le diagnostic: identifiez précisément ce qui ralentit votre boutique, puis corrigez-le. Ce guide décrit d’abord la démarche de diagnostic, puis les solutions ciblées aux problèmes identifiés.

---

## Indicateurs Web essentiels en 2026: que faut-il mesurer?

L'algorithme de classement de Google utilise trois Core Web Vitals comme signaux d'expérience utilisateur:

- **Largest Contentful Paint (LCP)** — lorsque le plus grand élément visible a fini de se charger. Objectif: moins de 2,5 secondes sur mobile pour 75 % des utilisateurs.
- **Délai d'interaction avant affichage suivant (INP)**: temps de réponse de la page aux interactions de l'utilisateur (appuis, clics, etc.). Objectif: moins de 200 ms.
- **Décalage cumulatif de la mise en page (CLS)** — mesure le déplacement de la page lors de son chargement. Objectif: inférieur à 0,1.
**Remarque:** Le délai de première entrée (FID) a été abandonné en mars 2024 et remplacé par l’INP. Si un outil, un article de blog ou une description de thème mentionne encore le FID comme indicateur Web vital essentiel, il est obsolète. L’INP est désormais l’indicateur à suivre.

Référence complète sur [la page Core Web Vitals de web.dev](https://web.dev/articles/vitals).

---

## Le processus de diagnostic (15 minutes)

Voici le processus que j'appliquerais à n'importe quelle boutique Shopify avant d'optimiser quoi que ce soit.

### Étape 1: Identifiez votre page à fort trafic la plus lente.

Ouvrez Google Search Console → Core Web Vitals (sous Expérience). Vous y trouverez les pages présentant des problèmes d'optimisation, d'après les données réelles des utilisateurs de Chrome. Sélectionnez la page la plus visitée et défaillante: c'est la cible prioritaire.

Si votre boutique ne dispose pas encore de suffisamment de données du rapport d'expérience utilisateur Chrome (moins de 200 visiteurs mensuels), utilisez plutôt les données de laboratoire de PageSpeed Insights sur votre page la plus consultée issue des analyses.

### Étape 2: Exécutez PageSpeed Insights sur cette page

Rendez-vous sur [PageSpeed Insights](https://pagespeed.web.dev/) et collez l'URL. Vous obtiendrez deux rapports:

- **Données de terrain (en haut de page):** données réelles d’utilisateurs issues de CrUX. C’est ce que Google utilise pour le classement. Faites-leur confiance.
- **Données de laboratoire (ci-dessous):** charge simulée. Utiles pour le diagnostic des causes, mais les valeurs ne correspondent pas exactement aux données de terrain.

Examinez les sections de diagnostic des données de laboratoire dans cet ordre:

### Étape 3: « Réduire l'impact du code tiers »

Cette section est cruciale. Elle répertorie tous les scripts tiers qui chargent la page, ainsi que leur durée de blocage. Scripts d'applications, outils d'analyse, widgets de chat, applications d'avis: tout y figure.

Pour chaque application tierce bloquant plus de 200 ms, demandez-vous: « Est-ce que je l’utilise vraiment? » Si la réponse est non, désinstallez l’application correspondante. Cette simple procédure permet d’obtenir les gains de vitesse les plus importants que j’aie constatés sur les boutiques Shopify.

### Étape 4: « Réduire le JavaScript inutilisé »

C'est étroitement lié. Si un script se charge mais que la majeure partie de son code est inutilisée sur cette page, l'application injecte plus de code que nécessaire. Certaines applications proposent des options permettant de charger les scripts uniquement sur les pages où ils sont utilisés; vérifiez les paramètres de l'application avant de penser à la désinstaller.

### Étape 5: « Dimensionner correctement les images » et « Servir les images dans des formats de nouvelle génération »

Si ces avertissements s'affichent, cela signifie que vos images sources sont trop volumineuses ou que votre thème ne demande pas les versions optimisées pour le CDN. Le CDN de Shopify gère automatiquement la diffusion WebP et l'adaptation du format aux différents écrans sur les thèmes modernes; si vous voyez ces avertissements, c'est que vos fichiers sources sont très volumineux ou que votre thème est ancien.

### Étape 6: « Évitez les changements importants de mise en page »

Problèmes CLS. Le diagnostic indiquera les éléments qui se déplacent. Il s'agit généralement de: images sans dimensions explicites, polices web sans définition `font-display: swap`, bannières fixes qui s'affichent tardivement ou contenu injecté par l'application qui apparaît au-dessus du contenu déjà rendu.

### Étape 7: Vérifiez avec le rapport de vitesse intégré de Shopify

Dans votre interface d'administration Shopify → Boutique en ligne → Thèmes → « Voir le rapport » sous le thème. Le score de vitesse de Shopify vous donne une indication de la position de votre boutique par rapport à la moyenne, ainsi que des estimations d'impact spécifiques aux applications. Ce score est moins précis que celui de PageSpeed Insights, mais il peut servir de vérification initiale.

Après ce diagnostic de 15 minutes, vous saurez précisément quels sont les un ou deux problèmes qui ralentissent le plus le chargement. Il faudra alors les corriger en priorité.

---

## Ce que Shopify fournit nativement (vous n'avez donc pas besoin d'optimiser ce qui est déjà géré).

Avant d'optimiser manuellement, découvrez ce que Shopify fait déjà pour vous:

- **CDN mondial** avec mise en cache en périphérie: vos ressources statiques sont automatiquement servies depuis l’emplacement géographique le plus proche.
- **Conversion automatique WebP** sur le CDN pour les navigateurs modernes, avec des solutions de repli JPG/PNG pour les navigateurs plus anciens.
- **Dimensionnement adaptatif des images**: les thèmes demandent la taille d’image appropriée à chaque appareil, et le CDN diffuse la résolution adéquate.
- **Chargement différé des images** — les thèmes modernes utilisent l' `loading="lazy"` attribut natif sur les images situées sous la ligne de flottaison
- **HTTP/3 et optimisation de la connexion** au niveau de l'infrastructure
- **CSS and JavaScript minification** on theme assets

You do not need an app or a developer for any of this. If you are running a modern Online Store 2.0 theme, you have all of it. The optimization work is for the layers on top.

---

## Fixing the most common issues

### App bloat (the biggest one)

This is the cause of most slow Shopify stores. The fix:

- Audit every installed app. For each, ask: "have I used this in the past 30 days?"
- Uninstall any app that does not have an active use case
- After uninstalling, check the app's documentation to confirm there is no residual code in your theme. Some apps inject script tags directly into `theme.liquid`; uninstalling the app from your admin does not remove those tags. Edit theme code if needed
- Re-run PageSpeed Insights to verify the improvement

Most stores I have audited could remove 2 to 4 apps with no functional impact. The performance improvement is usually significant.

### Source image weight

The Shopify CDN can only optimize from your source files. If you upload 8 MB photos straight from a DSLR, the CDN does extra work and storage is wasted.

Targets for source uploads:

- **Product images:** 2048px on the longest side, under 500 KB
- **Hero/banner images:** 1920px on the longest side, under 300 KB
- **Thumbnails:** generated automatically by the CDN; no separate upload needed

Free compression: [TinyPNG](https://tinypng.com/) for JPEG/PNG, [Squoosh](https://squoosh.app/) for more control. Or use an app like TinyIMG if you need bulk compression across an existing large catalog.

### Custom fonts

Custom web fonts can add render-blocking requests. Practical limits:

- Use at most 2 font families (one for headings, one for body)
- Use `font-display: swap` in the @font-face declaration so text shows immediately in a fallback font while the custom font loads
- Subset fonts to only the character ranges you actually use (Latin only, not full Cyrillic + Arabic + everything)
- Where the design allows, use the system font stack — it loads instantly because no download is needed

Most OS 2.0 themes have font settings in the theme editor. Check those before editing Liquid.

### Third-party scripts that are not apps

Analytics, advertising pixels, A/B testing tools, customer support widgets — these are often added by pasting script tags into theme code, not through the Shopify App Store. They are easy to forget and easy to leave loading after they are no longer needed.

Open `theme.liquid` in your theme code editor and search for `. Audit every script tag:`

``  - Is this still in use? - Does it need to load on every page, or only on specific pages? - Can it be loaded asynchronously (`async` or `defer` attribute)?  For Google Analytics, Google Tag Manager, and Facebook Pixel, the official Shopify integrations are usually better than manually pasted scripts because they load with appropriate timing.  ### Layout shift on product pages  Common causes on Shopify:  - Variant selectors that change page layout when clicked - "Add to Cart" or "Buy Now" buttons that appear after JavaScript loads - Sticky banners (cookie consent, shipping promotions) that appear late  The fix is theme code — explicit dimensions on image containers, reserved space for late-loading UI, and consistent button placement regardless of variant state. If you are not comfortable editing Liquid, this is the place where a few hours of developer help is worth paying for.  ---  ## What not to spend time on  A few things that get recommended in generic speed guides but do not matter much on Shopify:  - **"Enable browser caching."** Shopify handles this. You cannot meaningfully change it. - **"Use a CDN."** Shopify's CDN is built in. You do not need to add another. - **"Minify your CSS and JavaScript."** Shopify does this on theme assets. Manual minification at the theme level is unnecessary. - **"Switch hosting."** Shopify hosts your store. You cannot change hosting. - **"Use AMP for mobile pages."** AMP is being deprecated by Google. Do not invest here in 2026.  If a speed guide tells you to do any of these things on a Shopify store, the guide is likely repackaged WordPress advice.  ---  ## Speed targets by page type  Realistic targets for a well-optimized Shopify store on a modern theme:  | Page type | LCP target | INP target | CLS target | | --- | --- | --- | --- | | Homepage | Under 2.5s | Under 200 ms | Under 0.1 | | Collection pages | Under 2.5s | Under 200 ms | Under 0.1 | | Product pages | Under 2.5s | Under 200 ms | Under 0.1 | | Blog posts | Under 2.0s | Under 200 ms | Under 0.1 | | Cart page | Under 2.0s | Under 200 ms | Under 0.1 |  These are not "best case" numbers — they are achievable on Shopify with reasonable app hygiene and a modern theme. If you are well above any of these, the diagnostic workflow above will identify why.  ---  ## A reasonable maintenance cadence  Speed is not a one-time fix. The maintenance cadence I would suggest:  - **Monthly:** Run PageSpeed Insights on your homepage and your top product page. Compare to last month. Investigate any meaningful regression. - **Every app install:** Re-run PageSpeed Insights after installing any new app. If the app degraded performance, decide whether the trade-off is worth it. - **After any theme update or customization:** Run a full diagnostic. Theme changes are the most common cause of CLS regressions. - **Quarterly:** Review Core Web Vitals in Google Search Console. Field data trends matter more than lab data snapshots.  ---  ## Where to go next  - Shopify SEO playbook — the broader optimization context speed work fits inside - Best Shopify SEO apps — which apps to install, including image-compression apps that actually help - Shopify product page optimization — speed work specific to product pages - Shopify Page Speed Checker — a quick first-pass check on your store  ``
---
type: source
title: "Obsess AI (Aman Bedi), quatre guides Shopify : blogs, thèmes, vitesse, recherche IA"
created: 2026-11-08
updated: 2026-11-08
tags: [shopify, seo, blog, theme, vitesse, core-web-vitals, ai-search, source-vendeur]
sources: "[[raw/web/2026-11-08-seo-jotaro/obsessai-best-shopify-themes-2026]]"
auteur: "Aman Bedi, fondateur d'Obsess AI (app Shopify de rédaction de blog par IA)"
publie: "2025-01-12 à 2026-06-18 (mises à jour mai et juin 2026), capturés en juin 2026, déposés le 2026-11-08"
conflit_interet: "fort et déclaré : chaque guide renvoie vers l'app de l'auteur. Les chiffres (trafic des blogs, part des formats, ×13 des commandes IA) ne sont pas sourcés. La partie technique (thèmes, vitesse) est, elle, argumentée et vérifiable."
---

# Obsess AI, quatre guides Shopify

> [!note] Quatre fichiers, une page
> Même auteur, même site, même période. Bruts dans `raw/web/2026-11-08-seo-jotaro/obsessai-*.md`. Le guide « AI Search Optimization » n'a été capturé que dans ses points clés (le corps manque).

## Résumé

Deux guides techniques utiles (choisir un thème, diagnostiquer la vitesse), un guide de blog à chiffres invérifiables, un guide IA réduit à cinq points clés. Le fil conducteur : ne pas croire les scores publiés, mesurer sa propre boutique, et ne pas changer de thème sans raison.

## Claims

### Blogs (« 15 Best Shopify Blog Examples », 2025-02-05)

- `speculation` : parmi les 15 blogs analysés, guides d'achat 34 % des contenus (3 200 visites par mois et par article), tutoriels 28 %, tendances 16 % (4 100), comparatifs 12 %, histoires de marque 10 %. Aucune méthode de comptage, trafics « 350 000+ » non sourcés.
- `asserted` : trois traits communs : mots-clés réellement cherchés, produits intégrés naturellement, régularité ; démarrer à **2 articles par semaine**, 3 à 5 piliers de contenu, planifier 4 à 8 semaines d'avance. → concepts : [[Cadence de publication]]
- Convergence partielle avec Jotaroo (3 par semaine minimum au lancement) : les deux disent régularité, Jotaroo demande plus.

### Thèmes (« Best Shopify Themes 2026 », 2025-01-12, mis à jour 2026-05-11)

- `asserted` : les scores PageSpeed des comparatifs « n'ont aucune signification pour votre boutique » (même thème vu à 95 et à 62 selon le marchand) ; ce qui compte : Online Store 2.0, maintenance active, sections adaptées, qualité du JSON-LD, test de la démo sans app.
- `asserted` : pour la plupart des boutiques, **Dawn suffit** ; premium seulement pour un besoin précis (lookbook, gros catalogue, mono-produit). Thèmes cités : Impulse, Prestige, Warehouse, Symmetry, Pipeline ; Out of the Sandbox a changé de propriétaire 2024-2025.
- `asserted` : **changer de thème est « l'une des actions SEO les plus risquées »** : JSON-LD, hiérarchie Hn (certains thèmes mettent le logo en H1), liens internes des sections. Procédure : installer en brouillon, reconstruire, auditer l'aperçu, comparer page à page, publier en heure creuse, **Search Console quotidienne deux semaines**. → concepts : [[Bascule de thème]]
- Application vault : le socle thème maison (Horizon, en pause) et la bascule GMC du 14/09 sur Chateliers relèvent de cette procédure ; le vault l'a pratiquée (comparaison de la liste des fichiers après bascule) sans l'avoir écrite comme règle.

### Vitesse (« Shopify Site Speed », 2025-03-08, mis à jour 2026-05-11)

- `asserted` : « le JavaScript des applications est presque toujours le principal facteur limitant, et non le code du thème ou le poids des images ». **Contredit par une mesure du vault** : sur chateliers.com, 73 % du LCP venait d'un `@import` Google Fonts dans le thème (mémoire du 2026-09, polices auto-hébergées depuis). Les deux causes existent ; la claim généralise.
- `cited` : seuils Core Web Vitals, LCP < 2,5 s, INP < 200 ms, CLS < 0,1 au 75e centile mobile ; **FID abandonné en mars 2024, remplacé par INP** ; tout outil qui parle encore de FID est périmé.
- `asserted` : diagnostic en 15 minutes : Search Console → Core Web Vitals, PageSpeed sur la page la plus visitée en défaut, lire « réduire l'impact du code tiers » (désinstaller toute app bloquant plus de 200 ms non utilisée), « JavaScript inutilisé », images, CLS ; une app désinstallée peut laisser ses balises dans `theme.liquid`.
- `asserted` : images source **2048 px et moins de 500 Ko** (produit), 1920 px et moins de 300 Ko (bannière) ; le CDN Shopify convertit en WebP et redimensionne depuis la source. **Contredit** le 100 à 300 Ko de La Meute 9.6 et le 100 Ko de Jotaroo : Obsess parle du fichier téléversé, les deux autres du poids visé ; le CDN réduit l'écart mais ne l'annule pas, puisque la plus grande taille servie reste proche de la source.
- `asserted` : inutile sur Shopify : cache navigateur, CDN tiers, minification manuelle, changement d'hébergeur, AMP (« conseil WordPress reconditionné »). Polices : 2 familles max, `font-display: swap`, sous-ensemble latin.
- `asserted` : cadence : PageSpeed mensuel sur accueil et top fiche, à chaque installation d'app, après toute modification de thème ; Core Web Vitals trimestriels dans la Search Console.

### Recherche IA (« Shopify AI Search Optimization », 2026-06-18, points clés seulement)

- `speculation` : commandes Shopify recommandées par l'IA « multipliées par près de 13 » au T1 2026 en glissement annuel, conversion supérieure au trafic organique. Non sourcé dans la capture.
- `asserted` : les moteurs IA découvrent les produits par les données structurées et les flux ; Google AI Overviews s'appuie sur E-E-A-T et les données structurées, ChatGPT sur l'index Bing et le partenariat catalogue Shopify.
- `asserted` : canal **Agentic Storefront** dans Canaux de vente depuis mai 2026, connecte le catalogue à ChatGPT et Copilot. Converge avec `/agents.md` et `sitemap_agentic_discovery.xml` servis par Shopify, relevés sur calinuage.com le 05/11.
- `asserted` : la structure citée par l'IA est celle des extraits optimisés : H2 en question, réponse autonome de 1 à 2 phrases dessous, FAQPage reliant question et réponse. Converge avec le gabarit d'article des deux stores (FAQ depuis le métachamp, FAQPage).

## Contradictions repérées

| Sujet | Obsess AI | Vault | Statut |
|---|---|---|---|
| Goulot de vitesse | JS des apps « presque toujours » | `@import` polices du thème, 73 % du LCP mesuré | généralisation contredite, les deux gardées |
| Poids d'image | 500 Ko source | 100 à 300 Ko | périmètres différents, écart réel |
| Cadence blog | 2 par semaine | Jotaroo 3 minimum, vault 1 par jour en lancement | fourchettes compatibles |

## Hook opérationnel

`knowledge_domain: technical` · cerveaux : TECHNIQUE (thèmes, bascule, vitesse, polices), INTENTION (format IA, FAQPage). Candidat `/concept-extract` : [[Bascule de thème]] (procédure en 6 points, à inscrire dans la recette build si Raji la confirme).

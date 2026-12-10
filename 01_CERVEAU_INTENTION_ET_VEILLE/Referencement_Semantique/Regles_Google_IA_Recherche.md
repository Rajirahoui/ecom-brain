---
type: methode
title: Règles Google — SEO et IA générative (Aperçus IA, Mode IA)
cerveau: INTENTION
updated: 2026-12-10
sources_verifiees: 2026-12-10
tags: [seo, geo, aeo, ai-overviews, mode-ia, search-console, source-primaire]
aliases:
  - Règles Google IA
---

# 📏 Règles Google — SEO et IA générative

> [!abstract] Mission
> Dire **ce que Google lui-même demande** pour apparaître dans ses fonctionnalités d'IA (Aperçus IA, Mode IA, IA dans Discover), et ce qu'il déclare **inutile**. C'est la couche « source primaire » : quand une méthode du vault, une formation ou un outil dit autre chose sur Google, ce fichier tranche.
> **Périmètre** — Google uniquement. Les autres moteurs génératifs (ChatGPT, Perplexity, Claude) restent traités dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Optimisations_GEO|Optimisations GEO]].
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!important] La position officielle de Google, en une phrase
> Pour Google, **« GEO » et « AEO », c'est du SEO.** Ses réponses IA s'appuient sur son index et ses systèmes de classement (récupération de pages, puis *query fan-out* : le modèle lance plusieurs requêtes voisines). Il n'existe pas de recette IA séparée. Une prestation qui vend une « optimisation IA » se juge avec les critères SEO de Google.

---

## 1. Les 10 règles

| # | Règle | Ce qu'on fait sur un store |
|---|---|---|
| 1 | **Être éligible d'abord.** Une page n'entre dans une réponse IA que si elle est indexée, affichable avec un extrait, et que le site est en **Inclure** dans Search Console | vérifier : pas de `noindex`, pas de `nosnippet` sur les pages utiles, réglage IA de la propriété laissé sur Inclure (§3) |
| 2 | **Contenu non générique.** Google récompense le point de vue de première main (test réel, mesure, usage) et pénalise la reformulation de ce qui existe | chaque fiche et guide porte au moins une donnée **propre** : mesure prise sur l'échantillon, photo réelle, réponse SAV, retour de commande test |
| 3 | **Exact et tenu à jour.** Prix, stock, délais, conditions | même valeur au centime et au jour près entre la page, le JSON-LD et le flux Merchant Center |
| 4 | **Page bien structurée** : sections, intertitres clairs, HTML sémantique (recommandé, pas obligatoire) | H1 unique, H2 = vraies questions du client, specs dans un tableau HTML |
| 5 | **Contenu dans le HTML explorable.** JS selon les bonnes pratiques Google, rien de critique bloqué | specs, FAQ et prix rendus en Liquid, pas injectés par une app tierce |
| 6 | **Images et vidéos de qualité**, selon les règles Google Images / vidéo | photos réelles du produit, alt descriptifs, une vidéo d'usage si on en a une vraie |
| 7 | **Bonne expérience de page** : mobile, rapide, contenu principal évident | voir le volet Perf du SHIP GATE (`00_CERVEAU_MERE/05_SHIP GATE`) |
| 8 | **Pas de pages en masse pour manipuler** le classement ou les réponses IA (*scaled content abuse*), IA ou pas | une page = un cas réellement distinct ; règle déjà portée par [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO\|Mots-clés SEO & GEO]] |
| 9 | **E-commerce : Merchant Center et Google Business Profile** alimentent aussi les réponses IA (fiches produit, infos produit, commerces locaux) | flux approuvé avant toute autre chose — méthode dans [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit\|Merchant Center]] |
| 10 | **Données structurées : utiles, pas magiques.** Aucun schéma spécial pour l'IA ; elles servent aux résultats enrichis | `Product`, `Offer`, `BreadcrumbList`, `Organization` exacts ; rien de plus « pour l'IA » |

## 2. Ce que Google déclare inutile (ne pas y passer de temps pour Google)

| Pratique | Verdict Google | Conséquence dans le vault |
|---|---|---|
| `llms.txt` et autres balisages « spéciaux » | **non utilisés par Google Search** — ni aide, ni pénalité | optionnel, uniquement pour d'autres moteurs ; jamais une case bloquante |
| Découper le contenu en petits blocs (*chunking*) | inutile, **pas de longueur idéale** | le passage autoportant reste une bonne écriture, ce n'est pas une exigence Google |
| Réécrire les pages « pour l'IA », multiplier les variantes longue traîne | inutile, Google comprend synonymes et intention | une page par intention, pas une page par formulation |
| Chercher des mentions sur le web de façon artificielle | peu utile, filtré comme spam | seules les mentions légitimes comptent (`Netlinking_et_Autorite`) |
| Sur-optimiser le schema | pas requis pour l'IA | décrire ce que la page affiche, point |

## 3. Le réglage « IA générative dans la Recherche » (Search Console)

Disponible pour tous les sites depuis le **31 août 2026**. Chemin : **Search Console → Paramètres → IA générative dans la Recherche**.

| Option | Effet |
|---|---|
| **Inclure** (défaut) | le site peut apparaître en lien et servir de source dans les Aperçus IA, le Mode IA et l'IA de Discover |
| **Exclure** | plus aucun lien, impression ni trafic venant de ces fonctionnalités ; le contenu ne sert plus à générer les réponses. Effet en 1-2 jours, parfois plus |
| **Hériter** (défaut d'une propriété enfant) | reprend le réglage du parent configuré le plus proche, sinon celui du domaine |

Ce que ce réglage **ne fait pas** :
- ce n'est **pas un signal de classement** dans la recherche classique ;
- il **ne touche pas** Merchant Center ni Google Ads ;
- il **n'empêche pas l'entraînement** des modèles : pour ça, c'est `Google-Extended` (robots.txt) ;
- pour disparaître de toute la recherche, c'est `noindex`.

> [!check] Décision par défaut pour nos stores : **Inclure**, et ne jamais toucher
> Un store neuf vit de sa visibilité. Exclure ne protège rien d'utile (les concurrents restent cités à notre place) et coupe une source de trafic. On vérifie seulement, au SHIP GATE, que la propriété n'a pas été passée en Exclure par erreur. `Google-Extended` reste un choix séparé, sans effet sur la recherche.

## 4. Mesurer : la console officielle existe maintenant

Fini le relevé uniquement manuel pour Google. Search Console donne :

| Outil | Ce qu'on y lit | Décision qu'il déclenche |
|---|---|---|
| **Rapport de performances IA générative** | impressions dans les Aperçus IA et le Mode IA, pages citées, répartition par pays | quelles fiches/guides sont repris |
| **Part d'impressions** | à quelle fréquence les réponses IA incluent un lien vers le site | part faible sur un sujet clé → mettre la page à jour ou la créer |
| **Rapport Insights** | groupes de requêtes qui mènent aux réponses IA, ceux qui montent | choisir le prochain guide ou la prochaine section FAQ |
| **Mode Comparaison** | deux périodes côte à côte | séparer le stable du saisonnier avant de conclure |
| **Propriétés de plateformes** (YouTube, Instagram, TikTok, X) | performances IA de nos comptes, regroupés avec le site | voir si nos vidéos sont citées |

Règle : ces rapports sont lus à l'**étape 10** avec la méthode de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Diagnostic_SEO_Post_Lancement|Diagnostic SEO post-lancement]]. Le relevé manuel de prompts d'[[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Optimisations_GEO|Optimisations GEO]] § 9 reste la référence pour les **autres** moteurs.

## 5. Commerce agentique — à surveiller, pas à faire

- Google décrit des **agents IA** qui comparent et achètent pour l'utilisateur en lisant le rendu, le DOM et l'arbre d'accessibilité. Un site accessible (boutons nommés, formulaires étiquetés) est donc aussi lisible par un agent.
- **UCP (Universal Commerce Protocol)** permet un achat direct dans le Mode IA et Gemini, via Merchant Center. Au 2026-12-10, la page Google ne vise que **États-Unis, Canada, Australie** (le Royaume-Uni est cité ailleurs) : **pas la France**. Rien à faire tant que la FR n'est pas ouverte ; à revérifier à chaque passe trimestrielle.
- **Business Agent** (conversation avec la marque dans Search) : « selon le modèle d'activité », disponibilité FR non confirmée.

## 6. Checklist « Google IA » — à cocher à l'étape 7a, avec le volet SEO du SHIP GATE

- [ ] Pages utiles indexables : aucun `noindex`, aucun `nosnippet` ou `max-snippet:0` posé par erreur.
- [ ] Propriété Search Console vérifiée, réglage IA générative sur **Inclure** (ou Hériter d'un parent en Inclure).
- [ ] Chaque fiche porte au moins une donnée de première main (mesure, photo réelle, commande test).
- [ ] Prix, stock, délai identiques entre page, JSON-LD et flux Merchant Center.
- [ ] Specs, FAQ et prix présents dans le HTML servi.
- [ ] Aucune série de pages quasi identiques créée pour occuper l'index.
- [ ] Schema `Product`/`Offer`/`BreadcrumbList`/`Organization` valide et fidèle à la page ; aucun balisage « spécial IA ».
- [ ] Merchant Center approuvé ; Google Business Profile créé seulement s'il existe une vraie adresse publique.

## 7. Ce qui reste vrai d'une source à l'autre

Les règles déjà écrites dans le vault (zéro avis fabriqué, zéro chiffre inventé, auteur réel, comparatif honnête) **concordent** avec Google : contenu fiable et centré sur les personnes. Ce fichier ne les remplace pas, il les confirme.

## Sources (lues le 2026-12-10)

- Google Search Central — *Optimizing your website for generative AI features on Google Search*, mis à jour le 2026-12-02 : https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google Search Central — *AI features and your website* : https://developers.google.com/search/docs/appearance/ai-features
- Aide Search Console — *Contrôle de l'IA générative dans la Recherche* : https://support.google.com/webmasters/answer/16908024?hl=fr
- Blog Google — *New opportunities, control and insights for website owners* (2026-06-03, mis à jour le 2026-08-31) : https://blog.google/products-and-platforms/products/search/new-opportunities-control-and-insights-for-website-owners/
- Aide Merchant Center — *About the Universal Commerce Protocol (UCP)* : https://support.google.com/merchants/answer/16837055

> [!warning] Durée de vie
> Google réécrit ces pages souvent. Relire les sources à chaque passe trimestrielle et mettre à jour `sources_verifiees`. Ne jamais citer une règle de ce fichier sans sa date.

---
type: audit
niche: le-sac-chat
site: le-sac-chat.com
date: 2026-09-16
perimetre: "128 articles de /blogs/actualites"
tags: [seo, blog, indexation, cannibalisation]
---

# Audit blog le-sac-chat.com — 2026-09-16

Périmètre : les 128 articles du sitemap `sitemap_blogs_1.xml`, crawlés un par un le 2026-09-16.
Données de position : Ubersuggest, base FR (locId 2250).

## Ce qui va bien

Les 128 articles répondent en 200. Aucun `noindex`. Aucun canonical qui pointe ailleurs.
Aucun titre ni aucune meta description en double. Schema JSON-LD présent partout.
Aucune image sans `alt`. Rien ne bloque techniquement l'indexation.

**Le problème n'est donc pas technique. Il est éditorial et structurel.**

## Problème n° 1 — 20 articles quasi identiques (grappe de juillet)

Vingt articles publiés du 11 au 27 juillet partagent **63 à 69 % de leurs 6-grammes** —
mesuré sur le corps de l'article seul, boilerplate exclu. Même gabarit, mêmes phrases,
seul le contexte change (voiture / taxi / train / pluie / nuit…). Tous font 1 078 à 1 153 mots.

Exemple mot à mot, deux articles différents :

> « Un sac de transport pour chat se juge dans une situation réelle, pas seulement sur une belle photo. »
> « Le premier critère, c'est la stabilité. »

Liste :

```
sac-chat-extensible-espace-en-plus                    sac-de-voyage-pour-chat-nuit-avant-depart
sac-de-transport-chat-avion-cabine-depart             sac-pour-chat-appartement-habituer-avant-depart
sac-de-transport-chat-pluie-proteger-sans-etouffer    sac-pour-chat-lourd-transport-stable
sac-de-transport-chat-train-trajet-calme              sac-pour-chat-senior-transport-doux-stable
sac-de-transport-pour-chat-erreurs-qui-stressent      sac-pour-chat-stresse-transport-rassurant
sac-de-transport-pour-chat-propre-poils-odeurs        sac-pour-transporter-son-chat-longtemps
sac-de-transport-pour-chat-voiture-sans-stress        sac-pour-transporter-son-chat-taxi-vtc
sac-de-transport-pour-chaton-taille-fond-fermeture    sac-pour-transporter-son-chat-veterinaire
sac-de-transport-pour-deux-chats-bonne-idee-ou-piege  sac-souple-pour-chat-ou-caisse-selon-trajet
sac-de-voyage-pour-chat-ete-air-chaleur               transport-pour-chat-qui-miaule-sac-sans-paniquer
```

Aucun des 20 n'a de position mesurée dans Ubersuggest. C'est cohérent : Google garde
un exemplaire d'un gabarit et laisse tomber les autres.

## Problème n° 2 — 9 paires qui visent la même requête

- `combien-de-temps-un-chat-peut-il-rester-dans-un-sac` (2465 mots) **vs** `combien-de-temps-un-chat-peut-rester-dans-une-cage-de-transport` (1565 mots)
- `combien-de-temps-un-chat-peut-il-rester-dans-un-sac` (2465 mots) **vs** `combien-de-temps-un-chat-peut-il-rester-dans-un-sac-de-voyage` (1833 mots)
- `combien-de-temps-un-chat-peut-rester-dans-une-cage-de-transport` (1565 mots) **vs** `combien-de-temps-un-chat-peut-il-rester-dans-un-sac-de-voyage` (1833 mots)
- `comment-emmener-mon-chat-en-promenade-dans-un-sac-a-dos` (2979 mots) **vs** `puis-je-emmener-mon-chat-en-promenade-dans-un-sac-a-dos` (3075 mots)
- `les-sacs-a-dos-pour-chats-est-ce-une-bonne-idee` (1370 mots) **vs** `sac-a-dos-pour-chat-bonne-idee-ou-danger` (3183 mots)
- `comment-faire-5h-de-route-avec-un-chat` (902 mots) **vs** `comment-faire-8h-de-route-avec-un-chat` (2282 mots)
- `comment-transporter-un-chat-pour-un-long-trajet` (3096 mots) **vs** `quels-sont-les-meilleurs-sacs-de-transport-pour-un-long-trajet-en-voiture-avec-un-chat-stresse` (4530 mots)
- `que-choisir-entre-griffe-d-amour-et-le-sac-chat` (1939 mots) **vs** `griffe-damour-avis-alternatives` (1322 mots)
- `voyager-avec-son-chat-en-voiture` (2027 mots) **vs** `sac-de-transport-pour-chat-voiture-sans-stress` (1105 mots)

Cas déjà arbitré par Google : `puis-je-emmener-mon-chat-en-promenade-dans-un-sac-a-dos-1`
(ancienne URL, 301 vers la version sans `-1`) garde la position 11 sur
« promener son chat dans un sac ». L'URL vivante, elle, n'a aucune position.

## Problème n° 3 — profondeur de clic

Le blog pagine à **6 articles par page → 22 pages**. Le pager n'affiche que les liens
vers les pages 2, 3 et 22. Les articles des pages 4 à 21 sont à 4 clics et plus de la
racine, sans chemin direct. Sur un domaine à **DA 7**, c'est la première cause
de pages jamais crawlées.

## Problème n° 4 — maillage interne quasi nul

Liens internes sortants par article (produits, collections, autres articles) :

| liens | articles |
|---|---|
| 0 | 25 |
| 1 | 47 |
| 2 | 18 |
| 3 | 5 |
| 4 | 33 |

**90 articles sur 128 ont 2 liens internes ou moins.** Aucun cocon. Aucun article ne
reçoit de jus des autres.

## Problème n° 5 — réglages à corriger

- `robots.txt` : la directive est `Sitemap: /sitemap.xml`, en **chemin relatif**.
  Le protocole exige une URL absolue — Google ignore cette ligne.
  Corriger en `Sitemap: https://le-sac-chat.com/sitemap.xml`.
- **53 balises title dépassent 65 caractères** (jusqu'à 88) — tronquées dans la SERP.
- **10 meta descriptions à 320 caractères**, soit le double de la limite utile.
- 2 articles avec 2 `h1` : `le-sac-chat-vs-zoomalia-sac-transport-chat`,
  `sac-a-dos-pour-chat-comment-choisir`.
- 1 article vide : `sac-de-transport-pour-chat-choisir-bon-modele`, **115 mots**, 0 lien interne.

## Visibilité mesurée

Ubersuggest voit **46 mots-clés positionnés** sur tout le domaine, répartis sur
**21 URL**, dont **16 articles de blog sur 128**. Trafic organique estimé : 526/mois,
DA 7, 25 backlinks / 23 domaines référents.

> [!warning] Ce que ce chiffre n'est PAS
> Ubersuggest mesure des positions, pas l'indexation. Un article peut être indexé et
> n'avoir aucune position. **Le compte exact des pages non indexées ne se lit que dans
> Google Search Console** (Indexation → Pages), et GSC n'est pas branché ici.

## Ordre de réparation proposé

1. `robots.txt` — URL absolue du sitemap. Une ligne, effet immédiat.
2. Les 9 paires cannibales : garder la version longue, fusionner le contenu utile,
   **301** la perdante vers la gagnante.
3. La grappe des 20 : soit réécriture réelle article par article, soit fusion en
   2-3 guides « selon le trajet » avec 301 des autres. **Décision de Raji.**
4. Maillage : un bloc « à lire ensuite » de 3 liens contextuels par article,
   plus un hub par thème (avion, voiture, train, vétérinaire, race, marque) pour
   casser la profondeur de 22 pages.
5. Titles > 65 c et metas > 165 c — passe mécanique.
6. `sac-de-transport-pour-chat-choisir-bon-modele` : étoffer ou supprimer + 301.

Données brutes du crawl : `/private/tmp/.../scratchpad/crawl.json` (session du 16/09).

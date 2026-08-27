---
type: concept
title: Position moyenne
aliases: [Position moyenne GSC, Position Search Console, Rang moyen, Volatilité de la SERP]
topics: []
knowledge_domain: ecommerce
cerveaux: [INTENTION]
relations:
  - {type: complète, target: "[[SERP]]"}
created: 2026-08-27
updated: 2026-08-27
tags: [seo, search-console, diagnostic, serp, metrique]
---

# Position moyenne

## Définition synthétique

La métrique de la Search Console qui indique le rang moyen auquel une page apparaît. C'est celle que tout le monde regarde en premier — et **celle qui trompe le plus**.

Elle n'a de sens qu'à un seul niveau d'agrégation : le mot-clé. Partout ailleurs, elle mélange des situations qui n'ont rien à voir.

## Points importants

- ⭐⭐ **Trois raisons cumulées de s'en méfier** : c'est une **moyenne**, donc elle masque la dispersion (16 peut recouvrir des passages en 9ᵉ et en 28ᵉ) · elle **ignore les encarts**, donc une présence en bloc images ou vidéos n'y apparaît pas · elle **s'agrège à des niveaux qui n'ont pas de sens**.
- **Position moyenne d'un site : « ça ne veut absolument rien dire ».** D'une page : « ça n'a aucun sens » — une page se positionne sur des dizaines de requêtes de difficulté hétérogène. **D'un mot-clé** : lisible, et il faut ensuite regarder quelle page s'y positionne.
- ⭐ **Les clics et les impressions sont « beaucoup plus parlants ».** La position sert à ordonner une file de travail, pas à conclure.
- **La fenêtre de temps fait partie de la lecture** : 7,3 sur trois mois et 2,5 sur les sept derniers jours ne racontent pas la même chose. Le geste utile est la comparaison période contre période.
- ⭐ **Une position bouge sans qu'on y soit pour rien.** La SERP est volatile par construction : concurrents, localisation, appareil, demande ponctuelle, et **évolution des encarts eux-mêmes** (contenus Instagram indexés, vidéos courtes, AI Overview).
- **Mobile et PC donnent des positions différentes** pour un index unique — ce sont les SERP servies qui diffèrent, pas l'index.

## Méthodes

**Ce qui se pilote et ce qui ne se pilote pas** — la distinction gouverne tout diagnostic :

| Cause d'un mouvement | Pilotable | Horizon |
|---|---|---|
| Concurrence | oui | redevenir meilleur |
| Saisonnalité | oui, par anticipation | connue d'avance |
| **Évolution de la SERP** | **non** | « on ne sait pas quand elle change » |

**La position au pixel** — être premier ne dit rien de la place réellement occupée à l'écran : « on peut être premier mais il faut scroller dix fois pour nous voir, et troisième sans avoir besoin de scroller ». Chaque encart au-dessus du résultat naturel ajoute du scroll et dilue le clic.

**L'usage utile de la métrique** : filtrer sur **position > 9,9** pour isoler ce qui est en page 2, trier par impressions décroissantes, et travailler ce qui cumule le plus d'impressions avec la position la plus proche de 10. C'est le gisement le moins cher — passer de 11ᵉ à 8ᵉ change plus le trafic que de 40ᵉ à 25ᵉ.

## Chiffres

- Filtre **position > 9,9** pour isoler la page 2 et au-delà — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp]] @00:01:00)

## Contradictions / points de vue

- ⚠️ **Une claim de mécanisme écartée** : « les clics vont varier, ça peut faire une modification du classement ». Le **CTR comme facteur de classement direct** n'est soutenu par aucune primaire, et le socle Google ingéré le 24/08 est explicite. Claim conservée comme mémoire de ce que la source affirme, jamais promue.
- ⚠️ **La hiérarchie voir / scroller / cliquer** et ses pourcentages (100 %, ~80 %, ~60 %, ~40 %) sont une **classification d'auteur**, présentée comme telle, sans mesure publiée. Grille de raisonnement, jamais mesure.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp]] @00:00:40 — le scepticisme argumenté et les trois niveaux d'agrégation.
- [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp]] @00:01:05 — la volatilité et ses causes.
- [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp]] @00:00:50 — la position au pixel.
- [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp]] @00:01:40 — un seul index, des SERP différentes.

## Concepts liés

- [[SERP]] — `complète` : la position décrit un rang dans une page de résultats qui bouge en permanence.
- [[Analyse de la page qui classe]] — voisinage : même principe appliqué à un concurrent — la moyenne ne dit rien, la page dit tout.
- [[Saisonnalité]] — voisinage : on peut gagner des positions et perdre des impressions.

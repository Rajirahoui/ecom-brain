---
type: methode
title: Diagnostic SEO après mise en ligne — lire la Search Console, interpréter un mouvement
cerveau: INTENTION
updated: 2026-08-27
tags: [seo, search-console, serp, diagnostic, volatilite, saisonnalite]
---

# 🔬 Diagnostic SEO après mise en ligne

> [!abstract] Mission
> Ce cerveau savait **construire** — carte de mots-clés, silo, on-page, netlinking — et pas **diagnostiquer**. Ce fichier ouvre le versant manquant : que faire quand le site est en ligne, qu'il y a de la donnée, et que quelque chose bouge.
>
> **Entrées** — un store indexé depuis assez longtemps pour avoir de la donnée en Search Console · la carte de mots-clés de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO|Mots-clés SEO & GEO]].
> **Sortie** — `Niches/<niche>/SEO — Journal de diagnostic.md` : une ligne datée par mouvement constaté, avec la cause imputée et l'action décidée.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!danger] Ce fichier ne s'ouvre jamais avant l'étape 10
> Il suppose un store en ligne, indexé, avec plusieurs semaines de données. Le lire pendant la construction revient à diagnostiquer un trafic qui n'existe pas encore.

---

## 1. La position moyenne ne dit presque rien — et c'est le point de départ

C'est la métrique que tout le monde regarde en premier, et c'est celle qui trompe le plus. Trois raisons cumulées, dans l'ordre de gravité :

1. **C'est une moyenne**, donc elle masque la dispersion. Une position moyenne de 16 peut recouvrir des passages en 9ᵉ et en 28ᵉ.
2. **Elle ignore les encarts.** Être présent dans le bloc images ou vidéos n'y apparaît pas — la métrique ne décrit qu'une partie de la visibilité réelle.
3. **Elle s'agrège à des niveaux qui n'ont pas de sens.**

| Niveau d'agrégation | Ce que ça vaut |
|---|---|
| Position moyenne **du site** | rien — « ça ne veut absolument rien dire » |
| Position moyenne **d'une page** | rien non plus — une page se positionne sur des dizaines de requêtes de difficulté hétérogène |
| Position moyenne **d'un mot-clé** | lisible — et il faut ensuite regarder **quelle page** s'y positionne |

**Ce qu'on regarde à la place** : les **clics** et les **impressions**, « beaucoup plus parlants ». La position sert à ordonner une file de travail, pas à conclure.

**La fenêtre de temps fait partie de la lecture.** Une position moyenne de 7,3 sur trois mois et de 2,5 sur les sept derniers jours ne racontent pas la même chose. Le geste utile est la **comparaison période contre période** (trois mois contre les trois précédents), pas la lecture d'un chiffre isolé.

## 2. Diagnostiquer une baisse — trois questions, dans cet ordre

**Quand → Où → Pourquoi.** L'ordre n'est pas cosmétique : commencer par le pourquoi produit des hypothèses qu'aucune donnée ne départage.

1. **Quand** — le mois dernier, les derniers jours, ou une pente installée depuis trois mois ? Une chute nette et une érosion lente n'ont pas les mêmes causes.
2. **Où** — quelles pages précisément. **La courbe globale ment** : des pages peuvent chuter sans que la tendance du site bouge. On filtre par page, par requête, ou par motif d'URL.
3. **Pourquoi** — seulement maintenant, et en écartant d'abord les causes externes du § 3.

> [!check] Décision du 2026-08-27 — les causes externes s'écartent AVANT de chercher une cause interne
> Le réflexe naturel devant une baisse est de chercher ce qu'on a mal fait. Trois causes n'appellent pourtant **aucune correction**, et les traiter comme des erreurs fait modifier un site qui n'avait rien. Elles se vérifient dans cet ordre, avant toute autre hypothèse : **la volatilité** (§ 3), **la saisonnalité du mot-clé** (§ 4), **le canal mobile/PC** (§ 5). Ce n'est qu'une fois les trois écartées qu'on cherche une cause imputable — contenu, technique, concurrence, ou une modification qu'on a soi-même introduite. Ce garde-fou vaut aussi en sens inverse : une **hausse** peut n'être qu'un retour de saison, et ne prouve pas que la dernière optimisation a fonctionné. Sources : `wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp`.

## 3. La volatilité — ce qui bouge tout seul

**La SERP est volatile par définition.** Les positions montent et descendent en permanence, pour des causes qu'on ne contrôle pas :

- **les concurrents évoluent** — c'est la seule cause de cette liste sur laquelle on a la main ;
- **la localisation et l'appareil** changent les résultats servis ;
- **la demande fluctue** — un sujet devient viral, une actualité déplace l'attention ;
- ⭐ **la SERP elle-même évolue** : nouveaux encarts, contenus Instagram désormais indexés, vidéos courtes, AI Overview qui rend les pages de résultats mixtes.

**Conséquence opératoire : une baisse ponctuelle n'est pas un problème SEO.** Sans cette notion, on impute à son propre site un mouvement qui vient d'ailleurs.

**Ce qui se pilote et ce qui ne se pilote pas** — la distinction structure tout le fichier :

| Cause | Pilotable ? | Horizon |
|---|---|---|
| Concurrence | oui | on redevient meilleur qu'eux |
| Saisonnalité | oui, par anticipation | on la connaît d'avance, on prépare |
| **Évolution de la SERP** | **non** | « on ne sait pas quand elle change » ; s'y adapter est long |

## 4. La saisonnalité d'un mot-clé — à ne pas confondre avec la saisonnalité de la niche

> [!warning] Deux choses portent le même nom et n'interviennent pas au même moment
> **La saisonnalité de la niche** est un **veto d'entrée** : `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 2, veto **V7**, plancher Google Trends à 50 hors pic. Elle décide si on ouvre la niche.
> **La saisonnalité d'un mot-clé** est un **motif de diagnostic** : à l'intérieur d'une niche parfaitement stable, certains mots-clés piquent à un moment de l'année. Elle n'a jamais valeur de rejet — elle explique un mouvement.
> Les deux sont légitimes. Les confondre conduit soit à rejeter une bonne niche, soit à chercher une cause interne à une baisse normale.

- **Une niche non saisonnière contient des mots-clés qui le sont.** Une boutique de produits naturels reste stable toute l'année pendant que ses dattes piquent à l'Aïd.
- ⭐ **On peut gagner des positions et perdre des impressions.** Quand la demande baisse, les impressions descendent **même à position égale ou meilleure**. C'est le motif de baisse le plus facile à mal lire.
- **Une courbe de saisonnalité juste se lit d'une année sur l'autre**, jamais sur une période glissante courte.

## 5. Mobile et PC — un seul index, deux SERP

- **Google n'a qu'un seul index**, commun au mobile, au PC et à la tablette. Ce ne sont pas les index qui diffèrent, ce sont **les SERP servies**.
- **La version mobile est la référence.**
- **Une page peut être 24ᵉ sur mobile et absente sur PC**, ou l'inverse — les blocs affichés ne sont pas les mêmes (vidéos courtes, actualités et réseaux sociaux ressortent davantage sur mobile).
- ⭐ **Suivre mobile et PC séparément.** La vue par défaut de la Search Console les additionne, ce qui éloigne du réel.

**La position au pixel** — être premier ne dit rien de la place réellement occupée à l'écran : « on peut être premier mais il faut scroller dix fois pour nous voir, et troisième sans avoir besoin de scroller ». Chaque encart au-dessus du résultat naturel ajoute du scroll et dilue le clic.

> [!note] Une grille de raisonnement, pas une mesure
> La hiérarchie des interactions coûteuses — **voir, scroller, cliquer**, chaque cran perdant du monde — et ses pourcentages (100 %, ~80 %, ~60 %, ~40 %) sont une **classification d'auteur**, présentée comme telle par sa source, tirée de l'observation de sites clients et sans mesure publiée. On raisonne avec, on ne chiffre jamais avec.

## 6. Passer de la page 2 à la page 1 — le gisement le moins cher

La méthode la plus rentable une fois qu'il y a de la donnée, parce qu'elle travaille ce qui est **déjà presque en place** :

1. Dans la Search Console, **filtrer sur position > 9,9** — ce qui isole tout ce qui est en page 2 et au-delà.
2. Trier par **impressions décroissantes**.
3. Retenir le mot-clé qui cumule **le plus d'impressions** et **la position la plus proche de 10**.
4. Travailler cette page : intention servie, title, couverture sémantique, maillage entrant.

C'est le seul endroit du SEO où l'effort marginal est aussi faible pour un gain de clics aussi direct — passer de 11ᵉ à 8ᵉ change davantage le trafic que passer de 40ᵉ à 25ᵉ.

## 7. Les quatre métriques de la Search Console

| Métrique | Ce qu'elle mesure | Piège |
|---|---|---|
| **Clics** | visites organiques réelles | — |
| **Impressions** | apparitions dans les résultats | baissent avec la saison à position constante (§ 4) |
| **CTR** | clics ÷ impressions | dépend du title, de la meta description **et** des encarts au-dessus |
| **Position moyenne** | moyenne pondérée | ne vaut qu'au niveau mot-clé (§ 1) |

**Périmètre par défaut** : la vue additionne mobile, tablette et PC, et ne compte que l'organique — les encarts sponsorisés en sont exclus, mais **les clics venus du bloc images comptent**. Les onglets Images, Vidéo et Actualités se consultent séparément.

## 8. Anti-patterns

1. **Conclure sur la position moyenne d'un site ou d'une page.** Elle ne veut rien dire à ces niveaux.
2. **Chercher une cause interne avant d'avoir écarté volatilité, saisonnalité et canal.**
3. **Lire la courbe globale** et conclure que rien ne bouge, alors que des pages chutent.
4. **Additionner mobile et PC** puis s'étonner qu'une position ne corresponde à rien de constaté.
5. **Prendre une hausse pour une victoire** — c'est peut-être la saison qui remonte.
6. **Traiter les pourcentages voir/scroller/cliquer comme des mesures.**
7. **Travailler une page en position 40** quand il y a des pages en position 11 avec des impressions.
8. **Modifier plusieurs choses à la fois** sur une page en diagnostic : le mouvement suivant devient illisible. Même discipline qu'en pilotage d'enchères (`01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe.md` § 3).

## 9. Definition of done

- [ ] Mouvement daté au journal de diagnostic, avec sa fenêtre de comparaison (période contre période précédente).
- [ ] Les trois questions passées dans l'ordre : **quand**, **où**, puis **pourquoi**.
- [ ] Les trois causes externes explicitement écartées et écrites : volatilité · saisonnalité du mot-clé · canal mobile/PC.
- [ ] Analyse descendue au niveau **page** et **mot-clé** ; jamais conclue sur une moyenne de site.
- [ ] Mobile et PC lus séparément quand le mouvement porte sur des positions.
- [ ] Cause imputée par écrit **avant** toute modification, et une seule variable modifiée à la fois.
- [ ] File « page 2 → page 1 » rafraîchie : filtre position > 9,9, tri par impressions, cible retenue.

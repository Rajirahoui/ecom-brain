# Design — Intégration du corpus « Obsidian Google » dans Ecom Brain

Date : 2026-08-24 · Statut : validé par Raji (design en chat, 2026-08-24) · Mode : ATELIER (structure du vault) + INTELLIGENCE (ingest)

---

## 1. Origine et constat

`~/Downloads/Obsidian Google` est l'ancêtre du vault actuel : un « cerveau Google » de juillet-août 2026, bâti autour d'un store réel (`le-sac-chat.com`) et de la formation La Meute (338 vidéos transcrites, 94 h 44).

La doctrine SEO de ce corpus est **déjà absorbée** dans le cerveau INTENTION actuel via la distillation EcomBoss du 2026-08-15 — mapping mots-clés, intentions, cannibalisation, silo, méga-menu, veille SERP, GEO, politique netlinking. Sur ces sujets, la version actuelle est plus forte et **ne se rejoue pas**.

Ce qui manque au vault actuel, et que ce corpus apporte :

| Manque | Nature |
|---|---|
| Aucun retour d'expérience mesuré — l'étape 10 n'a jamais tourné | données réelles |
| Aucune méthode d'exploitation Search Console | trou de méthode |
| Aucune boucle de production de contenu après le live | trou de méthode **et** de pipeline |
| Netlinking : politique tranchée, mécanique d'exécution absente | trou de méthode |
| Micro-règles on-page absentes de la Recette build | trou de recette |
| 128 transcripts La Meute manquants (210 sur 338) | matière brute |

**Le constat structurel :** le pipeline s'arrête au build et à un feedback loop ponctuel. Le trafic organique, lui, se produit par des mois d'entretien. Le corpus le démontre par l'échec : un blog de 112 articles publié quotidiennement, sans un seul lien vers les collections, dont Google a refusé d'indexer la majorité.

## 2. Régime des données `le-sac-chat.com`

Le site appartient à un ami de Raji, pas à l'usine. Quatre décisions arrêtées le 2026-08-23 :

| Point | Décision |
|---|---|
| Accès | **Archive figée.** Aucun relevé frais. Toute donnée est datée du 2026-08-03 et ne se présente jamais comme actuelle. |
| Consentement | **Accordé** par le propriétaire. Chiffres de trafic et d'indexation compris. |
| Nommage | **Réel en source, anonyme en concept.** La page `wiki/sources/` nomme le domaine ; les concepts distillés portent le pattern sans le domaine. |
| Périmètre | **Leçons + recettes rendues génériques.** Pas le journal opérationnel du store. |

**Conséquence de gestion :** `le-sac-chat` n'entre **pas** au `🗂️ DASHBOARD`. Ce n'est pas une niche de l'usine, c'est une source d'intelligence.

## 3. Décision d'architecture — étape 11 du pipeline

Le PLAYBOOK gagne une **étape 11 « Exploitation & entretien »**, pilotée par le cerveau `01_CERVEAU_INTENTION_ET_VEILLE`, explicitement sans fin.

Frontière avec l'étape 10, qui ne bouge pas :

| Étape | Objet | Horizon |
|---|---|---|
| 10 — Feedback loop | capitaliser pour le store **N+1** : ce qui a marché part au wiki | ponctuel (J+7 / J+30) |
| **11 — Exploitation & entretien** | faire monter le store **N** : positions, indexation, contenu, autorité | continu, sans terme |

Ce que l'étape 11 déclenche : relevé Search Console (hebdomadaire), file éditoriale pilotée par la donnée, arbitrage publier/fusionner/refresh, netlinking séquencé, et la veille sémantique qui existait déjà sans point d'entrée dans le fil.

Alternatives écartées : élargir l'étape 10 (mélange deux horizons différents dans une seule entrée) ; loger l'exploitation hors pipeline comme la veille (reproduit la panne qu'on corrige — ce qui n'est pas dans le fil n'est jamais déclenché).

**Statuts DASHBOARD :** `live` cesse d'être l'état terminal actif. La chaîne devient `… → gate → live → feedback → exploitation`, où `exploitation` est l'état stable dans lequel un store demeure.

## 4. Chantier 1 — Ingest wiki du cas le-sac-chat

Mode INTELLIGENCE. **Lire `wiki/_SCHEMA` avant d'écrire la première ligne** — layout, frontmatter, labels de confiance et formats y vivent, et ce chantier n'a pas le droit de les improviser.

**Source** — `wiki/sources/2026-08-03-le-sac-chat-audit-seo.md`, portant en tête : domaine nommé, propriétaire tiers, accord obtenu, **archive figée au 2026-08-03**, aucune donnée rafraîchie depuis.

**Concepts** — anti-doublon obligatoire contre les ~80 concepts existants avant toute création. `Cannibalisation`, `Maillage interne`, `Backlink`, `Domaine référent`, `Empreinte SEO` existent : on les **enrichit**, on ne crée pas de jumeau.

Candidats à la création, chacun à résoudre contre l'existant :

| Concept | Ce qu'il porte |
|---|---|
| Blog sans maillage commercial | 112 articles ne se liant qu'entre eux : le jus part dans le vide |
| Explorée actuellement non indexée | verdict de qualité, pas panne technique ; cadence à réduire, pas à rattraper |
| Fusion de cluster | 8 articles de même intention → 1 pilier enrichi + 301 |
| Quota d'indexation manuelle | ~10 URL/jour, jamais grillé entièrement |
| Page cible unique | désigner une seule page candidate sur la requête tête, et l'imposer par le maillage |
| Données lab contre données terrain | le lab est plus pessimiste que le terrain ; on décide sur le terrain |
| Article capture de marque | requêtes de marque concurrente, bas de funnel, sous garde-fous |

Chaque concept cite la source et porte son label de confiance. Aucun chiffre anonymisé ne perd sa date.

## 5. Chantier 2 — Cerveau 01 : les méthodes manquantes

### 5.1 Nouveau sous-dossier `Exploitation_et_Mesure/`

Le cerveau a trois axes (`Referencement_Semantique/`, `Google_Ads_Search_PMax/`, `Veille_Concurrentielle/`). La mesure est le quatrième, et il porte l'étape 11.

### 5.2 `Exploitation_et_Mesure/Search_Console_et_Mesure.md` (création)

Frontmatter : `type: methode` · `cerveau: INTENTION` · `updated: 2026-08-24`.

| § | Contenu |
|---|---|
| Mission | seule source de données **exactes** du SEO, là où tout le reste du cerveau travaille sur des estimations propriétaires |
| Mise en place | propriété de type Domaine, validation par enregistrement TXT en DNS, soumission du sitemap, premières demandes d'indexation |
| Les 4 métriques | impression · clic · CTR moyen (**le levier le moins cher** : titre et méta gagnent des clics sans changer de position) · position moyenne (seule où plus bas est meilleur) |
| Routine par bande de position | 4-15 → réécrire title/meta pour le CTR · 11-20 → renforcer la page · absent → vérifier l'indexation avant tout le reste |
| Lecture de l'index | « explorée, actuellement non indexée » = verdict de qualité · « autre page avec balise canonique correcte » = normal, s'ignore · 404 = priorité haute · un gros volume de non-indexées en e-commerce n'est pas une panne |
| Quota d'indexation | ~10 URL/jour ; prioriser ; ne jamais tout consommer |
| Lab contre terrain | les données de laboratoire sont plus pessimistes que le terrain ; la décision se prend sur le terrain, avec sa date |
| Arbitrage de page morte | page en ligne depuis ~1 an, sans position ni vente → retravailler ou supprimer, jamais laisser |
| Anti-patterns · Definition of done | — |

### 5.3 `Exploitation_et_Mesure/Boucle_Editoriale.md` (création)

| § | Contenu |
|---|---|
| Mission | décider **quoi** écrire ensuite et **quand ne pas écrire**. Entrées : relevés Search Console, carte de mots-clés, veille. Sortie : file éditoriale datée + un brief par article |
| Le geste central | arbitrage **publier / fusionner / refresh** avant toute rédaction. Le corpus mesure que 112 articles sans maillage valent moins que quelques dizaines maillés |
| File éditoriale | pilotée par les impressions sans clic et les positions 11-30, pas par l'inspiration ; une ligne = un mot-clé, un statut, une date |
| Sources de sujets | questions réellement posées en SERP (1 question = 1 article), suggestions du moteur, requêtes remontées par la Search Console, questions SAV |
| Cadence | la constance prime sur le volume ; ne jamais rattraper un retard en publiant plusieurs articles le même jour ; la cadence se réduit quand l'indexation décroche |
| Maillage commercial | **règle bloquante** : aucun article ne se publie sans lien descendant vers la collection ou le produit qu'il sert, en ancre descriptive |
| Refresh des pages perdues | plafond quotidien, sauvegarde avant modification, indexation demandée dans le quota du jour |
| Capture de marque | requêtes de marque concurrente ; garde-fous : faits publics vérifiables uniquement, zéro dénigrement, zéro confusion sur qui publie, le concurrent gagne là où il gagne réellement. Cadence plafonnée |
| Frontière de cerveau | le 01 décide quoi écrire et quand ; le 02 écrit. Le livrable remis au 02 est un brief par article |
| Anti-patterns · Definition of done | — |

### 5.4 `Referencement_Semantique/Netlinking_et_Autorite.md` (édition)

Le § 3 tranche la politique et s'arrête là où il écrit lui-même « préférence non arbitrée ». On lui ajoute la **mécanique d'exécution** qui manque, sans toucher à l'arbitrage du 2026-08-15 :

- checklist de qualification d'une source, en 8 points ordonnés, dont **re-vérifier l'indexation de la page porteuse 1 à 2 semaines après la pose** (un lien sur page non indexée vaut zéro) ;
- répartition d'ancres sur dix liens : majorité de semi-optimisées, minorité d'exactes, reste en marque, URL nue ou générique ; jamais deux ancres exactes vers la même page depuis un même article ;
- rythme d'un domaine jeune, progressif, jamais en rafale — la progressivité **est** le signal ;
- séquencement des cibles : accueil d'abord, puis les collections qui montent en impressions dans la Search Console, fiches produit en dernier recours ;
- registre daté des liens posés, pour piloter le ratio réel plutôt que l'intention.

Ce qui reste refusé sans changement : PBN, liens dissimulés en CSS, domaines expirés montés en réseau, ancres exactes en masse, échanges réciproques systématiques.

### 5.4 bis — Les seuils chiffrés sont des valeurs de passage

Le corpus donne des nombres, mais il les donne comme repères d'un opérateur qui vend une formation, sans mesure publiée. Le vault les applique faute de mieux, **les écrit avec cette mention**, et les remplace par les siens dès qu'une niche aura tourné. Ils sont explicités ici pour que l'implémentation ne les devine pas :

| Seuil | Valeur de passage | Où |
|---|---|---|
| Répartition d'ancres sur 10 liens | ~5 semi-optimisées · 2-3 exactes · le reste en marque, URL nue ou générique | Netlinking § 3 bis |
| Rythme de pose, domaine jeune | 3-4 liens/semaine, jamais en rafale | Netlinking § 3 bis |
| Quota d'indexation manuelle | ~10 URL/jour, dont une marge réservée à la publication du jour | Search Console |
| Plafond de refresh quotidien | jusqu'à 10 pages/jour, moins si la qualité n'est pas tenable | Boucle éditoriale |
| Cadence des articles capture de marque | au plus 1 sur 3 publications | Boucle éditoriale |

Ce qui **n'est pas** une valeur de passage et vaut sans nombre : l'ordre des gestes, le caractère bloquant du maillage commercial, et la règle de progressivité du netlinking.

### 5.5 Fichiers touchés en cascade

| Fichier | Modification |
|---|---|
| `01_.../00_Cerveau INTENTION.md` | carte du cerveau (§2) : deux lignes ; position pipeline (§1) : l'étape 11 ; definition of done (§7) : les critères d'exploitation |
| `📖 PLAYBOOK.md` | étape 11 rédigée ; statuts DASHBOARD complétés |
| `CLAUDE.md` | résumé du pipeline usine ; table étape ↔ cerveau |
| `00_CERVEAU_MERE/00_Orchestrateur.md` | § 3A : une ligne de route pour les signaux d'exploitation (`search console` · `les positions` · `l'article du jour` · `on n'est pas indexé` · `les backlinks`) |
| `🗂️ DASHBOARD.md` | statut `exploitation` |

**Discipline de liens** (contraignante) : les deux fichiers neufs lient librement dans le cerveau 01 et lient leur hub ; ils citent `📖 PLAYBOOK`, `🗂️ DASHBOARD` et `CLAUDE.md` en **texte simple avec chemin en code inline**, jamais en wikilink. Le hub les lie en retour.

## 6. Chantier 3 — Micro-règles on-page

Édition de `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md`. Ces règles sont du build, elles restent au cerveau 03 et ne remontent pas au 01.

- collections **toujours en tri manuel** — un tri automatique change l'ordre à chaque vente et casse le maillage produit → produit ;
- nommer chaque fichier image avec des mots-clés **variés** dérivés du titre produit, jamais le même nom partout ;
- texte SEO court sous le H1 — premier texte lu par le crawler ; via metafield si le thème ne le prévoit pas ;
- `<strong>` réservé aux mots-clés à valeur SEO, `<b>` pour le gras visuel, **jamais de `<strong>` dans un Hn** ;
- balise `details`/`summary` pour donner de la matière textuelle sans casser le design, mot-clé dans le `summary` ;
- SEO variants : une fiche par variante quand elles se rangent dans des collections différentes ;
- titre produit préfixé du nom de la collection — effet de groupe qui renforce la collection ;
- nettoyage de la structure Hn dans les fichiers `.liquid` : un seul H1, Hn parasites du panier, de la FAQ et du pied de page retirés ;
- **ne jamais mettre à jour le thème après modification du Liquid** — dupliquer avant intervention ;
- 2 liens par fiche produit (produit suivant + collection mère), le dernier produit ne reboucle pas ;
- sitemap HTML lié depuis le pied de page, en complément du sitemap XML de la plateforme.

## 7. Chantier 4 — Transcripts et housekeeping

- Dédup **titre normalisé + durée** (aucune clé unique ne survit à un re-upload). Le corpus ancien se double lui-même : les entrées 001-008 et 217-224 sont identiques.
- Import dans `raw/transcripts/` de ce qui manque (210 présents sur 338), au format de nommage du vault actuel, frontmatter riche conservé.
- Purge du doublon de synchronisation `01_.../Referencement_Semantique/Mots_Cles_SEO_GEO 2.md` (fait le 2026-12-10).
- Aucun ingest wiki déclenché par ce chantier : les transcripts sont de la matière brute immuable.

## 8. Hors périmètre

- `le-sac-chat` au DASHBOARD.
- Tout relevé de données fraîches sur le site (archive figée).
- Toute modification des fichiers de copy du cerveau 02.
- Toute reprise des positions périmées du vieux vault — notamment l'interdiction du netlinking, remplacée par l'arbitrage du 2026-08-15.
- Les modules fiqh détaillés et fiscalité/structuration du corpus : réels manques du vault, mais hors sujet SEO. À traiter séparément.

## 9. Ordre et dépendances

1. **Chantier 1** — l'ingest produit la matière sourcée que le chantier 2 cite. Le vault n'écrit pas une méthode sans source.
2. **Chantier 2** — dépend de 1.
3. **Chantier 3** — indépendant.
4. **Chantier 4** — indépendant, mécanique.

## 10. Critères de fin

- [ ] `wiki/_SCHEMA` lu et appliqué ; source écrite, concepts résolus contre l'existant, aucun doublon créé.
- [ ] Le nom `le-sac-chat.com` apparaît en source et **nulle part** dans un concept.
- [ ] Toute donnée du corpus porte sa date du 2026-08-03 et son statut d'archive.
- [ ] Les deux méthodes du cerveau 01 existent, sont liées par leur hub, et respectent la discipline de liens.
- [ ] L'étape 11 figure au PLAYBOOK, à `CLAUDE.md`, à l'Orchestrateur et au DASHBOARD, de façon cohérente entre les quatre.
- [ ] La mécanique netlinking est écrite sans avoir déplacé l'arbitrage du 2026-08-15.
- [ ] Les micro-règles on-page sont dans la Recette build, pas dans le cerveau 01.
- [ ] `python3 _Scripts/graph_audit.py` passé après écriture ; aucun lien navigationnel introduit.
- [ ] `le-sac-chat` absent du DASHBOARD.

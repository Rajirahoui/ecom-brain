---
type: methode
title: Veille sémantique concurrents — qui occupe nos requêtes, et depuis quand
cerveau: INTENTION
updated: 2026-08-15
tags: [veille-serp, serp-features, teardown-seo, relevé-positions]
---

# 🔭 Veille sémantique concurrents

> [!abstract] Mission
> Savoir en permanence **qui occupe les requêtes qui comptent**, sur quel format de page, avec quelles fonctionnalités SERP, et comment cela bouge dans le temps. La veille n'est pas de la curiosité : chaque relevé se termine par une décision écrite — même quand la décision est « rien à faire ».
>
> **Entrées** — la liste de requêtes prioritaires issue de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO|Mots-clés SEO & GEO]] · les relevés précédents consignés dans le wiki.
> **Sortie** — un relevé daté par période, versé dans le wiki (une page de série par niche, une page par concurrent notable), plus une ligne d'action par alerte déclenchée.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

---

## 1. Ce qu'on surveille, et pourquoi

| Objet | Question posée | Ce que le signal permet de décider |
|---|---|---|
| Occupants du top 10 | qui ranke sur nos requêtes prioritaires ? | **marketplaces et gros médias ne se lisent plus ensemble** : un gros média installé ferme le terrain, une marketplace signale au contraire qu'aucun spécialiste n'a pris la place. Le tri se fait selon [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO\|Mots-clés SEO & GEO]] § 4 |
| Concurrents spécialisés présents | combien de boutiques réellement comparables occupent la page ? | **zéro n'est pas un feu vert** : une page de résultats où personne de comparable ne gagne d'argent se traite comme un signal négatif, pas comme une place vide |
| Format de page gagnant | collection, fiche produit, guide, comparatif, vidéo ? | le moteur a déjà tranché l'intention : on livre le même format, en meilleur |
| Fonctionnalités SERP occupées | AI Overview, extrait optimisé, PAA, Shopping, avis, images, vidéos, carte | chaque bloc absorbe des clics : savoir ce qu'il reste réellement à prendre |
| Nouveaux entrants | un domaine jamais vu qui monte | signal d'un angle, d'un format ou d'une offre nouvelle dans la niche |
| Nos propres positions | dérive semaine après semaine | détecter une chute avant qu'elle coûte du chiffre d'affaires |
| Citations IA | qui est cité sur les prompts d'achat de la niche, et depuis quelles pages | recoupe la mesure de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Optimisations_GEO\|Optimisations GEO]] — et se relève **par concurrent**, au même rang que sa position organique |
| Offres visibles en SERP | prix affiché en Shopping, délais, garanties annoncées | savoir à quoi l'internaute nous compare **avant** d'avoir cliqué |

> [!check] Décision du 2026-08-15 — la citation IA d'un concurrent se relève comme sa position, pas comme une curiosité
> La ligne « citations IA » cesse d'être qualitative. Pour chaque concurrent suivi, le relevé porte désormais **s'il est cité, sur combien de prompts de la liste figée, et depuis quelles pages** — au même rang et à la même fréquence que sa position organique. Le motif est de calendrier : la surface générative du moteur se déploie sur le marché français, un instrument la compte déjà par moteur et par page citée, donc l'absence de mesure n'est plus un manque d'outillage mais un choix. Ce que le vault refuse de reprendre en même temps, et il le refuse nommément : le chiffre rond d'effondrement de trafic qui circule sur cette surface est une spéculation étiquetée comme telle, elle n'entre dans aucun rétroplanning et ne justifie aucune réécriture de page ; et la consigne de raccourcir un article à quelques centaines de mots est une inférence non mesurée, qui ne rencontre même pas notre règle d'écriture — celle-ci porte sur la longueur d'un **passage** autoportant, jamais sur celle d'un article. Sources et divergences : `wiki/concepts/AI Overview`.

## 2. Protocole de relevé

1. **Figer la liste de requêtes suivies** — 10 à 30 maximum, issues de la carte de mots-clés. Une liste qui change à chaque passage ne produit pas une série temporelle, donc aucune tendance exploitable.
2. **Fixer les conditions et ne plus y toucher** : pays France, langue française, navigation privée hors session, même type d'appareil. **Mobile d'abord** — la SERP mobile n'est pas la SERP bureau, ni en ordre ni en features.
3. **Relever, pour chaque requête** : le top 10 (domaine + URL + type de page), les fonctionnalités SERP présentes, la présence d'un AI Overview, notre propre position. Deux extensions sont obligatoires au relevé mensuel, sans quoi la veille ne fait que constater ce qui est déjà arrivé. **Descendre à dix pages de résultats**, et non au seul top 10 : les domaines qu'on a intérêt à voir venir ne sont pas encore devant, et un relevé qui s'arrête à la première page ne les inscrit jamais en série — il ne les découvre qu'au moment où ils nous dépassent, c'est-à-dire trop tard pour choisir sa réaction. **Ouvrir l'onglet Images en premier** : il expose des domaines que l'onglet principal ne liste pas encore, et c'est le seul point du relevé où un entrant se voit avant d'avoir une position organique à son nom.
   Le bloc Shopping et tout résultat portant la mention « sponsorisé » sortent de l'analyse organique — ils se relèvent à part, dans la ligne « offres visibles en SERP ».
4. **Dater le relevé.** Un relevé non daté ne vaut rien : ni comparaison, ni citation ultérieure.
5. **Consigner dans le wiki** — une page de série pour la niche, une page par concurrent notable. Un relevé dans un fichier volant est une connaissance perdue à la session suivante.
6. **Ne noter que les changements** par rapport au relevé précédent. Un rapport qui répète l'identique fait perdre le temps qu'il prétend faire gagner.
7. **Conclure par une action écrite**, même vide : « aucun changement significatif, prochain relevé le <date> ».

Fiche de relevé — gabarit :

| Date | Requête | Notre position | #1 | #2 | #3 | Format gagnant | Features SERP | Changement vs relevé précédent | Action |
|---|---|---|---|---|---|---|---|---|---|
| `2026-08-08` | `<requête>` | `<n>` ou absent | `<domaine>` | `<domaine>` | `<domaine>` | guide / collection / produit / comparatif | AIO · PAA · Shopping · avis | `<ce qui a bougé>` | `<décision>` |

## 3. Ce qu'on regarde chez un concurrent SEO

| Axe | Ce qu'on cherche | Comment | Ce qu'on en fait |
|---|---|---|---|
| **Structure de silo** | comment il découpe collections, sous-collections et guides | sitemap, navigation, fil d'ariane | comparer à notre découpage : un silo plus fin sert des intentions qu'on ne sert pas |
| **Pages qui portent la visibilité** | quelles URLs concentrent ses positions | `domain_top_pages`, `page_keywords` | identifier les formats qui gagnent dans cette niche précise |
| **Trous de couverture** | requêtes où il est présent et nous absents | comparaison de listes, `content_ideas` | file d'attente éditoriale priorisée |
| **Maillage interne** | vers quelles pages pointent ses liens internes | crawl (`firecrawl`) | comprendre quelle page il pousse — c'est sa hiérarchie de priorité, révélée |
| **Profil de liens** | **combien de domaines distincts** le citent, quel rapport liens ÷ domaines, quels types de domaines, quelles ancres | `backlinks_overview`, `linking_domains`, `anchor_texts` | repérer des sources de citation **légitimes et accessibles** : annuaires sérieux, partenaires, presse spécialisée. Unité de compte et conditions du relevé : [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite\|Netlinking & autorité]] § 1 |
| **Battabilité** | lequel de ses deux chiffres — domaines référents et trafic — est en avance sur l'autre | le couple relevé ci-dessus, lu avec l'âge du domaine | le verdict écrit qui manquait à cette grille : place atteignable, ou adversaire qui garde encore intact le levier qu'on utilise. Lecture dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite\|Netlinking & autorité]] § 2 |
| **Fraîcheur** | dates de publication et de mise à jour, rythme de production | pages, `lastmod` du sitemap | savoir si la niche exige de l'entretien ou tolère du contenu durable |
| **Angle et preuve** | quel argument il met en avant, quelle preuve il apporte | lecture des pages | lecture de la sophistication du marché — l'information remonte au cerveau qui tient le BRIEF NICHE ; on ne réécrit pas le persona ici |
| **Offre visible** | prix TTC, livraison, garantie, retours | pages produit, livraison, CGV | positionnement, et vérification que notre offre tient la comparaison |
| **Technique** | vitesse, balisage, indexation | `pagespeed_audit`, inspection du JSON-LD | savoir ce qu'il faut battre — la ligne « battable » ci-dessus dit désormais si c'est réaliste, la technique dit sur quel terrain |

Limite à garder en tête : **on ne voit pas ses ventes.** Un concurrent bien positionné n'est pas forcément rentable. « Il le fait » n'a jamais signifié « ça marche ».

## 4. Ce qu'on n'imite JAMAIS

> [!danger] On copie la structure, jamais la preuve
> La structure d'un concurrent (silo, format de page, couverture d'intention, maillage) est un **fait de marché** : l'observer et faire mieux est légitime. Sa preuve (avis, chiffres, urgence, témoignages) appartient à celui qui l'a réellement obtenue. La reprendre ou la fabriquer est un mensonge — interdit sans exception, quel que soit l'avantage constaté chez lui.

| Pratique observée chez un concurrent | Pourquoi on ne la reprend pas | Ce qu'on fait à la place |
|---|---|---|
| Avis manifestement fabriqués, notes gonflées, témoignages génériques | mensonge ; pratique commerciale trompeuse | zéro avis tant qu'il n'y en a pas ; garantie réelle, specs vérifiables, politique de retour claire |
| « Plus que <n> en stock », compte à rebours qui se réinitialise | fausse rareté, fausse urgence | rien — ou une échéance réelle et datée, qui ne se réinitialise pas |
| Prix barré permanent, « -70 % » perpétuel | prix de référence fictif ; trompeur et refusable en flux produit | prix juste affiché TTC ; promotion seulement si le prix antérieur a réellement été pratiqué |
| « Plus de <n> clients », « n°1 en France » | chiffres invérifiables | uniquement ce qui est prouvable, avec sa pièce et sa date — ou rien |
| Pages de villes / variantes générées à la chaîne, sans contenu propre | doorway : manipulation, sanctionnable, inutile au client | une page par cas réellement distinct, portant une donnée propre et vraie |
| Contenu recopié ou réécrit à la machine depuis ses pages | vol de contenu et duplication | source propre : fiches fournisseur, questions SAV réelles, tests réels |
| Visuels avec mannequins, portraits, visages | contrainte non négociable du projet | produit seul, plans objets, mains, silhouettes de dos sans visage, voix off, texte animé |
| Allégations santé, bien-être, minceur, revenus | interdit en publicité, et faux | bénéfice d'usage factuel, vérifiable |
| Comparatif où il gagne sur tous les critères | trompeur, et dénigrant s'il nous cite | comparatif où chacun gagne là où il gagne réellement, conclu par « pour qui » |

> [!check] Décision du 2026-08-15 — ce tableau ne contient plus que des tromperies, et l'acquisition de liens en sort
> La ligne « achat de liens, réseaux de sites, échanges massifs », motif « manipulation », **est retirée**. Elle était le seul intrus d'un tableau dont toutes les autres lignes désignent une tromperie de l'acheteur ou la prise du travail d'un tiers : un faux avis ment à celui qui va payer, un compteur truqué le presse avec un fait faux, une page générée sans contenu le fait atterrir sur du vide. Un lien entrant ne fait rien de tout cela — **personne n'achète en croyant quoi que ce soit d'un backlink**. La pratique ne touche donc ni la vérité due au client ni le bien d'autrui ; elle ne peut relever que de la relation contractuelle avec la plateforme, où elle se décide en risque et non en interdit. Le volet « réseaux de sites » n'avait de toute façon plus à figurer ici : il contredisait depuis le 2026-08-15 une décision déjà écrite du Cerveau Mère, qui range plusieurs boutiques d'un même opérateur en concurrentes apparentes sur l'axe 3 (`00_CERVEAU_MERE/01_Constantes_Operateur.md` § 2 bis) — un fichier de cerveau spécialisé qui contredit le Cerveau Mère a tort par construction. Ce que ce tableau conserve intact : on copie la **structure** d'un concurrent, jamais sa preuve. Le régime complet de l'off-site, ses conditions et ce que le pari coûte s'écrivent dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite|Netlinking & autorité]] § 3. Sources et divergences : `wiki/concepts/Backlink`, `wiki/concepts/PBN`.

Cas particulier — **un concurrent qui triche et qui ranke**. Cela arrive, et cela ne change rien : la contrainte est interne, pas conditionnelle à ce que fait le marché. Ce qu'on en tire est utile autrement : noter la pratique, noter la date, et observer ce qu'elle devient. Consigner un concurrent sanctionné ou disparu est une donnée de veille précieuse.

## 5. Rythme et déclencheurs d'alerte

| Fréquence | Contenu | Durée cible |
|---|---|---|
| **Hebdomadaire** | relevé de position sur les 10 requêtes cœur, mobile FR | ~15 min |
| **Mensuel** | relevé complet (jusqu'à 30 requêtes), features SERP, nouveaux entrants, top pages des concurrents suivis | ~1 h |
| **Trimestriel** | audit de fond : silo, couverture d'intention, profil de liens, trous de contenu, offres visibles | ~½ journée |
| **Événementiel** | déclenché par une alerte (ci-dessous) ou par une secousse visible sur le trafic | selon le cas |

| Déclencheur d'alerte | Lecture | Réaction |
|---|---|---|
| Chute de plus de 3 positions sur une requête cœur, **confirmée sur deux relevés** | perte réelle, pas du bruit | audit de la page : contenu, technique, cannibalisation |
| Apparition d'un AI Overview sur une requête transactionnelle | une partie des clics organiques est absorbée | repasser la page en mode citable — méthode dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Optimisations_GEO\|Optimisations GEO]] |
| Un domaine inconnu entre dans le top 3 | angle ou format nouveau | teardown avant réaction : comprendre d'abord, décider ensuite |
| Deux de nos URLs alternent sur la même requête | cannibalisation | arbitrage selon [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO\|Mots-clés SEO & GEO]] §5 |
| Une de nos pages disparaît de l'index | désindexation, erreur technique ou pénalité | vérifier `robots.txt`, `noindex`, canonique, statut serveur, avant toute hypothèse |
| Un concurrent baisse fortement ses prix en Shopping | pression sur nos campagnes à l'intention | remonter au pilotage dans [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google\|Structures de campagnes Google]] avant de baisser le prix par réflexe |
| Un format nouveau domine la SERP (vidéo, comparatif, forum) | l'intention a évolué | réévaluer le mapping mot-clé → page |
| Un concurrent suivi est sanctionné ou disparaît | opportunité, et leçon | relever ce qu'il faisait, consigner dans le wiki, se repositionner sur ses requêtes |
| Le rapport domaines référents ↔ trafic d'un concurrent suivi **bascule** d'un relevé à l'autre | il vient d'acquérir des liens qui n'ont pas encore produit leur effet | anticiper : la poussée de position arrivera après, pas avant — relire son verdict de battabilité **avant** qu'il bouge en SERP |
| La courbe de tendance de la niche décroche sur deux relevés | le volume affiché par les outils baissera ensuite, avec du retard | déclencheur plus précoce que la chute de position : réévaluer la file éditoriale avant d'écrire les pages suivantes |

> [!check] Décision du 2026-08-15 — deux alertes se déclenchent sur une pente, pas sur une position
> Les huit déclencheurs existants attendaient tous qu'une position ait déjà bougé, c'est-à-dire qu'une partie du dommage soit déjà faite. Deux alertes précoces s'y ajoutent et se relèvent en série datée, jamais sur un point isolé. **La bascule du rapport domaines référents ↔ trafic** d'un concurrent suivi : quand ses sources prennent de l'avance sur son trafic, il a acquis des liens dont l'effet n'est pas encore visible ; la réaction se décide à ce moment-là, pas quand il nous passe devant. **Le décrochage de la courbe de tendance** de la niche : l'indice se lit avant que les volumes affichés par les outils ne baissent, puisque ceux-ci sont des moyennes en retard sur le mois en cours. Les deux exigent deux relevés concordants — une variation isolée reste du bruit, comme pour toute alerte de ce tableau. Cadrage de périmètre : la sévérité de la saisonnalité comme critère d'ouverture de niche est arbitrée dans la grille du cerveau NICHE (`04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 2) et ne se rejoue pas ici ; ce qui appartient à ce cerveau est l'usage de la courbe en **veille** — préparer les pics récurrents assez tôt pour que le contenu soit indexé quand ils arrivent, et voir la chute avant la perte de position. Sources et divergences : `wiki/concepts/Ratio backlinks-trafic`, `wiki/concepts/Saisonnalité`.

## 6. Outils

| Outil | Appels utiles | Ce qu'il donne — et sa limite |
|---|---|---|
| MCP `ubersuggest` | `serp_analysis`, `keyword_overview`, `domain_overview`, `domain_top_pages`, `domain_keywords`, `competitors`, `content_ideas`, `backlinks_overview`, `linking_domains`, `anchor_texts`, `estimate_serp_clicks`, `pagespeed_audit`, `project_position_info` | données instrumentées et historisables ; **estimations propriétaires**, à dater |
| `serp-analysis` | lecture d'une SERP donnée | intention réelle, format récompensé, features occupées |
| `claude-seo:seo-competitor-pages` | pages concurrentes qui se positionnent | formats et angles qui gagnent |
| `claude-seo:seo-drift` | dérive de positions dans le temps | détection de chute |
| `firecrawl` | crawl et extraction structurée de pages concurrentes | silo réel, maillage, offres et délais affichés |
| `competitor-analysis`, `content-gap-analysis` | comparaison de couverture entre domaines | trous éditoriaux priorisables |
| Outil de tendances du moteur (gratuit) | courbe de la niche : fenêtre longue depuis l'origine, puis fenêtre cinq ans | pente et pics récurrents. **Indice relatif de 0 à 100**, jamais un volume : les valeurs absolues se relèvent ailleurs. Filtres à figer une fois pour toutes — pays visé, toutes catégories, recherche sur le Web |
| Suite payante d'analyse de domaine | vue d'ensemble, mots-clés mal positionnés de plusieurs concurrents d'un coup, suivi de position à alerte quotidienne, panneau de visibilité IA | outille les lignes « trous de couverture » et « citations IA », et automatise le relevé hebdomadaire fait à la main. **Métriques propriétaires**, volumes sensiblement sous l'étalon — instrument de veille, jamais de mesure |
| Recherche d'une phrase du concurrent entre guillemets (gratuit) | remonter les sites qui partagent une formulation caractéristique | découvre des domaines apparentés sans outil payant — méthode dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite\|Netlinking & autorité]] § 4 |

> [!note] Statut des chiffres d'outil
> Volumes, difficultés et « trafic estimé » sont des **estimations propriétaires**, pas des mesures. Ils servent à comparer des requêtes ou des domaines **entre eux**, jamais à annoncer un chiffre. Toute reprise dans un document porte l'outil, la date et l'étiquette « estimation ».

## 7. Anti-patterns

1. **Relevé irrégulier, ou liste de requêtes qui change** à chaque fois : aucune série, donc aucune tendance lisible.
2. **Relever en session connectée** ou personnalisée : la SERP observée n'est pas celle du marché.
3. **Relever en bureau seulement** alors que la niche se consulte au téléphone.
4. **Réagir à un relevé unique.** Les SERP bougent d'elles-mêmes ; une variation non confirmée est du bruit.
5. **Copier la preuve du concurrent** au lieu de sa structure (§4).
6. **Confondre « il le fait » et « ça marche ».** Ses ventes ne sont pas visibles.
7. **Suivre 200 requêtes** et n'en tirer aucune décision.
8. **Consigner dans un fichier volant** au lieu du wiki : la connaissance disparaît à la session suivante.
9. **Veiller sans conclure.** Chaque relevé finit par une action écrite, y compris « rien à faire ».
10. **Se fixer les objectifs d'un adversaire hors catégorie.** Un gros média ou une marketplace ne se rattrapent pas : on ne calque ni leur profil de liens ni leur volume de pages. La nuance à ne pas perdre : ne pas se comparer à eux n'est pas la même chose que renoncer à la requête (§ 1).
11. **Lire une page de résultats sans concurrent spécialisé comme une place vide.** Personne d'installé veut souvent dire personne qui gagne d'argent.
12. **Compter des backlinks** au lieu de domaines référents, puis comparer deux relevés qui ne mesuraient pas la même chose.
13. **Attendre la chute de position** pour réagir, alors que la pente des liens et celle de la tendance se voient avant.
14. **Reprendre un chiffre d'outil sans sa date** ni son statut d'estimation.

## 8. Definition of done

- [ ] Liste de requêtes suivies figée, écrite, issue de la carte de mots-clés.
- [ ] Conditions de relevé fixées et constantes (France, français, hors session, mobile d'abord).
- [ ] Relevé daté effectué à la fréquence prévue, avec top 3, format gagnant et features SERP.
- [ ] Seuls les **changements** sont commentés ; chaque changement porte une action écrite.
- [ ] Le relevé mensuel est descendu à dix pages de résultats, onglet Images ouvert en premier, blocs sponsorisés mis à part.
- [ ] Chaque concurrent suivi porte ses **domaines référents distincts**, son rapport liens ÷ domaines, l'âge de son domaine et son **verdict de battabilité** écrit.
- [ ] La citation IA de chaque concurrent suivi est relevée sur la liste de prompts figée, au même rythme que sa position.
- [ ] Les concurrents notables ont chacun leur page dans le wiki, mise à jour et datée.
- [ ] Les trous de couverture identifiés sont remontés en file d'attente éditoriale, priorisés.
- [ ] Aucune pratique interdite n'a été reprise d'un concurrent ; les pratiques trompeuses observées sont consignées, avec leur date, comme donnée de veille.
- [ ] Tout chiffre d'outil repris porte son outil, sa date et son statut d'estimation.
- [ ] Les alertes déclenchées ont chacune leur réaction tracée, ou une justification écrite de non-action.

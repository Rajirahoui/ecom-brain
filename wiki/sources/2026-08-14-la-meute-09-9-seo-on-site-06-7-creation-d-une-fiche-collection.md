---
type: source
title: "La Meute 9.7 — Création d'une fiche collection"
created: 2026-08-26
updated: 2026-08-26
tags: [seo, la-meute, collection, cannibalisation, metadonnees, shopify, ia]
sources: "[[raw/transcripts/2026-08-14-la-meute-09-9-seo-on-site-06-7-creation-d-une-fiche-collection]]"
auteur: "La Meute — intervenant non nommé (le même qu'en 9.4, 9.5, 9.6)"
publie: 2026-06
duree: 00:21:10
conflit_interet: "aucun lien commercial déclaré ; prompts fournis sous la vidéo, non reproduits dans le transcript"
---

# La Meute 9.7 — Création d'une fiche collection

## Résumé

Configuration complète d'une page de collection Shopify. Quatre apports que le vault n'avait pas :

⭐ **Une méthode de détection de cannibalisation** (`@00:09:32`) — comparer les SERP de deux mots-clés apparemment synonymes ; si 8 résultats sur 10 sont identiques, **c'est une seule page**, pas deux. Testée à l'écran sur « gigoteuse à pied » contre « turbulette à pied », avec une erreur de l'auteur corrigée.

⭐ **Un défaut technique vérifiable du copier-coller depuis ChatGPT** (`@00:07:00`) — le texte colle des attributs `data-start` / `data-end` dans le HTML, invisibles à l'écran, qu'**aucun développeur ne produit**. Repéré en direct **sur `sac-cabine.com` lui-même**.

⭐ **Une règle de choix du volume de collection** (`@00:01:24`) — viser 1 000 à 8 000, éviter les mots-clés à 50 000-100 000.

⚠️ Et une consigne de longueur de texte qui **contredit frontalement une primaire Google** ingérée le 24/08. Voir § Contradictions.

## Claims

- **[00:00:47]** `asserted` — **Le titre de la collection vient du méga menu**, lui-même issu de la recherche de mots-clés. La cohérence des trois est le point de départ. → concepts: [[Mot-clé de collection]]
- **[00:01:24]** `asserted` — ⭐ **Fourchette de volume pour une collection : 1 000 à 8 000.** Éviter les mots-clés à plus de 50 000-100 000. Justification : **une page de collection a plus de force qu'une page produit** et se positionne mieux — mais pas sur des requêtes de tête. → concepts: [[Volume de recherche]], [[Validation de niche]]
- **[00:01:53]** `asserted` — ⭐⭐ **Vérifier le type de page qui ressort sur la requête avant de créer la collection** : des fiches produit ? des pages d'accueil ? des collections ? des blogs ? C'est l'intention de recherche, **lue au niveau du type de page**. Observation faite à l'écran : sur « sac à dos cabine », ce sont bien des collections. → concepts: [[Intention de recherche]], [[SERP]]
- **[00:02:13]** `asserted` — ⭐ **Cannibalisation définie** : deux pages du même site positionnées sur la même requête ; « Google ne sait pas laquelle est la meilleure, il hésite, **et aucune des deux ne prend de position intéressante** ». → concepts: [[Cannibalisation]]
- **[00:02:34]** `asserted` — **Deux remèdes** : supprimer l'une des deux, ou **faire une redirection propre** pour renvoyer la puissance vers l'autre. Cas relevé en direct : la collection `sac-à-dos-cabine` risquerait de cannibaliser la **page d'accueil** `sac-cabine`, dont le nom de domaine porte déjà le mot-clé — l'auteur conseille alors de supprimer la collection et de rediriger. → concepts: [[Exact match domain]], [[Cannibalisation]]
- **[00:03:24]** `asserted` — **Lecture d'une SERP mixte** : si l'on voit à la fois des produits et des collections, c'est en général qu'**il n'y a pas assez de collections à mettre en avant** et que Google comble avec des produits.
- **[00:03:46]** `asserted` — ⛔⭐ **Type de collection : TOUJOURS manuel.** « Je vous conseille, je vous invite, je vous oblige. » Raison donnée `@00:04:26` : le **maillage interne** enchaîne produit A → B → C, et **l'ordre ne doit pas changer** ; en automatisé, chaque nouveau produit réordonne la collection et casse les liens. → concepts: [[Maillage interne]]
- **[00:05:06]** `asserted` — **Description rédigée avec ChatGPT**, mais l'auteur exige de **relire pour briser le schéma** — mêmes expressions, mêmes négations, mêmes tournures, produites pour combler la longueur.
- **[00:05:52]** `asserted` — ⭐ **« Google ne pénalise pas le contenu IA, à condition qu'il apporte quelque chose d'intéressant. Si vous n'êtes pas plus intéressant que vos concurrents, vous resterez sous eux. »** → concepts: [[Contenu IA]]
- **[00:06:36]** `asserted` — ⭐⭐ **Exiger la sortie en HTML pur.** Motif technique vérifié à l'écran `@00:07:21` : un copier-coller de texte depuis ChatGPT injecte des attributs **`data-start` / `data-end`** dans les balises `<p>` — des attributs **liés aux vidéos, sans rapport avec du texte**, qu'« aucun développeur ne fait ». Conséquence prêtée : « ça permet à Google de détecter que le texte est de l'IA à 1000 % ». **Le défaut est présent sur `sac-cabine.com`**, l'auteur le montre comme piste d'optimisation de son propre site. → concepts: [[Contenu IA]]
- **[00:08:27]** `asserted` — **Contournement** : coller **dans l'éditeur de code HTML** de Shopify (bouton « afficher le code HTML »), pas dans l'éditeur visuel. Bénéfice annexe `@00:15:30` : les H2 et H3 se mettent en forme seuls.
- **[00:08:45]** `asserted` — ⭐⭐ **Détection de synonymes qui cannibalisent** — l'auteur raconte son erreur : « gigoteuse » et « turbulette » sont synonymes, il avait créé des collections pour les deux (turbulette à pied, naissance, manche longue, pas chère), **toutes avec du volume**. Vérification faite : **les SERP sont identiques**. Il a gardé celle qui avait **le plus de volume et le plus de produits**, supprimé les autres.
- **[00:09:51]** `asserted` — ⭐ **Outil de vérification nommé** : un comparateur de SERP (prononcé « One2Pages ») qui indique s'il faut une ou deux pages. Verdict obtenu : **8 des 10 premiers résultats identiques → une seule page**. → entities: [[Comparateur de SERP]]
- **[00:10:33]** `asserted` — **Mots-clés secondaires** : ceux qui ont un rapport mais **pas assez de volume pour justifier une collection**, à caser dans le texte.
- **[00:10:52]** `asserted` — **LSI** : mots proches sémantiquement, **pas des synonymes** — « voyage » pour « sac à dos cabine ». Demander des idées à ChatGPT.
- **[00:11:17]** `asserted` — ⭐ **Technique de différenciation : incruster des noms propres.** Sur une marque de vêtements, citer Ralph Lauren, Lacoste, des événements. Motif : « **c'est quelque chose que l'IA ne fait pas naturellement**, seuls les vrais rédacteurs le font ». Sert à sortir du texte générique.
- **[00:12:01]** `asserted` — ⭐ **Exploiter les PAA (People Also Ask)** : taper la requête, ouvrir la rubrique questions, en **prendre trois ou quatre**, et **ne pas réutiliser les mêmes d'une collection à l'autre** — une seule page doit répondre à une question donnée. Elles deviennent les **H2/H3** du texte. Résultat revendiqué `@00:12:41` : ranker en PAA sur un site de test non travaillé. → concepts: [[Longue traîne]]
- **[00:13:26]** `asserted` — **Le maillage vise collections ET produits** : lier vers les collections voisines et vers les produits **dont le nom est optimisé SEO**.
- **[00:14:25]** `asserted` — ⛔ **Ne pas réutiliser le même prompt en changeant seulement le nom** : « l'IA va vous faire un texte générique qu'elle réutilisera pour chaque collection ». Modifier le prompt à chaque fois, même si c'est plus long.
- **[00:14:43]** `asserted` — ⚠️ **Longueur du texte : s'aligner sur les concurrents** — compter les mots des trois premiers, et faire autant ou un peu plus. Nuance immédiate `@00:15:06` : « **ce ne sont pas les plus longues qui gagnent**, il faut que ce soit bien rédigé et que ça donne de la plus-value ». Voir § Contradictions.
- **[00:15:51]** `asserted` — **Mettre en gras les mots-clés porteurs**, à la main plutôt que par l'IA, et **sans excès**.
- **[00:16:27]** `asserted` — **Vérification des métadonnées avec l'extension Detailed SEO.** Constat fait à l'écran : `sac-cabine.com` **n'est pas optimisé à 100 % et se positionne quand même**.
- **[00:16:49]** `asserted` — **Meta title, deux options** : le format paresseux `Nom | Nom du site`, ou un titre rédigé portant **un bénéfice, un avantage, un élément de confiance**. Méthode conseillée : **relever les meta titles de cinq concurrents**. Longueur : **environ 60 caractères**, à ne pas dépasser sous peine des points de suspension.
- **[00:18:30]** `asserted` — **Meta description** : la faire générer à partir de la description longue, **moins de 150 caractères** (« en vrai c'est 160, mais ChatGPT compte très mal »), et **commencer par un verbe d'action**.
- **[00:18:59]** `asserted` — ⭐ **« La meta description n'affecte pas le SEO, mais elle affecte le clic — et ça, ça compte pour ton SEO. »** Chaîne : meilleure description → plus de clics → meilleur classement.
- **[00:19:20]** `asserted` — **Vérifier l'URL**, ajouter une image, et **cocher le canal « Boutique en ligne »** pour que la collection apparaisse.
- **[00:19:41]** `asserted` — **Structure de page observée sur `sac-cabine`** : bannière coupée en deux (texte + image), un GIF (obtenu via développeur), les produits, la description **contenant des liens vers les autres collections**, FAQ, avis, footer.
- **[00:20:31]** `asserted` — ⚠️ **Limite des thèmes standard** : afficher **un texte au-dessus des produits** n'est pas possible par défaut, et le titre peut se retrouver en bas de page. Renvoi à la leçon de structure.

## Contradictions repérées

⛔ **CONTRADICTION AVEC UNE PRIMAIRE GOOGLE — la longueur de texte.**
`@00:14:43` : compter les mots des concurrents et faire autant ou plus. Or `wiki/sources/2026-08-24-google-search-central-helpful-content` porte en `cited` que **Google n'a aucune longueur de contenu préférée**, et nomme explicitement **« écrire pour atteindre un nombre de mots » comme signal d'alerte**. L'analyse de la fuite API (`wiki/sources/2026-08-24-ipullrank-analyse-fuite-google`) converge par un chemin indépendant : **aucun comptage de caractères** relevé.

La source se contredit d'ailleurs elle-même dans la phrase suivante (`@00:15:06`) — « ce ne sont pas les plus longues qui gagnent ». **Le geste à retenir est le second** : lire les concurrents pour calibrer la **profondeur de traitement**, pas pour viser un compteur. C'est la troisième fois que le vault rencontre ce conflit ; il est déjà consigné en réserve dans [[SEO canal de capitalisation]]. Claims conservées des deux côtés.

⚠️ **Une claim technique inhabituellement vérifiable, et qui mérite d'être testée.**
`@00:06:36` et `@00:07:21` : les attributs `data-start` / `data-end` injectés par le copier-coller ChatGPT. C'est **factuellement contrôlable** — il suffit d'inspecter le HTML d'une description collée. La partie **mécanisme** (« Google détecte l'IA à 1000 % grâce à ça ») est en revanche `asserted` et invraisemblable telle quelle : un attribut inconnu est ignoré, pas un signal de classement. **Ce qui est vrai et suffisant** : ces attributs sont du bruit dans le HTML, sans valeur, et le contournement (coller en HTML) coûte zéro. À adopter pour la propreté, pas pour la détection.

⚠️ **Convergence, en revanche, sur la meta description.** `@00:18:59` — elle n'est pas un facteur mais elle agit par le clic. C'est exactement le mécanisme décrit par NavBoost dans l'analyse de la fuite (`asserted` des deux côtés, deux chemins indépendants). Cohérent aussi avec `@00:16:49` : un meta title tronqué perd du clic, pas du classement — ce que King écrit également.

⚠️ **Cohérence interne au corpus sur les volumes.** `@00:01:24` (collection entre 1 000 et 8 000) recoupe la grille du module 5 déjà portée par [[Validation de niche]] — volume du mot-clé principal 1 000-10 000. Les deux se répondent : le mot-clé principal fait la page d'accueil, les collections vivent dans la même fourchette.

⚠️ **Point d'attention non tranché par la source** : `@00:02:34` recommande de **supprimer une collection au profit de la page d'accueil** quand le domaine est un EMD. C'est une conséquence directe du choix de nommage, et elle plaide dans le même sens que l'arbitrage EMD ouvert le 24/08 — **un EMD contraint l'arborescence** en occupant lui-même le mot-clé de tête.

## Ce que la couche visuelle ajoute

**Non lue. 62 images** — le plus gros volume du module. Démonstration continue : admin Shopify, SERP, ChatGPT, inspecteur HTML, extension Detailed SEO, comparateur de SERP.
Deux pertes identifiées : **le nom exact du comparateur de SERP** (transcrit « One2Pages », vraisemblablement déformé) et **le contenu des prompts**, qui sont fournis sous la vidéo et jamais lus à voix haute — ils ne sont donc **pas récupérables par le transcript**, quel que soit l'effort visuel.

Priorité visuelle **haute** pour retrouver le nom de l'outil ; les prompts, eux, exigeraient un accès à la plateforme.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** — claim `@00:01:53` : ⭐ **lire le type de page qui ressort sur la requête** avant de décider collection ou fiche produit. Geste d'analyse de SERP que le vault ne pratiquait pas.
- **Cerveau INTENTION** — claims `@00:08:45` + `@00:09:51` : ⭐ **comparer les SERP de deux mots-clés synonymes avant d'ouvrir deux pages.** Seuil retenu : ~8 résultats communs sur 10 → une seule page. À faire au moment du méga menu, pas après.
- **Cerveau INTENTION** — claim `@00:12:01` : **les PAA fournissent les H2/H3**, une question par page, jamais deux fois la même.
- **Cerveau INTENTION** — claim `@00:11:17` : **citer des noms propres réels** pour sortir du texte générique. Sous réserve d'exactitude — une comparaison inventée retomberait sur [[Preuve invérifiable]].
- **Cerveau TECHNIQUE** — claim `@00:03:46` : ⛔ **collections en manuel, sans exception**, sous peine de casser le maillage à chaque ajout de produit. À inscrire dans la recette build.
- **Cerveau TECHNIQUE** — claim `@00:06:36` : **coller les descriptions dans l'éditeur HTML**, jamais dans l'éditeur visuel.
- **Cerveau TECHNIQUE** — claim `@00:18:30` : meta title ~60 caractères, meta description < 150, **commençant par un verbe d'action**.
- **Cerveau CREATION** — claim `@00:14:25` : **un prompt par collection**, jamais un gabarit où l'on change le nom.

# Cortex fait le travail de Pushrank, sans Pushrank : design

Date : 2026-11-20. Remplace le design du 19/11 « Pushrank branché en lecture » (`2026-11-19-cortex-pushrank-design.md`), abandonné : Raji ne veut pas dépendre d'un compte Pushrank.

## 1. Intention

Raji, le 20/11 :
- « la finalité, c'est qu'on fait comme Pushrank, mais sans Pushrank, sur notre outil. Et je veux les mêmes blogs que Pushrank parce qu'il est spécialisé dans le SEO » ;
- il ne sera « pas forcément connecté à Pushrank » ;
- puis : « analyse au maximum la méthode de fonctionnement de Pushrank pour qu'on puisse l'ajouter sur les trucs qui vont de la même façon : la search console, la publication, etc. »

Cortex reprend donc la méthode de Pushrank partout où elle touche ce qu'il fait déjà ou doit faire :
- les **articles** : sujets, rédaction calibrée sur Google, couverture, contrôle qualité, relecture, programmation dans le bon blog Shopify ;
- la **Search Console** : aujourd'hui « pas lue par Cortex » sur l'Accueil, Contenu, Ventes et Google ;
- les **mots-clés** : « à améliorer » et « à conquérir », plan du mois ;
- les **actions SEO** page par page ;
- la **publication** : planification, statuts, échecs dits en clair.

Cortex le fait depuis le web, Mac éteint, pour chaque membre qui viendra avec sa niche.

### Sources de la méthode Pushrank (relevées les 19 et 20/11)

Toutes dans le vault, `raw/pushrank/2026-11-20/` (voir son `LISEZMOI.md`) :
- `captures-app.md` : écrans, trafic réseau, 6 472 textes d'interface ;
- `doc-publique.md` : pages publiques et documentation MCP ;
- `outils-mcp-49.md` et `reponses-mcp/` : les 49 outils MCP et 47 réponses réelles en lecture seule sur les deux projets.

Recette d'usage : `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Recette Pushrank.md`.

Formes réelles relevées, utiles au constructeur :
- une copie Search Console couvre 28 jours finissant 3 jours avant le relevé ; chaque ligne porte `keys`, `clicks`, `impressions`, `ctr`, `position`, et la copie sa date `capturedAt` (`reponses-mcp/calinuage-get_gsc_snapshot-*`) ;
- une opportunité porte type, gravité, score de priorité, pénalité santé, effort en minutes et un cycle de vérification (`reponses-mcp/calinuage-list_seo_opportunities-*`) ;
- la planification : `{enabled, publishDays, publishHour, timezone, autoPublish}` (`calinuage-get_publishing_schedule`) ;
- les contrôles avant rédaction rendent `canDispatch`, `warnings`, `missingBriefSignals`, `quota` (`calinuage-get_article_generation_readiness`).

## 2. Buts, non-buts, anti-buts

**Buts**, par module :
- **Articles** (§ 5) :
  - plan de sujets par niche ;
  - rédaction calibrée sur Google ;
  - couverture ;
  - contrôle qualité noté sur 100, puis relecture de Raji ;
  - programmation dans le blog choisi par boutique ;
  - planification par jours et heure.
- **Search Console** (§ 6) :
  - historique de 16 mois, puis mise à jour chaque nuit ;
  - les blocs « à brancher » de Cortex remplis avec les vraies données ;
  - performance de chaque article.
- **Mots-clés et plan du mois** (§ 7) : « à améliorer », « à conquérir », action recommandée par tranche de position, plan généré le 1er du mois.
- **Actions SEO** (§ 8) : constats page par page, priorisés, suivis jusqu'à vérification.
- **Coût** : chaque appel payant (Claude, Ubersuggest) est mesuré et affiché.

**Non-buts**
- Aucun appel à Pushrank, aucun compte Pushrank requis.
- Le prévisionnel de chiffre d'affaires, la visibilité IA, l'achat de backlinks, les médailles, les e-mails de rapport : pas dans cette version (§ 9).
- La publication sans relecture (« Publier sans relecture » de Pushrank). Rien ne part sur Shopify sans l'accord de Raji.
- Les corrections automatiques sur la boutique. Les actions SEO se constatent et se suivent dans Cortex ; la correction reste un geste humain, ou une tâche Claude Code soumise à accord.
- Les images générées par IA, dans la couverture comme dans le corps.

**Anti-buts** (l'outil marcherait techniquement, ce serait quand même un échec)
- **Un article qui passe et ment** : chiffre sans source, délai, fabrication, origine ou âge affirmés, phrase fausse sur la marque. L'article hérisson de Pushrank en avait trois (recette Pushrank § 4), avec une note qualité de 90 sur 100.
- **Un sujet qui vole le mot-clé d'une fiche produit ou d'une collection.**
  - Sur « peluche herisson », Ubersuggest (`serp_analysis`, fr, locId 2250, relevé du 18/11) montre presque uniquement des fiches produit et des collections.
  - Pushrank l'avait lui-même détecté (règle `KW-006`, « SERP dominant page type is "product" »), mais en simple information. Il a écrit l'article quand même.
  - Chez nous, ce cas bloque.
- **Une question de FAQ inventée.**
- **Un article publié au lieu d'être programmé**, ou un lien vers un article encore programmé (404 jusqu'à sa parution).
- **Un faux état** : un bouton qui ne fait rien, un compteur à zéro faute de données, une coche que rien n'a vérifiée, une donnée Search Console ancienne présentée comme fraîche.

## 3. Contraintes

- **Gate HALAL, veto absolu** (`00_CERVEAU_MERE/04_Conformité HALAL`) :
  - zéro chiffre, avis ou témoignage inventé ;
  - zéro fausse urgence ou rareté ;
  - aucune femme dans les images ;
  - délai annoncé seulement s'il est vrai, ici jamais avant la commande test.
- **Marque** : voix, positionnement, mots interdits et promesse viennent du `BRIEF NICHE` § 0 de la niche (vault, déjà lu par Cortex).
- **Écriture** (mémoire de session) :
  - zéro tiret cadratin, puces d'une ligne, réponse dans la première phrase ;
  - pour une peluche, aucune mention d'âge (DGCCRF) ;
  - aucun personnage sous licence ;
  - aucun article d'enseigne : pic de 3 à 7 jours, puis 0 (GSC, 13/10).
- **Cortex** :
  - zéro faux état ;
  - composants partagés de `src/components/ui`, Server Components, charte v4 ;
  - les nouveaux écrans se dessinent d'abord sur le canvas Claude Design de la charte (https://claude.ai/artifact/43RTy34d8Fj2DRRxGphUQp), puis se codent d'après les planches validées.
- **Shopify** (vérifié en conditions réelles, mémoire de session) :
  - `articleCreate` publie par défaut : toujours `isPublished: false` **et** `publishDate` future ; `isPublished: true` avec une date future est refusé ;
  - la programmation est native Shopify, granularité d'une minute ;
  - en version 2026-10, `blogByHandle` n'existe plus : utiliser `blogs(query:"handle:…")` ;
  - après chaque écriture, relire `isPublished` et `publishedAt`.
- **Liens internes** : vers des pages en ligne seulement. Un article ne lie un autre article que s'il paraît avant sa propre date.
- **Ubersuggest** :
  - `serp_analysis` un appel à la fois (en parallèle : 502, puis 503 pendant une à deux minutes) ;
  - lire `updated_at` ;
  - `refresh` coûte 2 crédits sur 50 par mois ;
  - environ 100 rapports par jour, remis à zéro à minuit UTC.
- **Vercel** :
  - 300 s au plus par appel : un travail long se découpe en étapes qui reprennent d'un état gardé en base ;
  - les tâches de nuit passent par Vercel Cron, une fois par jour sur l'offre actuelle.
- **Droits et feux verts** :
  - seul l'admin pose les clés de service ;
  - les migrations Supabase, le push sur `main` et le déploiement Vercel attendent chaque fois le GO de Raji ;
  - un secret ne passe jamais par la conversation : Raji le pose lui-même.

## 4. Approches et connexions

### 4.1 Approches

- **A. Tout dans Cortex, côté serveur (choisie par Raji le 20/11).**
  - Le serveur lit Google et les pages concurrentes, rédige avec Claude, garde tout dans Supabase et programme dans Shopify.
  - Il marche Mac éteint, depuis le web, pour chaque membre.
  - Ce que ça coûte : des appels Claude payants, le droit `write_content` sur les applis Shopify, de nouvelles tables.
- **B. Cortex organise, le Mac rédige (écartée).**
  - La rédaction part au Mac par le relais, et Claude Code reprend les scripts du vault.
  - Pas de coût d'API.
  - Mais Mac allumé obligatoire, récolte des questions Google fragile, membre sans Mac exclu.

### 4.2 Connexions du serveur

- **Ubersuggest** : son serveur MCP (`https://ubersuggest-mcp.neilpatelapi.com/mcp`) publie un OAuth standard. Relevé du 20/11 sur ses métadonnées publiques :
  - inscription automatique du client (`/register`) ;
  - code d'autorisation avec PKCE `S256` et client public ;
  - jeton de renouvellement ;
  - portées `keywords`, `serp`, `domain`, `content`…

  Cortex a donc un bouton « Connecter Ubersuggest » dans Réglages. L'admin se connecte lui-même chez Ubersuggest une fois, et le serveur garde le jeton de renouvellement dans le coffre. Il appelle ensuite le MCP en JSON-RPC, comme le fait déjà Claude Code. Si ce branchement échoue malgré tout, la recherche passe par Claude Code sur le Mac, où Ubersuggest est branché : c'est la consigne de Raji du 20/11, « sinon, ça pourra passer directement sur Claude Code ». La recherche devient alors une tâche du relais, et « en attente du Mac » s'affiche.
- **Search Console** : par un compte de service Google (mon choix, voir l'encadré ci-dessous).
  - Raji le crée dans le projet `rajiseo` et colle lui-même sa clé dans Réglages.
  - Il ajoute l'adresse du compte comme utilisateur de chaque propriété : `sc-domain:chateliers.com`, Calinuage.
  - Un futur membre ajoute la même adresse à sa propriété.
  - Lecture seule (`webmasters.readonly`), comme Pushrank.

  > Pourquoi pas l'OAuth Google de Pushrank : une appli Google en mode test perd ses jetons au bout de 7 jours, et la sortir du mode test demande une vérification de Google. Le compte de service n'expire pas et ne demande rien à Google.
- **Shopify** : les connexions existantes (`client_credentials`, une appli par boutique). Il faut ajouter les portées d'écriture du contenu, au moins `write_content` ; la liste exacte sort du chantier de programmation.
- **Claude** : la clé `ANTHROPIC_API_KEY` déjà posée sur Vercel.

## 5. Articles

### 5.1 Le parcours et ses statuts

```
sujet → à préparer → prêt → rédaction → brouillon → relecture → approuvé → programmé → publié
                                              ↘ refusé (raison)            ↘ échec de publication (cause)
```

Statuts repris de Pushrank (`draft`, `inReview`, `scheduled`, `publishing`, `published`, `failed`). Un brouillon bloqué dit pourquoi :
- en attente de relecture ;
- publication bloquée (problème critique) ;
- qualité insuffisante ;
- rédaction échouée ;
- publication échouée.

Une livraison dégradée le dit aussi, par exemple : « Aucune source de recherche web », « rédigé sans plan de sections », « aucune page du site connue pour y rattacher l'article ».

« Programmé » n'est écrit qu'après relecture de Shopify. « Publié » est lu dans Shopify, jamais supposé d'après la date.

### 5.2 Sujets

Par niche, une liste de sujets. Colonnes de Pushrank : mot-clé, titre de travail, type, priorité (critique, haute, moyenne, basse), volume sur 12 mois, difficulté sur 100, préparation, date prévue.

**Origines**
- Le plan du mois (§ 7.3).
- Les mots-clés « à conquérir » (§ 7.2).
- L'import de nos plans du vault (`Niches/<niche>/Plan, …`). Notre plan pilote quand il existe.
- La saisie libre : un mot-clé par ligne. Un opérateur (`site:`, `OR`), une phrase ou un texte trop long est refusé, comme chez Pushrank.

**Préparer un sujet** (fiche de Pushrank) : type, mot-clé principal, titre de travail, angle et brief, mots-clés liés, « pourquoi ce sujet », date. Le brief envoyé à la rédaction suit le format relevé chez Pushrank :
```
H1 suggéré : …
Maillage interne obligatoire : lier vers <page business> avec l'ancre « … ».
Angle et brief : …
Raison SEO : <volume> recherches par mois. <impressions> impressions en position <n> : …
```

**Règles d'écart** : avant toute rédaction, comme les contrôles de Pushrank (`get_article_generation_readiness`), mais bloquantes chez nous.
1. **Type de page.**
   - Lire le top 10 Google et classer chaque URL : collection, produit, article, marketplace. Compter aussi les blocs Shopping.
   - Si les pages commerciales dominent le top 5, ce n'est pas un sujet d'article : la requête revient à la fiche ou à la collection.
   - Pushrank n'affiche qu'un avertissement (« Google ne classe pas d'articles sur cette requête ») et un bouton « Générer quand même ». Chez nous, seul l'admin peut passer outre, et sa raison reste écrite.
2. **Doublon** : le mot-clé est déjà couvert par un article en ligne, un article programmé, un brouillon ou une page de la boutique. On propose alors d'améliorer l'existant, plus tard (§ 9).
3. **Cannibalisation** : deux requêtes vont sur une même page à partir de 4 URL communes sur 10 ; de 0 à 2, deux pages ; à 3, on tranche sur la nature des URL communes.
4. **Brief incomplet** : il manque l'intention, la niche ou le mot-clé.
5. **Boutique sous mot de passe** : les liens ne sont pas vérifiables, donc on avertit.
6. Personnage sous licence, enseigne, âge d'une peluche.

**Contre quoi comparer** : les pages de la boutique lues dans Shopify (produits, collections, articles en ligne et programmés, par titre et handle), plus les sujets déjà dans Cortex. Une analyse Google ne se lance que sur les pages dont le titre partage les mots du sujet.

**Budget Ubersuggest** :
- un `serp_analysis` à la fois, mis en cache par requête avec sa date `updated_at` ;
- moins de 30 jours : servi tel quel ;
- au-delà : servi avec la mention « résultats Google du <date> ». C'est la règle « périmé » de Pushrank : au-delà de 30 jours, une position n'est plus affichée comme un fait ;
- `refresh` (2 crédits) n'est jamais automatique : c'est un bouton de l'admin ;
- une vérification incomplète s'affiche « partielle », jamais « vérifiée ».

### 5.3 Rédaction

Chaîne reprise de Pushrank : **recherche Google → brief → rédaction → relecture critique → contrôle qualité → couverture**. Chaque étape est un état en base, sous 300 s, reprise si elle échoue.

1. **Recherche.**
   - Ubersuggest `serp_analysis` (fr, locId 2250, top 10).
   - Lecture des articles concurrents du top 10 : longueur, plan en H2, présence d'une FAQ.
   - Récolte des vraies questions des internautes : `google_suggestions` et les questions de `keyword_suggestions`. `serp_analysis` ne donne que la *présence* du bloc « Autres questions posées », pas son texte.
2. **Type**, selon l'intention : les 9 types de Pushrank, avec leurs libellés.
   - Actifs par défaut : guide, tutoriel, comparatif, avis, définition, liste, modèle.
   - **Désactivés par défaut** (mon choix) : « statistiques » (que des chiffres, chacun devrait avoir sa source nommée) et « promotion / vente » (risque de fausse urgence et d'offre inventée). L'admin peut les rallumer par niche.
3. **Longueur visée** : la longueur médiane des articles concurrents mesurés, multipliée par le réglage de la niche. Courte ≈ 60 %, Standard 100 %, Longue ≈ 140 % (Pushrank, Préférences › Écriture & SEO).
   - Plancher : 800 mots et 3 H2, la règle d'audit de Pushrank pour une page de blog.
   - Si aucun concurrent n'est un article mesurable, le brouillon ne part pas, et la raison s'affiche.
   - La règle fixe « 700 à 900 mots » du 02/11 tombe (décision de Raji du 20/11). La recette d'article du vault § 8 sera réécrite dans le même chantier.
4. **Brief** : plan en H2, intention, longueur visée, questions retenues, liens à poser (dont le lien imposé vers la page business du sujet).
5. **Rédaction** par Claude, avec :
   - les réglages de la niche (§ 5.4) ;
   - le `BRIEF NICHE` § 0 ;
   - les pages en ligne de la boutique pour les liens ;
   - le profil de rendu de la boutique (§ 5.5).

   Sortie séparée, comme chez Pushrank :
   - corps HTML ;
   - titre SEO et description (155 caractères au plus) ;
   - FAQ en question/réponse ;
   - appel à l'action ;
   - mots-clés, données structurées `Article` et `FAQPage`.
6. **Relecture critique** : un second passage de Claude note l'article et liste ce qui ne va pas. C'est le « writer-critic » de Pushrank, qui plafonne la note.
7. **Contrôle qualité** (§ 5.6), puis **couverture** (§ 5.7).

### 5.4 Réglages par niche (Préférences de Pushrank)

**Champs**, réglables par niche :
- langue ;
- type par défaut (selon l'intention) et types actifs ;
- ton : celui du BRIEF, ou décontracté, formel, amical, professionnel ;
- point de vue : première ou troisième personne ;
- instructions de rédaction ;
- mots interdits : ceux du BRIEF, plus une liste libre ;
- balises HTML autorisées ;
- liens internes : nombre, et destination (pages de la boutique, pages commerciales ou articles publiés) ;
- longueur : Courte, Standard ou Longue ;
- nombre de parties : auto, 3, 4 à 6, 7 et plus ;
- résumé en tête, sommaire, FAQ ;
- appel à l'action : URL, ancre, position.

**Valeurs par défaut** (mon choix) : celles posées sur Pushrank le 19/11 (recette Pushrank § 3), avec la longueur « Courte » décidée par Raji le 20/11. Soit :
- français, première personne (« nous ») ;
- FAQ incluse, résumé en tête inclus ;
- sommaire et appel à l'action omis ;
- 3 liens internes vers les pages de la boutique.

**Instructions par défaut** (recette Pushrank § 3) : aucun chiffre sans l'organisme source dans la phrase, aucun âge pour une peluche, aucune fausse urgence, aucune enseigne, aucun tiret cadratin.

Les réglages s'appliquent aux nouveaux brouillons ; un brouillon existant garde les siens, comme chez Pushrank.

### 5.5 Profils de rendu par boutique

Le *contenu* suit les réglages ; le *balisage* suit le thème de la boutique. Une FAQ reste une FAQ, seul l'endroit où elle s'écrit change. Un profil par boutique (mon choix, après relecture) :

- **Chateliers** :
  - métachamps `custom.faq`, `custom.collection`, `custom.produit_encart` ;
  - marqueur `[[PRODUIT]]` dans le corps ;
  - encarts `ch-retenir`, `ch-toc`, `ch-encart` ;
  - tags qui font le kicker.

  Source : `Niches/arbre-a-chat/Gabarit — article de blog (base 2026-09-09).md`. Le thème rend seul le fil d'Ariane, le kicker, l'auteur et le maillage : le corps ne les répète pas. Correction du 20/11 (lecture de `ch-article.liquid` l. 183-194 par le planificateur) : `custom.faq` ne sert qu'aux données structurées `FAQPage`, rien de visible. La FAQ s'écrit donc **aussi dans le corps**, comme pour les deux autres profils.
- **Calinuage** :
  - métachamps `cal.faq`, `cal.collection`, `cal.produit_encart` ;
  - encarts `cl-rep`, `cl-ret`, `cl-toc` ;
  - titre de FAQ dans le corps.

  Sources : `Niches/doudou-peluche/build-theme/outils/envoyer_articles.py`, `gate_articles.py`, `theme/sections/cl-article.liquid`.
- **Générique**, pour le thème standard d'un futur membre : tout dans le corps, aucun métachamp.

### 5.6 Contrôle qualité et gate

**La note, formule de Pushrank** :
- départ à 100 ;
- −15 par problème critique, −5 par avertissement, 0 pour une information ;
- note plafonnée par la relecture critique.

L'article passe à **70 sur 100, sans problème critique et avec une relecture critique positive**. Chaque problème garde la forme de Pushrank : règle, constat, attendu, gravité, consigne de correction, endroit.

**Problèmes critiques** (bloquants, chacun avec sa raison) :
- les règles du vault, portées telles quelles (mon choix). Elles viennent de `Niches/doudou-peluche/build-theme/outils/gate_articles.py` et `Niches/arbre-a-chat/build-theme/verif_articles_lot2.py` :
  - mots bannis, mots du pivot interdits ;
  - liens externes autorisés seulement ;
  - chiffres reliés à un organisme nommé ;
  - prix ;
  - liens entre guides comparés aux dates ;
- tiret cadratin ;
- affirmation de fabrication, d'origine ou de délai ;
- lien vers une page hors ligne, ou vers un article qui paraît après celui-ci ;
- question de FAQ sans phrase source Google ;
- type de page Google commercial non levé par l'admin (§ 5.2) ;
- personnage sous licence, enseigne.

Les listes de mots du vault deviennent des réglages de la niche.

**Avertissements**, repris des règles relevées chez Pushrank :
- longueur hors de la cible (§ 5.3) ;
- H3 trop nombreux (2 à 3 par H2) ;
- titre de FAQ trop générique (« FAQ sur <sujet> » attendu) ;
- FAQ hors de 5 à 10 questions ;
- H1 manquant ou multiple ;
- titre SEO égal au H1, trop long ou bourré de mots-clés ;
- description manquante, en double ou trop longue ;
- intro générique ;
- mur de texte ;
- gras mal employé ;
- ancre de lien générique (« cliquez ici ») ;
- image sans texte alternatif ;
- données structurées manquantes ou mal formées.

**Chiffres** :
- Un nombre qui vient de la requête n'est pas une affirmation : « 7 idées », ou « sommeil bébé 5 mois » quand c'est le sujet.
- Est une affirmation, et demande un organisme nommé dans la phrase : une statistique, un pourcentage, une durée ou un âge donnés comme conseil.
- Pour une peluche, aucun âge, jamais.

**FAQ** : chaque question garde sa phrase source Google. Elle peut être remise en bon français, sans changer de sens. Le gate vérifie le lien question → source.

**Contrôle négatif**, comme `gate_articles.py --negatif` : un article piégé doit être refusé, sinon le gate ne contrôle rien. Une règle de marque que le code ne sait pas trancher (« phrase fausse sur la marque ») reste à la relecture de Raji, et n'est jamais affichée comme vérifiée.

**Modifier un brouillon à la main ne recalcule pas sa note** (règle de Pushrank). La note affichée dit de quelle version elle date ; « Relancer le contrôle » la recalcule.

### 5.7 Couverture (modèle de Pushrank)

- **Le rendu** :
  - une photo tirée au hasard dans la photothèque de la niche ;
  - un voile (couleur, uni ou dégradé, opacité) ;
  - le titre (position, alignement, police, taille, couleur, trait d'accent) ;
  - le logo (coin, taille, fond) ;
  - format 16:9, 4:3, 3:2 ou 1:1 ;
  - sans photo, un fond uni à la couleur de la boutique.
- **La photothèque** : les photos que l'admin coche une à une dans Cortex, parmi les images des produits de la boutique lues dans Shopify (mon choix). Rien n'y entre automatiquement : le veto « aucune femme » passe par un œil humain. Aucune image générée par IA.
- **Le rendu** se fait côté serveur, puis l'image est versée dans Shopify comme image de l'article. Son texte alternatif est le titre, comme chez Pushrank.

### 5.8 Relecture (page existante `/contenu/relecture`, aujourd'hui vide)

Brancher la maquette en place, chaque élément sur une donnée réelle :
- la liste des brouillons, avec date, nombre de mots, note et problèmes ;
- la lecture complète avec la couverture ;
- « Ce qu'il faut changer », qui relance une réécriture ;
- « Approuver cet article » ;
- « Programmer les approuvés ».

Le bandeau des règles affiche les règles réelles du § 5.6.

### 5.9 Blog de publication, programmation, planification

- **Blog de publication**, dans la connexion Shopify de chaque boutique (Réglages) :
  - une liste des blogs lus dans Shopify ;
  - l'adresse publique s'affiche à côté, déduite du domaine principal et du handle (ex. `calinuage.com/blogs/actualites`). Rien à taper ;
  - sans blog choisi, « Programmer » n'apparaît pas.
- **La programmation**, dans cet ordre :
  1. créer l'article non publié, avec sa date, sa couverture, ses métachamps, son titre et sa description SEO ;
  2. relire l'article dans Shopify.

  La date doit être au moins 5 minutes plus tard (règle de Pushrank). Les causes d'échec sont dites en clair, d'après la liste de Pushrank : connexion, champs, handle déjà pris, qualité, autre.
- **La planification** (Pushrank, `update_publishing_schedule`) :
  - jours de la semaine, heure, fuseau (Europe/Paris par défaut). Désactivée par défaut ;
  - chaque nuit, Cortex rédige les brouillons des créneaux des deux jours suivants, pour laisser le temps de la relecture. Pushrank, lui, rédige environ 1 h avant le créneau et publie seul ;
  - un créneau dont le brouillon n'est pas approuvé à l'heure ne part pas, et s'affiche « manqué, en attente de relecture ».
- **Le calendrier existant de Contenu** montre en plus les sujets datés, les brouillons, les approuvés et les programmés de Cortex.

## 6. Search Console

Méthode de Pushrank : historique rapatrié à la connexion, puis une mise à jour chaque nuit, avec les 2 à 3 jours de retard de Google. Les écrans lisent la copie en base et n'interrogent jamais Google en direct.

- **Données** :
  - historique de 16 mois à la connexion, puis chaque nuit les jours manquants ;
  - copies par date, page, requête, requête × page et page × date, comme les « snapshots » de Pushrank. La forme exacte du stockage est laissée au constructeur : la base ne doit pas déborder (voir § 13).
- **Vue d'ensemble**, sur 28 jours, comparée aux 28 jours précédents :
  - clics, impressions, taux de clic, position moyenne ;
  - pages par tranche de position : top 3, top 10, top 20 ;
  - toujours avec la date de la dernière donnée.
- **Requêtes** :
  - celles qui totalisent au moins 10 impressions sur 28 jours (seuil de Pushrank) ;
  - colonnes : position, variation, clics, impressions, taux de clic ;
  - vues : requêtes, nouvelles requêtes (jamais vues sur 16 mois), pages, groupes de pages (par début de chemin) ;
  - tendance : en hausse, en baisse, stable, nouvelle.
- **Performance de chaque article** : clics, impressions et position depuis sa parution, lus dans la copie page × date.
- **Blocs « à brancher » remplis** : Accueil (Search Console), Contenu, Ventes (« clics par fiche » et l'alerte « des clics, aucune vente »), Google, fiche niche. Un bloc sans donnée pour sa boutique le dit, sans zéro inventé.
- **Prise en main** : l'étape « Search Console » se coche par une lecture réelle de la propriété depuis le serveur.

## 7. Mots-clés et plan du mois

### 7.1 À améliorer

Requêtes de la Search Console en position 4 à 20, avec au moins 100 impressions sur 28 jours (règle de Pushrank). L'action dépend de la tranche, comme chez Pushrank :

| Tranche | Action |
|---|---|
| top 3 | défendre, ne pas toucher au titre ni à la description |
| 4 à 10 | obtenir des liens vers la page |
| 11 à 20 | enrichir le contenu de la page |
| au-delà de 40 | repenser la page |

Une requête déjà occupée par la marque est exclue des propositions : « votre site l'occupe déjà ».

### 7.2 À conquérir

- **Sources** : les suggestions Google, les mots-clés des concurrents (Ubersuggest) et l'expansion de nos mots-clés de départ.
- **Données** : volume sur 12 mois, difficulté sur 100, type de page dicté par Google (§ 5.2).
- **Statuts** (ceux de Pushrank) : à traiter, traité, retiré. Retirer exclut le mot-clé des propositions, mais garde son historique.

### 7.3 Plan du mois

- **Quand** : chaque 1er du mois (tâche de nuit), Cortex propose les sujets du mois de chaque niche, à partir des requêtes et des pages de la Search Console et des mots-clés à conquérir.
- **Priorités** : haute, moyenne ou basse.
- **Longue traîne d'abord** (3 mots et plus) ; si elle ne suffit pas, on complète avec des termes plus larges, et on le dit.
- **Page business** : chaque sujet est rattaché à une fiche ou une collection, que l'article doit lier.
- **Régénérer** remplace seulement les sujets ni préparés, ni datés, ni rédigés, comme chez Pushrank.
- Les sujets proposés passent les règles d'écart du § 5.2 avant d'apparaître.

## 8. Actions SEO

Méthode de Pushrank : des constats page par page, calculés chaque nuit, priorisés, puis suivis jusqu'à ce que le signal disparaisse. Ici, Cortex constate et suit ; la correction est humaine, ou une tâche Claude Code soumise à accord.

- **Constats de la première version** (types de Pushrank) :
  - gain rapide : position 4 à 20 et au moins 100 impressions ;
  - taux de clic faible ;
  - page en baisse : au moins −30 % de clics ou d'impressions d'une période à l'autre ;
  - cannibalisation : 2 pages à 20 impressions ou plus chacune sur une même requête, confirmé sur 4 semaines complètes ;
  - nouvelle requête ;
  - titre et description : manquant, trop long, générique, en double, égal au H1.
- **Statuts** : à faire, en cours, fait, vérifié, toujours présent, ignoré (avec motif).
- **Vérification** : en relisant la page, ou sur la période Search Console suivante. Les jalons de 14, 28 et 90 jours montrent les clics moyens par jour avant et après. L'action se ferme seule quand le signal disparaît.
- **Priorité** : impact, facilité, volume, type, ventilés comme chez Pushrank. Le gain n'est affiché que s'il est mesuré ; sinon « gain non estimé ».

## 9. Laissé pour plus tard

Repérés chez Pushrank, hors de cette version :
- le prévisionnel à 6, 9 et 12 mois ;
- la visibilité IA (ChatGPT, Claude, Gemini, Perplexity, aperçu IA de Google, une fois par mois) ;
- les backlinks achetés ;
- l'analyse complète du site (exploration de 125 pages au plus, environ 70 règles techniques) ;
- le maillage interne du site ;
- les e-mails de rapport hebdomadaire et mensuel ;
- « Améliorer l'article existant » ;
- les médailles.

## 10. Droits et coûts (mon choix, après relecture)

- **Droits** : en première version, seul l'admin lance une rédaction, approuve, programme, connecte Ubersuggest et la Search Console. Les membres lisent.
- **Propriétaire** : chaque ligne garde qui l'a créée, pour le jour où Raji tranchera la décision encore ouverte (un membre qui branche sa propre boutique).
- **Coût** :
  - le coût de chaque passage (jetons Claude, rapports Ubersuggest) s'affiche sur l'article et dans le graphique de coût de la page Actions ;
  - aucun plafond n'est inventé ici ; un plafond mensuel réglable par l'admin pourra venir, vide par défaut ;
  - repère : Pushrank affiche un coût fournisseur d'environ 0,18 $ par article.

## 11. Le vault et le pipeline existant (mon choix, après relecture)

- **Le pipeline du vault** (`envoyer_articles.py`, `gate_articles.py`, lot 9 en cours) continue jusqu'au premier article programmé par Cortex. Pas de risque de doublon : Cortex lit dans Shopify les articles en ligne et programmés, d'où qu'ils viennent.
- **Retour au vault** : chaque article programmé par Cortex descend dans le vault par le mécanisme d'écritures existant (`cortex_vault_ecritures`), sous forme d'une ligne de journal dans `Niches/<niche>/`. Les sessions Claude Code le voient ainsi.

## 12. Ordre des chantiers

| N° | Chantier | Contenu |
|---|---|---|
| 0 | Connexions serveur | Ubersuggest (OAuth), Search Console (compte de service), portées Shopify |
| 1 | Planches | sur le canvas : Sujets, Réglages articles, Relecture branchée, Mots-clés, Actions SEO, blocs Search Console. Validation de Raji |
| 2 | Socle sans écran | tables, réglages par niche et profils de rendu, chaîne de rédaction, contrôle qualité, programmation Shopify. Testés sans interface |
| 3 | Écrans articles | Sujets, Réglages, Relecture, blog de publication, planification |
| 4 | Couverture | photothèque et rendu |
| 5 | Search Console | copie, tâche de nuit, blocs remplis, performance par article |
| 6 | Mots-clés et plan du mois | |
| 7 | Actions SEO | |
| 8 | Vault | recette d'article mise à jour (longueur calée sur Google), pages du vault sur Pushrank |

## 13. Ce que fait Raji

- **Connexions** :
  - ajouter aux applis Shopify de chaque boutique les portées d'écriture du contenu ;
  - créer le compte de service Search Console et coller sa clé ;
  - ajouter son adresse aux propriétés ;
  - cliquer « Connecter Ubersuggest » et se connecter chez Ubersuggest.

  Tout secret est posé par Raji.
- **Feux verts** : donner le GO des migrations, du push sur `main` et des déploiements.
- **Validations** : valider les planches, puis relire les brouillons.

## 14. Laissé au constructeur

- les noms des tables et des colonnes ;
- la forme et la rétention de la copie Search Console, sous la taille permise par l'offre Supabase en place ;
- l'enchaînement des étapes sous la limite de 300 s ;
- le modèle Claude de chaque étape, avec le coût affiché ;
- le texte exact des consignes données à Claude ;
- la bibliothèque de rendu de la couverture et la voie de versement dans Shopify ;
- la mise en page, d'après les planches validées.

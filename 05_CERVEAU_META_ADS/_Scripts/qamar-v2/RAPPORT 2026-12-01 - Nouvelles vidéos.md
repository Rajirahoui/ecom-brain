---
type: rapport
created: 2026-12-01
pour: Raji
sources: raw/formation-qamar-ecom-v2/066 à 071
statut: à lire
tags: [formation, qamar-ecom, v2, rapport]
---

# Rapport : les 6 nouvelles vidéos e-commerce Qamar (066 à 071)

Écrit sur le PC Windows dans la nuit du 1er au 2 décembre 2026, après la transcription des 9 vidéos ajoutées depuis le 2026-11-03.
Les 3 lives d'Amine (072 à 074) sont transcrits mais restent hors de ce rapport, comme le demande la tâche.

**Rien n'a été modifié** dans le PLAYBOOK Meta, les Règles du cerveau Meta, le wiki Meta ni le skill `carte-avatar`. Tu lis et tu décides.

Comparé à :
- `05_CERVEAU_META_ADS/📖 PLAYBOOK Meta.md` ;
- `05_CERVEAU_META_ADS/Règles du cerveau Meta.md` (§ Leçons d'erreurs, surtout les règles 7 et 8) ;
- `.claude/skills/carte-avatar/SKILL.md` ;
- la réponse du coach du 2026-12-01 : en Early Market, chaque ad set copie le funnel du concurrent, sans hooks de notre cru.

Comment lire : chaque point cite la vidéo et son minutage [mm:ss], puis la méthode concernée. « Mon avis » = ce que je déduis sans passage précis. ⚖️ = risque juridique ou Meta, comme dans le PLAYBOOK.

## Les 6 vidéos en une ligne

| n | Vidéo | Qui | Durée | Sujet |
|---|---|---|---|---|
| 066 | 8.1 - Connecter Claude à Trendtrack | formateur du module Recherche de produit | 02:14 | brancher le connecteur officiel TrendTrack dans Claude |
| 067 | 8.2 - Méthode avec Claude | même formateur | 04:10 | un prompt Claude par méthode, qui interroge TrendTrack et classe les boutiques |
| 068 | Introduction marketing et acquisition | Samy | 17:05 | niveaux de conscience en TOFU/MOFU/BOFU, 7 biais psychologiques, persona en 4 couches |
| 069 | 2 - Analyser le funnel d'ads en 3 secondes | Samy | 21:57 | classer une pub TOFU, MOFU ou BOFU d'après ses 3 premières secondes |
| 070 | 3 - Maîtriser le Copywriting DTC | Samy | 20:06 | anatomie d'une pub, 8 hooks, 5 briques du body, CTA, 7 frameworks, copier la structure des winners |
| 071 | Automatisation e-commerce avec des agents IA | live Malcom | 1:01:50 | connecteurs (TrendTrack, Shopify, Meta, Kie.ai, ElevenLabs), pack de 4 agents, entraînement |

Samy se nomme en 068 [00:07] et 070 [20:01]. Mon avis : c'est Samy Carter, l'auteur du skill `carte-avatar` ; le vocabulaire est le même.

---

## 1. Nouveau : ce que la méthode du vault ne dit pas encore

### N1. Un connecteur officiel TrendTrack pour Claude (MCP) · toutes les méthodes
- 066 [00:21-02:03] : `docs.trendtrack.io` > Connect > Claude, copier le lien, puis dans Claude : Paramètres > Connecteurs > « Ajouter un connecteur personnalisé ». Être connecté à TrendTrack pendant la manipulation, puis mettre « Toujours autoriser ».
- 071 [04:03-05:22] : autre chemin, depuis TrendTrack > Paramètres > Intégration > MCP > « Ouvrir dans Claude ». Il faut un abonnement supérieur [05:15-05:17].
- 066 [00:11-00:21] : utile pour la recherche produit, l'analyse de marché et le persona.
- Dans le vault, TrendTrack passe par son API (skill `carte-avatar`, § Outils ; agent `coach-trendtrack`).
- Mon avis : le connecteur n'a pas été essayé ici. Il ne remplace l'API qu'après un test sur ton abonnement et tes crédits.

### N2. Recherche produit par Claude : un prompt par méthode · toutes les méthodes
- 067 [00:32-00:49] : 4 prompts (Early Market, Proof Market, Angle Switch, Seasonal Launch), fournis sous la vidéo.
- Claude rend un tableau classé par ads actives, avec le nombre d'ads actives depuis plus d'un mois [01:46-01:58], puis un récap des boutiques les plus intéressantes [02:10-02:18].
- Le formateur préfère TrendTrack en direct, pour les courbes de croissance [00:14-00:19, 03:45-03:52]. La méthode Claude donne « peu de shops, mais vraiment de très bonne qualité » [03:58-04:05].
- Rester sur ces prompts au départ « parce que c'est ce qui fonctionne », et les modifier seulement pour viser une niche précise ou une marque [01:21-01:41].
- Les prompts ne sont pas dans la transcription. La page de la vidéo propose une ressource à télécharger, « Critères de sélection Recherche produit ». Je ne l'ai pas relevée.

### N3. Un agent de recherche produit quotidien · Early Market surtout
- 071 [43:29-44:09] : un agent qui envoie chaque jour les nouveaux produits, avec les filtres du live recherche produit : ads actives, inactives, nombre d'ads lancées sur une période, une note, une analyse en PDF.
- Mon avis : à mettre en face de ta décision du 14/11 de ne plus lancer d'agents pour la recherche Early (détection par Meta et TrendTrack).

### N4. Les niveaux de conscience rangés en TOFU, MOFU, BOFU, avec un type de pub par niveau · toutes les méthodes
068 [02:03-07:53] :

| Niveau (Schwartz) | Étage | Pub à montrer |
|---|---|---|
| 5. Inconscient du problème | TOFU | pub éducative qui révèle le problème |
| 4. Conscient du problème | MOFU | « pain validation », histoire du problème, UGC de quelqu'un qui le vit |
| 3. Conscient des solutions | MOFU | comparatif, explication du mécanisme |
| 2. Connaît le produit | BOFU | avis, preuve sociale, témoignages (souvent un static produit sur fond blanc avec un avis) |
| 1. Prêt à acheter | BOFU | offre, rareté |

- 068 [08:02-08:20] : sur nos produits, « très peu d'ads TOFU ». Le marché est déjà éduqué ; la différence se fait sur l'angle, le mécanisme ou un produit amélioré.
- 068 [06:25-06:34] : selon Meta, un client voit les pubs 7 fois en moyenne avant d'acheter.
- Le vault a la page wiki `stages-of-awareness` et le niveau de conscience par sous-avatar (skill, étape 6), mais pas ce rangement en étages ni le type de pub de chaque niveau.

### N5. La grille des 3 premières secondes · toutes les méthodes
069 [02:36-06:41]. « Le stage se juge à l'entrée, pas à la fin » [06:21-06:35].

| | TOFU | MOFU | BOFU |
|---|---|---|---|
| Ouverture | curiosité, choc, histoire ; ni problème ni produit | problème nommé ou solution comparée | marque et offre nommées dès l'ouverture |
| Produit visible au début | rarement | parfois, en appui du mécanisme | toujours, souvent au centre |
| Promo | jamais | rarement | toujours, au centre |
| Bouton et lien | « En savoir plus », souvent vers un advertorial ou une listicle (« pas une vérité générale ») | advertorial, article ou page produit | « Shop now », vers la page produit |
| Levier dominant | curiosité, ennemi commun | autorité, justifier l'échec, mécanisme | rareté, preuve sociale, dernière objection |

- Sur un static, c'est le titre qui joue le rôle du hook [10:37-10:44, 18:12-18:19].
- Piège : un static avec le produit en grand peut être MOFU s'il n'a ni offre, ni urgence, ni avis [11:34-11:53]. Les BOFU sont « généralement 90 % des statiques » [11:40-11:46].
- 069 [06:35-07:08] : selon Samy, l'algorithme de Meta lit les premières secondes pour choisir à qui diffuser.
- Mon avis : en Early et Proof Market, c'est l'outil pour lire le funnel d'ads du concurrent avant de le copier (voir C3).

### N6. Les 7 biais psychologiques (Cialdini, Blair Warren) · Angle Switch ; lecture des pubs pour toutes
- 068 [08:21-12:46] :
  1. réciprocité (guide offert, communauté) ;
  2. autorité (un expert) ;
  3. preuve sociale ;
  4. rareté ;
  5. sympathie (UGC, ton de conversation) ;
  6. engagement (quiz, surtout en santé) ;
  7. justifier l'échec (« ce n'est pas votre endurance, c'est votre équipement »).
- Règle d'or : une bonne créa active 3 à 5 biais, une grande les 7 [12:57-13:08].
- Pour la rareté et les chiffres des exemples, voir X4.

### N7. Le copywriting de Samy · Angle Switch (créas qu'on écrit) ; lecture des pubs pour toutes
070 :
- **Champs d'une pub Meta** [02:39-03:19] : la créa (portée par le hook), le texte principal, le titre, la description et le bouton.
  - Titre : la promesse en 5 à 8 mots.
  - Description : la réassurance (garantie, livraison offerte).
  - Bouton : « pas très important ».
- **8 types de hook** [03:27-06:24] :
  - TOFU ou MOFU : interpellation, curiosité, contre-intuitif, ennemi commun, autorité.
  - MOFU ou BOFU : histoire, résultat.
  - BOFU seulement : offre.
- **Le body en 5 briques** [06:43-08:48] : problème, agitation, mécanisme, preuve, objection (avec la garantie).
  - Le mécanisme est le point « le plus important » [08:14-08:21].
  - Technique : « concéder avant de critiquer ». On valide le choix passé, puis on montre sa limite.
- **Le CTA** [08:53-10:10] : plus le prospect est conscient, plus le CTA est ferme. Un seul CTA par pub.
  - TOFU : CTA doux.
  - MOFU : CTA d'exploration.
  - BOFU : CTA ferme, avec une raison d'agir maintenant et une inversion du risque.
- **7 frameworks** [10:13-14:06]. On choisit le framework « après le stage, jamais avant » [10:46-10:51].
  - PAS : MOFU, en UGC ou en static.
  - AIDA : de TOFU à BOFU, sur une vidéo longue (VSL) ou une native ad.
  - BAB : de MOFU à BOFU, avant/après.
  - FAB : de MOFU à BOFU, comparatif « nous contre eux ».
  - PASTOR : de MOFU à BOFU, renvoie souvent vers un advertorial.
  - 4P : BOFU, static d'offre.
  - EPIC : le ton (lisible, centré prospect, intéressant, conversationnel).
- **5 règles de fin** [18:24-19:11] :
  - le niveau décide du hook, le framework décide de l'ordre ;
  - le hook arrête et qualifie ;
  - sans mécanisme, aucune différence ;
  - toujours traduire une caractéristique en bénéfice ;
  - un seul CTA.
- Le PLAYBOOK (étape 2, point 3) et le wiki n'ont que `hook-body-cta`. Le skill `carte-avatar` demande 3 hooks de types différents (étape 6), avec une autre liste de types.
- ⚖️ BAB (avant/après) : le PLAYBOOK interdit l'avant/après (étape 2, point 5, politiques Meta). Mon avis : à réserver à ce qui ne touche ni le corps ni la santé.

### N8. Des prompts pour faire analyser une pub par Claude · toutes les méthodes
- 069 [21:17-21:48] et 070 [16:28-16:39, 18:02-18:20] : un prompt et un lien sous la vidéo, pour envoyer la pub du concurrent à Claude. Claude donne le niveau de conscience, le framework, le hook, le mécanisme et les preuves, puis réécrit la pub pour notre produit.
- La transcription écrit « mille à notes ». Mon avis : c'est NotebookLM.
- Je n'ai relevé ni les prompts ni le lien.

### N9. Le pack d'agents de Malcom · toutes les méthodes
071 :
- **Connecteurs** :
  - un outil d'espionnage (TrendTrack ou BrandSearch) en MCP ;
  - un générateur d'images et de vidéos : Kie.ai en API, conseillé plutôt que Higgsfield, « beaucoup trop cher » [28:28-28:40] ;
  - ElevenLabs en API [18:20-19:23] ;
  - l'application de bundle ;
  - Shopify ;
  - l'extension Claude pour Chrome [09:08-09:15] ;
  - le MCP Meta [10:30-11:15].
- **4 agents** [34:26-39:30] :
  - contrôle qualité : il écrit les prompts et compare la copie à l'original ;
  - statics ;
  - vidéo : réplique à l'identique avec un avatar IA, et les skills Remotion et Hyperframe font les sous-titres, transitions et coupes ;
  - site : Yacine.
- **Modèles** : Opus 5.5 pour ces agents et pour la recherche produit ; Sonnet pour le SAV et les tâches légères [32:25-32:46].
- **Entraînement** : les agents ne sont pas bons au départ. Il faut les entraîner en corrigeant leurs essais, sur des sites puis des pubs [55:37-56:11, 58:15-58:31].
- **Ce que le vault a déjà** : ce pack, dans `05_CERVEAU_META_ADS/Equipe_Ads/` (omar, hamid, ziad, yassine, plus nadia).
- **Nouveau par rapport à ce pack** :
  - le MCP Meta lit le gestionnaire de pubs pour repérer les pubs qui marchent le mieux, puis les agents proposent de nouveaux scripts et de nouvelles créas « basés sur ce qui marche déjà » [38:02-38:32] ;
  - une même vidéo est dupliquée en plusieurs langues pour le scaling sur d'autres marchés [37:34-37:47] ;
  - les agents se pilotent depuis Telegram quand on n'est pas devant l'ordinateur [13:48-14:10, 49:04-49:42].
- **Risque du MCP Meta** : 071 [45:40-46:16] rapporte des comptes bannis à cause du MCP Meta (vu sur Twitter). Réponse de Malcom : « ne t'inquiète pas », sinon passer par un « launcher » créé avec un accès développeur Meta. Mon avis : c'est un risque pour le compte pub. À ne pas brancher en écriture sans ta décision (voir X3).
- **Clé Kie.ai** : 071 [15:11-15:34] fait créer la clé sans date d'expiration et ouverte à toutes les adresses IP. Mon avis : c'est un risque si la clé fuit. Elle ne va jamais dans le vault.

### N10. Persona : où trouver chaque couche, et appeler les premiers clients · toutes les méthodes, après les premières ventes
- 068 [13:37-16:09], persona en 4 couches :
  - démographie : Meta Ads, Google Analytics ;
  - désir de surface : avis des concurrents, questionnaire après achat ;
  - désir profond : Reddit, longs commentaires ;
  - identité : entretiens en tête-à-tête.
- Dès les premières ventes du testing : poser un questionnaire après achat [14:31-14:46], et appeler les clients au numéro de la commande pour creuser [15:44-15:59].
- Le skill `carte-avatar` a déjà désir, désir profond et phrase-identité. Il prend les sondages de l'utilisateur s'il en a (étape 3, point 6), mais ne dit ni de créer un questionnaire, ni d'appeler les clients.
- ⚖️ Mon avis : appeler un client avec le numéro de sa commande doit respecter le RGPD (le prévenir, lui laisser refuser). À vérifier avant de le faire.

---

## 2. Changé : ce qui précise ou modifie une règle du PLAYBOOK Meta

### C1. Ce qu'est une pub gagnante · toutes les méthodes
- PLAYBOOK, étape 2, point 1 : « 3-5 créas gagnantes du concurrent (> 1 mois de diffusion) ».
- 070 précise [15:54-16:09, 17:03-17:13] : active depuis plus de 30 jours, déclinée en plusieurs variantes (« même corps, plusieurs hooks »), avec de la dépense. Pour un concurrent en Europe, TrendTrack montre l'ad spend [16:02-16:06].
- Le skill `carte-avatar` (étape 2) a déjà cette définition.
- Mon avis : en Early et Proof Market, ces variantes du concurrent (même corps, plusieurs hooks) sont les variantes à reprendre dans l'ad set. On garde 3 pubs sans écrire de hook nous-mêmes, ce qui va avec la réponse du coach et le PLAYBOOK (étape 3, point 3).

### C2. Le bouton et le lien suivent le niveau de la pub · toutes les méthodes
- PLAYBOOK, étape 3, point 4 : CTA « En savoir plus » vers un advertorial, « Acheter » sinon.
- 069 précise :
  - TOFU : « En savoir plus » vers un advertorial ou une listicle [03:27-03:53] ;
  - MOFU : advertorial, article ou page produit, « selon le concurrent sur lequel vous vous inspirez » [04:57-05:11] ;
  - BOFU : « Shop now » vers la page produit [06:04-06:09].
- 070 [03:11-03:16] : le bouton est « pas très important ».
- Mon avis : en Early et Proof Market, chaque pub copiée garde la page de destination de la pub du concurrent.

### C3. Lire le funnel du concurrent étage par étage avant de le copier · Early Market, Proof Market
- PLAYBOOK, étape 0.1, point 1 : disséquer la preuve (format, pre-lander, page produit, ordre des images, bénéfices). Étape 2, point 1 : partir des créas gagnantes de la preuve.
- 069 ajoute le classement TOFU, MOFU ou BOFU de chaque pub (N5).
- 070 [16:11-16:39] ajoute la radiographie : niveau, framework, hook, mécanisme, preuves.
- 070 [01:15-01:43] : en Early Market, « on se base sur un funnel complet du concurrent, du premier point des Ads jusqu'au site », et sur l'offre.
- Mon avis : la réponse du coach (« chaque ad set copie le funnel du concurrent ») se lit avec cette grille. On reprend la même répartition TOFU, MOFU et BOFU que la preuve, le même framework et la même page de destination.

### C4. Les seuils de la recherche par Claude (à confirmer) · Early Market, Angle Switch
- 067 : le récap de Claude, à l'écran, parle d'Early Market à « plus de 100 ads qui montent encore » [02:13-02:18] et d'Angle Switch « au-dessus de 200 ads » pendant un nombre de jours [03:30-03:36].
- Le PLAYBOOK (étape 0.0, tableau) dit plus de 60 ads actives (Early Market) et plus de 120 (Angle Switch).
- Ce sont des phrases du récap de Claude, pas une règle dite par le formateur. L'âge « moins de trois mois » de l'Early [01:04-01:13] va avec le PLAYBOOK (moins de 2 mois, 3 acceptés).
- Mon avis : ne rien changer avant d'avoir lu les prompts de la ressource sous la vidéo 067 (N2).

---

## 3. Contradictoire : avec le PLAYBOOK, les Règles ou la réponse du coach du 2026-12-01

### X1. Copier les mots du concurrent ou seulement sa structure ? La formation se contredit · Early Market, Proof Market
- **Règle 7 des Leçons d'erreurs** : en Early et Proof Market, on copie à l'identique tout le funnel : pubs, textes, images, prix (008 [07:30-08:21]). On ne retravaille pas un hook copié (064 v1 [34:32-34:42]).
- **PLAYBOOK**, étape 2, point 2 : on reprend la créa copiée « à l'identique et on traduit, gros texte compris ».
- **Samy (070) dit l'inverse, alors qu'il parle de l'Early Market** [01:15-01:19] :
  - « On copie la structure, jamais les mots » [14:50-14:53].
  - La raison : le concurrent écrit avec les mots des clients de son marché (UK, US, Allemagne), et en France on ne décrit pas le problème avec une traduction littérale [14:53-15:27].
  - « On ne copie jamais les phrases, les promesses santé [...] et les visuels » [17:14-17:21].
  - On réécrit « avec vos verbatims clients [...] ou votre nouvel angle marketing » [16:56-17:03].
- **Malcom (071) va dans le sens de la règle 7** :
  - « Reproduis son site à l'identique pour ma marque. Reproduis également toutes les ads », puis vérifie « à la milliseconde et au millimètre près » [40:30-40:48].
  - L'agent vidéo réplique « à l'identique » [36:17-36:31].
- **Le vault penche déjà vers Samy pour les textes et les visuels, par prudence ⚖️** :
  - PLAYBOOK, étape 0.1, point 7 : « son propre texte et ses propres visuels » ;
  - PLAYBOOK, étape 2, point 5 : « même structure et même angle, texte réécrit » ;
  - PLAYBOOK, étape 0.3 : visuels régénérés ;
  - skill `carte-avatar` (étape 2) : « on prend la structure, jamais les mots ».
- **À trancher par toi** : traduire les mots de la preuve (008, réponse du coach, Malcom), ou réécrire sa structure avec les mots de clients français (Samy).
- Mon avis : les deux se rejoignent si on garde le hook, l'ordre, l'angle, le framework et des images du même style, et qu'on ne remplace par des mots de clients français que ce qui sonne faux une fois traduit. Mais c'est ta question au coach qui a fixé la règle 8 : c'est à toi de décider.

### X2. Des hooks de notre cru en Early Market · Early Market, Proof Market
- **Règle 8 et réponse du coach du 2026-12-01** : pas de variantes de hook de notre cru en Early et Proof Market.
- **070 [06:28-06:42]** : se baser « dans un premier temps » sur le hook qui a marché chez le concurrent, « et aussi, pourquoi pas, de tester d'autres types de hook pour avoir de la diversité en termes de créa ».
- **070 [14:15-14:39]** : partir de la même structure que le concurrent, puis « après » tester d'autres structures, sans « trop s'écarter d'un funnel qui fonctionne ».
- Samy ne dit pas à quelle méthode cela s'applique.
- Mon avis : la contradiction n'est que partielle (« dans un premier temps », « après »). La réponse du coach, plus récente et plus précise, vaut pour le lancement. Les autres hooks attendent une itération ou un Angle Switch.

### X3. « Lance la campagne » sans validation · toutes les méthodes
- **071 [40:46-40:52]**, dans l'exemple de prompt : « Ensuite, crée-moi une campagne sur Facebook et lance la campagne. »
- **071 [47:16-47:42]** : mettre « toujours autorisé » sur chaque connecteur, pour que Claude « n'ait pas besoin de constamment vous demander ».
- **Contredit** :
  - le GATE BUDGET des Règles : aucune dépense sans ton OK avec le montant, tout se crée en pause ;
  - le PLAYBOOK, étape 3, point 5 ;
  - `05_CERVEAU_META_ADS/Equipe_Ads/guides/06-META-ADS.md` : « Les agents n'activent jamais une pub et ne changent jamais un budget ».
- Malcom lui-même ne met pas Claude en mode bypass, « comme ça, j'ai quand même un contrôle sur les agents » [42:42-42:53].
- Mon avis : « toujours autoriser » peut se faire pour les outils qui lisent, pas pour ceux qui écrivent dans Meta ou Shopify.

### X4. ⚖️ Rareté, chiffres et autorité dans les exemples · toutes les méthodes
- **Les exemples de la formation** :
  - 068 [07:34-07:43] : « moins 50 % aujourd'hui seulement » ;
  - 068 [11:04-11:15] : « stock limité, offre 48 heures, dernières unités disponibles » ;
  - 068 [10:34-10:40] : « recommandé par des dermatologues, testé par des athlètes pros » ;
  - 068 [10:50-10:55] : « plus de 50 000 sportifs l'utilisent déjà » ;
  - 070 [07:41-07:50] : « 5 000 clients satisfaites ».
- Rien de cela n'est interdit si c'est vrai, mais les vidéos ne le précisent pas.
- **Le vault exige que ce soit vrai** :
  - urgence réelle seulement (constitution du vault, schéma du BRIEF) ;
  - pas de prix barré jamais pratiqué (PLAYBOOK, étape 0.3) ;
  - pas de faux témoignage (PLAYBOOK, étape 2, point 5).

### X5. ⚖️ Les exemples de Samy sont des pubs santé · toutes les méthodes
- 069 prend pour exemple Metabolé, une marque américaine de compléments à la cannelle, avec des pubs sur la glycémie et les reins [01:11-01:59, 08:46-10:18, 12:30-13:15, 17:15-17:52].
- 070 [17:14-17:20] dit lui-même de ne jamais copier les promesses santé, à cause des bannissements Meta.
- Mon avis : la grille de lecture reste bonne, mais les phrases de ces exemples ne passeraient pas les politiques Meta (PLAYBOOK, étape 2, point 5 : pas de supposition sur la santé du lecteur).

---

## Ce qui n'a pas été fait

- Les ressources sous les vidéos ne sont pas relevées :
  - 067 : « Critères de sélection Recherche produit », avec les 4 prompts ;
  - 069 et 070 : le prompt d'analyse de pub et son lien.
  Elles sont à télécharger sur la plateforme.
- Aucune mise à jour du wiki, du PLAYBOOK ni du skill. Si tu valides : ingest dans le wiki Meta, puis mise à jour des étapes 0.0, 0.2, 2 et 3 du PLAYBOOK et du skill `carte-avatar`, après avoir tranché X1 et X2.

## Mots mal transcrits (pour chercher dans ces fichiers)

| Écrit dans la transcription | À lire |
|---|---|
| Cloud | Claude |
| train track, Trendact | TrendTrack |
| Key.ai, Key.aii | Kie.ai |
| Xfield | Higgsfield |
| Brain Search | BrandSearch |
| naze, nats, NADS | une ad |
| Beaufu, beau fut | BOFU |
| Prove Market | Proof Market |
| Camaricom, Pramalicom | Qamar Ecom |
| mille à notes, mettre la note | sans doute NotebookLM (mon avis) |

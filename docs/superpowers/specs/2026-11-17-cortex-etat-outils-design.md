# Cortex en ligne : état réel des outils de chaque PC dans Réglages

Date : 2026-11-17. Statut : brouillon, en attente d'approbation de Raji.
Dépôt : `~/Documents/ecom-cockpit`, en ligne sur https://cortex-ecom-cockpit.netlify.app/.
S'appuie sur la connexion par e-mail (`docs/superpowers/specs/2026-11-17-cortex-connexion-email-design.md`, branche `auth-email`), qui doit être fusionnée avant.

## 1. Intention

La page Réglages de Cortex (onglets API, MCP, Skills) affiche aujourd'hui des états figés recopiés de la maquette. Le contrôle du 17/11 l'a montré : 7 serveurs MCP marqués « Délai dépassé » répondaient tous, et Search Console était marqué « Partiel » alors que l'API voit les trois sites. Seul le bouton « Tester » de Supabase fait un vrai test.

Raji veut que ces écrans disent la vérité pour chaque membre de l'équipe, depuis le site en ligne. Chacun branche ses outils (MCP, clés Shopify, compte Google, Firecrawl…) **sur son propre PC**. Dès qu'un outil est branché, Cortex en ligne doit le montrer, sans manipulation de plus.

Succès :
- Raji branche un nouveau serveur MCP sur son Mac. Au plus 5 minutes plus tard, Réglages > MCP en ligne le montre « Branché », avec l'heure du test.
- Un membre ouvre Réglages sur son téléphone, clique « Tester » sur Shopify. Son PC étant allumé, le résultat s'affiche en moins de 3 minutes.
- PC éteint : Cortex affiche « PC hors ligne depuis 18 h 40 » et les derniers résultats datés. Aucun état n'est présenté comme actuel s'il ne l'est pas.

## 2. Objectifs, non-objectifs, anti-objectifs

**Objectifs**
- Un script sur chaque PC teste les outils réellement branchés et envoie **les seuls résultats** à Cortex en ligne.
- Réglages (API, MCP, Skills) affiche ces résultats pour le membre connecté, chacun daté.
- Le bouton « Tester » demande un nouveau test au PC et affiche le résultat quand il arrive.
- Un outil nouvellement branché apparaît sans action du membre.
- Mac (Raji) et Windows (redle), Claude Code et Codex.

**Non-objectifs**
- Brancher, retirer ou couper un outil depuis le site. La configuration reste sur le PC.
- Tester un outil depuis Netlify. Les MCP stdio (playwright, shadcn…) ne peuvent pas y tourner, et les clés n'y vont pas.
- Les jauges d'usage de l'abonnement Claude Max (5 h, semaine) : aucune source fiable connue. Elles affichent « Non branché » tant qu'on n'en a pas.
- Le cockpit en local (`next dev` sur 3210) au-delà du minimum de la section 5.7.

**Anti-objectifs (échec même si ça marche)**
- Une clé, un jeton, un mot de passe ou une adresse e-mail d'outil qui quitte le PC. Le rapport ne contient que des noms, des états et des détails non sensibles.
- Un état affiché « Branché » sans test daté derrière. Pas de donnée = « Non branché ».
- Un faux contrôle **ajouté par ce chantier**. Les boutons sans effet hérités de la maquette restent en place par décision de Raji (section 5.5).
- Un membre qui voit les appareils ou les résultats d'un autre membre.

## 3. Constat (17/11)

- Le site en ligne stocke le vault dans Supabase (`cortex_vault_files`, RLS active, accès `service_role` seul). Le vault Obsidian local en est une copie distincte : aucune synchro PC → site n'existe.
- Les comptes par personne arrivent avec `auth-email` : utilisateurs Supabase marqués `app_metadata.cortex = true`, vérifiés par `utilisateurCortex()` dans `src/proxy.ts`.
- Tests réels qui marchent sur le Mac de Raji, à reprendre dans le script :
  - MCP : `claude mcp list` (état par serveur) ;
  - Shopify : `_Scripts/shopify_token.sh <niche>` puis requête `shop { name }` par boutique (`~/.shopify-*.env`) ;
  - Search Console : jeton ADC `gcloud` + `GET webmasters/v3/sites` avec l'en-tête `x-goog-user-project` ;
  - Firecrawl : `firecrawl credit-usage` ;
  - Ubersuggest : passe par son MCP.
- Données figées actuelles : `src/app/(app)/reglages/donneesReglages.ts` (`SERVICES`, `MCP`, `GROUPES`), îlots dans `ReglagesIlot.tsx`.

## 4. Approches

| | Principe | Pour | Contre |
|---|---|---|---|
| **A. Le PC envoie un rapport au site** (retenue, choix de Claude, Raji ayant fixé « chacun branche sur son PC ») | Script local, résultats envoyés à une route Cortex avec une clé d'appareil | Aucune clé d'outil en ligne ; Mac et Windows ; MCP couverts | Une clé d'appareil à poser une fois par PC |
| B. Le PC écrit directement dans Supabase | Le script se connecte avec l'e-mail et le mot de passe du membre | Pas de clé d'appareil | Mot de passe Cortex en clair sur le PC ; règles RLS à écrire |
| C. Le rapport passe par le vault | Le PC écrit un fichier, la synchro le monte | Rien de neuf côté site | Aucune synchro PC → site aujourd'hui ; dépend du chantier GitHub à deux, non construit |

Écartée aussi au cadrage : clés des outils rangées sur Netlify et tests en direct (Raji a choisi le 17/11 que chacun branche sur son PC ; règle « aucun jeton ne quitte le PC » de la spec du 16/11).

## 5. Le design

### 5.1 Appareils

- Dans Réglages, carte « Mes appareils » : liste (nom, dernier contact, état en ligne ou hors ligne) et bouton « Brancher ce PC ».
- « Brancher ce PC » crée un appareil et affiche **une seule fois** sa clé, dans une commande prête à coller (une pour Mac, une pour Windows). Elle télécharge le script depuis Cortex avec la clé, le range dans `~/.cortex/` et lance son installation (section 5.4).
- Clé : 32 octets aléatoires. Supabase n'en garde que l'empreinte SHA-256.
- « Retirer » révoque l'appareil : sa clé est refusée dès l'appel suivant, ses résultats disparaissent de l'écran.
- Un appareil appartient à un seul membre. Un membre peut en avoir plusieurs.

### 5.2 Données (migration Supabase)

Même régime que `cortex_vault_files` : RLS active, aucun droit pour `anon` et `authenticated`, accès par le serveur seul.

- `cortex_appareils` : `id`, `user_id`, `nom`, `cle_empreinte`, `cree_le`, `vu_le`, `revoque_le`.
- `cortex_etats` : `appareil_id`, `cle` (ex. `mcp:playwright`, `api:shopify:chateliers`, `skill:seo-audit`), `famille` (`api`, `mcp`, `skill`), `service`, `libelle`, `etat` (`ok`, `partiel`, `ko`, `absent`), `detail` (texte court), `verifie_le`. Clé primaire (`appareil_id`, `cle`).
- `cortex_demandes_test` : `id`, `appareil_id`, `cle` (vide = tout), `demande_le`, `servie_le`.

### 5.3 Routes

- `POST /api/appareils` (session) : crée l'appareil, rend la clé une fois.
- `DELETE /api/appareils/:id` (session) : révoque, seulement un appareil du membre connecté.
- `POST /api/etat` (clé d'appareil en `Authorization: Bearer`, **sans session**) :
  - corps : liste complète des états de l'appareil, ou battement vide ;
  - remplace les états de cet appareil, met `vu_le` à jour, marque servies les demandes traitées ;
  - réponse : les demandes de test en attente.
  - Le proxy la laisse passer sans session, comme le parcours de connexion ; c'est la route qui vérifie la clé. Clé absente, inconnue ou révoquée = 401.
  - Validation stricte (zod) : taille maximale du corps, longueur maximale de chaque champ, `etat` dans la liste fermée.
- `POST /api/etat/tester` (session) : crée une demande pour un appareil du membre, sur une ligne ou sur tout.

### 5.4 Script du PC : `cortex_etat.mjs`

- Node 22, sans dépendance. Mac et Windows.
- **Vit dans le dépôt Cortex** (`ecom-cockpit`, avec ses tests), pas dans le vault : le socle commun n'existe pas encore et redle n'a pas la ligne de Raji. Cortex le sert par `GET /api/etat/script`, avec la clé d'appareil.
- **Rangé dans `~/.cortex/`** sur le PC, hors de `~/Documents` : la tâche planifiée macOS n'a pas à demander l'accès aux Documents.
- **Mise à jour seule** : la réponse de `POST /api/etat` donne la version courante du script ; si elle diffère, le script se télécharge à nouveau et se remplace avant le passage suivant.
- `installer` : range `{url, cle, vault}` dans `~/.cortex/appareil.json` (droits 600 sur Mac), pose la tâche planifiée (launchd sur Mac, Planificateur de tâches sur Windows) et le hook `SessionStart` de Claude Code en arrière-plan, sans jamais bloquer la session. `vault` est le dossier du vault s'il est donné (`--vault`), sinon absent. Relançable sans dégât.
- **Portée projet** : les MCP et skills propres au vault (`.mcp.json`, `.claude/skills`) se lisent depuis le dossier du vault. Le passage lancé par le hook `SessionStart` tourne déjà dedans et les couvre toujours ; la tâche planifiée les couvre si elle a l'accès, sinon elle garde les derniers résultats de portée projet sans les écraser.
- `desinstaller` : retire la tâche, le hook et `~/.cortex/appareil.json`.
- Chaque passage (toutes les 2 minutes, et au début de chaque session Claude Code) :
  1. calcule une empreinte de la configuration (liste des serveurs MCP, fichiers `~/.shopify-*.env` présents, plugins et skills installés) ;
  2. lance **tous les tests** si l'empreinte a changé, si une demande est en attente, ou si le dernier test complet a plus de 15 minutes ;
  3. sinon envoie un battement vide, dont la réponse dit s'il y a une demande.
- Tests (un par outil trouvé, chacun avec délai maximal ; un outil absent du PC n'est pas envoyé, il apparaît donc « Non branché ») :
  - **MCP** : `claude mcp list`, et `codex mcp list` si Codex est installé ;
  - **Shopify** : par boutique `~/.shopify-*.env`, jeton renouvelé si besoin, requête `shop { name }` ; détail = nom de la boutique ;
  - **Search Console** : ADC + liste des sites ; détail = nombre de sites et droits ;
  - **Merchant Center** : par la même ADC si l'accès API existe, sinon absent ;
  - **Firecrawl** : `firecrawl credit-usage` ; détail = pourcentage de crédits ;
  - **Ubersuggest** : son état MCP ;
  - **Claude** : connexion du CLI vérifiée sans consommer d'usage ;
  - **Chrome de Cortex** : simple ouverture du port 9222, **jamais de session CDP** (une sonde CDP, même en lecture, fige un pilote d'images en cours) ;
  - **TrendTrack, Meta, PushRank, Google Ads** : testés seulement si une clé est présente sur le PC ;
  - **Skills** : liste des skills et plugins installés (noms et source : Projet, Perso, Plugins, Codex).
- **Où le script cherche les clés** (convention unique, la même pour tous les membres) : un fichier `~/.<service>.env` par service, et `~/.shopify-<niche>.env` par boutique (`SHOPIFY_SHOP`, `SHOPIFY_CLIENT_ID`, `SHOPIFY_CLIENT_SECRET`, `SHOPIFY_ACCESS_TOKEN`). Existants sur le Mac de Raji : les deux boutiques et `~/.trendtrack.env`. La page « Brancher ce PC » et `installer` affichent cette convention ; une clé rangée ailleurs donne « Non branché », ce qui est vrai du point de vue de Cortex.
- Ce que le rapport ne contient jamais : clé, jeton, mot de passe, adresse e-mail, sortie brute d'une commande. Chaque test produit lui-même un `detail` court, construit à partir de champs choisis.
- Écrit aussi chaque résultat dans `~/.cortex/dernier-etat.json` (section 5.7).

### 5.5 Réglages en ligne

- **API, MCP, Skills** lisent `cortex_etats` des appareils du membre connecté. Chaque ligne : état, détail, « vérifié il y a X min ».
- Plusieurs appareils : sélecteur d'appareil en tête, par défaut le dernier vu.
- Appareil hors ligne (aucun contact depuis 10 minutes) : bandeau « PC hors ligne depuis … » ; les résultats restent affichés, marqués anciens.
- Aucun appareil : la page montre « Brancher ce PC » et rien d'autre ; aucune ligne n'est inventée.
- **Tester** : crée la demande, la ligne passe « Test demandé », puis se met à jour quand le résultat arrive (relecture toutes les 10 secondes pendant 3 minutes au plus). PC hors ligne : bouton inactif, avec la raison.
- **Boutons sans effet réel : tous gardés tels quels** (décision de Raji du 17/11, « pour l'instant je veux tout garder », tri plus tard). Sont concernés : le bouton d'action de chaque service hors Tester (Compléter, Connecter, Brancher, Mettre à jour, Ouvrir et se connecter), « Ajouter la clé » et « Retirer » de la pop-up des clés, le + et la pop-up d'ajout de serveur MCP, les interrupteurs MCP et skills, l'ajout de skill par lien GitHub, les plafonds de dépense IA. Ce chantier ne les modifie pas. La pop-up des clés affiche en plus ce que le PC a trouvé par site (nom de boutique, jamais la clé).
- Carte Supabase : son test actuel est gardé tel quel.

### 5.6 Sécurité

- Clé d'appareil comparée par empreinte, révocable, propre à un membre.
- Un membre ne lit, ne teste et ne révoque que ses propres appareils : chaque requête filtre sur `user_id` de la session.
- Le rapport est traité comme une donnée non fiable : validé, tronqué, affiché comme texte.

### 5.7 Cockpit en local

Hors mode hébergé, Réglages lit `~/.cortex/dernier-etat.json` s'il existe, sinon garde l'affichage actuel. Pas de Tester en local.

## 6. Tests

- Unitaires :
  - lecture de la sortie de `claude mcp list` (connecté, échec, délai) ;
  - aucun secret dans un rapport : chaque test passé sur des sorties qui contiennent jeton et e-mail ;
  - règles du proxy (`POST /api/etat` sans session, le reste fermé) ;
  - route `/api/etat` : clé bonne, mauvaise, révoquée, corps trop gros, `etat` hors liste ;
  - filtre par membre sur toutes les routes de session ;
  - fraîcheur (en ligne, hors ligne, ancien).
- e2e en mode hébergé contre le faux Supabase de `auth-email` : brancher un appareil, envoyer un rapport, le voir dans Réglages ; cliquer Tester, servir la demande, voir la ligne changer ; révoquer, voir l'envoi refusé ; un second membre ne voit rien du premier.

## 7. Ordre de livraison

1. Après fusion de `auth-email`.
2. Migration, routes, proxy.
3. Script `cortex_etat.mjs` et son installation sur le Mac de Raji.
4. Réglages branché sur les données réelles, retrait des faux contrôles.
5. Mise en ligne (une seule mise en ligne de production, crédits Netlify).

**Ce qui est vérifié dans cette livraison** : tout, de bout en bout, sur le Mac de Raji (Claude Code). Windows et Codex sont codés et couverts par des tests unitaires : sorties enregistrées de `codex mcp list`, plus un job GitHub Actions sous Windows pour le script. Ils sont annoncés « non vérifiés en réel » jusqu'au branchement du PC de redle (étape 7 de la spec du 16/11).

## 8. Laissé au constructeur

- Commande exacte qui prouve la connexion du CLI Claude sans consommer d'usage, et le test Merchant Center.
- Forme exacte de l'empreinte de configuration et des fichiers launchd et Planificateur.
- Rythme de relecture côté page dans les bornes ci-dessus.
- Mesure des crédits Netlify des battements (un appel toutes les 2 minutes par PC, environ 720 par jour). Le critère « Tester en moins de 3 minutes » l'emporte : si la mesure dépasse 10 % des 300 crédits mensuels, le constructeur revient vers Raji au lieu d'espacer les passages.
- Découpage des fichiers et libellés, dans le ton de la maquette.

## 9. Réponses après la relecture du constructeur (17/11, choix de Claude)

- **Distribution du script** : dans le dépôt Cortex, servi par Cortex avec la clé d'appareil, rangé dans `~/.cortex/`, mis à jour seul (section 5.4). Ne dépend ni du socle ni des 598 commits bloqués.
- **Windows et Codex** : codés et testés sur sorties enregistrées et sous Windows en CI ; vérification réelle au branchement de redle (section 7).
- **Clés** : convention `~/.<service>.env` et `~/.shopify-<niche>.env`, affichée à l'installation (section 5.4).
- **Rythme** : 2 minutes, le critère des 3 minutes l'emporte sur le budget (section 8).
- **Chrome** : ouverture de port seulement, jamais de session CDP.

## 10. Amendement du 17/11 vers 16 h 45 : clés des API côté serveur

Décision de Raji **relayée par l'autre session Cortex** (ecom-brain-3f), et non reçue directement par cette session : les clés des services (Shopify, Google, Meta…) vont côté serveur, chiffrées dans Supabase (Vault, lisibles par service_role seulement). Réglages doit permettre d'ajouter une clé, de la stocker chiffrée et de la tester depuis le serveur. Cela remplace, **pour les API seulement**, la règle « aucun jeton ne quitte le PC » (sections 1, 2 et 4).

- Le stockage chiffré et les tests serveur sont construits par l'autre session : `src/lib/integrations/*`, branche `integrations`.
- Ce chantier garde les rapports des PC pour ce que le serveur ne peut pas atteindre : MCP stdio, skills, connexion du CLI Claude, Codex, Chrome.
- Règle de la vue, à câbler quand l'API `integrations` sera sur main :
  - une ligne d'API prend l'état serveur si une connexion existe ;
  - sinon elle prend le rapport du PC ;
  - sinon elle affiche « Non branché ».
- Les boutons « Ajouter la clé » et « Retirer » appelleront l'API serveur. Tester appellera le test serveur pour ces lignes, et la demande au PC pour les autres.

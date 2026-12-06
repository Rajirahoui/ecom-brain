---
type: recette
niche: "Tabouret de bar"
created: 2026-11-23
tags: [tabouret-de-bar, blog, robot]
---

# Robot blog — un article par jour

> **Ordre de Raji (2026-11-23)** : chaque jour, un article sur le blog « Actualités » de le-tabouret-de-bar.com. On prend la PAA suivante de la file, on écrit, on fait l'image avec ChatGPT dans le Chrome connecté, on publie. Le PC reste allumé ; c'est la session Claude ouverte qui le fait, une fois par jour.
>
> Stratégie et ordre : `Blog — Stratégie PAA (2026-11-23).md`. File : `blog/file-paa.json`. Outils : `_Scripts/tb_blog.py`, `_Scripts/chatgpt_image_blog.mjs`.
>
> **Puis, étape 12 (2026-11-24)** : un brouillon prêt passe en ligne, un par jour (`_Scripts/tb_produit_du_jour.py`).
>
> **Le rendez-vous quotidien est une tâche planifiée Windows** depuis le 04/12 (Raji : « qu'il ne dépende pas d'une conversation VS Code ; si le PC redémarre, la tâche continue quand le PC se rallume »). Tâche « Robot blog tabouret » → `pythonw _Scripts/robot_blog_tabouret.py passe`, à 10 h 47 puis toutes les heures pendant 12 h, et 5 min après chaque ouverture de session Windows ; une passe manquée (PC éteint) part dès que possible.
> - Chaque passe regarde sans IA si l'article et le produit du jour sont faits. Sinon, à partir de 10 h 47 et 3 essais par jour au plus, elle relance le Chrome 9282 s'il est fermé et lance `claude -p … --permission-mode auto` sur les **étapes 1 à 12**.
> - L'**étape 13** (indexation) est faite par le script lui-même, sans IA, dès que 24 h sont passées depuis la fournée précédente (relance du Chrome 9260 et de l'onglet Search Console si besoin).
> - Journal : `~/.claude/robot-blog/AAAA-MM-JJ.log` (décisions), `…-claude.log` (sortie de Claude), `…-indexation.log`. Réinstaller : `powershell -NoProfile -ExecutionPolicy Bypass -File _Scripts\robot_blog_tabouret_installer.ps1`. Design : `docs/superpowers/specs/2026-12-04-robot-blog-tache-windows-design.md`.
> - Limite : PC éteint ou session Windows fermée = rien ne tourne (Chrome a besoin de la session de Raji). Ça repart à la connexion.
> - Ne plus créer de `CronCreate` pour ce robot : deux robots se battraient pour l'unique onglet ChatGPT du 9282.

Toutes les commandes se lancent depuis la racine du vault, avec `PYTHONIOENCODING=utf-8`.

1. **Jeton Shopify** : `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env bash _Scripts/shopify_token.sh`.
2. **Déjà fait aujourd'hui ?** `python _Scripts/tb_blog.py etat`. Si `publie_aujourdhui` est vrai, on s'arrête. Jamais deux articles le même jour, jamais de rattrapage.
3. **La PAA du jour** : `python _Scripts/tb_blog.py suivant`. Le H1 est la question. S'il ne contient pas « tabouret de bar » (accordé ou coupé), on le reformule le moins possible pour qu'il le porte.
4. **Matière** :
   - les PAA voisines, dans `blog/_donnees-paa-2026-11-23/questions.json` (mêmes recherches de départ) : elles donnent les H2 et la FAQ ;
   - la page qui tient la PAA aujourd'hui (colonne `tient_la_place`), lue pour couvrir au moins ce qu'elle dit ;
   - la fiche de la collection liée (`collections-seo/<lien>.md`) et `Persona et verbatims (2026-11-11).md` pour les chiffres réels et les mots des clients.
   - On ne traite qu'en une ligne le sujet d'un futur article de la file : il aura le sien.
5. **Produits** : `python _Scripts/tb_blog.py produits <collection>` puis 1 ou 2 produits ACTIFS. Les cotes se lisent dans la fiche du produit, jamais inventées. Pas de prix dans l'article : il change avec le lot.
6. **Écrire** `blog/articles/<date>-<handle>/corps.html` et `article.json` (n, title, handle, summary, seo_title < 60 car., seo_description 140-160 car., image_alt, tags). Modèle : l'article du 2026-11-23.
   - Intro de 80 mots au plus, réponse dès la 1re phrase, lien principal dans l'intro (accueil avec l'ancre « tabouret de bar », sinon `/collections/<lien>`).
   - Bloc `tb-produits` juste après l'intro, **image, nom et bouton seulement, aucune description** (Raji, 23/11) :
     `<div class="tb-produits"><div class="tb-produit"><img src=… alt=… loading="lazy"><p class="tb-produit-nom">Nom</p><a class="tb-produit-btn" href="/products/…">Voir le tabouret …</a></div>…</div>`. Images non cliquables. 3 liens au total.
   - **Aucun style en ligne** : la DA (polices, couleurs, tailles) vient du thème, `assets/tb-blog.css`. Le lint le refuse.
   - Environ 6 H2, 2 H3 chacun, « tabouret de bar » dans chaque Hn, sans commencer tous les H2 par le mot-clé suivi de deux-points.
   - Encadré « Conseil » (`<blockquote><p><strong>Conseil :</strong> …</p></blockquote>`), un tableau si utile, FAQ de 5 questions en H3 + JSON-LD FAQPage identique.
   - **Une vingtaine de `<strong>`, bien répartis** (Raji, 30/11 : « par blog une vingtaine de mots en strong, et tu les répartis bien »). Le lint l'exige :
     - 18 à 25 `<strong>` (le libellé « Conseil : » ne compte pas) ;
     - le **mot-clé principal** 2 fois au moins, sous des formes variées (« tabouret de bar », « tabourets de bar de cuisine », « tabouret haut de bar ») ;
     - le reste = **mots-clés sémantiques** de la collection liée et de la PAA (hauteur d'assise, îlot de cuisine, plan de travail, repose-pieds, vérin à gaz, velours…), longues traînes, critères d'achat ;
     - 1 au moins dans l'intro et dans chaque section H2 (FAQ comprise), 6 au plus par section ;
     - jamais deux fois la même expression, 7 mots au plus par `<strong>` (jamais une phrase entière).
   - Ni tiret long, ni `**`, ni bloc Sources.
   - **2 listes à puces au moins** (`<ul>`, 2 points au moins chacune) dans le corps (Raji, 26/11 : « il faut des blogs avec aussi des listes à puces »). Le lint le refuse sinon.
6 bis. **Écrire pour être lu** (Raji, 23/11 : « l'utilisateur doit pouvoir aimer lire, s'intéresser ») : skill `copywriting` avant d'écrire.
   - **L'intro** : 2 à 4 phrases. La 1re phrase RÉPOND à la question, chiffres compris. La dernière donne envie de lire la suite (une promesse concrète : « trois détails font la différence entre le tabouret qu'on adore et celui qu'on renvoie »).
   - **Le corps** : une progression (la règle, pourquoi elle marche, les pièges, le choix), paragraphes de 2 à 4 phrases, des listes à puces dans chaque article (2 au moins) et un tableau quand ça se scanne mieux, scènes concrètes tirées des clients (`Persona et verbatims`) plutôt que des adjectifs. Le mot-clé dans les titres et dans ses `<strong>`, pas dans chaque phrase du texte. Aucun chiffre inventé.
   - **Écrire comme un humain** (Raji, 27/11) : on parle au lecteur comme en vrai (« on a relevé », « faites le compte », « vous allez vite la sentir »), phrases de longueurs variées, mots de tous les jours. Jamais de formule de fin qui sonne comme une maxime (« le bon prix, c'est celui que vous ne payez pas deux fois »), ni « Résultat : », ni « Le vrai X ». La dernière phrase donne une action concrète.
   - Modèles : l'article du 2026-11-23 (version finale) et l'article du 2026-11-27 réécrit (ancienne version gardée dans `corps-v1-publie.html` ; avis de Raji attendu). Puis `python .claude/skills/copy-qa-voice/scripts/voice-lint.py <texte sans balises>` : 0 signal.
7. **Contrôle** : `python _Scripts/tb_blog.py lint <dossier>` jusqu'à `ok: true`.
8. **Pas de jeu des devinettes pour les blogs** (Raji, 23/11) : il alourdissait le texte. Il reste la règle des fiches et des collections.
9. **Image** : `prompt-image.txt` (le vrai produit mis en avant joint en référence, scène liée à la question, mains sans visage si une personne apparaît, 16:9, ni texte ni logo), puis `node _Scripts/chatgpt_image_blog.mjs <url photo produit> <dossier>/prompt-image.txt <dossier>/image.png`. Contrôler l'image à l'œil (produit fidèle, anatomie, aucun texte), puis la convertir en `image.webp` (Pillow, qualité 82, 1600 px de large). Code 2 = ChatGPT déconnecté : prévenir Raji, ne rien publier sans image. Code 4 alors que `curl http://127.0.0.1:9282/json/version` répond (vu le 24/11) : Chrome est figé, pas fermé. Tuer le processus du profil `chrome-robot-blog` et le relancer (`chrome.exe --remote-debugging-port=9282 --user-data-dir="%USERPROFILE%\.claude\chrome-robot-blog" --no-first-run --lang=fr-FR https://chatgpt.com/`) : la session ChatGPT survit.
   - **Un seul onglet chatgpt.com** (constaté le 03/12) : ChatGPT connecté ne charge qu'une page à la fois dans ce profil. Un 2e onglet reste bloqué sur sa requête, ce qui donnait de faux « déconnecté » (code 2) et de faux « Chrome absent » (code 4). Le script réutilise donc l'onglet ouvert au lancement et ferme les autres. Il vérifie aussi que la photo est jointe avant d'envoyer (sinon code 3, rien envoyé).
   - Code 2 alors que l'onglet du 9282 montre l'historique, ou onglet seul qui ne charge plus : fermer les onglets chatgpt.com en trop. Si un onglet seul reste blanc, supprimer le cookie `__oailb` de chatgpt.com (affinité de serveur, la connexion est conservée) par CDP : `Network.deleteCookies {name: "__oailb", url: "https://chatgpt.com/"}`. Puis relancer le script.
10. **Publier** : `python _Scripts/tb_blog.py publier <dossier>` (pose les espaces insécables avant « : ; ? ! », refait le lint, refuse un 2e article du jour ou un titre en double, met la file à jour).
11. **Vérifier** l'article en ligne (HTTP 200, titre, image), puis ajouter une ligne au `📜 Journal sessions` et dans `_index.md` de la niche. Depuis le 25/11, curl reçoit 403 (« Verifying your connection ») sur les articles : lire la page avec `node _Scripts/vitrine_html.mjs <url>` (vrai Chrome).

## 12. Le produit du jour (ordre de Raji, 2026-11-24)

Juste après l'article, un brouillon dont le carrousel est fait passe en ligne. Un seul par jour, jamais de rattrapage. S'il n'y a aucun brouillon prêt, on ne fait rien. L'étape se fait même si l'article du jour a échoué. Outil : `_Scripts/tb_produit_du_jour.py`. Registre : `blog/produits-du-jour.json`. Design : `docs/superpowers/specs/2026-11-24-produit-du-jour-design.md`.

1. **État** : `python -I _Scripts/tb_produit_du_jour.py etat`.
   - Si `fait_aujourdhui` est vrai, l'étape s'arrête.
   - Chaque collection de `a_remailler` se refait d'abord : `python -I _Scripts/tb_produit_du_jour.py mailler <collection>`. Code 3 : la vitrine bloque toujours (429), on réessaie demain.
2. **Choix** : `python -I _Scripts/tb_produit_du_jour.py choisir`.
   - Le robot prend le 1er de la liste : la collection qui a le moins de produits actifs (choix A de Raji), puis l'ordre de `assets/carrousels/_production-v2.md`.
   - Est éligible un brouillon qui a 12 images, un carrousel v2, une collection du menu et un titre qui porte le mot de cette collection.
   - S'il n'y en a aucun, la commande note la journée et on s'arrête.
3. **Description**, si `choisir` affiche des erreurs. On réécrit `description_html` dans `fiches-produits/<slug>.json`.
   - Skill `copywriting` ; base : `Persona et verbatims (2026-11-11).md`, la fiche de la collection (`collections-seo/<collection>.md`) et sa sémantique.
   - Règles :
     - 220 à 500 mots, même sans la phrase du produit suivant ;
     - 4 à 10 `<strong>` différents ;
     - « tabouret de bar » dans chaque H2/H3 ;
     - 4 mots sémantiques au moins ;
     - un seul lien, vers `/collections/<collection>` ;
     - le repère `{{PRODUIT_SUIVANT}}` reste dans sa phrase ;
     - aucun mot de `INTERDITS` (livraison, gratuit, garantie, fait main) ;
     - aucune cote inventée : elles viennent de la fiche.
   - **Les puces et les caractéristiques ne bougent jamais** (Raji, 18/11). Le jeu des devinettes se gagne dans la description, l'accroche et la FAQ.
   - Contrôles : `python .claude/skills/copy-qa-voice/scripts/voice-lint.py <texte sans balises>` (0 signal), puis le jeu des devinettes, puis `python -I _Scripts/tb_produit_du_jour.py controler <slug>` jusqu'à `0 erreur(s)`.
     - Pour les devinettes : `python -I _Scripts/tb_devinettes.py prep-fiches <dossier> <slug>`, puis `node _Scripts/chatgpt_devinette.mjs <dossier>`, puis `tb_devinettes.py juge <dossier>` jusqu'à « devine » partout.
       - Le juge est **ChatGPT en chat éphémère « Non personnalisé »**, une conversation neuve par texte, sur le Chrome 9280 (Raji, 06/12 : « une conv sans data »). Ce chat n'a ni mémoire, ni instructions, ni historique.
       - Le script vérifie ce mode avant chaque envoi. S'il ne peut pas le prouver, il n'envoie rien.
       - Les réponses arrivent dans `<texte>.reponse.txt`.
       - **Jamais un agent Claude comme juge.**
       - Si le Chrome 9280 n'est pas ouvert, le lancer avec la commande en tête du script, puis le refermer à la fin.
     - Le juge oublie souvent la couleur ou la matière de la collection : la faire porter au texte par un trou (« le ███-vert des reflets du colvert » pour le bleu canard), sans empiler les indices.
4. **Publication** : `python -I _Scripts/tb_produit_du_jour.py publier <slug>`. La commande :
   - refuse un 2e produit le même jour, un brouillon non éligible ou une fiche en erreur ;
   - réaligne les tags (une seule collection), passe le produit en ACTIVE et le publie ;
   - rechaîne les liens de sa collection dans l'ordre de la vitrine ;
   - vérifie, puis écrit le registre.
   - La vitrine se lit avec un vrai Chrome (`_Scripts/vitrine_html.mjs`) : elle répond 429 à curl. La ligne du jour est écrite avant l'activation : un 2e produit ne peut pas partir le même jour.
   - Codes de sortie : 0 = tout est bon. 3 = le maillage est à refaire demain (la vitrine bloque) ou la vérification a relevé un écart : lire le champ `verification`.
5. **Trace** : une ligne au `📜 Journal sessions` et dans `_index.md` de la niche (produit, collection, maillage).

## 13. L'indexation Google des produits (ordre de Raji, 2026-11-25)

**Depuis le 04/12, c'est `_Scripts/robot_blog_tabouret.py` qui fait cette étape**, à chaque passe horaire, dès que la fournée est permise : Claude lancé par la tâche ne la fait pas. La procédure ci-dessous sert pour une reprise à la main.

Après le produit du jour, même si les étapes d'avant ont échoué. But : tous les produits en ligne sur Google (« indexe tous les produits en ligne »). La Search Console accepte environ 10 demandes d'indexation par 24 h glissantes, et les essais ratés comptent : on demande une fois par jour, jamais plus.

- Outils : `_Scripts/tb_indexation.py` (liste du jour, bilan) et `_Scripts/gsc_indexer.mjs` (le robot qui clique dans la Search Console).
- Registre : `Niches/tabouret-de-bar/indexation-google.tsv` (quand en UTC, URL, état, résultat). Une page déjà sur Google ou déjà demandée sort de la liste.
- Ordre : **en priorité ce que le robot a publié** (Raji, 27/11 : « il doit indexer en priorité le blog qu'il a publié et le prod qu'il a publié »), jour par jour du plus récent au plus ancien, l'article (`articles/*/article.json`, champ `url`) puis le produit du jour (`produits-du-jour.json`). Ensuite la page plan du site (elle relie tous les produits), puis les autres produits du plus récent au plus ancien. L'article et le produit du jour passent donc en tête de la fournée du jour même.

1. **Liste** : `python -I _Scripts/tb_indexation.py liste <urls.txt>`.
   - Code 4 : la 1re demande de la dernière fournée date de moins de 24 h. L'étape s'arrête. (Compter depuis la fin de la fournée, ~3 h plus tard, faisait sauter un jour sur deux : corrigé le 27/11.)
   - Code 4 alors que l'échéance tombe dans l'heure (1re demande d'hier dans le registre, + 24 h) : attendre et relancer `liste` toutes les 30 s, en arrière-plan, puis lancer le robot. Sinon le départ glisse de quelques minutes par jour et la fournée saute (vu le 28/11 : bloqué à 3 min près).
   - Un `node _Scripts/gsc_indexer.mjs` tourne déjà (une autre session Claude lance aussi le robot vers 11 h) : ne rien lancer.
   - « 0 page(s) à traiter » : tout est sur Google ou demandé. L'étape s'arrête.
2. **Onglet** : `curl http://127.0.0.1:9260/json/list` doit montrer un onglet `search.google.com/search-console` hors page Sitemaps (Chrome debug Shopify, compte tabouretofficial, propriété `sc-domain:le-tabouret-de-bar.com`). Sinon, ouvrir la vue d'ensemble de la propriété dans ce Chrome.
   - Chrome 9260 fermé : le relancer (commande dans la mémoire `chrome-debug-shopify-windows`), puis `curl -X PUT "http://127.0.0.1:9260/json/new?https://search.google.com/search-console?resource_id=sc-domain%3Ale-tabouret-de-bar.com"`. Le titre de l'onglet doit être « Vue d'ensemble » : sinon la session Google est perdue, et c'est Raji qui se reconnecte.
   - Le robot met lui-même l'onglet au premier plan (`/json/activate`) avant de s'y brancher. Chrome gèle les onglets d'arrière-plan de ce profil. Le 30/11, sans cette activation, le robot a attendu 5 h 25 sur la 1re page.
3. **Robot** : `node _Scripts/gsc_indexer.mjs <urls.txt> Niches/tabouret-de-bar/indexation-google.tsv --demander`, lancé en arrière-plan avec notification, jamais détaché. Il inspecte chaque page, passe celles déjà sur Google, demande les autres et s'arrête sur « Quota dépassé ».
4. « Petit problème… » à chaque demande : ne pas relancer le même jour.
   - Code 1 « Chrome ne répond plus depuis 60 s » : une commande CDP est restée 60 s sans réponse (onglet gelé, Chrome fermé). Lire la fin du registre : si aucune demande n'est partie aujourd'hui, refaire l'étape 2 puis relancer le robot. Tests : `node --test _Scripts/test_gsc_indexer.mjs`.
5. **Trace** : `python -I _Scripts/tb_indexation.py bilan` (sur Google, demandés, restants), puis une ligne au `📜 Journal sessions`.

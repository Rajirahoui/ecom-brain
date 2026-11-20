---
type: recette
title: Recette — Launcher Meta Ads (prompt de Malocom)
cerveau: META
created: 2026-11-20
tags: [meta-ads, marketing-api, launcher, recette]
---

# 🚀 Recette — construire son Launcher Meta Ads

> **D'où elle vient** : prompt donné par Malocom le 2026-11-20, rangé mot pour mot ci-dessous.
> **Ce que c'est** : un prompt qui fait construire par Claude Code une appli web locale. Elle transforme un dossier de pubs prêtes en une campagne Meta complète (campagne, ensembles, pubs), **tout en pause**, avec des presets (CBO, ABO Testing, ABO Scaling, Cost cap, Zombie, Bid cap, Promo).
> **État au 2026-11-20** : rangé, **pas construit**. Avant de lancer le prompt, Raji fait l'étape 0 chez Meta (app développeur, utilisateur système, jeton, app en mode Live). Le jeton ne se donne jamais dans le chat.
> **Différence avec la façon de faire actuelle** : aujourd'hui (`Equipe_Ads/guides/06-META-ADS.md`, connecteur officiel `meta-ads`), Raji crée lui-même campagne et ensembles, l'agent ne crée que les pubs. Le Launcher crée aussi campagne et ensembles, budgets compris, mais en pause : le GATE BUDGET du cerveau tient, puisque rien ne dépense avant que Raji active.
> **Hub** : [[05_CERVEAU_META_ADS/00_Cerveau META]].

---

# PROMPT ULTIME — Construire son Launcher Meta Ads avec Claude Code

> À coller tel quel dans Claude Code, dans un dossier vide (ex. `~/Desktop/meta-launcher`).
> Avant de lancer : faire l'ÉTAPE 0 (côté Meta), elle prend 15 minutes et c'est toi qui la fais, pas Claude.

---

## ÉTAPE 0 — À faire toi-même sur Meta (avant le prompt)

1. **Business Manager** : sois admin du portefeuille qui possède ton compte pub, ta page Facebook et ton compte Instagram.
2. **developers.facebook.com** → Mes apps → Créer une app → type **Entreprise (Business)** → rattache-la à ton Business Manager.
3. Dans l'app, ajoute le produit **Marketing API**.
4. **Paramètres de l'entreprise → Utilisateurs système** → crée un utilisateur système **Admin** → « Ajouter des ressources » : ton compte publicitaire (contrôle total), ta page, ton compte Instagram, ton pixel.
5. Sur cet utilisateur système → **Générer un jeton** (choisis ton app, expiration « Jamais ») avec les autorisations :
   `ads_management`, `ads_read`, `business_management`, `pages_show_list`, `pages_read_engagement`, `pages_manage_ads`, `instagram_basic`.
6. **Passe ton app en mode Live** (en haut de la page de l'app). Sinon Meta refuse toutes les pubs : erreur 1885183 « contenu créé par une application en cours de développement ».
7. Note : l'ID du compte pub (`act_…`), l'ID de la page, l'ID Instagram (`instagram_user_id`), l'ID du pixel.
8. **Le jeton ne se donne jamais à Claude dans le chat.** Tu le colleras toi-même dans l'appli (il sera rangé dans le Trousseau macOS / le gestionnaire d'identifiants Windows).

---

## LE PROMPT (copie tout ce qui suit)

```
Tu es un développeur senior Python + expert de la Marketing API Meta (Graph API, version la plus récente stable).
Construis-moi un LAUNCHER META ADS : une appli web LOCALE qui transforme un dossier de pubs prêtes en une campagne Meta complète, EN PAUSE, en un clic.

## Règles absolues (non négociables)
1. TOUT est créé en status PAUSED (campagne, ensembles, pubs). L'appli n'a AUCUN bouton « activer ». C'est moi qui active dans le Gestionnaire de publicités.
2. Le jeton d'accès n'apparaît jamais en clair : je le colle dans un écran Réglages, il est stocké dans le trousseau du système (lib `keyring`), jamais dans un fichier, jamais dans les logs, jamais renvoyé au navigateur.
3. L'appli écoute uniquement sur 127.0.0.1 (jamais 0.0.0.0).
4. Avant chaque vraie création : un passage `execution_options=["validate_only"]` sur chaque objet, et on n'envoie rien si une erreur sort.
5. Si une création échoue au milieu : ROLLBACK automatique (suppression de tout ce qui vient d'être créé dans ce lancement), puis message d'erreur clair en français avec le code Meta et la correction proposée.
6. Toutes les options « IA / Advantage+ créatif » sont DÉSACTIVÉES par défaut (degrees_of_freedom_spec → creative_features_spec en OPT_OUT pour chaque fonctionnalité : amélioration d'image, musique, texte généré, traduction, multi-annonceurs, recadrage, etc.). Je dois pouvoir en réactiver une par une dans les réglages.
7. Journal de chaque lancement (JSON) : ce qui a été envoyé, les IDs créés, les erreurs. Jamais le jeton.

## Stack
- Python 3.11+, FastAPI + Uvicorn, front en HTML/CSS/JS simple (pas de build), `httpx`, `pyyaml`, `keyring`, `pytest`.
- Un environnement virtuel `.venv` créé par un script de lancement double-cliquable (`LANCER.command` sur Mac, `LANCER.bat` sur Windows) qui installe les dépendances la 1re fois puis ouvre http://127.0.0.1:7870.
- Code découpé : `graph.py` (appels API, pagination, retries sur 429/erreurs temporaires avec backoff), `payloads.py` (construction des objets), `presets.py`, `naming.py`, `uploader.py` (images + vidéos), `app.py` (routes), `static/`.

## Fichiers de configuration (YAML, éditables à la main)
- `accounts.yaml` : par compte → ad_account_id, page_id, instagram_user_id, pixel_id, devise, fuseau, pays par défaut, URL du site, paramètres UTM.
- `presets.yaml` : les types de campagnes (voir plus bas), chacun avec rôle, quand l'utiliser, budget par défaut, enchère, structure.
- `naming.yaml` : convention de nommage. Campagne : `<PAYS>_<TYPE>_<MARQUE>_<PRODUIT>_<JJ-MM-AAAA>`. Ensemble : `<Concept>//<Angle>//<Page de destination>//Broad//<Pays>//18+//All`. Pub : nom du fichier créa sans extension.

## Le dossier « prêt à lancer » (entrée)
Un dossier par lancement contenant :
- les créas : images (1:1 pour le fil + 9:16 pour Stories/Reels, même nom avec suffixe `_1x1` / `_9x16`) et vidéos (.mp4) ;
- un `launch.yaml` : compte, preset, pays, budget, date/heure de départ (fuseau du compte), objectif (conversions achat sur le site via pixel), et la liste des ensembles → pour chaque ensemble : nom/concept, URL de destination, liste des pubs → pour chaque pub : fichier(s), texte principal, titre, description, CTA (SHOP_NOW par défaut).
L'appli doit aussi pouvoir GÉNÉRER ce launch.yaml depuis un formulaire (glisser-déposer des créas, remplir les textes).

## Création (ordre exact)
1. Upload des médias : images → /adimages (récupérer le hash) ; vidéos → /advideos puis attendre status=ready, et récupérer une miniature (thumbnail) pour la créa.
2. Campagne : objective OUTCOME_SALES, special_ad_categories=[], buying_type AUCTION, status PAUSED. CBO = budget sur la campagne ; ABO = budget sur chaque ensemble. Pas de catalogue.
3. Ensembles : optimization_goal OFFSITE_CONVERSIONS, promoted_object {pixel_id, custom_event_type: PURCHASE}, billing_event IMPRESSIONS, ciblage large (pays, 18-65+, tous genres, Advantage audience selon réglage), placements automatiques, start_time.
4. Créas :
   - IMAGE avec 1:1 + 9:16 groupés dans UNE seule pub : asset_feed_spec + asset_customization_rules (fil = 1:1, Stories/Reels = 9:16). ATTENTION : dans ce mode, 1 seul texte et 1 seul titre (sinon erreur 1885878), ou alors gérer des body_label par règle.
   - VIDÉO classique (1 texte, 1 titre) : object_story_spec.video_data (et PAS asset_feed_spec, sinon Meta la traite comme du « contenu dynamique » refusé dans un ensemble classique : erreur 1885998).
   - Toujours renseigner page_id ET instagram_user_id (sinon erreur 1772103).
   - URL de destination + paramètres UTM depuis accounts.yaml.
5. Pubs : creative_id, status PAUSED, nom selon naming.yaml.
6. Relecture : relire chaque objet créé par l'API et afficher un récapitulatif (IDs, budgets, dates, statut PAUSED partout, options IA à OPT_OUT) + le lien direct vers le Gestionnaire de publicités.

## Presets à pré-régler (tout modifiable)
- **CBO classique** : 1 campagne, budget campagne (défaut 100/jour), 1 à N ensembles par concept.
- **ABO Testing** : budget par ensemble (défaut 40/jour), 3 à 4 créas max par ensemble, même angle, seuls les hooks changent.
- **ABO Scaling** : on y déplace les gagnantes, budget plus haut par ensemble.
- **Cost cap** : enchère COST_CAP avec un CPA cible saisi.
- **Zombie** : campagne cost cap à CPA cible −20 % où on recycle les pubs perdantes.
- **Bid cap** : disponible mais affiché avec un avertissement (méthode avancée).
- **Promo** : dates de début ET de fin obligatoires.
Chaque preset affiche en une phrase : à quoi il sert, quand l'utiliser.

## Écrans
1. **Accueil** : comptes connectés (test du jeton : /me + accès au compte pub), dépense d'hier, pubs refusées ou avec problèmes (motif + correction proposée), date d'expiration du jeton.
2. **Lancer** : choisir un dossier → aperçu de toute la structure (arbre campagne > ensembles > pubs avec vignettes, textes, liens) → bouton « Vérifier » (validate_only) → bouton « Créer en pause ».
3. **Gérer** : lister les campagnes ; actions « Dupliquer vers… » (autre pays, autre preset, ABO Testing/Scaling, Zombie) en réutilisant le même post (même ID de publication, pour garder les likes/commentaires) — toujours créé en PAUSED, l'original n'est jamais coupé.
4. **Réglages** : coller/remplacer le jeton (stocké dans le trousseau), comptes, options IA, presets, nommage.

## Erreurs Meta à gérer avec un message clair en français
- 1885183 : app en mode développement → « Passe ton app en mode Live sur developers.facebook.com ».
- 1885878 : plusieurs textes avec règles de placement → « 1 seul texte/titre pour une pub image 1:1 + 9:16 ».
- 1885998 : vidéo en contenu dynamique → passer en object_story_spec.video_data.
- 1772103 : compte Instagram manquant → renseigner instagram_user_id.
- 190 : jeton invalide/expiré → « Recolle un jeton dans Réglages ».
- 200 / 10 : permission manquante → lister les autorisations à ajouter au jeton.
- 100 + champ refusé (ex. options standard_enhancements retirées par Meta) → retirer le champ et réessayer une fois.
- 17 / 80004 / 613 : limite de débit → attente et nouvel essai automatique.

## Qualité
- Tests pytest sur la construction des payloads (sans appel réseau, avec des réponses simulées).
- Un mode « simulation » qui affiche tous les payloads JSON sans rien envoyer.
- Interface sobre, sombre/claire, en français, utilisable sans connaissance technique.
- Un README en français : installation, création de l'app Meta, où coller le jeton, comment remplir launch.yaml, que faire en cas d'erreur.

Avance par étapes : 1) squelette + écran Réglages + test du jeton, 2) upload médias, 3) création complète en validate_only, 4) vraie création en pause + rollback, 5) écran Gérer, 6) Accueil. À la fin de chaque étape, montre-moi comment tester, et attends mon OK avant la suivante.
Ne me demande JAMAIS de te donner le jeton dans le chat.
```

---

## Conseils pour l'élève

- Premier test : un compte pub sans dépense, mode « simulation » puis « Vérifier » (validate_only), puis une vraie création **en pause**. Vérifie tout dans le Gestionnaire de publicités avant d'activer toi-même.
- Si Meta change un champ (ça arrive), colle l'erreur exacte à Claude : il corrige `payloads.py`.
- Garde ton jeton secret : quiconque l'a peut dépenser sur ton compte.

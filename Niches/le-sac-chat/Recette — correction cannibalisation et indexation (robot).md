---
type: recette
title: Correction cannibalisation et indexation — passe quotidienne du robot
niche: le-sac-chat
cerveau: INTENTION
created: 2026-09-29
updated: 2026-09-30
tags: [seo, blog, cannibalisation, indexation, robot]
---

# Correction cannibalisation et indexation — passe quotidienne du robot

> Demande de Raji, le 2026-09-16 puis le 2026-09-29 : « intègre au robot la correction des cannibalisations », « il les améliore et il les indexe tous les jours, il en fait 10 ».
> Point de départ : [[AUDIT blog SEO 2026-09-16]]. On y trouve 20 articles de juillet quasi identiques, 9 paires qui visent la même requête et 90 articles sur 128 avec 2 liens internes ou moins.

`robot-google.sh` lance cette passe **en tout dernier**, après l'article du jour, le lien payant et le social. Il la lance dès que la file contient un élément disponible et que le témoin du jour n'existe pas encore.

## 1. La file

- Fichier : `~/.claude/lesacchat/correction-file.txt`. Il vit hors du Bureau, parce que launchd ne peut pas lire le Bureau (panne TCC du 13-08).
- Une ligne = un élément. Traite les éléments **dans l'ordre**.
- Format d'un élément à faire : `A_FAIRE <type> <slugs...> [apres=AAAA-MM-JJ]`. Un élément qui porte `apres=` attend cette date.
- Quand un élément est fini **et vérifié**, réécris sa ligne ainsi : `FAIT <date> <type> <slugs...> -> <ce qui a été fait>`. Ne la réécris jamais avant la vérification.
- Les lignes qui commencent par `#` sont des commentaires.

## 2. Plafonds du jour

- **10 articles modifiés par jour au maximum.** Une fusion de 3 articles compte pour 3.
- **9 demandes d'indexation Search Console au maximum.** L'article du jour prend la dixième.
- Si le plafond tombe au milieu d'un élément, finis l'article en cours et arrête-toi là. L'élément reste `A_FAIRE`, avec une note de ce qui est déjà fait.

## 3. Avant de toucher un article

1. Lis l'article par l'Admin API : `GET /admin/api/2024-10/blogs/122905035092/articles/<id>.json`.
2. **Sauvegarde le JSON complet** dans `~/.claude/lesacchat/correction-sauvegardes/<date>-<handle>.json`. C'est ce qui rend chaque modification réversible.
3. Ne modifie que `body_html`, `title`, `summary_html` et les métachamps SEO (`global.title_tag` et `global.description_tag`).
4. 🔴 Ne touche **jamais** `published_at` d'un article existant. Le robot détecte l'article du jour par cette date, et le blog serait trié autrement.
5. 🔴 Ne change **jamais** le `handle`. L'URL est ce que Google connaît.

## 4. Les types d'éléments

### scan-gsc — lire les pages non indexées

1. Utilise le Chrome du robot, port **9444** : c'est le seul connecté à Search Console. Ouvre la propriété `sc-domain:le-sac-chat.com`, puis **Indexation → Pages**.
2. Relève les URL du blog (`/blogs/actualites/…`) classées « Explorée, actuellement non indexée » et « Détectée, actuellement non indexée ».
3. Ajoute chaque URL **en fin de file** sous la forme `A_FAIRE non-indexe <handle>`, sauf si le handle figure déjà dans la file.
4. Remets l'élément en fin de file sous la forme `A_FAIRE scan-gsc apres=<lundi suivant>`. Le scan revient ainsi chaque semaine, et la file ne se vide jamais pour de bon.

### fusion — deux ou trois articles visent la même requête

1. **Vérifie d'abord que l'intention est vraiment la même.** Relève le top 10 Google de la requête principale de chaque article (Ubersuggest `serp_analysis`, locId 2250).
   - S'ils partagent 3 URL ou plus, c'est la même intention : fais la fusion.
   - Sinon, les intentions sont différentes : ne fusionne pas. Réécris le plus faible autour de sa propre intention, fais pointer chaque article vers l'autre par un lien, et note `-> différenciés, pas fusionnés`.
2. **Choisis le gagnant** dans cet ordre : il a une position (Ubersuggest `page_keywords` ou Search Console → Performances), sinon il est le plus long, sinon il est le plus ancien.
3. Verse dans le gagnant ce que le perdant avait d'utile **et d'unique**. Ne recopie pas des paragraphes qui disent la même chose.
4. **Dépublie** le perdant (`published: false`). Ne le supprime **jamais**.
5. Crée la redirection 301 perdant → gagnant : `POST /admin/api/2024-10/redirects.json`, avec `{"redirect":{"path":"/blogs/actualites/<perdant>","target":"/blogs/actualites/<gagnant>"}}`.
6. Cherche dans tout le blog les liens qui visaient le perdant et remplace-les par le gagnant.
7. **Preuve à fournir :** `curl -sI https://le-sac-chat.com/blogs/actualites/<perdant>` rend `301` avec `location` vers le gagnant.

### reecriture — la grappe de juillet et l'article vide

- L'article garde son URL. Réécris-le **pour de vrai** autour de **sa** situation : train, taxi, pluie, nuit, chaton, senior, etc.
- Il ne doit rester aucune phrase du gabarit commun. Test : aucune suite de 8 mots identique à un autre article du blog.
- Si un autre article du blog couvre déjà la même intention mieux que lui, ce n'est pas une réécriture : fais une **fusion** (voir plus haut).
- Ton, structure et longueur : suis la spec éditoriale de `/Users/redle/Desktop/Obsidian Google/_Ressources/Recette - Blog quotidien (le-sac-chat).md`.
- `sac-de-transport-pour-chat-choisir-bon-modele` (115 mots) : étoffe-le en vrai guide, ou fusionne-le si un guide de choix existe déjà.

### non-indexe — une page que Google a vue et n'a pas gardée

Commence par chercher la cause, dans cet ordre :
1. Contenu trop proche d'un autre article : traite-le comme une **fusion**.
2. Contenu mince : traite-le comme une **réécriture**.
3. Page orpheline : ajoute des liens **vers** elle depuis 2 ou 3 articles déjà indexés et proches du sujet.

Ensuite, demande l'indexation.

### h1 — deux balises h1 dans un article

Le titre de l'article est déjà le `h1` du thème. Passe en `h2` le `h1` qui se trouve dans `body_html`.

### maillage-lot et meta-lot — générer les éléments restants

- `maillage-lot` : ajoute en fin de file une ligne `A_FAIRE maillage <handle>` pour chaque article publié qui a 2 liens internes ou moins.
- `meta-lot` : ajoute une ligne `A_FAIRE meta <handle>` pour chaque article dont le title dépasse 65 caractères ou la meta description 160.
- `maillage` : ajoute au moins 3 liens contextuels, placés dans le texte et non dans une liste en pied d'article.
- `meta` : réécris le title et la meta description aux bonnes longueurs, sans perdre le mot-clé.

## 5. Règles pour tout article modifié

- Au moins **3 liens internes contextuels** vers des articles ou des collections.
- Title de 65 caractères au plus. Meta description de 160 caractères au plus.
- Un seul `h1`. Un `alt` sur chaque image.
- **GATE HALAL :** aucun chiffre, avis ou témoignage inventé, et aucune promesse fausse, même pour étoffer un texte.
- **Vérification sur la page publique**, pas sur la réponse de l'API : code 200, texte à jour, accents intacts, liens qui répondent.

## 6. Demander l'indexation

Passe par le Chrome du robot, port 9444. Utilise la barre « Inspecter n'importe quelle URL » de la propriété, tape l'URL, appuie sur Entrée, puis clique « Demander une indexation ». Le lien profond `/search-console/inspect?...` renvoie un 404 : ne l'utilise pas.

Demande l'indexation pour chaque gagnant de fusion et chaque article réécrit ou corrigé, dans la limite du plafond.

Script tout prêt depuis le 30-09 : `node ~/.claude/lesacchat/correction-outils/gsc-indexer.mjs <dossier-captures> <url1> <url2> …`. Il suit exactement ce chemin, ferme sa page et jamais le navigateur, et écrit une ligne `OK` ou `KO` par URL avec une capture. Deux pièges qu'il gère : le texte « Indexation demandée » existe aussi, caché, ailleurs dans la page (il faut attendre la version visible), et GSC répond parfois « Petit problème… Une erreur s'est produite » : c'est passager, la même URL est passée au second essai le 30-09.

## 6 bis. Les outils de la passe — `~/.claude/lesacchat/correction-outils/`

Rangés là le 30-09 pour qu'une session neuve ne les réécrive pas :

| Fichier | Rôle |
|---|---|
| `prepare.py` | à lancer en premier : photographie le blog (`all.json`) et les URL publiées que le contrôleur accepte |
| `BRIEF-COMMUN.md` | le brief donné aux sous-agents rédacteurs : format du corps, liens, style, GATE HALAL, livrable `out/<handle>.json` |
| `check.py` | contrôle d'un brouillon : caractères hors jeu français, mojibake, tiret long, Hn sans « sac », 3 liens internes vivants, FAQ et JSON-LD, suites de 8 mots communes avec un autre article. `--leger` pour une correction sans réécriture, `--ignore` pour le perdant d'une fusion |
| `publish.py` | publie un brouillon (body, title, extrait, métachamps SEO seulement) puis vérifie la page publique : 200, texte à jour, un seul h1, liens en 200, `<title>` servi |
| `fusion.py` | dépublie le perdant, pose ou re-pointe la 301 et imprime la preuve `curl -sI` |
| `gsc-indexer.mjs` | demande d'indexation, voir § 6 |

Le contrôleur ne compare les brouillons qu'à la photographie du blog : relancer `prepare.py` après chaque publication, sinon deux textes écrits le même jour peuvent partager une phrase sans qu'il le voie (arrivé le 30-09 entre deux brouillons).

## 7. Fin de passe — obligatoire

Écris le témoin du jour, **même si la passe est incomplète ou bloquée** :

```
echo '<n> élément(s) traité(s), <m> indexation(s) demandée(s)' > ~/.claude/lesacchat/correction-$(date +%F).txt
```

Sans ce témoin, le robot relance la passe toutes les 30 minutes. Si la passe a été bloquée, écris la cause dans ce même fichier.

## 8. Revenir en arrière

- Pour annuler une fusion : supprime la redirection (`DELETE /admin/api/2024-10/redirects/<id>.json`), republie le perdant et restaure le gagnant depuis sa sauvegarde.
- Pour annuler une réécriture : restaure `body_html`, `title` et les métachamps depuis la sauvegarde.

## Déjà fait à la main le 2026-09-29

- `robots.txt` : `Sitemap: {{ shop.url }}/sitemap.xml` s'affichait `Sitemap: /sitemap.xml`, parce que `shop.url` est vide dans ce gabarit. La ligne est maintenant écrite en dur : `https://le-sac-chat.com/sitemap.xml`.
- Pagination du blog : 6 articles par page (22 pages) passent à **48 par page**. Les 141 articles tiennent en 3 pages, et toutes sont liées depuis la page 1. Fichier modifié : `sections/main-blog.liquid`.
- Les anciennes versions des deux fichiers du thème sont dans `~/.claude/lesacchat/correction-sauvegardes/`.

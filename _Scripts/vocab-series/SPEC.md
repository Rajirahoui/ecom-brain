# Vocab séries : spec

Rédigée le 2026-09-29. Mode ATELIER, au service de `06_ETUDES/anglais/`.

## But

Raji regarde des séries sur Crunchyroll, dans Chrome, avec les sous-titres anglais. Il ne veut plus mettre pause pour demander la traduction d'un mot. Pendant qu'il regarde, un panneau à droite de la vidéo affiche la ligne en cours, sa traduction et le sens des mots durs. En fin d'épisode, le vocabulaire rejoint `06_ETUDES/anglais/series/`.

Ce que Raji a dit : Crunchyroll dans le navigateur, sous-titres anglais, le panneau latéral de Chrome (option A), sans pause.
Ce qui est supposé : Chrome est son navigateur, la vidéo reste en fenêtre (le panneau latéral disparaît en plein écran), un seul épisode à la fois.

## Architecture : trois pièces

### 1. Extension Chrome (Manifest V3), chargée « non empaquetée »

- `capture.js` tourne dans le monde MAIN de la page, au `document_start`, dans tous les cadres de `*.crunchyroll.com`. Il enveloppe `fetch` et `XMLHttpRequest` et lit la réponse que le lecteur reçoit de `/playback/v<N>/<guid>/web/<navigateur>/play`. Il en extrait la carte `subtitles` (langue vers `{format, url}`). Il ne lance **aucun appel en plus**. Crunchyroll limite les flux simultanés, et un jeton de lecture supplémentaire compterait comme un second écran.
- `content.js` tourne dans le monde isolé, dans chaque cadre. Il garde la carte reçue et la remet au panneau quand celui-ci la demande. Il suit aussi `video.currentTime`, dans le cadre qui contient la vidéo, et envoie la position au panneau toutes les 250 ms tant qu'elle change.
- `background.js` ne fait qu'une chose : ouvrir le panneau quand Raji clique sur l'icône.
- `sidepanel.html/.js` demande la carte à l'onglet et télécharge **toutes** les pistes anglaises, sous-titres et sous-titres CC. Il garde celle qui a le plus de lignes : sur un épisode doublé, la piste « subtitles » ne contient que les panneaux du décor, et le dialogue est dans « captions ». Il découpe le fichier en lignes `{debut, fin, texte}`. Il accepte deux formats : ASS, où il retire les balises `{\…}` et les dessins et remplace `\N` par une espace, et VTT. Il affiche trois choses. En haut, la ligne en cours en anglais, les mots durs soulignés, et la traduction en dessous. Au milieu, la liste des mots durs de la ligne, anglais vers français. En dessous, les lignes précédentes, défilables. Chaque mot porte un bouton « je connais ». Un bouton « Exporter l'épisode » est en bas.

### 2. Hôte local `hote.py` (messagerie native de Chrome, Python 3.9, bibliothèque standard seulement)

Chrome lance l'hôte quand le panneau s'ouvre et l'arrête quand il se ferme. Il n'y a ni serveur permanent, ni port ouvert, et aucun site web ne peut le joindre.

Pourquoi pas un serveur permanent : macOS bloque l'accès au Bureau pour les services en arrière-plan (LaunchAgent), et le vault est sur le Bureau.

Corrigé le 2026-09-29 après le premier essai réel : lancé par Chrome, l'hôte n'hérite **pas** de l'autorisation de Chrome. Chrome se désolidarise de ses hôtes natifs, et le journal TCC montre `/usr/bin/python3` refusé sur `kTCCServiceSystemPolicyDesktopFolder`. L'hôte tourne donc depuis `~/Library/Application Support/VocabSeries/hote/`, où `installer.sh` copie `hote/hote.py` et `hote/glossaire.py` (à relancer après chaque modification). Le cache, les mots connus et les exports vivent aussi dans `~/Library/Application Support/VocabSeries/`. `ranger.py`, lancé depuis le vault, déplace les exports dans `06_ETUDES/anglais/series/` ; le déclencheur côté Raji est « range mon vocab ». Le fichier `com.raji.vocab_series.json` déclare l'hôte, dans `~/Library/Application Support/Google/Chrome/NativeMessagingHosts/`. L'identifiant de l'extension est fixé par une clé `key` dans `manifest.json`, pour que l'autorisation ne casse pas.

| Message du panneau | Réponse de l'hôte |
|---|---|
| `{type: "glossaire", episode, titre, lignes, position}` | Il renvoie d'abord ce qui est déjà en cache. Il traite ensuite l'épisode par paquets, en commençant par le paquet qui contient la position actuelle : 10 lignes pour le premier, pour aller vite, puis 40. Chaque paquet traité est poussé au panneau : `{type: "paquet", episode, resultats}`. |
| `{type: "connus"}` · `{type: "connu", mot}` | `{type: "connus", mots}` |
| `{type: "export", episode, titre, jusqua}` | `{type: "exporte", chemin}` |

Chaque paquet passe par un appel Claude en mode headless :

```
claude -p --setting-sources "" --strict-mcp-config --tools "" --no-session-persistence \
  --model sonnet --output-format json --json-schema <schéma lignes/traduction/mots>
```

Le répertoire de travail est `cache/`, hors du vault, pour que ni le CLAUDE.md ni les hooks ne se chargent. Validé le 2026-09-29 : 3 lignes en 4,7 s, sortie propre.

Consigne donnée à Claude : l'apprenant est francophone, de niveau A2. Chaque ligne est décomposée mot par mot, même les lignes courtes (« I don't know. » → « don't know = ne sais pas »). Seuls les articles, les pronoms personnels et les noms de personnages sont sautés. Raji l'a demandé le 2026-09-29 : « la signification des mots séparés dans tous les cas ». Avant, 20 lignes courtes sur 418 n'avaient aucun mot. La consigne regroupe les expressions (verbes à particule, « I'd rather », « used to »), explique les contractions trompeuses, exclut les mots connus, et donne le sens *dans la phrase*, pas une entrée de dictionnaire.

Stockage :
- `~/Library/Application Support/VocabSeries/cache/<episode>-<cc|st>.json` : revoir un épisode ne recoûte rien. La piste fait partie de la clé.
- `~/Library/Application Support/VocabSeries/mots-connus.txt` : un mot par ligne, lisible à la main.

### 3. Export

Il écrit `~/Library/Application Support/VocabSeries/exports/AAAA-MM-JJ-<titre>.md`, que `ranger.py` déplace dans `06_ETUDES/anglais/series/`. La page contient un tableau mot | sens | phrase de la scène, et porte en tête la mention « hors cours ». Ce vocabulaire ne vient pas du prof : `00_Cerveau ETUDES` tient ce principe.

## Traduction instantanée

Ajoutée le 2026-09-29, à la demande de Raji : attendre 7 s les premières lignes, c'est trop long. Le panneau utilise le traducteur intégré de Chrome (API Translator, Chrome 138+, disponible pour les extensions), qui tourne sur le Mac. Il traduit tout de suite la phrase et chaque mot séparé des lignes à l'écran, puis des 10 suivantes. L'affichage porte la mention « ⚡ traduction rapide » jusqu'à ce que le résultat de Claude, en contexte, le remplace. Le premier usage demande un clic sur « Activer la traduction instantanée », le temps que Chrome télécharge le modèle anglais vers français.

## Anglais britannique

Raji apprend l'anglais britannique à l'école, et Crunchyroll n'a pas de doublage britannique : ses sous-titres sont en-US. Deux aides, ajoutées le 2026-09-29 :
- Un bouton 🔊 sur chaque ligne et chaque mot. Il lit le texte avec la voix britannique du Mac (Daniel en priorité, sinon Google UK, sinon n'importe quelle voix en-GB), sans Internet. Les noms entre crochets et la musique ne sont pas lus.
- Un champ `uk` par mot, rempli par Claude seulement quand un Britannique l'écrirait ou le dirait autrement (*color* → *colour*, *apartment* → *flat*). Le panneau l'affiche « UK : flat », et l'export aussi.

## Filtre des mots

Il n'y a pas de liste de fréquence : Raji veut chaque mot, et « je connais » est le seul filtre. Un clic cache le mot tout de suite dans le panneau, et les paquets suivants l'excluent.

## Erreurs

- Aucun sous-titre capturé après 15 s : le panneau affiche « Recharge la page (F5) ».
- Hôte injoignable (non installé, plantage) : le panneau affiche les lignes anglaises seules et un bandeau « traduction éteinte ».
- Échec d'un appel Claude : une seconde tentative, puis le paquet est marqué « traduction indisponible » et le reste continue.

## Tests

- `node:test` : découpage ASS (balises, `\N`, dessins), découpage VTT, recherche de la ligne à un instant donné.
- `unittest` Python : découpage en paquets et ordre de traitement depuis la position, cache, lecture de la sortie Claude (sous-processus simulé), export Markdown, trames de la messagerie native (longueur sur 4 octets + JSON).
- Vérification réelle : un épisode complet dans le Chrome de Raji.

## Ce que Raji fait, une seule fois

Ouvrir `chrome://extensions`, activer le mode développeur, cliquer « Charger l'extension non empaquetée » et choisir `_Scripts/vocab-series/extension/`. Claude installe lui-même la déclaration de l'hôte (`installer.sh`). Si macOS demande « Google Chrome souhaite accéder au Bureau », répondre Autoriser.

## Coût

Environ 0,02 $ pour 3 lignes au test, frais fixes compris. Un épisode compte environ 400 lignes, soit une dizaine d'appels. La dépense est prise sur le quota de l'abonnement Claude. Si le quota est serré, passer `--model haiku`.

## Hors périmètre (v1)

Netflix, YouTube, le plein écran, la révision espacée, l'audio.

## Risque à lever en premier

Le lecteur fait-il son appel `/play` par `fetch` ou `XMLHttpRequest`, dans la page ou dans un iframe ? S'il passe par un worker, `capture.js` ne le voit pas. Le plan B est la méthode de l'extension libre `AndyNoob/crunchyroll-dual-subs`, fonctionnelle en août 2026 : jeton d'accès, puis appel `play` sur la version, puis suppression immédiate du jeton de lecture.

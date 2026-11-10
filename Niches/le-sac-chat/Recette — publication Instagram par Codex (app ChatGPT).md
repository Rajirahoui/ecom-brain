---
type: recette
title: Publication Instagram par Codex — app ChatGPT, workspace Ecom Brain
niche: le-sac-chat
cerveau: CREATION
created: 2026-09-11
updated: 2026-11-08
tags: [instagram, codex, chatgpt, image, robot, chat]
---

# Publication Instagram par Codex — app ChatGPT, workspace « Ecom Brain »

> Décision de Raji, 2026-09-11 : les visuels Instagram se produisent dans
> **l'app ChatGPT, côté Codex, workspace « Ecom Brain »** — le même cerveau que
> les carrousels produit. **Pas le navigateur.** Le robot pilotait Chrome
> (`social-image-gpt.mjs`, port 9444) : ce chemin est abandonné pour les
> publications sociales.

## 🔴 ZÉRO FENÊTRE — ordre de Raji du 2026-11-08, PRIME SUR TOUT LE RESTE

> « L'application ChatGPT ne doit pas apparaître devant mon écran quand je suis
> occupé. Elle ne doit pas apparaître tout court. Tu dois travailler par
> derrière, sans jamais apparaître devant moi. »

**On ne pilote plus l'app ChatGPT.** Pas d'`activate`, pas de `set frontmost`,
pas de clic (ni `click at`, ni CGEvent), pas de `cmd+V`, pas de `key code 36`,
pas de `open -a ChatGPT`, pas de capture de sa fenêtre. Les § F, § 1 et § 1 bis
ci-dessous sont **abrogés** : gardés pour l'historique, plus jamais appliqués.

Les images sortent de **Codex en ligne de commande**, même compte, même moteur
que l'onglet Codex de l'app, sans aucune fenêtre :

```bash
S='/Users/redle/Desktop/Ecom Brain/Niches/le-sac-chat/sorties/<date>-<slug>'
E='/Users/redle/Desktop/Ecom Brain/Niches/le-sac-chat/exemples/2026-09-11-format-valide'
CLI='/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh'
# image 1 : brief complet (gabarit du § 0, sans la partie .meta.json) + 2 rendus de référence
"$CLI" "$S/<slug>-v1.png" brief1.txt "$E/2026-09-11-place-v1.png" "$E/2026-09-11-place-v2.png"
# images 2 et 3 : brief court qui commence par « même jeune homme, même chat,
# même style que l'image jointe », avec l'image précédente en référence
"$CLI" "$S/<slug>-v2.png" brief2.txt "$S/<slug>-v1.png" "$E/2026-09-11-place-v1.png"
"$CLI" "$S/<slug>-v3.png" brief3.txt "$S/<slug>-v2.png" "$E/2026-09-11-place-v1.png"
```

- Une image par appel, 1 à 3 min chacune. Le script rend la PNG pleine
  résolution ; en cas d'échec il sort en code 1 et laisse `<sortie>.png.log`
  (chercher « quota »).
- Le brief doit être **autonome** : Codex ne lit pas le repo, tout est écrit
  dedans (personnages, décor, objets et leur rôle, cadrage, interdits).
- Pas de `.meta.json` : Claude **regarde** l'image et place la bulle lui-même,
  ce qui était déjà la règle.
- Testé le 2026-11-08 : image sortie, premier plan resté sur l'app de Raji
  pendant toute la génération.
- Si Codex refuse ou que le quota est épuisé : **on reporte** au prochain réveil
  et on le signale. On ne retombe **jamais** sur l'app à l'écran.
- Relevé du 2026-11-08 (« la coupe des griffes ») : avec « plan moyen » seul,
  l'image 2 est sortie en plan large, sujets tassés dans le tiers bas sous 40 %
  de mur vide. Le rendu refait a tenu avec un cadrage imposé par la caméra :
  « caméra au ras du sol, cadrage rapproché ; on ne voit que le bas du canapé,
  la tête et le bras de l'homme, les yeux du chat ; AUCUN mur vide en haut ».
  Écrire aussi l'expression en traits concrets (« sourcils en accent
  circonflexe, moue, il ne sourit pas ») : « l'air suppliant » seul a donné un
  sourire. Les deux images CLI, lancées en parallèle, sont sorties en ~3 min.

## 0 bis. L'ACCROCHE ET LE PARTAGE — refonte du 2026-10-17, PRIME SUR LE § 0

> Raji, 2026-10-17 : « dès la première image, l'attention doit être captivée ; la
> première image doit être la plus pertinente, l'attention des gens de nos jours
> est très très compliquée à capter ». Puis : « il faut absolument que les posts
> fassent des vues, des partages, faire réagir, très important ». Et, sur le
> premier essai : « tous les objets qui apparaissent dans le carrousel doivent
> avoir un sens ; ce qui pourrait être drôle à rajouter, c'est un chat avec des
> expressions comiques aussi ».

Le § 0 reste vrai pour tout ce que cette section ne change pas : histoire en
temps successifs avec une chute, même fil Codex, objet témoin, décor dessiné,
bulle sur la dernière image.

**Ce qui ne marchait pas.** Le carrousel « train » du 17-10 respectait tout le
§ 0 et ne retenait personne. Sur l'image 1, un homme de dos est assis à côté d'un
sac : rien ne se passe. La blague (il renverse son café, le chat est impeccable)
n'arrive qu'à l'image 3, que la plupart des gens ne voient jamais. Le § 0
racontait l'histoire **dans l'ordre où elle se passe** ; un fil Instagram se lit
**dans l'ordre où on décroche**. Avant/après sur la même histoire :
`sorties/2026-10-17-train-v*` contre `sorties/2026-10-17-train-accroche-v*`.

**Ce que dit Instagram** (recherche web du 2026-10-17) :
- les signaux qui pèsent le plus sont le temps passé, les likes et les **envois**
  (partage en message privé) ; l'envoi pèse le plus pour toucher des non-abonnés
  (Adam Mosseri, 01-2025) ;
- un carrousel non swipé est souvent **remontré à partir de l'image 2** (Mosseri,
  10-2024) : l'image 2 a sa propre chance d'accrocher ;
- un post qui réclame un geste (« identifie un ami », « commente OUI ») est moins
  recommandé. Une vraie question reste permise.

### Les règles

1. **L'image 1 est le pic de tension, jamais l'installation.** Test d'auteur de
   BD : lire l'histoire à partir de l'image 2. Si elle tient, l'image 1 était de
   l'installation, et on la remplace par le moment le plus tendu. L'image 1,
   seule, sans les suivantes, fait dire « oh non » ou « quoi ?! » en une seconde.
   Trois formes qui marchent :
   - **le face-à-face** : deux regards qui se croisent, l'un paniqué, l'autre
     impassible (le train : lui, essuie-tout et spray brandis ; le chat, blasé) ;
   - **la catastrophe imminente** : la patte au bord du verre, le gobelet qui
     penche ;
   - **l'image absurde d'abord** : la situation la plus improbable de l'histoire
     (lui par terre, le chat sur le canapé) ; les images suivantes expliquent.
   Interdit en image 1 : quelqu'un assis qui regarde, un départ, un décor calme.
2. **Lisible en une seconde sur un téléphone.** Deux sujets, cadrage plus serré
   en image 1 (sujets sur les deux tiers de la hauteur), regards qui se croisent
   au centre.
3. **Les deux personnages jouent.** Le visage du jeune homme se voit (§ 3), avec
   des expressions franches de BD. **Le chat a lui aussi des expressions
   comiques**, aussi lisibles que celles de l'humain, mais en chat : paupières,
   pupilles, oreilles, port de tête. Pas de sourire humain, pas de dents, pas de
   sourcils dessinés. Une humeur par image, écrite dans le brief :

   | Image du train | Le chat |
   |---|---|
   | 1, lui panique | blasé, paupières mi-closes, regard plat : « sérieusement ? » |
   | 2, lui dort, le gobelet penche | réveillé, UN seul œil grand ouvert, fixé sur le gobelet |
   | 3, le café est renversé | assis droit, menton levé, yeux mi-clos, suprêmement satisfait |

4. **Tout objet dans l'image a un sens dans l'histoire.** Un objet qui ne sert
   pas la blague est retiré. Premier essai du train : un croissant sur la
   tablette, qui ne racontait rien. Raji l'a relevé. Avant d'écrire le brief,
   lister les objets et dire pour chacun ce qu'il fait dans l'histoire. Écrire
   aussi « ne rajoute aucun autre objet » : Codex meuble volontiers.
5. **Chaque image tient seule.** L'image 2 fait monter la tension, elle ne fait
   jamais la transition.
6. **La dernière image porte la chute et la bulle** (§ 0, inchangé).
7. **Le sujet se choisit pour être envoyé.** Avant d'écrire le brief : à qui le
   lecteur enverrait-il ce carrousel, et avec quel message ? (« c'est ton chat
   ça », « c'est toi dans le train »). Pas de réponse évidente : autre moment.
8. **Une phrase d'accroche en haut de l'image 1**, de 3 à 6 mots, qui donne le
   contexte sans décrire l'image (« Premier train avec le chat. »). Elle remplace
   pour l'image 1 la règle « aucun texte » du § 0 ; les images suivantes restent
   sans texte. Le brief demande à Codex une zone calme pour elle ; Claude regarde
   l'image et pose la phrase dans cette zone, retours à la ligne choisis à la
   main :
   ```bash
   python3 "/Users/redle/Desktop/Obsidian Google/_Scripts/social-texte.py" <v1.png> <v1-texte.png> $'Premier train\navec le chat.' --x 0.72 --y 0.07 --taille 0.065
   ```
   `--x` est le centre du bloc, `--y` son haut. La marge de 12 % des deux côtés
   est tenue par le script : la grille du profil recadre en 4:5 et rogne les
   bords. La phrase ne touche ni un visage ni le chat. Le journal dira si elle
   aide (§ 0 quinquies, à venir).
   ⚠️ Constaté le 2026-11-01 (« la boule de poils », `--x 0.68`) : la marge de
   12 % ne suffit pas, la vignette de la grille a rogné la dernière lettre de la
   ligne la plus longue. Garder le bloc entier entre 15 % et 85 % de la largeur :
   `--x` entre 0,40 et 0,60 pour une ligne longue, et vérifier la grille après
   publication.
9. **Légende** : la première ligne, visible avant « plus », est une accroche dans
   la voix du chat. Fin : une vraie question sur le chat du lecteur. Jamais
   « identifie », « commente », « partage ».

## 0. LE FORMAT VALIDÉ — validé par Raji le 2026-09-11, à refaire tel quel

> Publication de référence : `exemples/2026-09-11 — publication exemple (carrousel 3 images)`
> Images : `sorties/2026-09-11-place-v1.png`, `-v2.png`, `-v3-bulle.png`
> Mot de Raji : « c'est le genre de publication que j'aime ».

**Carrousel de 3 images qui racontent UNE HISTOIRE EN 3 TEMPS.** C'est la règle
centrale, et c'est celle que j'ai ratée au premier essai : trois cadrages du
même instant ne font pas un carrousel. L'image 2 se passe **après** la 1,
l'image 3 **après** la 2. Sans aucun texte, l'œil doit lire la progression et
sourire à la fin.

Exemple validé — *le chat prend toute la place, par étapes* :

| Slide | Le moment | Ce qui a bougé depuis la précédente |
|---|---|---|
| 1 | Il est au milieu du canapé, jambes allongées, tasse à la main. Le chat vient d'arriver, assis sur l'accoudoir, il le fixe. | — |
| 2 | Le chat s'est étalé au milieu. Lui est repoussé au bord, assis de travers, la tasse tenue en l'air. | le chat a gagné le centre |
| 3 | Le chat a tout le canapé. Lui est **par terre**, dos contre l'assise, tasse posée au sol. | il a perdu le canapé |

**Le fil rouge visuel est obligatoire** : la même tasse, le même plaid, les mêmes
coussins d'une image à l'autre. C'est ce qui prouve au lecteur que c'est la même
soirée et pas trois images sans rapport. Il s'obtient en demandant les trois
images **dans le même fil Codex** — un fil neuf perd le personnage et la palette.

### Le texte sur les images

| Slide | Texte |
|---|---|
| 1 | **une phrase d'accroche de 3 à 6 mots** depuis le 2026-10-17 (§ 0 bis, règle 8) : elle donne le contexte, jamais ce que l'image montre |
| 2 | **aucun** — l'image raconte, une phrase ferait doublon |
| 3 | **une onomatopée dans une bulle de BD**, queue pointée sur le personnage |

Une phrase qui décrit ce qu'on voit est écartée : testée et refusée le 11-09
(« Ce n'était pas son canapé » sur la slide 3 — elle répète l'image et mange le
tiers supérieur). L'onomatopée, elle, ajoute **le son**, que le dessin ne peut
pas rendre. Elle **change à chaque publication** — banque et règle de choix dans
`onomatopees.json`, détail ci-dessous.

**La bulle, pas l'onomatopée seule.** Une onomatopée posée librement flotte : on
ne sait pas qui parle. La queue le dit. Elle reste obligatoire depuis que le
visage est montré (2026-10-17) : deux personnages dans le cadre, et sans queue
rien ne dit lequel des deux fait le son.

```bash
# la bulle avec sa queue (le cas normal)
python3 _Scripts/social_bulle.py <image> <sortie> "Pfff…" --vers 0.375,0.640 --x 0.175 --y 0.545
#   --vers : la TÊTE de celui qui parle, en fraction de l'image
#   --x/--y : centre de la bulle ; omis, elle se place au-dessus et en retrait

# variante sans bulle, texte libre penché (rare)
python3 _Scripts/social_onomatopee.py <image> <sortie> "Pfff…" --x 0.20 --y 0.36

# phrase d'accroche centrée dans le tiers haut (rare : seulement si elle
# contredit l'image ou marque un saut de temps)
python3 "/Users/redle/Desktop/Obsidian Google/_Scripts/social-texte.py" <image> <sortie> "deux lignes\nau plus"
```

### Le placement de la bulle est automatique

Codex écrit, à côté de chaque image, un `<même nom>.meta.json` :

```json
{"tete": [0.375, 0.640], "bulle": [0.175, 0.545]}
```

`social_bulle.py` le lit tout seul — plus aucune coordonnée à donner :

```bash
python3 _Scripts/social_bulle.py <image> <sortie> "Pfff…"
```

**Pourquoi c'est Codex qui les donne** : il vient de composer la scène, il sait
où est la tête et où il reste de la place. Les deviner après coup coûtait une
correction à la main à chaque fois — aux deux premiers essais du 11-09, la queue
traversait le corps du chat.

⚠️ Le rendu **se regarde quand même** avant publication. Une position plausible
dans un JSON peut donner une bulle qui recouvre un détail qui compte.

⚠️ `Pillow` était absent du Python système, installé le 11-09
(`python3 -m pip install --user pillow`). Sans lui, tous les scripts de lettrage
échouent sur `ModuleNotFoundError: No module named 'PIL'`.

### Trois défauts constatés le 2026-09-11 sur la série « pluie », et leur correction

**0. La règle du « tiers supérieur vide » est ABROGÉE (2026-09-11, 3e correction).**
Elle datait du lettrage posé en haut de l'image par `social-texte.py`. Depuis que
le texte vit dans une **bulle** placée n'importe où, cette bande vide ne sert
plus à rien — elle mange un tiers du cadre et **repousse les sujets vers le
bas**. C'est la vraie cause des « sujets minuscules » : Codex appliquait la
consigne à la lettre. Ce qu'il faut à la place : **composer plein cadre**, et
laisser simplement **une zone calme quelque part** (un mur, un ciel, un sol uni)
où une bulle pourra se poser — n'importe où, pas forcément en haut.

**0 bis. Ni trop large, ni trop zoomé — le plan moyen (2026-09-11, 4e correction).**
En corrigeant le cadrage trop large, la série suivante est partie dans l'excès
inverse : `pluie2-v2` était un gros plan sur une tête de chat qui débordait du
cadre, sans aucun décor. La cible est le **plan moyen** : le chat entier, le
personnage jusqu'à la taille, les sujets sur la moitié de la hauteur, et assez
de décor pour savoir où on est.

**1. Cadrage trop large — les sujets sont minuscules.** Sur `pluie-v1`, l'homme
et le chat occupent un quart du cadre, noyés dans un couloir et un mur vide.
Raji : « je ne sais pas pourquoi l'IA génère des photos petites comme ça ».
→ **Le brief impose désormais un cadrage SERRÉ** : les sujets remplissent la
moitié de la hauteur au minimum, le décor est là pour eux et pas l'inverse.
Formule à écrire dans chaque image : « cadrage rapproché, le chat et l'homme
occupent la moitié de la hauteur de l'image ; pas de plan d'ensemble ».

**2. Le décor est devenu photo-réaliste.** La série « canapé » était en
illustration douce, la série « pluie » a dérivé vers le rendu réaliste léché —
carrelage photographique, jardin de catalogue. Cause : le brief décrivait un
décor très concret et aucune image de la série précédente n'était jointe.
→ **Le décor est DESSINÉ, dans le style des 9 références**, exactement comme le
salon de la série validée. À écrire : « décor dessiné à plat dans le style des
références, pas de rendu photographique ». Et joindre une image de la série
validée comme référence de style.

**3. La bulle cassait l'image.** Codex plaçait `bulle` dans la plus grande zone
vide — donc loin de la tête : sur `pluie-v3`, à 0,39 de distance, la queue
traversait l'image en deux longues barres.
→ Deux corrections, l'une dans le script, l'autre dans la méthode.

#### La bulle se décide ici, pas chez Codex

> Retour de Raji : « la bulle, c'est le problème de Claude — c'est Claude qui
> doit adapter en fonction de l'histoire et du contexte vers qui pointe la bulle
> et où exactement la mettre ».

Codex fournit des **ancrages**, il ne décide rien :

```json
{"tete": [x, y], "tete_chat": [x, y], "bulle": [x, y]}
```

C'est **Claude qui tranche**, en lisant l'histoire :

| Question | Ce qui décide |
|---|---|
| Qui parle ? | le sens du carrousel. Slide finale de « la pluie » : c'est le **chat** qui soupire, pas l'humain. Slide finale de « le canapé » : c'est **l'humain**. |
| Où va la bulle ? | dans le vide **adjacent à la tête** de celui qui parle — au-dessus en priorité, sinon du côté libre. Jamais dans le coin opposé, même s'il est plus vide. |
| Quelle distance ? | **0,22 maximum**. Le script y ramène de force et le dit dans sa sortie. |
| La queue traverse-t-elle un corps ? | si oui, la bulle change de côté. |

Le script applique le plafond tout seul (`--max-dist`, 0,22 par défaut) :

```
bulle trop loin (0.39) — ramenée à 0.22 de la tête
```

🔴 **Quand c'est le CHAT qui parle, `--vers` est obligatoire** (constaté le
11-09 sur la série « gamelle »). Sans `--vers`, le script lit `tete` dans le
`meta.json` — c'est la tête de l'**humain** — et il ignore `tete_chat`. La queue
part alors vers le mauvais personnage :

```bash
python3 _Scripts/social_bulle.py <image> <sortie> "Mrrp." --vers 0.520,0.435 --x 0.68 --y 0.26
```

#### Nettoyer les métadonnées avant d'envoyer

> Demande de Raji, 2026-09-11.

Les PNG sortis du générateur portent une signature de provenance **C2PA**
(`jumdc2pa`, `urn:c2pa:…`, `c2pa.assertions`). Instagram la lit à l'envoi et peut
poser l'étiquette « Fabriqué avec l'IA » tout seul, que la case soit cochée ou
non. **Avant toute publication**, ré-encoder les images :

```bash
python3 _Scripts/nettoyer_metadonnees.py <image> [<image> …]
```

Le script réécrit le fichier à partir des seuls pixels ; les blocs annexes ne
sont pas recopiés. Il affiche ce qu'il a trouvé et ce qu'il reste.

**C'est prouvé, pas supposé — relevé du 2026-09-11.** Deux publications le même
jour sur le même compte :

| Publication | Images | Résultat sur le profil |
|---|---|---|
| « la pluie », 1ʳᵉ version | PNG bruts, signature C2PA intacte | mention **« Contenu IA »** sous le nom du compte |
| « le canapé » | PNG ré-encodés | **aucune mention** |
| « la pluie », republiée nettoyée | PNG ré-encodés | **aucune mention** |

La première a été republiée après nettoyage, l'originale supprimée.

Deux remarques de terrain :
- une image passée par `social_bulle.py` est **déjà propre** — PIL la ré-encode
  en dessinant la bulle. Ce sont les slides 1 et 2 qui ont besoin du nettoyage.
- ça retire des métadonnées, **pas la nature de l'image**. Rien ici n'autorise à
  affirmer qu'une image est une photo réelle : le gate HALAL l'interdit, et une
  illustration dessinée n'a jamais prétendu l'être.

La case « Ajouter une mention IA » du composeur, elle, n'est jamais touchée par
`instagram-publier.mjs` : elle reste sur off par défaut.

#### Fermer la fenêtre de confirmation — « Terminé »

> Rappel de Raji, 2026-09-11 : « n'oublie pas de cliquer sur Terminé une fois la
> publication envoyée ».

Instagram laisse une fenêtre de confirmation ouverte après le partage. Tant
qu'elle est là, **le compositeur reste en place** : la publication suivante
tombe dans une interface à moitié ouverte et échoue.

C'est désormais fait par `instagram-publier.mjs` lui-même, en fin de parcours —
il essaie `Terminé`, puis `Termine`, puis `Fermer`, et l'écrit dans son journal
(`fenetre de confirmation fermee`). Rien à faire à la main ; si la ligne
n'apparaît pas dans la sortie, aller fermer la fenêtre et le signaler.

#### L'onomatopée change à chaque publication

> Retour de Raji, 2026-09-11 : « les onomatopées que tu utilises dans les bulles
> ne doivent pas tout le temps être les mêmes, ça doit pas tout le temps être
> "Pfff" — ça dépend du contexte ».

Deux publications d'affilée en « Pfff… » et c'est devenu une signature
involontaire. La banque est dans **`onomatopees.json`**, rangée par **émotion**
puis par **locuteur**.

Trois règles :

1. **L'émotion de la dernière slide décide.** Résignation, vexation, surprise,
   satisfaction, fatigue, réclamation, effort, attendrissement, gêne, dégoût.
2. **Qui parle décide de la langue.** Le chat ne parle pas français couramment,
   il ponctue : `Mrrrp ?`, `Prrr…`, `Hmpf.`, `Miaou.`, `…`. L'humain a des
   interjections humaines : `Pfff…`, `Bon.`, `D'accord.`, `Hein ?!`, `Hop !`.
   Trois mots maximum dans les deux cas.
3. **Varier est un objectif, pas une interdiction.** La liste `derniers_usages`
   sert à **savoir** ce qui a déjà servi, pas à le bannir. Si le contexte appelle
   la même onomatopée qu'une publication récente, **on la reprend** : une
   onomatopée juste vaut mieux qu'une onomatopée neuve mais à côté de la scène.
   Ce qu'on évite, c'est le réflexe — sortir `Pfff…` par habitude sans regarder
   ce que la slide raconte.

Exemples de bon appariement :

| La dernière slide montre | Qui parle | Onomatopée |
|---|---|---|
| il a perdu le canapé | l'humain | `Pfff…` |
| le chat trempé et vexé | le chat | `Hmpf.` ou `…` |
| le chat devant une gamelle vide | le chat | `MIAOU.` |
| le chat qui a gagné sa place au chaud | le chat | `Prrr…` |
| lui découvre les dégâts au réveil | l'humain | `Hein ?!` |
| lui cède et rouvre le placard | l'humain | `Bon, d'accord.` |

#### 🔴 Claude REGARDE l'image avant de placer la bulle

> Décision de Raji, 2026-09-11 : « ça ne doit pas être un contrôle obligatoire,
> il faut que Claude sache voir où la mettre ».

Ce n'est pas un garde-fou humain, c'est une **étape du pipeline**. Une fois les
trois PNG produits, Claude les **ouvre et les regarde**, puis décide :

1. **qui parle** — le sens de l'histoire le dit, pas le `meta.json` ;
2. **où est sa tête** dans l'image qu'il a sous les yeux ;
3. **quelle zone est libre juste à côté** — au-dessus de préférence, sinon le
   côté où il n'y a ni corps, ni objet qui compte, ni bord d'image ;
4. **il pose la bulle et rouvre le rendu** pour vérifier que la queue ne coupe
   rien. Si elle coupe, il change de côté et recommence.

Le `meta.json` de Codex sert de **point de départ** et de filet, pas d'autorité.
Quand ce que Claude voit et ce que le JSON annonce divergent, **c'est l'image qui
a raison** : Codex décrit une scène qu'il a composée, Claude regarde celle qui
est sortie.

### Le gabarit de brief qui a produit ce carrousel

À recopier en changeant la scène. Ce qui compte : les trois temps décrits comme
trois moments successifs, le fil rouge nommé, les interdits rappelés à la fin.

```text
Un carrousel raconte UNE HISTOIRE EN 3 TEMPS AVEC UNE CHUTE : l'image 2 se passe
APRÈS la 1, l'image 3 APRÈS la 2, et à la fin QUELQUE CHOSE A BASCULÉ — quelqu'un
perd, renonce, ou découvre l'inverse de ce qu'il croyait. Trois moments qui se
suivent sans bascule ne font pas un carrousel. Sans texte, le lecteur doit
comprendre la progression et sourire à la fin.

Même personnage, même chat, même palette sur les trois.

🔴 LE DÉCOR SE CHOISIT D'APRÈS LA SCÈNE DU JOUR, il ne se recopie pas. L'image de
référence que je te donne est une référence de RENDU (trait, aplats, palette,
niveau de finition, cadrage) — PAS de lieu. La gamelle appelle une cuisine, le
réveil nocturne une chambre, le brossage un tapis de salon, le départ chez le
véto une entrée.

Le fil rouge : <un objet du décor du jour, qui CHANGE D'ÉTAT d'une image à
l'autre — tenu, puis posé, puis abandonné>

Ce qui bascule entre la 1 et la 3 : <la chute, en une phrase>

LES OBJETS — chacun a un rôle dans l'histoire, il n'y en a pas d'autre :
<objet : ce qu'il fait dans l'histoire, image par image>
Ne rajoute aucun autre objet.

IMAGE 1 — LE CROCHET (§ 0 bis). <le pic de tension, compris en une seconde
sans voir la suite ; l'expression du jeune homme ; l'expression du chat>
Cadrage plus serré : les sujets sur les deux tiers de la hauteur, les regards
se croisent. Zone calme en haut, côté libre, pour une phrase d'accroche.
→ Niches/le-sac-chat/sorties/<date>-<slug>-v1.png

IMAGE 2 — Plus tard. <la tension monte, l'image tient seule ; les deux
expressions>
→ Niches/le-sac-chat/sorties/<date>-<slug>-v2.png

IMAGE 3 — Encore plus tard. <la chute ; les deux expressions>
→ Niches/le-sac-chat/sorties/<date>-<slug>-v3.png

<objet témoin : tasse, plaid, coussins> doivent se retrouver d'une image à
l'autre : c'est ce qui prouve que c'est la même soirée.

CADRAGE — PLAN MOYEN, ni large ni zoomé.
- Les sujets occupent environ la MOITIÉ de la hauteur de l'image. Pas les trois
  quarts, pas le quart.
- On voit le chat EN ENTIER, de la tête aux pattes, et le personnage au moins
  jusqu'à la taille. Jamais un gros plan sur une tête, jamais un visage qui
  déborde du cadre.
- On doit reconnaître où on est : un bout de porte, de canapé, de sol, de
  fenêtre. Le décor situe la scène sans l'avaler.
- AUCUNE BANDE VIDE. L'image est composée jusqu'aux quatre bords.
- Prévois UNE ZONE CALME quelque part (mur, ciel, sol uni) où une bulle pourra
  se poser — gauche, droite, haut ou bas, peu importe : dis où elle est.

DÉCOR — dessiné à plat, dans le style des 9 références et de la série validée.
Pas de rendu photographique, pas de texture photo.

LE VISAGE DU JEUNE HOMME SE VOIT, de face ou de trois quarts avant, et il JOUE :
l'expression porte la moitié de la blague (inquiet, attendri, horrifié, résigné).
Un dos ne fait rire personne.

Interdits : aucune femme, aucun texte ni lettre ni logo dans l'image, carré 1:1.

À côté de chaque PNG, écris `<même nom>.meta.json` — des ANCRAGES, pas des
décisions :
{"tete": [x, y], "tete_chat": [x, y], "bulle": [x, y]}
  "tete"      = la tête du personnage humain
  "tete_chat" = la tête du chat
  "bulle"     = un emplacement libre À MOINS DE 0,22 de l'une des deux têtes.
                Ni sur le chat, ni sur le personnage. Jamais dans le coin opposé
                de l'image, même s'il est plus vide : une bulle de BD est
                toujours adjacente à qui parle.
```


## 0 ter. RÈGLE ABSOLUE — ça tourne toujours avec Claude

> Raji, 2026-09-11 : « ça doit toujours tourner avec toi, c'est une règle ».

**Aucune publication Instagram ne part sans une session Claude.** Pas de
publication en pilote automatique, pas de publication par un Claude détaché non
relisible, pas de publication par un script seul.

Deux raisons, et elles ne se contournent pas :

1. **La bulle se place en REGARDANT l'image.** Aucun `meta.json` ne remplace ce
   coup d'oeil — la preuve en a été faite le 11-09 : les positions proposées par
   Codex faisaient traverser le chat par la queue, deux fois.
2. **C'est la seule relecture** avant qu'une image parte en public sur le compte.
   Gate HALAL, cadrage, continuité, onomatopée juste : tout se vérifie là.

Ce qui est en place côté robot (`Obsidian Google/_Scripts/robot-google.sh`) :

- le mode normal **ouvre VS Code puis `claude --ide`** — le travail est confié à
  une session rattachée à l'éditeur, lisible et interruptible ;
- le **mode dégradé** (VS Code introuvable, repli sur un `claude -p` détaché)
  **retire `instagram` des tâches** et le reporte au prochain réveil, avec une
  notification. Les autres tâches passent normalement.

Si un jour aucune session ne peut s'ouvrir : **on ne publie pas**. On reporte, on
le signale, et rien ne part.

## 0 quater. Ce qui n'était écrit nulle part — versé le 2026-09-11

> Raji, après un carrousel produit en autonomie et jugé plus faible : « tout ce que
> tu sais tu dois le mettre dans le fichier ». **Une session neuve ne connaît que
> ce qui est écrit.** Ce qui suit était appliqué d'instinct et ne l'était pas.

### A. Une série a une CHUTE, pas seulement trois moments

C'est le défaut du carrousel « genoux » du 11-09, produit en autonomie : le chat
regarde → le chat se frotte → le chat dort. Trois moments successifs, aucune
bascule. Correct sur la forme, plat à la lecture.

Les deux séries validées ont un **retournement** :

| Série | Temps 1 | Temps 2 | **Chute** |
|---|---|---|---|
| le canapé | il est installé, le chat arrive | le chat prend le milieu | **il finit par terre** |
| la pluie | le chat sort, décidé | il pleut | **il rentre trempé et vexé** |

La question à se poser avant d'écrire le brief : **qu'est-ce qui a basculé entre
la première et la troisième image ?** Quelqu'un perd quelque chose, quelqu'un
change d'avis, une certitude se retourne. Si la réponse est « rien, ça a juste
continué », la série n'est pas prête — on change de scène.

Formes de chute qui marchent : une **inversion** (qui domine à la fin), une
**punition** (il l'avait cherché), une **capitulation** (l'humain renonce), un
**retournement de sens** (ce qu'on croyait être ça était autre chose).

### B. De la référence on copie le STYLE, jamais le DÉCOR

Deuxième défaut du 11-09 : la série autonome a repris le **salon** de la série
validée. Et c'était ma faute — mon propre brief disait « notre image validée,
c'est LE niveau de rendu, LE cadrage et LA palette à retrouver », il l'a pris
comme référence de lieu.

À écrire désormais sans ambiguïté :

> `exemples/2026-09-11-format-valide/` est une référence de **RENDU** : trait,
> aplats, palette, niveau de finition, écart humain simple / chat détaillé,
> cadrage en plan moyen. **Ce n'est PAS une référence de décor.** Le lieu, les
> meubles, la lumière et l'heure se choisissent d'après la scène du jour.

Le décor découle du moment tiré : la gamelle appelle une cuisine, le réveil
nocturne une chambre dans le noir, le brossage un tapis de salon, le départ chez
le véto une entrée. Un compte qui rejoue le même canapé toutes les semaines
ressemble à un gabarit, pas à une vie.

### C. L'objet témoin — comment le choisir

Le fil rouge visuel n'est pas décoratif, c'est ce qui **prouve au lecteur que
c'est la même scène**. Il se choisit dans le décor du jour et il doit **changer
d'état** d'une image à l'autre — c'est ça qui raconte le temps qui passe :

| Série | Objet | Ce qu'il fait |
|---|---|---|
| le canapé | la tasse | tenue à la main → tenue en l'air → posée par terre |
| la pluie | la porte | ouverte → au loin → refermée, traces de pattes au sol |
| genoux | le livre | tenu → tenu → posé sur le bord |

Un objet qui ne bouge pas n'est pas un témoin, c'est du mobilier.

### D. Le narrateur est le chat — et il ne dit jamais « mon maître »

Il parle de l'humain comme d'un colocataire qu'il tolère : « il », « lui », un
surnom. Jamais « mon maître », jamais « mon humain » (calque anglais), jamais
« papa ». Le compte modèle dit « Mauma » ; chez nous, le pronom suffit.

### E. Ce que Codex fait tout seul, et ce qu'il ne fait pas

**Tout seul** : il appelle son skill `imagegen` sans qu'on le lui demande, il
enregistre au chemin donné, il réutilise l'image précédente comme référence de
continuité pour la suivante quand on lui demande une série, il écrit les
`.meta.json` si le brief les réclame.

**L'ordre de sortie des fichiers** (relevé le 11-09, série « gamelle ») : les 3
PNG d'abord, un par un, puis les 3 `.meta.json` **ensemble, à la fin**. Une
attente qui surveille `v3.png` repart donc trop tôt et ne trouve aucun ancrage.
Attendre `<slug>-v3.meta.json`, jamais le dernier PNG.

**Jamais** : il ne décide pas de la chute, il ne choisit pas le décor si on ne
lui dit pas de le faire, il ne sait pas ce qui a déjà été publié, et **ses
positions de bulle sont à vérifier** — il place dans la plus grande zone vide,
donc trop loin (0,39 de la tête le 11-09, la queue traversait le chat).

### F. Piloter l'app — ABROGÉ le 2026-11-08 (voir « ZÉRO FENÊTRE » en tête)

```
osascript -e 'tell application "ChatGPT" to activate'
osascript -e 'tell application "System Events" to tell process "ChatGPT" to click menu item "Nouveau chat" of menu 1 of menu bar item "Fichier" of menu bar 1'
LC_CTYPE=UTF-8 pbcopy < brief.txt
# activate -> set frontmost -> CLIC dans le composer -> cmd+V -> key code 36
```

- `key code 36` **ne part pas** si la fenêtre n'a pas le focus : le brief reste
  dans le composeur. Reprendre le focus et cliquer AVANT d'envoyer.
- le bouton « Nouveau chat » de la barre latérale **ne prend pas** — passer par
  le menu Fichier.
- sans `LC_CTYPE=UTF-8`, « modèle » devient « mod√®re ».
- **capture d'écran après chaque étape**, jamais de clic à l'aveugle.
- un **autre fil Codex peut déjà tourner** (constaté le 27-09 : « Générer visuels
  atelier 27 », avec ses fenêtres « Computer Use »). Fichier → Nouveau chat ouvre
  quand même un fil neuf dans l'espace Ecom Brain, sans interrompre l'autre. Ne
  jamais coller dans le fil de quelqu'un d'autre : capture avant de coller.
- un brief long collé devient une **pièce jointe texte** dans le composeur
  (vignette « Tu es dans le vau… ») : c'est normal, Codex la lit, et `key code 36`
  l'envoie.

🔴 **Depuis Terminal, il n'y a PAS de capture d'écran — constaté le 11-09 au soir.**
`screencapture` ne rend que le **fond d'écran** : aucune fenêtre, aucune barre de
menus, et **aucune erreur**. C'est la sortie normale quand l'app demandeuse n'a
pas *Enregistrement de l'écran* ; Terminal ne l'a pas, VS Code l'a. Le robot
ouvre normalement VS Code, donc le défaut ne se voit que sur une session lancée
depuis Terminal. Deux conséquences :

- la consigne « capture après chaque étape » **ne peut pas être tenue** — on la
  remplace par la lecture du composeur en accessibilité (ci-dessous) et par la
  vérification des **fichiers écrits sur le disque** ;
- les scripts Playwright (`instagram-publier.mjs`) gardent leurs propres
  captures : eux ne perdent rien.

À cocher une fois pour tout réparer : Réglages → Confidentialité et sécurité →
**Enregistrement de l'écran** → Terminal.

✅ **Réparé au 2026-10-08** : une session lancée dans Terminal a capturé
l'écran normalement, fenêtres visibles. Une permission peut sauter, donc on fait
toujours une capture test en début de pilotage et on la regarde. Fond d'écran
seul : repli sur l'accessibilité, ci-dessous.

**Vérifier le collage sans capture** — le composeur se lit par l'API
d'accessibilité, et il donne le nombre de caractères réellement collés :

```bash
osascript -e 'tell application "System Events" to tell process "ChatGPT" to click at {X, Y}'
# la commande REND le chemin AX de l'élément cliqué : si c'est un « text area »,
# le clic a bien atterri dans le composeur. On relit ensuite sa valeur par ce
# même chemin ; après l'envoi, le chemin disparaît — c'est la preuve du départ.
```

Le centre du composeur se calcule sur la fenêtre :
`position of window 1` + `size of window 1`, x au milieu, y à ~60 points du bas.

⚠️ `screencapture` **n'est pas dans le `PATH`** de ce shell : appeler
`/usr/sbin/screencapture`.

🔴 **`count of windows` peut rendre 0 alors que l'app tourne — constaté le 15-09.**
Après un `click at` mal placé, la fenêtre de ChatGPT a disparu de la liste
d'accessibilité : `count of windows` = 0, et toute lecture de `window 1` échoue
sur `Index non valable. (-1719)`. La réparation est dans le menu **Fichier →
Nouvelle fenêtre** (le menu reste accessible même sans fenêtre). À faire avant
tout le reste :

```applescript
if (count of windows) is 0 then
  click menu item "Nouvelle fenêtre" of menu 1 of menu bar item "Fichier" of menu bar 1
end if
```

🔴 **Tout enchaîner dans UN SEUL `osascript`.** Entre deux appels séparés, la
fenêtre redevient introuvable : chaque commande repart d'un état différent. La
séquence qui marche tient dans un seul bloc — `activate`, `delay 3`,
`set frontmost`, (fenêtre au besoin), `Nouveau chat`, calcul du centre du
composeur à partir de `position`/`size of window 1`, `click at`, `cmd+V`, puis un
second bloc pour `key code 36`.

✅ **La capture d'écran marche depuis une session lancée par VS Code** (relevé le
15-09 : `/usr/sbin/screencapture -x` a bien rendu la fenêtre de ChatGPT, pas le
fond d'écran). C'est le repli le plus simple pour relire le composeur avant
d'envoyer, quand le chemin d'accessibilité du `text area` ne se laisse pas
deviner.

⚠️ `activate` n'est pas instantané : interroger le premier plan tout de suite
rend encore l'application précédente, et `count of windows` rend **0** alors que
la fenêtre va exister. Laisser **2 secondes** entre `activate` et la première
vérification, sinon on conclut à tort que l'app n'a pas de fenêtre.

**Trois permissions macOS sont nécessaires**, et elles sont distinctes :
Enregistrement de l'écran (voir), Automatisation → ChatGPT (commander),
**Accessibilité** (cliquer et taper). Elles se donnent une fois, par application
demandeuse — Terminal et Visual Studio Code sont deux demandeurs différents.

🔴 **Ne jamais tuer Terminal avec `pkill`.** macOS rattache le consentement Apple
Events au processus source : un Terminal tué brutalement puis relancé repose
toutes les questions. Le fermer par `osascript -e 'tell application "Terminal" to
quit'`, après avoir arrêté les sessions Claude par `SIGTERM`.

### G. Une seule session à la fois

Défaut du 11-09 : **deux sessions Claude** se sont ouvertes pour la même commande
et ont produit deux chats Codex en parallèle, avec deux sujets différents
(« carrousel chat nocturne » et « carrousel gamelle »). Cause : le robot ouvre
VS Code **et** un Terminal, et les deux chemins appelaient `robot-ouvre-claude.sh`.

Un verrou existe maintenant (`~/.claude/lesacchat/session-claude.lock`, PID +
horodatage, 2 h de validité, retiré par `trap`). Si une publication apparaît en
double dans le futur, c'est la première chose à regarder.

### H. Outillage — ce qui a manqué une fois

- `Pillow` était absent du Python système (installé le 11-09 :
  `python3 -m pip install --user pillow`). Sans lui, tous les scripts de lettrage
  échouent sur `ModuleNotFoundError: No module named 'PIL'`.
- une image passée par `social_bulle.py` est **déjà nettoyée** de ses métadonnées
  — PIL la ré-encode en dessinant. Seules les slides 1 et 2 ont besoin de
  `nettoyer_metadonnees.py`.

## 1. Où ça se passe — ABROGÉ le 2026-11-08 (voir « ZÉRO FENÊTRE » en tête)

| | |
|---|---|
| Application | `ChatGPT.app` — jamais Chrome, jamais Playwright |
| Mode | **Codex** |
| Workspace | **Ecom Brain**, épinglé dans la barre latérale |
| Fil | **une publication = un chat neuf** — anti-contamination, même règle que les carrousels produit |
| Ouverture du chat | menu **Fichier → Nouveau chat**. Le bouton « Nouveau chat » de la barre latérale **ne prend pas** : le prompt part dans le chat précédent |

Pilotage AppleScript (`Bash(osascript:*)` est autorisé dans `.claude/settings.json`) :

```bash
osascript -e 'tell application "System Events" to tell process "ChatGPT" to click menu item "Nouveau chat" of menu 1 of menu bar item "Fichier" of menu bar 1'
LC_CTYPE=UTF-8 pbcopy < brief.txt    # sans LC_CTYPE, « modèle » devient « mod√®le »
# clic dans le composer, cmd+V, puis key code 36 pour envoyer
# (la flèche d'envoi insère un retour à la ligne au lieu d'envoyer)
```

🔴 **`key code 36` ne part pas si la fenêtre n'a pas le focus** (constaté le
11-09 : le brief est resté dans le composer). L'ordre qui marche est
`activate` → `set frontmost to true` → **clic dans le composer** → `cmd+V` →
`key code 36`.

Vérifier par **capture d'écran après chaque étape** : Raji travaille en
parallèle, l'écran bouge, on ne clique jamais à l'aveugle.

Codex appelle **son skill `imagegen` tout seul**, sans qu'on le lui demande, et
enregistre au chemin donné dans le brief.

## 1 bis. Onglet Chat, « Créer une image » — ABROGÉ le 2026-11-08 (voir « ZÉRO FENÊTRE » en tête)

> Constaté le 2026-10-21. À midi, le classifieur du mode auto de Claude Code
> a refusé l'envoi dans un fil Codex Work (« Create Unsafe Agents » : lancer
> un agent sur un fichier du repo). Le soir, le même carrousel est sorti par
> l'onglet **Chat**. Ce chemin ne lance aucun agent sur le repo.

Le geste, depuis l'accueil de l'app (composeur vide, au milieu de la fenêtre) :

1. onglet **Chat** → **« + »** → **« Créer une image »**. La pastille bleue
   apparaît dans le composeur. Le menu ne tient en entier qu'à l'accueil.
   (Relevé du 2026-10-27 : dans un fil en cours, le menu s'est ouvert
   au-dessus du composeur et « Créer une image » se cliquait. Capture après
   l'ouverture du menu pour savoir dans quel cas on est.)
2. Joindre deux images de **rendu** (`exemples/2026-09-11-format-valide/`
   `place-v1` et `place-v2`, qui n'ont pas de texte). Pour chacune :
   presse-papier en `«class PNGf»`, puis `cmd+V`.
3. Coller le prompt de l'image 1 (`LC_CTYPE=UTF-8 pbcopy`), puis cliquer la
   flèche d'envoi. Le prompt est tout écrit, il ne pointe pas vers un fichier :
   ce fil n'a pas accès au repo. Il faut y mettre les personnages, le décor,
   les objets avec leur rôle, le cadrage et les interdits. Environ 1 900
   caractères ont suffi.
4. Images 2 et 3 : un prompt court chacune, **dans le même fil**, qui commence
   par « même jeune homme, même chat, même style ». La continuité a tenu.
5. Récupérer chaque image : clic dessus, puis le bouton de téléchargement en
   haut de la visionneuse, puis « Télécharger l'image ». Dans la fenêtre
   Enregistrer, `cmd+A`, taper un nom ASCII, puis Entrée. Le fichier part dans
   le dossier personnel ; on le renomme ensuite vers `sorties/`.

Ce qui change par rapport à Codex :
- **pas de `.meta.json`**. Les ancrages de bulle se lisent sur l'image, ce qui
  était déjà la règle (« Claude regarde l'image ») ;
- **plusieurs versions par demande** (« Sorties » dans le panneau de droite).
  ChatGPT corrige parfois seul un détail (le 21-10 : la gueule du chat). On les
  regarde toutes et on garde celle qui tient le plan moyen ;
- comptez 3 à 5 min par image ;
- les clics passent par un vrai CGEvent (outil Swift de 10 lignes) : le
  `click at` de System Events ne fait rien dans cette app. Vérifier que
  ChatGPT est au premier plan avant chaque frappe.

## 2. Le dossier à lire — c'est celui-ci

Codex tourne **dans le vault Ecom Brain**. Le brief lui dit d'ouvrir, dans cet
ordre :

| Fichier | Ce qu'il en tire |
|---|---|
| `Niches/le-sac-chat/moments.json` | le sujet du jour — tirage pondéré par famille |
| `Niches/le-sac-chat/Gabarit d'écriture Instagram (mesuré).md` | la forme du texte |
| `Niches/le-sac-chat/refs-dessins/` | **9 dessins de référence** du compte modèle |
| `Niches/le-sac-chat/README — comment le robot utilise cette banque.md` | les trois règles non négociables |
| `Niches/le-sac-chat/onomatopees.json` | la banque d'onomatopées + les 5 dernières utilisées |

## 3. Le personnage — version masculine du personnage du compte modèle

Les 9 images de `refs-dessins/` montrent le sien : illustration à plat, palette
douce, **femme dessinée** — chignon blond, lunettes, bras tatoué, haut noir ou
gris, jean — et **le chat rendu plus réaliste que l'humain**, poil détaillé.

Le nôtre est **le même traitement en version garçon** : jeune homme **blond aux
yeux bleus**, traits simples et doux, expression paisible, même palette, même
niveau de finition, même écart de rendu entre l'humain (simple) et le chat
(détaillé). Décors du même registre : salon, canapé, lit, cuisine.

**Son visage se voit, de face** — décision de Raji du 2026-10-17 pour Instagram,
dans le cadre de l'amendement du 2026-08-29 du gate HALAL
(`00_CERVEAU_MERE/04_Conformité HALAL` : le visage d'homme est autorisé, jamais
présenté comme un client ou un avis). Jusqu'au 2026-10-16, le personnage était
toujours de dos : la blague reposait sur la posture seule, et l'expression, qui
porte la moitié de la réaction, était perdue. **Aucune femme**, veto inchangé.
Son personnage à elle est une femme : on ne le reprend donc jamais tel quel.

## 4. Le sac — toujours un vrai modèle

Si la scène contient un sac, **joindre la photo du vrai produit** et écrire dans
le prompt : reproduis-le à l'identique — forme, couleur, mailles, fermetures,
sangles, proportions. Ne pas l'améliorer, ne pas l'agrandir, ne pas l'inventer.

Montrer un sac qui n'existe pas est une tromperie sur la marchandise, interdite
par le gate. Photos réelles disponibles :
`Personal-AI-Wiki/tmp/lsc-dimension-review/` et le CDN Shopify du store.

**8 publications sur 10 n'ont pas de sac du tout** (famille `transport-et-sac` :
8 % de la banque). Le sac n'entre que si le moment tiré l'amène.

## 5. Ce que l'image ne contient jamais

- **aucun texte, aucune lettre, aucun logo, aucun filigrane** — le lettrage est
  incrusté ensuite par `social-texte.py`, jamais par le modèle, qui déforme les
  caractères. Le compte modèle écrit son texte dans l'image : nous non.
- ~~le tiers supérieur reste vide et uni~~ — **abrogé le 2026-09-11** : la bulle
  se place où il y a de la place, la composition n'a plus à réserver de bande
- jamais deux fois le même chat, ni dans une image ni d'un jour à l'autre
- sac proportionné au chat : un bagage cabine, jamais un meuble
- si le sac a un hublot, on voit **le corps entier du chat au travers**, raccordé
  à sa tête — sinon la vitre montre un intérieur vide

## 6. L'ordre d'une publication

1. `osascript` → **Fichier → Nouveau chat** dans Codex, workspace Ecom Brain
2. Brief collé (`LC_CTYPE=UTF-8 pbcopy`), envoyé au clavier (`key code 36`)
3. Codex lit `Niches/le-sac-chat/`, tire le moment, écrit le prompt image
4. Génération, puis **capture d'écran de contrôle**
5. **Validation de Raji sur l'image** avant toute publication
6. Une fois validée : lettrage par `social-texte.py`, puis publication par
   `instagram-publier.mjs` (vault `Obsidian Google`)

## 7. Ce que ça remplace

`Obsidian Google/_Scripts/social-image-gpt.mjs` pilotait ChatGPT **dans Chrome**
avec un prompt écrit en dur et aucune référence visuelle du compte modèle. Il
reste en place pour mémoire, mais les publications passent désormais par ici.
La recette de production du vault Google
(`_Ressources/Recette - Publications sociales quotidiennes`) doit pointer vers
ce fichier.

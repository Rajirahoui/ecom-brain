---
type: campagne
produit: "Ardoise lumineuse LED + feutres (Magic Sketch / Lystavle)"
boutique: Tildane
concurrent: "Lekverk (lekverk.no), page Meta 1427476283774522"
created: 2026-11-16
tags: [meta-ads, persona, analyse-concurrentielle, qamar-v2]
---

# Relevé complet des pubs Lekverk : textes, tests, angles (16-11)

Hub : [[05_CERVEAU_META_ADS/00_Cerveau META|META]] · relevé précédent : [[2026-11-14 - Pubs Lekverk (Bibliothèque Meta)]] · méthode : [[05_CERVEAU_META_ADS/📖 PLAYBOOK Meta]] étapes 0.2 (persona) et 2 (créas).

Demande de Raji : relever toutes les pubs actives de la preuve et tous leurs tests, pour connaître l'angle avant de construire le persona.

## Comment le relevé a été fait

- Méthode de la formation (v2, vidéo 023) : Bibliothèque publicitaire Meta, page Lekverk, **pubs actives, tous pays, tri par impressions décroissantes**. Le haut du tri correspond en général aux pubs qui ont le plus dépensé.
- Relevé le 16-11 vers 19h, navigateur `playwright-fb` non connecté (le navigateur Meta était pris par la session créas). Les données viennent de la réponse brute de la Bibliothèque, pas d'une lecture de l'écran : texte complet, titre, description, bouton, lien, format, date de début et versions de chaque pub.
- Fichiers dans `_donnees-2026-11-16/` :
  - `lekverk-82-pubs-actives.json` : les 82 pubs, dans l'ordre du tri ;
  - `lekverk-19-textes.txt` : les textes originaux, groupés ;
  - `lekverk-page-8-grunner.txt` : la page intermédiaire « 8 raisons » ;
  - `planche-vignettes-1` à `-4.jpg` : l'aperçu de chaque pub, numéroté par rang ;
  - `extraire.py` et `planches.py` : les scripts, pour refaire le relevé.

## Chiffres

- **82 pubs actives** (79 le 14-11), toutes au nom de Lekverk. Diffusion : Facebook, Instagram, Audience Network, Threads.
- **0 pub inactive.** Lekverk n'a encore coupé aucune pub. Le classement par impressions est donc le seul signal de performance.
- Formats : 38 vidéos, 30 images, 14 dynamiques.
- Les 14 pubs dynamiques ne testent rien : chacune a 2 versions avec le même texte et le même visuel en 2 formats d'image. Seul le placement change.
- **19 textes différents.** Un seul texte porte 57 des 82 pubs.
- Aucune donnée d'âge, de sexe ou de portée : Lekverk ne diffuse qu'en Norvège (« Livraison gratuite en Norvège »), hors Union européenne, donc pas de données de transparence UE.

## Le tunnel de vente

- **Avant le 16-11** : pub, puis fiche produit `lekverk.no/products/lystavle-led-tegnetavle-med-12-fargepenner`.
- **Depuis le 16-11** : 3 pubs neuves mènent d'abord à une page intermédiaire de type article : `lekverk.no/pages/8-grunner-lystavle-gave-2026`. C'est un test de tunnel, trop récent pour être jugé.
- Offre Black Month : 1 ardoise 449 kr (barré 599 kr, −25 %), 2 pour 799 kr (−33 %), 3 pour 1 099 kr (−39 %). 7 feutres en plus : +49 kr par ardoise. Livraison gratuite.
- Code Halloween `spooky10`, seulement dans les pubs Halloween du 21-10.

### La page « 8 raisons » (article signé « Nora Berg · Idées cadeaux », mis à jour le 11-11)

Titre : « Oublie les cadeaux qu'on oublie : 8 raisons pour lesquelles la Lystavle est le cadeau de Noël le plus créatif de l'année ».

1. Un cadeau qui brille dès la première fois. C'est le dessin de l'enfant lui-même qui devient magique.
2. Un jeu sans écran que l'enfant crée lui-même. Pas d'appli, pas de vidéos.
3. Un nouveau dessin, encore et encore. On efface avec le chiffon.
4. Les lettres et les chiffres deviennent plus excitants. Voir son prénom briller.
5. Facile à démarrer : tout est dans la boîte, pas d'appli.
6. Plus qu'une ardoise à dessin : un message dans la cuisine, un planning de la semaine, un « bonne nuit » près du lit.
7. Un cadeau de Noël personnel pour un petit créateur.
8. Le Black Month permet d'offrir à plusieurs : frères, sœurs, amis. C'est là que les lots de 2 et 3 sont vendus.

⚖️ Si on reprend ce format, notre page doit être identifiable comme une publicité. La signature d'une rédactrice inventée ne se reprend pas.

## Les textes, classés par meilleur rang

Traductions faites par moi depuis le norvégien. Le rang est la place dans le tri par impressions (1 = le plus d'impressions).

| Rang | Texte | Pubs | Lancé | Angle | Titre (traduit) |
|---|---|---|---|---|---|
| 1 | T01 | 1 vidéo | 12-10 | créativité de l'enfant, sans écran | « Un jeu créatif qui s'illumine » |
| 2 à 11, puis 13 à 77 | **T02** | **57** | 01-10 | **pause écran + apprentissage + fierté** | « **Une raison lumineuse de poser l'écran** » |
| 12 | T03 | 1 image | 21-10 | le dessin de l'enfant en vedette (dinosaure) | « Du trait de feutre au dinosaure lumineux » |
| 26 | T04 | 7 vidéos | 12 au 19-10 | des gribouillis aux œuvres lumineuses, sans écran | « Laisse briller les idées de l'enfant » |
| 28 | T05 | 1 vidéo | 08-10 | cadeau, prix 449 kr | « Un cadeau qui s'illumine » |
| 32 | T06 | 1 vidéo | 08-10 | démonstration, prix 449 kr | « Fais briller le dessin » |
| 36 | T07 | 1 image | 21-10 | réutilisable : l'idée suivante | « L'idée suivante n'a pas besoin d'une nouvelle feuille » |
| 37 | T08 | 1 image | 21-10 | cadeau pour les petits créateurs | « Un cadeau pour les petits créateurs » |
| 40 | T09 | 1 image | 21-10 | **grands-parents**, Noël | « Le cadeau de Noël du petit dessinateur » |
| 54 | T10 | 1 vidéo | 12-10 | le soulagement du parent | « Les enfants ou toi ? » |
| 66 à 82 | T11, T13, T14, T17, T19 | 5 images | 21-10 | Halloween, code spooky10 | « Fais briller les petits fantômes »… |
| 69 | T12 | 2 | 21 et 24-10 | à la table de la cuisine, l'enfant choisit | « Laisse l'enfant choisir le motif » |
| 76 | T15 | 1 image | 21-10 | **grands-parents**, sous le sapin | « Un cadeau de Noël pour l'imagination du petit-enfant » |
| 79 | T16 | 1 vidéo | 16-11 | **problème** : l'enfant se lasse en 5 min | « 8 raisons d'offrir la Lystavle à Noël » |
| 81 | T18 | 1 vidéo | 16-11 | **problème** : écrans, « je m'ennuie » | « 8 raisons d'offrir la Lystavle à Noël » |

⚠️ Le tri par impressions avantage les pubs anciennes. Les pubs du 16-11 sont en bas parce qu'elles ont un jour, pas parce qu'elles perdent.

### T02 : le texte gagnant (57 pubs, rangs 2 à 11)

Titre « Une raison lumineuse de poser l'écran » · description « Livraison gratuite en Norvège » · bouton « Acheter ».

> ✨ Une pause écran qui laisse place aux petites découvertes.
>
> **Magic Sketch de Lekverk est une tablette à dessin LED qui fait briller les dessins, les lettres et les figures de l'enfant.** Dessine avec les feutres, regarde le motif luire, efface et recommence.
>
> Un animal imaginaire. Le prénom de l'enfant. Un message secret pour toi. Ici, l'enfant crée lui-même, et découvre la joie de montrer quelque chose qu'il a fait. 💛
>
> **Pour l'enfant, c'est de la magie. En chemin, il y a de la place pour apprendre :**
> ✍️ **Lettres et motricité fine** : les petites mains s'exercent à tracer, écrire et guider le feutre.
> 🔢 **Chiffres et maths** : compter les étoiles dessinées, écrire des chiffres, essayer des calculs simples ensemble.
> 🔷 **Formes et motifs** : triangles, carrés, symétrie, une initiation ludique aux maths.
> 🎨 **Créativité** : inventer ses motifs, essayer de nouvelles idées, créer sans « bonne réponse ».
>
> Aucun écran nécessaire. Juste les idées de l'enfant, un peu de lumière et de la place pour réessayer.
>
> **Donne à la pause écran quelque chose que l'enfant attend avec impatience.**
>
> Livrée avec feutres, câble USB et chiffon. 👉 Commande Magic Sketch chez Lekverk, et laisse briller la joie de créer.

Ce texte suit une chaîne nette :
- **Émotion** : magie pour l'enfant, fierté de montrer son dessin.
- **Justification** : apprentissage (lettres, motricité fine, maths, formes).
- **Problème en toile de fond** : l'écran, à remplacer par quelque chose que l'enfant « attend avec impatience ».

### T01 : la pub n°1 (vidéo du 12-10, rang 1)

> Fais briller les dessins de ton enfant. La Lystavle Lekverk laisse place aux couleurs, à l'imagination et au jeu créatif sans écran. Efface et redessine : sept feutres inclus. Clique et découvre l'offre du moment.

Titre « Un jeu créatif qui s'illumine », description « Sept feutres inclus ». C'est un texte court. La vidéo fait le travail : une main qui dessine, les traits qui brillent.

### T16 et T18 : le nouvel angle « problème » (16-11, texte long, vers la page « 8 raisons »)

T18, accroche : « **Les parents commencent à remplacer le temps d'écran par CECI.** J'ai remarqué une meilleure concentration et attention en seulement trois semaines. »

Suite de T18 :
> Si tu es parent d'un jeune enfant qui passe plus de temps sur les écrans que tu ne le voudrais, tu reconnais peut-être ça. Tu veux réduire le temps d'écran, mais chaque fois que tu enlèves l'écran, tu entends « je m'ennuie » cinq minutes plus tard. Quand l'écran devient la façon la plus simple de se divertir, les autres activités paraissent vite ennuyeuses. Alors au lieu de simplement enlever l'écran, donne à l'enfant quelque chose de captivant à faire avec ses mains. […] Le temps sans écran ne consiste plus à dire à l'enfant ce qu'il n'a pas le droit d'avoir, mais à lui donner quelque chose qu'il a vraiment envie de faire. Remplace le scroll par la créativité. Jusqu'à −40 % pendant le Black Month.

T16 vise la même personne sous un autre angle :
> Si tu es parent d'un enfant **de 3 ans et plus**, qui a toujours besoin de quelque chose de nouveau […] chaque activité retient son intérêt **cinq minutes** avant qu'il passe à autre chose. C'est facile de dire « on fait autre chose ? », mais bien plus dur de trouver quelque chose que l'enfant a vraiment envie de continuer. […] Au lieu de regarder la prochaine vidéo, l'enfant peut dessiner sa prochaine idée. […] Les enfants apprennent en jouant : lettres, dessin, motricité fine, coordination œil-main, sans que ça ressemble à une leçon. Donne à l'enfant quelque chose pour créer, pas seulement quelque chose à regarder.

⚠️ « Meilleure concentration en trois semaines » est un témoignage à la 1re personne qu'on ne peut pas vérifier. On ne le reprend pas tel quel : faux témoignage, et promesse sur un effet qu'on ne peut pas prouver.

## Les angles visuels (planches de vignettes)

- **Haut du classement (rangs 1 à 11, 13, 14, 18, 20, 24 à 26)** : vidéos tournées au téléphone, gros plans sur des **mains qui dessinent ou décalquent** des personnages connus (Bob l'éponge, Pikachu). Les traits brillent dans la pénombre et il y a peu de visages. C'est de la démonstration pure, l'effet « wow ». ⚠️ Les personnages sous licence sont un risque de droits d'auteur pour nous.
- **Rang 6, lancé le 12-11** : une image du **contenu de la boîte** (« Prêt pour la prochaine idée de dessin » : ardoise, feutres, câble USB, chiffon). Elle est montée au rang 6 en 4 jours, c'est le signal le plus fort des pubs récentes. Elle répond à l'objection « qu'est-ce que je reçois ? ».
- **Vidéos face caméra** : surtout des **femmes de 25 à 45 ans** (rangs 27, 39, 64, 67, 70, 78). Une femme d'environ 55 à 60 ans dit « Chaque jour ! » avec une tablette au premier plan (rang 48). Accroches écrites à l'écran :
  - « SI TON ENFANT ADORE… » ;
  - « SI TU EN AS MARRE… » ;
  - « À tous les petits artistes » ;
  - « Regardez ce qui se passe quand on allume la lumière ! » ;
  - « Toi aussi tu cherches… » ;
  - « Au lieu de regarder la prochaine vidéo ».
- **Scènes « problème »** : un enfant sur une tablette (rangs 41 et 73, le 73 avec la mère au premier plan).
- **Preuve sociale** : vidéo en réponse à un commentaire « Je l'ai acheté pour mon fils, et il l'adore ! » (rang 28).
- **Images générées par IA, une par angle** (01-10) :
  - pause écran : « Une pause écran lumineuse » ;
  - prénom : « Un prénom. Une petite victoire. Apprends les lettres en jouant » ;
  - chiffres : « Compte. Dessine. Découvre » ;
  - formes : « Les formes deviennent un jeu » ;
  - symétrie : « Sauras-tu dessiner l'autre moitié ? » ;
  - fierté : « Regarde ce que j'ai fait ! », « Un petit chef-d'œuvre, rien qu'à eux » ;
  - moment à deux : « Une idée de chacun de vous » (un père et sa fille) ;
  - cadeau : « Offre la joie de créer » ;
  - message : « Un petit mot, un grand sourire », avec « COUCOU MAMAN » écrit sur l'ardoise ;
  - mode d'emploi : « Dessine. Allume. Efface », en 3 étapes.
- **Grands-parents (21-10)** : un grand-père avec sa petite-fille, et une grand-mère avec son petit-fils devant le sapin.
- Enfants montrés : **4 à 8 ans**, filles et garçons. Décor : table de cuisine ou de salon de style scandinave, lumière chaude, soirée d'hiver.

## Leurs tests, dans l'ordre

1. **01-10, lancement (51 pubs)** : un seul texte (T02) avec une cinquantaine de visuels différents. **Ils testent les visuels, pas le texte.** Ce lot occupe encore presque tout le haut du classement.
2. **08-10** : 2 vidéos avec un texte court et le prix (T05 cadeau, rang 28 ; T06, rang 32).
3. **12 au 19-10** : textes courts sur de nouvelles vidéos, dont des vidéos face caméra. T01 devient la **pub n°1**. T04 va du rang 26 au rang 78. « Les enfants ou toi ? » reste au rang 54.
4. **21-10, test d'angles (12 images, un texte par angle)** :
   - **gagnant : la créativité de l'enfant (dinosaure), rang 12** ;
   - l'idée suivante : rang 36 ;
   - cadeau pour petits créateurs : rang 37 ;
   - **grands-parents** : rangs 40 et 76 ;
   - table de la cuisine : rang 69 ;
   - Halloween : rangs 66 à 82, fin de saison.
5. **12-11** : image du contenu de la boîte, **rang 6 en 4 jours**.
6. **16-11, test de tunnel** : 2 vidéos à texte long sur le problème des écrans, vers la page « 8 raisons », plus une pub T02 redirigée vers la même page. Trop tôt pour juger.

## Ce qu'on en retient pour le persona

- **Angle n°1, prouvé par le volume et le classement** : la **pause écran qui plaît à l'enfant**. On ne prive pas l'enfant d'écran, on lui donne quelque chose qu'il a envie de faire.
  - Émotion côté enfant : la magie, la fierté de montrer son dessin.
  - Justification côté parent : l'apprentissage (lettres, motricité fine, chiffres, formes).
- **Angle n°2** : la **créativité de l'enfant**, ses propres idées qui brillent (rang 1 et rang 12).
- **Angle n°3, saisonnier** : le **cadeau de Noël**, y compris de la part des grands-parents. Les lots de 2 et 3 sont vendus comme des cadeaux pour frères, sœurs et amis.
- **Niveaux de conscience visés** :
  - pas conscient du problème : les vidéos de démonstration, qui sont en haut ;
  - conscient du problème : l'écran, « je m'ennuie », l'enfant qui se lasse en 5 minutes ;
  - cherche une solution : une activité sans écran, une idée de cadeau ;
  - déjà au courant du produit : le contenu de la boîte, le prix, l'offre.
- **Le persona de la preuve, à confirmer par les avis Amazon et les forums** :
  - **un parent, le plus souvent une mère d'environ 28 à 45 ans, d'un enfant de 3 à 8 ans** ;
  - il trouve que l'enfant passe trop de temps sur les écrans et culpabilise ;
  - il essaie d'autres activités, mais l'enfant décroche au bout de 5 minutes et dit « je m'ennuie » ;
  - il veut une activité sans écran qui retient l'enfant et qui lui apprend quelque chose sans en avoir l'air ;
  - à l'approche de Noël, il cherche un cadeau qui ne finira pas oublié dans un coin.
- **Persona secondaire** : **les grands-parents** qui cherchent le cadeau de Noël du petit-enfant qui aime dessiner (« quoi mettre sous le sapin ? »), avec l'idée d'un moment créatif partagé. Lekverk l'a testé le 21-10, résultat moyen (rangs 40 et 76).
- **Objections déjà traitées par Lekverk** :
  - « qu'est-ce qu'il y a dans la boîte ? » : visuel du contenu, rang 6 ;
  - « est-ce que ça marche vraiment ? » : démonstrations ;
  - « il va s'en lasser » : l'idée suivante, l'ardoise réutilisable ;
  - « encore un écran ? » : « pas d'appli, pas de vidéo » ;
  - prix : lots, −25 à −39 %, livraison gratuite.

## Suite de la méthode (formation, module 3)

1. Site du leader en vue mobile : bénéfices dans l'ordre d'apparition, avec leur nature (fonctionnel ou émotionnel). La fiche a été capturée le 13-11 dans `raw/concurrents/lekverk-2026-11-13/` et la page « 8 raisons » est relevée ci-dessus.
2. Avis Amazon (.com puis .fr) sur les « LED drawing board » / « light up drawing board » ayant le plus d'avis : douleurs avant et bénéfices après (5★), défauts (1★), manques (3-4★).
3. Forums et Reddit : en cherchant le nom du produit, on trouve des gens qui connaissent déjà le produit. En cherchant le problème (« screen time », « kid bored », « activité calme sans écran »), on trouve des gens qui cherchent une solution.
4. Avatar précis, puis fiche persona au format de la formation, qui alimente le [[BRIEF NICHE (template)|BRIEF NICHE]] de l'ardoise.

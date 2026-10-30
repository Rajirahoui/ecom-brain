---
type: plan
niche: doudou-peluche
date: 2026-10-29
---

# TikTok Calinuage : carrousels univers, vidéos qui marchent, habillage citrouille

> **Pour l'agent :** exécuter avec `superpowers:executing-plans`, tâche par tâche, cases `- [x]`.

**But :** un premier lot TikTok pour Calinuage. Trois carrousels univers de 5 slides, trois vidéos où la peluche marche sur ses pattes dans un décor (pas sur fond studio), et un habillage double citrouille/automne sur deux peluches. Aucune publication n'est faite ici : Raji publie.

**Pourquoi ce format :** sur TikTok la photo seule ne produit ni temps de visionnage ni swipe. Le carrousel 4 à 7 slides rattrape une partie de l'écart sur les enregistrements, la vidéo reste devant. L'atout de Calinuage est l'univers (`ca-hiver`, `ca-highland`), le gabarit vidéo qui marche est déjà prouvé chez les concurrents et déjà monté dans `creas-meta/kawaii.py`. Ce plan marie les deux.

> [!warning] Lot partiel au 29/10, bloqué sur les crédits Flora
> `BILLING_NOT_ENOUGH_CREDITS` en cours de lot. Obtenu : 4 bases 9:16, le rush pingouin, une scène de carrousel, 6 sorties publiables. Manquent les rushes panda et renard et 8 scènes de carrousel. État détaillé et coût réel : `creas-meta/tiktok/README.md`.

> [!important] Virage du 30/10 : paysages, citrouille abandonnée
> Raji écarte les fonds du 29/10 (gros plans écrasés en bokeh) et désigne `ca-hiver.png` et `ca-highland.png` comme référence de rendu : vrai paysage, peluche petite, horizon visible. Trois bases refaites par `creas-meta/paysages.py` (pilote ChatGPT, Flora toujours à sec). L'univers citrouille et l'habillage Halloween sont abandonnés, un seul titre par peluche. L'ours bouclé sort du lot. Détail : `creas-meta/tiktok/README.md`.

## Décisions de Raji (29/10)

1. Le mouvement jambes et corps des `rushes/kw-*.mp4` va **dans le décor univers**, pas sur fond studio uni.
2. Le compte TikTok n'est pas bloquant : on produit les fichiers, Raji publie depuis le compte qu'il veut.
3. L'univers citrouille/automne se fait sur **panda roux kawaii 16 cm** et **ours beige tout bouclé**.

## Mes appels (à corriger si c'est faux)

- **Format 9:16 natif, 1080 x 1920.** Les rushes existants sont en 768 x 960 (4:5) : un recadrage perdrait 30 % de la largeur utile et couperait les pattes, qui sont le sujet. On régénère en 9:16 au lieu de recadrer.
- **Carrousel = 5 slides.** Dans la fourchette qui performe, et c'est le nombre que les packshots réels permettent de tenir sans inventer.
- **Premier lot = 3 paires** (carrousel contre photo seule, même peluche, même légende, 24 h d'écart). Deux posts ne prouveraient rien.
- **Sorties muettes.** Le son tendance se choisit dans l'app TikTok, il ne peut pas être posé dans le fichier sans risque de droits.
- **Une base, deux habillages texte.** Version Halloween publiée les 30 et 31/10, version automne qui vit jusqu'à décembre. Zéro génération en double.

## Contraintes globales

- Texte jamais généré par un modèle : image seule en img2img, texte posé par code aux polices du site (Fraunces titres, Nunito reste). Pattern `calques()` + `cdp_headless.Chrome` de `creas-meta/habillage.py`.
- Génération toujours depuis le packshot réel du catalogue (`carrousel_peluches.PRODUITS`, clés `kawaii-16-panda-roux` et `ours-boucle`).
- Gate HALAL sur chaque image et chaque frame : aucune femme, aucun visage d'homme, produit fidèle au packshot, zéro fausse urgence, zéro faux avis, zéro prix barré.
- Citrouille cosy, pas Halloween gore : le persona est un parent de jeune enfant.
- Chiffres affichés uniquement depuis `build-theme/donnees/fiches_peluches.py` et `donnees/delai_retour.py`.
- Un seul pilote ChatGPT ou Flora à la fois. Le quota ChatGPT arrive déguisé en TIMEOUT : compter les images avant de conclure à une panne.
- Les créas Meta du 24/10 et du 29/10 ne bougent pas.

## Architecture

Un seul script neuf : `creas-meta/tiktok.py`. Il importe ce qui existe plutôt que de le recopier.

| Ce qui existe | Ce qu'on en fait |
|---|---|
| `carrousel_peluches.PRODUITS` | sert les locks produit et la description fidèle |
| `creas-meta/habillage.py` `calques()` | modèle de calque PNG transparent, repris en 1080 x 1920 |
| `creas-meta/kawaii.py` `monter()` | modèle de composite ffmpeg et de carte de fin |
| `statiques/statiques.py` `rendre()` | modèle de pose de titre par `cdp_headless` |
| `assets/<produit>/01-couverture.png` | packshot réel, slide 5 de chaque carrousel, zéro génération |

Sorties dans `creas-meta/tiktok/` : `bases/`, `rushes/`, `sorties/`.

---

### Tâche 1 : trois bases univers 9:16

**Produit :** `tiktok/bases/tk-panda-citrouille.png`, `tk-ours-citrouille.png`, `tk-highland.png`, en 1080 x 1920, img2img depuis le packshot.

Scènes, cinquième supérieur laissé calme pour le titre :

| Clé | Produit | Scène |
|---|---|---|
| tk-panda-citrouille | kawaii-16-panda-roux | la peluche debout dans l'herbe courte d'un champ de citrouilles, deux ou trois petites citrouilles orange autour d'elle, feuilles mortes, lumière dorée de fin d'après-midi, aucune décoration d'Halloween, aucune personne |
| tk-ours-citrouille | ours-boucle | la peluche debout sur un tapis crème près d'une fenêtre, une petite citrouille et un plaid bleu pâle, lumière chaude du soir, intérieur cosy, aucune personne |
| tk-highland | highland-25 | reprise de l'univers `ca-highland` recadré en 9:16, regénéré pour que la peluche soit debout sur ses pattes et entière dans le cadre |

- [x] Quatre bases en 1536 x 2752 (9:16), recadrées en 1080 x 1920 au montage, produit contrôlé contre son packshot fournisseur.
- [x] Gate HALAL passé sur les quatre. L'ours bouclé a demandé deux reprises : poil lisse au lieu des rosettes, puis un second ours fantôme dans le haut du cadre.

### Tâche 2 : trois rushes où la peluche marche

**Produit :** `tiktok/rushes/tk-<cle>.mp4`, image-to-video depuis la base de la tâche 1, 9:16, 6 s environ.

Consigne de mouvement, la même que les rushes kawaii qui marchent déjà : la peluche avance vers la caméra sur ses deux pattes, dandinement lent, bras qui balancent, corps qui se balance d'un pied sur l'autre, caméra fixe à hauteur de la peluche. Le décor reste en place, c'est la peluche qui bouge.

- [x] Rush pingouin rendu, pattes jaunes visibles, dandinement lisible, contrôlé sur 4 frames, aucun morphing.
- [ ] Rushes panda roux et renard : échoués sur les crédits Flora, à relancer.

### Tâche 3 : `tiktok.py`, calques et montage

**Fichiers :** créer `creas-meta/tiktok.py`.

**Produit :** `python3 tiktok.py --calques` puis `--monter` écrit `tiktok/sorties/tk-<cle>-<habillage>.mp4` en 1080 x 1920, légende en haut au premier tiers, bascule sur la carte de fin au dernier tiers (nom du produit, « Je l'adopte »), sortie muette.

Deux habillages par vidéo, `halloween` et `automne`, même rush :

| Clé | Légende halloween | Légende automne |
|---|---|---|
| tk-panda-citrouille | Il a trouvé sa citrouille. | Il a trouvé son automne. |
| tk-ours-citrouille | Le seul monstre de la maison. | Les soirées se font douces. |
| tk-highland | Des Highlands. À son lit. | Des Highlands. À son lit. |

- [x] `tiktok.py --controle` : toute sortie doit faire 1080 x 1920, toute vidéo durer entre 5 et 8 s. 6 fichiers contrôlés.
- [x] Une seule sortie quand les deux titres sont identiques, pour ne pas publier deux fois le même fichier.
- [x] `tk-pingouin-neige-automne.mp4` écrit, relu sur 4 frames.

### Tâche 4 : trois carrousels de 5 slides

**Produit :** `tiktok/sorties/carrousel-<cle>/01..05.png`, 1080 x 1920.

Structure fixe, une peluche par carrousel :

| Slide | Contenu | Génération |
|---|---|---|
| 01 | le décor large, peluche petite, titre posé par code | base de la tâche 1 |
| 02 | peluche dans le décor, plan moyen | img2img |
| 03 | macro matière (poil bouclé, peluche du panda) | img2img |
| 04 | la peluche dans un vrai lit d'enfant | img2img |
| 05 | packshot catalogue + « Je l'adopte » | `assets/<produit>/01-couverture.png`, zéro génération |

- [ ] Une seule scène obtenue (macro panda) : 8 générations échouées sur les crédits.
- [x] Un carrousel sous 4 scènes est écarté par le script, pour qu'un carrousel bancal ne parte jamais en ligne.

### Tâche 5 : les photos seules du test

**Produit :** pour chaque peluche du lot, une image unique 1080 x 1920 = le slide 01 de son carrousel, titre compris, exporté seul.

Zéro génération. C'est le bras témoin du test, il doit être le même visuel que le slide 1 du carrousel, sinon le test ne compare plus les formats.

- [x] Cinq photos seules écrites (panda et ours en deux habillages, renard en un), identiques au slide 01 correspondant.

### Tâche 6 : gate et verdict

- [x] Gate HALAL sur les 6 sorties : aucune personne, aucun visage, produit fidèle au packshot fournisseur, aucun chiffre non sourcé, citrouilles jamais sculptées.
- [x] Les quatre pages de destination contrôlées ACTIVE **et** servies (`onlineStoreUrl` renseigné le 29/10).
- [x] `creas-meta/tiktok/README.md` écrit.
- [x] Commit.

## Protocole de test, pour quand Raji publie

Trois paires, une par peluche. Même son, même légende, même heure, 24 h entre le carrousel et la photo seule. Ce qui compte : temps de visionnage moyen, enregistrements, clics profil. Pas les likes. Sous 1 000 vues par post, le chiffre ne dit rien.

## Budget

Prévu : neuf images img2img à 0,18 $ et trois vidéos à 0,576 $, soit **3,35 $**, 4,50 $ avec une reprise.

Dépensé avant la panne de crédits : **1,84 $** (4 bases 0,72 $, 2 reprises de l'ours 0,36 $, 1 rush pingouin 0,576 $, 1 scène 0,18 $). Les générations refusées pour crédits insuffisants n'ont rien coûté. Reste à produire : 2 rushes (1,15 $) et 8 scènes (1,44 $), soit **2,59 $** une fois Flora rechargé.

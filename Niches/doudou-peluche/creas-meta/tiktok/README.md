# Lot TikTok Calinuage (29/10) — partiel, bloqué sur les crédits Flora

Premier lot TikTok : vidéos où la peluche marche dans un décor, photos univers titrées, carrousels de 5 slides. Aucune publication n'est faite ici : Raji publie. Plan : `Niches/doudou-peluche/Plan, TikTok univers et peluches qui marchent (2026-10-29).md`.

Tout passe par `creas-meta/tiktok.py`, qui réutilise le pattern de `habillage.py` (calques PNG transparents par `cdp_headless`, composite ffmpeg) et les locks produit de `build-theme/carrousel_peluches.py`.

## Ce qui est fini et publiable

| Fichier | Format | Texte porté | Page de destination |
|---|---|---|---|
| `sorties/tk-pingouin-neige-automne.mp4` | 1080 × 1920, 6,6 s, muet | « Premier hiver, premier câlin. » puis carte de fin | `/products/peluche-pingouin-kawaii-16-cm` |
| `sorties/photo-panda-citrouille-halloween.png` | 1080 × 1920 | « Il a trouvé sa citrouille. » | `/products/peluche-panda-roux-kawaii-16-cm` |
| `sorties/photo-panda-citrouille-automne.png` | 1080 × 1920 | « Il a trouvé son automne. » | idem |
| `sorties/photo-ours-citrouille-halloween.png` | 1080 × 1920 | « Le seul monstre de la maison. » | `/products/peluche-ours-beige-tout-boucle` |
| `sorties/photo-ours-citrouille-automne.png` | 1080 × 1920 | « Les soirées se font douces. » | idem |
| `sorties/photo-renard-automne-automne.png` | 1080 × 1920 | « Le roux de la saison. » | `/products/peluche-renard-kawaii-16-cm` |

Les sorties sont **muettes** : le son tendance se choisit dans l'app TikTok.

## Ce qui manque, et pourquoi

Les crédits Flora se sont épuisés en cours de lot (`BILLING_NOT_ENOUGH_CREDITS`). Ont échoué sans rien coûter :

- les rushes **panda roux** et **renard** (la peluche qui marche dans son décor) ;
- 8 des 9 scènes de carrousel (slides 02, 03, 04 des trois peluches).

Les carrousels incomplets ne sont pas écrits : `tiktok.py --carrousels` écarte tout dossier sous 4 scènes, pour qu'un carrousel bancal ne parte jamais en ligne. Recharger Flora puis relancer les générations manquantes suffit, les bases 9:16 sont déjà là.

## Ruling du 29/10 : qui peut marcher

`ours-boucle` (29 cm) et `highland-25` sont décrits **assis** au catalogue. Leur faire marcher des jambes trahirait le produit, ce que le gate interdit. La marche sur deux pattes ne vaut que pour les peluches debout à jambes : la série `kawaii-16` et les dinosaures. L'ours garde donc son univers citrouille en photo et en carrousel, sans vidéo ; la vache highland sort du lot vidéo.

## Deux habillages, une seule base

Chaque base porte deux textes : `halloween` (à publier les 30 et 31/10) et `automne` (qui vit jusqu'à décembre). Même image, deux sorties, zéro génération en double. Quand les deux titres sont identiques, `tiktok.py` n'écrit qu'un fichier.

## Résolution

Les rushes sortent en 768P (768 × 1344) puis sont recadrés en 1080 × 1920 au montage, comme les six créas Meta du 29/10. Le 1080P natif coûte 1,15 $ par vidéo contre 0,576 $, soit le budget du lot entier pour trois vidéos.

## Coût réel

| Poste | Dépensé |
|---|---|
| 4 bases univers 9:16 | 0,72 $ |
| 2 reprises de l'ours bouclé | 0,36 $ |
| 1 rush pingouin (768P, 6 s) | 0,576 $ |
| 1 scène de carrousel (macro panda) | 0,18 $ |
| **Total** | **1,84 $** |

Les deux reprises de l'ours : la première sortait un poil lisse au lieu des rosettes bouclées du vrai produit, la seconde collait un second ours fantôme dans le haut du cadre.

## Gate HALAL

Les six sorties passent : aucune personne, aucun visage, aucune femme, produit contrôlé contre son packshot fournisseur (`refs/<produit>/produit/*.jpg`), aucun chiffre ni avis inventé, aucune urgence ni rareté fabriquée, aucun prix barré. Citrouilles lisses, jamais sculptées : l'univers est l'automne cosy, pas Halloween gore. Le persona est un parent de jeune enfant.

## Refaire

```
python3 tiktok.py --calques      # titres et cartes de fin, 1080 x 1920
python3 tiktok.py --monter       # rushes -> sorties habillées
python3 tiktok.py --carrousels   # titres sur les scènes + photos seules
python3 tiktok.py --controle     # tout doit être en 1080 x 1920 et durer 5 à 8 s
```

## Protocole de test, quand Raji publie

Trois paires, une par peluche : carrousel contre photo seule, même son, même légende, même heure, 24 h d'écart. La photo seule EST le slide 01 du carrousel, sinon le test compare deux visuels au lieu de deux formats. Ce qui compte : temps de visionnage moyen, enregistrements, clics profil. Pas les likes. Sous 1 000 vues par post, le chiffre ne dit rien.

## Carrousels Halloween racontés (30/10)

Deux carrousels de 5 slides, une légende par slide, carte CTA en 05. Même DA que les photos
citrouille du 29/10 : la base Flora de chaque histoire sert d'image d'ambiance à ses propres
scènes, pour que le lot ChatGPT ne dérive pas vers une autre lumière. Aucune publication ici.

| Dossier | Histoire | Slides | Page de destination |
|---|---|---|---|
| `sorties/histoire-panda-citrouille/` | la peluche sort quand la porte claque, rapporte la plus petite citrouille, rentre avant l'enfant | 01 champ · 02 grosse citrouille · 03 paillasson · 04 l'enfant endormi · 05 CTA | `/products/peluche-panda-roux-kawaii-16-cm` |
| `sorties/histoire-ours-citrouille/` | le seul monstre de la maison veille jusqu'au lit | 01 salon du soir · 02 fenêtre de nuit · 03 couloir · 04 l'enfant endormi · 05 CTA | `/products/peluche-ours-beige-tout-boucle` |

Légendes, dans l'ordre : « Dès que la porte claque, il sort. » / « Il lui faut la plus petite
citrouille du champ. » / « Le plus dur, c'est de rentrer avant lui. » / « Il ne saura jamais. »
puis « Cette nuit, il y a un monstre dans la maison. » / « Il attend que tout le monde dorme. »
/ « Il surveille le couloir. » / « Son poste pour la nuit. »

La carte 05 porte `Calinuage.com`, le packshot du catalogue, le nom du produit, `Livraison
offerte` et le bouton `Je l'adopte`. Le packshot n'est jamais généré.

L'ours reste **assis** sur ses quatre scènes : il est assis au catalogue, le faire tenir debout
trahirait le produit (ruling du 29/10).

### Génération

Flora était à sec (0,079 $ de solde), le lot passe donc par le pilote ChatGPT de
`carrousel_peluches`, comme les statiques Meta. `consigne()` accepte maintenant deux clés de
produit, `decor` et `ratio`, sinon tout sortait en 1:1 dans la chambre bleue par défaut.

```
python3 tiktok.py --scenes      # les 6 scenes manquantes, img2img ChatGPT, reprend ou ca s'arrete
python3 tiktok.py --histoires   # legendes + carte CTA -> sorties/histoire-<cle>/01..05.png
python3 tiktok.py --controle    # tout doit etre en 1080 x 1920
```

### Deux pièges rencontrés

- **Le rendu 9:16 de ChatGPT fait 941 px de large**, pas 1024. Le filtre `naturalWidth >= 1000`
  de `tirer_rendu` le rejetait alors que l'image était chargée : le pilote attendait 40 min un
  compteur qui ne bougeait plus. Le filtre porte désormais sur le plus grand côté.
- **Un brouillon resté dans le composer après un envoi raté** fait repartir le prompt sans ses
  pièces jointes. Deux séries ont été arrêtées par `envoyer_avec_references`, qui compte les
  références du message réellement parti. Vider le composer avant de relancer.

### Gate HALAL

Les 10 slides passent : aucune femme, un seul garçon sur les deux slides 04, produit contrôlé
contre son packshot fournisseur, citrouilles lisses jamais sculptées, aucun chiffre ni avis
inventé, aucune urgence ni rareté fabriquée, aucun prix barré. `Livraison offerte` est l'offre
réelle et permanente du site. Les deux pages de destination sont ACTIVE et servies
(`onlineStoreUrl` relu le 30/10).

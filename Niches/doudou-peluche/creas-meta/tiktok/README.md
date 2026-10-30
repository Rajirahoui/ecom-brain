# Lot TikTok Calinuage — paysages (30/10)

Vidéos où la peluche marche dans un vrai paysage, photos univers titrées, carrousels de 5 slides. Aucune publication n'est faite ici : Raji publie sur @calinuage. Plan : `Niches/doudou-peluche/Plan, TikTok univers et peluches qui marchent (2026-10-29).md`.

Tout passe par `creas-meta/tiktok.py`, qui réutilise le pattern de `habillage.py` (calques PNG transparents par `cdp_headless`, composite ffmpeg) et les locks produit de `build-theme/carrousel_peluches.py`. Les bases viennent de `creas-meta/paysages.py`.

## Le virage du 30/10 : des paysages, plus des gros plans

Raji a écarté les fonds du 29/10 (champ de citrouilles, forêt, neige en gros plan, tous écrasés en bokeh derrière la peluche) et désigné `ca-hiver.png` et `ca-highland.png` comme référence de rendu : **un vrai paysage, vaste, la peluche petite dans le cadre, une lumière d'heure bleue ou dorée, un horizon visible**. L'univers citrouille est abandonné, Halloween n'ayant plus de rampe.

Les deux bases Flora sans texte sont devenues les références d'ambiance du pilote : `visuels/ambiance/cal-paysage-hiver.png` et `cal-paysage-colline.png`. La consigne commune aux trois porte le correctif qui manquait : `no bokeh wall right behind the plush`.

## Ce qui est fini et publiable

| Fichier | Format | Titre porté | Page de destination |
|---|---|---|---|
| `sorties/photo-panda-roux.png` | 1080 × 1920 | Des montagnes. À ses bras. | `/products/peluche-panda-roux-kawaii-16-cm` |
| `sorties/photo-renard.png` | 1080 × 1920 | Des grands bois. À son lit. | `/products/peluche-renard-kawaii-16-cm` |
| `sorties/photo-pingouin.png` | 1080 × 1920 | Du grand froid. À sa couette. | `/products/peluche-pingouin-kawaii-16-cm` |

Un paysage par peluche, suivant l'animal : forêt de montagne brumeuse à l'aube pour le panda roux, lande de bruyère et bouleaux dorés au couchant pour le renard, étendue de neige à l'heure bleue pour le pingouin. Les titres suivent la formule de `ca-highland`, déjà validée : le lieu, puis le lit.

Les sorties sont **muettes** : le son tendance se choisit dans l'app TikTok.

## Ce qui manque

Flora est toujours à sec (`BILLING_NOT_ENOUGH_CREDITS` depuis le 29/10), et c'est le seul moteur image-to-video branché ici. Manquent donc :

- les **trois rushes** de marche, un par paysage ;
- les **scènes 02 et 04** des trois carrousels (la macro fourrure du panda, `bases/tk-panda-roux-03.png`, est conservée : elle ne dépend pas du décor).

Les carrousels incomplets ne sont pas écrits : `tiktok.py --carrousels` écarte tout dossier sous 4 scènes, pour qu'un carrousel bancal ne parte jamais en ligne.

## Ruling du 29/10 : qui peut marcher

`ours-boucle` (29 cm) et `highland-25` sont décrits **assis** au catalogue. Leur faire marcher des jambes trahirait le produit, ce que le gate interdit. La marche sur deux pattes ne vaut que pour les peluches debout à jambes : la série `kawaii-16` et les dinosaures. L'ours bouclé est sorti du lot paysage le 30/10 ; son univers citrouille vit dans `sorties/histoire-ours-citrouille`.

## Résolution

Les bases ChatGPT sortent en 941 × 1672 (9:16), recadrées au centre en 1080 × 1920 par `_cadrer`, jamais étirées. Les rushes, quand Flora remontera, sortent en 768P puis sont recadrés au montage : le 1080P natif coûte 1,15 $ par vidéo contre 0,576 $, soit le budget du lot entier pour trois vidéos.

## Coût

Les trois bases paysage du 30/10 n'ont rien coûté en crédits : pilote ChatGPT, quota images de Raji. Le lot du 29/10 avait dépensé 1,84 $ sur Flora, dont 0,36 $ de reprises sur l'ours bouclé.

Restent à produire, une fois Flora rechargé : 3 rushes (1,73 $) et 6 scènes de carrousel (1,08 $), soit **2,81 $**.

## Gate HALAL

Les trois sorties passent : aucune personne, aucun visage, aucune femme, produit contrôlé contre son packshot fournisseur (`refs/<produit>/produit/*.jpg`), aucun chiffre ni avis inventé, aucune urgence ni rareté fabriquée, aucun prix barré, aucun texte généré par un modèle.

## Refaire

```
python3 paysages.py              # les 3 bases paysage (pilote ChatGPT, un chat par image)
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

## Carrousel « sous la pluie » (30/10)

L'ours beige tout bouclé abandonné une nuit de pluie, qui regarde par la fenêtre un enfant dormir avec sa peluche. Sept slides, quatre ouvertures et deux fins à tester, soit **huit carrousels** depuis le même pool de onze images. Script : `creas-meta/pluie.py`, séparé de `tiktok.py` dont il importe les helpers.

| # | Image | Légende |
|---|---|---|
| 1 | l'ours caché, méconnaissable (4 variantes) | Personne ne l'a cherché. |
| 2 | révélation : il est assis, trempé, sur le trottoir | Lui, il n'a jamais eu de chambre. |
| 3 | la rue vide sous la pluie, lui tout petit au bord | Il connaît le bruit des portes qui se ferment. |
| 4 | la fenêtre éclairée, vue d'en bas, lui de dos | Et puis il y a cette fenêtre. |
| 5 | vu depuis la rue : un enfant dort, sa peluche floue contre lui | Quelqu'un, là-haut, dort bien. |
| 6 | **fin `adopte`** l'enfant le serre, l'ours sec et propre | Cette nuit, ils sont deux à ne plus avoir froid. |
| 6 | **fin `attend`** lui de dos, seul, la fenêtre toujours allumée | Il attend encore. |
| 7 | l'ours sec, chez lui, sur un lit fait au matin, CTA posé sur un voile bas | Peluche ours beige tout bouclé · 29 cm |

Les huit dossiers : `pluie-{carton,sac,feuilles,vitre}-{adopte,attend}`.

### Les appels pris

- **L'ours est trempé mais intact** : aucune déchirure, tache, couture défaite ni œil manquant. On vend du neuf, montrer le produit abîmé serait une description fausse autant qu'un mauvais signal. La pluie fait la tristesse, pas l'usure.
- **Il est toujours assis**, jamais debout, jamais en marche : c'est sa posture au catalogue (ruling du 29/10).
- **Le slide 05 ne montre pas notre ours.** L'enfant dort avec une peluche floue vue de dos : y mettre notre produit viderait l'histoire de son sens.
- **Slides en JPEG qualité 92.** Huit carrousels de sept slides en PNG pesaient 140 Mo dans le dépôt, contre 23 Mo en JPEG. TikTok réencode de toute façon.
- **Les slides 02 à 05 sont générés une fois** et partagés par les huit : onze images au lieu de cinquante-six.
- **La slide 7 est une scène, plus un packshot sur fond crème** (changement du 30/10). L'ours sec et propre au milieu d'un lit fait, plein cadre, le CTA posé sur un voile dégradé en bas : la fin de l'histoire montre la maison qu'il a trouvée, au lieu d'une vignette produit qui casse le récit. Le contrôle de transparence de `tiktok._poser` vise y=1400, en plein dans ce voile bas : `pluie.py` a son propre `_poser_carte` qui teste en haut.
- **Fin `attend` : la fenêtre reste allumée** alors que la consigne demandait qu'elle s'éteigne. Gardé tel quel, la vie qui continue là-haut sert mieux « Il attend encore. » que le noir.
- **Espace insécable dans « 29 cm »** sur la carte CTA, sinon le nom se coupe entre le nombre et l'unité.

### Gate HALAL

Aucune femme, aucun visage d'homme, un seul garçon sur les slides 05 et 06 `adopte`, la peluche déjà aimée reste floue et de dos. Produit contrôlé contre son packshot fournisseur et intact sur toutes les scènes. Aucun texte généré par un modèle, aucun chiffre ni avis inventé, aucune urgence fabriquée. Page de destination ACTIVE et servie le 30/10.

### Coût

Onze scènes sur le quota images ChatGPT de Raji, zéro crédit Flora. Aucune reprise.

### Refaire

```
python3 pluie.py --scenes    # les 11 scènes, reprend où ça s'est arrêté
python3 pluie.py --monter    # les 8 carrousels de 7 slides
```

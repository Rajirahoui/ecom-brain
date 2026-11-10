# Brief Codex — Atelier 27 : 5 décors du carrousel + 4 « Le rendu chez vous », au vrai fil

> Produit Shopify : `atelier-27-abat-jour-metal` (« Suspension LED en métal coloré »).
> Vrai fournisseur : AliExpress `1005005467227694`, aspiré dans `Niches/luminaires/refs/ae-1005005467227694/`.
> Deux livraisons dans ce même chat, le même produit : **5 images de carrousel** puis **4 images de section**.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France). Va jusqu'au bout sans poser de question : toutes les décisions sont dans ce fichier.

## POURQUOI ON REFAIT

Demande de Raji du 2026-09-27 :

1. **Le fil n'est pas le bon.** Les décors en ligne montrent un cordon **noir**. Le vrai produit a un **cordon textile torsadé brun**, comme sur les photos d'origine du fournisseur. « Prends exemple sur les photos d'origine, pour avoir le même fil. »
2. **Des décors de maison, de la vie de tous les jours, pour que le client se projette** — pour les deux livraisons.
3. **5 photos** pour le carrousel, **4 photos** pour « Le rendu chez vous ».

Les décors actuels péchaient aussi par des fenêtres ouvertes sur l'extérieur : interdit.

## CE QU'ON LIVRE

| Livraison | Dossier | Fichiers |
|---|---|---|
| Carrousel | `Niches/luminaires/assets/carrousels/atelier-27-decors-v7/` | `01-<slug>-<coloris>.png` … `05-<slug>-<coloris>.png` |
| « Le rendu chez vous » | `Niches/luminaires/assets/sections/atelier-27-rendu-v1/` | `rendu-01-<slug>.png` … `rendu-04-<slug>.png` |

Toutes les images en **carré 1254 × 1254 px**. Dans **chaque** dossier : `alts.json`, `README.md`, `RECHERCHE-DECORS.md`, `PROMPTS.md`.

## ÉTAPE 1 — LIRE AVANT TOUT

- **Le verrou produit, photos d'origine du fournisseur** : `Niches/luminaires/refs/ae-1005005467227694/variantes/02.jpg` à `08.jpg` (forme, coloris, fil), `description/07.jpg` (rosace), `description/08.jpg` et `description/11.jpg` (**le fil torsadé brun**), `description/09.jpg` et `description/10.jpg` (douille laiton à molette), `galerie/01.jpg` à `03.jpg` (suspensions installées, fil qui descend du plafond).
- Les deux planches en ligne qui ont déjà le bon fil : `Niches/luminaires/assets/carrousels/atelier-27-decors-v5/06-contenu-colis.png` et `08-hauteur-reglable.png`.
- Les teintes exactes des coloris : `Niches/luminaires/assets/coloris/atelier-27/*.png`. **Ne reprends que la couleur de l'abat-jour** : leur cordon noir est faux.
- Le brief précédent, pour ce qui reste vrai : `Niches/luminaires/assets/carrousels/atelier-27-decors-v5/PROMPT-CODEX.md` (sections « LE PRODUIT » et « LE VRAI FOURNISSEUR »).
- `raw/decors-reels/projection/` et `wiki/concepts/decors-reels-generation-images-produit.md` — sources qui marchent en régime projection, et retours des passes Atelier 27.
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 13**.

## LE VERROU PRODUIT

Joindre à **chaque** génération au moins : `variantes/` du coloris montré + `description/11.jpg` (fil et douille) + `description/07.jpg` (rosace). Dès que la première scène est bonne, la joindre aussi aux suivantes **pour la suspension seulement**, jamais pour le décor.

De haut en bas, pour **chaque** exemplaire :

1. **Rosace ronde noire** plaquée au plafond (Ø 10 cm, 2 cm d'épaisseur). Le fil part toujours d'elle : pas de fil qui sort du mur, pas de rail, pas de rosace blanche.
2. **Le fil : cordon textile torsadé BRUN**, deux brins tressés en corde, brun cuivré comme sur `description/08` et `description/11`. **Jamais noir, jamais lisse, jamais en plastique.** C'est la correction demandée : vérifie-la sur chaque exemplaire, en taille réelle.
3. **Longueur de fil : 100 cm au plus.** Sous un plafond de 2,50 m, l'abat-jour ne descend donc pas plus bas qu'environ 1,20 m du sol.
4. **Douille en laiton brossé**, avec sa **petite molette latérale** (l'interrupteur rotatif).
5. **Abat-jour métal** en cloche industrielle évasée, **Ø 26 cm × 20 cm**, bord légèrement relevé, **couronne supérieure ajourée** (fenêtres découpées autour de la douille), intérieur clair. Ce n'est pas la goutte conique à col en bois des variantes `Style B` (`variantes/01`, `09` à `12`) : ce n'est pas notre produit.
6. **Ampoule à filament** apparente par le dessous, allumée, lumière chaude.

### Les six coloris vendus — et aucun autre

`Jaune moutarde` · `Rose` · `Blanc` · `Bleu ciel` · `Vert sauge` · `Noir`

Tout autre coloris (bordeaux, kaki, gris, orange…) fait rejeter l'image, même réussie. **Chaque coloris apparaît au moins une fois** sur l'ensemble des neuf images.

### Nombre et hauteur

- **Deux ou trois exemplaires** par scène, jamais un seul, jamais quatre. Décision de Raji pour ce produit.
- Côte à côte au-dessus d'une table, d'un îlot ou d'un comptoir : **hauteurs volontairement décalées** (précision de Raji du 2026-09-15). Mêmes abat-jour, même taille.
- De part et d'autre d'un lit : **même hauteur des deux côtés**, symétrie de chevet.
- Coloris mélangés autorisés dans une scène, uniquement parmi les six.

## LES DÉCORS — la vie de tous les jours

**Régime PROJECTION.** Des logements français ordinaires, en plus soigné : T2, T3, maison de lotissement ou maison de ville. On doit y voir des **plinthes, interrupteurs, prises, un radiateur**, du mobilier de grande surface sans marque, **un** objet du quotidien laissé en place. Test à écrire pour chaque décor : « une famille française au salaire médian vit-elle ici ? » Si non, le décor saute.

**Refusés, même en photo réelle** : villa d'architecte, penthouse, loft, hôtel, showroom, bistrot, restaurant, maison au bord de l'océan, double hauteur, pièce vide de magazine.

**La pièce est habillée.** Cuisine et coin repas : nappe ou sets, deux ou trois pièces de vaisselle, planche, torchon, corbeille de fruits. Chambre : lit fait, drap tendu, couette qui retombe des deux côtés, 2 à 4 oreillers, plaid en pied de lit, un livre sur le chevet. Bureau : carnet, stylo, tasse, une plante. Un objet oublié fait vrai, cinq font négligé.

**Le produit est le sujet.** Caméra proche des suspensions : l'abat-jour le plus proche occupe **20 à 35 % de la hauteur** de l'image. La rosace et le fil se lisent au moins sur un exemplaire. Le décor entre par fragments : pas de plan de pièce entière.

**Lumière** : fin de journée ou soirée, les suspensions allumées sont la lumière dominante. Aucune autre lampe allumée dans le champ ; retire les suspensions et lampes de la photo de départ.

**Cadres et tableaux** : motifs abstraits, paysages sans personne ou natures mortes. Jamais de personnage, même flou.

### Carrousel — 5 scènes, 5 logements

| # | Scène | Exemplaires, coloris proposés |
|---|---|---|
| `01` | îlot ou péninsule de cuisine ouverte | 3, **trois coloris différents** — cette image montre la palette |
| `02` | table de cuisine d'une maison familiale | 2 |
| `03` | table de salle à manger dans le séjour | 2 ou 3 |
| `04` | comptoir de petite cuisine, avec tabourets | 2 ou 3 |
| `05` | table de séjour ou coin repas d'un T2 | 2 |

### « Le rendu chez vous » — 4 scènes, 4 autres logements

| # | Scène | Exemplaires |
|---|---|---|
| `rendu-01` | chambre : une suspension de chaque côté du lit, en lampes de chevet | 2, même hauteur |
| `rendu-02` | coin repas | 2 ou 3 |
| `rendu-03` | cuisine ouverte, au-dessus du plan de travail ou de la péninsule | 2 ou 3 |
| `rendu-04` | coin bureau dans une pièce de vie | 2 |

Répartis les six coloris sur les neuf images en suivant la palette de chaque pièce ; l'image `01` du carrousel en montre trois.

> [!danger] Jamais d'extérieur — § 13 de la recette
> À coller dans chaque prompt :
> ```text
> Interior only. No window showing the outside, no glazed door, no balcony,
> no terrace, no garden, no street, no landscape, no sky. Any window in frame
> is fully covered — closed curtain, opaque sheer, interior shutter, lowered
> blind or frosted glass — and nothing is visible through it. Daylight may
> enter as an off-frame source only. No exterior reflected in any mirror.
> ```

## ÉTAPE 2 — RECHERCHE DÉCORS

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Cherche **la pièce** : « cuisine T3 îlot », « coin repas maison familiale », « chambre appartement location meublée », « bureau dans le séjour »… en français et en anglais.

Sources, dans cet ordre : **PAP** (`pap.fr`, annonces meublées), **Houzz France** (projets de particuliers), **Airbnb**, Côté Maison « visite privée ». Écarte tout résultat venant d'une fiche produit ou d'un site de luminaires.

Lance d'abord, obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

**Neuf logements différents**, aucun déjà servi dans la niche, ni le même logement vu d'une autre pièce. Écarte en particulier tous les décors des séries `atelier-27-v1`, `atelier-27-decors-v2`, `atelier-27-v3`, `atelier-27-remplacements-v4` et `atelier-27-decors-v5`.

Pour chaque décor retenu, dans le `RECHERCHE-DECORS.md` du dossier concerné : l'URL de l'article, l'URL de la photo réelle, des relevés vérifiables (matériaux, palette, source et heure de la lumière, où les suspensions viennent se poser) et le test du salaire médian. **Sans URL de photo réelle, le décor ne compte pas.**

Télécharge chaque photo retenue dans `raw/decors-reels/projection/`, nommée `atelier-27-v7--<slug>.jpg` pour le carrousel et `atelier-27-rendu-v1--<slug>.jpg` pour la section. On ne l'édite pas, on ne la republie pas.

À la génération, la photo réelle est la **base** : tu occupes la pièce, tu ne l'inventes pas. Fenêtres occultées, luminaires existants retirés, pièce habillée.

## CONTRAINTES NON NÉGOCIABLES

- Fil **torsadé brun** sur chaque exemplaire de chaque image. Rosace noire au plafond. Douille laiton à molette. Abat-jour à couronne ajourée.
- Uniquement les six coloris vendus.
- Aucune personne, **aucune main**, aucun visage, aucune femme, aucune silhouette, y compris dans les cadres.
- Aucun texte, logo, filigrane, prix, avis, chiffre ni cote sur ces neuf images.
- Aucun extérieur visible.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/atelier-27-decors-v7/*.png Niches/luminaires/assets/sections/atelier-27-rendu-v1/*.png
md5 -q Niches/luminaires/assets/carrousels/atelier-27-decors-v7/*.png Niches/luminaires/assets/sections/atelier-27-rendu-v1/*.png | sort | uniq -d
python3 _Scripts/decors_utilises.py luminaires
```

Ouvre chaque image en taille réelle **à côté de `description/11.jpg`** :

- [ ] neuf PNG carrés 1254 × 1254, hashes uniques ; 5 dans le carrousel, 4 dans la section
- [ ] **fil torsadé brun** sur chaque exemplaire — aucun cordon noir ou lisse
- [ ] rosace noire au plafond, douille laiton à molette, couronne ajourée, ampoule à filament allumée
- [ ] 2 ou 3 exemplaires par scène ; hauteurs décalées côte à côte, symétriques au chevet ; fil ≤ 100 cm
- [ ] uniquement les six coloris, chacun présent au moins une fois ; trois coloris sur l'image `01`
- [ ] abat-jour le plus proche à 20–35 % de la hauteur
- [ ] neuf logements distincts du quotidien, aucun déjà servi ; pièces habillées
- [ ] aucun extérieur visible
- [ ] aucune personne, main, texte, logo ; aucun personnage dans les cadres

Une image qui rate un point est régénérée, pas justifiée.

Écris ensuite, dans **chaque** dossier :

- `alts.json` : un texte alternatif par fichier (« Suspensions Atelier 27 vert sauge et rose au-dessus d'une table de cuisine… ») ; jamais le mot « fenêtre » ;
- `README.md` : tableau des fichiers (scène, exemplaires, coloris), verrou appliqué, QC coché ;
- `RECHERCHE-DECORS.md` et `PROMPTS.md` (prompts exacts et corrections).

Puis ajoute à `wiki/concepts/decors-reels-generation-images-produit.md` un « Retour de passe — Atelier 27, décors v7 et rendu v1 (2026-09-27) », avec les lignes `atelier-27-decors-v7` et `atelier-27-rendu-v1` du tableau des passes. Note explicitement si le fil torsadé brun a tenu, et ce qu'il a fallu joindre pour qu'il tienne.

**Ne touche pas à Shopify. Ne modifie aucun autre fichier.**

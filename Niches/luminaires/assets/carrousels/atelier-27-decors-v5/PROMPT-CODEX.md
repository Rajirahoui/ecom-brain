# Brief Codex — Atelier 27 : 5 décors réels + contenu du colis + planche de cotes

> Produit Temu `601100366703821`. Fiche Estrora : « Atelier 27 — Abat-jour en métal Ø 27 cm », handle `atelier-27-abat-jour-metal`, **ACTIVE et publiée**.
> Deux visuels viennent d'être retirés de la fiche le 2026-09-15 : `02-galerie-milanaise-bordeaux-x2` et `05-cabane-atlantique-bleu-blanc-kaki`. Il reste 8 visuels. Ces 7 images neuves viennent en remplacement et en complément.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## OBJECTIF

Produire **7 images carrées 1254 × 1254 px** dans `Niches/luminaires/assets/carrousels/atelier-27-decors-v5/` :

- **5 images lifestyle**, chacune dans un décor réel neuf, jamais servi dans la niche ;
- **1 planche « contenu du colis »** qui montre ce que l'acheteur reçoit ;
- **1 planche de cotes** : longueur du fil et taille de l'abat-jour sur le même visuel.

## ÉTAPE 1 — LIRE AVANT TOUT

- `Niches/luminaires/refs/ae-1005005467227694/` — `fiche.md`, `galerie/`, `variantes/`, `description/` : **le verrou produit, seule source de cotes**
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 8 « Cas Atelier 27 »** et **§ 7** (les quatre verrous d'une série)
- `Niches/luminaires/assets/carrousels/atelier-27-remplacements-v4/RECHERCHE-DECORS.md` — le format de traçabilité à reproduire
- `raw/decors-reels/_index.md` et `raw/decors-reels/` — les photographies déjà en banque
- `wiki/concepts/decors-reels-generation-images-produit.md` — sources qui marchent, décors rejetés et pourquoi
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

## LE PRODUIT — ce qu'il est vraiment

> [!important] Contenu du colis — corrigé par Raji le 2026-09-15
> L'ancienne fiche Temu `601100366703821` annonçait l'abat-jour seul. **Estrora ne se fournit plus là.**
> Le vrai fournisseur et le contenu exact du colis sont détaillés plus bas, section « LE VRAI FOURNISSEUR ».

Géométrie : coupole évasée, bord légèrement relevé. **Diamètre 26 cm, hauteur 20 cm** — voir la table des cotes réelles plus bas. Aucune cote ne s'affiche sur les images lifestyle.

### Les neuf coloris réels — et aucun autre

`Jaune moutarde` · `Gris` · `Rose` · `Kaki` · `Noir intérieur blanc` · `Noir intégral` · `Blanc` · `Bleu ciel` · `Vert sauge`

> [!danger] Le visuel retiré le 2026-09-15 montrait des abat-jour **bordeaux**. Ce coloris n'existe pas au catalogue. **Toute image montrant une couleur hors des neuf est refusée**, même réussie. Vérifier chaque rendu couleur par couleur avant de le garder.

## LES 5 DÉCORS LIFESTYLE

Suspension au-dessus d'un plan : table de repas, îlot, plan de travail, console, coin bureau, montée d'escalier, comptoir.

**Le produit est le sujet.** Caméra près de la suspension, l'abat-jour le plus proche occupe **20 à 35 % de la hauteur de l'image**. Un plan large de pièce entière est refusé. Le décor entre par fragments.

Composition, reprise du § 8 de la recette :

- **deux ou trois exemplaires** par scène, jamais un seul, jamais quatre ;
- on peut **mélanger les coloris** dans une même scène — c'est la démonstration de la palette, elle a été validée par Raji — mais uniquement des coloris de la liste des neuf ;
- même diamètre, même hauteur de suspension, alignement régulier ;
- **aucun texte** sur les images lifestyle. Quand le décor porte déjà l'idée, on supprime le texte au lieu de chercher une meilleure formule ;
- l'ampoule est visible par le dessous : une ampoule à filament apparent est un choix assumé, pas un défaut.

**Régime PROJECTION.** Logement français ordinaire, en plus soigné : T2, T3, maison de lotissement. On doit voir plinthes, interrupteurs, prises, fenêtres standard, mobilier de grande surface sans marque, un objet du quotidien laissé en place. Test à écrire pour chaque décor : « une famille française qui gagne le salaire médian vit-elle ici ? » Si non, le décor saute.

**Refusé même en photo réelle** : villa d'architecte, penthouse, loft, hôtel, showroom, maison au bord de l'océan, couloir de galerie d'art. Les deux images retirées le 2026-09-15 péchaient exactement par là.

**La pièce doit être habillée** : nappe ou set, vaisselle posée, planche, torchon, un bocal, une chaise légèrement décalée.

### Recherche décors

Sources, dans cet ordre : **PAP** (`pap.fr`, annonces meublées), **Houzz France**, **Airbnb**, Côté Maison « visite privée ». Cherche **la pièce**, jamais le produit.

Lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Aucun décor de cette liste ne revient, ni le même logement vu d'un autre angle. Écarte en particulier tous les décors des séries `atelier-27-v1`, `atelier-27-v3` et `atelier-27-remplacements-v4`.

Télécharge chaque photo retenue dans `raw/decors-reels/projection/`, nommée `atelier-27-v5--<slug>.jpg`.

Nommage des rendus : `01-<slug>-<coloris>.png` … `05-<slug>-<coloris>.png`.

## LE VRAI FOURNISSEUR — AliExpress `1005005467227694`

> Corrigé le 2026-09-15. Estrora ne se fournit plus chez Temu. La fiche réelle est
> `https://fr.aliexpress.com/item/1005005467227694.html`, aspirée dans
> **`Niches/luminaires/refs/ae-1005005467227694/`**. Toutes les cotes et toutes les pièces
> viennent désormais de là, et de nulle part ailleurs.

Ce que le colis contient, d'après cette fiche :

| Pièce | Détail sourcé | Référence photo |
|---|---|---|
| **Abat-jour métal** | coupole évasée, bord relevé, intérieur clair | `variantes/02` à `08` |
| **Fil textile tressé brun** | torsadé, **100 cm**, hauteur ajustable | `description/08`, `description/11` |
| **Douille laiton E27** | laiton brossé, **interrupteur à bouton rotatif** sur le côté | `description/09`, `description/10`, `description/11` |
| **Rosace de plafond noire** | fer noir, **Ø 10 cm × 2 cm** | `description/07`, `galerie/04` |
| **Ampoule E27** | LED à filament apparent, incluse au variant commandé | `description/13`, `description/14` |

### Les cotes réelles — elles remplacent toutes les anciennes

| Mesure | Valeur | Source |
|---|---|---|
| Diamètre de l'abat-jour | **26 cm** | `variantes/02` à `08`, planches cotées du fournisseur |
| Hauteur de l'abat-jour | **20 cm** | mêmes planches |
| Longueur du fil | **100 cm**, ajustable | `variantes/02` à `08`, `description/08` |
| Rosace | **Ø 10 cm × 2 cm** | `galerie/04` |

> [!danger] Les anciennes valeurs `Ø 27 cm` et `12,5 cm` venaient de la fiche Temu. **Elles sont fausses pour le produit expédié.** Aucune image ne les affiche plus.

> [!note] Le listing vend deux formes
> Les variantes `Style B-…` sont une **goutte conique de 24 × 29 cm** : ce n'est pas notre produit.
> Notre produit est la **cloche industrielle 26 × 20 cm** — `variantes/02` à `08`.

## L'IMAGE 6 — CONTENU DU COLIS

Les cinq pièces réellement expédiées, posées à plat, rien d'ajouté, rien d'omis.

- **fond studio ivoire ou blanc pur**, lumière neutre, aucune pièce, aucun meuble, aucune ombre lourde ;
- disposition lisible, chaque pièce **nettement séparée** par du vide ;
- **l'abat-jour** au centre, de trois quarts, coloris `Noir intégral` ou `Blanc` — l'intérieur clair doit se voir ;
- **le fil textile tressé brun**, lové en boucles régulières — c'est un cordon **torsadé façon corde**, pas un câble plastique lisse : voir `description/08` et `description/11` ;
- **la douille en laiton brossé** avec son **bouton rotatif** latéral, visible au bout du fil : voir `description/10` et `description/11` ;
- **la rosace de plafond noire**, disque de fer plat : voir `description/07` ;
- **l'ampoule LED à filament**, culot à vis E27, éteinte ;
- **libellés courts en français**, serif à empattements francs, brun d'encre, chaque ligne à environ 7 % de la hauteur de l'image, sous la pièce qu'elle nomme :
  - `Abat-jour` · `Fil tressé 100 cm` · `Douille laiton E27` · `Rosace` · `Ampoule incluse`
- un libellé plus grand en haut : `Tout est dans la boîte`
- rien d'autre : aucun logo, aucune marque, aucun prix, aucune cote, aucune flèche.

Nommage : `06-contenu-colis.png`. **Supprimer l'ancien `06-contenu-colis-e27.png`**, qui annonce « Non inclus » et qui est faux.

## L'IMAGE 7 — PLANCHE DE COTES : FIL ET ABAT-JOUR

Une seule image porte les deux mesures. Demande de Raji du 2026-09-15.

- **fond blanc pur**, lumière studio neutre, aucune pièce ;
- la suspension est montrée **entière et verticale**, exactement comme `variantes/04` du fournisseur : rosace noire en haut, fil tressé brun tendu, douille laiton, abat-jour en bas, coloris `Vert sauge` ou `Noir intégral` ;
- **flèche verticale à double pointe le long du fil**, de la rosace au haut de l'abat-jour, cotée `100 cm` ;
- **flèche horizontale à double pointe sous l'abat-jour**, d'un bord à l'autre, cotée `Ø 26 cm` ;
- **flèche verticale courte sur le côté de l'abat-jour**, cotée `20 cm` ;
- lignes de cote **fines, grises, continues**, pointes nettes ; chiffres en serif brun d'encre, lisibles en vignette mobile ;
- rien d'autre : aucun texte commercial, aucun logo, aucune autre cote.

Nommage : `07-cotes-fil-et-abat-jour.png`.

> [!warning] Trois valeurs, pas une de plus
> `100 cm` · `Ø 26 cm` · `20 cm`. Aucune autre mesure ne s'invente : ni poids, ni hauteur totale, ni cote de rosace sur cette image-ci.

## CONTRAINTES NON NÉGOCIABLES

- Géométrie du produit identique aux photos fournisseur : coupole évasée, bord relevé, trois ouvertures hautes. Aucune ouverture en plus ou en moins.
- Diamètre 26 cm, hauteur 20 cm : l'échelle doit rester crédible au-dessus d'une table.
- Coloris uniquement dans la liste des neuf.
- Aucune personne, aucun visage d'homme, aucune femme, aucune main.
- Aucun texte sur les 5 lifestyle ; du texte seulement sur les images 6 et 7.
- Aucun chiffre, avis, note ou claim inventé.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/atelier-27-decors-v5/*.png
md5 -q Niches/luminaires/assets/carrousels/atelier-27-decors-v5/*.png | sort | uniq -d
```

Checklist, chaque fichier ouvert en taille réelle :

- [ ] sept PNG carrés 1254 × 1254
- [ ] hashes uniques
- [ ] 2 ou 3 exemplaires par scène lifestyle
- [ ] tous les coloris appartiennent aux neuf
- [ ] trois ouvertures hautes visibles, coupole évasée, bord relevé
- [ ] produit gros dans le cadre, décor en fragments
- [ ] indices de vraie vie visibles
- [ ] aucune personne, main, logo, filigrane
- [ ] image 6 : cinq pièces nettement séparées, fil tressé et non lisse, douille laiton à bouton, culot à vis lisible
- [ ] image 7 : exactement trois cotes — `100 cm`, `Ø 26 cm`, `20 cm` — flèches à double pointe, fond blanc pur
- [ ] cinq logements distincts, aucun décor déjà brûlé dans la niche

Écris `README.md`, `RECHERCHE-DECORS.md` et `PROMPTS.md` dans le même dossier, au format de `atelier-27-remplacements-v4/`. Puis enrichis `wiki/concepts/decors-reels-generation-images-produit.md` d'un retour de passe daté.

**Ne touche pas à Shopify.** Le branchement des visuels est fait ailleurs.

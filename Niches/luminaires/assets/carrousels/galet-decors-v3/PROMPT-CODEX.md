# Brief Codex — Galet : 10 décors réels, inspirés de l'implantation Korven

> Produit AliExpress `1005005714841221`. Fiche Estrora : « Applique murale en verre », handle `galet-applique-murale-verre-aluminium`, **ACTIVE et publiée**, cinq finitions.
> Séries existantes : `applique-modulaire-v1/` (10 scènes haut de gamme, 08/09) et `applique-modulaire-decors-v2/` (4 scènes projection, 14/09). **On n'y touche pas.** Ces 10 images viennent en plus.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## OBJECTIF

Produire **10 images lifestyle carrées**, 1254 × 1254 px, dans **10 décors réels neufs**, un par image. Le décor n'est jamais inventé : chaque image part d'une photographie d'un logement réellement construit et réellement photographié. Demande de Raji : *« je veux que les photos, les décors et le produit soient très réels »*.

Sortie : `Niches/luminaires/assets/carrousels/galet-decors-v3/`.

## ÉTAPE 1 — LIRE AVANT TOUT

- `Niches/luminaires/refs/ae-1005005714841221/` — `fiche.json`, `fiche.md`, `galerie/`, `variantes/` : **le verrou produit**
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 9 en entier** (verrou physique de cette applique ronde) + § 7 (les quatre verrous d'une série)
- `Niches/luminaires/assets/carrousels/applique-modulaire-decors-v2/RECHERCHE-DECORS.md` — le format de traçabilité à reproduire
- `raw/decors-reels/_index.md` et `raw/decors-reels/projection/` — les photographies déjà en banque, à regarder avant de chercher du neuf
- `wiki/concepts/decors-reels-generation-images-produit.md` — sources qui marchent, décors rejetés et pourquoi
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

## LE PRODUIT, VERROU ABSOLU — § 9 de la recette

Applique **murale fixe**, jamais plafonnier, jamais spot orientable.

- Platine arrière plaquée contre un mur vertical ; axe de la lampe horizontal et perpendiculaire au mur.
- Face circulaire verticale, parallèle au mur et au plan de l'image, dirigée droit vers l'appareil photo.
- Cercle extérieur, anneau intérieur et disque lumineux **parfaitement centrés et concentriques**.
- Épaisseur du verre identique sur 360° : aucune vue du dessous, aucun croissant plus épais en bas, aucune cavité qui « descend ».
- Aucun pivot, inclinaison, rotation, articulation, bras, tige ni charnière.

**Un cercle seul ne suffit pas.** Rejeter la génération si l'intérieur de l'anneau est décentré vers le bas, si la face est elliptique, si le dessous apparaît, ou si la platine n'est visible qu'au-dessus.

Cotes sourcées : **13,5 cm de diamètre, 8,2 cm de déport mural.** Elles ne s'affichent sur aucune de ces 10 images, mais elles fixent l'échelle : c'est une petite applique, de la taille d'un poing. Une applique qui lit comme un hublot de 40 cm est refusée.

## LES CINQ FINITIONS RÉELLES

Elles viennent des photos fournisseur `refs/ae-1005005714841221/variantes/`, jamais d'un concurrent :

| Finition (nom Estrora) | Description physique |
|---|---|
| **Strié ambre** | verre cannelé ambre chaud, stries verticales serrées, platine assortie |
| **Strié clair** | verre cannelé blanc opalin, stries verticales serrées, platine blanche |
| **Anneau fumé** | verre lisse gris fumé, anneau épais, lentille centrale, platine claire |
| **Anneau clair** | verre lisse blanc opalin, anneau épais, lentille centrale, platine claire |
| **Anneau ambre** | verre lisse ambre, anneau épais, lentille centrale, platine claire |

**Une seule finition par image.** Jamais deux finitions dans la même scène.

## LA RÉPARTITION — figée, ne pas la changer

| Image | Finition | Exemplaires | Pose imposée |
|---|---|---|---|
| `01` | Strié ambre | **3** | ligne horizontale régulière, même hauteur, espacement égal |
| `02` | Strié clair | **2** | symétrie autour d'un point fixe de la pièce |
| `03` | Anneau fumé | **2** | colonne verticale, même axe, espacement égal |
| `04` | Anneau clair | **3** | ligne horizontale régulière |
| `05` | Anneau ambre | **2** | symétrie autour d'un point fixe de la pièce |
| `06` | Strié ambre | **2** | colonne verticale, même axe |
| `07` | Strié clair | **3** | ligne horizontale régulière |
| `08` | Anneau fumé | **3** | grappe régulière en triangle, espacement égal |
| `09` | Anneau clair | **2** | symétrie autour d'un point fixe de la pièce |
| `10` | Anneau ambre | **3** | ligne horizontale régulière |

Les exemplaires d'une scène gardent la même taille, la même finition, la même lumière et la même orientation. **Jamais un seul exemplaire, jamais quatre.**

## L'IMPLANTATION — ce qu'on reprend de Korven, et seulement ça

Le concurrent est **Korven Studio**, modèle EVOA : `https://korvenstudio.com/products/applique-murale-evoa-modulaire-assemblage`. Sa galerie est téléchargée dans `Niches/luminaires/refs/ae-1005005714841221/concurrents/korven-evoa/`.

> [!danger] Ces images sont générées par IA (fichiers `Gemini_Generated_Image_*`). **Interdiction absolue de les utiliser comme base de génération.** Générer d'après elles, c'est empiler de l'IA sur de l'IA : perspectives molles, matières plastiques, lumière sans source. C'est exactement ce que Raji veut éviter en demandant du « très réel ».

On leur emprunte **uniquement la façon de poser le produit**, qui est la vraie idée commerciale de ce luminaire : il se vend en série, jamais à l'unité. Les implantations relevées chez Korven, à redistribuer sur nos 10 décors réels :

- ligne de 3 au-dessus d'un miroir de salle d'eau ;
- paire symétrique de part et d'autre d'un miroir ou d'une fenêtre ;
- paire de chevets, de part et d'autre d'une tête de lit ;
- colonne verticale de 2 ou 3 le long d'un montant de miroir ou d'un angle de mur ;
- grappe de 3 sur un grand pan de mur nu, à côté d'un cadre ;
- paire au-dessus d'un plan de travail de cuisine ;
- ligne de 3 dans un couloir ou une montée d'escalier.

**Une image Korven contient une femme.** Elle ne se reprend jamais, sous aucune forme : gate HALAL, aucune femme, aucun visage d'homme.

## ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche)

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Cherche **la pièce**.

**Régime PROJECTION.** Logement français ordinaire, en plus soigné : T2, T3, maison de lotissement, studio. On doit voir des **plinthes, interrupteurs, prises, un radiateur**, du parquet stratifié ou du carrelage courant, des fenêtres standard avec leur encadrement, du mobilier de grande surface sans marque, un objet du quotidien laissé en place — un seul.

**Refusé même en photo réelle** : villa d'architecte, penthouse, loft, piscine, hôtel, showroom, escalier suspendu, double hauteur, volume vide. Test à écrire pour chaque décor : « une famille française qui gagne le salaire médian vit-elle ici ? » Si non, le décor saute.

**La pièce doit être habillée.** Chambre → lit fait, drap housse tendu, couette retombant des deux côtés, 2 à 4 oreillers, plaid en pied de lit. Salon → coussins, plaid sur l'accoudoir, tapis, une tasse posée. Couloir → tapis de passage, patère avec un manteau. Salle d'eau → serviette pliée, savon, un objet de toilette. Cuisine → planche, torchon, un bocal. Un logement vide fait sale, l'image est refusée.

**Sources**, dans cet ordre : **PAP** (`pap.fr`, annonces meublées — la meilleure source de la série), **Houzz France** (rénovations de particuliers), **Airbnb**, Côté Maison « visite privée ».

**Dix logements distincts.** Deux pièces d'un même logement comptent pour un seul décor et ne sont pas acceptées.

### Lieux interdits

Lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Écarte tout lieu de cette liste : **plus de 100 photos réelles sont déjà brûlées dans la niche**. Aucun décor déjà servi ne revient, ni le même logement vu d'un autre angle, ni le même motif décoratif d'un produit à l'autre.

Interdits supplémentaires propres à Galet :

- **aucune salle de bain à miroir rond** — la série v1 en compte déjà deux ;
- aucun des décors de `applique-modulaire-v1` : salle de bain zellige vert, salon à cheminée en travertin, chambre beige à lit encadré, salon au tableau graphique noir et blanc, salle de bain à plan en travertin, entrée à mur en pierre claire ;
- aucun des décors de `applique-modulaire-decors-v2` : coin repas de La Rochelle, pièce de vie à cadres du Perreux, pièce repas terracotta de Montreuil, mur TV en parement de Chennevières.

Motifs sur-représentés dans la niche, à éviter dans tes choix **et dans tes noms de scènes** : `chambre`, `noyer`, `parisien`, `bureau`, `travertin`, `salon`, `couloir`, `cuisine`, `entrée`.

**Vise dix familles de pièces réellement différentes** : coin repas, séjour, dégagement, montée d'escalier, tête de lit, salle d'eau à miroir rectangulaire, plan de travail, chambre d'enfant, palier, buanderie ou arrière-cuisine. Alterner clair/sombre et petite pièce/grande pièce.

**APRÈS avoir choisi** : télécharge chaque photo réelle dans `raw/decors-reels/projection/`, nommée `galet-v3--<slug>.jpg`. Ces fichiers sont des sources : on ne les édite jamais.

## LE CADRAGE — on doit VOIR le produit

> Demande de Raji, 2026-09-15 : *« je veux qu'on voie bien le produit, comme sur Korven »*. C'est la force de leurs images lifestyle : la caméra est près du mur, l'applique est grande dans le cadre, le verre est lisible. **Un plan large de pièce entière est refusé** — l'applique y devient un point de 20 px et l'image ne vend rien.

À écrire dans chaque prompt lifestyle :

- **Le produit est le sujet, la pièce est le contexte.** On montre un fragment de pièce autour des appliques, pas la pièce entière avec des appliques dedans.
- Caméra à **80 cm à 1,5 m du mur porteur**, hauteur d'œil, axe perpendiculaire au mur. C'est un cadrage serré, presque un plan de détail habité.
- **L'applique la plus proche occupe 25 à 40 % de la hauteur de l'image.** Repère : le cadre couvre environ **40 à 70 cm de mur en largeur**, pas 4 m. Sur une scène à 3 exemplaires en ligne, le cadre suit la ligne et coupe volontiers le mobilier.
- Le décor entre **par fragments** : un angle de miroir, le haut d'une tête de lit, une crédence, un montant de porte, le coin d'un cadre. On ne cherche jamais à faire tenir la pièce entière.
- Mise au point **sur le verre** de l'applique ; le fond peut partir en profondeur de champ courte.
- **Le verre doit rester lisible** : stries verticales comptables sur les finitions striées, anneau et lentille centrale distincts sur les finitions anneau. Une applique allumée qui rend une tache blanche cramée est refusée — baisser l'intensité, garder la matière.
- Les appliques sont **allumées**, halo chaud contenu sur le mur, source de lumière cohérente avec le reste de la scène.
- Les exemplaires plus éloignés restent nets et reconnaissables, même finition, même taille apparente corrigée par la perspective seulement.
- Le mobilier ne masque jamais une applique, même partiellement.

Test avant de garder une image : **en vignette de 200 px, reconnaît-on la finition ?** Si non, recadrer plus serré et régénérer.

## ÉTAPE 3 — GÉNÉRER

Génération **image-to-image**, une génération par décor, dans un seul fil :

1. photos fournisseur `refs/ae-1005005714841221/variantes/` attachées comme **verrou produit** ;
2. la photographie d'intérieur réelle attachée comme **base de décor**.

Tu n'inventes pas la pièce, tu l'occupes. L'architecture, les matières, les proportions, les ouvertures et la direction de la lumière de la photo réelle sont conservées.

Nommage :

```
01-<slug>-strie-ambre-x3.png
02-<slug>-strie-clair-x2.png
03-<slug>-anneau-fume-x2.png
04-<slug>-anneau-clair-x3.png
05-<slug>-anneau-ambre-x2.png
06-<slug>-strie-ambre-x2.png
07-<slug>-strie-clair-x3.png
08-<slug>-anneau-fume-x3.png
09-<slug>-anneau-clair-x2.png
10-<slug>-anneau-ambre-x3.png
```

Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste, grain photographique conservé.

**Le piège connu** : le moteur rejoue la composition de la génération précédente quand deux demandes se ressemblent. Quand ça arrive, ne pas reformuler — dire explicitement « celle-ci a repris la composition précédente, refais complètement différemment », puis redécrire la scène. Et le téléchargement peut rapporter l'image de la demande d'avant : ouvrir chaque fichier avant de conclure.

## ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES

- Le verrou physique du § 9 rappelé dans **chaque** prompt.
- Une seule finition par image, le nombre d'exemplaires du tableau, jamais un autre.
- Aucun texte, chiffre, cote, logo, marque, filigrane ni élément de marque concurrente.
- Gate HALAL : aucune personne, aucun visage d'homme, aucune femme, aucune main.
- Une source de lumière visible et cohérente dans chaque scène.
- Aucune donnée commerciale inventée.

## ÉTAPE 5 — QC PUIS LIVRAISON

Contrôle avant de conclure :

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/galet-decors-v3/*.png
md5 -q Niches/luminaires/assets/carrousels/galet-decors-v3/*.png | sort | uniq -d
```

Checklist, chaque fichier ouvert en taille réelle :

- [ ] dix PNG carrés 1254 × 1254
- [ ] hashes uniques, aucun doublon
- [ ] compte d'exemplaires conforme au tableau, image par image
- [ ] une seule finition par scène
- [ ] faces circulaires frontales et concentriques, aucun dessous, aucun pivot
- [ ] échelle crédible : applique de 13,5 cm, pas un hublot
- [ ] indices de vraie vie visibles : plinthes, prises, interrupteurs, radiateur, mobilier courant
- [ ] pièce habillée, un objet du quotidien
- [ ] aucune personne, main, texte, logo, filigrane
- [ ] dix logements distincts, aucun décor déjà brûlé dans la niche

Écris dans le même dossier :

- `README.md` — sommaire des dix fichiers, statut, QC coché, traçabilité ;
- `RECHERCHE-DECORS.md` — au format de `applique-modulaire-decors-v2/RECHERCHE-DECORS.md` : pour chaque décor, l'URL de l'annonce, l'URL de la photo, le fichier conservé dans `raw/decors-reels/projection/`, le relevé concret, l'habillage, l'implantation, le test du salaire médian, plus une section « Décors écartés pendant la passe » ;
- `PROMPTS.md` — le prompt exact de chaque génération, reproductible.

Enfin, enrichis `wiki/concepts/decors-reels-generation-images-produit.md` avec un retour de passe daté : sources qui ont donné, sources qui ont déçu, décors rejetés et pourquoi. La base doit progresser à chaque passe.

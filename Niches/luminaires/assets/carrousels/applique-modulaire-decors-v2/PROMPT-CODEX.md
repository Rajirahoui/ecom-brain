# Brief Codex — Galet : 4 décors en plus

> Produit AliExpress `1005005714841221`. Fiche Estrora : « Applique murale en verre », handle `galet-applique-murale-verre-aluminium`, **ACTIVE et publiée**.
> Série existante : `Niches/luminaires/assets/carrousels/applique-modulaire-v1/` — 10 scènes, 1 planche de cotes, 5 packshots. **On n'y touche pas.** Ces 4 images viennent en plus.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **4 images lifestyle carrées**, 1254 × 1254 px, dans quatre décors neufs.

## ÉTAPE 1 — LIRE AVANT TOUT

- `Niches/luminaires/refs/ae-1005005714841221/` — `fiche.json`, `fiche.md`, photos fournisseur : **le verrou produit**
- `Niches/luminaires/assets/carrousels/applique-modulaire-v1/PROMPTS.md` — la série existante, son verrou et son traitement
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 9 en entier**, il porte le verrou physique de cette applique ronde
- `raw/decors-reels/projection/` — photographies réelles déjà qualifiées, à regarder avant de chercher du neuf
- `wiki/concepts/decors-reels-generation-images-produit.md` — sources qui marchent, décors rejetés et pourquoi
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

## LE PRODUIT, VERROU ABSOLU — § 9 de la recette

Applique **murale fixe**, jamais plafonnier ni spot orientable.

- Platine arrière plaquée contre un mur vertical ; axe de la lampe horizontal et perpendiculaire au mur.
- Face circulaire verticale, parallèle au mur et au plan de l'image, dirigée droit vers l'appareil photo.
- Cercle extérieur, anneau intérieur et disque lumineux **parfaitement centrés et concentriques**.
- Épaisseur du verre identique sur 360° : aucune vue du dessous, aucun croissant plus épais en bas, aucune cavité qui « descend ».
- Aucun pivot, inclinaison, rotation, articulation, bras, tige ni charnière.

**Un cercle seul ne suffit pas.** Une applique ronde peut sembler correcte tout en lisant visuellement comme un spot orienté vers le bas. Rejeter la slide si l'intérieur de l'anneau est décentré vers le bas, si la face est elliptique, si le dessous apparaît, ou si la platine n'est visible qu'au-dessus.

Cotes sourcées : **13,5 cm de diamètre, 8,2 cm de déport mural.** Aucune ne s'affiche sur ces 4 images.

## LES QUATRE DÉCORS — décisions de Raji du 2026-09-14

**Une finition différente par décor, jamais deux finitions dans la même image.**

| Image | Finition | Exemplaires | Pose |
|---|---|---|---|
| `01` | **Strié ambre** | **3** | ligne horizontale régulière, même hauteur, espacement égal |
| `02` | **Strié clair** | **2** | symétrie autour d'un point fixe de la pièce |
| `03` | **Anneau fumé** | **2** | symétrie autour d'un point fixe de la pièce |
| `04` | **Anneau clair** | **3** | ligne horizontale régulière, même hauteur, espacement égal |

Les exemplaires d'une scène gardent la même taille, la même finition, la même lumière et la même orientation. **Jamais un seul exemplaire, jamais quatre.** La cinquième finition, Anneau ambre, ne sert pas ici : elle porte déjà la couverture de la série existante.

## ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche)

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA.

Cherche la PIÈCE. Cette applique se pose à hauteur d'épaule, en série : **au-dessus d'un miroir, le long d'un couloir, de part et d'autre d'un lit, sur un mur de séjour, dans une montée d'escalier, au-dessus d'un plan de travail.**

**Régime PROJECTION — décision de Raji du 2026-09-14.** Logement français ordinaire, en plus soigné : T2 ou T3, maison de lotissement, studio. On doit voir des **plinthes, interrupteurs, prises, un radiateur**, du parquet stratifié ou du carrelage courant, des fenêtres standard avec leur encadrement, du mobilier de grande surface sans marque, un objet du quotidien laissé en place — un seul.

**Refusé même en photo réelle** : villa d'architecte, penthouse, loft, piscine, hôtel, showroom, escalier suspendu, double hauteur, volume vide. Test à écrire pour chaque décor : « une famille française qui gagne le salaire médian vit-elle ici ? » Si non, le décor saute.

> Ces 4 images tranchent volontairement avec les 10 existantes, qui datent du 08/09 et sont haut de gamme — powder room, galerie en pierre claire, cheminée en travertin. C'est assumé : la règle du 13/09 impose le logement ordinaire sur les carrousels produit. Ne cherche pas à imiter le niveau des anciennes.

**La pièce doit être habillée.** Chambre → lit fait, drap housse tendu, couette retombant des deux côtés, 2 à 4 oreillers, plaid en pied de lit. Salon → coussins, plaid sur l'accoudoir, tapis, une tasse posée. Couloir → tapis de passage, patère avec un manteau. Salle de bain → serviette pliée, savon, un objet de toilette. Un logement vide fait sale, l'image est refusée.

**Sources**, dans cet ordre pour le régime projection : **PAP** (annonces meublées, la meilleure source de la série), **Houzz France** (rénovations de particuliers), **Airbnb**, comptes de rénovation d'appartement, Côté Maison « visite privée ».

### Lieux interdits — la série existante de Galet

Aucun de ces décors ne revient, ni le même logement vu d'un autre angle, ni le même motif décoratif :

- salle de bain aux zelliges verts, miroir rond
- salon à cheminée en travertin
- chambre beige, lit encadré
- salon au tableau graphique noir et blanc
- salle de bain à plan en travertin, miroir rond
- entrée à mur en pierre claire

Et lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Écarte tout lieu de cette liste : **89 photos réelles sont déjà brûlées dans la niche**. Motifs sur-représentés à éviter dans tes choix et tes noms de scènes : **chambre**, **noyer**, **parisien**, **bureau**, **travertin**, **salon**, **couloir**, **cuisine**.

**Aucune salle de bain à miroir rond** : la série en compte déjà deux.

**APRÈS avoir choisi** : télécharge chaque photo réelle dans `raw/decors-reels/projection/`, nommée `galet--<slug>.jpg`.

## ÉTAPE 3 — GÉNÉRER

Sortie dans `Niches/luminaires/assets/carrousels/applique-modulaire-decors-v2/` :

- `01-<slug>-strie-ambre-x3.png`
- `02-<slug>-strie-clair-x2.png`
- `03-<slug>-anneau-fume-x2.png`
- `04-<slug>-anneau-clair-x3.png`

Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image : photos fournisseur attachées comme verrou produit, photo d'intérieur réelle attachée comme base de décor. Tu n'inventes pas la pièce, tu l'occupes.

## ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES

- Le verrou physique du § 9 rappelé dans **chaque** prompt.
- Une seule finition par image, le nombre d'exemplaires du tableau, jamais un autre.
- Aucune personne, aucune main, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, réduction, compte à rebours.
- Aucune valeur chiffrée affichée.
- Lumière avec source visible et cohérente. Une pièce éclairée sans source est la signature d'un décor inventé : on régénère en réattachant la photo d'intérieur.

## ÉTAPE 5 — LIVRER

- `RECHERCHE-DECORS.md` : par décor, URL de l'article, URL de la photo réelle, relevé concret (matériaux, palette, type et source de lumière, heure), habillage ajouté, implantation des appliques, et la réponse au test du salaire médian.
- `PROMPTS.md` : les 4 prompts exacts, sur le modèle de celui de `applique-modulaire-v1`.
- `README.md` : sommaire, statut, QC passé.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md` : sources nouvelles utiles, sources décevantes, décors rejetés avec motif, ligne du produit.

## CONTRÔLE FINAL

4 PNG carrés, hashes uniques (`md5 -q *.png | sort | uniq -d` ne rend rien), ouverture de chacun en grand. Vérifier la concentricité de l'anneau, l'absence de dessous apparent, le compte d'exemplaires par image, l'unicité de la finition dans chaque scène, et la présence des indices de vraie vie — plinthes, prises, interrupteurs.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.

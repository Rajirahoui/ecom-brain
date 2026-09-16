# Brief Codex — Trait : six salles de bain de luxe, mais vraies

> Produit AliExpress `1005005775349612`, aspiré dans `Niches/luminaires/refs/ae-1005005775349612/`.
> Fiche Estrora : « Trait — Applique de miroir salle de bain, noir mat », handle `trait-applique-miroir-salle-de-bain-noir`, **ACTIVE**.
> Séries existantes : `applique-miroir-noire-v1/` (carrousel) et `applique-miroir-noire-v2/` (section « Le rendu, chez vous »). On n'y touche pas, elles seront remplacées ailleurs.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## POURQUOI ON REFAIT

Verdict de Raji du 2026-09-16 : **« refais-moi des décors de luxe, mais des réels, parce que là on dirait pas que c'est des vrais »**.

Le défaut des séries v1 et v2 : les décors ont été **inventés** à partir d'un nom d'ambiance — « palace Art déco », « spa minéral », « penthouse brutaliste ». Le moteur produit alors une salle de bain de rendu 3D : matières trop lisses, joints parfaits, éclairage sans source, aucun objet réel. Ça sent le catalogue.

**La règle qu'on applique cette fois** : le décor n'est jamais inventé, il est repris d'une **photographie d'une salle de bain réellement construite et réellement photographiée**. La génération y pose l'applique, elle n'invente pas la pièce. C'est écrit dans `wiki/concepts/decors-reels-generation-images-produit.md` et ça n'a pas été suivi.

Ce qui fait « vrai » dans une photo de salle de bain haut de gamme, et qu'il faut retrouver : des joints visibles, une veine de pierre qui ne se répète pas, un reflet réel dans le miroir, une serviette qui a servi, un flacon de marque illisible, une trace d'eau sur la vasque, une prise ou un interrupteur, un chauffage. Une pièce trop propre est fausse.

## OBJECTIF

Produire **6 images carrées 1254 × 1254 px** dans `Niches/luminaires/assets/carrousels/applique-miroir-noire-v3/` :

| Fichier | Destination |
|---|---|
| `carrousel-01-<slug>.png` | carrousel produit, remplace le penthouse retiré |
| `carrousel-02-<slug>.png` | carrousel produit, décor de plus |
| `rendu-01-<slug>.png` | section « Le rendu, chez vous » |
| `rendu-02-<slug>.png` | section « Le rendu, chez vous » |
| `rendu-03-<slug>.png` | section « Le rendu, chez vous » |
| `rendu-04-<slug>.png` | section « Le rendu, chez vous » |

Six salles de bain **différentes**, six photographies de base différentes.

## LE PRODUIT — verrou du § 10 de la recette

Référence à joindre à chaque génération : une vue d'ensemble fournisseur pour la silhouette, plus une macro pour l'assemblage (`refs/ae-1005005775349612/`).

À répéter dans **chaque** prompt :

- **barre horizontale droite, ultra-fine**, parfaitement rectiligne ;
- **diffuseur blanc continu** sur toute la longueur, sans interruption ni segment ;
- **petit bras central projeté** qui relie la barre au mur, court ;
- **base murale rectangulaire** noire, discrète ;
- **noir mat intégral**, aucun laiton, aucun chrome, aucun bois ;
- **le câble reste invisible** ;
- **une seule applique par image**, montée **au-dessus du miroir**, horizontale, parallèle au bord haut du miroir et centrée dessus.

Longueurs au catalogue : 40, 60, 80 et 100 cm. Aucune cote ne s'affiche sur ces six images ; l'échelle se lit sur le miroir et la vasque.

## LE VERROU D'USAGE — § 10

Ce produit est **réservé à la salle de bain**. La variété vient des univers décoratifs, jamais d'un changement de pièce.

- Nommer la pièce dans la première phrase du prompt et poser **deux ancrages lisibles** : miroir + vasque, ou miroir + robinetterie.
- Une scène qui pourrait se lire comme une entrée, un couloir ou une chambre est rejetée, même si l'applique y semble plausible.
- Alterner clair et sombre, minéral et boisé, contemporain et patrimonial.

## LE CADRAGE — on doit voir le produit

- Caméra **à 1,2 à 2 m du miroir**, hauteur d'œil.
- **L'applique occupe 20 à 35 % de la largeur de l'image.** Un plan large de salle de bain entière est refusé.
- Le décor entre **par fragments** : le haut du miroir, un bout de vasque, un pan de mur, un angle de meuble.
- Mise au point sur le diffuseur et le bras ; le fond peut partir en profondeur de champ courte.
- **L'applique est allumée**, ligne lumineuse nette, jamais cramée en une barre blanche sans matière.

> [!danger] Jamais d'extérieur — § 13 de la recette
> Aucune fenêtre ouverte sur un dehors, aucune baie vitrée, aucune vue de ville, aucun ciel, aucun jardin. **Et aucun extérieur reflété dans le miroir** : c'est le piège propre à ce produit, le miroir renvoie ce qui est en face. Une fenêtre dans le champ est occultée — voilage opaque, volet intérieur, store baissé, verre dépoli — et rien ne se distingue derrière.
>
> L'image retirée de la fiche le 2026-09-16 était exactement ça : un penthouse avec la ville à l'heure bleue derrière la vasque.

## RECHERCHE DÉCORS

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Cherche **la salle de bain**.

Régime **vitrine** : matières nobles, volumes travaillés, lumière de photographe. Mais **photographie d'un lieu habité**, jamais un rendu d'architecte ni une image de catalogue de mobilier.

Sources, dans cet ordre : **AD Magazine France** (`admagazine.fr`), **Houzz France** (rénovations de particuliers, très bon pour les salles de bain), **ArchDaily**, **Ideat**. Les rénovations Houzz donnent des salles de bain réelles avec des joints, des prises et des serviettes.

Lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Aucun décor déjà brûlé ne revient, ni le même logement vu d'un autre angle. **Interdits en plus** : les neuf décors de `applique-miroir-noire-v1` (Paris, spa travertin, penthouse, Art déco, japandi, villa méditerranéenne, Paris sombre, quartzite verte) et les cinq de `applique-miroir-noire-v2` (boutique-hôtel, spa quartzite, palace Art déco, ryokan japandi, penthouse brutaliste).

Télécharge chaque photo retenue dans `raw/decors-reels/vitrine/`, nommée `trait-v3--<slug>.jpg`. Ce sont des sources, on ne les édite jamais.

## CONTRAINTES NON NÉGOCIABLES

- Une seule applique par image, silhouette du § 10 respectée à l'identique sur les six.
- Salle de bain uniquement, deux ancrages lisibles.
- **Aucun extérieur, y compris en reflet.**
- Aucune personne, aucune main, aucun visage, aucune femme.
- Aucun texte, logo, marque lisible, filigrane, cote, prix.
- Aucun chiffre ni claim inventé.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/applique-miroir-noire-v3/*.png
md5 -q Niches/luminaires/assets/carrousels/applique-miroir-noire-v3/*.png | sort | uniq -d
python3 _Scripts/decors_utilises.py luminaires
```

Ouvre chaque fichier en taille réelle :

- [ ] six PNG carrés 1254 × 1254, hashes uniques
- [ ] barre droite ultra-fine, diffuseur continu, bras central court, platine rectangulaire, noir mat
- [ ] une seule applique, au-dessus du miroir, horizontale et centrée
- [ ] applique à 20-35 % de la largeur, décor en fragments
- [ ] allumée, diffuseur lisible, jamais cramé
- [ ] six salles de bain distinctes, aucune déjà brûlée
- [ ] **aucun extérieur, ni direct ni en reflet dans le miroir**
- [ ] indices de réel : joints, veine de pierre non répétée, serviette, flacon, prise, trace d'eau
- [ ] aucune personne, main, texte, logo

Écris `README.md`, `RECHERCHE-DECORS.md` et `PROMPTS.md` dans le dossier, puis enrichis `wiki/concepts/decors-reels-generation-images-produit.md` d'un retour de passe daté : note pourquoi les séries v1 et v2 lisaient comme du rendu 3D, c'est la leçon de cette passe.

**Ne touche pas à Shopify.** Le branchement des visuels et du métachamp `custom.photos_design` est fait ailleurs.

# Brief Codex — Atelier 27 : remplacer les 4 scènes à un seul abat-jour

> Produit Temu `601100366703821`. Fiche Estrora : « Atelier 27 — Abat-jour en métal Ø 27 cm », **ACTIVE et publiée**.
> Série en ligne : `Niches/luminaires/assets/carrousels/atelier-27-v3/`.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

## LE PROBLÈME À CORRIGER

Quatre scènes de la galerie ne montrent **qu'un seul abat-jour**. Raji veut qu'elles en montrent **deux ou trois**. Ces quatre-là sortent, quatre nouvelles les remplacent :

| Sort de la galerie | Ce qu'elle montrait |
|---|---|
| `03-seventies-inox-rose.png` | 1 abat-jour rose, salle à manger miroitée |
| `04-maison-campagne-kaki.png` | 1 abat-jour, ferme provençale |
| `06-chalet-retro-noir.png` | 1 abat-jour noir, chalet alpin |
| `08-neo-folklore-noir-blanc.png` | 1 abat-jour, couloir terracotta à tomettes |

**Les six autres ne bougent pas** : la cover sur blanc, les trois scènes à trois abat-jour (`02` bauhaus, `05` cabane atlantique, `07` bistrot fifties), la planche des neuf coloris et la planche de cotes. La cover et la planche de cotes montrent **un seul** exemplaire, c'est normal, ce sont des packshots.

## ÉTAPE 1 — LIRE AVANT TOUT

- `Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md` — le verrou produit et le traitement photographique de la série à égaler
- `Niches/luminaires/assets/carrousels/atelier-27-v3/RECHERCHE-DECORS.md` — les décors déjà publiés
- `Niches/luminaires/refs/temu-601100366703821/` — photos fournisseur, verrou produit
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 8, cas Atelier 27**
- `wiki/concepts/decors-reels-generation-images-produit.md`
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

## LE PRODUIT, VERROU ABSOLU

Abat-jour industriel en métal, **Ø 27 cm**, forme de cloche évasée à jupe plate, couronne ajourée au sommet, **intérieur crème**, douille et galerie en **laiton**, cordon torsadé noir. Ampoule E27 visible, à filament. Géométrie et proportions identiques aux photos fournisseur et aux six scènes conservées.

Aucune valeur chiffrée affichée sur ces quatre images.

## LES QUATRE REMPLAÇANTES — décisions de Raji du 2026-09-14

**Régime : CONTINUITÉ HAUT DE GAMME.** Même niveau que les six scènes conservées — intérieurs soignés, matières franches, lumière travaillée. Ce n'est **pas** le régime projection utilisé sur Galet et Épingle 55 : ici on reste homogène avec la série existante, puisqu'on ne refait que 4 images sur 10.

**Lieux neufs où deux ou trois suspensions tiennent debout.** Un abat-jour au-dessus d'une table ronde, c'est un seul — une table ronde à trois suspensions ne se fait pas. Deux ou trois ne sont crédibles qu'en enfilade : table longue, couloir, cage d'escalier, plan de travail long, verrière.

| Image | Exemplaires | Coloris | Type de lieu à chercher |
|---|---|---|---|
| `01` | **3** | gris, bordeaux, kaki | grande table longue de salle à manger, alignés dans l'axe |
| `02` | **2** | bordeaux, les deux identiques | couloir ou galerie en enfilade, espacement régulier |
| `03` | **3** | blanc, gris, noir | cage d'escalier ou double volume d'entrée, hauteurs échelonnées |
| `04` | **2** | kaki, les deux identiques | atelier, verrière ou long plan de travail de bureau |

Le § 8 valide le mélange de coloris pour ce produit : « montrer la palette dans un usage crédible », le contraste des coloris devient la démonstration. Les paires monochromes des images `02` et `04` équilibrent les deux scènes mélangées.

**Bordeaux n'a jamais servi** dans aucune scène d'Atelier 27, gris et kaki n'ont servi qu'une fois. C'est pour ça qu'ils sont ici.

### Lieux interdits — tout ce qu'Atelier 27 a déjà publié

Ni ces lieux, ni le même logement vu d'un autre angle, ni le même motif :

chambre rose · salon japandi · cuisine à trois coloris · villa méditerranéenne · penthouse brutaliste · Paris sombre · bauhaus parisien compact · seventies inox et miroirs · maison de campagne francilienne · cabane atlantique bretonne · chalet rétro alpin · cuisine-bistrot fifties · néo-folklore 2026 · salon organique vert · cuisine minérale · chambre quiet luxury · salle à manger parisienne blanche.

**Aucun îlot de cuisine, aucun comptoir de bistrot** : la galerie en compte déjà trois, ce serait la quatrième fois. **Aucune chambre** : déjà deux.

Lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

et écarte tout lieu de la liste — **98 photos réelles sont déjà brûlées dans la niche**. Motifs sur-représentés à éviter : chambre, noyer, parisien, bureau, travertin, salon, couloir, cuisine.

## ÉTAPE 2 — GÉNÉRER

Sortie dans `Niches/luminaires/assets/carrousels/atelier-27-remplacements-v4/` :

- `01-<slug>-gris-bordeaux-kaki-x3.png`
- `02-<slug>-bordeaux-x2.png`
- `03-<slug>-blanc-gris-noir-x3.png`
- `04-<slug>-kaki-x2.png`

Format carré 1:1, 1254 × 1254 px. Génération en image-to-image, photos fournisseur attachées comme verrou produit, et la scène `02-bauhaus-parisien-jaune-gris-bleu.png` de la série v3 attachée comme **verrou de gamme photographique** — c'est elle qui donne le niveau de lumière, la colorimétrie et le traitement à égaler.

Les exemplaires d'une scène gardent la même taille, la même hauteur de suspension, le même cordon et la même lumière. Espacement régulier, alignement franc.

## ÉTAPE 3 — CONTRAINTES NON NÉGOCIABLES

- Deux ou trois abat-jour par image. **Jamais un seul, jamais quatre.**
- Géométrie du produit jamais redessinée : Ø 27 cm, cloche évasée, couronne ajourée, intérieur crème, laiton.
- Aucune personne, aucune main, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, réduction, compte à rebours.
- Aucune valeur chiffrée affichée.
- Lumière avec source visible et cohérente.

## ÉTAPE 4 — LIVRER

- `RECHERCHE-DECORS.md` : par scène, URL de l'article, URL de la photo réelle, relevé concret des matériaux, palette, type et source de lumière, heure, implantation des suspensions et pourquoi deux ou trois y sont crédibles.
- `PROMPTS.md` : les 4 prompts exacts.
- `README.md` : sommaire, correspondance avec les 4 fichiers qu'elles remplacent dans `atelier-27-v3`, statut, QC.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md`.

## CONTRÔLE FINAL

4 PNG carrés, hashes uniques, ouverture de chacun en grand. Vérifier le compte d'exemplaires, les coloris exacts du tableau, l'alignement, et que le lieu n'est ni un îlot de cuisine, ni un comptoir, ni une chambre, ni une table ronde.

Ne touche pas au dossier `atelier-27-v3`. Ne branche rien sur Shopify. Tout reste en brouillon.

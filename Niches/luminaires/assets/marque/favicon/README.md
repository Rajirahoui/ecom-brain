# Favicons — Estrora

## Statut

**Produits et contrôlés le 2026-10-19. Variante `B-creme` choisie par Raji et en ligne le même jour.**

Mise en ligne : `estrora-favicon-B-creme-512.png` téléversé dans les Fichiers Shopify (`MediaImage/72543098569034`), puis `"favicon": "shopify://shop_images/estrora-favicon-B-creme-512.png"` ajouté à `current` dans `config/settings_data.json` du thème publié `207213265226`. Dans `layout/theme.liquid`, le lien `rel="icon"` sert désormais l'image en `96 × 96` au lieu de `32 × 32` : Google recommande plus de 48 px. Rendu vérifié en ligne : la page d'accueil déclare `estrora-favicon-B-creme-512.png` en 96 px. Retour arrière : retirer la clé `favicon` et remettre `width: 32, height: 32`.

Trois variantes opaques sont livrées en `512 × 512`, `48 × 48`, `32 × 32` et `16 × 16 px`. Le fichier `512` de la variante retenue est celui destiné à Shopify.

| Variante | Fond | Lettre |
|---|---|---|
| `A-brun` | `#241F19` | `#FAF6EF` |
| `B-creme` | `#E9E3D8` | `#241F19` |
| `C-laiton` | `#8A6220` | `#FAF6EF` |

La planche `planche-favicons.png` présente les trois carrés de 512 px, puis les recadrages circulaires natifs de 48 et 32 px sur blanc `#FFFFFF` et gris foncé `#202124`. Les petits rendus y sont agrandis exactement 4× au plus proche voisin.

## Méthode

- source unique : la lettre capitale `E` de **Marcellus Regular** ;
- police canonique : `../Marcellus-Regular.ttf` ;
- graisse Regular, sans faux gras, ombre, contour, dégradé ni symbole ajouté ;
- boîte alpha réellement rendue, recadrée puis centrée sur les deux axes ;
- hauteur d’encre cible : environ `58 %` du carré avant rééchantillonnage ;
- rendu à 4×, réduction du masque alpha en Lanczos, puis application des deux couleurs exactes sur un PNG RGB opaque ;
- chaque taille est rendue indépendamment pour préserver sa lisibilité native.

## Reproduction

Depuis la racine du vault :

```bash
python3 Niches/luminaires/assets/marque/render_estrora_favicon.py
```

Le script nécessite Pillow. Il régénère les 12 favicons et la planche, puis vérifie les dimensions, le mode RGB opaque et que l’encre reste entièrement dans le cercle inscrit.

## QC final

- [x] 3 variantes × 4 tailles, dimensions confirmées avec `sips` ;
- [x] 12 favicons en PNG RGB opaque, sans canal alpha ;
- [x] lettre entière dans le cercle inscrit à toutes les tailles ;
- [x] planche RGB `1792 × 1126 px`, avec fonds blanc et gris foncé ;
- [x] inspection visuelle à la taille native : `E` lisible jusqu’à 16 px, sans halo de rééchantillonnage ;
- [x] identité de police confirmée par Pillow : `Marcellus / Regular` ;
- [x] régénération déterministe confirmée par comparaison SHA-256 ;
- [x] aucune écriture Shopify effectuée.

## Empreintes SHA-256

Sources :

```text
1cf0cd10b17d35e852729962cc1ffaffed94514895972458345e2df34abb2f81  Marcellus-Regular.ttf
96f85c3f49b9e19f78e6ebb73c2b3f85f20700281806f3cc8634c310a0b975c1  render_estrora_favicon.py
```

Sorties :

```text
e85122b2cb63a8f541324190f1b81f180cdb768392369d8b1c764491ff0447b9  estrora-favicon-A-brun-16.png
746688578f9eadd4739165d72233e296d4a72c670044425351761e59a4da77fc  estrora-favicon-A-brun-32.png
0e490f9a0473adb4fd8a8528bb76b1b2ad4191c7edbc06e5b676b0d78ece06cf  estrora-favicon-A-brun-48.png
e0408ec62cd4215bdd01a50b233ba467a963250be00c06d95518df9d12a63260  estrora-favicon-A-brun-512.png
f65ff9a78c0deece75fd80e15988b5554a29f13ada0a17298f083c62d8b01cef  estrora-favicon-B-creme-16.png
c3bcab903bd3b460497080331ca94d643ac3e5670fefe3dc26e0c841269293c8  estrora-favicon-B-creme-32.png
0f47043928bc4ad2fc62da6bceb60193c5ebf8b5cf92a45e84b96323868e33eb  estrora-favicon-B-creme-48.png
8a2d21eea9b1373285a45e56976af5a1f1bd6008ce9bec43554b48d17d71c9d0  estrora-favicon-B-creme-512.png
04afe04f0349b41d70647852e410f5f3772a6a00e682e021726d547433c8b6fb  estrora-favicon-C-laiton-16.png
cd4670faacbc7151588a83b33f52bb373617e9fad684a5f204dd7fbb76670962  estrora-favicon-C-laiton-32.png
f89b8b19b1fed39fde51072cb938a4ae6edbb9b9bd853289254fc9a17bf5b54f  estrora-favicon-C-laiton-48.png
ff9a29c0487cf2e97f7158c2475da7f439994ca72e088ba4538fc8be58b96b55  estrora-favicon-C-laiton-512.png
4e2cd1179ba13382fbd0358061c8d0e153276e7ef252639d91f1ec5c51818e0f  planche-favicons.png
```

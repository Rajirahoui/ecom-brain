---
type: methode
title: Recette fiche fournisseur — photos + specs AliExpress / Temu via Chrome CDP
updated: 2026-09-10
tags: [ecom, images, sourcing, specs, aliexpress, temu, cdp, ocr]
---

# 📥 Recette fiche fournisseur (Chrome CDP)

> Aspirer une fiche produit fournisseur entière — **toutes les photos** en résolution maximale **et les specs en texte**. Alimente l'étape « vraies photos produit » de [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)]] §1.2, et fournit les caractéristiques réelles que la fiche produit doit citer. Hub : [[TECHNIQUE]].

## Commande

```bash
node _Scripts/dl_product_images.mjs <url_produit> <dossier_sortie>
```

## Un dossier par produit — règle stricte

```
Niches/<niche>/refs/<ae|temu>-<id_produit>/
├── fiche.json        titre, prix, vendeur, specs, variantes, URL source, date
├── fiche.md          même contenu, lisible
├── galerie/          le carrousel principal
├── variantes/        les vignettes SKU
├── description/      les images du bas de fiche (AliExpress)
├── video/            poster vidéo (Temu, quand il y en a une)
└── concurrents/      réfs de teardown, si le produit en a
```

Rien d'un produit ne se range dans le dossier d'un autre. La compilation ultérieure (écrire les descriptions de plusieurs produits d'un coup) repose là-dessus : l'identification se fait au **visuel du produit** croisé avec `fiche.json`, donc un mélange de dossiers rend le lot inexploitable.

## Pourquoi pas curl

`_Scripts/dl_gallery.sh` suffit pour un store Shopify (`…/products/<handle>.json`). Sur AliExpress et Temu il ramène **1 image** : le HTML servi ne contient que la miniature `og:image`. Tout le reste — variantes, description, specs — est injecté en JavaScript après coup.

Mesuré le 2026-09-08 sur AliExpress `1005005714841221` : curl → 1 image · cette recette → **30 images + 35 specs**.

## Ce que fait le script

1. Lance (ou réutilise) un Chrome **réel** : `--remote-debugging-port=9222 --user-data-dir=/tmp/chrome-dl-product`.
2. Pilote la page en CDP (Node, `WebSocket` natif — aucune dépendance à installer).
3. Scrolle la page entière : c'est le scroll qui déclenche le lazy-load des variantes et de la description.
4. Capture `Network.responseReceived` : toute image réellement chargée.
5. Déplie les specs (clic sur « voir plus ») et lit la fiche texte.
6. Déduplique **par catégorie**, retire les suffixes CDN (`_220x220q75.jpg_.avif`, `?imageView2/…`) pour obtenir l'original, télécharge, écrit `fiche.json` et `fiche.md`.

### AliExpress — trois pièges

- **La description.** Le conteneur `#product-description` reste **vide** dans le DOM. Les images arrivent par une URL signée visible seulement dans le trafic réseau : `https://pdp.aliexpress-media.com/product/description/pc/v2/fr_FR/desc.htm?productId=…&key=…&token=…`. Le script l'intercepte puis la refetch. Sans ça : 13 images au lieu de 30.
- **La galerie.** Se lire dans `imagePathList` (présent dans le HTML servi), **pas** dans le DOM : le DOM mélange les vignettes SKU et des badges de 180×90.
- **Onglet réutilisé.** Il faut forcer un `Page.reload`, sinon la requête `desc.htm` ne repasse pas sur le réseau et la description sort vide.

Les specs viennent du DOM (`specification--line--`, `sku-item--property--`) : `window.runParams` est vide et `_d_c_.DCData` ne porte que les images.

### Temu — trois pièges

- **Deux structures de page.** Fiches `goods.html?…` et fiches `…-g-<id>.html` n'exposent pas les mêmes clés ; tout part de `window.rawData.store` (`goods.gallery`, `goods.bannerList`, `productDetailFlatList`, `sku[]`, `goods.goodsProperty`).
- **Hydratation par vagues.** `gallery` se remplit progressivement. Lire dès qu'elle est non vide donne **1 image**. Le script attend qu'elle ne bouge plus sur deux lectures consécutives.
- **Identifiant de fichier.** Les images vivent sous plusieurs préfixes (`product/fancy/`, `product/open/`, `product/fmket/`). Dédupliquer sur le préfixe écrase toute une galerie en une image — seul le **dernier segment** du chemin identifie le fichier.

Temu réutilise les mêmes fichiers en galerie, bannière et description : les trois listes sont fusionnées puis dédupliquées, d'où un `description/` vide et un `galerie/` plus fourni. `goodsProperty` existe en double (racine + store), dédupliqué aussi. Résolutions mélangées (800×800 à 1600×1600), c'est normal.

> [!warning] Captcha et login Temu
> Après quelques ouvertures d'onglet automatisées, Temu sert « Vérification de la sécurité — cliquez sur l'animal le plus proche du bus », ou redirige vers `login.html`. Le script le détecte et sort en code 2.
> **Marche à suivre** : ouvrir la fiche **à la main** dans le Chrome du port 9222, résoudre, laisser l'onglet chargé, relancer. Le script réutilise l'onglet déjà ouvert au lieu d'en rouvrir un — c'est la navigation pilotée qui déclenche la vérification, une navigation humaine passe. Être connecté à un compte Temu aide.

## Deuxième passe obligatoire — l'OCR des images (2026-09-10)

```bash
python3 _Scripts/fiche_fournisseur_ocr.py Niches/<niche>/refs/<dossier>/
```

**Pourquoi c'est obligatoire et pas optionnel.** Le tableau de specs d'AliExpress ne
donne presque jamais les **dimensions**. Elles sont gravées *dans* les images de
variante et de description. Mesuré le 2026-09-10 sur les sept fiches du lot :

| Produit | Cotes dans les specs DOM | Cotes lues par l'OCR |
|---|---|---|
| `1005008554761179` | aucune | D30/D40 cm · H9 cm · câble 140 cm réglable · fer + résine |
| `1005008174845403` | aucune | 30 cm · 12 cm · 10 cm · Ø 4 cm · 5 W + 3 W |
| `1005010439287773` | aucune | D300 × H250 mm · déport mural 170 mm |

Sans cette passe, une fiche produit part **sans une seule dimension vérifiable**, et la
section « Combien de place elle prend » du gabarit Estrora n'a rien à afficher.

**Comment ça marche.** `_Scripts/ocr_images.swift` appelle le framework **Vision**
d'Apple — livré avec macOS, aucune dépendance, aucun appel réseau, aucune image qui
sort de la machine. Langues : `fr-FR`, `en-US`, `zh-Hans`, parce que ces fiches
mélangent les trois. Sortie : `texte-images.json` dans le dossier du produit, plus une
section ajoutée à `fiche.md`.

Lire les images à l'œil ne passe pas à l'échelle : 7 produits × ~26 images = 180
lectures. L'OCR les traite toutes en quelques secondes et ne laisse à relire
visuellement que celles qui portent réellement du texte — 8 sur 26 pour le premier.

> [!warning] L'OCR lit, il ne comprend pas
> Relevé tel quel sur `1005010439287773` : *« lampshade diameter: d120cm »*. Sur une
> applique dont le corps fait 300 mm, un abat-jour de 120 cm est impossible — c'est
> `d120mm` chez le vendeur, ou une coquille de sa part. **Toute cote lue par OCR reste
> déclarative et se recoupe** avant d'entrer dans une fiche produit.

## Ce qui n'est PAS récupéré

Les **photos clients des avis**. Ce ne sont pas des visuels produit et leur statut est encore plus fragile que celui des photos fournisseur.

> [!danger] Statut de ces fichiers
> Photos fournisseur = **référence de travail** : vérifier les specs réelles et servir de source img2img. Jamais publiées telles quelles.
> Les specs de `fiche.json` sont **déclaratives** — ce que le vendeur affirme, pas ce qui est vrai. Le gate HALAL impose une description vraie (état, matière, origine, dimensions) : toute caractéristique reprise dans une fiche produit doit avoir été recoupée, et un chiffre invérifiable ne s'écrit pas.

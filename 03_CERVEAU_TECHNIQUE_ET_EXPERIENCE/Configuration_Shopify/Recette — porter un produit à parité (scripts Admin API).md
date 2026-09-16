---
type: methode
title: Recette — porter un produit à parité (scripts Admin API)
updated: 2026-09-16
tags: [shopify, admin-api, fiche-produit, estrora, scripts]
---

# 🛠️ Porter un produit à parité — les scripts

> Écrite le **2026-09-16** après le passage complet de quatre produits : Galet, Atelier 27, Nébuleuse 32, Colonne 183, Épingle 55 et Macaron. Elle remplace le travail à la main dans l'admin.
> Ce que rend la fiche : `Niches/luminaires/Fiche produit — structure validée`. **Comment l'alimenter** : ici.
> Hub : [[TECHNIQUE]].

## Ce que la recette suppose

- Boutique `sduiz1-1g.myshopify.com`, thème publié `207213265226`.
- Identifiants Admin API dans `~/.shopify-ecombrain.env`, jamais dans le vault. Token valable 24 h, renouvelé par `bash _Scripts/shopify_token.sh`.
- Tous les scripts vivent dans `Niches/luminaires/build-media/` et partagent le client GraphQL de `swap_galet_media.py`.
- **Tous acceptent `--dry-run`.** On le passe d'abord, toujours : la fiche est publiée.

## Les scripts, et ce qu'ils font

| Script | Rôle |
|---|---|
| `ajouter_media.py <handle> <dossier\|fichier>` | téléverse des visuels et applique un ordre. `--ordre` prend des fragments de noms, `--sauf` en exclut. Les visuels déjà en place sont conservés. |
| `retirer_media.py <handle> <fragment…>` | retire des visuels de la fiche, par fragment de nom. |
| `reordonner_media.py <handle> <fragment…>` | réordonne sans rien ajouter ni supprimer. Tout visuel non nommé ferme la série. |
| `poser_sections.py <handle> <dossier>` | téléverse `rendu-*.png` et `inst-*.png` dans les Fichiers, puis pose `custom.photos_design` et `custom.photos_installation`. `--collection <handle>` ajoute le produit à une collection dans la même passe. |
| `poser_avis.py <handle> <avis.json> --source … --nombre N --note X` | pose `avis_liste`, `avis_source`, `avis_nombre` et `avis_note`. |
| `_Scripts/avis_aliexpress.mjs <productId> <sortie.json> [pages]` | aspire les avis d'une fiche AliExpress, JSON brut, rien de réécrit. |
| `_Scripts/dl_product_images.mjs <url> <dossier>` | aspire la fiche fournisseur : galerie, variantes, description, specs. |
| `build-theme/push_theme_file.py --lire\|--ecrire` | lit ou écrit un fichier du thème publié. |

## L'ordre des opérations, pour un produit neuf

1. **Aspirer le fournisseur** — `dl_product_images.mjs`. Rien ne s'écrit sans cette source.
2. **Aspirer le concurrent** si on calque sa structure : `https://<domaine>/products/<handle>.json` donne la galerie propre et la table des variantes.
3. **Créer le produit** — modèle : `creer_macaron.py`. Statut `DRAFT`, options et variantes d'un coup.
4. **Publier sur le canal** — voir le piège ci-dessous, sans ça la page rend un 404.
5. **Brancher le carrousel** — `ajouter_media.py` avec `--ordre`.
6. **Brancher les sections** — `poser_sections.py`, qui pose aussi la collection.
7. **Poser les avis** — `avis_aliexpress.mjs` puis `poser_avis.py`.
8. **Vérifier le rendu réel**, pas le gabarit : `curl` la page et compter `estrora-rendu__vue`, `estrora-inst__etape`, `estrora-note__chiffre`.

## Les pièges, relevés en production

### Un produit créé par l'API n'est pas publié

`status: ACTIVE` **ne suffit pas**. Tant que `publishablePublish` n'a pas été appelé sur la publication « Online Store », la page rend un **404**. Constaté sur Macaron le 2026-09-16.

```graphql
mutation { publishablePublish(id:"gid://shopify/Product/…", input:[
  {publicationId:"gid://shopify/Publication/369936302410"},   # Online Store
  {publicationId:"gid://shopify/Publication/369936335178"}    # Shop
]) { userErrors{ field message } } }
```

### Les fichiers sont traités en asynchrone

Un métachamp posé trop tôt pointe dans le vide. `poser_sections.py` attend que chaque fichier passe en `READY` avant d'écrire — ne pas retirer cette attente.

### Les étoiles ont besoin de deux métachamps

La ligne au-dessus du titre ne s'affiche que si `custom.avis_note` **et** `custom.avis_nombre` existent. Poser le nombre seul ne donne rien, sans message d'erreur. Constaté sur Colonne 183.

### Les puces sont partagées, sauf métachamp

Les quatre puces vivent dans les réglages de `sections/estrora-fiche`, et le gabarit est **commun aux sept produits** : les modifier là les change partout. Le métachamp `custom.puces` (`list.single_line_text_field`) prime, et lui est par produit.

### Deux planches de cotes se contredisent vite

Quand une nouvelle planche remplace l'ancienne, retirer l'ancienne dans la même passe. Vu sur Atelier 27 : `27 cm` d'un côté, `Ø 26 cm` de l'autre, les deux en ligne.

## Le contrat de vérité, produit par produit

C'est là que le gate HALAL se joue, et c'est ce qui a coûté le plus de reprises.

- **Les cotes viennent du fournisseur**, pas du concurrent. Sur Atelier 27, la fiche Temu donnait `Ø 27 × 12,5 cm` ; le vrai fournisseur AliExpress donne `Ø 26 × 20 cm`. Le titre du produit portait encore l'ancienne valeur.
- **Le contenu du colis se lit sur l'éclaté du fournisseur**, pas sur son titre. Sur Macaron, l'éclaté liste `Lamp Holder` — la **douille**, pas l'ampoule. Confusion facile, et elle change une fiche entière.
- **Un coloris qui n'est pas au catalogue ne se montre pas.** Un visuel d'Atelier 27 montrait un abat-jour bordeaux inexistant.
- **Les avis se reprennent mot pour mot**, nom masqué d'origine, sans photo de profil. Couper la moitié nuancée d'un avis garde la part flatteuse et supprime l'alerte — le dire à Raji à chaque fois, puis appliquer sa décision.
- **Si Estrora ajoute l'ampoule au colis**, la fiche peut l'annoncer. Alors trois choses bougent ensemble : l'image, la puce, et la phrase de description. Laisser l'une des trois en arrière crée une contradiction sur la même page.
- **Un libellé d'image ne porte jamais de compte.** « Ampoules G9 incluses », pas « Deux ampoules » : un acheteur qui prend deux appliques en reçoit quatre.

## Les règles d'image qui se sont ajoutées en route

- **Jamais d'extérieur**, § 13 de `Design_et_UX/Recette carrousel produit (img2img ChatGPT)`. Aucune fenêtre sur un dehors, ni reflet.
- **Le produit est le sujet** : 20 à 35 % de la hauteur pour une suspension ou une applique, 70 à 90 % pour un lampadaire entier.
- **Un seul modèle par scène**, 2 ou 3 exemplaires quand le produit se pose en série.
- **Le décor s'accorde aux couleurs du produit**, matière par matière. C'est la contrainte n°1 sur un produit coloré.
- **Les décors viennent de vraies photographies** — PAP et Houzz en régime projection, AD et ArchDaily en régime vitrine. Un décor inventé à partir d'un nom d'ambiance rend un intérieur 3D, et ça se voit.

## Ce qui reste ouvert au 2026-09-16

- Les huit fiches sont à **0,00 €**.
- **Shopify Payments n'est pas activé** : seul PayPal encaisse, alors que six logos s'affichent.
- Le bandeau de cookies natif est désactivé ; c'est `snippets/estrora-cookies.liquid` qui recueille le consentement. Republier le thème sans ce fichier arrêterait le recueil.

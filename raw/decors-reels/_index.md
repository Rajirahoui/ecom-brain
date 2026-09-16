---
type: source
title: Banque de décors réels — photographies de base pour la génération d'images
created: 2026-09-14
updated: 2026-09-14
tags: [decors, photos, generation, images, raw]
---

# Banque de décors réels

> **Ce sont les vraies photos, pas les rendus.** Chaque fichier ici est une photographie d'un lieu réellement construit et réellement photographié, téléchargée pendant une recherche de décors. C'est le matériau de départ : la génération pose le produit dedans, elle n'invente pas la pièce.
>
> Demandé par Raji le 2026-09-14 : *« je te parle des vrais décors que tu as vus »*. Elles vivent dans `raw/` parce que ce sont des **sources** : on les garde telles quelles, on ne les édite jamais.

## Ce qu'il y a dedans

| Dossier | Photos | Régime | Origine |
|---|---:|---|---|
| `projection/` | 63 | Logements ordinaires | Annonces immobilières meublées **PAP** — T3 à Deuil-la-Barre, T2 Paris 18e, maison à Champigny-sur-Marne, T3 à Rueil-Malmaison, maison à Septfonds, appartement à Melun, logements Anneau à Grenoble, Dijon, Rennes et Lille, logements Palet à La Garenne-Colombes, Antibes, Hennebont et Nanterre, logements Coupole à Chilly-Mazarin, Viry-Jura/Oyonnax, Nantes et Nogent-sur-Marne, logements Colonne 183 à Paris 13e, Bordeaux, Villenave-d’Ornon et Villemomble, logements Bille à Plaisir, Serris, Moisenay et Nantes, puis sept rénovations **Houzz France** pour Épingle 55 : passages de 50 et 56 m², duplex lyonnais, chambre vert d’eau, pavillon familial, coin repas de 50 m² et entrée de 66 m² |
| `vitrine/` | 23 | Haut de gamme et extérieurs | **AD Magazine**, **Houzz**, **ArchDaily**, annonces et visites d'architecture |

Nom de fichier : `<produit-qui-a-servi>--<nom-d-origine>`. Le produit dit quelle passe a ramené la photo ; les URLs complètes et ce qu'on a relevé sur chaque image vivent dans le `RECHERCHE-DECORS.md` du produit correspondant.

## Comment s'en servir

1. **Avant de chercher du neuf, regarder ici.** Une photo déjà en banque peut servir uniquement si elle n'a jamais été publiée. Dès son premier usage dans un carrousel, une section, une bannière ou une collection, elle est brûlée pour toute la niche. Contrôle obligatoire avant génération : `python3 _Scripts/decors_utilises.py <niche>`.
2. **Ces photos sont des bases, pas des livrables.** On ne les republie pas. On en reprend l'architecture, les matières, la lumière et le cadrage, et on y pose le produit verrouillé.
3. **Filigranes.** Les photos PAP portent un filigrane rond en bas à droite : il se retire au compositing, il ne doit jamais apparaître dans un rendu.

## Pourquoi le lot PAP vaut de l'or

Les sources de décoration montrent des intérieurs préparés pour la photo. Les annonces immobilières meublées montrent des logements **tels qu'ils sont loués** : radiateurs, prises, plinthes, mobilier dépareillé, lave-linge sous le plan de travail, vélo sur le balcon, tapis plat, voilage à œillets. C'est exactement ce qui manquait aux premiers carrousels et ce que Raji a demandé le 2026-09-13.

La lecture des décors, les sources qui marchent et les rejets consignés : `wiki/concepts/decors-reels-generation-images-produit.md`.

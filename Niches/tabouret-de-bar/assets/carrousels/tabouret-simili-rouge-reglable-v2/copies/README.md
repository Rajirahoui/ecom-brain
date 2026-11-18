---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-simili-rouge-reglable"
created: 2026-11-18
---

# Copies de `tabouret-simili-rouge-reglable` : image 1 refaite

Règle de Raji (16-11) : une copie garde le carrousel v2 de son original (`../`) et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12 et leurs textes alternatifs sont repris de l'original en ligne.

- Image 1 : `<copie>-01.png` ; prompt : `<copie>-01.txt`. Le prompt est celui de l'image 1 de l'original (`../prompts/01-*.txt`), avec un autre bloc décor et un autre cadrage. Les blocs produit et règles sont inchangés.
- Références jointes : celles de l'image 1 de l'original, `../refs/1-…`, `2-…` et `3-…`.
- Moteur : Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance.
- Mise en ligne le 2026-11-18 : image 1 en JPEG qualité 86, ajout des 12 images, attente qu'elles soient prêtes, puis retrait des 9 du v1. Vérification par l'API Admin. La sauvegarde des médias v1 est hors vault (`scratchpad/sauvegarde-produit/<copie>-v1-medias.json`).

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-simili-rouge-reglable--c-confortable` (`chaise-de-bar-confortable-rouge-reglable`) | D1 « Cuisine sauge » | 1 | Deux chaises entières devant l'îlot vert sauge à plan en chêne massif, environ 62 % de la largeur. Crédence en zellige blanc, étagère en chêne avec céramiques ; sur le plan, une casserole en cuivre et un pichet de mimosa. Prise ronde à deux trous, sans griffes, sur le flanc droit de l'îlot (zoom). Produit fidèle : baquet à losanges à l'intérieur, assise lisse, métal chromé. Vendu à l'unité : deux tabourets gardés comme sur l'original (décision en attente de Raji). | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en simili cuir rouge devant un îlot de cuisine vert sauge à plan en chêne ») |
| `tabouret-simili-rouge-reglable--c-reglable` (`chaise-de-bar-reglable-rouge-simili-cuir-matelasse`) | D2 « Tasseaux noyer et travertin » | 2 (essai 1 : prise allemande à griffes) | Deux chaises entières devant l'îlot en tasseaux de noyer à plan en travertin, environ 64 % de la largeur. Mur enduit beige, soleil rasant ; sur le plan, un grand bol en grès gris foncé vide et un bougeoir en laiton avec une bougie éteinte. Prise française à broche sur le flanc droit de l'îlot (zoom). Produit fidèle : baquet à losanges, assise lisse, métal chromé. Ni carafe, ni olivier, ni planche : distincte des images 1 du tabouret crème doré et du pliant 77 cm (D2). Vendu à l'unité : deux tabourets gardés (décision en attente de Raji). Mise en ligne : 1er lancement coupé à la première requête (connexion réinitialisée, rien envoyé), 2e réussi. | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en simili cuir rouge devant un îlot en tasseaux de noyer à plan en travertin ») |
| `tabouret-simili-rouge-reglable--cuir` (`tabouret-de-bar-simili-cuir-rouge-matelasse`) | D3 « Bois cannelé miel » | 1 | Deux tabourets entiers devant l'îlot ovale en chêne cannelé miel à plan en quartz blanc, environ 61 % de la largeur. Mur enduit beige, étagère avec deux pots ; sur le plan, un pichet en terre cuite avec des hortensias séchés et deux bols vides. Prise française à broche sur le mur (zoom). Produit fidèle : baquet à losanges, assise lisse, métal chromé. Ni planches à découper ni lavande : distincte des images 1 du tabouret vert à coussins et du tabouret d'extérieur (D3). Vendu à l'unité : deux tabourets gardés (décision en attente de Raji). | VÉRIFIÉ (12 médias, alt 1 « Deux tabourets de bar en simili cuir rouge devant un îlot en chêne cannelé à plan blanc ») |

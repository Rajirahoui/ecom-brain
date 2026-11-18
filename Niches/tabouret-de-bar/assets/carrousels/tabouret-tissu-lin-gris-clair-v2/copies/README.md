---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-tissu-lin-gris-clair"
created: 2026-11-18
---

# Copies de `tabouret-tissu-lin-gris-clair` : image 1 refaite

Règle de Raji (16-11) : une copie garde le carrousel v2 de son original (`../`) et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12 et leurs textes alternatifs sont repris de l'original en ligne.

- Image 1 : `<copie>-01.png` ; prompt : `<copie>-01.txt`. Le prompt est celui de l'image 1 de l'original (`../prompts/01-*.txt`), avec un autre bloc décor et un autre cadrage. Les blocs produit et règles sont inchangés.
- Références jointes : celles de l'image 1 de l'original, `../refs/1-…`, `2-…` et `3-…`.
- Moteur : Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance.
- Mise en ligne le 2026-11-18 : image 1 en JPEG qualité 86, ajout des 12 images, attente qu'elles soient prêtes, puis retrait des 9 du v1. Vérification par l'API Admin. La sauvegarde des médias v1 est hors vault (`scratchpad/sauvegarde-produit/<copie>-v1-medias.json`).

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-tissu-lin-gris-clair--c-reglable` (`chaise-de-bar-reglable-en-tissu-gris-clair`) | D20 « Bleu nuit et marbre blanc » | 2 (essai 1 : prise allemande, griffes de terre en haut et en bas ; essai 2 : prise à broche mais avec un 3e trou en bas) | Deux chaises entières devant l'îlot bleu nuit à plan en marbre de Carrare, environ 72 % de la largeur. Parquet en chevrons foncé, meubles hauts blancs, crédence en marbre ; sur le plan, un bol en olivier vide et un vase blanc avec de l'olivier. **Retouche PIL** après deux essais ratés sur la prise : le 3e trou du bas de l'essai 2 est repeint (`tabouret-tissu-lin-gris-clair--c-reglable-prise.py`) ; reste une prise française à broche et deux trous, sur le flanc gauche de l'îlot. Produit fidèle : 6 carrés au dossier, levier, repose-pieds et socle chromés. Ni hortensias ni carafe, angle de gauche : distincte de l'image 1 du tabouret simili marron (D20). | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en tissu gris clair devant un îlot bleu nuit à plan en marbre blanc ») |
| `tabouret-tissu-lin-gris-clair--c-tissu` (`chaise-de-bar-en-tissu-gris-clair-reglable`) | D21 « Vert forêt laqué » | 1 | Deux chaises entières devant l'îlot à lattes de chêne, environ 67 % de la largeur. Façades vert forêt, crédence en marbre, étagère avec deux pots ; sur le plan, une fougère en pot et une planche ronde. Prise française ronde à broche sur le flanc droit de l'îlot (vérifiée au zoom). Produit fidèle : 6 carrés au dossier, levier, repose-pieds et socle chromés. Aucune suspension, angle de droite : distincte de l'image 1 du tabouret industriel carré (D21). | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en tissu gris clair devant un îlot à lattes de chêne, cuisine vert forêt ») |
| `tabouret-tissu-lin-gris-clair--gris` (`tabouret-de-bar-gris-clair-en-tissu-effet-lin`) | D22 « Enduit beige et rotin » | 2 (essai 1 : prise allemande à griffes) | Deux tabourets entiers devant l'îlot arrondi en enduit beige, environ 65 % de la largeur. Trois suspensions en rotin coupées par le haut, meubles bas en chêne ; sur le plan, une théière en grès et un petit olivier en pot. Prise française à broche sur le mur du fond (zoom). Produit fidèle : 6 carrés au dossier, levier, repose-pieds et socle chromés. Ni étagère ni pampas : distincte de l'image 1 du tabouret scandinave coque blanche (D22) et de l'original (D4). | VÉRIFIÉ (12 médias, alt 1 « Deux tabourets de bar en tissu gris clair devant un îlot arrondi en enduit beige, suspensions en rotin ») |

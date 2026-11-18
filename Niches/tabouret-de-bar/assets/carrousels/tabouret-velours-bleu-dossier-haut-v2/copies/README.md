---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-velours-bleu-dossier-haut"
created: 2026-11-18
---

# Copies de `tabouret-velours-bleu-dossier-haut` : image 1 refaite

Règle de Raji (16-11) : une copie garde le carrousel v2 de son original (`../`) et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12 et leurs textes alternatifs sont repris de l'original en ligne.

- Image 1 : `<copie>-01.png` ; prompt : `<copie>-01.txt`. Le prompt est celui de l'image 1 de l'original (`../prompts/01-*.txt`), avec un autre bloc décor et un autre cadrage. Les blocs produit et règles sont inchangés.
- Références jointes : celles de l'image 1 de l'original, `../refs/1-…`, `2-…` et `3-…`.
- Moteur : Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance.
- Mise en ligne le 2026-11-18 : image 1 en JPEG qualité 86, ajout des 12 images, attente qu'elles soient prêtes, puis retrait des 9 du v1. Vérification par l'API Admin. La sauvegarde des médias v1 est hors vault (`scratchpad/sauvegarde-produit/<copie>-v1-medias.json`).

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-velours-bleu-dossier-haut--avec-dossier` (`tabouret-de-bar-avec-dossier-haut-velours-bleu`) | D23 « Poutres et blanc chaulé » | 2 (essai 1 : prise ronde à quatre trous) | Deux tabourets entiers devant l'îlot en planches de chêne patiné, sous les poutres sombres, environ 66 % de la largeur. Façades blanches, deux suspensions en jonc de mer, sol en tomettes hexagonales ; sur le plan, un grand bol en terre cuite vernissée et un pichet de lavande séchée. Prise française à broche sur le mur blanc (zoom). Produit fidèle : coque papillon, triangles cousus, métal noir, boucle du repose-pieds. Îlot clair, lavande : distincte de l'image 1 du tabouret acacia rond (D23, îlot foncé, olivier et carafe). | VÉRIFIÉ (12 médias, alt 1 « Deux tabourets de bar en velours bleu devant un îlot en chêne, sous des poutres apparentes ») |
| `tabouret-velours-bleu-dossier-haut--bleu` (`tabouret-de-bar-bleu-en-velours-dossier-haut`) | D24 « Pierre grise brute » | 1 | Deux tabourets entiers devant l'îlot en pierre grise brute, environ 69 % de la largeur. Mur à tasseaux de chêne, mur blanc ; sur le plan, un pot de cuillères en bois et une théière en fonte. Prise française à broche sur le mur blanc (vérifiée au zoom). Produit fidèle : coque papillon, triangles cousus, métal noir, boucle du repose-pieds. Ni suspensions, ni olivier, ni étagère : distincte de l'image 1 du tabouret selle (D24). | VÉRIFIÉ (12 médias, alt 1 « Deux tabourets de bar en velours bleu devant un îlot de cuisine en pierre grise brute ») |
| `tabouret-velours-bleu-dossier-haut--c-confortable` (`chaise-de-bar-confortable-bleue-a-dossier-haut`) | D25 « Damier beige » | 1 | D25 n'a pas d'îlot : chaises devant le comptoir en enduit blanc cassé, à bout arrondi, environ 63 % de la largeur. Deux étagères en noyer avec céramiques, sol en damier crème et beige ; sur le comptoir, une lampe à abat-jour plissé allumée et un plateau en noyer avec deux tasses. Prise ronde à deux trous, sans griffes, sur le mur (zoom). Produit fidèle : coque papillon, triangles cousus, métal noir. Lampe et tasses, angle de droite : distincte de l'image 1 du tabouret cannage (D25). | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en velours bleu devant un comptoir en enduit blanc cassé, sol en damier beige ») |

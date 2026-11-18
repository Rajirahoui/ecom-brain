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
| `tabouret-tissu-lin-gris-clair--c-tissu` (`chaise-de-bar-en-tissu-gris-clair-reglable`) | D21 « Vert forêt laqué » | 1 | Deux chaises entières devant l'îlot à lattes de chêne, environ 67 % de la largeur. Façades vert forêt, crédence en marbre, étagère avec deux pots ; sur le plan, une fougère en pot et une planche ronde. Prise française ronde à broche sur le flanc droit de l'îlot (vérifiée au zoom). Produit fidèle : 6 carrés au dossier, levier, repose-pieds et socle chromés. Aucune suspension, angle de droite : distincte de l'image 1 du tabouret industriel carré (D21). | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en tissu gris clair devant un îlot à lattes de chêne, cuisine vert forêt ») |

---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-velours-gris-accoudoirs"
created: 2026-11-18
---

# Copies de `tabouret-velours-gris-accoudoirs` : image 1 refaite

Règle de Raji (16-11) : une copie garde le carrousel v2 de son original (`../`) et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12 et leurs textes alternatifs sont repris de l'original en ligne.

- Image 1 : `<copie>-01.png` ; prompt : `<copie>-01.txt`. Le prompt est celui de l'image 1 de l'original (`../prompts/01-*.txt`), avec un autre bloc décor et un autre cadrage. Les blocs produit et règles sont inchangés.
- Références jointes : celles de l'image 1 de l'original, `../refs/1-…`, `2-…` et `3-…`.
- Moteur : Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance.
- Mise en ligne le 2026-11-18 : image 1 en JPEG qualité 86, ajout des 12 images, attente qu'elles soient prêtes, puis retrait des 9 du v1. Vérification par l'API Admin. La sauvegarde des médias v1 est hors vault (`scratchpad/sauvegarde-produit/<copie>-v1-medias.json`).

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-velours-gris-accoudoirs--c-avec-accoudoir` (`chaise-de-bar-avec-accoudoirs-en-velours-gris`) | D26 « Travertin et bois du soir » | 1 | Deux chaises entières devant l'îlot en noyer à plan en travertin, lumière dorée du soir. Elles prennent environ 76 % de la largeur, plus que les 60 % visés, comme l'original (75 %), mais elles sont entières et l'îlot reste lisible. Façades en chêne, crédence en travertin ; sur le plan, un vase cannelé avec de l'olivier et un mortier en pierre. Prise française à broche sur le flanc gauche de l'îlot (zoom). Produit fidèle : accoudoirs gainés à montant noir et embout, 6 carrés au dossier, métal noir. Mise en ligne : 1er lancement de copie_monter.py arrêté pendant le téléchargement des images de l'original (rien envoyé), 2e lancement réussi. | VÉRIFIÉ (12 médias, alt 1 « Deux chaises de bar en velours gris foncé à accoudoirs devant un îlot en noyer à plan en travertin ») |
| `tabouret-velours-gris-accoudoirs--reglable` (`tabouret-de-bar-reglable-a-accoudoirs-velours-gris`) | D27 « Table haute de salle à manger » | 1 | D27 n'a pas d'îlot : tabourets devant la table haute en noyer, sur un tapis en jute, environ 62 % de la largeur. Affiche abstraite vert sauge et crème, suspension en papier ; sur la table, un pichet d'anémones blanches et un bol en bois vide. Prise française à broche sur le mur (zoom). Produit fidèle : accoudoirs gainés, 6 carrés au dossier, métal noir. Table foncée, affiche verte, ni olivier ni livres : distincte de l'image 1 du tabouret pliant noir 60 cm (D27). | VÉRIFIÉ (12 médias, alt 1 « Deux tabourets de bar en velours gris foncé à accoudoirs devant une table haute en noyer, sur un tapis en jute ») |

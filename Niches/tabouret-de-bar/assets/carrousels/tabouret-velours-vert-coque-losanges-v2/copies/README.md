---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-velours-vert-coque-losanges"
created: 2026-11-18
statut: en ligne
---

# Copies du tabouret velours vert, coque matelassée en losanges : image 1

Règle de Raji (16-11) : une copie garde le carrousel de son original et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12, carte d'avis comprise, sont celles de l'original en ligne (`../`), avec leurs textes alternatifs, reprises par `copie_monter.py`.

- **Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance. Aucun quota touché.
- **Références jointes** (celles de l'image 1 de l'original) : `../refs/1-produit-fournisseur.jpg`, `../refs/2-client-couleur-reelle.jpeg`, `../refs/3-client-losanges.jpeg`.
- **Prompt :** celui de `../prompts/01-ilot-deux-tabourets.txt`, dont seuls changent le bloc décor et le cadrage. L'appareil est de biais, à 30° de l'axe de l'îlot, alors que les images 1 qui avaient déjà servi ces décors sont prises de face. Les objets sur le plan sont autres, deux au plus, sans nourriture. La prise française est décrite (broche de terre en haut, rien en bas). Prompt de chaque copie : `<copie>-01.txt`.
- **Retouches de prise :** scripts dans `_travail/`. `prise_nettoyage_g1.py` efface une petite marque en lui donnant la teinte de ses voisins sur la même ligne. `prise_broche_g1.py` pose une broche de terre prise sur une autre image.

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-velours-vert-coque-losanges--c-reglable` (`chaise-de-bar-reglable-et-pivotante-en-velours-vert`) | D12 « Blanc et trois globes » | 1 | Produit fidèle : coque en losanges, assise lisse, levier, repose-pieds, socle disque noir. Deux tabourets entiers, environ 68 % de la largeur. Appareil à 30° à gauche ; les trois globes plissés au-dessus de l'îlot. Vase de tulipes blanches et cruche grise. Ni dehors, ni personne, ni texte, ni nourriture. Prise : point entre les trous et marque à 6 h effacés (`_travail/prise_nettoyage_g1.py`) ; la broche du haut est celle du moteur. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux chaises de bar en velours vert devant un îlot de cuisine en chêne clair, sous trois suspensions blanches » |
| `tabouret-velours-vert-coque-losanges--c-verte` (`chaise-de-bar-verte-en-velours-pivotante`) | D13 « Chêne clair et chevrons » | 2 : essai 1 refusé (tabourets à 74 % de la largeur ; prise de travers, griffes en haut et en bas, point au milieu : prise allemande). Essai 2 : appareil reculé à 4,5 m, marge imposée des deux côtés, prise vue de face | Produit fidèle. Deux tabourets entiers, environ 61 % de la largeur. Îlot en chêne clair un peu de biais, parquet à chevrons. Panier d'algues avec des torchons pliés et pothos sur le plan, étagère de céramiques. Ni dehors, ni personne, ni texte, ni nourriture. Prise : l'essai 2 rate encore la prise (griffes en haut et en bas, point au milieu). Deux essais ratés : griffes et point effacés (`_travail/prise_nettoyage_g1.py`), puis broche de terre française reprise sur l'image de la copie blanc cassé (`../../tabouret-velours-tresse-creme-dore-v2/copies/tabouret-velours-tresse-creme-dore--blanc-01.png`, carré 1130,401-1143,414), à l'échelle 0,75, au centre (1055,443). | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux chaises de bar en velours vert devant un îlot en chêne clair, sur un parquet à chevrons » |
| `tabouret-velours-vert-coque-losanges--pivotant` (`tabouret-de-bar-pivotant-vert-en-velours`) | D14 « Noir mat et noyer » | 1 | Produit fidèle. Deux tabourets entiers, environ 68 % de la largeur. Appareil à 30° à gauche ; îlot en noyer, façades noires, ruban lumineux sous les meubles hauts. Grand bol crème vide et sansevière. Ni dehors, ni personne, ni texte, ni nourriture. Prise : marque à 6 h effacée (`_travail/prise_nettoyage_g1.py`, zone x 191-195, y 450-457) ; broche du haut d'origine. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux tabourets de bar en velours vert devant un îlot de cuisine en noyer et des façades noires » |

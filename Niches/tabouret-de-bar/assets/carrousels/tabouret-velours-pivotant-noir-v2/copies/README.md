---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-velours-pivotant-noir"
created: 2026-11-18
statut: en ligne
---

# Copies du tabouret pivotant velours noir matelassé à accoudoirs : image 1

Règle de Raji (16-11) : une copie garde le carrousel de son original et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12, carte d'avis comprise, sont celles de l'original en ligne (`../`), avec leurs textes alternatifs, reprises par `copie_monter.py`.

- **Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance. Aucun quota touché.
- **Références jointes** (celles de l'image 1 de l'original) : `../refs/1-produit-fournisseur.jpg`, `../refs/2-client-couleur-reelle.jpeg`, `../refs/3-client-losanges.png`.
- **Prompt :** celui de `../prompts/01-ilot-deux-tabourets.txt`, dont seuls changent le bloc décor et le cadrage. L'appareil est de biais, à 30° de l'axe de l'îlot, alors que les images 1 qui avaient déjà servi ces décors sont prises de face. Les objets sur le plan sont autres, deux au plus, sans nourriture. La prise française est décrite (broche de terre en haut, rien en bas). Prompt de chaque copie : `<copie>-01.txt`.
- **Retouches de prise :** scripts dans `_travail/`. `prise_nettoyage_g1.py` efface une petite marque en lui donnant la teinte de ses voisins sur la même ligne. `prise_broche_g1.py` pose une broche de terre prise sur une autre image.

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-velours-pivotant-noir--c-pivotante` (`chaise-de-bar-pivotante-noire-en-velours-matelasse`) | D15 « Taupe et cave à vin » | 2 : essai 1 refusé (tabourets à 77 % de la largeur). Essai 2 : appareil reculé à 4,5 m, marge imposée des deux côtés | Produit fidèle : losanges du dossier et des accoudoirs, assise lisse, levier, repose-pieds, socle. Deux tabourets entiers, environ 66 % de la largeur. Îlot gris clair, façades taupe, vitrine avec bocaux et verres vides, aucune bouteille. Vase d'hortensias séchés et planche ronde vide. Ni dehors, ni personne, ni texte, ni nourriture. Prise : griffes en haut et en bas effacées (`_travail/prise_nettoyage_g1.py`), puis broche de terre française reprise sur l'image de la copie blanc cassé (`../../tabouret-velours-tresse-creme-dore-v2/copies/tabouret-velours-tresse-creme-dore--blanc-01.png`, carré 1130,401-1143,414), à l'échelle 0,85, au centre (1067,451). | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux chaises de bar en velours noir à accoudoirs devant un îlot de cuisine gris clair » |
| `tabouret-velours-pivotant-noir--noir` (`tabouret-de-bar-noir-pivotant-et-reglable`) | D16 « Îlot bleu ciel cannelé et marbre » | 2 : essai 1 refusé (tabourets à 79 % de la largeur). Essai 2 : appareil reculé à 4,5 m, marge imposée des deux côtés | Produit fidèle. Deux tabourets entiers, environ 71 % de la largeur (l'original est à 67 %). Îlot cannelé bleu ciel, plan en marbre, façades crème. Fougère et plateau en rotin vide ; pas de pommes (le texte du décor D16 en met, retirées). Ni dehors, ni personne, ni texte, ni nourriture. Prise : griffes en haut et en bas effacées (`_travail/prise_nettoyage_g1.py`), puis broche de terre française reprise sur l'image de la copie blanc cassé (`../../tabouret-velours-tresse-creme-dore-v2/copies/tabouret-velours-tresse-creme-dore--blanc-01.png`, carré 1130,401-1143,414), à l'échelle 0,8, au centre (181,430). Une zone un peu plus claire reste à 6 h en zoom x5, pas à taille réelle. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux tabourets de bar en velours noir à accoudoirs devant un îlot de cuisine bleu ciel cannelé » |

---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-velours-tresse-creme-dore"
created: 2026-11-18
statut: en ligne
---

# Copies du tabouret velours crème, dossier tressé, pied doré : image 1

Règle de Raji (16-11) : une copie garde le carrousel de son original et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12, carte d'avis comprise, sont celles de l'original en ligne (`../`), avec leurs textes alternatifs, reprises par `copie_monter.py`.

- **Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance. Aucun quota touché.
- **Références jointes** (celles de l'image 1 de l'original) : `../refs/1-produit-fournisseur.jpg`, `../refs/2-client-couleur-reelle.jpeg`, `../refs/4-client-dossier-vu-dessus.jpeg`.
- **Prompt :** celui de `../prompts/01-ilot-deux-tabourets.txt`, dont seuls changent le bloc décor et le cadrage. L'appareil est de biais, à 30° de l'axe de l'îlot, alors que les images 1 qui avaient déjà servi ces décors sont prises de face. Les objets sur le plan sont autres, deux au plus, sans nourriture. La prise française est décrite (broche de terre en haut, rien en bas). Prompt de chaque copie : `<copie>-01.txt`.
- **Retouches de prise :** scripts dans `_travail/`. `prise_nettoyage_g1.py` efface une petite marque en lui donnant la teinte de ses voisins sur la même ligne. `prise_broche_g1.py` pose une broche de terre prise sur une autre image.

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-velours-tresse-creme-dore--blanc` (`tabouret-de-bar-blanc-casse-en-velours-tresse`) | D9 « Chêne vieilli et mosaïque anthracite » | 1 | Produit fidèle à l'image 1 de l'original : tressage, boules dorées, jonc doré, manette, repose-pieds rond, pied trompette. Deux tabourets entiers, environ 70 % de la largeur (l'original est à 68 %). Appareil à 30° à droite de l'axe de l'îlot. Cruche noire d'eucalyptus et carafe d'eau sur le plan. Prise française nette sur le flanc droit de l'îlot. Ni dehors, ni personne, ni texte, ni nourriture. Aucune retouche. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux tabourets de bar en velours blanc cassé à dossier tressé et pied doré devant un îlot de cuisine en chêne vieilli » |
| `tabouret-velours-tresse-creme-dore--c-velours` (`chaise-de-bar-velours-creme-dossier-tresse-dore`) | D10 « Zellige vert d'eau » | 1 | Produit fidèle. Deux tabourets entiers, environ 69 % de la largeur. Appareil à 30° à gauche, flanc gauche en zellige visible. Théière blanche sur planche ronde et fougère sur le plan. Étagère avec deux pots au mur. Prise française sur le flanc gauche. Ni dehors, ni personne, ni texte, ni nourriture. Prise : petite marque à 6 h effacée (`_travail/prise_nettoyage_g1.py`, zone x 192-195, y 480-484). | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux chaises de bar en velours crème à dossier tressé et pied doré devant un îlot de cuisine en zellige vert d'eau » |
| `tabouret-velours-tresse-creme-dore--design-italien` (`tabouret-de-bar-esprit-design-italien-velours-creme`) | D11 « Blanc lumineux » | 1 | Produit fidèle. Deux tabourets entiers, environ 63 % de la largeur. Appareil à 30° à droite. Vase blanc avec une feuille de monstera, plateau en travertin et tasse noire sur le plan. Décor blanc sobre, comme le veut D11. Ni dehors, ni personne, ni texte, ni nourriture. Prise : le moteur a dessiné une prise à petites griffes en haut et en bas, et une tache entre les trous. Griffes et tache effacées (`_travail/prise_nettoyage_g1.py`), puis broche de terre française reprise sur l'image de la copie blanc cassé (`../../tabouret-velours-tresse-creme-dore-v2/copies/tabouret-velours-tresse-creme-dore--blanc-01.png`, carré 1130,401-1143,414), posée au centre (1173,490). Deux petites retouches restent visibles aux bords du creux à 3 h et 9 h en zoom x5, pas à taille réelle. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux tabourets de bar en velours crème à dossier tressé et pied doré devant un îlot de cuisine blanc » |

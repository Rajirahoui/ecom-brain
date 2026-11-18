---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-coussins-tissu-vert"
created: 2026-11-18
statut: en ligne
---

# Copies du tabouret tissu vert à coussins : image 1

Règle de Raji (16-11) : une copie garde le carrousel de son original et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12, carte d'avis comprise, sont celles de l'original en ligne (`../`), avec leurs textes alternatifs, reprises par `copie_monter.py`.

- **Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance. Aucun quota touché.
- **Références jointes** (celles de l'image 1 de l'original) : `../refs/1-produit-fournisseur.jpg`, `../refs/2-client-couleur-reelle.jpeg`, `../refs/3-client-coutures.jpeg`.
- **Prompt :** celui de `../prompts/01-ilot-deux-tabourets.txt`, dont seuls changent le bloc décor et le cadrage. L'appareil est de biais, à 30° de l'axe de l'îlot, alors que les images 1 qui avaient déjà servi ces décors sont prises de face. Les objets sur le plan sont autres, deux au plus, sans nourriture. La prise française est décrite (broche de terre en haut, rien en bas). Prompt de chaque copie : `<copie>-01.txt`.
- **Retouches de prise :** scripts dans `_travail/`. `prise_nettoyage_g1.py` efface une petite marque en lui donnant la teinte de ses voisins sur la même ligne. `prise_broche_g1.py` pose une broche de terre prise sur une autre image.

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-coussins-tissu-vert--avec-dossier` (`tabouret-de-bar-avec-dossier-et-coussin-lombaire-vert`) | D17 « Terrazzo » | 1 | Produit fidèle : dossier en haricot à coussin lombaire, arceau noir, assise double, levier, repose-pieds, socle. Deux tabourets entiers, environ 62 % de la largeur. Appareil à 30° à droite ; îlot tout en terrazzo. Vase noir avec une palme séchée et carafe d'eau. Prise française nette. Ni dehors, ni personne, ni texte, ni nourriture. Aucune retouche. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux tabourets de bar en tissu vert à dossier rembourré devant un îlot de cuisine en terrazzo » |
| `tabouret-coussins-tissu-vert--c-verte` (`chaise-de-bar-verte-confortable-reglable`) | D18 « Marbre noir veiné » | 1 | Produit fidèle. Deux tabourets entiers, environ 68 % de la largeur. Appareil à 30° à gauche ; îlot blanc à plan et crédence en marbre noir veiné d'or. Vase de gypsophile et plateau en laiton avec une carafe. Ni dehors, ni personne, ni texte, ni nourriture. Prise : point entre les trous et griffe à 6 h effacés (`_travail/prise_nettoyage_g1.py`) ; broche du haut d'origine. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux chaises de bar en tissu vert à dossier rembourré devant un îlot blanc à plan en marbre noir » |
| `tabouret-coussins-tissu-vert--reglable` (`tabouret-de-bar-reglable-vert-a-double-coussin`) | D19 « Brique et bleu nuit » | 2 : essai 1 refusé (prise sur le bout du comptoir, vue très en biais, avec un troisième trou en bas et un point au milieu). Essai 2 : prise sur la façade du comptoir, vue de face | Décor sans îlot : comptoir en péninsule bleu nuit à plan en chêne massif, devant les meubles bas et le mur de briques, robinet noir. Produit fidèle. Deux tabourets entiers, environ 69 % de la largeur. Cruche noire avec des branches d'olivier et deux planches en chêne. Ni dehors, ni personne, ni texte, ni nourriture. Prise : point entre les trous effacé (`_travail/prise_nettoyage_g1.py`) ; broche du haut d'origine. | 18-11, VÉRIFIÉ par l'API Admin : 12 médias prêts, alt 1 « Deux tabourets de bar en tissu vert à dossier rembourré devant un comptoir bleu nuit et un mur de briques » |

Tu es dans le vault Ecom Brain. Publication Instagram du jour pour le compte le_sac_chat.

Lis d'abord, dans cet ordre :
- Niches/le-sac-chat/refs-dessins/ (les 9 dessins de reference du compte modele)
- Niches/le-sac-chat/exemples/2026-09-11-format-valide/ (la serie validee par Raji)
- Niches/le-sac-chat/README — comment le robot utilise cette banque.md

Niches/le-sac-chat/exemples/2026-09-11-format-valide/ est une reference de RENDU : trait, aplats, palette, niveau de finition, ecart humain simple / chat detaille, cadrage en plan moyen. Ce n'est PAS une reference de decor. Le lieu se choisit d'apres la scene ci-dessous.

Un carrousel raconte UNE HISTOIRE EN 3 TEMPS AVEC UNE CHUTE : l'image 2 se passe APRES la 1, l'image 3 APRES la 2, et a la fin QUELQUE CHOSE A BASCULE. Sans texte, le lecteur doit comprendre la progression et sourire a la fin.

Meme personnages, meme chat, meme palette sur les trois.
- Le personnage principal : un jeune homme BLOND AUX YEUX BLEUS, dessine a plat, traits simples et doux, t-shirt blanc sous une chemise en jean ouverte, sur les trois images, TOUJOURS DE DOS ou de trois quarts arriere, aucun visage visible.
- Son ami, en visite : un jeune homme aux cheveux bruns boucles, sweat jaune moutarde, dessine dans le meme style, TOUJOURS DE DOS ou de trois quarts arriere, aucun visage visible.
- Le chat : UN SEUL chat, un chat adulte TIGRE BRUN (tabby brun classique, le M sur le front) avec le poitrail et les quatre pattes blancs, yeux verts, poil court, rendu plus detaille que les humains.

L'histoire : un ami passe la soiree a la maison. Le chat ne supporte pas ce rival assis a cote de "son" humain, et le lui fait bien comprendre. Des que l'ami est parti, le chat redevient un ange.

LE DECOR DU JOUR : un salon d'appartement le soir, lumiere chaude d'un lampadaire. On voit le dos d'un canape gris clair (la camera est derriere le canape, legerement de cote), un plaid jaune miel plie sur la place de droite, une table basse en bois, un tapis, et dans le fond, contre le mur, une porte d'entree fermee avec une patere murale. Interieur seul.

Le fil rouge (objets temoins) :
- UN GRAND BOL DE POP-CORN sur la table basse : plein, puis a moitie renverse sur la table, puis vide.
- LE MANTEAU DE L'AMI (une veste kaki) accroche a la patere pres de la porte : present sur les images 1 et 2, ABSENT sur l'image 3 (la patere est vide).

Ce qui bascule entre la 1 et la 3 : le chat qui fixait l'intrus d'un oeil noir et qui l'a chasse de sa place est, une fois le rival parti, couche tout doux sur le dos a la place de l'ami, comme si rien ne s'etait passe.

IMAGE 1 — Debut de soiree. Les deux jeunes hommes sont assis cote a cote sur le canape, vus de dos : le blond a gauche, l'ami a droite, assis sur le plaid jaune miel. Le bol de pop-corn plein est sur la table basse. Le chat tigre est assis sur le tapis devant la table basse, tourne vers eux, et fixe l'ami sans bouger : les oreilles un peu tournees vers l'arriere, les yeux plisses, la queue enroulee autour des pattes. La veste kaki de l'ami est accrochee a la patere dans le fond.
→ Niches/le-sac-chat/sorties/2026-09-28-jaloux-v1.png

IMAGE 2 — Un peu plus tard. Le chat est monte sur l'accoudoir droit du canape, colle a l'ami : il le fixe de tout pres, la queue gonflee, une patte avant levee au-dessus de sa main. L'ami se penche vers le blond pour s'ecarter, la main levee en l'air. Du pop-corn s'est renverse a moitie sur la table basse. La veste kaki est toujours a la patere.
→ Niches/le-sac-chat/sorties/2026-09-28-jaloux-v2.png

IMAGE 3 — Encore plus tard. L'ami est parti : la patere est vide, la porte fermee. Le blond est seul sur le canape, vu de dos, a sa place a gauche. Le chat est couche sur le dos a la place de l'ami, sur le plaid jaune miel, les quatre pattes blanches en l'air, les yeux mi-clos, la tete contre la cuisse du blond, parfaitement detendu. Le bol de pop-corn est vide sur la table basse. Le chat en entier, bien visible.
→ Niches/le-sac-chat/sorties/2026-09-28-jaloux-v3.png

Le bol de pop-corn, la patere, le plaid jaune miel, la chemise en jean et le chat tigre doivent se retrouver d'une image a l'autre : c'est ce qui prouve que c'est la meme soiree.

CADRAGE — PLAN MOYEN, ni large ni zoome.
- Les sujets occupent environ la MOITIE de la hauteur de l'image.
- On voit le chat EN ENTIER et les personnages au moins jusqu'a la taille. Jamais un gros plan sur une tete.
- On reconnait le lieu : le dos du canape, la table basse, le tapis, la porte et sa patere.
- AUCUNE BANDE VIDE, l'image est composee jusqu'aux quatre bords.
- Prevois UNE ZONE CALME (pan de mur uni au-dessus du canape ou a cote de la porte) ou une bulle pourra se poser, et dis ou elle est.

DECOR — dessine a plat, dans le style des references. Pas de rendu photographique, pas de texture photo. Interieur seul : aucune fenetre ouverte sur l'exterieur, aucun ciel, pas d'ecran de television allume.

Interdits : aucun visage d'homme visible (les deux hommes toujours de dos ou de trois quarts arriere), aucune femme, aucun texte ni lettre ni logo dans l'image (ni sur le bol, ni sur un objet), un seul chat, aucun sac de transport, carre 1:1.

A cote de chaque PNG, ecris <meme nom>.meta.json — des ANCRAGES, pas des decisions :
{"tete": [x, y], "tete_chat": [x, y], "bulle": [x, y]}
  "tete"      = la tete du personnage blond
  "tete_chat" = la tete du chat
  "bulle"     = un emplacement libre A MOINS DE 0,22 de l'une des deux tetes, ni sur le chat, ni sur un personnage.

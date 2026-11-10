Tu es dans le vault Ecom Brain. Publication Instagram du jour pour le compte le_sac_chat.

Lis d'abord, dans cet ordre :
- Niches/le-sac-chat/refs-dessins/ (les 9 dessins de reference du compte modele)
- Niches/le-sac-chat/exemples/2026-09-11-format-valide/ (la serie validee par Raji)
- Niches/le-sac-chat/README — comment le robot utilise cette banque.md

Niches/le-sac-chat/exemples/2026-09-11-format-valide/ est une reference de RENDU : trait, aplats, palette, niveau de finition, ecart humain simple / chat detaille, cadrage en plan moyen. Ce n'est PAS une reference de decor. Le lieu se choisit d'apres la scene ci-dessous.

Un carrousel raconte UNE HISTOIRE EN 3 TEMPS AVEC UNE CHUTE : l'image 2 se passe APRES la 1, l'image 3 APRES la 2, et a la fin QUELQUE CHOSE A BASCULE. Sans texte, le lecteur doit comprendre la progression et sourire a la fin.

Meme personnage, meme chat, meme palette sur les trois. Le personnage : un jeune homme BLOND AUX YEUX BLEUS, dessine a plat, traits simples et doux, t-shirt bleu marine et pantalon de jogging gris sur les trois images, TOUJOURS DE DOS ou de trois quarts arriere, aucun visage visible. Le chat : UN SEUL chat, un chat adulte gris-bleu uni aux yeux cuivres, type chartreux, BIEN ROND (un peu enrobe, ventre qui s'arrondit, sans caricature), rendu plus detaille que l'humain.

L'histoire : le veterinaire a trouve le chat un peu trop rond. Le soir meme, l'homme le met au regime tres serieusement... puis c'est lui qui finit le paquet de biscuits sur le canape, sous le regard du chat.

LE DECOR DU JOUR : une petite cuisine d'appartement le soir (images 1 et 2), puis le coin salon juste a cote (image 3). Carrelage ou lino au sol, plan de travail en bois clair, quelques placards, une plante, un torchon. Salon : un canape en tissu moutarde ou terracotta, un plaid, une lampe.

Le fil rouge (objet temoin) : UN GRAND PAQUET DE BISCUITS de couleur jaune vif, SANS AUCUNE ECRITURE NI LOGO dessus. Il change d'etat d'une image a l'autre : ferme sur le plan de travail, puis sous le bras de l'homme, puis ouvert et presque vide sur son ventre.

Ce qui bascule entre la 1 et la 3 : celui qui impose le regime devient celui qu'on juge. A la fin c'est le chat, droit comme un juge, qui regarde l'humain se goinfrer.

IMAGE 1 — Le soir, dans la cuisine, lumiere chaude. L'homme est debout de dos au plan de travail, penche avec beaucoup de serieux sur une petite balance de cuisine grise : il y verse les croquettes une par une avec une cuillere doseuse. Sur le plan de travail, a cote de lui, le grand paquet de biscuits jaune, encore ferme. Le chat, assis par terre a ses pieds, la tete levee vers la balance, plein d'espoir. Une gamelle vide par terre a cote du chat.
→ Niches/le-sac-chat/sorties/2026-09-26-regime-v1.png

IMAGE 2 — Un peu plus tard, meme cuisine. La gamelle posee au sol ne contient qu'une toute petite poignee de croquettes. Le chat est assis devant la gamelle, bien rond, et il tourne la tete vers l'homme, outre, les oreilles un peu en arriere. L'homme, de dos, quitte la cuisine vers le salon, le paquet de biscuits jaune coince sous le bras. La balance est restee sur le plan de travail.
→ Niches/le-sac-chat/sorties/2026-09-26-regime-v2.png

IMAGE 3 — Encore plus tard, dans le salon. L'homme est affale dans le canape, vu de trois quarts arriere depuis le cote du canape : on voit sa nuque et ses cheveux blonds, son bras, et sur son ventre le paquet de biscuits jaune OUVERT et presque vide, des miettes sur son t-shirt bleu marine, un biscuit a la main. Le chat, bien rond, est assis sur l'accoudoir juste a cote de lui, tres droit, et le fixe longuement d'un regard de juge. Le chat en entier, bien visible.
→ Niches/le-sac-chat/sorties/2026-09-26-regime-v3.png

Le paquet de biscuits jaune, le t-shirt bleu marine et le chat gris-bleu doivent se retrouver d'une image a l'autre : c'est ce qui prouve que c'est la meme soiree.

CADRAGE — PLAN MOYEN, ni large ni zoome.
- Les sujets occupent environ la MOITIE de la hauteur de l'image.
- On voit le chat EN ENTIER et le personnage au moins jusqu'a la taille. Jamais un gros plan sur une tete.
- On reconnait le lieu : un bout de plan de travail, de sol, de placard ; puis le canape, la lampe.
- AUCUNE BANDE VIDE, l'image est composee jusqu'aux quatre bords.
- Prevois UNE ZONE CALME (mur, placard uni, mur au-dessus du canape) ou une bulle pourra se poser, et dis ou elle est.

DECOR — dessine a plat, dans le style des references. Pas de rendu photographique, pas de texture photo. Interieur seul : aucune fenetre ouverte sur l'exterieur, aucun ciel.

Interdits : aucun visage d'homme visible, aucune femme, aucun texte ni lettre ni logo dans l'image (ni sur le paquet, ni sur la balance, ni sur la gamelle), un seul chat, aucun sac de transport, carre 1:1.

A cote de chaque PNG, ecris <meme nom>.meta.json — des ANCRAGES, pas des decisions :
{"tete": [x, y], "tete_chat": [x, y], "bulle": [x, y]}
  "tete"      = la tete du personnage humain
  "tete_chat" = la tete du chat
  "bulle"     = un emplacement libre A MOINS DE 0,22 de l'une des deux tetes, ni sur le chat, ni sur le personnage.

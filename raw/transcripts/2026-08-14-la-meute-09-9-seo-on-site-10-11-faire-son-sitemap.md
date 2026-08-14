---
type: transcript
title: "11. Faire son sitemap"
cours: "9 - SEO ON-SITE"
source: "Skool — La Meute"
source_url: "https://www.skool.com/la-meute/classroom/555b660d?md=9c877d553d3d45a5a14e8107a08f83c8"
duree: 00:06:50
capture: 2026-08-14
methode: whisper (whisper-large-v3-turbo) + 19 images cles
mots: 1529
tags: [ecom, raw, transcript, la-meute]
---

# 11. Faire son sitemap

> 9 - SEO ON-SITE · leçon 10 · 00:06:50

> [!note] Couche visuelle — 19 images cles dans `raw/skool-la-meute/frames/la-meute-09-9-seo-on-site-10-11-faire-son-sitemap/`
> Non encore decrites : la lecture des gestes et des valeurs saisies se fait a l'ingest, module par module.
**[00:00:00]** Assalamu alaikum wa rahmatullah wa barakatuh, j'espère que tu vas bien, Nouvelle vidéo, cette fois-ci on va essayer de parler du sitemap, Inch'Allah. Donc en quoi ça consiste ? Alors le sitemap HTML, donc pourquoi est-ce qu'on précise HTML ? C'est parce qu'il existe deux types de sitemap. Alors il y a le sitemap XML et le sitemap HTML. La différence entre les deux, c'est que le sitemap XML, c'est un sitemap qui est généré automatiquement.

**[00:00:26]** Ne vous inquiétez pas, j'ai conscience que vous ne savez pas encore ce qu'est un sitemap. Je vous explique juste la distinction entre les deux. Donc il y en a un qui est généré automatiquement et un second que l'on va générer nous-mêmes, Inch'Allah. Alors donc un sitemap, c'est quoi ? C'est une page sur laquelle on va référencer toutes les pages disponibles sur notre site internet. Ok ? L'intérêt c'est quoi ? C'est que c'est pour le crawler de Google.

**[00:00:42]** Lui, il va arriver sur cette page, il va voir toutes les URL et il va toutes les parcourir une par une. Deuxième intérêt, c'est que ça permet de ne pas avoir de page isolée. C'est-à-dire qu'en fait, si vous créez une page, mais que ni votre page d'accueil fait un lien vers elle, ni votre page collection, ni votre page produit, que personne ne fait le lien vers elle, c'est une page qui sera invisible aux yeux du bot de Google.

**[00:01:04]** Ok ? Donc c'est là qu'est tout l'intérêt du sitemap, c'est que si par mégarde cela arrive, et bien votre sitemap viendra vous sauver la mise. Donc le sitemap XML, je peux vous montrer un petit peu à quoi ça ressemble. Je m'aperçois que j'ai oublié de vous montrer le diaporama, c'est pas très grave, donc le voici. On va voir ensemble à quoi ressemble un sitemap XML. Pour pouvoir consulter le sitemap XML d'un site, vous faites sac.

**[00:01:25]** Donc là, pour l'exemple, sac-cabine slash sitemap.xml. Donc c'est pas forcément le plus utile pour vous. Et donc là, en fait, ça vous redirige vers les différents sitemaps. Donc il y a un sitemap qui a été créé pour les produits, un autre pour les pages, un autre pour les collections, et enfin un pour les blogs. Donc si par exemple, moi, mon objectif, c'est de scraper, donc récupérer toutes ces pages produits, je peux faire ça.

**[00:01:47]** Et voilà. Donc là, vous voyez, il y a des liens vers tous les produits. Donc ça, c'est un fichier qui est généré automatiquement. Si vous avez un site, vous verrez, il est disponible sur votre site aussi. Il n'y a pas de mal. Au contraire, c'est une très bonne pratique pour le SEO. Donc ça, on garde, alhamdoulilah. Sauf que nous, ce qu'on veut, c'est pas un sitemap XML. On l'a dit, il est généré automatiquement. Nous, ce qu'on veut, c'est un sitemap HTML.

**[00:02:05]** Donc celui-ci, on va devoir le générer nous-mêmes. On va développer une page spécifiquement pour ce besoin. Donc on se retrouve sur un site brouillon. C'est juste pour vous montrer, Inch'Allah. Si vous allez ici dans le plan du site, en général, le lien vers le sitemap, on va le mettre dans le footer. Et bien là, vous avez, comme vous le voyez, la liste de toutes les collections, tous les produits et tous les articles de blog.

**[00:02:23]** Donc maintenant, concrètement, comment est-ce qu'on fait pour faire cette page de sitemap ? Vous allez vous rendre sur Shopify. Avant de faire quoi que ce soit, prenez toujours la bonne habitude de dupliquer votre thème. Donc ce que vous pouvez faire, c'est le dupliquer fréquemment et le nommer en fonction de la date du jour. Donc là, on est le 13 novembre 2025. Je le duplique, je le nomme 13 novembre 2025. Comme ça, ça vous permettra d'éviter, si vous faites des erreurs dans le développement, de tout perdre.

**[00:02:45]** Parce que si vous modifiez la ligne qu'il ne fallait pas et que vous n'arrivez pas à retrouver votre erreur, c'est possible qu'en fait, ça... Pardonnez-moi, mais ça fout en l'air, entre guillemets, votre thème, votre site et que vous recommenciez. Donc toujours dupliquer. Mais par contre, lorsque vous développez quelque chose, développez-le bien sur le thème en ligne. Sinon, vous n'allez pas voir vos modifications. Ok ?

**[00:03:04]** Donc, vous dupliquez. Et une fois que vous avez dupliqué, vous allez ici dans modifier le code. Donc, on se retrouve dans la partie codage, dans la partie backend de Shopify. Je vous avoue que le design change tous les trois jours. Donc là, pour l'instant, ça ressemble à ça. Il n'y a pas longtemps, c'était mieux. Mais bon, Inchallah. Donc, une fois que vous vous retrouvez ici, vous venez là, vous déroulez templates et vous venez créer un nouveau fichier, comme vous le voyez ici.

**[00:03:29]** Nouveau fichier et vous l'appelez page.sitemap.liquid. Alors, le liquid, c'est quoi ? C'est tout simplement le langage de programmation de Shopify. Mais normalement, ça, je vous l'ai déjà expliqué. Et donc, une fois que ce fichier est bien créé, vous venez coller ce bout de texte que je vous mettrai dans la description, Inchallah. Vous enregistrez. Vous fermez. Une fois que ça, c'est fait, on vient dans section, on crée un nouveau fichier et lui, on l'appelle sitemap.liquid.

**[00:03:54]** Et de même, lorsque vous avez bien créé votre fichier, vous regardez dans la description, je vous ai donné le code à coller et voilà. Donc là, on vient de créer la page et la section sitemap. Maintenant, on va pouvoir faire un lien vers cette page et voir à quoi elle ressemble. Pour ce faire, on commence par sortir d'ici. On retourne sur le dashboard Shopify, puis on va aller directement dans page. Une fois que vous êtes ici, vous faites ajouter une page.

**[00:04:17]** Vous pouvez l'appeler plan du site, par exemple. Vous la mettez bien en visible. Le modèle, vous pourrez désormais sélectionner sitemap. Si vous avez envie de mettre du contenu, vous pouvez. Mets la description, vous pouvez. Et vous n'avez rien d'autre à faire. Donc là, vous créez la page avec le modèle sitemap et tout sera bon. On rafraîchit la page. On voit que le plan du site est bien là. Et donc, une fois que ça s'est terminé, vous venez ici.

**[00:04:41]** Vous pouvez voir à quoi ressemble la page en faisant votre nom de domaine. Slash pages, slash l'URL. Donc nous, on avait mis plan du site. Et voilà à quoi ressemble notre sitemap. Donc là, en vrai, c'est parfait. Vous pouvez tester. Par contre, on peut voir qu'il y a un problème avec les articles de blog. Ils ne s'affichent pas. Ça va dépendre des personnes. Pour certains, ça fonctionnera directement. Et pour d'autres, la configuration par défaut que j'ai préparée ne sera pas suffisante.

**[00:05:05]** Si vous avez un problème, vous venez ici. Vous faites personnaliser. On vient chercher la page du sitemap. Et donc, on clique ici tout simplement sur plan du site. Et vous voyez ici, donc, identifiant du blog, exemple, info. Donc, parce que par défaut, ce sera info. Si jamais, comme moi, vous avez changé. Pas forcément de commentaire à faire. Vous avez changé, pas changé. En vrai, c'est pas grand chose qui change. Juste le nom dans l'URL, ça peut faire plus propre.

**[00:05:29]** Vous pouvez venir ici. Vous faites tout afficher. Ou bien, vous cliquez sur un blog. Et vous sélectionnez. Donc, ça, en fait, ça va être le titre de la page blog. Et si vous cliquez directement sur un blog, c'est pareil. Vous voyez blog, slash, le nom. Et ensuite, le titre du blog. Ok. On retourne sur Shopify. Ctrl V. Donc, on colle l'URL du blog. Et là, tout de suite, ça fonctionne beaucoup mieux. Alhamdoulilah. Donc, maintenant, notre page est prête.

**[00:05:54]** C'est parfait. Mais on a un problème. C'est qu'on ne fait pas de lien vers elle. Donc, pour pouvoir faire ça, on va aller ici dans contenu, menu. Et donc là, normalement, vous avez déjà votre menu principal. Je ne sais pas si vous avez préparé votre menu pour le footer. Si oui, tant mieux. Vous allez dessus directement. Sinon, vous faites créer un menu. Tout ça, tout ça. Et vous venez. Donc, moi, personnellement, je ne sais pas où je l'ai mis.

**[00:06:14]** Donc, je vais le mettre dans menu information. Et je vais venir créer un nouveau libellé. Plan du site. Je vais le lier vers la page. Plan du site. Tout simplement. Nickel. On peut le laisser en bas. Ou bien, vous le mettez où vous voulez. Comme bon vous semble. Et maintenant, si je rafraîchis. Ça peut demander un peu d'attente. On verra ici. Plan du site. Qui redirige bien vers la bonne page. Avec les blogs qui fonctionnent.

**[00:06:36]** Et donc, cette page-là, vous n'avez rien de plus à faire. Rien de moins à faire. Tout simplement, vous la laissez dans votre footer. Et le bot de Google l'utilisera pour pouvoir avoir accès à toutes vos pages. Inch'Allah. Voilà qu'Allah vous facilite. Et on se retrouve pour une prochaine vidéo.

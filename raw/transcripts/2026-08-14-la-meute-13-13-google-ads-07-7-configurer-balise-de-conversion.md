---
type: transcript
title: "7. Configurer Balise de Conversion"
cours: "13 - Google Ads"
source: "Skool — La Meute"
source_url: "https://www.skool.com/la-meute/classroom/5886e88f?md=872b52b58a6549328275014ce6519966"
duree: 00:07:33
capture: 2026-08-14
methode: whisper (whisper-large-v3-turbo) + 25 images cles
mots: 1547
tags: [ecom, raw, transcript, la-meute]
---

# 7. Configurer Balise de Conversion

> 13 - Google Ads · leçon 7 · 00:07:33

> [!note] Couche visuelle — 25 images cles dans `raw/skool-la-meute/frames/la-meute-13-13-google-ads-07-7-configurer-balise-de-conversion/`
> Non encore decrites : la lecture des gestes et des valeurs saisies se fait a l'ingest, module par module.
**[00:00:00]** Ok du coup vidéo comment installer une balise de conversion sur Google Ads, vidéo importante, très importante même parce que c'est une étape primordiale du coup pour la réussite de vos campagnes. Une balise mal installée c'est une balise qui remonte de mauvaises informations donc Google Ads en fait il s'optimise mal et même pour vous vous comprenez pas ce qui se passe vu que vous n'avez pas la bonne data. Donc vidéo vidéo très très très importante donc pour installer une balise de conversion sur Google Ads il va falloir que vous allez sur Shopify du coup le tableau de bord vous allez dans les paramètres vous allez dans événement client et vous allez faire ajouter un pixel personnalisé donc là on va l'appeler achat-6 gtm et on va faire ajouter le

**[00:00:29]** pixel. Là tout ce que vous avez ici vous allez le supprimer vous allez ouvrir le document que je vous ai transmis vous allez faire copier et vous allez faire coller. Voilà là il n'y a absolument rien à changer si ce n'est la dixième ligne donc en gros c'est cette partie là qu'il va falloir changer gtm-6 xxx du coup en fait il va falloir la remplacer du coup par l'identifiant que vous avez directement sur votre Google Tag Manager.

**[00:01:08]** Donc en gros là ce qu'on va faire c'est qu'on va aller directement sur Google vous allez écrire Google Tag Manager et vous allez vous créer un compte. A partir du moment où vous allez arriver sur cette étape là vous allez créer un compte vous allez mettre le nom du compte donc en gros là c'est sa cabine. le pays c'est la France on va mettre le lien du site on fait copier on fait coller on en aime. le HTTPS plus le sage à la fin donc la plateforme c'est bien web et on fait créer.

**[00:01:38]** On fait j'accepte également les conditions relatives au traitement et on fait oui. là ça va se créer ok à cette étape là quand vous arrivez à cette étape là vous la skippez vous installez pas là du coup vous installez pas ce que vous demande Google Tag Manager. L'information qui va nous intéresser c'est celle ci donc en gros c'est gtm pg 3 4 4 etc etc. Donc en gros vous allez copier cet identifiant là il est propre à chacun il est propre à chaque compte.

**[00:02:06]** Vous allez le copier vous allez retourner sur le bout de code qu'on a mis sur Shopify et en fait on va le coller. Là il va revenir à la ligne on fait juste un supprimer et il va revenir du coup à la bonne ligne qui est la dixième. Quand vous avez fait ça vous touchez plus à la rien vous faites enregistrer et vous faites connecter. Là encore connecter. Ok cette étape là elle est finie on va plus revenir dessus elle est terminée.

**[00:02:32]** Là maintenant ce qu'on va faire c'est qu'on va aller directement sur Google Ads on va aller dans objectif conversion récapitulatif. Ça charge un peu ok quand vous arrivez sur le récapitulatif de conversion vous allez voir que là par exemple vu que je suis sur le site du coup de sa cabine on voit qu'il y a déjà des balises de conversion. Vous dans l'idéal vu que c'est un compte neuf il faut bien vérifier que vous n'ayez pas d'achat et si vous avez des achats il faut bien vérifier à tout supprimer.

**[00:03:01]** Là dans ce cas là je vais pas le faire parce que c'est un compte qui tourne déjà ou en gros on utilise déjà une base de conversion. Mais dans votre cas vous pensez à bien le faire. Ok donc là par exemple on voit qu'il y a des balises on les laisse là c'est pour le compte test et là ce qu'on va faire c'est qu'on va créer une action de conversion. Nous ce qu'on veut c'est traquer de l'achat on veut pas l'inscription on veut pas d'élite par téléphone donc on va faire achat on va faire ajouter des actions de conversion.

**[00:03:29]** On sélectionne bien le lien du site si vous l'avez pas vous allez voir que ça va vous proposer de mettre du coup le lien de votre site vous mettez le lien de votre site et normalement vous n'êtes pas censé avoir de soucis. Donc là on va faire configurer manuellement avec du code, paramètre de conversion. Là ce qu'on va faire là on change rien optimisation des actions on change pas. Nom de conversion on va juste mettre moi je sais que j'aime bien mettre Hagt1 pour garder une cohérence.

**[00:03:52]** Donc là on change le nom de la conversion. La valeur là très important vous laissez tel quel parce qu'en gros si vous cochez la première en gros ça dit quoi google ça dit que en gros pour chaque vente vous voulez traquer 1€ ou en fait selon la valeur que vous mettez ici. Nous c'est pas ce qu'on veut si la personne fait une vente du coup de 30 euros on veut traquer 30 euros. Si la personne fait une vente de 80 euros on veut traquer 80 euros.

**[00:04:11]** En fait on veut que chaque conversion soit différente selon ce qu'a dépensé le client du coup sur votre site. Et ensuite vous touchez à absolument rien vous faites ok enregistrer et continuer. Voilà et quand vous arrivez à cette étape là vous descendez un peu. Donc là on nous propose trois choses configurer avec une balise google, envoyer les instructions par mail à votre axe. Je sais pas ce qui est écrit là bref on s'en fout.

**[00:04:36]** Et là utiliser google tag manager nous c'est ce qui va nous intéresser. Cette page là on va la garder ouverte on la ferme pas. Là ce qu'on va faire c'est qu'on va aller directement sur google tag manager. On va aller sur admin. Et on va importer un conteneur. En fait c'est un conteneur c'est un conteneur que je vais vous mettre à disposition. C'est un conteneur qui va vous créer toutes les balises de conversion. Tous les déclencheurs toutes les variables etc.

**[00:04:58]** C'est un gain de temps que je vous donne. C'est un conteneur que je vous mets à disposition. Donc utilisez le parce qu'en fait c'est un gros concrètement c'est un gain de temps incroyable. Parce que sinon tout ça il aurait fallu le faire à la main. Voilà le conteneur est là. Donc là vous voyez que vous avez bien les déclencheurs, les variables, les balises etc. En fait ajouter à l'espace de travail. Et en gros là c'est bon.

**[00:05:20]** Là vous voyez qu'on a bien trois balises de conversion. On a bien des déclencheurs. Et on a bien des variables. Nous ce qui va nous intéresser c'est d'aller directement sur les balises. Donc voilà juste ici. On va cliquer sur suivi des conversions Google Ads. Et en gros là on voit qu'on a un message d'erreur. C'est normal. Pourquoi ? Parce qu'en fait le conversion ID qu'on a ici c'est pas le bon. conversion ID de notre compte Google Ads.

**[00:05:43]** En fait celui-ci il est propre à chacun. Donc en gros on va cliquer dessus. On va supprimer le conversion ID. On va retourner sur Google Ads. Et en fait le conversion ID c'est ce qu'on appelle du coup l'identifiant de conversion. Donc là vous copiez le vôtre. Et vous le collez. Là ça va vous mettre un message d'erreur. C'est normal aucune balise Google n'a été trouvée. Donc cliquez juste sur créer une balise. Vous touchez absolument à rien.

**[00:06:07]** Vous faites enregistrer. Et vous faites. Et là on va supprimer le conversion label aussi pareil. Il va falloir le renseigner. Donc là le conversion label est juste ici. Vous copiez bien tout. Google Tag Manager. On fait coller. Et on fait enregistrer. On touche absolument à rien d'autre. S'il vous plaît les gars. Donc là on va enregistrer. Et là on va faire la même chose pour le remarketing. Donc là hop. On va mettre le conversion label.

**[00:06:36]** Et on va changer l'identifiant de conversion. Là normal quand on va changer l'identifiant de conversion. La balise Google a bien été détectée. C'est normal. Là on fait enregistrer. Et là c'est bon. Là vous avez absolument un tracking qui est parfait. Il manque juste une dernière étape. Ça va être d'envoyer. De publier. Continuer. Et vous touchez absolument à rien. Là c'est bon. Là vous avez une balise de conversion.

**[00:07:03]** Qui est très bien installée. Elle est OP. Vous allez remonter toutes les bonnes informations. Le remarketing aussi il est bien installé. Là il va juste falloir aller sur Google. Faire terminer. Et c'est bon. Là vous avez une balise de conversion qui est fonctionnelle. Qui est gratuite. Vous n'allez pas devoir passer par TrackBik et Payang. Ou en fait on n'a qu'à n'est c'est gratuit. Là c'est gratuit. Ça remonte bien toutes les informations.

**[00:07:23]** C'est fonctionnel et ça dure dans le temps. Donc voilà. C'est tout pour la vidéo. Du coup comment créer une balise de conversion sur Google Ads. Et on se retrouve pour la prochaine vidéo. Ciao !

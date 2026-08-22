---
type: transcript
title: "D- Installer Google Consent Mode V2 sur shopify"
cours: "module-04"
source: "Skool — EcomBoss"
source_url: "https://www.skool.com/ecom-boss-7033/classroom/12754e8f?md=29810bd4908141b0944c97ec33799cd3"
duree: 00:10:58
capture: 2026-08-16
methode: "mlx-whisper-large-v3-turbo + diarisation"
mots: 1494
tags: [ecom, raw, transcript, ecom-boss]
---

# D- Installer Google Consent Mode V2 sur shopify

> EcomBoss · module-04 · 00:10:58

**[00:00:00]** Donc à cette étape, on a installé un suivi des conversions sur Google Ads, on a testé nos différentes balises de suivi des conversions, ça fonctionne. Maintenant, il manque une étape cruciale pour pouvoir faire remonter toute la donnée de manière fiable sur Google. C'est tout simplement de passer par un partenaire de cookie qui soit Google Consent Mode V2. Qu'est-ce que c'est concrètement ? Si vous n'avez pas un partenaire Google Consent Mode V2 en Union Européenne, Google ne pourra pas utiliser l'entièreté de la donnée que vous allez lui faire remonter.

**[00:00:32]** Donc ça va être vraiment crucial pour avoir un bon tracking d'installer ce fameux Google Consent Mode V2. Et donc il va falloir passer par un partenaire de cookie qui ait cette certification en quelque sorte. Donc ici, on va voir l'installation avec Consentic, mais il en existe d'autres. L'avantage de Consentic et de ce que je vais vous montrer ici, c'est que c'est à ma connaissance la seule application qui permet de le faire gratuitement.

**[00:01:00]** Donc avant toute chose, moi je vous recommande d'installer le plugin Consent Mode Inspector by InfoTrust. Je pourrais vous mettre le lien en dessous de la vidéo, mais sinon vous recherchez juste l'extension et vous installez. Ça va nous permettre de voir ce qui se passe. Donc ici, je vais juste charger le site avec la version, le bandeau cookie.

**[00:01:28]** Et donc ici, si j'active l'extension, on peut voir que par défaut, tout est au vert. Et ça, en Union Européenne, c'est une mauvaise configuration. L'état par défaut, ça doit être en refusé. Et une fois qu'on accepte, ça doit être en vert. Mais dans l'état, on n'est pas conforme et donc Google ne pourra pas utiliser toute la donnée qu'on va lui faire remonter. Si je prends une grande entreprise, j'ai joué Club en tête.

**[00:01:57]** Et qu'on regarde leur consentement, eux, ils ont la bonne configuration. Donc ici, au niveau des quatre premiers, ils sont bien en rouge. Et c'est une fois que je vais accepter que ça va passer en vert. C'est ce qu'on recherche à faire pour pouvoir être conforme. Donc comment est-ce qu'on fait ? Eh bien, on va venir installer le plugin Consentic. Donc ici, je vais rechercher Consentic avec un K.

**[00:02:25]** Et on va aller le rechercher sur le Shopify App Store. Et donc ici, comme vous pouvez voir, c'est, à ma connaissance, la seule qui, en version gratuite, permet d'avoir le mode de consentement Google Consent mode vidéo. Donc ici, on va l'installer. Et on va faire Installer.

**[00:02:52]** Je vais pouvoir fermer la page d'avant. Donc une fois que c'est installé, je vais pouvoir laisser cocher tous les pays. Et je vais faire Suivant. Ici, on va pouvoir laisser cocher Bannière simple. On va la mettre en flottant. Et on va la mettre au centre. C'est important de faire cette configuration-là. Parce que si le bandeau cookie ne prend pas assez de place,

**[00:03:19]** il y a un risque que les visiteurs n'interagissent pas. Ils vont scroller sur le site sans interagir avec la bannière. Et donc, on ne pourra pas les traquer. Ici, on va pouvoir personnaliser les couleurs. On le fera par la suite. Je vais pouvoir faire Suivant. Donc ici, moi, je vous recommande de mettre Accepté et Préférences pour avoir un maximum de personnes qui vont appuyer sur le bouton Accepté.

**[00:03:48]** Puisqu'ils vont avoir la flemme d'aller dans Gérer les Préférences, Découcher. Et on aura plus de taux d'acceptation. Ici, en langue, je vais mettre Français. French. Et donc ici, moi, je vous recommande de travailler un petit peu les textes pour avoir quelque chose d'un peu plus sexy au niveau du bandeau cookie. Nous utilisons des cookies à des fins d'analyse.

**[00:04:15]** On pourrait mettre une phrase avec cookie. Et par exemple, nous utilisons les cookies. Alors, en plus, c'est pas là qu'il fallait le mettre.

**[00:04:49]** Ok. C'est ici le titre. Et ici, de manière générale, vous pouvez tout modifier. Ici, on pourrait mettre Consulter notre politique de cookie. Accepté. Gérer vos préférences. Et de toute manière, ici, à vous de voir un petit peu. Vous pouvez le personnaliser avec votre niche en disant, afin de vous recommander les meilleurs horloges, nous utilisons les cookies.

**[00:05:23]** Bref, à vous de modifier et de personnaliser ce texte-là, tout en restant dans la légalité. Donc, n'hésitez pas à utiliser l'IA en disant de rendre le message de manière correcte. Et tout en restant dans la légalité. Une fois qu'on a personnalisé cette partie-là, on va juste devoir activer le plugin sur notre thème. Donc ici, de le cocher.

**[00:05:49]** Et ensuite, on va pouvoir faire Enregistrer. Une fois que c'est fait, on peut faire Suivant. Ici, à cette étape-là, vous pouvez tout simplement continuer avec le plan gratuit. Il suffira amplement. Parfait. Donc là, l'extension est installée. Alors, je peux venir modifier dans la partie paramètres tout ce qu'on a fait juste avant.

**[00:06:17]** On peut aller un peu plus loin avec les couleurs. Notamment ici, le bouton préférence. Je peux mettre un arrière-plan en blanc et un texte. Je vais juste récupérer la couleur de mon site. C'est du 20. Donc voilà, comme ça, le bouton à accepter sera plus mis en avant encore.

**[00:06:43]** On peut jouer un peu sur l'UX également. Et une fois que c'est fait, on peut enregistrer. Donc là, à cette étape-là, c'est bien. On passe donc maintenant par Consentic. Un petit réglage à faire juste avant. C'est bien de retirer le bandeau cookie natif de Shopify. Sinon, en fait, on va avoir un doublon de bandeaux.

**[00:07:12]** On va avoir deux bandeaux cookies. Donc ici, il faut tout simplement supprimer la bannière concernant les cookies. Et enfin la supprimer. Donc là, si je rafraîchis la page. Je ne sais pas pourquoi ça me le remet. Oui, c'est parce que ça prévisualise la bannière. Voilà, il n'y aura qu'une seule bannière cookie. C'est beaucoup mieux. Et donc, on peut voir que le bouton à accepter est plus mis en avant.

**[00:07:40]** Donc ça, c'est la première étape. Ensuite, il va falloir qu'on active ce fameux Google ConsentMode V2. Et donc là, il va falloir aller dans intégration. Ici, dans intégration, on retrouve la fameuse configuration. Donc ici, il faut l'activer. On va faire ici pas de Google Tag Manager. On va l'installer manuellement. Et ici, moi, je vous recommande de cocher ces deux options

**[00:08:07]** qui permettront de faire en sorte que si quelqu'un refuse les cookies, eh bien, vous allez les traquer au niveau de l'URL. Une fois que c'est fait, il faut juste enregistrer. Parce que du coup, le code va se mettre à jour. Pour être sûr, je vais bien rafraîchir la page. Impeccable. Et ensuite, je vais venir copier ce code. Et il va falloir se rendre dans le theme.liquid.

**[00:08:33]** Donc là, il nous met un raccourci. On va attendre que ça charge. Et ici, je vais pouvoir me rendre... Je suis déjà dans le theme.liquid. Et donc, l'idée, c'est vraiment de mettre le plus haut possible, en dessous de la balise head, le fameux code. Donc, je vais le mettre juste ici. Et on va pouvoir faire sauvegarder.

**[00:08:59]** Alors ici, il me demande le code. Je vais juste saisir mon code. Parfait. Donc, je vais enregistrer. Et donc là, on est bon. Donc, si j'enregistre, maintenant, je vais venir tester les cookies. On peut voir que donc, étapes par défaut,

**[00:09:24]** tout étant refusé. Et si je fais accepter, et bien maintenant, tout passe au vert. Le concept mode est donc activé. Google Ads va pouvoir traquer nos conversions. Alors, il reste juste une dernière petite étape. Ça va être de rajouter également ce script au niveau du checkout Shopify. Donc, pour ce faire, il reste juste cette dernière étape. Donc ici, on peut cliquer sur voir cette directive.

**[00:09:50]** Et juste en bas, on va avoir un code à venir copier. Donc, comment est-ce qu'on fait pour l'activer sur la page de paiement ? Et on va se rendre sur le Shopify. Hop, je vais me décaler une nouvelle fois. On va cliquer sur paramètres. Je vais pouvoir redescendre. On va aller dans événements clients. Juste ici, on va faire ajouter un pixel personnalisé. Nom du pixel, ça n'a pas d'importance, mais on va l'appeler consentic.

**[00:10:18]** Consent mode V2 pour tout simplement le retrouver facilement. Ici, on va pouvoir tout enlever. Au niveau de la configuration et des autorisations, on va mettre non requis. Et en vente de données, on va cocher les données collectées ne sont pas considérées comme une vente de données. Ici, je vais pouvoir récupérer le code donné par consentic. Je vais pouvoir également le coller. Juste ici.

**[00:10:44]** Et on va pouvoir faire enregistrer. Et donc, parfait. À cette étape, on a bien installé consentic. On est valide au niveau des cookies. On l'a fait sur notre boutique et également sur la partie de checkout. Google va pouvoir récupérer nos conversions et on va pouvoir optimiser nos campagnes avec cela.

---
type: transcript
title: "2. Configurer ses DNS & Numéro"
cours: "14 - Email Marketing"
source: "Skool — La Meute"
source_url: "https://www.skool.com/la-meute/classroom/8b8f99b3?md=73caadd64b6c45d19bfb77d46fa975fa"
duree: 00:07:42
capture: 2026-08-14
methode: whisper (whisper-large-v3-turbo)
mots: 1856
tags: [ecom, raw, transcript, la-meute]
---

# 2. Configurer ses DNS & Numéro

> 14 - Email Marketing · leçon 2 · 00:07:42
**[00:00:00]** Salut les amis, j'espère que vous allez bien, on se retrouve pour un nouveau module où on va encore aborder les mêmes sujets mais cette fois-ci d'un point de vue technique. Ce qu'on va voir aujourd'hui c'est toujours de l'email marketing, toujours du WhatsApp, mais cette fois la configuration de votre numéro WhatsApp, parce que si vous voulez envoyer des messages, forcément c'est depuis un numéro, et également la configuration DNS à faire pour les emails.

**[00:00:19]** Alors attention je sais que ça peut faire un petit peu peur, DNS je sais pas ce que c'est, j'ai jamais entendu, mais ne vous inquiétez pas, le but c'est pas qu'on devienne des spécialistes, mais en tant qu'e-commerçant c'est juste qu'on maîtrise un petit peu tous les pendants de l'e-commerce. Donc sans plus attendre, comme vous l'avez vu on était sur le dashboard Clavio, que maintenant vous maîtrisez un minimum, et ce qu'on va faire c'est qu'on va se diriger dans les paramètres.

**[00:00:37]** Une fois qu'on est dans les paramètres, donc là on a nos informations générales, et on a un onglet qui s'appelle Domaine. Et ce qu'on va faire en fait c'est qu'on va ajouter un domaine. Alors pourquoi ajouter un domaine me dirait-il ? En fait tout comme votre site internet il a un domaine dédié, pour envoyer des emails pardon, vous aurez besoin d'un domaine dédié, d'accord ? Et plutôt un sous-domaine. Par exemple votre boutique c'est www.boutique.fr, ce que vous allez faire c'est avoir un domaine email.boutique.fr, d'accord ?

**[00:01:04]** C'est le même domaine mais c'est un sous-domaine, d'accord ? Ça sert à quoi ? Pourquoi est-ce qu'on fait ça ? C'est pour avoir une meilleure délivrabilité, parce qu'aujourd'hui il y a plein plein de spams, plein plein de gens qui envoient des emails, d'accord ? Il n'y a pas forcément des gens bienveillants. Et le but pour Clavio, et même pas forcément pour Clavio en vérité, pour les différentes boîtes email, donc comme Outlook, comme Gmail, c'est de savoir si vous êtes un envoyeur de confiance ou non, d'accord ?

**[00:01:28]** Et si vous avez votre propre domaine, c'est comme si vous montriez patte blanche à Gmail, d'accord ? Donc ce qu'on fait, c'est qu'on ajoute le nom de notre domaine, cette fois-ci pas le sous-domaine, vraiment là vous mettez votre boutique sans le 3w, sans 3w plutôt. Donc par exemple là c'est le site de mon agence, donc nour-solutions.fr. Ensuite on clique sur Next le plus simplement du monde, on choisit un nom de sous-domaine, donc par exemple ici ça va être email, ne vous inquiétez pas, ça n'a aucune importance, d'accord ?

**[00:01:55]** Personne ne le verra. Donc si vous voulez mettre email, vous mettez email, vous mettez send, si vous voulez mettre send, vous mettez send, comme c'est expliqué ici, vraiment ça n'est pas important. Et on reste bien sûr sur Dynamics, comme c'est recommandé. On appuie ensuite sur Next, et là on va devoir ajouter les D-Mark Ricard. Pareil, pas besoin de comprendre vraiment ce que c'est les D-Mark Ricard, d'accord ? Dites-vous que c'est juste une manipulation pour que vos emails ne t'on pensent pas, tout simplement, il faut vous dire ça.

**[00:02:15]** Une fois qu'on arrive ici, on appuie tout simplement sur Next, on choisit son domaine provider, donc chez qui vous avez acheté votre nom de domaine, ça peut être Shopify, comme ça peut être Godaddy, comme ça peut être Cloudflare, comme ça peut être Hostinger, ça dépend vraiment de chez qui vous avez pris votre nom de domaine, et c'est pas vraiment important. S'il est marqué ici et vous le choisissez, sinon vous mettez Other.

**[00:02:31]** Moi c'est Younos, j'ai choisi Younos, donc maintenant je mets Next. Une fois que j'arrive sur cette étape-là, je vais avoir plein de choses à copier-coller, d'accord ? Et en fait, ces informations-là, il va falloir que je les copie-colle dans mon espace de mon hébergeur. Donc on va passer sur Younos tout de suite. Alors voilà, je suis sur mon espace Younos. Juste dites-vous quelque chose, si jamais vous n'avez pas Younos, que vous avez Hostinger, Godaddy ou peu importe, vous avez juste à suivre la documentation, d'accord ?

**[00:02:57]** Ou même contacter le SAV, ou même passer par une IA pour pouvoir avoir un tutoriel un peu plus précis. C'est la même chose qu'on va faire, c'est juste que les menus sont un poil différents selon l'hébergeur. Après, on ne peut pas forcément, nous de notre côté, faire un tuto par hébergeur parce qu'il y en a des dizaines, voire des centaines. Donc une fois qu'on est sur le menu de notre hébergeur, on va sur Domaine pour voir les noms de domaine qu'on a achetés.

**[00:03:19]** Ici, on va choisir notre nom de domaine. Donc normalement, on n'en avait qu'un, peut-être plusieurs si vous avez fait plusieurs essais. Moi, j'en ai un petit peu plus. Et vous allez aller dans l'onglet DNS. Et là, ce qu'on va voir, c'est qu'on a des enregistrements qui sont un peu similaires à ce qu'on a sur Clavio. Regardez, on est de retour sur Clavio. Et là, on a plein d'enregistrements. Et ces enregistrements-là, en fait, on va juste les ajouter.

**[00:03:36]** Donc là, par exemple, j'ai un enregistrement de type NS. Je sais que le nom de l'enregistrement, c'est email. Et la valeur, c'est ns1.clavio.com. Mais le plus bêtement du monde, ce que je vais faire, c'est quoi ? C'est que je vais ajouter un enregistrement. Je vais choisir NS, comme me dit Clavio. Et là, j'ai le nom. Le nom, on se rappelle que c'était email. Et derrière, j'ai le lien. D'accord ? Je viens le copier-coller.

**[00:03:59]** Je viens le coller. Et là, j'enregistre. OK ? Et vous faites ça cinq fois. Pour les cinq liens, vous le faites cinq fois. Une fois que vous l'avez fait cinq fois, alors attention, il y en a quatre en NS et il y en a deux en TXT. Tout comme j'ai choisi NS, vous choisirez TXT. Et ensuite, vous cliquez sur Verify. Alors là, je ne vais pas le faire parce que du coup, on l'a déjà fait de base. Mais c'est vraiment très, très simple.

**[00:04:19]** Comme vous l'avez vu, vous avez des enregistrements. Vous les ajoutez. Il y en a cinq. Il y en a six, pardon. Une fois que vous avez fait les six, vous cliquez sur Verify. Et là, vous aurez ce menu qui s'affiche. Donc, nous, on va faire Back, Back, Back. Et vous aurez, voilà, ici, le domaine qui est activé et qui est lié. Donc, c'est tout ce que vous avez à faire pour avoir des emails qui tombent, qui ne tombent pas en spam.

**[00:04:39]** Mais venez-le. On va maintenant passer au côté WhatsApp. Et ce qui est top avec WhatsApp, c'est qu'en vérité, le tuto va être très court. Tout simplement parce que l'équipe de Canal vous met à disposition quelqu'un qui va faire la configuration avec vous. Alors, pourquoi est-ce qu'ils font ça ? De un, parce qu'ils sont très gentils. Mais de deux, surtout, parce qu'en fait, Meta est un peu difficile en termes de configuration par rapport au numéro de téléphone.

**[00:05:00]** C'est-à-dire que potentiellement, si vous faites mal les choses, vous pouvez vous faire bannir, non pas votre business manager, mais plutôt votre... En fait, vous ne pourrez plus ajouter de numéro de téléphone sur votre business manager. Et en fait, une fois que ça, c'est KO, vous ne pourrez plus utiliser WhatsApp, si ce n'est en utilisant notre business manager. D'accord ? Donc, eux, ils vous aident à faire ça. Et en fait, quand vous serez en appel avec le conseiller, ce que vous ferez, c'est tout simplement que vous irez dans WhatsApp Profiles.

**[00:05:20]** Donc, comme j'ai fait là, je vais le refaire peut-être un peu plus lentement. Vous êtes dans Accueil, vous cliquez sur Settings. Dans Settings, il y a WhatsApp Profiles. Et là, boum. Alors, nous, du coup, il est déjà configuré, comme vous pouvez le voir ici, le numéro de téléphone. Mais ça vous mettra directement dans le business manager. Et vous pourrez ajouter un numéro de téléphone. D'ailleurs, c'est eux-mêmes qui vous fournaissent le numéro de téléphone.

**[00:05:40]** Petite parenthèse concernant Canal. Donc, Canal, c'est un super outil. Comme vous pouvez le voir sur le building public, nous, on est très transparent. Alhamdoulilah, en même pas un mois, parce qu'on a mis en place ça très récemment. On a fait 2 000 euros de commandes. Et encore, on est dans les débuts. C'est-à-dire qu'on n'a pas encore tout mis en place en termes de flou ou en termes de campagne. Alhamdoulilah, sur plus de 40 000 euros de chiffre d'affaires, comme vous pouvez le voir ici, on est arrivé à faire...

**[00:06:03]** Sur 45 000 euros de chiffre d'affaires, alhamdoulilah, on est arrivé à faire 2 132 euros sur les messages WhatsApp. D'accord ? Et le truc, c'est que Canal, ça a quand même un coût. On est transparent avec vous. Ça commence à 89 euros par mois. D'accord ? Alors nous, ça vaut le coup. Comme vous le voyez, là, alors nous, on est sur le plan qui est un peu plus cher, à 149. On a fait 2 132 euros. Donc, oui, c'est rentable.

**[00:06:25]** Mais c'est vrai que ça peut être un coût au début. Donc, il faut savoir qu'il existe d'autres services. Nous, on ne les a pas personnellement testés. Donc, on ne peut pas forcément vous les conseiller. D'accord ? Nous, on a testé Canal. Ça marche super bien. L'équipe est au top, très réactive. Donc, nous, on vous le conseille. Après, si jamais vous n'avez pas encore le budget, peut-être que ça peut être plus judicieux de se tourner vers d'autres outils qui sont...

**[00:06:44]** Il est vraiment plus abordable. Après, on en a voulu, vu qu'on a, alhamdoulilah, un minimum de budget, on a voulu se tourner vers un outil qui, entre guillemets, a fait ses preuves. Ça ne veut pas dire qu'ils autres outils ne marchent pas ou qu'ils sont moins bons. Ça, on en sait rien. On ne les a pas testés. Ça veut juste dire qu'on s'est tourné vers ce qui, pour nous, est le plus clair et transparent. Car d'autres e-commerçants de la sphère française utilisent déjà Canal.

**[00:07:04]** Ok, les frères ? Comme je vous l'ai dit, la partie un petit peu pénible, un petit peu technique des emails et de WhatsApp. Mais vous avez à le faire une fois et après, c'est fini. S'il y a juste ça à faire, et après, be-idh-nil-lah, vos emails s'envoient, vos messages WhatsApp s'envoient. Et comme on l'a vu, les séquences s'envoient de façon automatique. Donc, vous n'avez quasiment, quasiment rien à faire. Et c'est du juif d'affaires qui tombe tout seul par la permission d'Allah, bien sûr.

**[00:07:27]** Voilà. Si jamais il y a des questions, comme d'habitude, l'équipe, la meute est là pour vous servir et pour vous aiguiller. Incha'Allah. Sur ce, je vous souhaite une bonne journée, une bonne soirée. Et je vous dis salam alaikum.

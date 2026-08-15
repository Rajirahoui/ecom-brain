---
type: transcript
formation: Qamar Ecom (Kajabi)
module: "4 : Création de la boutique"
video: 46/153
title: "9 - Processeurs de paiement"
duration: 16:31
kajabi_url: https://qamar-ecom.mykajabi.com/products/qamar-ecom/categories/2157832911/posts/2188102912
wistia_id: zrpnxninvc
transcribed: 2026-07-19
engine: faster-whisper large-v3-turbo (cuda/float16)
---

# 9 - Processeurs de paiement

Module : 4 : Création de la boutique — video 46/153 — duree 16:31

## Transcription

[00:00] Salaam alaikum, dans cette vidéo on va voir ensemble les processeurs de paiement, comment installer vos processeurs de paiement, par contre avant ça, très très important, je voulais vous parler du SAV, et surtout ça va être hyper important au niveau de Stripe et Shopify Payment, quand on crée des boutiques sur internet, c'est vrai qu'on est en testing, et donc une fois que si un testing n'a pas marché, on passe au produit suivant,
[00:28] par contre il faut absolument suivre vos emails, et là nous ce qui est pratique c'est qu'on va garder le même nom de domaine, donc on aura la même adresse email pour tout, par exemple ici ça va être OVA, donc tous les mails que vous allez recevoir, ce que vous devez vous dire tous les matins ou tous les soirs, en tout cas une fois dans la journée, et une fois par jour, vous devez regarder votre boîte mail, et voir si un client ne vous a pas envoyé un mail, si un client vous a envoyé un email, vous lui répondez directement, pourquoi ?
[00:55] Parce que si vous attendez trop longtemps, et si vous ne lui répondez pas, ça va se résulter en problèmes sur Stripe, ou problèmes sur Shopify Payment, ou problèmes sur Paypal, etc.
[01:06] Alors qu'un client par exemple qui demande où est ma commande, vous lui dites voilà votre commande est en transit, elle arrive en ce moment, elle vient d'arriver à l'aéroport de Roissy, elle va arriver d'ici 5 jours, il faut lui répondre, et pour toutes leurs demandes, il faut toujours leur répondre.
[01:24] Je sais que ça peut être plus de travail, surtout dès lors que vous commencez à faire des ventes, voilà, quand vous dépassez les 20, 30 ventes, ça peut commencer à faire un peu plus de taf, même si ça va encore.
[01:35] Mais à partir du moment où là, vous voyez, vous dépassez les 100, 200 ventes par jour, il faut déléguer, donc soit vous prenez quelqu'un que vous connaissez, vous lui confiez cette partie, vous lui expliquez comment faire,
[01:44] soit vous passez par des agences, mais en tout cas, c'est très très important de respecter vos clients et de leur répondre, si vous ne voulez pas qu'ils vous signalent,
[01:53] voilà, qu'ils fassent des litiges Stripe ou des litiges Shopify Payment, et qu'ensuite vous soyez blacklisté, parce que Stripe et Shopify Payment, le problème c'est que si vous ne répondez pas à vos clients et que vous avez trop de litiges,
[02:04] vous allez finir par être blacklisté, et ensuite vous ne pouvez plus rouvrir de Stripe ou de Shopify Payment, et là il faut passer par des agences qui ouvrent des Stripes pour vous, etc.
[02:12] ça devient un casse-tête, donc voilà, n'oubliez pas ça, répondez à vos clients, une fois par jour, vous ouvrez vos mails, vous répondez à tout le monde,
[02:21] comme ça il n'y a pas de problème, surtout que ça ne prend pas tant de temps que ça, tant que vous êtes en testing, et une fois que vous passez en scaling,
[02:28] que vous avez beaucoup de commandes, vous déléguez, et tout va bien se passer en chambre.
[02:31] Ok, donc on va paramétrer, d'abord on va commencer par Stripe, donc pour paramétrer son Stripe, ce qu'on va faire, c'est qu'on va aller dans paramètres,
[02:40] moyen de paiement, moyen de paiement, donc là, automatiquement avec Shopify, vous allez être sur Shopify Payments,
[02:55] donc on peut aussi commencer par Shopify Payments, Shopify Payments c'est vraiment rapide,
[02:59] voilà, vous terminez la configuration, donc on va le faire ensemble, hop, ça va certainement me demander des infos, etc.
[03:05] Donc là, à vous de choisir, soit vous vous dites, je suis un individu, et vous mettez votre pièce d'identité, etc.,
[03:16] soit vous avez ouvert déjà votre entreprise, donc vous mettez que vous êtes une entreprise,
[03:21] mais en fonction de ce que vous mettez ici, ensuite, donnez-leur les vraies informations,
[03:26] ce qu'il faut qu'ils vérifient, et que ce soit accepté, là on parle d'argent,
[03:29] donc il faut qu'eux soient en mesure de vérifier toutes les informations,
[03:36] pour être sûr que derrière, les clients reçoivent les colis, qu'il n'y ait pas d'arnaque, etc.
[03:42] Donc là, vous remplissez ça, je vais le remplir rapidement,
[03:50] avant de le remplir, je crois que j'ai cliqué sur le mauvais,
[03:53] donc allez dans l'entreprise, si vous avez une micro-entreprise, c'est bon,
[03:57] donc là, société, entreprise individuelle, société, là, micro-entreprise,
[04:03] je crois que c'est entreprise individuelle,
[04:06] peu importe, après ça, franchement, c'est du détail,
[04:08] mais par la suite, il faut vraiment entrer le bon numéro de ciré, etc.
[04:12] Donc je vais entrer le mien, et je reviens.
[04:15] Ensuite, une fois qu'on a cliqué sur suivant, il nous demande de sélectionner le secteur,
[04:19] donc nous, ici, on vend des produits sur Internet,
[04:23] il faut qu'on mette un truc assez large, voilà, commerce de détails, ça, ça peut être pas mal,
[04:27] ok, sous-catégorie, voilà, là, mettez ce que vous êtes en train de vendre sur le testing,
[04:34] donc par exemple, nous, on est sur des chaussures, donc là, on va mettre chaussures,
[04:37] chaussures, ensuite, ici, vous mettez un numéro de téléphone, je vais mettre un au hasard,
[04:44] plus 33, voilà, hop, si vous possédez un numéro de TVA, vous le mettez,
[04:55] et en micro-entreprise, normalement, vous en avez un, sinon, vous mettez, je ne possède pas,
[04:58] je vais mettre, je ne possède pas, parce que moi, de toute façon, je ne vais pas valider,
[05:01] j'ai déjà un compte Shopify Payment, si j'en ouvre plusieurs à un moment, ça peut être bizarre.
[05:11] Représentant du compte, bah là, du coup, je vais remettre des informations,
[05:18] de toute façon, je vais mettre, je vais mettre n'importe quoi, donc,
[05:23] mais vous mettez vraiment vos vraies informations,
[05:26] rôle dans l'entreprise, vous mettez gérant, ou peu importe, vous mettez ce que vous voulez,
[05:49] e-mail, donc là, on met bien le mail, un de notre mail, nous, on peut mettre le OVA, par exemple,
[05:56] mais un mail sur lequel ils peuvent nous contacter, et vraiment,
[05:59] donc, si vous souhaitez ensuite changer de mail, si pour vous, par exemple, OVA,
[06:04] là, c'est juste une boutique de testing comme ça, et que, par la suite, vous avez vraiment une,
[06:08] enfin, vous comptez faire un autre mail sur lequel on va vous contacter,
[06:12] mettez alors votre vrai mail, votre mail personnel à vous,
[06:15] comme ça, si jamais il y a besoin de vous contacter, vous recevez.
[06:18] Donc là, moi, je vais mettre, imaginons que ce soit ça, mon mail,
[06:21] je vais mettre, là, comment ça s'appelle, Manu,
[06:24] le SPI, c'est quoi ça, SPI, je ne sais plus ce que c'est, je crois que c'est,
[06:35] c'est les impôts, non ?
[06:46] Ok, ouais, c'est ça, numéro fiscal de référence.
[06:48] Donc là, vous voyez, on va prendre l'image, c'est ici,
[06:52] vous voyez sur vos avis d'impôts, c'est le numéro qui est juste ici, ou là,
[06:58] donc vous prenez votre avis d'impôts, et vous le mettez,
[07:02] si vous êtes chez vos parents, vous mettez celui de vos parents,
[07:06] parce que vous êtes domiciliés chez eux, donc vous êtes sous leur,
[07:13] sous leur, comment ça s'appelle, voilà, sur leur numéro fiscal de référence.
[07:21] Donc là, ensuite, vous remettez une adresse,
[07:23] donc nous, on va mettre n'importe quoi, parce que, comme je l'ai dit, je ne le fais pas,
[07:29] je l'ai déjà mis, ok, adresse, suivant, voilà,
[07:45] et ensuite, ici, ça va nous demander des documents,
[07:48] donc là, document de vérification de l'entreprise,
[07:50] vous pouvez importer votre CABIS directement,
[07:53] si vous n'avez pas d'entreprise et que vous avez fait en mode individu,
[07:56] ça va vous demander une pièce d'identité,
[07:58] donc vous mettez votre passeport ou votre pièce d'identité,
[08:01] ok, un certificat d'inscription fiscal,
[08:08] oui, donc le CABIS, ça passe ici,
[08:11] le CABIS, si après, ils vous le refusent,
[08:14] vous leur demandez ce qu'ils veulent exactement,
[08:15] mais il me semble que c'est le CABIS qu'il faut mettre.
[08:17] Donc là, hop, ensuite, vous confirmez,
[08:19] et c'est bon, votre compte Shopify Payment sera activé,
[08:23] pas tout de suite, il me semble qu'ils vous envoient un mail
[08:25] dans les 24 heures ou 48 heures, ils doivent vérifier les informations,
[08:28] mais une fois que c'est bon, après, ça y est,
[08:30] vous pouvez commencer à lancer vos pubs,
[08:32] et les clients pourront payer sur votre site internet.
[08:35] Ok, donc nous, on va faire retour parce qu'à un moment,
[08:40] j'ai mis les vraies infos.
[08:41] Je fais pause, je fais retour et je reviens.
[08:45] Ok, donc on est retourné dans le moyen de paiement.
[08:47] Du coup, maintenant, on va faire la configuration pour Stripe.
[08:50] Donc moi, personnellement, je travaille plus sur Stripe.
[08:54] J'ai aussi Shopify Payment,
[08:56] mais voilà, ça fait des années que je suis sur Stripe,
[08:59] je n'ai pas eu de problème pour l'instant,
[09:01] surtout que j'ai un Stripe.
[09:02] Vous verrez, avec Stripe et Shopify Payment,
[09:03] au départ, vous recevez votre argent en 7 jours,
[09:07] et ensuite, au plus, vous allez avoir des ventes, etc.,
[09:09] et Stripe va vous accorder l'option
[09:11] de recevoir votre argent sous 3 jours.
[09:14] Et c'est là aussi, vous verrez,
[09:16] dans les techniques de scaling,
[09:16] il faut faire attention au fonds de roulement, etc.,
[09:18] surtout avec les publicités.
[09:20] Quand on reçoit notre argent sous 7 jours,
[09:22] il faut faire attention à ne pas avancer trop d'argent en pub,
[09:24] de façon à ne pas tomber à zéro
[09:26] avant que Stripe vous renvoie votre argent.
[09:28] Mais bref, moi, je poste principalement avec Stripe,
[09:30] donc on va le configurer.
[09:32] Ici, afficher tous les autres fournisseurs.
[09:37] Et là, en premier, vous voyez, il y a Stripe.
[09:39] Donc, on va faire confirmer.
[09:52] Là, on se connecte sur Stripe.
[09:54] Premier pas avec Stripe.
[09:55] Donc là, vous entrez un mail.
[09:56] On va entrer le mail OVA, par exemple.
[10:02] Donc, on a dit que c'était sales.OVA.
[10:06] Mais pareil, je ne vais pas le faire vraiment
[10:07] parce que j'ai déjà un Stripe.
[10:11] Sales.OVA.OVA.
[10:13] Je continue.
[10:19] OK, mot de passe.
[10:19] Donc là, on crée un mot de passe.
[10:30] OK.
[10:33] Mais là, il va vraiment me faire un compte, je crois.
[10:35] Bon, c'est pas grave.
[10:47] OK.
[10:48] Bon, là, moi, si je continue,
[10:50] il va vraiment me faire un compte.
[10:51] Double Authentification à Double Factor, etc.,
[10:54] alors que je ne vais pas l'utiliser.
[10:55] Donc, ça ne sert pas à grand-chose.
[10:57] Est-ce qu'on ne peut pas passer ça
[10:59] d'utiliser SMS ou clé de sécurité ?
[11:01] Ouais.
[11:02] Donc, vraiment, tout ce qu'il vous demande,
[11:04] fournissez-le.
[11:05] Ce n'est pas compliqué.
[11:05] Vraiment, c'est hyper intuitif.
[11:07] Vous avez juste à suivre ce qu'il vous demande.
[11:09] Et une fois que votre compte Stripe est ouvert,
[11:11] pareil, vous allez recevoir un mail
[11:13] vous disant que voilà, ça y est,
[11:14] votre compte Stripe est ouvert.
[11:15] Et ensuite, du coup,
[11:17] vous pourrez utiliser Stripe
[11:19] comme moyen de paiement.
[11:20] Donc, là, il sera déjà configuré.
[11:24] Et vous pourrez, du coup,
[11:25] encaisser des paiements avec carte bancaire.
[11:27] OK.
[11:28] Je vais retourner sur Shopify.
[11:37] OK.
[11:37] Donc là, Paypal, moi, au départ,
[11:39] je vous conseille de l'enlever.
[11:41] Pourquoi ?
[11:42] Parce que vous pouvez vous prendre
[11:43] plus de litiges sur Paypal,
[11:45] surtout si, voilà, vous faites une erreur
[11:47] et que vous ne mentionnez pas
[11:49] le délai de livraison.
[11:50] Et même sur Paypal,
[11:51] les gens, voilà, sont vraiment
[11:53] très, très sensibles
[11:54] s'ils voient que vous faites
[11:55] du dropshipping, entre guillemets.
[11:57] Donc, ils voient que votre produit
[11:58] est aussi disponible sur AliExpress.
[12:01] Il y en a pas mal qui vont faire
[12:02] des litiges pour rien
[12:04] alors qu'ils ont reçu le produit
[12:05] et que tout est correct,
[12:07] que le produit est bon, etc.
[12:08] Mais ils vont quand même faire un litige.
[12:09] Ils vont dire, oui,
[12:10] il était sur AliExpress à 4 euros.
[12:12] Vous me l'avez vendu à 20 euros.
[12:15] Ce n'est pas correct.
[12:16] Alors que non, c'est du commerce, c'est tout.
[12:20] Donc, moi, pour ça,
[12:22] Paypal, je le mets seulement
[12:23] quand je passe en marque.
[12:24] Parce que, voilà,
[12:24] quand on passe en marque,
[12:25] on a notre contenu dans la tête des gens.
[12:27] On n'est plus du tout en e-commerce.
[12:29] Même si notre produit
[12:30] est aussi disponible sur AliExpress,
[12:31] le fait qu'on ait fait
[12:32] nos propres shootings,
[12:33] c'est des photos
[12:33] qui sont totalement différentes.
[12:35] Et là, d'ailleurs, avec OVA,
[12:36] honnêtement, vu les photos,
[12:37] peu de personnes diront
[12:38] que ça vient d'AliExpress.
[12:40] Mais voilà, une fois qu'on a changé
[12:41] nos packaging, etc.,
[12:42] qu'il n'y a vraiment aucun signe
[12:43] que ça vient d'ailleurs.
[12:46] Après, ça, il faut le voir
[12:47] avec votre agent.
[12:48] Vous lui dites bien
[12:48] à chaque fois à votre agent
[12:49] de cacher les mentions
[12:54] qui disent que ça vient de Chine, etc.,
[12:56] pour avoir un packaging sobre.
[12:58] Vous ne dites pas non plus
[12:59] que ça vient de France,
[13:00] il ne faut pas mentir.
[13:01] Mais voilà, vous envoyez juste un colis,
[13:03] le produit, etc.,
[13:04] il n'y a pas besoin
[13:04] de donner plus d'informations que ça,
[13:05] surtout que c'est mal vu
[13:07] quand ça vient de Chine,
[13:08] alors qu'en réalité,
[13:09] tout vient de Chine,
[13:10] même les grosses marques de luxe,
[13:12] ça vient de Chine aussi.
[13:14] Donc, voilà,
[13:15] je vous déconseille
[13:16] de mettre Paypal en testing.
[13:17] OK ?
[13:17] Donc, voilà, c'était tout
[13:18] pour les moyens de paiement.
[13:19] Retenez bien qu'il faut toujours
[13:20] répondre aux mails de vos clients.
[13:23] Mettez bien votre mail
[13:24] sur votre boutique,
[13:25] comme ça, vos clients
[13:26] peuvent vous envoyer des mails.
[13:29] Mentionnez les délais de livraison.
[13:33] Du coup, à la page de paiement,
[13:35] vous mettez livraison
[13:35] en 8 à 10 jours ouvrés
[13:39] ou bien 6 à 10 jours ouvrés.
[13:41] Enfin, ça dépend en fonction
[13:42] de ce que vos agents vous disent.
[13:44] Vous mettez un email de contact
[13:47] comme on l'a fait
[13:48] en bas du footer.
[13:51] Et ensuite, dans le mail de confirmation,
[13:53] essayez de le modifier.
[13:54] Je vais vous montrer ça aussi,
[13:55] comment le modifier rapidement.
[13:56] Donc, là, paramètre,
[14:01] notification,
[14:02] il me semble que c'est ici,
[14:06] notification destinée au client.
[14:08] Voilà.
[14:09] Confirmation de commande.
[14:11] OK ?
[14:11] Donc, là, c'est le message
[14:12] que les clients vont recevoir
[14:14] pour leur confirmation de commande.
[14:15] Donc, moi, je suis en anglais,
[14:16] mais vous, quand vous allez mettre
[14:17] votre langue du site en français,
[14:20] ce sera en français.
[14:21] Et là, modifier le code.
[14:23] Vous allez dans modifier le code.
[14:26] Alors, déjà, avant, je vais faire...
[14:27] Donc, nous, on a vu,
[14:28] la phrase, c'est ça.
[14:30] Thank you for your purchase.
[14:32] We are getting your order ready.
[14:35] Donc, la dernière phrase, c'est ça.
[14:37] OK ?
[14:37] On va vous envoyer un message
[14:40] quand votre commande sera expédiée.
[14:42] Donc, on copie cette phrase.
[14:44] On va dans modifier le code.
[14:45] On copie la dernière phrase.
[14:47] Et là...
[14:48] Attends, il y a plein de choses qui changent.
[15:05] Là, c'est vraiment juste pour le testing.
[15:07] Après, vous passez avec Clavio
[15:08] et vous avez vos mails à vous directement
[15:11] sous Clavio.
[15:14] Modifier le code.
[15:16] Ensuite...
[15:17] Ah, OK.
[15:23] Bon, c'est juste que je n'ai pas examiné
[15:25] et vérifié mon adresse mail.
[15:26] Bon, ce n'est pas grave.
[15:27] En tout cas, voilà.
[15:28] Vous examinez et vérifiez votre adresse mail.
[15:29] Et ensuite, ici, vous voyez,
[15:31] ce sera éditable.
[15:33] Donc, vous faites une recherche
[15:35] de la dernière phrase.
[15:38] Donc, vous vous souvenez,
[15:39] c'était celle-là.
[15:39] You'll get an email
[15:40] when your order is confirmed.
[15:43] Non, ce n'était pas ça.
[15:43] C'était ici.
[15:44] We'll notify you
[15:45] when it has been sent.
[15:47] Donc, juste après ça,
[15:48] vous faites un espace
[15:49] et vous mettez
[15:49] livraison
[15:52] en
[15:53] 6 à 10 jours ouvrés.
[15:56] Et voilà.
[15:56] Et comme ça,
[15:56] dans le mail de confirmation,
[15:57] ils ont déjà
[15:58] encore un rappel
[15:59] que la livraison
[16:00] est en 6 à 10 jours ouvrés.
[16:02] Donc,
[16:02] quand ils vont se dire
[16:02] « Ah, mais ça fait longtemps là.
[16:04] J'ai commandé depuis 4 jours.
[16:05] Je n'ai toujours pas mon colis. »
[16:06] Ils vont retourner, eux,
[16:07] dans le mail de confirmation.
[16:08] Et là, ils vont voir
[16:09] « Ah, ok.
[16:09] C'est en 6 à 10 jours ouvrés.
[16:11] Donc, c'est normal. »
[16:11] Et là, vous verrez
[16:12] que juste en faisant
[16:13] des petits trucs comme ça,
[16:14] vous allez recevoir
[16:14] moins d'emails clients.
[16:16] Et ce sera beaucoup,
[16:17] beaucoup plus simple pour vous.
[16:18] OK ?
[16:19] Donc, voilà.
[16:20] C'était tout pour cette vidéo.
[16:22] On passera,
[16:23] encha'Allah,
[16:23] aux vidéos suivantes
[16:25] sur la création de publicité maintenant.
[16:27] Mais du coup,
[16:27] c'est tout pour la boutique.

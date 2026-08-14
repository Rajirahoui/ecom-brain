---
type: transcript
title: "Le Setup Anti-Blocage Stripe & Paypal (lis desc)"
cours: "4 - Fiscalité"
source: "Skool — La Meute"
source_url: "https://www.skool.com/la-meute/classroom/42444391?md=3b3a759b735e4a9787f01188dfb8790b"
duree: 00:08:31
capture: 2026-08-14
methode: whisper (whisper-large-v3-turbo)
mots: 2177
tags: [ecom, raw, transcript, la-meute]
---

# Le Setup Anti-Blocage Stripe & Paypal (lis desc)

> 4 - Fiscalité · leçon 8 · 00:08:31
**[00:00:00]** Bienvenue sur cette nouvelle vidéo où on va parler du setup anti-blocage pour les procédures de paiement. Si tu utilises Wop, Stripe, PayPal ou même d'autres procédures de paiement comme AdjN ou même InflowPay, il y a pas mal de procédures de paiement. On fera des vidéos, des tiers-vices, tout ça, de ce qui peut être intéressant à mettre en place. Rapidement, qu'est-ce que c'est un procédures de paiement ? Pour ceux qui ne savent pas, si actuellement tu as un compte en banque, mais tu as exemple un e-commerce ou autre, il faut que tu encaisses déjà par un PSP qui va ensuite rediriger l'argent sur ton compte en banque.

**[00:00:28]** Donc, PayPal ou Stripe ou Wop vont faire l'intermédiaire, ça veut dire que c'est eux qui vont y récolter l'argent au client et ensuite, ils vont l'envoyer directement à ton compte en banque. Ça va être l'intermédiaire entre ton client et toi directement. Alors maintenant, il faut comprendre qu'il y a plusieurs personnes avec des structures européennes, françaises ou même des structures de paiement subissent des blocages via ces procédures de paiement.

**[00:00:47]** Compte en banque gelée, Stripe qui bloque, qui ne verse pas les fonds, pas mal de problématiques là-dessus. C'est pour ça qu'aujourd'hui, on va avoir la meilleure config pour éviter ce type de blocage, pour pouvoir avoir une société qui scale de manière stable. sans avoir des problématiques de blocage et pendant bien la nuit. Ce qu'il faut comprendre, dans un premier temps, ça va être la checklist zéro refi. Il y a tout un setup à mettre en place dès le début pour ne plus avoir de problème.

**[00:01:04]** Premièrement, avoir une structure aux USA. Du coup, avec une ELC active. Ok, très très important. C'est la première étape à prendre en compte. Si vous la faites au Delaware, au Nouveau-Mexique ou au Nouveau-Mexique, peu importe, pour pour ça de paiement. Ça, c'est la première chose. Pour la création d'ELC, vous pouvez passer directement par nous. Normalement, juste en bas, vous avez des boutons qui vous expliquent notre accompagnement.

**[00:01:26]** Ensuite, un numéro EIN. Validez le numéro EIN. C'est simplement le numéro de ciré d'immatriculation pour l'IRS. Ça, c'est ce qui vous permet d'être immatriculé. Ensuite, il vous faut un compte bancaire business US. Ça peut être un compte bancaire comme une Noobank, exemple Mercury Bank. Ça peut être un Relay Bank, un Slash Bank, un Was Business. Ça peut être aussi un Revolut Business. Il n'y a pas de problème US. Ensuite, il vous faut une adresse US qui est cohérente.

**[00:01:42]** Ça peut être directement l'adresse qui vous a permis d'ouvrir votre ELC. Ensuite, il va vous falloir une identité KYC. Ça veut dire un passeport valide. Ça, c'est super important à scanner à un moment donné Stripe ou OPE. Peu importe, tout simplement, vous vous demandez un justificatif pour votre KYC. Ensuite, un site web ou une page de produit live qui est cohérente avec le bon nom de l'ALC, dans les mentions légales, avec des bons CGV, avec un produit qui n'est pas du NoShip ou autre.

**[00:02:12]** Il faut vraiment montrer qu'il y a quelque chose là-dessus. C'est vraiment important parce qu'ils vont regarder et aussi avec une cohérence par rapport à votre activité. Si votre ALC, elle dit que vous faites de l'e-commerce, il va y avoir de la cohérence là-dessus avec un site qui vend de l'e-commerce. Vous comprenez ? Il faut être cohérent sur votre activité. Ça, c'est important d'aimer les comptes en banque. C'est le KYB.

**[00:02:25]** On l'a vu normalement dans les vidéos juste avant. Ensuite, la page légale visible, ce qu'il faut prendre en compte, ça va être la partie politique de remboursement qui doit être visible sur votre site. Comme on l'a dit, tout ce qui est CGV, les délais de livraison, les emails de support, tout ça doit être pris en compte. Si déjà, là-dessus, sur cette site-clic, vous respectez à tout ça, vous avez déjà une note de 7 sur 7 pour un dossier qui va être complet.

**[00:02:44]** Ensuite, l'architecture de rail qui est importante de comprendre, c'est que beaucoup de personnes, malheureusement, font cette aide baissée et ont juste un procès de paiement qui est prêt et qui est actif. Du coup, ils commencent à encaisser dessus sur Stripe. D'un coup, ils se font bloquer. Là, ils se retrouvent avec un compte Stripe qui est gelé et ils sont en PLS. Ils sont là vraiment à stopper leur ads, à stopper leur activité et à chercher à débloquer les fonds.

**[00:03:04]** Non, le but, c'est d'avoir tout le temps, dès le début, deux procès de paiement qui est prêt. Par exemple, vous pouvez avoir un compte principal. Par exemple, si vous aimez bien WAP, on va démarrer avec WAP qui est en rail principal. Et un Stripe US qui est prêt aussi en second rail. Ça veut dire quoi ? J'encaille, j'encaille, j'encaille, j'encaille sur WAP. Admettons, je me fais bloquer. À la minute près, je change de procès de paiement et je pars sur Stripe.

**[00:03:22]** Direct. Comme ça, je ne perds pas d'argent. Jamais, jamais, jamais. Votre activité ne doit jamais se stopper. Ça, c'est une erreur de débutant. Vous devez toujours avoir un procès de paiement en support qui doit intervenir. C'est pour ça, dès le début, préparez bien. Ça ne vous coûte rien de préparer deux procès de paiement qui sont prêts. Et juste après, vous pourrez switcher l'un envers l'autre. Comme ça, vous êtes tranquille.

**[00:03:39]** Ça, c'est une stratégie qui est toute simple, mais que beaucoup, beaucoup de personnes négligent. Maintenant, comment avoir un setup Stripe qui est parfait ? Premièrement, créer le Stripe avec une société directement. Et ne pas le faire en compte individuel. Ok ? Le faire vraiment un Stripe business US, du coup, avec votre société américaine. Pour ceux qui ont notre pack, du coup, Premium, vous avez la vidéo où on vous montre comment configurer un Stripe US directement.

**[00:04:01]** Pour qu'il soit vérifié. Ensuite, la partie information d'entreprise, comme je l'ai dit, nom de légal exact. Qui est le même nom et prénom sur le numéro UN. Super important. Avec une vraie date de naissance. Vraiment des vraies informations sur la personne responsable. Ok ? Parce que ça va vous demander de valider avec le numéro de passeport. Ou un numéro de chien. Si vous l'avez fait, la demande. D'ailleurs, on fait aussi la demande des numéros de chien.

**[00:04:21]** Ça prend un mois. Vous pouvez commencer à l'acheter chez nous, si vous voulez. Comme ça, vous êtes tranquille. Ensuite, ce qu'il faut comprendre, c'est le bénéficiaire effectif de le bio. C'est important. Il faut déclarer toutes les personnes qui détiennent plus de 25% de la LSE de la société. Ok ? Ensuite, le compte de versement. Là, il faut un compte bancaire, un Biret 15, si vous faites un Stripe US. Du coup, ça va vous demander de connecter avec le routine number et la compte number.

**[00:04:43]** Normalement, si vous avez Mercury, vous verrez que c'est native. Vous faites connexion, compte bancaire. Ça vous propose Mercury. Vous mettez l'adresse mail, le mot de passe Mercury. Ça se connecte automatiquement. Des Stripes, j'en fais énormément par jour. C'est super simple. C'est très fluide, très flexible. Vous êtes bien. Ensuite, description du business. Mettre une description du business qui est claire, cohérente.

**[00:04:59]** Vous pouvez utiliser notre modèle ici. Exemple, nous vendons tel service ou tel produit à des tels clients. Est-ce que c'est des clients B2C ou B2B ? Vraiment, leur préciser principalement dans et là, leur dire le pays. Ensuite, la livraison est... Exemple, la livraison, c'est du physique ou du digital. Ou si c'est du physique, via tel transporteur. Et le support client, via... Là, on va mettre le mail du support client.

**[00:05:18]** Ça, c'est une description que Stripe va aimer et que cohérente pour eux. Ensuite, les 4 règles de survie qui sont super importantes. Comme ça, vous évitez d'avoir des fonds bloqués. Premièrement, c'est la discipline du volume. Super important. C'est de ne pas avoir de pic de vente inexpliqué d'un coup. Admettons, tous les mois, vous êtes à 5 000 euros par mois. Et d'un coup, vous passez de 5 000 euros par mois à 100 000 euros.

**[00:05:37]** Là, il faut vraiment leur montrer réellement. Exemple, que vous avez mis en place un challenge. Que vous avez fait un lancement. Il faut vraiment monter progressivement. Le Constra, il faut venir le chauffer. OK ? Dès le début, on vient le chauffer. On ne démarre pas avec du gros. Une fois qu'ils ont confiance en vous, une fois qu'ils ont fait plusieurs payouts, ils ont vu que tout s'est bien passé, il n'y a jamais eu de litige.

**[00:05:53]** Là, vous êtes sur un bon créneau. Et là, vous allez pouvoir commencer, commencer à augmenter. Ensuite, le bouclier documentaire. Ça veut dire quoi ? Ça veut dire vraiment toujours faire les choses proprement. OK ? Que ce soit pour l'e-commerce, que ce soit pour du produit digital. Si c'est l'e-commerce, il faut garder les numéros de tracking. Comme ça, c'est des preuves que vous allez pouvoir leur envoyer pour justifier.

**[00:06:09]** Vous les demandez s'il y a un blocage. C'est super important de garder toutes ces preuves-là. Si vous en faites de la prestation de service, gardez vos contrats signés, gardez les factures, gardez les historiques d'appels. C'est super important. Et donne les historiques de livrable que vous pouvez leur envoyer. Comme ça, il n'y aura pas de problème. Nous, on débloque les comptes Stripe. Si d'ailleurs, vous avez actuellement un compte Stripe qui est bloqué, ou même un compte bancaire, ou même un autre procès de paiement, vous pouvez directement dans la partie Marketplace faire la demande, prendre un rendez-vous.

**[00:06:30]** Nous sommes vraiment spécialisés sur cette partie-là. On débloque des comptes avec des 60 000, 70 000, même 200 000, même 300 000 pour rebloquer sur Stripe. On regarde ensemble. Et nous, nous avons des insiders qui nous permettraient de gérer cette partie-là. Le support réactif, super important. De répondre vraiment à vos clés en moins de 24 heures. Comme ça, vous êtes tranquille là-dessus et vous n'avez pas de litige.

**[00:06:46]** Plus vous n'avez pas de litige, plus les clés ne demandent pas de remboursement, plus Stripe vous prend avec une cohérence et une stabilité de votre activité. Ensuite, les metrics à risque à respecter, c'est vraiment le taux de litige. C'est très, très, très important. Le taux de remboursement, vraiment, il faut faire les choses proprement. Et si vous avez des litiges, remboursez directement. Il faut vraiment être réactif là-dessus.

**[00:07:04]** Comme ça, il n'y a pas de souci. Après, la partie Paypal qui peut être importante aussi, de la mettre en fond. On ne sait jamais. Six ans plus tard, vous avez des clans qui vous demandent. Par exemple, si vous faites la vente de service ou autre. Ils veulent payer par Paypal. Et un Paypal vérité, ça peut toujours servir. On ne sait jamais. Au moins, il est prêt. N'hésitez pas, en fait, à avoir plusieurs poursuit de paiement.

**[00:07:19]** Même des poursuit de paiement que vous n'utilisez pas actuellement. On ne sait jamais. Ça peut toujours vous servir. OK ? Ce que vous devez avoir aujourd'hui, dès le début, c'est un compte web qui est active. Un bon site d'uditrine, du coup, en ligne, qui respecte toutes les CGV, les politiques de vente et tout ce qui va être les contacts qui vont être affichés, les numéros, tout ça. Vraiment, faites attention à tout.

**[00:07:35]** Un compte web qui est actif. Et aussi, un tempête de réponse. Et savez qu'il est déjà prêt. Comme ça, au moins, si vous devez faire des remboursements ou autre, vous les faites directement. Voilà un peu tout ce que vous devez prendre en compte. En tout cas, j'espère que cette vidéo vous a expliqué concrètement comment avoir un poursuit de paiement qui est stable et qui est surtout fiable. OK ? Si ce genre de vidéo vous ont aidé, n'hésitez pas.

**[00:07:53]** Vous pouvez regarder un peu ce qui se passe dans les marketplaces, dans les différents produits qu'on vend. Mais surtout, de regarder juste en bas la vidéo où on vous présente notre pack qui vous permet vraiment d'avoir votre LCL offert, d'avoir votre numéro 8TN, d'avoir aussi votre adresse directement au Nouveau-Mexique ou dans d'autres États, de pouvoir vraiment avoir tout le setup qui est en place, la LCL, toutes les vidéos sur tous les poursuit de paiement, les vidéos sur la création du poursuit de paiement Stripe, sur Paypal US, sur Wop, sur Inflopay, sur aussi Adyen qui arrive, sur pas mal de poursuit de paiement.

**[00:08:20]** Comme ça, vous avez tout ce qu'il vous faut pour encaisser, pour scaler à l'international, sans prendre des risques, sans avoir des sociétés qui ne sont pas sur des bonnes infrastructures. Je vous dis à très bientôt et merci pour la confiance.

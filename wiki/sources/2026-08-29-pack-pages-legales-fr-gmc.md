---
type: source
title: "Pack de gabarits de pages légales FR, lu pour le Merchant Center"
created: 2026-08-29
updated: 2026-08-29
tags: [pages-legales, gmc, conformite, france, gabarit]
sources: "[[raw/pages-legales-fr/2026-08-29-politique-d-expedition]], [[raw/pages-legales-fr/2026-08-29-politique-de-retour-et-remboursement]], [[raw/pages-legales-fr/2026-08-29-coordonnees]], [[raw/pages-legales-fr/2026-08-29-mentions-legales]], [[raw/pages-legales-fr/2026-08-29-cgv-conditions-generales-de-vente]], [[raw/pages-legales-fr/2026-08-29-cgu-conditions-de-service]], [[raw/pages-legales-fr/2026-08-29-politique-de-confidentialite]]"
auteur: "inconnu, pack de gabarits .docx remis à Raji"
conflit_interet: "auteur non identifié, gabarit visiblement recyclé d'un store réel (horlogeavenue.com)"
---

# Pack de gabarits de pages légales FR, lu pour le Merchant Center

## Résumé

Sept gabarits Word en français couvrant exactement les sept pages que Merchant Center crawle : expédition, retour et remboursement, coordonnées, mentions légales, CGV, CGU, confidentialité. Ce n'est pas un cours, c'est de la matière à publier. Sa valeur de connaissance tient en trois choses : deux règles Google que le vault ne portait pas, une clause qui contredit frontalement la règle du délai décomposé, et trois contaminations laissées par l'auteur qui suspendraient un compte telles quelles.

171 emplacements à remplir au total, dont 91 dans les seules mentions légales.

## Claims

- **[retour, § frais d'expédition]** `asserted` : les frais de retour se déclarent à la charge du client OU gratuits, une seule option, et **aucune condition de prix n'est tolérée par Google**. Un « retour gratuit au dessus de 50 € » est donc refusé, pas seulement mal vu. Le vault n'exigeait que de dire qui paie. → concepts: [[Rétractation 14 jours]], [[Suspension GMC]]
- **[expédition, § délais]** `asserted` : la page de livraison doit porter une **heure limite de préparation de commande**, du lundi au vendredi, avec le fuseau explicite (GMT+1, heure de Paris). C'est le cutoff des paramètres de livraison GMC, et il décale le premier jour ouvré de tout le calcul. → concepts: [[Délai de livraison annoncé]]
- **[expédition, § délais]** `cited` : la structure du gabarit décompose le délai en préparation puis acheminement puis total estimé, ce qui confirme la règle déjà tenue par le vault, et ajoute la mention du transporteur variable selon poids, quantité, disponibilité, montant du panier et pays. → concepts: [[Délai de livraison annoncé]]
- **[CGV, article 8]** `asserted` : « ces délais sont communiqués à titre indicatif ». **Contredit** la règle du délai ferme et décomposé. Voir § Contradictions. → concepts: [[Délai de livraison annoncé]], [[Suspension GMC]]
- **[CGV, annexe 2]** `cited` : un **formulaire de rétractation** en annexe, à publier sur le site. C'est ce qui transforme le « nous contacter » refusé par GMC en procédure réelle et opposable. Le vault exigeait une procédure sans jamais nommer la pièce. → concepts: [[Rétractation 14 jours]]
- **[CGV, article 17]** `cited` : un médiateur de la consommation est nommé (CM2C, 14 rue Saint Jean, 75017 Paris). L'obligation vient de l'article L612-1 du Code de la consommation, et l'adhésion se souscrit auprès du médiateur. Le nommer sans contrat est une fausse déclaration de plus, pas une case cochée. → concepts: [[Suspension GMC]]
- **[coordonnées]** `cited` : la page contact porte SIRET, TVA, horaires du service client, e-mail en lien mailto et téléphone en lien tel. Le vault se contentait de « email au minimum ». Les horaires sont exactement le champ que le check-up d'incohérences compare entre le pied de page et la page contact. → concepts: [[Suspension GMC]]

## Contradictions repérées

- **Délai indicatif contre délai ferme.** La CGV article 8 dit « à titre indicatif » pendant que la politique d'expédition affiche un délai chiffré et décomposé. Les deux pages sont dans le même pack, destinées au même site. La claim ancienne est conservée : `Merchant_Center_et_Flux_Produit` § 3 et [[Délai de livraison annoncé]] tiennent le délai ferme, décomposé et recopié au mot près entre page, compte et flux. La clause de la CGV est la formulation juridique standard du droit français de la vente à distance, elle protège le vendeur d'un retard ponctuel, mais publiée telle quelle elle dit à Google que le délai affiché n'engage à rien. Résolution retenue : garder l'article 8 dans sa fonction juridique et le réécrire pour qu'il renvoie au délai de la page Livraison au lieu de le relativiser. Le gate HALAL tranche dans le même sens, le délai annoncé se tient.
- **Hébergeur contre lui même.** Mentions légales § 1 déclare l'hébergeur Shopify Inc, Ottawa, Canada. Le § 4 du même fichier affirme que le site est hébergé sur le territoire de l'Union européenne conformément au RGPD. Faux sur un store Shopify, et contradictoire à l'intérieur d'une seule page.
- **Rétractation à deux valeurs.** La politique de retour laisse « délai de [x] jours » en emplacement libre, la CGV article 10 dit quatorze jours. Deux pages du même site qui se contrediraient sur le droit de rétractation est précisément ce que le crawl relève.

## Contaminations du gabarit

Trois valeurs codées en dur par l'auteur, chacune suffisante pour un motif de misrepresentation si le pack part en production sans relecture :

1. `contact@horlogeavenue.com` dans la politique de retour, section articles défectueux, à côté d'un `[contact@tonentreprise.com]` resté vide dans la même page. Adresse d'un tiers sur une page de service client.
2. « Notre livraison est gratuite, quel que soit le montant de votre commande » dans la politique d'expédition. C'est la livraison gratuite fantôme du check-up du 2026-08-22, en dur dans le gabarit, avant même qu'on ait paramétré le moindre transporteur.
3. CM2C nommé médiateur avant toute souscription.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** : trois lignes à ajouter au § 4 de `Merchant_Center_et_Flux_Produit.md`, les frais de retour non conditionnels, l'heure limite de préparation, le formulaire de rétractation.
- **Cerveau TECHNIQUE** : les gabarits nettoyés se posent en `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Pages légales (gabarits FR).md`, consommés à l'étape 6 du pipeline.

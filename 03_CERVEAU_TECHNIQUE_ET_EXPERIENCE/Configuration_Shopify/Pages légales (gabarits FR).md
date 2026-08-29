---
type: methode
title: Pages légales FR — les sept pages que Merchant Center crawle
cerveau: TECHNIQUE
updated: 2026-08-29
tags: [pages-legales, shopify, gmc, conformite, france, gabarit]
---

# 📄 Pages légales FR

> **Mission.** Publier les sept pages que le compte marchand contrôle, sans emplacement vide, sans contradiction d'une page à l'autre, sans phrase héritée d'un autre store.
> **Entrées** : `00_CERVEAU_MERE/01_Constantes_Operateur` §1 (entité juridique, SIRET, TVA, adresse), délais **constatés par commande test**, `BRIEF NICHE` §0 (promesse de délai décomposée), domaine du store.
> **Sortie** : sept pages publiées et cohérentes entre elles, prêtes pour la soumission décrite dans `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit` § 4.
> **Étape du pipeline** : 6, build. Elles se publient **avant** la passe SEO, pas au moment de brancher le flux.
> **Hub du cerveau** : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]]. Voir aussi [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] pour la création des pages via MCP.

---

## 1. Origine et statut de ces gabarits

Base : un pack de sept modèles Word en français, ingéré le 2026-08-29. Le texte verbatim vit en lecture seule dans `raw/pages-legales-fr/`, la lecture critique dans `wiki/sources/2026-08-29-pack-pages-legales-fr-gmc`.

Le pack est utilisable, mais **pas tel quel**. Il arrive avec trois valeurs codées en dur qui appartiennent au store de son auteur et une clause qui contredit la règle du délai. Le § 2 les corrige une fois pour toutes. Un gabarit recopié sans cette passe fait suspendre le compte, pas échouer une campagne.

> [!danger] Ces pages ne se remplissent pas au fil de l'eau
> Le contrôle du compte marchand est un **crawl du site entier**. Une valeur différente entre deux pages vaut autant qu'une valeur absente. On remplit la table du § 3 une fois, on la propage partout, on ne réécrit jamais une valeur à la main dans une page isolée.

## 2. Les quatre corrections apportées au pack d'origine

| # | Ce que le pack livrait | Pourquoi c'est un motif de suspension | Correction retenue |
|---|---|---|---|
| 1 | `contact@horlogeavenue.com` en dur dans la politique de retour, section articles défectueux | adresse d'un tiers sur une page de service client, à côté d'un emplacement resté vide dans la même page | remplacé par la variable `EMAIL_CONTACT`, une seule adresse pour tout le pack |
| 2 | « Notre livraison est gratuite, quel que soit le montant de votre commande » | livraison gratuite annoncée avant même qu'un transporteur soit paramétré. Si le checkout facture, blocage immédiat | section supprimée du gabarit. Elle se réécrit **après** le paramétrage réel des frais de port, et seulement s'ils sont vraiment nuls |
| 3 | Médiateur nommé en dur : CM2C, 14 rue Saint Jean, 75017 Paris | l'adhésion à un médiateur de la consommation se souscrit (article L612-1). Le nommer sans contrat est une fausse déclaration | variable `MEDIATEUR`, à ne remplir qu'une fois l'adhésion effective |
| 4 | CGV article 8 : « ces délais sont communiqués à titre indicatif » | contredit le délai ferme et décomposé affiché sur la page Livraison. Publiée telle quelle, la clause dit que le délai n'engage à rien | clause conservée dans sa fonction juridique, réécrite pour renvoyer au délai de la page Livraison au lieu de le relativiser. Texte en § 4 |

Deux incohérences internes du pack se corrigent en même temps :

- **Hébergeur.** Les mentions légales déclarent Shopify Inc, Ottawa, Canada au § 1, puis affirment au § 4 que le site est hébergé dans l'Union européenne. Faux sur un store Shopify. La phrase du § 4 se supprime, la déclaration du § 1 fait foi.
- **Rétractation.** La politique de retour laisse le délai en emplacement libre pendant que la CGV article 10 dit quatorze jours. Une seule valeur, quatorze jours minimum, propagée par la variable `DELAI_RETRACTATION`.

## 3. Table de remplissage, une seule passe

Toutes les pages tirent d'ici. Aucune valeur ne se saisit deux fois.

| Variable | Source de la valeur | Piège |
|---|---|---|
| `NOM_SOCIETE`, `FORME_JURIDIQUE`, `ADRESSE`, `SIRET`, `TVA`, `CAPITAL`, `VILLE_RCS` | `00_CERVEAU_MERE/01_Constantes_Operateur` §1 | identité strictement identique à celle déclarée dans le compte marchand. Un écart est lu comme un signal de fraude |
| `NOM_SITE`, `URL_SITE` | domaine du store | l'URL s'écrit en entier, avec https |
| `EMAIL_CONTACT` | boîte réellement relevée | une adresse pour tout le pack. Un formulaire seul ne suffit pas |
| `TELEPHONE` | ligne qui répond aux horaires annoncés | posé en lien `tel:` |
| `HORAIRES_SAV` | horaires réels | **valeur identique en pied de page et sur la page contact**, c'est un point de contrôle explicite |
| `DELAI_PREPARATION` | commande test | exprimé en jours ouvrés |
| `DELAI_ACHEMINEMENT` | commande test | exprimé en jours ouvrés |
| `DELAI_TOTAL` | somme des deux | jamais annoncé seul, toujours à côté de sa décomposition |
| `HEURE_CUTOFF` | organisation réelle du traitement | avec le fuseau explicite, GMT+1 heure de Paris |
| `PAYS_LIVRES` | paramètres de livraison du store | **liste identique** à celle configurée dans le compte marchand |
| `DELAI_RETRACTATION` | quatorze jours minimum | jamais en dessous |
| `FRAIS_RETOUR` | à la charge du client OU gratuits | **une seule option, aucune condition de prix.** Voir § 5 |
| `ADRESSE_RETOUR` | adresse qui reçoit réellement les retours | une boîte postale seule est un motif de refus connu |
| `MEDIATEUR` | médiateur effectivement souscrit | vide tant que l'adhésion n'est pas faite |
| `DIRECTEUR_PUBLICATION`, `DPO` | personnes réelles | pas de nom inventé, le croisement avec les informations de société est fait |

> [!warning] Le délai vient d'une commande test, pas du fournisseur
> `DELAI_PREPARATION` et `DELAI_ACHEMINEMENT` se relèvent sur une commande réellement passée et reçue. Un produit dont le délai n'est pas vérifié au sens de `00_CERVEAU_MERE/02_Catalogue_Produits` ne part pas au flux, donc ses pages n'ont rien à annoncer.

## 4. Les trois pages courtes, corrigées, prêtes à coller

Les quatre pages longues (CGV, CGU, mentions légales, confidentialité) se reprennent depuis `raw/pages-legales-fr/` en appliquant les corrections du § 2. Les trois pages ci-dessous sont celles que le contrôle regarde en premier et celles que le pack livrait abîmées : elles sont réécrites ici en entier.

### 4.1 Politique d'expédition

```
DÉLAIS DE LIVRAISON

Toutes les commandes sont préparées et expédiées sous {DELAI_PREPARATION} jours ouvrés
(hors week-ends et jours fériés).

{NOM_SITE} livre dans les pays suivants : {PAYS_LIVRES}.

Délai de préparation    : {DELAI_PREPARATION} jours ouvrés
Délai d'acheminement    : {DELAI_ACHEMINEMENT} jours ouvrés
Délai total estimé      : {DELAI_TOTAL} jours ouvrés

Heure limite de préparation de commande : du lundi au vendredi, {HEURE_CUTOFF}
(GMT+1, heure de Paris). Une commande passée après cette heure est préparée
le jour ouvré suivant.

À chaque commande, vous recevez un e-mail de confirmation, puis un second
e-mail de confirmation d'expédition contenant votre numéro de suivi.

Le transporteur peut varier selon le poids, la quantité, la disponibilité
des produits, le montant du panier et le pays d'expédition.

FRAIS DE LIVRAISON
{à rédiger APRÈS le paramétrage réel des frais de port, en recopiant
exactement ce que le checkout facture. Aucune mention de gratuité tant
que la gratuité n'est pas paramétrée.}
```

Le bloc des trois délais se recopie **au mot près** dans les paramètres de livraison du compte marchand et dans le champ correspondant du flux. C'est la règle d'identité littérale, elle vaut à l'intérieur d'un store.

### 4.2 Politique de retour et de remboursement

```
DROIT DE RÉTRACTATION

Conformément à la réglementation, vous disposez de {DELAI_RETRACTATION} jours
à compter de la réception de votre colis pour exercer votre droit de
rétractation et demander un retour ou un échange, sans avoir à justifier
de motif.

Pour que le retour soit accepté :
- l'article est retourné dans son état d'origine et complet (emballage,
  accessoires, notice) ;
- le produit est à l'état neuf, en état d'être remis sur le marché ;
- la facture d'achat est jointe au colis.

Les frais d'expédition du retour sont {FRAIS_RETOUR}.

ARTICLES DÉFECTUEUX OU ENDOMMAGÉS

Si vous recevez un colis endommagé ou un article présentant un défaut,
vous pouvez demander un échange ou un remboursement. Écrivez-nous à
{EMAIL_CONTACT} en joignant des photos du problème constaté.

PROCÉDURE DE RETOUR

Pour toute demande, écrivez-nous à {EMAIL_CONTACT}. Après validation,
les produits sont renvoyés à l'adresse suivante :
{ADRESSE_RETOUR}

Un formulaire de rétractation est à votre disposition en annexe de nos
conditions générales de vente.

REMBOURSEMENT

Une fois l'article reçu et inspecté, le remboursement est effectué sur
votre moyen de paiement d'origine, dans un délai de quatorze jours au plus.
```

Le pack d'origine annonçait « 7 à 14 jours selon votre établissement bancaire » pour le remboursement. Le délai légal est de quatorze jours au plus à compter de la notification de la rétractation, la fourchette du gabarit était plus floue que la loi sans être plus prudente.

### 4.3 Coordonnées

```
{NOM_SITE}, édité par {NOM_SOCIETE}
Adresse : {ADRESSE}
SIRET : {SIRET}
TVA intracommunautaire : {TVA}

Service client ouvert {HORAIRES_SAV}.
E-mail : {EMAIL_CONTACT}        (posé en lien mailto:)
Téléphone : {TELEPHONE}          (posé en lien tel:)
```

Les deux liens sont cliquables, pas seulement affichés. `HORAIRES_SAV` est repris à l'identique en pied de page.

### 4.4 Les quatre pages longues, corrections à appliquer

| Page | Emplacement | Geste |
|---|---|---|
| CGV | article 8, phrase « ces délais sont communiqués à titre indicatif » | remplacer par : « Les délais applicables sont ceux affichés sur la page Politique d'expédition et sur la fiche de chaque produit. Conformément aux articles L216-2, L216-3 et L241-4 du Code de la consommation, si les produits n'ont pas été livrés dans un délai de trente jours après la date indiquée, la vente peut être résolue à la demande écrite du client, et les sommes versées lui sont restituées au plus tard dans les quatorze jours suivant la dénonciation du contrat. » |
| CGV | article 10 | vérifier que la valeur est bien `DELAI_RETRACTATION`, identique à la politique de retour |
| CGV | article 17, médiateur | variable `MEDIATEUR`, laissée vide tant que l'adhésion n'est pas souscrite |
| CGV | annexe 2 | **conserver le formulaire de rétractation**, c'est lui qui rend la procédure opposable |
| Mentions légales | § 4, « hébergé chez un prestataire sur le territoire de l'Union européenne » | supprimer la phrase. La déclaration d'hébergeur du § 1 (Shopify Inc, Ottawa, Canada) fait foi |
| Mentions légales | § 1 | remplir `DIRECTEUR_PUBLICATION` et `DPO` avec des personnes réelles. `CAPITAL` se supprime si l'entité est en auto-entreprise |
| Confidentialité | liste des cookies | vérifier qu'elle correspond aux cookies réellement déposés, apps installées comprises |
| Confidentialité et CGU | toutes occurrences | propager `EMAIL_CONTACT`, une seule adresse |

## 5. Contrôle avant soumission

Sept vérifications, dans cet ordre. Elles reprennent le check-up d'incohérences par IA décrit dans `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit` § 2, appliqué aux pages plutôt qu'aux fiches produit.

1. Aucun crochet ni accolade ne subsiste dans aucune des sept pages. Le pack d'origine en comptait 171.
2. Recherche de `horlogeavenue`, `tonentreprise`, `entreprise.com`, `CM2C` sur le site publié. Zéro occurrence attendue.
3. Le bloc des trois délais est identique sur la page Livraison, dans les paramètres du compte marchand et dans le flux.
4. `FRAIS_RETOUR` porte une seule option et **aucune condition de prix**. Un retour gratuit conditionné à un montant de commande est refusé.
5. Les horaires du service client sont les mêmes en pied de page et sur la page contact.
6. La liste des pays livrés est la même sur la page Livraison et dans le paramétrage du compte marchand.
7. Aucune mention de livraison gratuite qui ne corresponde pas à ce que le checkout facture réellement. C'est le blocage le plus fréquent et le plus bête.

> [!check] Convergence avec le gate HALAL
> Chacun de ces sept points dit la même chose que `00_CERVEAU_MERE/04_Conformité HALAL` : annoncer ce qui est vrai, tenir ce qui est annoncé. Il n'y a aucun arbitrage à faire entre la contrainte marchande et la contrainte religieuse sur ces pages, elles convergent point par point.
